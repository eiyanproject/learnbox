// Package tts is learnbox's side of the Listen player: the audio cache, the
// render queue, and the client for the learnbox-tts sidecar.
//
// The sidecar (tts/learnbox_tts.py) turns one chunk of text into Ogg Opus.
// It listens on a Unix socket only, and systemd starts it on demand, so this
// package never probes it: a render either works or reports ErrUnavailable.
//
// Audio is cached at <dir>/<key>.opus, where the key is a hash of everything
// that decides the sound: the narration rules, the model and the sidecar's
// code (RenderID), the voice, the language and the text. A lesson edit, a new
// model or a new filter chain gives new keys, so stale audio is never played;
// the old files age out under the size cap.
package tts

import (
	"bytes"
	"context"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"sync"
	"time"

	"github.com/prometheus/client_golang/prometheus"

	"github.com/eiyanproject/learnbox/internal/content"
)

// ErrUnavailable means the sidecar could not be reached or failed.
var ErrUnavailable = errors.New("the voice service is unavailable")

type Config struct {
	Dir      string // cache directory
	Voice    string // e.g. af_heart:50,bf_emma:50
	Lang     string // en-gb or en-us
	RenderID string // the model, voices and sidecar code; see ReadRenderID
	MaxBytes int64  // cache size cap
}

// Renderer turns text into encoded audio: the sidecar, or a fake in tests.
type Renderer interface {
	Render(ctx context.Context, text, voice, lang string) ([]byte, error)
}

// Item is one chunk to render: its cache key and its text.
type Item struct {
	Key  string
	Text string
}

type job struct {
	Item
	done chan struct{}
	err  error
}

type Service struct {
	cfg   Config
	r     Renderer
	cache *cache

	mu       sync.Mutex
	pending  map[string]*job // queued or rendering, by key
	urgent   []*job          // someone is waiting for these
	prefetch []Item          // the rest of the lesson being listened to
	wake     chan struct{}
	size     int64 // bytes in the cache; the worker goroutine's alone

	renders   *prometheus.CounterVec
	renderDur prometheus.Histogram
	hits      prometheus.Counter
	misses    prometheus.Counter
	bytes     prometheus.Gauge
	up        prometheus.Gauge
}

func New(cfg Config, r Renderer) (*Service, error) {
	if err := os.MkdirAll(cfg.Dir, 0o750); err != nil {
		return nil, err
	}
	s := &Service{
		cfg: cfg, r: r, cache: &cache{dir: cfg.Dir, max: cfg.MaxBytes},
		pending: map[string]*job{}, wake: make(chan struct{}, 1),
		renders:   prometheus.NewCounterVec(prometheus.CounterOpts{Name: "learnbox_tts_renders_total", Help: "Listen chunks rendered by the sidecar, by outcome."}, []string{"outcome"}),
		renderDur: prometheus.NewHistogram(prometheus.HistogramOpts{Name: "learnbox_tts_render_seconds", Help: "Time to render one chunk.", Buckets: []float64{0.5, 1, 2.5, 5, 10, 20, 40, 80}}),
		hits:      prometheus.NewCounter(prometheus.CounterOpts{Name: "learnbox_tts_cache_hits_total", Help: "Listen chunks served from the cache."}),
		misses:    prometheus.NewCounter(prometheus.CounterOpts{Name: "learnbox_tts_cache_misses_total", Help: "Listen chunks that had to be rendered for a waiting player."}),
		bytes:     prometheus.NewGauge(prometheus.GaugeOpts{Name: "learnbox_tts_cache_bytes", Help: "Size of the Listen audio cache."}),
		up:        prometheus.NewGauge(prometheus.GaugeOpts{Name: "learnbox_tts_sidecar_up", Help: "1 if the last render worked, 0 if it failed. Not probed: the sidecar sleeps when idle."}),
	}
	s.up.Set(1)
	return s, nil
}

// Collectors are registered on learnbox's own /metrics.
func (s *Service) Collectors() []prometheus.Collector {
	return []prometheus.Collector{s.renders, s.renderDur, s.hits, s.misses, s.bytes, s.up}
}

func (s *Service) Voice() string { return s.cfg.Voice }

// Key is the cache key of a chunk's text under this configuration.
func (s *Service) Key(text string) string {
	h := sha256.New()
	for _, part := range []string{content.NarrationVersion, s.cfg.RenderID, s.cfg.Voice, s.cfg.Lang, text} {
		h.Write([]byte(part))
		h.Write([]byte{0})
	}
	return hex.EncodeToString(h.Sum(nil))
}

// Audio returns the path of it's audio, rendering it first if needed (ahead of
// any prefetch). ahead - the rest of the lesson - is queued to render in the
// background, replacing whatever was queued before: the latest request says
// what is being listened to. If ctx ends first, Audio returns its error but
// the render goes on, for the next request.
func (s *Service) Audio(ctx context.Context, it Item, ahead []Item) (string, error) {
	if p, ok := s.cache.get(it.Key); ok {
		s.hits.Inc()
		s.setPrefetch(ahead)
		return p, nil
	}
	s.misses.Inc()
	j := s.enqueue(it) // before the prefetch, so the worker takes it first
	s.setPrefetch(ahead)
	select {
	case <-j.done:
		if j.err != nil {
			return "", j.err
		}
		return s.cache.path(it.Key), nil
	case <-ctx.Done():
		return "", ctx.Err()
	}
}

func (s *Service) enqueue(it Item) *job {
	s.mu.Lock()
	defer s.mu.Unlock()
	j, ok := s.pending[it.Key]
	if !ok {
		j = &job{Item: it, done: make(chan struct{})}
		s.pending[it.Key] = j
	}
	s.urgent = append(s.urgent, j)
	s.poke()
	return j
}

func (s *Service) setPrefetch(ahead []Item) {
	if ahead == nil {
		return
	}
	s.mu.Lock()
	s.prefetch = append([]Item(nil), ahead...)
	s.poke()
	s.mu.Unlock()
}

func (s *Service) poke() {
	select {
	case s.wake <- struct{}{}:
	default:
	}
}

// next picks what to render: a waited-for job first, then the next uncached
// prefetch item. Called with s.mu held.
func (s *Service) next() *job {
	for len(s.urgent) > 0 {
		j := s.urgent[0]
		s.urgent = s.urgent[1:]
		select {
		case <-j.done: // queued twice and already rendered
			continue
		default:
			return j
		}
	}
	for len(s.prefetch) > 0 {
		it := s.prefetch[0]
		s.prefetch = s.prefetch[1:]
		if _, ok := s.pending[it.Key]; ok {
			continue
		}
		if _, err := os.Stat(s.cache.path(it.Key)); err == nil {
			continue
		}
		j := &job{Item: it, done: make(chan struct{})}
		s.pending[it.Key] = j
		return j
	}
	return nil
}

// Run renders one chunk at a time until ctx ends, and prunes the cache at
// start and every hour.
func (s *Service) Run(ctx context.Context) {
	s.prune()
	tick := time.NewTicker(time.Hour)
	defer tick.Stop()
	for {
		s.mu.Lock()
		j := s.next()
		s.mu.Unlock()
		if j == nil {
			select {
			case <-ctx.Done():
				return
			case <-tick.C:
				s.prune()
			case <-s.wake:
			}
			continue
		}
		s.render(ctx, j)
	}
}

func (s *Service) render(ctx context.Context, j *job) {
	start := time.Now()
	audio, err := s.r.Render(ctx, j.Text, s.cfg.Voice, s.cfg.Lang)
	if err == nil {
		err = s.cache.put(j.Key, audio)
	}
	if err == nil {
		// Counted as written; a crossed cap is pruned now rather than at the
		// hourly pass, so the cache never runs far past it.
		s.size += int64(len(audio))
		s.bytes.Set(float64(s.size))
		if s.cfg.MaxBytes > 0 && s.size > s.cfg.MaxBytes {
			s.prune()
		}
	}
	s.renderDur.Observe(time.Since(start).Seconds())
	if err != nil {
		s.renders.WithLabelValues("error").Inc()
		s.up.Set(0)
	} else {
		s.renders.WithLabelValues("ok").Inc()
		s.up.Set(1)
	}
	s.mu.Lock()
	delete(s.pending, j.Key)
	j.err = err
	close(j.done)
	s.mu.Unlock()
}

func (s *Service) prune() {
	if total, err := s.cache.prune(); err == nil {
		s.size = total
		s.bytes.Set(float64(total))
	}
}

// --- the cache

type cache struct {
	dir string
	max int64
	mu  sync.Mutex
}

func (c *cache) path(key string) string { return filepath.Join(c.dir, key+".opus") }

// get reports whether key is cached, and marks it used now, so pruning
// removes what has not been played for longest.
func (c *cache) get(key string) (string, bool) {
	p := c.path(key)
	if _, err := os.Stat(p); err != nil {
		return "", false
	}
	now := time.Now()
	_ = os.Chtimes(p, now, now)
	return p, true
}

// put writes through a temp file and a rename, so a reader never sees half.
func (c *cache) put(key string, data []byte) error {
	tmp, err := os.CreateTemp(c.dir, key+".*.opus.tmp")
	if err != nil {
		return err
	}
	if _, err := tmp.Write(data); err != nil {
		_ = tmp.Close()
		_ = os.Remove(tmp.Name())
		return err
	}
	if err := tmp.Close(); err != nil {
		_ = os.Remove(tmp.Name())
		return err
	}
	return os.Rename(tmp.Name(), c.path(key))
}

// prune removes temp files left by a crash, then the least recently used
// audio until the cache is under 90% of its cap. Returns the size left.
func (c *cache) prune() (int64, error) {
	c.mu.Lock()
	defer c.mu.Unlock()
	ents, err := os.ReadDir(c.dir)
	if err != nil {
		return 0, err
	}
	type file struct {
		path string
		size int64
		mt   time.Time
	}
	var files []file
	var total int64
	for _, e := range ents {
		name := e.Name()
		p := filepath.Join(c.dir, name)
		if strings.HasSuffix(name, ".opus.tmp") {
			// A write still in progress is recent; an old one was cut short.
			if info, err := e.Info(); err == nil && time.Since(info.ModTime()) > 10*time.Minute {
				_ = os.Remove(p)
			}
			continue
		}
		if !strings.HasSuffix(name, ".opus") {
			continue
		}
		info, err := e.Info()
		if err != nil {
			continue
		}
		files = append(files, file{p, info.Size(), info.ModTime()})
		total += info.Size()
	}
	if c.max <= 0 || total <= c.max {
		return total, nil
	}
	sort.Slice(files, func(a, b int) bool { return files[a].mt.Before(files[b].mt) })
	for _, f := range files {
		if total <= c.max*9/10 {
			break
		}
		if os.Remove(f.path) == nil {
			total -= f.size
		}
	}
	return total, nil
}

// --- the sidecar client

type Client struct {
	hc *http.Client
}

// NewClient talks HTTP to the sidecar over the Unix socket at path.
func NewClient(path string, timeout time.Duration) *Client {
	tr := &http.Transport{
		DialContext: func(ctx context.Context, _, _ string) (net.Conn, error) {
			var d net.Dialer
			return d.DialContext(ctx, "unix", path)
		},
		MaxIdleConns: 1,
	}
	return &Client{hc: &http.Client{Transport: tr, Timeout: timeout}}
}

func (c *Client) Render(ctx context.Context, text, voice, lang string) ([]byte, error) {
	body, _ := json.Marshal(map[string]string{"text": text, "voice": voice, "lang": lang})
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, "http://learnbox-tts/render", bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/json")
	resp, err := c.hc.Do(req)
	if err != nil {
		return nil, fmt.Errorf("%w: %v", ErrUnavailable, err)
	}
	defer resp.Body.Close()
	data, err := io.ReadAll(io.LimitReader(resp.Body, 8<<20))
	if err != nil {
		return nil, fmt.Errorf("%w: %v", ErrUnavailable, err)
	}
	if resp.StatusCode != http.StatusOK {
		var e struct {
			Error string `json:"error"`
		}
		_ = json.Unmarshal(data, &e)
		return nil, fmt.Errorf("%w: %d %s", ErrUnavailable, resp.StatusCode, e.Error)
	}
	return data, nil
}

// ReadRenderID reads the id install.sh writes: a hash of the model, the
// voices and the sidecar's code. "unknown" when it is missing.
func ReadRenderID(path string) string {
	b, err := os.ReadFile(path)
	if id := strings.TrimSpace(string(b)); err == nil && id != "" {
		return id
	}
	return "unknown"
}
