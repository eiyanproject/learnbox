package httpapi

import (
	"encoding/json"
	"net/http"
	"testing"
)

// A lesson with no tests can only be read. It is listed, but does not count
// towards the track's total, or the track could never reach 100%.
func TestReadingLessonsAreListedButNotCounted(t *testing.T) {
	h, _ := gameServer(t)
	w := do(t, h, "GET", "/api/tracks", "")
	var out struct {
		Tracks []struct {
			Total    int `json:"total"`
			Sections []struct {
				Total   int   `json:"total"`
				Lessons []any `json:"lessons"`
			} `json:"sections"`
		} `json:"tracks"`
	}
	if err := json.Unmarshal(w.Body.Bytes(), &out); err != nil || w.Code != http.StatusOK {
		t.Fatalf("tracks: %d %s", w.Code, w.Body)
	}
	tr := out.Tracks[0]
	if tr.Total != 2 || tr.Sections[0].Total != 2 {
		t.Errorf("total %d, first section %d; want 2 and 2", tr.Total, tr.Sections[0].Total)
	}
	if s := tr.Sections[1]; s.Total != 0 || len(s.Lessons) != 1 {
		t.Errorf("reading section: total %d with %d lessons; want 0 and 1", s.Total, len(s.Lessons))
	}
}
