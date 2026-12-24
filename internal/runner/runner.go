// Package runner checks a lesson: it copies the learner's workspace plus the
// hidden tests into a scratch directory and runs the language's test tool
// there as the learner.
package runner

import (
	"bytes"
	"context"
	"encoding/xml"
	"errors"
	"fmt"
	"os/exec"
	"path"
	"regexp"
	"strings"
	"sync"
	"syscall"
	"time"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/sandbox"
	"github.com/eiyanproject/learnbox/internal/workspace"
)

const maxOutput = 128 << 10

type TestResult struct {
	Name    string `json:"name"`
	Passed  bool   `json:"passed"`
	Message string `json:"message,omitempty"`
}

type Result struct {
	Status     string       `json:"status"` // passed | failed | error | timeout
	Passed     bool         `json:"passed"`
	Tests      []TestResult `json:"tests"`
	Output     string       `json:"output"`
	DurationMS int64        `json:"duration_ms"`
}

type Runner struct {
	sb      *sandbox.Sandbox
	ws      *workspace.Manager
	Timeout time.Duration
	// JUnitJar is the console launcher used to compile and run Java lessons.
	// Empty means the JDK was not installed, and Java lessons say so rather
	// than failing with a confusing compiler error.
	JUnitJar string
	// CTestDir holds ctest.h, the single-header framework the C and C++
	// lessons compile against. CSharpLib holds LearnboxTest.cs and the
	// project file the C# checker copies in.
	CTestDir  string
	CSharpLib string
	// OctaveDir holds lbx_run and the shim classes the MATLAB lessons run
	// against. Empty means Octave was not installed, and MATLAB lessons say so
	// rather than failing with "octave: not found".
	OctaveDir string
	// Lib finds the project a step belongs to.
	Lib *content.Library
	mu  sync.Mutex // one check at a time: compiles are the RAM spike
}

func New(sb *sandbox.Sandbox, ws *workspace.Manager, timeout time.Duration) *Runner {
	return &Runner{sb: sb, ws: ws, Timeout: timeout}
}

var ErrNoTests = errors.New("lesson has no tests")

// pytestLangs are the tracks graded by pytest. Python, obviously; CCNA too,
// because the learner edits IOS config files and the tests apply them to the
// simulator and assert the network actually forwards; mindset, because the
// subject is how to think about code and Python is the least distracting way
// to write it; and security, where the learner writes a script or a fix and
// the test runs it against a target inside the container. Same runner,
// different thing being written.
var pytestLangs = map[string]bool{"python": true, "ccna": true, "mindset": true, "security": true, "aws": true, "real-python": true}

// UsesPytest reports whether lessons in this language are graded by pytest.
// `learnbox verify` uses it too: lesson >>> examples are run as doctests only
// where pytest is already the harness.
func UsesPytest(lang string) bool { return pytestLangs[lang] }

// Check runs the hidden tests against the learner's current workspace.
func (r *Runner) Check(ctx context.Context, l *content.Lesson) (*Result, error) {
	return r.check(ctx, l, "")
}

// CheckDir runs the hidden tests against files in srcRel (relative to the
// learner's home) instead of the workspace. Used by `learnbox verify`.
func (r *Runner) CheckDir(ctx context.Context, l *content.Lesson, srcRel string) (*Result, error) {
	return r.check(ctx, l, srcRel)
}

// PytestDir runs pytest in rel (relative to the learner's home) as it is.
// `learnbox verify` uses it to run lesson examples, whatever language the
// lesson teaches: the harness is Python, and it calls the compilers itself.
func (r *Runner) PytestDir(ctx context.Context, rel string) (*Result, error) {
	r.mu.Lock()
	defer r.mu.Unlock()
	return r.python(ctx, rel, r.sb.Home+"/"+rel)
}

func (r *Runner) check(ctx context.Context, l *content.Lesson, srcRel string) (*Result, error) {
	if !l.HasTest {
		return nil, ErrNoTests
	}
	r.mu.Lock()
	defer r.mu.Unlock()

	checkRel, err := r.prepare(l, srcRel)
	if err != nil {
		return nil, err
	}
	checkDir := r.sb.Home + "/" + checkRel

	if l.Project != "" {
		return r.projectStep(ctx, l, checkRel, checkDir)
	}

	if UsesPytest(l.Lang) {
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		if l.Lang == "python" && hasDrills(l) {
			return r.pythonWithDrills(ctx, l, checkRel, checkDir)
		}
		return r.python(ctx, checkRel, checkDir)
	}

	switch l.Lang {
	case "rust":
		return r.rust(ctx, l, checkRel)
	case "java":
		// Tests sit beside the sources: javac compiles the directory as a
		// whole, so a test and the class it exercises must see each other.
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		return r.java(ctx, checkRel, checkDir)
	case "c":
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		return r.cfamily(ctx, checkRel, checkDir, "c")
	case "cpp":
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		return r.cfamily(ctx, checkRel, checkDir, "cpp")
	case "csharp":
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		return r.csharp(ctx, checkRel, checkDir)
	case "matlab":
		// The engine is Octave: MATLAB is licensed per seat with no headless
		// install. The core language is the same, and lib/octave supplies the
		// types Octave lacks - string, table, datetime, categorical.
		if err := r.ws.CopyIn(l.TestsDir(), checkRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
		return r.octave(ctx, checkRel, checkDir)
	default:
		return nil, fmt.Errorf("no checker for language %q", l.Lang)
	}
}

// projectStep checks one step of a project, with the project's own Python
// environment. The helpers all its steps share come first, then the step's
// tests; a folder of tests the learner wrote is theirs and is not run.
func (r *Runner) projectStep(ctx context.Context, l *content.Lesson, checkRel, checkDir string) (*Result, error) {
	p := r.Lib.Project(l)
	if p == nil {
		return nil, fmt.Errorf("%s: its project is not loaded", l.ID())
	}
	python, err := r.sb.ProjectTool(p.Name, "python")
	if err != nil {
		return &Result{Status: "error", Output: err.Error() + "\n"}, nil
	}
	const tests = "learnbox_checks"
	testsRel := path.Join(checkRel, tests)
	if err := r.ws.RemoveAll(testsRel); err != nil {
		return nil, err
	}
	for _, src := range []string{p.ChecksDir(), l.TestsDir()} {
		if err := r.ws.CopyIn(src, testsRel); err != nil {
			return nil, fmt.Errorf("copy tests: %w", err)
		}
	}
	return r.pytest(ctx, checkRel, checkDir, r.sb.ProjectEnv(p.Name), python, tests)
}

func (r *Runner) exec(ctx context.Context, dir string, env []string, name string, args ...string) (out string, exitCode int, timedOut bool, dur time.Duration, err error) {
	ctx, cancel := context.WithTimeout(ctx, r.Timeout)
	defer cancel()

	bin, err := r.sb.LookPath(name)
	if err != nil {
		return "", 0, false, 0, err
	}
	var buf limitedBuffer
	start := time.Now()
	cmd, err := r.sb.Spawn(func() *exec.Cmd {
		c := exec.Command(bin, args...) // nosemgrep: go.lang.security.audit.dangerous-exec-command.dangerous-exec-command -- a learner tool found by Sandbox.LookPath, started by Spawn (uid drop + cgroup)
		c.Dir = dir
		c.Env = r.sb.Env(env...)
		c.Stdout, c.Stderr = &buf, &buf
		c.SysProcAttr = &syscall.SysProcAttr{Setpgid: true}
		return c
	}, (*exec.Cmd).Start)
	if err != nil {
		return "", 0, false, 0, err
	}
	done := make(chan error, 1)
	go func() { done <- cmd.Wait() }()

	select {
	case err = <-done:
	case <-ctx.Done():
		_ = syscall.Kill(-cmd.Process.Pid, syscall.SIGKILL) // whole group: cargo spawns rustc
		err = <-done
		timedOut = true
	}
	dur = time.Since(start)
	var exitErr *exec.ExitError
	if errors.As(err, &exitErr) {
		return buf.String(), exitErr.ExitCode(), timedOut, dur, nil
	}
	return buf.String(), 0, timedOut, dur, err
}

// prepare copies the workspace (or srcRel) into a fresh check directory,
// with the hidden tests where Rust wants them, and returns it relative to the
// learner's home.
func (r *Runner) prepare(l *content.Lesson, srcRel string) (string, error) {
	if srcRel == "" {
		if _, err := r.ws.Ensure(l); err != nil {
			return "", err
		}
		srcRel = r.ws.Rel(l)
	}
	checkRel := path.Join(".cache/learnbox/check", l.Lang, l.Section, l.Slug)
	if err := r.ws.RemoveAll(checkRel); err != nil {
		return "", err
	}
	if err := r.ws.MkdirAll(checkRel); err != nil {
		return "", err
	}
	if err := r.ws.CopyWithin(srcRel, checkRel); err != nil {
		return "", fmt.Errorf("copy workspace: %w", err)
	}
	if l.Lang == "rust" {
		if err := r.prepareRust(l, checkRel); err != nil {
			return "", err
		}
	}
	return checkRel, nil
}

// ---------- python ----------

func (r *Runner) python(ctx context.Context, checkRel, dir string) (*Result, error) {
	return r.pytest(ctx, checkRel, dir, nil, "python")
}

func (r *Runner) pytest(ctx context.Context, checkRel, dir string, env []string, python string, paths ...string) (*Result, error) {
	const report = ".learnbox-report.xml"
	out, code, timedOut, dur, err := r.exec(ctx, dir, env,
		python, append([]string{"-m", "pytest", "-q", "-p", "no:cacheprovider", "--color=no",
			"--junitxml=" + report, "-o", "junit_family=xunit1"}, paths...)...)
	if err != nil {
		return nil, err
	}
	res := &Result{Output: out, DurationMS: dur.Milliseconds()}
	if timedOut {
		res.Status = "timeout"
		return res, nil
	}
	if raw, err := r.ws.ReadFileRel(path.Join(checkRel, report)); err == nil {
		res.Tests = parseJUnit(raw)
	}
	finish(res, code)
	return res, nil
}

// pythonWithDrills runs the drills first, each loaded on its own, then the
// task's tests without them. A drill that stops drills.py loading fails
// alone; the task's tests do not import drills.py at all.
func (r *Runner) pythonWithDrills(ctx context.Context, l *content.Lesson, checkRel, dir string) (*Result, error) {
	d, err := r.pyDrills(ctx, l, checkRel, nil)
	if err != nil || d.Status == "timeout" {
		return d, err
	}
	for _, rel := range []string{content.DrillTests("python"), ".drills"} {
		if err := r.ws.RemoveAll(path.Join(checkRel, rel)); err != nil {
			return nil, err
		}
	}
	res, err := r.python(ctx, checkRel, dir)
	if err != nil || res.Status == "timeout" {
		return res, err
	}
	res.DurationMS += d.DurationMS
	task, taskPassed := len(res.Tests), res.Passed
	res.Tests = append(d.Tests, res.Tests...)
	res.Output += "\n---- drills ----\n" + d.Output
	res.Passed = false
	if task == 0 {
		// The task's tests could not run (a syntax error, say); the drills'
		// ticks are still there.
		res.Status = "error"
		return res, nil
	}
	code := 0
	if !taskPassed {
		code = 1
	}
	finish(res, code)
	return res, nil
}

type junitSuites struct {
	Suites []junitSuite `xml:"testsuite"`
}
type junitSuite struct {
	Cases []junitCase `xml:"testcase"`
}
type junitCase struct {
	Name    string      `xml:"name,attr"`
	Class   string      `xml:"classname,attr"`
	Failure *junitIssue `xml:"failure"`
	Error   *junitIssue `xml:"error"`
	Skipped *junitIssue `xml:"skipped"`
}
type junitIssue struct {
	Message string `xml:"message,attr"`
	Body    string `xml:",chardata"`
}

func parseJUnit(raw []byte) []TestResult {
	var doc junitSuites
	if err := xml.Unmarshal(raw, &doc); err != nil || len(doc.Suites) == 0 {
		var one junitSuite
		if xml.Unmarshal(raw, &one) != nil {
			return nil
		}
		doc.Suites = []junitSuite{one}
	}
	var tests []TestResult
	for _, s := range doc.Suites {
		for _, c := range s.Cases {
			if c.Skipped != nil {
				continue
			}
			t := TestResult{Name: prettyTestName(c.Name), Passed: true}
			for _, issue := range []*junitIssue{c.Failure, c.Error} {
				if issue != nil {
					t.Passed = false
					t.Message = pythonMessage(issue)
				}
			}
			tests = append(tests, t)
		}
	}
	return tests
}

func prettyTestName(n string) string {
	n = strings.TrimPrefix(n, "test_")
	return strings.ReplaceAll(n, "_", " ")
}

// pythonMessage keeps the assertion line, not the whole traceback.
func pythonMessage(i *junitIssue) string {
	var keep []string
	for _, line := range strings.Split(i.Body, "\n") {
		if strings.HasPrefix(line, "E ") {
			keep = append(keep, strings.TrimSpace(strings.TrimPrefix(line, "E ")))
		}
	}
	if len(keep) > 0 {
		if len(keep) > 6 {
			keep = keep[:6]
		}
		return strings.Join(keep, "\n")
	}
	// pytest.fail() in a test or a fixture: keep what it says, not the wrapping.
	m := i.Message
	if in, ok := strings.CutPrefix(m, `failed on setup with "`); ok {
		m = strings.TrimSuffix(in, `"`)
	}
	return strings.TrimPrefix(m, "Failed: ")
}

// ---------- matlab, on octave ----------

// octave runs every test_*.m in the check directory. The lessons' library -
// the lbx_* harness and the string/table/datetime/categorical shims - stays on
// Octave's load path rather than being copied in beside the learner's work,
// because unlike ctest.h it is not something their code has to include.
func (r *Runner) octave(ctx context.Context, checkRel, dir string) (*Result, error) {
	if r.OctaveDir == "" {
		return &Result{
			Status: "error",
			Output: "MATLAB lessons need Octave, which this install skipped (--no-octave).",
		}, nil
	}

	names, err := r.ws.ListRel(checkRel, ".m")
	if err != nil {
		return nil, fmt.Errorf("list tests: %w", err)
	}
	var tests []string
	for _, n := range names {
		if strings.HasPrefix(n, "test_") {
			tests = append(tests, n)
		}
	}
	if len(tests) == 0 {
		return &Result{Status: "error", Output: "no test_*.m files to run"}, nil
	}

	// The BLAS thread pinning that Octave needs is in sandbox.Env, so it
	// covers the free terminal too and there is one place to change it.
	var env []string

	res := &Result{}
	var total time.Duration
	var outs []string
	worst := 0
	report := path.Join(checkRel, "TEST-lbx.xml")
	for _, t := range tests {
		// Clear the previous file's report first. A test file that writes none
		// - because it failed to parse, or because it only holds helpers -
		// would otherwise have the last one read a second time and counted
		// twice.
		_ = r.ws.RemoveAll(report)
		// --norc: a check must not depend on the learner's ~/.octaverc, or
		// the same lesson passes for one workspace and fails for another.
		out, code, timedOut, dur, err := r.exec(ctx, dir, env,
			"octave", "--no-gui", "--quiet", "--norc", "--path", r.OctaveDir, t)
		if err != nil {
			return nil, err
		}
		total += dur
		outs = append(outs, out)
		if timedOut {
			res.Output = strings.Join(outs, "\n")
			res.Status = "timeout"
			res.DurationMS = total.Milliseconds()
			return res, nil
		}
		if code != 0 {
			worst = code
		}
		if raw, err := r.ws.ReadFileRel(report); err == nil {
			res.Tests = append(res.Tests, parseJUnit(raw)...)
		}
	}
	res.Output = strings.Join(outs, "\n")
	res.DurationMS = total.Milliseconds()
	finish(res, worst)
	return res, nil
}

// ---------- java ----------

// java compiles every source in the directory and runs the JUnit console
// launcher over the result. There is no Maven or Gradle: one jar is the whole
// test framework, which keeps the container small and the feedback fast.
func (r *Runner) java(ctx context.Context, checkRel, dir string) (*Result, error) {
	if r.JUnitJar == "" {
		return &Result{
			Status: "error",
			Output: "Java lessons need the JDK, which this install skipped (--no-java).",
		}, nil
	}
	// Compilation failure is a result the learner should see as output, not an
	// internal error: a type error is the most common thing a Java check finds.
	sources, err := r.ws.ListRel(checkRel, ".java")
	if err != nil {
		return nil, fmt.Errorf("list sources: %w", err)
	}
	if len(sources) == 0 {
		return &Result{Status: "error", Output: "no .java files to compile"}, nil
	}
	args := append([]string{"-nowarn", "-encoding", "UTF-8", "-cp", r.JUnitJar + ":.", "-d", "."}, sources...)
	out, code, timedOut, dur, err := r.exec(ctx, dir, nil, "javac", args...)
	if err != nil {
		return nil, err
	}
	if timedOut {
		return &Result{Status: "timeout", Output: out, DurationMS: dur.Milliseconds()}, nil
	}
	if code != 0 {
		return &Result{Status: "failed", Output: out, DurationMS: dur.Milliseconds()}, nil
	}

	const report = "TEST-junit-jupiter.xml"
	runOut, runCode, timedOut, runDur, err := r.exec(ctx, dir, nil,
		"java", "-jar", r.JUnitJar, "execute", "--class-path", ".", "--scan-class-path",
		"--reports-dir=.", "--details=summary", "--disable-ansi-colors", "--disable-banner")
	if err != nil {
		return nil, err
	}
	res := &Result{Output: runOut, DurationMS: (dur + runDur).Milliseconds()}
	if timedOut {
		res.Status = "timeout"
		return res, nil
	}
	if raw, err := r.ws.ReadFileRel(path.Join(checkRel, report)); err == nil {
		res.Tests = parseJUnit(raw)
	}
	finish(res, runCode)
	return res, nil
}

// ---------- c and c++ ----------

// cfamily compiles every source in the directory together with the learner's
// code and runs the result. ctest.h is copied in rather than included from a
// shared path so the compile line stays something a learner could type.
func (r *Runner) cfamily(ctx context.Context, checkRel, dir, lang string) (*Result, error) {
	if r.CTestDir == "" {
		return &Result{Status: "error", Output: "the C test header is not installed"}, nil
	}
	if err := r.ws.CopyIn(r.CTestDir, checkRel); err != nil {
		return nil, fmt.Errorf("copy ctest.h: %w", err)
	}

	compiler, std, ext := "gcc", "-std=c17", ".c"
	if lang == "cpp" {
		compiler, std, ext = "g++", "-std=c++20", ".cpp"
	}
	sources, err := r.ws.ListRel(checkRel, ext)
	if err != nil {
		return nil, fmt.Errorf("list sources: %w", err)
	}
	if len(sources) == 0 {
		return &Result{Status: "error", Output: "no " + ext + " files to compile"}, nil
	}

	// -g keeps the build honest about line numbers; the assertion messages
	// carry __FILE__ and __LINE__, which is most of the diagnostic value.
	args := append([]string{std, "-Wall", "-Wextra", "-g", "-I.", "-o", "runner"}, sources...)
	args = append(args, "-lm")
	out, code, timedOut, dur, err := r.exec(ctx, dir, nil, compiler, args...)
	if err != nil {
		return nil, err
	}
	if timedOut {
		return &Result{Status: "timeout", Output: out, DurationMS: dur.Milliseconds()}, nil
	}
	if code != 0 {
		// A compiler error is the result, not an internal failure: it is what
		// the learner has to read.
		return &Result{Status: "failed", Output: out, DurationMS: dur.Milliseconds()}, nil
	}

	runOut, runCode, timedOut, runDur, err := r.exec(ctx, dir, nil, "./runner")
	if err != nil {
		return nil, err
	}
	res := &Result{Output: runOut, DurationMS: (dur + runDur).Milliseconds()}
	if timedOut {
		res.Status = "timeout"
		return res, nil
	}
	if raw, err := r.ws.ReadFileRel(path.Join(checkRel, "TEST-ctest.xml")); err == nil {
		res.Tests = parseJUnit(raw)
	}
	finish(res, runCode)
	return res, nil
}

// ---------- c# ----------

func (r *Runner) csharp(ctx context.Context, checkRel, dir string) (*Result, error) {
	if r.CSharpLib == "" {
		return &Result{
			Status: "error",
			Output: "C# lessons need the .NET SDK, which this install skipped (--no-dotnet).",
		}, nil
	}
	if err := r.ws.CopyIn(r.CSharpLib, checkRel); err != nil {
		return nil, fmt.Errorf("copy the C# test framework: %w", err)
	}

	// The SDK writes to a home directory and a package folder; point both at
	// the learner's cache so nothing tries to use root's.
	env := []string{
		"DOTNET_CLI_TELEMETRY_OPTOUT=1",
		"DOTNET_NOLOGO=1",
		"DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1",
		"DOTNET_CLI_HOME=" + r.sb.Home + "/.cache/dotnet",
		"NUGET_PACKAGES=" + r.sb.Home + "/.cache/nuget",
	}
	out, code, timedOut, dur, err := r.exec(ctx, dir, env,
		"dotnet", "build", "-c", "Release", "--nologo", "-v", "q",
		"/p:UseSharedCompilation=false")
	if err != nil {
		return nil, err
	}
	if timedOut {
		return &Result{Status: "timeout", Output: out, DurationMS: dur.Milliseconds()}, nil
	}
	if code != 0 {
		return &Result{Status: "failed", Output: out, DurationMS: dur.Milliseconds()}, nil
	}

	runOut, runCode, timedOut, runDur, err := r.exec(ctx, dir, env,
		"dotnet", "bin/Release/net8.0/lesson.dll")
	if err != nil {
		return nil, err
	}
	res := &Result{Output: runOut, DurationMS: (dur + runDur).Milliseconds()}
	if timedOut {
		res.Status = "timeout"
		return res, nil
	}
	if raw, err := r.ws.ReadFileRel(path.Join(checkRel, "TEST-learnbox.xml")); err == nil {
		res.Tests = parseJUnit(raw)
	}
	finish(res, runCode)
	return res, nil
}

// ---------- rust ----------

var (
	rustTestLine = regexp.MustCompile(`(?m)^test (\S+) \.\.\. (ok|FAILED|ignored)`)
	rustSection  = regexp.MustCompile(`(?m)^---- (\S+) stdout ----$`)
)

// hasDrills reports whether a Rust lesson has practice drills: a separate
// test target, tests/drills.rs, run on its own first so the drills get their
// ticks even while the main task's tests do not compile yet.
// rust runs the drills first, with rustc, then the task with cargo test. The
// drills do not need lib.rs, so their results show even when the task does
// not compile yet.
func (r *Runner) rust(ctx context.Context, l *content.Lesson, checkRel string) (*Result, error) {
	dir := r.sb.Home + "/" + checkRel
	if !hasDrills(l) {
		res, code, err := r.cargoTest(ctx, dir)
		if err == nil && res.Status != "timeout" {
			finish(res, code)
		}
		return res, err
	}
	d, err := r.drills(ctx, l, checkRel, nil)
	if err != nil || d.Status == "timeout" {
		return d, err
	}
	res, code, err := r.cargoTest(ctx, dir)
	if err != nil || res.Status == "timeout" {
		return res, err
	}
	res.DurationMS += d.DurationMS
	task := len(res.Tests)
	res.Tests = append(d.Tests, res.Tests...)
	res.Output += "\n---- drills ----\n" + d.Output
	if task == 0 {
		// The task does not compile yet; the compiler's errors are in the
		// raw output, and the drills' ticks above it.
		res.Status = "error"
		return res, nil
	}
	finish(res, code)
	return res, nil
}

// cargoTest runs cargo test with extra arguments and parses the results; the
// caller decides the status (finish), except for a timeout.
func (r *Runner) cargoTest(ctx context.Context, dir string, args ...string) (*Result, int, error) {
	cmd := append([]string{"cargo", "test", "--no-fail-fast"}, args...)
	cmd = append(cmd, "--", "--include-ignored", "--test-threads=1", "--color=never")
	out, code, timedOut, dur, err := r.exec(ctx, dir,
		[]string{
			"CARGO_TARGET_DIR=" + r.sb.Home + "/.cache/learnbox/target",
			"CARGO_TERM_COLOR=never",
		},
		cmd[0], cmd[1:]...)
	if err != nil {
		return nil, 0, err
	}
	res := &Result{Output: out, DurationMS: dur.Milliseconds()}
	if timedOut {
		res.Status = "timeout"
		return res, code, nil
	}
	res.Tests = parseRustTests(out)
	return res, code, nil
}

// parseRustTests reads the libtest harness's output: one result per test.
func parseRustTests(out string) []TestResult {
	var tests []TestResult
	msgs := rustFailureMessages(out)
	seen := map[string]bool{}
	for _, m := range rustTestLine.FindAllStringSubmatch(out, -1) {
		name, status := m[1], m[2]
		if status == "ignored" || seen[name] {
			continue
		}
		seen[name] = true
		tests = append(tests, TestResult{
			Name: prettyTestName(name), Passed: status == "ok", Message: msgs[name],
		})
	}
	return tests
}

func rustFailureMessages(out string) map[string]string {
	msgs := map[string]string{}
	locs := rustSection.FindAllStringSubmatchIndex(out, -1)
	for i, loc := range locs {
		name := out[loc[2]:loc[3]]
		end := len(out)
		if i+1 < len(locs) {
			end = locs[i+1][0]
		}
		body := out[loc[1]:end]
		if j := strings.Index(body, "\nfailures:"); j >= 0 {
			body = body[:j]
		}
		var keep []string
		for _, line := range strings.Split(strings.TrimSpace(body), "\n") {
			if strings.HasPrefix(line, "note: run with `RUST_BACKTRACE") {
				continue
			}
			keep = append(keep, line)
		}
		msgs[name] = strings.Join(keep, "\n")
	}
	return msgs
}

// ---------- shared ----------

func finish(res *Result, exitCode int) {
	failed := 0
	for _, t := range res.Tests {
		if !t.Passed {
			failed++
		}
	}
	switch {
	case len(res.Tests) == 0:
		res.Status = "error" // did not compile, import failed, syntax error...
	case failed > 0 || exitCode != 0:
		res.Status = "failed"
	default:
		res.Status, res.Passed = "passed", true
	}
}

type limitedBuffer struct {
	mu  sync.Mutex
	buf bytes.Buffer
	cut bool
}

func (b *limitedBuffer) Write(p []byte) (int, error) {
	b.mu.Lock()
	defer b.mu.Unlock()
	if room := maxOutput - b.buf.Len(); room > 0 {
		if len(p) > room {
			b.buf.Write(p[:room])
			b.cut = true
		} else {
			b.buf.Write(p)
		}
	} else {
		b.cut = true
	}
	return len(p), nil
}

func (b *limitedBuffer) String() string {
	b.mu.Lock()
	defer b.mu.Unlock()
	if b.cut {
		return b.buf.String() + "\n[output truncated]"
	}
	return b.buf.String()
}
