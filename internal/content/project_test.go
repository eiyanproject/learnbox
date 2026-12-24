package content

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func write(t *testing.T, root string, files map[string]string) {
	t.Helper()
	for name, body := range files {
		p := filepath.Join(root, filepath.FromSlash(name))
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(body), 0o644); err != nil {
			t.Fatal(err)
		}
	}
}

const track = "title: T\ngroup: projects\nsections:\n  - id: blog\n    title: Blog\n"

func step(title, order, more string) string {
	return "---\ntitle: " + title + "\norder: " + order + "\nproject: blog\n" + more + "---\ntext\n"
}

func TestProjectSteps(t *testing.T) {
	root := t.TempDir()
	write(t, root, map[string]string{
		"rp/track.yaml":                   track,
		"rp/_projects/blog/project.yaml":  "title: Blog\nport: 5000\ndatabase: {from: 2, migrate: [flask, db, upgrade]}\n",
		"rp/_projects/blog/code/a.txt":    "a",
		"rp/blog/z-first/lesson.md":       step("One", "1", "step: build\n"),
		"rp/blog/a-second/lesson.md":      step("Two", "2", "step: bug\nremove: [old.py]\n"),
		"rp/blog/m-third/lesson.md":       step("Three", "3", "step: read\n"),
		"rp/blog/m-third/starter/new.txt": "x",
	})
	lib, err := Load(root)
	if err != nil {
		t.Fatal(err)
	}
	third := lib.Lesson("rp/blog/m-third")
	p := lib.Project(third)
	if p == nil || len(p.Steps) != 3 || p.Port != 5000 {
		t.Fatalf("project = %+v", p)
	}
	before := p.Before(third)
	if len(before) != 2 || before[0].Title != "One" || before[1].Title != "Two" {
		t.Errorf("steps before the third are wrong: %v", before)
	}
	if p.Before(p.Steps[0]) != nil {
		t.Error("nothing comes before the first step")
	}
	if p.UsesDatabase(p.Steps[0]) || !p.UsesDatabase(p.Steps[1]) {
		t.Error("the database starts at step 2")
	}
}

func TestProjectMistakes(t *testing.T) {
	for name, tc := range map[string]struct{ lesson, want string }{
		"no such project": {"---\ntitle: One\nproject: shop\nstep: build\n---\n", "no project"},
		"no step kind":    {step("One", "1", ""), "step: must be one of"},
		"bad removal":     {step("One", "1", "step: bug\nremove: [../x]\n"), "bad file name"},
		"git's own file":  {step("One", "1", "step: bug\nfiles: [.git/config]\n"), "bad file name"},
		"step alone":      {"---\ntitle: One\nstep: bug\n---\n", "lesson with a project"},
	} {
		root := t.TempDir()
		write(t, root, map[string]string{
			"rp/track.yaml":                  track,
			"rp/_projects/blog/project.yaml": "title: Blog\n",
			"rp/blog/one/lesson.md":          tc.lesson,
		})
		_, err := Load(root)
		if err == nil || !strings.Contains(err.Error(), tc.want) || !strings.Contains(err.Error(), "rp/blog/one") {
			t.Errorf("%s: error = %v, want %q naming the lesson", name, err, tc.want)
		}
	}
}

func TestCleanName(t *testing.T) {
	for name, want := range map[string]bool{
		"app/models.py": true, ".env": true, ".gitignore": true, "a b.txt": true,
		"": false, "/etc/passwd": false, "../x": false, "a/../../x": false, "a//b": false,
		".git/config": false, "app/.GIT/x": false, "a\\b": false, "a\nb": false, "./a": false,
	} {
		if got := CleanName(name); got != want {
			t.Errorf("CleanName(%q) = %v, want %v", name, got, want)
		}
	}
}
