package httpapi

// The Listen player's routes: a lesson's narration (sections and the cache
// keys of their chunks), and each chunk's audio. The text itself never
// leaves the server and is never taken from the client: the audio route
// re-derives it from the lesson, so the sidecar only ever reads lesson text.

import (
	"context"
	"errors"
	"mime"
	"net/http"
	"os"
	"strconv"
	"time"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/tts"
)

const (
	listenOff       = "Listening is turned off on this server."
	listenBilingual = "Listening is English only for now. This track's text is in Japanese too, so it isn't read aloud."
)

// The Listen background loop is web/public/listen/lofi-bed.opus. Go's own
// table has no .opus, and Safari will not play audio served as
// application/octet-stream.
func init() { _ = mime.AddExtensionType(".opus", "audio/ogg") }

type narrationChunk struct {
	Key   string `json:"key"`
	Chars int    `json:"chars"`
}

type narrationSection struct {
	content.NarrSection
	Chunks []narrationChunk `json:"chunks"`
}

func (s *Server) listenRoutes(m *http.ServeMux, lessonPath string) {
	m.HandleFunc("GET "+lessonPath+"/narration", s.narration)
	m.HandleFunc("GET "+lessonPath+"/audio/{s}/{c}", s.audio)
}

// listenable returns the lesson and its narration, or writes why not.
// Arena lessons are read only once their challenge has started.
func (s *Server) listenable(w http.ResponseWriter, r *http.Request) (*content.Lesson, *content.Narration, string) {
	l := s.lessonFrom(w, r)
	if l == nil {
		return nil, nil, ""
	}
	if l.Challenge != nil {
		v := s.who(w, r)
		if v == nil || !s.challengeOpen(w, v, l) {
			return nil, nil, ""
		}
	}
	switch {
	case s.TTS == nil:
		return l, nil, listenOff
	case s.bilingual(l.Lang):
		return l, nil, listenBilingual
	}
	n, err := content.Narrate(l.Title, l.Body)
	if err != nil {
		s.fail(w, "narration", err)
		return nil, nil, ""
	}
	return l, n, ""
}

func (s *Server) bilingual(lang string) bool {
	for _, t := range s.Lib.Tracks {
		if t.Lang == lang {
			return t.Bilingual
		}
	}
	return false
}

func (s *Server) narration(w http.ResponseWriter, r *http.Request) {
	l, n, why := s.listenable(w, r)
	if l == nil {
		return
	}
	if n == nil {
		writeJSON(w, http.StatusOK, map[string]any{"available": false, "reason": why, "sections": []any{}})
		return
	}
	secs := make([]narrationSection, len(n.Sections))
	for i, sec := range n.Sections {
		secs[i].NarrSection = sec
		for _, c := range sec.Chunks {
			secs[i].Chunks = append(secs[i].Chunks, narrationChunk{Key: s.TTS.Key(c), Chars: len(c)})
		}
	}
	writeJSON(w, http.StatusOK, map[string]any{"available": true, "voice": s.TTS.Voice(), "sections": secs})
}

func (s *Server) audio(w http.ResponseWriter, r *http.Request) {
	l, n, _ := s.listenable(w, r)
	if l == nil {
		return
	}
	if n == nil {
		writeErr(w, http.StatusNotFound, "this lesson is not read aloud")
		return
	}
	si, err1 := strconv.Atoi(r.PathValue("s"))
	ci, err2 := strconv.Atoi(r.PathValue("c"))
	if err1 != nil || err2 != nil || si < 0 || si >= len(n.Sections) || ci < 0 || ci >= len(n.Sections[si].Chunks) {
		writeErr(w, http.StatusNotFound, "no such chunk")
		return
	}
	text := n.Sections[si].Chunks[ci]
	key := s.TTS.Key(text)
	if r.URL.Query().Get("k") != key {
		// The lesson (or the voice) changed since the player loaded it.
		writeJSON(w, http.StatusConflict, map[string]string{"error": "the lesson changed; reload the page", "code": "narration_changed"})
		return
	}

	// A render can take tens of seconds; keep waiting while the player does,
	// but not forever.
	ctx, cancel := context.WithTimeout(r.Context(), 3*time.Minute)
	defer cancel()
	path, err := s.TTS.Audio(ctx, tts.Item{Key: key, Text: text}, s.ahead(n, si, ci))
	switch {
	case errors.Is(err, tts.ErrUnavailable):
		s.errs.WithLabelValues("tts").Inc()
		s.Log.Warn("listen: render failed", "err", err.Error())
		writeJSON(w, http.StatusServiceUnavailable, map[string]string{"error": "the voice service is not answering; try again in a minute", "code": "tts_unavailable"})
		return
	case err != nil:
		return // the player went away
	}
	f, err := os.Open(path) // #nosec G304 - path is <cache dir>/<sha256 hex>.opus
	if err != nil {
		s.fail(w, "tts_cache", err)
		return
	}
	defer f.Close()
	info, err := f.Stat()
	if err != nil {
		s.fail(w, "tts_cache", err)
		return
	}
	// The URL carries the key, so its content never changes.
	w.Header().Set("Content-Type", "audio/ogg")
	w.Header().Set("Cache-Control", "private, max-age=31536000, immutable")
	w.Header().Set("ETag", `"`+key+`"`)
	http.ServeContent(w, r, "", info.ModTime(), f) // Range: Safari asks for byte ranges
}

// ahead is the rest of the lesson after chunk (si, ci), in play order. Like
// the player, it skips Chapter 0 unless that is where listening is.
func (s *Server) ahead(n *content.Narration, si, ci int) []tts.Item {
	var out []tts.Item
	for i := si; i < len(n.Sections); i++ {
		sec := n.Sections[i]
		if i > si && sec.Chapter0 {
			continue
		}
		start := 0
		if i == si {
			start = ci + 1
		}
		for _, c := range sec.Chunks[start:] {
			out = append(out, tts.Item{Key: s.TTS.Key(c), Text: c})
		}
	}
	return out
}
