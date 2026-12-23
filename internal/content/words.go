package content

import (
	"fmt"
	"os"
	"regexp"
	"strings"
)

// WordsFile is a track's shared word list: the words its lessons use again and
// again, with what they mean. Every lesson and quiz topic of the track shows
// those meanings on hover, on top of its own Chapter 0, which wins when both
// explain the same word.
const WordsFile = "words.md"

var (
	wordsRow  = regexp.MustCompile(`^\|.*\|\s*$`)
	wordsRule = regexp.MustCompile(`^\|[\s:|-]+\|\s*$`)
	wordsBold = regexp.MustCompile(`\*\*(.+?)\*\*`)
	wordsCode = regexp.MustCompile("`([^`]+)`")
)

// loadWords reads a word list and renders it. No file means no shared words.
// A row that would silently do nothing - no meaning, no word, or a word that
// an earlier row already explains - stops the service from starting.
func loadWords(path string) (string, error) {
	raw, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return "", nil
	}
	if err != nil {
		return "", err
	}
	text := strings.ReplaceAll(string(raw), "\r\n", "\n")
	seen := map[string]int{}
	lines := strings.Split(text, "\n")
	for i, line := range lines {
		header := i+1 < len(lines) && wordsRule.MatchString(lines[i+1])
		if !wordsRow.MatchString(line) || wordsRule.MatchString(line) || header {
			continue
		}
		cells := strings.Split(strings.ReplaceAll(strings.Trim(strings.TrimSpace(line), "|"), `\|`, "\x00"), "|")
		if len(cells) != 2 || strings.TrimSpace(cells[1]) == "" {
			return "", fmt.Errorf("%s:%d: a row needs a word and its meaning", path, i+1)
		}
		words := wordsBold.FindAllStringSubmatch(cells[0], -1)
		code := len(words) == 0
		if code {
			words = wordsCode.FindAllStringSubmatch(cells[0], -1)
		}
		if len(words) == 0 {
			return "", fmt.Errorf("%s:%d: write the word **bold**, or in backticks for code", path, i+1)
		}
		for _, w := range words {
			key := "`" + w[1]
			if !code {
				key = strings.ToLower(w[1])
			}
			if first, dup := seen[key]; dup {
				return "", fmt.Errorf("%s:%d: %q is already explained on line %d", path, i+1, w[1], first)
			}
			seen[key] = i + 1
		}
	}
	if len(seen) == 0 {
		return "", fmt.Errorf("%s: no words in it", path)
	}
	return RenderMarkdown(text)
}
