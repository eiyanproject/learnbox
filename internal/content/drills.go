package content

// Practice drills, for Rust and Python. The hidden tests name them
// (Rust: fn drill_NN_name in tests/drills.rs; Python: def
// test_drill_NN_name in tests/test_drills.py), and the starter's drill file
// (src/drills.rs, or drills.py) says what each asks: a "Drill N: <task>"
// comment line ("/// " in Rust, "# " in Python), optionally followed by a
// "Uses: <what it practises>" line. The lesson text places each drill once
// with a line "::drill N [M ...]", which renders as an empty slot the page
// fills with that drill's editor.

import (
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"regexp"
	"slices"
	"strconv"
	"strings"
)

// Drill is one practice drill: the tests named drill_NN_name.
type Drill struct {
	N    int    `json:"n"`
	Name string `json:"name"`
	Task string `json:"task"`
	Uses string `json:"uses,omitempty"`
}

// drillSyntax is how one language writes its drills.
type drillSyntax struct {
	file  string         // the learner's drill file, relative to the workspace
	tests string         // the hidden tests' file, in tests/
	test  *regexp.Regexp // a drill's test: number, name
	task  *regexp.Regexp // the "Drill N:" line: number, task
	uses  *regexp.Regexp // the "Uses:" line after it
	fn    *regexp.Regexp // the drill's function (or class) name
}

var drillSyntaxes = map[string]drillSyntax{
	"rust": {
		file:  "src/drills.rs",
		tests: "drills.rs",
		test:  regexp.MustCompile(`(?m)^fn drill_(\d+)_(\w+)\(`),
		task:  regexp.MustCompile(`^\s*///\s*Drill (\d+):\s*(.*?)\s*$`),
		uses:  regexp.MustCompile(`^\s*///\s*Uses:\s*(.*?)\s*$`),
		fn:    regexp.MustCompile(`\bfn (\w+)\s*[<(]`),
	},
	"python": {
		file:  "drills.py",
		tests: "test_drills.py",
		test:  regexp.MustCompile(`(?m)^def test_drill_(\d+)_(\w+)\(`),
		task:  regexp.MustCompile(`^\s*#\s*Drill (\d+):\s*(.*?)\s*$`),
		uses:  regexp.MustCompile(`^\s*#\s*Uses:\s*(.*?)\s*$`),
		fn:    regexp.MustCompile(`\b(?:def|class) (\w+)\s*[(:\[]`),
	},
}

// DrillFile is where a language keeps its drills in the workspace (and in
// starter/ and solution/), or "" when the language has no drills.
func DrillFile(lang string) string { return drillSyntaxes[lang].file }

// DrillTests is the hidden tests' file name in tests/, or "".
func DrillTests(lang string) string { return drillSyntaxes[lang].tests }

var (
	drillMarker = regexp.MustCompile(`^::drill((?: +\d+)+) *$`)
	drillSlot   = regexp.MustCompile(`<p>::drill((?: +\d+)+) *</p>`)
)

// readDrills lists the drills in a lesson's hidden drill tests, in order,
// with their task text from the starter, and checks the lesson text places
// each one exactly once.
// The language is not known yet when a lesson is read, so the hidden test
// file that exists says which syntax the drills use.
func readDrills(l *Lesson) ([]Drill, error) {
	var syn drillSyntax
	var src []byte
	for _, lang := range []string{"rust", "python"} {
		raw, err := os.ReadFile(filepath.Join(l.TestsDir(), drillSyntaxes[lang].tests))
		if err == nil {
			syn, src = drillSyntaxes[lang], raw
			break
		}
	}
	if src == nil {
		return nil, nil
	}
	var out []Drill
	seen := map[int]bool{}
	for _, m := range syn.test.FindAllStringSubmatch(string(src), -1) {
		n, _ := strconv.Atoi(m[1])
		if !seen[n] {
			seen[n] = true
			out = append(out, Drill{N: n, Name: strings.ReplaceAll(m[2], "_", " ")})
		}
	}
	if len(out) == 0 {
		return nil, nil
	}
	starter, err := os.ReadFile(filepath.Join(l.StarterDir(), filepath.FromSlash(syn.file)))
	if err != nil {
		return nil, fmt.Errorf("drills: starter %s: %w", syn.file, err)
	}
	text := syn.texts(string(starter))
	for i := range out {
		t, ok := text[out[i].N]
		if !ok {
			return nil, fmt.Errorf("drills: drill %d is tested but has no \"Drill %d:\" line in starter/%s", out[i].N, out[i].N, syn.file)
		}
		out[i].Task, out[i].Uses = t[0], t[1]
	}
	if err := checkPlacement(l.Body, out); err != nil {
		return nil, err
	}
	l.DrillFile = syn.file
	return out, nil
}

// texts maps each "Drill N:" line in src to its task and uses text.
func (syn drillSyntax) texts(src string) map[int][2]string {
	out := map[int][2]string{}
	lines := strings.Split(src, "\n")
	for i, line := range lines {
		m := syn.task.FindStringSubmatch(line)
		if m == nil {
			continue
		}
		n, _ := strconv.Atoi(m[1])
		uses := ""
		if i+1 < len(lines) {
			if u := syn.uses.FindStringSubmatch(lines[i+1]); u != nil {
				uses = u[1]
			}
		}
		out[n] = [2]string{m[2], uses}
	}
	return out
}

// drillMarkers lists the drill numbers placed by "::drill" lines in body,
// in order, skipping fenced code blocks. A marker needs a blank line on each
// side: glued to a paragraph, Markdown folds it into that paragraph and no
// slot is rendered.
func drillMarkers(body string) ([]int, error) {
	var out []int
	fence := ""
	lines := strings.Split(body, "\n")
	blank := func(i int) bool { return i < 0 || i >= len(lines) || strings.TrimSpace(lines[i]) == "" }
	for i, line := range lines {
		trim := strings.TrimSpace(line)
		if fence != "" {
			if strings.HasPrefix(trim, fence) {
				fence = ""
			}
			continue
		}
		if strings.HasPrefix(trim, "```") || strings.HasPrefix(trim, "~~~") {
			fence = trim[:3]
			continue
		}
		m := drillMarker.FindStringSubmatch(strings.TrimRight(line, "\r"))
		if m == nil {
			continue
		}
		if !blank(i-1) || !blank(i+1) {
			return nil, fmt.Errorf("lesson.md: %q needs a blank line before and after it", strings.TrimSpace(line))
		}
		for _, f := range strings.Fields(m[1]) {
			n, _ := strconv.Atoi(f)
			out = append(out, n)
		}
	}
	return out, nil
}

// checkPlacement requires every drill to be placed exactly once, and only
// drills that exist.
func checkPlacement(body string, drills []Drill) error {
	markers, err := drillMarkers(body)
	if err != nil {
		return fmt.Errorf("drills: %w", err)
	}
	placed := map[int]int{}
	var errs []error
	for _, n := range markers {
		placed[n]++
		if !slices.ContainsFunc(drills, func(d Drill) bool { return d.N == n }) {
			errs = append(errs, fmt.Errorf("lesson.md places drill %d, which the lesson does not have", n))
		}
	}
	for _, d := range drills {
		switch placed[d.N] {
		case 0:
			errs = append(errs, fmt.Errorf("lesson.md never places drill %d: add a \"::drill %d\" line", d.N, d.N))
		case 1:
		default:
			errs = append(errs, fmt.Errorf("lesson.md places drill %d %d times", d.N, placed[d.N]))
		}
	}
	if len(errs) > 0 {
		return fmt.Errorf("drills: %w", errors.Join(errs...))
	}
	return nil
}

// drillSlots turns each rendered "::drill" paragraph into the empty slot the
// page fills. Only digits and spaces reach the attribute.
func drillSlots(html string) string {
	return drillSlot.ReplaceAllStringFunc(html, func(p string) string {
		nums := strings.Fields(drillSlot.FindStringSubmatch(p)[1])
		return `<div class="drill-slot" data-drills="` + strings.Join(nums, " ") + `"></div>`
	})
}

// DrillSignature lists each drill of a drill file as "N fn_name": the
// number from its "Drill N:" line and the first function after it. Two
// files with the same signature hold the same drills.
func DrillSignature(lang string, src []byte) []string {
	syn, ok := drillSyntaxes[lang]
	if !ok {
		return nil
	}
	var out []string
	pending := ""
	for _, line := range strings.Split(string(src), "\n") {
		if m := syn.task.FindStringSubmatch(line); m != nil {
			if pending != "" {
				out = append(out, pending+" ?")
			}
			pending = m[1]
			continue
		}
		if pending == "" {
			continue
		}
		if m := syn.fn.FindStringSubmatch(line); m != nil {
			out = append(out, pending+" "+m[1])
			pending = ""
		}
	}
	if pending != "" {
		out = append(out, pending+" ?")
	}
	return out
}

// DrillsStale reports whether a learner's drill file no longer holds the
// starter's drills (renumbered, added, removed, or a marker line lost).
// Changed comments alone do not count.
func DrillsStale(lang string, learner, starter []byte) bool {
	return !slices.Equal(DrillSignature(lang, learner), DrillSignature(lang, starter))
}
