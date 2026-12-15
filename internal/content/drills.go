package content

// Practice drills (Rust Beginner). The hidden tests/drills.rs names them
// (drill_NN_name), the starter's src/drills.rs says what each asks: a
// "/// Drill N: <task>" line, optionally followed by "/// Uses: <what it
// practises>". The lesson text places each drill once with a line
// "::drill N [M ...]", which renders as an empty slot the page fills with
// that drill's editor.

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

var (
	drillTest     = regexp.MustCompile(`(?m)^fn drill_(\d+)_(\w+)\(`)
	drillTaskLine = regexp.MustCompile(`^\s*///\s*Drill (\d+):\s*(.*?)\s*$`)
	drillUsesLine = regexp.MustCompile(`^\s*///\s*Uses:\s*(.*?)\s*$`)
	drillFnLine   = regexp.MustCompile(`\bfn (\w+)\s*[<(]`)
	drillMarker   = regexp.MustCompile(`^::drill((?: +\d+)+) *$`)
	drillSlot     = regexp.MustCompile(`<p>::drill((?: +\d+)+) *</p>`)
)

// readDrills lists the drills in a lesson's tests/drills.rs, in order, with
// their task text from the starter, and checks the lesson text places each
// one exactly once.
func readDrills(l *Lesson) ([]Drill, error) {
	src, err := os.ReadFile(filepath.Join(l.TestsDir(), "drills.rs"))
	if err != nil {
		return nil, nil
	}
	var out []Drill
	seen := map[int]bool{}
	for _, m := range drillTest.FindAllStringSubmatch(string(src), -1) {
		n, _ := strconv.Atoi(m[1])
		if !seen[n] {
			seen[n] = true
			out = append(out, Drill{N: n, Name: strings.ReplaceAll(m[2], "_", " ")})
		}
	}
	if len(out) == 0 {
		return nil, nil
	}
	starter, err := os.ReadFile(filepath.Join(l.StarterDir(), "src", "drills.rs"))
	if err != nil {
		return nil, fmt.Errorf("drills: starter src/drills.rs: %w", err)
	}
	text := drillTexts(string(starter))
	for i := range out {
		t, ok := text[out[i].N]
		if !ok {
			return nil, fmt.Errorf("drills: drill %d is tested but has no \"/// Drill %d:\" line in starter/src/drills.rs", out[i].N, out[i].N)
		}
		out[i].Task, out[i].Uses = t[0], t[1]
	}
	if err := checkPlacement(l.Body, out); err != nil {
		return nil, err
	}
	return out, nil
}

// drillTexts maps each "/// Drill N:" in src to its task and uses text.
func drillTexts(src string) map[int][2]string {
	out := map[int][2]string{}
	lines := strings.Split(src, "\n")
	for i, line := range lines {
		m := drillTaskLine.FindStringSubmatch(line)
		if m == nil {
			continue
		}
		n, _ := strconv.Atoi(m[1])
		uses := ""
		if i+1 < len(lines) {
			if u := drillUsesLine.FindStringSubmatch(lines[i+1]); u != nil {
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

// DrillSignature lists each drill of a src/drills.rs as "N fn_name": the
// number from its "/// Drill N:" line and the first function after it. Two
// files with the same signature hold the same drills.
func DrillSignature(src []byte) []string {
	var out []string
	pending := ""
	for _, line := range strings.Split(string(src), "\n") {
		if m := drillTaskLine.FindStringSubmatch(line); m != nil {
			if pending != "" {
				out = append(out, pending+" ?")
			}
			pending = m[1]
			continue
		}
		if pending == "" {
			continue
		}
		if m := drillFnLine.FindStringSubmatch(line); m != nil {
			out = append(out, pending+" "+m[1])
			pending = ""
		}
	}
	if pending != "" {
		out = append(out, pending+" ?")
	}
	return out
}

// DrillsStale reports whether a learner's src/drills.rs no longer holds the
// starter's drills (renumbered, added, removed, or a marker line lost).
// Changed comments alone do not count.
func DrillsStale(learner, starter []byte) bool {
	return !slices.Equal(DrillSignature(learner), DrillSignature(starter))
}
