package content

import (
	"regexp"
	"strings"
	"testing"
)

// all is every chunk of every section, in order, joined by " | ".
func all(n *Narration) string {
	var out []string
	for _, s := range n.Sections {
		out = append(out, s.Chunks...)
	}
	return strings.Join(out, " | ")
}

func narrate(t *testing.T, body string) *Narration {
	t.Helper()
	n, err := Narrate("Hello, Python", body)
	if err != nil {
		t.Fatal(err)
	}
	return n
}

func TestNarrationStartsWithTheTitleAndSplitsAtH2(t *testing.T) {
	n := narrate(t, "Intro text.\n\n## First part\n\nOne.\n\n### A detail\n\nTwo.\n\n## Second part\n\nThree.\n")
	if len(n.Sections) != 3 {
		t.Fatalf("got %d sections, want 3: %+v", len(n.Sections), n.Sections)
	}
	if n.Sections[0].Title != "" || n.Sections[0].Heading != -1 {
		t.Errorf("intro = %+v", n.Sections[0])
	}
	if got := strings.Join(n.Sections[0].Chunks, " "); got != "Hello, Python. Intro text." {
		t.Errorf("intro chunks = %q", got)
	}
	if s := n.Sections[1]; s.Title != "First part" || s.Heading != 0 || strings.Join(s.Chunks, " ") != "Section: First part. One. A detail. Two." {
		t.Errorf("first = %+v", s)
	}
	if s := n.Sections[2]; s.Heading != 1 || strings.Join(s.Chunks, " ") != "Section: Second part. Three." {
		t.Errorf("second = %+v", s)
	}
}

func TestNarrationNeverReadsCodeBlocks(t *testing.T) {
	n := narrate(t, "Write this:\n\n```python\nprint(\"secret_code\")\n```\n\n```output\nsecret_output\n```\n\nThen run it.\n\n    indented_code()\n")
	got := all(n)
	for _, bad := range []string{"secret", "indented"} {
		if strings.Contains(got, bad) {
			t.Errorf("code read aloud: %q", got)
		}
	}
	// A run of blocks gives one line, not one per block.
	if c := strings.Count(got, "Code example: see the page."); c != 2 {
		t.Errorf("got %d code lines, want 2 (one per run): %q", c, got)
	}
	if !strings.Contains(got, "Write this: Code example: see the page. Then run it.") {
		t.Errorf("got %q", got)
	}
}

func TestNarrationReadsInlineCodeWithSymbols(t *testing.T) {
	cases := map[string]string{
		"`split_once`":             "split once",
		"`print()`":                "print",
		"`&mut self`":              "ref mut self",
		"`fn f() -> u8`":           "fn f returns u8",
		"`Option<&str>`":           "Option of ref str",
		"`a < b`":                  "a less than b",
		"`x == 3`":                 "x equals 3",
		"`x = 3`":                  "x is 3",
		"`n += 1`":                 "n plus equals 1",
		"`println!`":               "println",
		"`io::Result<String>`":     "io Result of String",
		"`self.name`":              "self dot name",
		"`~/learn/.reset-backups`": "home slash learn slash dot reset backups",
		"`ls -la`":                 "ls dash la",
		"`a && b || !c`":           "a and b or not c",
		"`()`":                     "empty brackets",
	}
	for src, want := range cases {
		got := strings.Join(narrate(t, "Use "+src+" here.").Sections[0].Chunks, " ")
		if got != "Hello, Python. Use "+want+" here." {
			t.Errorf("%s: got %q, want %q", src, got, want)
		}
	}
}

func TestNarrationReadsChapterZeroRowsAndMarksIt(t *testing.T) {
	n := narrate(t, "## Chapter 0: the words in this lesson\n\nIntro line.\n\n| Term | Meaning |\n|---|---|\n| **program** | a set of instructions |\n| **`.py` file** | a Python file |\n\n## Next\n\nBody.\n")
	c0 := n.Sections[1]
	if !c0.Chapter0 || n.Sections[2].Chapter0 {
		t.Fatalf("chapter0 flags: %+v", n.Sections)
	}
	got := strings.Join(c0.Chunks, " ")
	want := "Section: Chapter 0: the words in this lesson. Intro line. program: a set of instructions. dot py file: a Python file."
	if got != want {
		t.Errorf("got  %q\nwant %q", got, want)
	}
}

func TestNarrationEndsChapterZeroAtARule(t *testing.T) {
	n := narrate(t, "## Chapter 0: words\n\n| Term | Meaning |\n|---|---|\n| **x** | y |\n\n---\n\nThe real intro.\n\n## Next\n\nBody (a note.)\n")
	if len(n.Sections) != 4 {
		t.Fatalf("got %d sections:\n%s", len(n.Sections), n)
	}
	intro := n.Sections[2]
	if intro.Chapter0 || !intro.AfterRule || intro.Heading != 0 || strings.Join(intro.Chunks, " ") != "The real intro." {
		t.Errorf("after the rule: %+v", intro)
	}
	if got := strings.Join(n.Sections[3].Chunks, " "); got != "Section: Next. Body (a note.)" {
		t.Errorf("got %q", got)
	}
}

func TestNarrationSkipsOtherTablesAndDrillsAndImages(t *testing.T) {
	n := narrate(t, "| a | b |\n|---|---|\n| hidden_cell | x |\n\n::drill 2\n\n::drill 3 4\n\n![a road sign](https://x/y.svg) See [the docs](https://example.com).\n")
	got := all(n)
	for _, want := range []string{"A table: see the page.", "Drill 2: see the page.", "Drills 3 and 4: see the page.", "See the docs."} {
		if !strings.Contains(got, want) {
			t.Errorf("missing %q in %q", want, got)
		}
	}
	for _, bad := range []string{"hidden_cell", "road sign", "https"} {
		if strings.Contains(got, bad) {
			t.Errorf("%q read aloud: %q", bad, got)
		}
	}
}

func TestNarrationDropsRawHTMLAndNonLatinScript(t *testing.T) {
	got := all(narrate(t, "<div>raw block</div>\n\nKeep <b>this</b> text. Road closed 通行止め here.\n"))
	if strings.Contains(got, "raw block") || strings.Contains(got, "通") || strings.Contains(got, "<b>") {
		t.Errorf("got %q", got)
	}
	if !strings.Contains(got, "Keep this text. Road closed here.") {
		t.Errorf("got %q", got)
	}
}

func TestNarrationListsEndEachItemAsASentence(t *testing.T) {
	got := all(narrate(t, "You can:\n\n- run a file;\n- write `print()` calls\n- fix it → done\n"))
	if !strings.Contains(got, "You can: run a file. write print calls. fix it to done.") {
		t.Errorf("got %q", got)
	}
}

func TestNarrationChunksStayShortAndInsideASection(t *testing.T) {
	long := strings.Repeat("This sentence is here to make the paragraph long enough. ", 30)
	n := narrate(t, long+"\n\n## Two\n\nShort.\n")
	if len(n.Sections) != 2 {
		t.Fatalf("sections: %d", len(n.Sections))
	}
	if len(n.Sections[0].Chunks) < 3 {
		t.Errorf("a %d-char paragraph made %d chunks", len(long), len(n.Sections[0].Chunks))
	}
	for _, s := range n.Sections {
		for i, c := range s.Chunks {
			if len(c) > MaxChunk || strings.TrimSpace(c) == "" || i == 0 && len(c) > FirstChunk {
				t.Errorf("chunk %d of %d chars: %q", i, len(c), c)
			}
		}
	}
}

// Every lesson and quiz topic in content/ narrates, and no line of any code
// block is read aloud.
func TestNarrationCoversAllContent(t *testing.T) {
	lib, err := Load("../../content")
	if err != nil {
		t.Fatal(err)
	}
	fence := regexp.MustCompile("(?ms)^[ \t]*```[^\n]*\n(.*?)^[ \t]*```")
	lessons, chunks := 0, 0
	for _, tr := range lib.Tracks {
		for _, s := range tr.Sections {
			for _, l := range s.Lessons {
				n, err := Narrate(l.Title, l.Body)
				if err != nil {
					t.Errorf("%s: %v", l.ID(), err)
					continue
				}
				lessons++
				var text []string
				for _, sec := range n.Sections {
					if len(sec.Chunks) == 0 {
						t.Errorf("%s: section %q has no chunks", l.ID(), sec.Title)
					}
					for i, c := range sec.Chunks {
						chunks++
						if len(c) > MaxChunk || strings.TrimSpace(c) == "" || i == 0 && len(c) > FirstChunk {
							t.Errorf("%s: bad chunk (%d chars) %q", l.ID(), len(c), c)
						}
					}
					text = append(text, sec.Chunks...)
				}
				joined := strings.Join(text, " ")
				for _, m := range fence.FindAllStringSubmatch(l.Body, -1) {
					for _, line := range strings.Split(m[1], "\n") {
						line = strings.TrimSpace(line)
						// Long, code-looking lines only: short ones ("4", "ok")
						// can appear in prose by coincidence.
						if len(line) >= 24 && strings.ContainsAny(line, "(=;{") && strings.Contains(joined, line) {
							t.Errorf("%s: code line read aloud: %q", l.ID(), line)
						}
					}
				}
			}
		}
	}
	if lessons < 300 {
		t.Errorf("only %d lessons narrated", lessons)
	}
	t.Logf("%d lessons, %d chunks", lessons, chunks)
}
