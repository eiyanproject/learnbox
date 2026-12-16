package tts

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"sync/atomic"
	"testing"
	"time"

	"github.com/prometheus/client_golang/prometheus"
	dto "github.com/prometheus/client_model/go"
)

func metricValue(t *testing.T, m prometheus.Metric) *dto.Metric {
	t.Helper()
	var out dto.Metric
	if err := m.Write(&out); err != nil {
		t.Fatal(err)
	}
	return &out
}

func counterValue(t *testing.T, c prometheus.Counter) float64 {
	return metricValue(t, c).GetCounter().GetValue()
}
func gaugeValue(t *testing.T, g prometheus.Gauge) float64 {
	return metricValue(t, g).GetGauge().GetValue()
}

// fakeRenderer counts calls and can block until released.
type fakeRenderer struct {
	mu    sync.Mutex
	calls []string
	gate  chan struct{} // nil: never blocks
	fail  error
}

func (f *fakeRenderer) Render(ctx context.Context, text, voice, lang string) ([]byte, error) {
	if f.gate != nil {
		<-f.gate
	}
	f.mu.Lock()
	f.calls = append(f.calls, text)
	f.mu.Unlock()
	if f.fail != nil {
		return nil, f.fail
	}
	return []byte("OggS:" + text), nil
}

func (f *fakeRenderer) texts() []string {
	f.mu.Lock()
	defer f.mu.Unlock()
	return append([]string(nil), f.calls...)
}

func newSvc(t *testing.T, r Renderer, max int64) *Service {
	t.Helper()
	s, err := New(Config{Dir: t.TempDir(), Voice: "af_heart:50,bf_emma:50", Lang: "en-gb", RenderID: "r1", MaxBytes: max}, r)
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithCancel(context.Background())
	stopped := make(chan struct{})
	go func() { s.Run(ctx); close(stopped) }()
	// Stop the worker before the temp dirs go: it may be writing a prefetch.
	t.Cleanup(func() { cancel(); <-stopped })
	return s
}

func TestKeyDependsOnTextVoiceLangAndRenderID(t *testing.T) {
	base := Config{Voice: "a", Lang: "en-gb", RenderID: "r1"}
	k := func(c Config, text string) string { return (&Service{cfg: c}).Key(text) }
	a := k(base, "hi")
	if len(a) != 64 || a != k(base, "hi") {
		t.Fatalf("key %q not stable sha256 hex", a)
	}
	for _, c := range []Config{{Voice: "b", Lang: "en-gb", RenderID: "r1"}, {Voice: "a", Lang: "en-us", RenderID: "r1"}, {Voice: "a", Lang: "en-gb", RenderID: "r2"}} {
		if k(c, "hi") == a {
			t.Errorf("%+v gives the same key", c)
		}
	}
	if k(base, "hi!") == a {
		t.Error("text does not change the key")
	}
}

func TestAudioRendersOnceThenServesFromCache(t *testing.T) {
	f := &fakeRenderer{}
	s := newSvc(t, f, 1<<20)
	key := s.Key("hello")
	p, err := s.Audio(context.Background(), Item{Key: key, Text: "hello"}, nil)
	if err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile(p); string(b) != "OggS:hello" {
		t.Fatalf("file holds %q", b)
	}
	if filepath.Base(p) != key+".opus" {
		t.Errorf("path %s", p)
	}
	if _, err := s.Audio(context.Background(), Item{Key: key, Text: "hello"}, nil); err != nil {
		t.Fatal(err)
	}
	if got := f.texts(); len(got) != 1 {
		t.Errorf("rendered %d times: %v", len(got), got)
	}
	if v := counterValue(t, s.hits); v != 1 {
		t.Errorf("cache hits = %v", v)
	}
}

func TestConcurrentRequestsForOneChunkRenderOnce(t *testing.T) {
	f := &fakeRenderer{gate: make(chan struct{})}
	s := newSvc(t, f, 1<<20)
	it := Item{Key: s.Key("same"), Text: "same"}
	var wg sync.WaitGroup
	var errs atomic.Int32
	for range 5 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if _, err := s.Audio(context.Background(), it, nil); err != nil {
				errs.Add(1)
			}
		}()
	}
	time.Sleep(50 * time.Millisecond)
	close(f.gate)
	wg.Wait()
	if errs.Load() != 0 || len(f.texts()) != 1 {
		t.Fatalf("errors %d, renders %v", errs.Load(), f.texts())
	}
}

func TestPrefetchRendersTheRestInOrderAndANewLessonReplacesIt(t *testing.T) {
	f := &fakeRenderer{}
	s := newSvc(t, f, 1<<20)
	items := func(prefix string, n int) []Item {
		var out []Item
		for i := range n {
			txt := fmt.Sprintf("%s%d", prefix, i)
			out = append(out, Item{Key: s.Key(txt), Text: txt})
		}
		return out
	}
	a := items("a", 4)
	if _, err := s.Audio(context.Background(), a[0], a[1:]); err != nil {
		t.Fatal(err)
	}
	waitFor(t, func() bool { return len(f.texts()) == 4 })
	if got := strings.Join(f.texts(), ","); got != "a0,a1,a2,a3" {
		t.Errorf("order %s", got)
	}

	// A slow renderer: lesson b's prefetch is replaced by lesson c's.
	f.gate = make(chan struct{})
	b, c := items("b", 4), items("c", 2)
	done := make(chan error, 2)
	go func() { _, err := s.Audio(context.Background(), b[0], b[1:]); done <- err }()
	time.Sleep(30 * time.Millisecond)
	go func() { _, err := s.Audio(context.Background(), c[0], c[1:]); done <- err }()
	time.Sleep(30 * time.Millisecond)
	close(f.gate)
	for range 2 {
		if err := <-done; err != nil {
			t.Fatal(err)
		}
	}
	waitFor(t, func() bool { return len(f.texts()) >= 7 })
	time.Sleep(50 * time.Millisecond)
	got := strings.Join(f.texts()[4:], ",")
	if strings.Contains(got, "b2") || strings.Contains(got, "b3") || !strings.Contains(got, "c1") {
		t.Errorf("after switching lessons rendered %s", got)
	}
}

func TestAudioReportsRenderFailureAndRetries(t *testing.T) {
	f := &fakeRenderer{fail: ErrUnavailable}
	s := newSvc(t, f, 1<<20)
	it := Item{Key: s.Key("x"), Text: "x"}
	if _, err := s.Audio(context.Background(), it, nil); !errors.Is(err, ErrUnavailable) {
		t.Fatalf("err = %v", err)
	}
	if v := gaugeValue(t, s.up); v != 0 {
		t.Errorf("sidecar_up = %v after a failure", v)
	}
	f.fail = nil
	if _, err := s.Audio(context.Background(), it, nil); err != nil {
		t.Fatalf("second try: %v", err)
	}
	if v := gaugeValue(t, s.up); v != 1 {
		t.Errorf("sidecar_up = %v after a success", v)
	}
}

func TestAudioReturnsWhenTheClientGoesButKeepsRendering(t *testing.T) {
	f := &fakeRenderer{gate: make(chan struct{})}
	s := newSvc(t, f, 1<<20)
	it := Item{Key: s.Key("slow"), Text: "slow"}
	ctx, cancel := context.WithTimeout(context.Background(), 30*time.Millisecond)
	defer cancel()
	if _, err := s.Audio(ctx, it, nil); !errors.Is(err, context.DeadlineExceeded) {
		t.Fatalf("err = %v", err)
	}
	close(f.gate)
	waitFor(t, func() bool { _, ok := s.cache.get(it.Key); return ok })
}

func TestCacheBytesFollowsWritesAndACrossedCapPrunesAtOnce(t *testing.T) {
	f := &fakeRenderer{}
	s := newSvc(t, f, 40) // each fake chunk is "OggS:" + 10 bytes = 15
	for i, text := range []string{"0123456789", "abcdefghij"} {
		if _, err := s.Audio(context.Background(), Item{Key: s.Key(text), Text: text}, nil); err != nil {
			t.Fatal(err)
		}
		if v := gaugeValue(t, s.bytes); v != float64(15*(i+1)) {
			t.Fatalf("after %d writes cache_bytes = %v", i+1, v)
		} // Played an hour ago, so the next write's prune has an order to go by.
		mt := time.Now().Add(time.Duration(i-60) * time.Minute)
		_ = os.Chtimes(s.cache.path(s.Key(text)), mt, mt)
	}
	// The third crosses 40: the oldest goes now, not at the hourly prune.
	if _, err := s.Audio(context.Background(), Item{Key: s.Key("klmnopqrst"), Text: "klmnopqrst"}, nil); err != nil {
		t.Fatal(err)
	}
	if v := gaugeValue(t, s.bytes); v > 36 {
		t.Errorf("cache_bytes = %v past the cap's 90%%", v)
	}
	if _, ok := s.cache.get(s.Key("klmnopqrst")); !ok {
		t.Error("the newest chunk was pruned")
	}
}

func TestPruneRemovesTheOldestPastTheCap(t *testing.T) {
	dir := t.TempDir()
	c := &cache{dir: dir, max: 250}
	old := time.Now().Add(-time.Hour)
	for i, name := range []string{"a", "b", "c"} {
		p := filepath.Join(dir, name+".opus")
		if err := os.WriteFile(p, make([]byte, 100), 0o600); err != nil {
			t.Fatal(err)
		}
		mt := old.Add(time.Duration(i) * time.Minute)
		_ = os.Chtimes(p, mt, mt)
	}
	// A crashed write and something that is not ours.
	tmp := filepath.Join(dir, "x.123.opus.tmp")
	_ = os.WriteFile(tmp, []byte("half"), 0o600)
	_ = os.Chtimes(tmp, old, old)
	_ = os.WriteFile(filepath.Join(dir, "README"), []byte("keep"), 0o600)
	// Reading "a" makes it the newest.
	if _, ok := c.get("a"); !ok {
		t.Fatal("a not found")
	}
	total, err := c.prune()
	if err != nil {
		t.Fatal(err)
	}
	left, _ := filepath.Glob(filepath.Join(dir, "*"))
	var names []string
	for _, p := range left {
		names = append(names, filepath.Base(p))
	}
	if strings.Join(names, ",") != "README,a.opus,c.opus" || total != 200 {
		t.Errorf("left %v (%d bytes)", names, total)
	}
}

func TestClientTalksToTheSidecarOverAUnixSocket(t *testing.T) {
	sock := filepath.Join(t.TempDir(), "tts.sock")
	ln, err := net.Listen("unix", sock)
	if err != nil {
		t.Fatal(err)
	}
	var got map[string]string
	srv := &http.Server{Handler: http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path != "/render" || r.Method != http.MethodPost {
			http.NotFound(w, r)
			return
		}
		_ = json.NewDecoder(r.Body).Decode(&got)
		if got["text"] == "bad" {
			w.WriteHeader(http.StatusBadRequest)
			_, _ = w.Write([]byte(`{"error":"text: nope"}`))
			return
		}
		w.Header().Set("Content-Type", "audio/ogg")
		_, _ = w.Write([]byte("OggS..."))
	})}
	go func() { _ = srv.Serve(ln) }()
	t.Cleanup(func() { _ = srv.Close() })

	c := NewClient(sock, 5*time.Second)
	b, err := c.Render(context.Background(), "hello", "af_heart", "en-gb")
	if err != nil || string(b) != "OggS..." {
		t.Fatalf("render = %q, %v", b, err)
	}
	if got["text"] != "hello" || got["voice"] != "af_heart" || got["lang"] != "en-gb" {
		t.Errorf("sent %v", got)
	}
	if _, err := c.Render(context.Background(), "bad", "af_heart", "en-gb"); err == nil || !strings.Contains(err.Error(), "text: nope") {
		t.Errorf("bad request err = %v", err)
	}
	_ = srv.Close()
	if _, err := NewClient(filepath.Join(t.TempDir(), "none.sock"), time.Second).Render(context.Background(), "x", "a", "en-gb"); !errors.Is(err, ErrUnavailable) {
		t.Errorf("no sidecar err = %v", err)
	}
}

func TestReadRenderID(t *testing.T) {
	p := filepath.Join(t.TempDir(), "render.id")
	if got := ReadRenderID(p); got != "unknown" {
		t.Errorf("missing file = %q", got)
	}
	_ = os.WriteFile(p, []byte("abc123\n"), 0o644)
	if got := ReadRenderID(p); got != "abc123" {
		t.Errorf("got %q", got)
	}
}

func waitFor(t *testing.T, ok func() bool) {
	t.Helper()
	for range 200 {
		if ok() {
			return
		}
		time.Sleep(10 * time.Millisecond)
	}
	t.Fatal("timed out")
}
