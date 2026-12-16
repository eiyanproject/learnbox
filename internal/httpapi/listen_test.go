package httpapi

import (
	"context"
	"log/slog"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"testing"
	"time"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/profiles"
	"github.com/eiyanproject/learnbox/internal/sandbox"
	"github.com/eiyanproject/learnbox/internal/term"
	"github.com/eiyanproject/learnbox/internal/tts"
	"github.com/eiyanproject/learnbox/internal/workspace"
)

type fakeVoice struct {
	mu    sync.Mutex
	texts []string
	fail  error
}

func (f *fakeVoice) Render(_ context.Context, text, voice, lang string) ([]byte, error) {
	f.mu.Lock()
	defer f.mu.Unlock()
	if f.fail != nil {
		return nil, f.fail
	}
	f.texts = append(f.texts, text)
	return []byte("OggS " + voice + " " + lang + " " + text), nil
}

func (f *fakeVoice) count() int {
	f.mu.Lock()
	defer f.mu.Unlock()
	return len(f.texts)
}

const listenLesson = "---\ntitle: Locks\n---\nIntro.\n\n## Chapter 0: words\n\n| Term | Meaning |\n|---|---|\n| **lock** | a gate |\n\n---\n\nThe real intro.\n\n## Mutex\n\nUse `lock()` here.\n\n```rust\nlet secret = 1;\n```\n"

func listenServer(t *testing.T, voice tts.Renderer) (http.Handler, *tts.Service) {
	t.Helper()
	root := t.TempDir()
	write := func(rel, body string) {
		p := filepath.Join(root, rel)
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(body), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	write("rust/track.yaml", "title: Rust\nsections:\n  - id: learn\n    title: Beginner\n  - id: arena\n    title: Arena\n    arena: true\n")
	write("rust/learn/locks/lesson.md", listenLesson)
	write("rust/arena/duel/lesson.md", "---\ntitle: duel\nfiles: [a.rs]\nchallenge:\n  minutes: 10\n  cooldown_minutes: 3\n  xp: 100\n---\nthe secret task\n")
	write("rust/arena/duel/starter/a.rs", "\n")
	write("rust/arena/duel/tests/t.rs", "\n")
	write("drive/track.yaml", "title: Drive\ngroup: misc\nbilingual: true\nsections:\n  - id: rules\n    title: Rules\n")
	write("drive/rules/basics/lesson.md", "---\ntitle: Basics\nkind: quiz\n---\nNotes 通行止め.\n")
	lib, err := content.Load(root)
	if err != nil {
		t.Fatal(err)
	}
	reg, _ := profiles.Open(t.TempDir())
	sb := &sandbox.Sandbox{Home: t.TempDir()}
	ws, _ := workspace.New(sb)
	var svc *tts.Service
	if voice != nil {
		svc, err = tts.New(tts.Config{Dir: t.TempDir(), Voice: "af_heart:50,bf_emma:50", Lang: "en-gb", RenderID: "r1", MaxBytes: 1 << 20}, voice)
		if err != nil {
			t.Fatal(err)
		}
		ctx, cancel := context.WithCancel(context.Background())
		stopped := make(chan struct{})
		go func() { svc.Run(ctx); close(stopped) }()
		// Stop the worker before the temp dirs go: it may be writing a prefetch.
		t.Cleanup(func() { cancel(); <-stopped })
	}
	h := New(Deps{
		Log: slog.New(slog.DiscardHandler), WebDir: t.TempDir(), Lib: lib, Profiles: reg,
		Sandbox: sb, Workspace: ws, Terms: term.NewManager(sb, slog.New(slog.DiscardHandler)), Location: time.UTC,
		TTS: svc,
	}).Handler()
	return h, svc
}

type narrationReply struct {
	Available bool   `json:"available"`
	Reason    string `json:"reason"`
	Voice     string `json:"voice"`
	Sections  []struct {
		Title     string `json:"title"`
		Heading   int    `json:"heading"`
		AfterRule bool   `json:"after_rule"`
		Chapter0  bool   `json:"chapter0"`
		Chunks    []struct {
			Key   string `json:"key"`
			Chars int    `json:"chars"`
		} `json:"chunks"`
	} `json:"sections"`
}

func TestNarrationRouteListsSectionsAndKeys(t *testing.T) {
	h, svc := listenServer(t, &fakeVoice{})
	w := do(t, h, "GET", "/api/lessons/rust/learn/locks/narration", "")
	if w.Code != 200 {
		t.Fatalf("%d %s", w.Code, w.Body)
	}
	if strings.Contains(w.Body.String(), "secret") || strings.Contains(w.Body.String(), "The real intro") {
		t.Fatalf("the narration sends keys, not text: %s", w.Body)
	}
	var n narrationReply
	decode(t, w.Body.String(), &n)
	if !n.Available || n.Voice != "af_heart:50,bf_emma:50" || len(n.Sections) != 4 {
		t.Fatalf("%+v", n)
	}
	if !n.Sections[1].Chapter0 || !n.Sections[2].AfterRule || n.Sections[3].Title != "Mutex" || n.Sections[3].Heading != 1 {
		t.Errorf("sections %+v", n.Sections)
	}
	if k := n.Sections[0].Chunks[0].Key; k != svc.Key("Locks. Intro.") {
		t.Errorf("first key %s", k)
	}
}

func TestAudioRouteRendersOnceAndCachesForever(t *testing.T) {
	voice := &fakeVoice{}
	h, svc := listenServer(t, voice)
	key := svc.Key("Section: Mutex. Use lock here. Code example: see the page.")
	url := "/api/lessons/rust/learn/locks/audio/3/0?k=" + key
	w := do(t, h, "GET", url, "")
	if w.Code != 200 {
		t.Fatalf("%d %s", w.Code, w.Body)
	}
	if got := w.Body.String(); got != "OggS af_heart:50,bf_emma:50 en-gb Section: Mutex. Use lock here. Code example: see the page." {
		t.Errorf("body %q", got)
	}
	if ct, cc := w.Header().Get("Content-Type"), w.Header().Get("Cache-Control"); ct != "audio/ogg" || !strings.Contains(cc, "immutable") {
		t.Errorf("headers %q %q", ct, cc)
	}
	if w := do(t, h, "GET", url, ""); w.Code != 200 || voice.count() != 1 {
		t.Errorf("second play: %d, renders %d", w.Code, voice.count())
	}
}

func TestAudioRouteSupportsRangeRequests(t *testing.T) {
	h, svc := listenServer(t, &fakeVoice{})
	key := svc.Key("Locks. Intro.")
	r := httptestRequest("GET", "/api/lessons/rust/learn/locks/audio/0/0?k="+key)
	r.Header.Set("Range", "bytes=0-3")
	w := serve(h, r)
	if w.Code != http.StatusPartialContent || w.Body.String() != "OggS" {
		t.Errorf("range: %d %q", w.Code, w.Body)
	}
}

func TestAudioRouteRefusesStaleOrMissingChunks(t *testing.T) {
	h, _ := listenServer(t, &fakeVoice{})
	for url, want := range map[string]int{
		"/api/lessons/rust/learn/locks/audio/0/0?k=stale": http.StatusConflict,
		"/api/lessons/rust/learn/locks/audio/9/0?k=x":     http.StatusNotFound,
		"/api/lessons/rust/learn/locks/audio/0/9?k=x":     http.StatusNotFound,
		"/api/lessons/rust/learn/locks/audio/x/0?k=x":     http.StatusNotFound,
		"/api/lessons/rust/learn/nope/audio/0/0?k=x":      http.StatusNotFound,
		"/api/lessons/drive/rules/basics/audio/0/0?k=x":   http.StatusNotFound,
		"/api/lessons/rust/arena/duel/audio/0/0?k=x":      http.StatusConflict,
		"/api/lessons/rust/arena/duel/narration":          http.StatusConflict,
	} {
		if w := do(t, h, "GET", url, ""); w.Code != want {
			t.Errorf("%s: %d, want %d (%s)", url, w.Code, want, w.Body)
		}
	}
}

func TestNarrationExplainsWhyListeningIsOff(t *testing.T) {
	h, _ := listenServer(t, &fakeVoice{})
	var n narrationReply
	decode(t, do(t, h, "GET", "/api/lessons/drive/rules/basics/narration", "").Body.String(), &n)
	if n.Available || !strings.Contains(n.Reason, "English only") || len(n.Sections) != 0 {
		t.Errorf("bilingual: %+v", n)
	}
	off, _ := listenServer(t, nil)
	decode(t, do(t, off, "GET", "/api/lessons/rust/learn/locks/narration", "").Body.String(), &n)
	if n.Available || !strings.Contains(n.Reason, "turned off") {
		t.Errorf("no sidecar: %+v", n)
	}
	if w := do(t, off, "GET", "/api/lessons/rust/learn/locks/audio/0/0?k=x", ""); w.Code != http.StatusNotFound {
		t.Errorf("audio with Listen off: %d", w.Code)
	}
}

func TestAudioRouteSaysWhenTheVoiceIsDown(t *testing.T) {
	h, svc := listenServer(t, &fakeVoice{fail: tts.ErrUnavailable})
	w := do(t, h, "GET", "/api/lessons/rust/learn/locks/audio/0/0?k="+svc.Key("Locks. Intro."), "")
	if w.Code != http.StatusServiceUnavailable || !strings.Contains(w.Body.String(), "tts_unavailable") {
		t.Errorf("%d %s", w.Code, w.Body)
	}
}

func TestPlayingAChunkPrefetchesTheRestOfTheLesson(t *testing.T) {
	voice := &fakeVoice{}
	h, svc := listenServer(t, voice)
	if w := do(t, h, "GET", "/api/lessons/rust/learn/locks/audio/0/0?k="+svc.Key("Locks. Intro."), ""); w.Code != 200 {
		t.Fatal(w.Code)
	}
	// Chapter 0 is skipped by the player, so the prefetch skips it too.
	for range 200 {
		if voice.count() >= 3 {
			break
		}
		time.Sleep(10 * time.Millisecond)
	}
	voice.mu.Lock()
	defer voice.mu.Unlock()
	got := strings.Join(voice.texts, " | ")
	if voice.texts[len(voice.texts)-1] != "Section: Mutex. Use lock here. Code example: see the page." || strings.Contains(got, "Chapter 0") {
		t.Errorf("rendered %s", got)
	}
}

func httptestRequest(method, url string) *http.Request {
	r := httptest.NewRequest(method, url, nil)
	r.Host = "localhost"
	return r
}

func serve(h http.Handler, r *http.Request) *httptest.ResponseRecorder {
	w := httptest.NewRecorder()
	h.ServeHTTP(w, r)
	return w
}
