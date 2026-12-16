package content

// Narration: a lesson's text as something to read aloud (the Listen player).
// It walks the same goldmark AST the page is rendered from, so there is no
// second Markdown parser, and raw HTML is never read. What is read:
//
//   - the title, then each "## " heading as "Section: <title>.", and smaller
//     headings as a short sentence;
//   - paragraphs, list items and quotes as written, links by their text;
//   - inline code with its symbols spoken (`&mut` is "ref mut");
//   - Chapter 0 tables row by row, "term: meaning.";
//   - code blocks never: a run of them is one line, "Code example: see the
//     page.", and so are other tables, drills and pictures.
//
// Sections follow the page's h2 headings, so the player can highlight the
// one being read; each is split into chunks of a few sentences, the unit
// audio is rendered and cached in.

import (
	"fmt"
	"regexp"
	"strings"
	"unicode"

	"github.com/yuin/goldmark/ast"
	east "github.com/yuin/goldmark/extension/ast"
	"github.com/yuin/goldmark/text"
)

// MaxChunk is the most characters one chunk holds: about 10-13 s of speech.
// Rendering memory grows with length: under the voice service's real unit,
// chunks of ~300 characters went past its 1000 MB cap and were killed.
const MaxChunk = 200

// FirstChunk is the most a section's first chunk holds. It is short so play
// starts within seconds: rendering runs at about real time on one core, so
// the wait for the first sound is about as long as the chunk itself.
const FirstChunk = 120

// NarrationVersion changes whenever the rules above change what is read, so
// cached audio made under the old rules is not reused.
const NarrationVersion = "1"

type Narration struct {
	Sections []NarrSection `json:"sections"`
}

type NarrSection struct {
	// Title is the heading's text; "" for the part before the first heading.
	Title string `json:"title"`
	// Heading is the index of this section's h2 among the page's h2s, or -1
	// for the part before the first one.
	Heading int `json:"heading"`
	// AfterRule: the section starts at the first <hr> after that h2, not at
	// the h2 itself. Lessons end Chapter 0 with a "---" rule and go on with
	// their introduction before the next heading.
	AfterRule bool `json:"after_rule,omitempty"`
	// Chapter0 marks the glossary section, which the player skips unless asked.
	Chapter0 bool     `json:"chapter0,omitempty"`
	Chunks   []string `json:"-"`
}

const codeLine = "Code example: see the page."

// Narrate turns a lesson's title and Markdown body into sections of chunks.
func Narrate(title, body string) (*Narration, error) {
	src := []byte(body)
	doc := md.Parser().Parse(text.NewReader(src))
	n := &narrator{src: src}
	n.open("", -1, false)
	n.unit(title)
	if err := ast.Walk(doc, n.visit); err != nil {
		return nil, err
	}
	n.flush()
	out := &Narration{}
	for _, s := range n.sections {
		if len(s.Chunks) > 0 { // a rule followed at once by a heading
			out.Sections = append(out.Sections, s)
		}
	}
	return out, nil
}

type narrator struct {
	src      []byte
	sections []NarrSection
	h2       int      // headings seen
	units    []string // sentences-ish of the open section, not yet chunked
	lastCode bool     // the last unit was the code line: a run gives one
}

func (n *narrator) open(title string, heading int, ch0 bool) {
	n.flush()
	n.sections = append(n.sections, NarrSection{Title: title, Heading: heading, Chapter0: ch0})
}

func (n *narrator) cur() *NarrSection { return &n.sections[len(n.sections)-1] }

// unit adds one piece of speech: cleaned, ended as a sentence.
func (n *narrator) unit(s string) {
	s = clean(s)
	if s == "" {
		return
	}
	n.lastCode = false
	n.units = append(n.units, endSentence(s))
}

func (n *narrator) note(s string) {
	if s == codeLine && n.lastCode {
		return
	}
	n.units = append(n.units, s)
	n.lastCode = s == codeLine
}

func (n *narrator) flush() {
	if len(n.sections) == 0 {
		return
	}
	n.cur().Chunks = append(n.cur().Chunks, chunk(n.units)...)
	n.units = nil
	n.lastCode = false
}

var ch0Heading = regexp.MustCompile(`(?i)^\s*Chapter 0\b`)

func (n *narrator) visit(node ast.Node, entering bool) (ast.WalkStatus, error) {
	if !entering {
		return ast.WalkContinue, nil
	}
	switch v := node.(type) {
	case *ast.Heading:
		t := n.inline(v)
		if v.Level <= 2 {
			n.open(clean(t), n.h2, ch0Heading.MatchString(t))
			n.h2++
			if t = clean(t); t != "" {
				n.units = append(n.units, "Section: "+endSentence(t))
			}
		} else {
			n.unit(t)
		}
		return ast.WalkSkipChildren, nil
	case *ast.FencedCodeBlock, *ast.CodeBlock:
		n.note(codeLine)
		return ast.WalkSkipChildren, nil
	case *ast.ThematicBreak:
		if c := n.cur(); c.Chapter0 {
			n.open("", c.Heading, false)
			n.cur().AfterRule = true
		}
		return ast.WalkSkipChildren, nil
	case *ast.HTMLBlock:
		return ast.WalkSkipChildren, nil
	case *east.Table:
		n.table(v)
		return ast.WalkSkipChildren, nil
	case *ast.Paragraph, *ast.TextBlock:
		t := n.inline(v)
		if m := drillMarker.FindStringSubmatch(strings.TrimSpace(t)); m != nil {
			n.note(drillLine(strings.Fields(m[1])))
		} else {
			n.unit(t)
		}
		return ast.WalkSkipChildren, nil
	}
	return ast.WalkContinue, nil
}

func drillLine(nums []string) string {
	if len(nums) == 1 {
		return "Drill " + nums[0] + ": see the page."
	}
	return "Drills " + strings.Join(nums[:len(nums)-1], ", ") + " and " + nums[len(nums)-1] + ": see the page."
}

// table reads a Chapter 0 table row by row; any other table is one line.
func (n *narrator) table(t *east.Table) {
	if !n.cur().Chapter0 {
		n.note("A table: see the page.")
		return
	}
	for row := t.FirstChild(); row != nil; row = row.NextSibling() {
		if _, ok := row.(*east.TableRow); !ok {
			continue // the header
		}
		var cells []string
		for c := row.FirstChild(); c != nil; c = c.NextSibling() {
			if s := clean(n.inline(c)); s != "" {
				cells = append(cells, s)
			}
		}
		if len(cells) == 0 {
			continue
		}
		if len(cells) == 1 {
			n.unit(cells[0])
		} else {
			n.unit(strings.TrimRight(cells[0], ".:") + ": " + strings.Join(cells[1:], ", "))
		}
	}
}

// inline is the speakable text of a block's inline children.
func (n *narrator) inline(parent ast.Node) string {
	var b strings.Builder
	var walk func(ast.Node)
	walk = func(p ast.Node) {
		for c := p.FirstChild(); c != nil; c = c.NextSibling() {
			switch v := c.(type) {
			case *ast.Text:
				b.Write(v.Segment.Value(n.src))
				if v.SoftLineBreak() || v.HardLineBreak() {
					b.WriteByte(' ')
				}
			case *ast.String:
				b.Write(v.Value)
			case *ast.CodeSpan:
				var raw strings.Builder
				for t := v.FirstChild(); t != nil; t = t.NextSibling() {
					if tx, ok := t.(*ast.Text); ok {
						raw.Write(tx.Segment.Value(n.src))
					}
				}
				b.WriteString(SpeakCode(raw.String()))
			case *ast.Image, *ast.RawHTML, *east.TaskCheckBox:
				// pictures are described on the page; raw HTML is never read
			case *ast.AutoLink:
				b.WriteString("a link")
			default:
				walk(c) // emphasis, links, strikethrough: their text
			}
		}
	}
	walk(parent)
	return b.String()
}

// Prose symbols worth saying as words.
var proseSymbols = strings.NewReplacer("→", " to ", "←", " from ", "≤", " at most ", "≥", " at least ",
	"×", " times ", "≠", " not equal to ", "·", ", ", "…", "...", " ", " ")

// clean drops what cannot be spoken in English (non-Latin script, stray
// Markdown) and tidies the spaces.
func clean(s string) string {
	s = proseSymbols.Replace(s)
	var b strings.Builder
	for _, r := range s {
		switch {
		case r < 0x250, unicode.IsPunct(r) && r < 0x3000, r == '’', r == '‘', r == '“', r == '”', r == '—', r == '–':
			b.WriteRune(r)
		case unicode.IsSpace(r):
			b.WriteByte(' ')
		}
	}
	s = strings.Join(strings.Fields(b.String()), " ")
	// Punctuation left floating by a dropped word ("closed 通行止め.").
	s = spaceBeforePunct.ReplaceAllString(s, "$1")
	s = strings.Trim(s, " ;,")
	if strings.Trim(s, ".,:;!?()[]'\"- ") == "" {
		return ""
	}
	return s
}

var spaceBeforePunct = regexp.MustCompile(` ([.,;:!?)])`)

// endSentence makes s end like a sentence, so the voice pauses after it.
func endSentence(s string) string {
	s = strings.TrimRight(s, " ;,")
	if s == "" {
		return s
	}
	last := s[len(s)-1]
	if last == ')' && len(s) > 1 && strings.ContainsRune(".!?", rune(s[len(s)-2])) {
		return s // "(... a function.)"
	}
	switch last {
	case '.', '!', '?', ':':
		return s
	}
	return s + "."
}

// chunk groups units into chunks of at most MaxChunk characters (FirstChunk
// for the first), splitting a long unit at sentence ends, then at commas,
// then at spaces.
func chunk(units []string) []string {
	var out []string
	cur := ""
	limit := func() int {
		if len(out) == 0 {
			return FirstChunk
		}
		return MaxChunk
	}
	add := func(s string) {
		switch {
		case cur == "":
			cur = s
		case len(cur)+1+len(s) <= limit():
			cur += " " + s
		default:
			out = append(out, cur)
			cur = s
		}
	}
	for _, u := range units {
		first := MaxChunk
		if len(out) == 0 && cur == "" {
			first = FirstChunk
		}
		for _, piece := range split(u, first) {
			add(piece)
		}
	}
	if cur != "" {
		out = append(out, cur)
	}
	return out
}

var sentenceEnd = regexp.MustCompile(`[.!?]\s+`)

var clauseEnd = regexp.MustCompile(`[,;:]\s+`)

// split cuts a unit into pieces no longer than first. Only the first piece
// needs to fit first: later ones go into later chunks, up to MaxChunk.
func split(u string, first int) []string {
	if len(u) <= first {
		return []string{u}
	}
	var out []string
	for _, s := range cutAfter(u, sentenceEnd) {
		lim := MaxChunk
		if len(out) == 0 {
			lim = first
		}
		if len(s) <= lim {
			out = append(out, s)
			continue
		}
		for _, p := range cutAfter(s, clauseEnd) {
			for {
				lim := MaxChunk
				if len(out) == 0 {
					lim = first
				}
				if len(p) <= lim {
					break
				}
				i := strings.LastIndexByte(p[:lim], ' ')
				if i <= 0 {
					i = lim
				}
				out = append(out, strings.TrimSpace(p[:i]))
				p = strings.TrimSpace(p[i:])
			}
			if p != "" {
				out = append(out, p)
			}
		}
	}
	return out
}

func cutAfter(s string, re *regexp.Regexp) []string {
	var out []string
	last := 0
	for _, m := range re.FindAllStringIndex(s, -1) {
		out = append(out, strings.TrimSpace(s[last:m[1]]))
		last = m[1]
	}
	if rest := strings.TrimSpace(s[last:]); rest != "" {
		out = append(out, rest)
	}
	return out
}

// codeWords is how inline code's symbols are said, longest first. Symbols not
// listed are dropped; letters and digits are kept.
var codeWords = []struct{ sym, say string }{
	{"&mut", " ref mut "}, {"->", " returns "}, {"=>", " to "}, {"::", " "},
	{"==", " equals "}, {"!=", " not equal to "}, {"<=", " at most "}, {">=", " at least "},
	{"+=", " plus equals "}, {"-=", " minus equals "}, {"*=", " times equals "}, {"/=", " divided by equals "},
	{"&&", " and "}, {"||", " or "}, {"...", " "}, {"..", " to "},
	{"&", " ref "}, {"=", " is "}, {"+", " plus "}, {"%", " percent "}, {"*", " star "},
	{"/", " slash "}, {"~", " home "}, {"$", " dollar "}, {"#", " hash "}, {"@", " at "},
	{"|", " pipe "}, {"^", " caret "}, {"\\", " backslash "}, {".", " dot "}, {"_", " "},
	{",", ", "}, {"?", " question mark "},
}

// SpeakCode says an inline code span in words: `split_once` is "split once",
// `Option<&str>` is "Option of ref str", `print()` is "print".
func SpeakCode(code string) string {
	code = strings.TrimSpace(code)
	if code == "" {
		return ""
	}
	if code == "()" {
		return "empty brackets"
	}
	code = strings.ReplaceAll(code, "()", "")
	var b strings.Builder
	for i := 0; i < len(code); {
		c := code[i]
		spaced := (i == 0 || code[i-1] == ' ') && (i+1 == len(code) || code[i+1] == ' ')
		switch {
		case c == '<' && spaced:
			b.WriteString(" less than ")
			i++
			continue
		case c == '>' && spaced:
			b.WriteString(" greater than ")
			i++
			continue
		case c == '<':
			b.WriteString(" of ")
			i++
			continue
		case c == '-' && i+1 < len(code) && (code[i+1] == '>' || code[i+1] == '='):
			// "->" and "-=": the table below says them
		case c == '-' && (i == 0 || code[i-1] == ' ' || code[i-1] == '-'):
			b.WriteString(" dash ")
			i++
			continue
		case c == '-' && i+1 < len(code) && code[i+1] == ' ':
			b.WriteString(" minus ")
			i++
			continue
		case c == '-':
			b.WriteByte(' ') // kebab-case
			i++
			continue
		case c == '!' && i+1 < len(code) && isWord(code[i+1]):
			b.WriteString(" not ")
			i++
			continue
		}
		matched := false
		for _, w := range codeWords {
			if strings.HasPrefix(code[i:], w.sym) {
				b.WriteString(w.say)
				i += len(w.sym)
				matched = true
				break
			}
		}
		if matched {
			continue
		}
		if isWord(c) || c == ' ' || c >= 0x80 {
			b.WriteByte(c)
		} else {
			b.WriteByte(' ') // brackets, quotes, ; : ! > and the rest
		}
		i++
	}
	out := strings.Join(strings.Fields(b.String()), " ")
	out = strings.TrimSuffix(strings.TrimSpace(out), ",")
	if out == "" {
		return "code"
	}
	return out
}

func isWord(c byte) bool {
	return c >= 'a' && c <= 'z' || c >= 'A' && c <= 'Z' || c >= '0' && c <= '9'
}

// String is for debugging and tests.
func (n *Narration) String() string {
	var b strings.Builder
	for i, s := range n.Sections {
		fmt.Fprintf(&b, "[%d %q h%d c0=%v]\n", i, s.Title, s.Heading, s.Chapter0)
		for _, c := range s.Chunks {
			fmt.Fprintf(&b, "  %s\n", c)
		}
	}
	return b.String()
}
