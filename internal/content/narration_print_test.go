package content

import (
	"os"
	"testing"
)

// LBX_NARRATE=<lesson id> go test -run NarrationPrint prints that lesson's narration.
func TestNarrationPrint(t *testing.T) {
	id := os.Getenv("LBX_NARRATE")
	if id == "" {
		t.Skip("set LBX_NARRATE to a lesson id")
	}
	lib, err := Load("../../content")
	if err != nil {
		t.Fatal(err)
	}
	l := lib.Lesson(id)
	if l == nil {
		t.Fatalf("no lesson %s", id)
	}
	n, err := Narrate(l.Title, l.Body)
	if err != nil {
		t.Fatal(err)
	}
	t.Log("\n" + n.String())
}
