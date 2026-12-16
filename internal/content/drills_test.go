package content

import (
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"
)

const starterDrills = "// Practice drills.\n\n" +
	"/// Drill 1: `plus_one(4)` is `5`\n/// Uses: the last expression\npub fn plus_one(n: i32) -> i32 {\n    todo!()\n}\n\n" +
	"/// Drill 2: `area(3, 4)` is `12`\npub fn area(w: i32, h: i32) -> i32 {\n    todo!()\n}\n\n" +
	"/// Drill 3: `hello()` is `\"hello\"`\npub fn hello() -> String {\n    todo!()\n}\n"

const testDrills = "include!(\"../src/drills.rs\");\n\n" +
	"#[test]\nfn drill_01_plus_one() {}\n\n#[test]\nfn drill_02_area() {}\n\n#[test]\nfn drill_03_hello() {}\n"

// drillLesson writes a lesson with three drills and the given body.
func drillLesson(t *testing.T, body string) string {
	t.Helper()
	dir := t.TempDir()
	write := func(rel, s string) {
		p := filepath.Join(dir, filepath.FromSlash(rel))
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(s), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	write("lesson.md", "---\ntitle: Drills\nfiles: [src/drills.rs]\n---\n"+body)
	write("starter/src/drills.rs", starterDrills)
	write("tests/drills.rs", testDrills)
	return dir
}

const placedBody = "## One\n\n::drill 1\n\n## Two\n\n::drill 2 3\n"

func TestDrillTextFromStarter(t *testing.T) {
	l, err := loadLesson(drillLesson(t, placedBody))
	if err != nil {
		t.Fatal(err)
	}
	want := Drill{N: 1, Name: "plus one", Task: "`plus_one(4)` is `5`", Uses: "the last expression"}
	if len(l.Drills) != 3 || l.Drills[0] != want {
		t.Fatalf("drills = %+v, want first %+v", l.Drills, want)
	}
}

func TestDrillNoUsesLine(t *testing.T) {
	l, err := loadLesson(drillLesson(t, placedBody))
	if err != nil {
		t.Fatal(err)
	}
	if l.Drills[1].Task != "`area(3, 4)` is `12`" || l.Drills[1].Uses != "" {
		t.Fatalf("drill 2 = %+v", l.Drills[1])
	}
}

func TestDrillPlacement(t *testing.T) {
	if _, err := loadLesson(drillLesson(t, placedBody)); err != nil {
		t.Fatal(err)
	}
}

func TestDrillMarkerInCodeBlockIgnored(t *testing.T) {
	body := placedBody + "\n```text\n::drill 1\n```\n"
	if _, err := loadLesson(drillLesson(t, body)); err != nil {
		t.Fatalf("a marker inside a code block counted: %v", err)
	}
}

func TestDrillPlacementErrors(t *testing.T) {
	for name, tc := range map[string]struct{ body, want string }{
		"unplaced": {"::drill 1\n\n::drill 2\n", "drill 3"},
		"unknown":  {placedBody + "\n::drill 9\n", "drill 9"},
		"twice":    {placedBody + "\n::drill 1\n", "drill 1"},
	} {
		t.Run(name, func(t *testing.T) {
			dir := drillLesson(t, tc.body)
			_, err := loadLesson(dir)
			if err == nil {
				t.Fatal("loaded, want an error")
			}
			if !strings.Contains(err.Error(), dir) || !strings.Contains(err.Error(), tc.want) {
				t.Fatalf("error %q should name %s and %q", err, dir, tc.want)
			}
		})
	}
}

func TestDrillMarkerRenders(t *testing.T) {
	out, err := RenderMarkdown("Text.\n\n::drill 4 5\n\nMore.")
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(out, `<div class="drill-slot" data-drills="4 5"></div>`) || strings.Contains(out, "::drill") {
		t.Fatalf("rendered %q", out)
	}
}

func TestDrillSignature(t *testing.T) {
	got := DrillSignature("rust", []byte(starterDrills))
	want := []string{"1 plus_one", "2 area", "3 hello"}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
}

func TestDrillsStale(t *testing.T) {
	starter := []byte(starterDrills)
	for name, tc := range map[string]struct {
		learner string
		want    bool
	}{
		"old comments kept": {strings.ReplaceAll(strings.ReplaceAll(starterDrills, "/// Uses: the last expression\n", ""), "// Practice drills.", "// Old intro."), false},
		"renumbered":        {strings.NewReplacer("Drill 2:", "Drill 3:", "Drill 3:", "Drill 2:").Replace(starterDrills), true},
		"drill added":       {starterDrills + "\n/// Drill 4: x\npub fn four() {}\n", true},
		"marker deleted":    {strings.Replace(starterDrills, "/// Drill 2: `area(3, 4)` is `12`\n", "", 1), true},
	} {
		t.Run(name, func(t *testing.T) {
			if got := DrillsStale("rust", []byte(tc.learner), starter); got != tc.want {
				t.Fatalf("DrillsStale = %v, want %v", got, tc.want)
			}
		})
	}
}

func TestDrillMarkerNeedsBlankLines(t *testing.T) {
	// Glued to the paragraph above, goldmark folds the marker into it and
	// no slot is rendered: the drill would silently vanish from the page.
	dir := drillLesson(t, "## One\nSome text.\n::drill 1\n\n::drill 2 3\n")
	_, err := loadLesson(dir)
	if err == nil || !strings.Contains(err.Error(), "blank line") {
		t.Fatalf("err = %v, want a blank-line error", err)
	}
}

const pyStarterDrills = "# Practice drills.\n\n" +
	"# Drill 1: `plus_one(4)` returns `5`\n# Uses: `return`\ndef plus_one(n):\n    ...\n\n\n" +
	"# Drill 2: `area(3, 4)` returns `12`\ndef area(w, h):\n    ...\n\n\n" +
	"# Drill 3: `hello()` returns `\"hello\"`\ndef hello():\n    ...\n"

const pyTestDrills = "import drills\n\n\n" +
	"def test_drill_01_plus_one():\n    pass\n\n\ndef test_drill_02_area():\n    pass\n\n\ndef test_drill_03_hello():\n    pass\n"

// pyDrillLesson writes a Python lesson with three drills and the given body.
func pyDrillLesson(t *testing.T, body string) string {
	t.Helper()
	dir := t.TempDir()
	for rel, s := range map[string]string{
		"lesson.md":            "---\ntitle: Drills\nfiles: [drills.py, task.py]\n---\n" + body,
		"starter/drills.py":    pyStarterDrills,
		"tests/test_drills.py": pyTestDrills,
		"tests/test_task.py":   "def test_task():\n    pass\n",
	} {
		p := filepath.Join(dir, filepath.FromSlash(rel))
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(s), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	return dir
}

func TestPythonDrills(t *testing.T) {
	l, err := loadLesson(pyDrillLesson(t, placedBody))
	if err != nil {
		t.Fatal(err)
	}
	want := Drill{N: 1, Name: "plus one", Task: "`plus_one(4)` returns `5`", Uses: "`return`"}
	if len(l.Drills) != 3 || l.Drills[0] != want || l.Drills[1].Uses != "" {
		t.Fatalf("drills = %+v, want first %+v", l.Drills, want)
	}
	if l.DrillFile != "drills.py" {
		t.Fatalf("DrillFile = %q, want drills.py", l.DrillFile)
	}
	if _, err := loadLesson(pyDrillLesson(t, "::drill 1\n")); err == nil || !strings.Contains(err.Error(), "drill 2") {
		t.Fatalf("unplaced Python drills: err = %v", err)
	}
}

func TestPythonDrillSignature(t *testing.T) {
	got := DrillSignature("python", []byte(pyStarterDrills))
	want := []string{"1 plus_one", "2 area", "3 hello"}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("got %v, want %v", got, want)
	}
	renumbered := strings.NewReplacer("Drill 2:", "Drill 3:", "Drill 3:", "Drill 2:").Replace(pyStarterDrills)
	if !DrillsStale("python", []byte(renumbered), []byte(pyStarterDrills)) {
		t.Fatal("renumbered Python drills not stale")
	}
	if DrillsStale("python", []byte(strings.Replace(pyStarterDrills, "# Practice drills.", "# Old intro.", 1)), []byte(pyStarterDrills)) {
		t.Fatal("a changed comment made Python drills stale")
	}
}

func TestRustLessonDrillFile(t *testing.T) {
	l, err := loadLesson(drillLesson(t, placedBody))
	if err != nil {
		t.Fatal(err)
	}
	if l.DrillFile != "src/drills.rs" {
		t.Fatalf("DrillFile = %q, want src/drills.rs", l.DrillFile)
	}
}
