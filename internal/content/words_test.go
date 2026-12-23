package content

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const wordsHead = "| Term | Meaning |\n|---|---|\n"

func writeWords(t *testing.T, body string) string {
	t.Helper()
	p := filepath.Join(t.TempDir(), WordsFile)
	if err := os.WriteFile(p, []byte(body), 0o644); err != nil {
		t.Fatal(err)
	}
	return p
}

func TestLoadWords(t *testing.T) {
	html, err := loadWords(writeWords(t, wordsHead+"| **lock**, **mutex** | a gate |\n| `a \\| b` | either |\n"))
	if err != nil {
		t.Fatal(err)
	}
	for _, want := range []string{"<strong>lock</strong>", "<td>a gate</td>", "<code>a | b</code>"} {
		if !strings.Contains(html, want) {
			t.Errorf("no %s in %s", want, html)
		}
	}
}

func TestNoWordsFileIsFine(t *testing.T) {
	if html, err := loadWords(filepath.Join(t.TempDir(), WordsFile)); html != "" || err != nil {
		t.Errorf("got %q, %v; want nothing", html, err)
	}
}

func TestLoadWordsRefusesDeadRows(t *testing.T) {
	for name, c := range map[string]struct{ body, want string }{
		"no meaning":  {wordsHead + "| **lock** | |\n", ":3: a row needs"},
		"no word":     {wordsHead + "| lock | a gate |\n", ":3: write the word"},
		"twice":       {wordsHead + "| **lock** | a gate |\n| **Lock** | a door |\n", ":4: \"Lock\" is already explained on line 3"},
		"empty":       {"# Words\n", "no words"},
		"header only": {wordsHead, "no words"},
	} {
		if _, err := loadWords(writeWords(t, c.body)); err == nil || !strings.Contains(err.Error(), c.want) {
			t.Errorf("%s: got %v, want %q", name, err, c.want)
		}
	}
}

// The repo's own lists load, and every track has one.
func TestEveryTrackHasWords(t *testing.T) {
	lib, err := Load("../../content")
	if err != nil {
		t.Fatal(err)
	}
	for _, tr := range lib.Tracks {
		if tr.WordsHTML == "" {
			t.Errorf("%s has no %s", tr.Lang, WordsFile)
		}
	}
}
