package project

import (
	"context"
	"errors"
	"log/slog"
	"os"
	"os/exec"
	"os/user"
	"path/filepath"
	"slices"
	"strings"
	"testing"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/sandbox"
	"github.com/eiyanproject/learnbox/internal/workspace"
)

// The course under test: step 1 is the starting code, step 2 brings two.py
// and ends with app.py changed and old.py gone, step 3 brings three.py.
var course = map[string]string{
	"rp/track.yaml":                     "title: T\nsections:\n  - id: blog\n    title: Blog\n",
	"rp/_projects/blog/project.yaml":    "title: Blog\nenv: [\"DB={{database}}\"]\n",
	"rp/_projects/blog/code/app.py":     "start\n",
	"rp/_projects/blog/code/old.py":     "old\n",
	"rp/_projects/blog/code/.gitignore": ".env\n*.log\n__pycache__/\n",
	"rp/blog/1/lesson.md":               "---\ntitle: One\norder: 1\nproject: blog\nstep: build\n---\n",
	"rp/blog/2/lesson.md":               "---\ntitle: Two\norder: 2\nproject: blog\nstep: build\nremove: [old.py]\n---\n",
	"rp/blog/2/starter/two.py":          "brought by two\n",
	"rp/blog/2/solution/app.py":         "after two\n",
	"rp/blog/3/lesson.md":               "---\ntitle: Three\norder: 3\nproject: blog\nstep: build\n---\n",
	"rp/blog/3/starter/three.py":        "brought by three\n",
	"rp/blog/3/solution/three.py":       "solved three\n",
}

type fixture struct {
	t     *testing.T
	svc   *Service
	ws    *workspace.Manager
	steps []*content.Lesson
	dir   string
}

func setup(t *testing.T) *fixture {
	t.Helper()
	if _, err := exec.LookPath("git"); err != nil {
		t.Skip("needs git")
	}
	root := t.TempDir()
	for name, body := range course {
		p := filepath.Join(root, name)
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(body), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	lib, err := content.Load(root)
	if err != nil {
		t.Fatal(err)
	}
	me, err := user.Current()
	if err != nil {
		t.Fatal(err)
	}
	sb, err := sandbox.New(me.Username, sandbox.Limits{}, slog.New(slog.DiscardHandler))
	if err != nil {
		t.Fatal(err)
	}
	sb.Home = t.TempDir()
	ws, err := workspace.New(sb)
	if err != nil {
		t.Fatal(err)
	}
	f := &fixture{t: t, ws: ws, svc: New(sb, lib, slog.New(slog.DiscardHandler)), dir: filepath.Join(sb.Home, "learn/rp/blog")}
	for _, id := range []string{"rp/blog/1", "rp/blog/2", "rp/blog/3"} {
		f.steps = append(f.steps, lib.Lesson(id))
	}
	return f
}

func (f *fixture) open(n int) *Copy {
	f.t.Helper()
	c := f.svc.For(f.ws, f.steps[n-1], "")
	if err := c.Open(context.Background(), f.steps[n-1]); err != nil {
		f.t.Fatal(err)
	}
	return c
}

func (f *fixture) read(name string) string {
	raw, err := os.ReadFile(filepath.Join(f.dir, name))
	if err != nil {
		return "(missing)"
	}
	return string(raw)
}

func (f *fixture) write(name, body string) {
	f.t.Helper()
	p := filepath.Join(f.dir, name)
	if err := errors.Join(os.MkdirAll(filepath.Dir(p), 0o755), os.WriteFile(p, []byte(body), 0o644)); err != nil {
		f.t.Fatal(err)
	}
}

func (f *fixture) git(args ...string) string {
	f.t.Helper()
	cmd := exec.Command("git", append([]string{"-C", f.dir}, args...)...)
	out, err := cmd.CombinedOutput()
	if err != nil {
		f.t.Fatalf("git %v: %v\n%s", args, err, out)
	}
	return strings.TrimSpace(string(out))
}

func (f *fixture) want(name, body string) {
	f.t.Helper()
	if got := f.read(name); got != body {
		f.t.Errorf("%s = %q, want %q", name, got, body)
	}
}

func TestOpenBringsFilesOnceAndKeepsWork(t *testing.T) {
	f := setup(t)
	f.open(1)
	f.want("app.py", "start\n")
	f.want("two.py", "(missing)")
	f.want(".env", "DB=blog\n")
	if n := f.git("rev-list", "--count", "HEAD"); n != "1" {
		t.Errorf("a new project has %s commits, want 1", n)
	}

	f.write("app.py", "mine\n")
	f.write("three.py", "mine too\n")
	f.open(2)
	f.want("app.py", "mine\n")
	f.want("two.py", "brought by two\n")
	f.open(3)
	f.want("three.py", "mine too\n")
	if s := f.git("status", "--porcelain"); !strings.Contains(s, "app.py") || strings.Contains(s, "two.py") {
		t.Errorf("only the learner's own changes should be uncommitted, got:\n%s", s)
	}

	// Deleting a file a step brought is the learner's choice.
	if err := os.Remove(filepath.Join(f.dir, "two.py")); err != nil {
		t.Fatal(err)
	}
	f.open(2)
	f.want("two.py", "(missing)")
}

func TestCatchUp(t *testing.T) {
	f := setup(t)
	c := f.open(1)
	f.write("app.py", "mine\n")
	f.write("extra.py", "also mine\n")
	f.write("debug.log", "ignored\n")
	f.write("gone/__pycache__/x.pyc", "ignored\n")

	kept, note, err := c.CatchUp(context.Background(), f.steps[2])
	if err != nil || note != "" {
		t.Fatalf("CatchUp: %v, note %q", err, note)
	}
	f.want("app.py", "after two\n")
	f.want("old.py", "(missing)")
	f.want("extra.py", "(missing)")
	f.want("two.py", "brought by two\n")
	f.want("three.py", "brought by three\n") // not the solution
	f.want("debug.log", "ignored\n")
	if _, err := os.Stat(filepath.Join(f.dir, "gone")); !os.IsNotExist(err) {
		t.Errorf("a folder with only a Python cache should go: %v", err)
	}
	f.want(".env", "DB=blog\n")
	if got := f.git("show", kept+":app.py"); got != "mine" {
		t.Errorf("the branch %s holds app.py = %q", kept, got)
	}
	if got := f.git("show", kept+":extra.py"); got != "also mine" {
		t.Errorf("the branch %s holds extra.py = %q", kept, got)
	}
	if s := f.git("status", "--porcelain"); s != "" {
		t.Errorf("the tree should be clean, got:\n%s", s)
	}
}

func TestCatchUpInTheMiddleOfAMerge(t *testing.T) {
	f := setup(t)
	c := f.open(1)
	id := []string{"-c", "user.name=x", "-c", "user.email=x@x"}
	f.git("checkout", "-q", "-b", "other")
	f.write("app.py", "theirs\n")
	f.git(append(id, "commit", "-qam", "theirs")...)
	f.git("checkout", "-q", "main")
	f.write("app.py", "ours\n")
	f.git(append(id, "commit", "-qam", "ours")...)
	if exec.Command("git", append([]string{"-C", f.dir}, append(id, "merge", "other")...)...).Run() == nil {
		t.Fatal("the merge should conflict")
	}
	kept, _, err := c.CatchUp(context.Background(), f.steps[1])
	if err != nil {
		t.Fatal(err)
	}
	f.want("app.py", "start\n")
	if got := f.git("show", kept+":app.py"); !strings.Contains(got, "ours") {
		t.Errorf("the conflict was not kept: %q", got)
	}
}

func TestCatchUpWithoutARepository(t *testing.T) {
	for name, breakIt := range map[string]func(string) error{
		"deleted": func(d string) error { return os.RemoveAll(filepath.Join(d, ".git")) },
		"damaged": func(d string) error { return os.WriteFile(filepath.Join(d, ".git/HEAD"), []byte("?"), 0o644) },
	} {
		f := setup(t)
		c := f.open(1)
		f.write("app.py", "mine\n")
		if err := breakIt(f.dir); err != nil {
			t.Fatal(err)
		}
		kept, _, err := c.CatchUp(context.Background(), f.steps[1])
		if err != nil {
			t.Fatalf("%s: %v", name, err)
		}
		f.want("app.py", "start\n")
		raw, err := os.ReadFile(filepath.Join(f.svc.sb.Home, strings.TrimPrefix(kept, "~/"), "app.py"))
		if err != nil || string(raw) != "mine\n" {
			t.Errorf("%s: the old folder %s holds %q, %v", name, kept, raw, err)
		}
		if got := f.git("rev-list", "--count", "HEAD"); got != "1" {
			t.Errorf("%s: %s commits, want a new repository with 1", name, got)
		}
	}
}

func TestFiles(t *testing.T) {
	f := setup(t)
	c := f.open(1)
	f.write("new.py", "")
	f.write("debug.log", "")
	if err := os.Symlink("/etc/passwd", filepath.Join(f.dir, "link")); err != nil {
		t.Fatal(err)
	}
	if err := os.Remove(filepath.Join(f.dir, "old.py")); err != nil {
		t.Fatal(err)
	}
	got, err := c.Files(context.Background())
	if err != nil {
		t.Fatal(err)
	}
	if want := []string{".gitignore", "app.py", "new.py"}; !slices.Equal(got, want) {
		t.Errorf("Files = %v, want %v", got, want)
	}
}

func TestReadAndWriteStayInTheProject(t *testing.T) {
	f := setup(t)
	f.open(1)
	l := f.steps[0]
	if _, err := f.ws.Write(l, "app/new/file.py", "x"); err != nil {
		t.Fatal(err)
	}
	f.want("app/new/file.py", "x")
	for _, name := range []string{"../x", ".git/config", "/etc/passwd", ""} {
		if _, err := f.ws.Read(l, name); !errors.Is(err, workspace.ErrNotAllowed) {
			t.Errorf("Read(%q) = %v, want ErrNotAllowed", name, err)
		}
		if _, err := f.ws.Write(l, name, "x"); !errors.Is(err, workspace.ErrNotAllowed) {
			t.Errorf("Write(%q) = %v, want ErrNotAllowed", name, err)
		}
	}
	if err := os.Symlink("/etc/passwd", filepath.Join(f.dir, "link")); err != nil {
		t.Fatal(err)
	}
	if got, err := f.ws.Read(l, "link"); err == nil {
		t.Errorf("a link out of the home folder was read: %q", got.Content)
	}
	f.write("pic.png", "\x89PNG\xff\x00")
	if _, err := f.ws.Read(l, "pic.png"); !errors.Is(err, workspace.ErrNotText) {
		t.Errorf("a picture opened as text: %v", err)
	}
	if got, err := f.ws.Read(l, "later.py"); err != nil || !got.Missing {
		t.Errorf("a file still to be written: %+v, %v", got, err)
	}
	if mt := f.ws.MTimes(l, "app.py", "../x"); mt["app.py"] == 0 || len(mt) != 1 {
		t.Errorf("MTimes = %v", mt)
	}
}

func TestDatabaseName(t *testing.T) {
	for _, tc := range [][3]string{
		{"microblog", "", "microblog"}, {"microblog", "ann-2", "microblog_ann_2"}, {"microblog", `x";--`, "microblog_x_"},
	} {
		if got := databaseName(tc[0], tc[1]); got != tc[2] {
			t.Errorf("databaseName(%q, %q) = %q, want %q", tc[0], tc[1], got, tc[2])
		}
	}
	if n := databaseName("microblog", strings.Repeat("a", 90)); len(n) > 40 {
		t.Errorf("name too long: %d", len(n))
	}
}
