package httpapi

import (
	"bytes"
	"encoding/json"
	"log/slog"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/eiyanproject/learnbox/internal/access"
)

func server(t *testing.T, accessHosts []string, v *access.Verifier) http.Handler {
	t.Helper()
	return New(Deps{
		Log:         slog.New(slog.DiscardHandler),
		WebDir:      t.TempDir(),
		AccessHosts: accessHosts,
		Access:      v,
	}).Handler()
}

func status(t *testing.T, h http.Handler, host string) int {
	t.Helper()
	r := httptest.NewRequest(http.MethodGet, "/healthz", nil)
	r.Host = host
	w := httptest.NewRecorder()
	h.ServeHTTP(w, r)
	return w.Code
}

func TestAccessHostFailsClosedWithoutVerifier(t *testing.T) {
	h := server(t, []string{"learnbox.example.com"}, nil)
	if code := status(t, h, "learnbox.example.com"); code != http.StatusServiceUnavailable {
		t.Errorf("public host without Access configured: got %d, want 503", code)
	}
}

func TestAccessHostRequiresToken(t *testing.T) {
	h := server(t, []string{"learnbox.example.com"}, access.NewVerifier("team.cloudflareaccess.com", "aud"))
	if code := status(t, h, "learnbox.example.com"); code != http.StatusForbidden {
		t.Errorf("public host without a token: got %d, want 403", code)
	}
}

func TestLanHostsAreNotGated(t *testing.T) {
	h := server(t, []string{"learnbox.example.com"}, nil)
	for _, host := range []string{"192.168.0.116:8080", "localhost:8080"} {
		if code := status(t, h, host); code != http.StatusOK {
			t.Errorf("%s: got %d, want 200", host, code)
		}
	}
}

func TestUnknownHostIsRefused(t *testing.T) {
	h := server(t, nil, nil)
	if code := status(t, h, "evil.example.com"); code != http.StatusMisdirectedRequest {
		t.Errorf("unknown host: got %d, want 421", code)
	}
}

func TestUnknownHostMessageNamesTheHostAndBothSettings(t *testing.T) {
	h := server(t, nil, nil)
	r := httptest.NewRequest(http.MethodGet, "/healthz", nil)
	r.Host = "learnbox.example.com"
	w := httptest.NewRecorder()
	h.ServeHTTP(w, r)
	body := w.Body.String()
	for _, want := range []string{"learnbox.example.com", "LEARNBOX_ALLOWED_HOSTS", "LEARNBOX_ACCESS_HOSTS"} {
		if !strings.Contains(body, want) {
			t.Errorf("421 body %q does not mention %q", body, want)
		}
	}
}

// The log-alert rule in docs/alerts/ matches this exact message and level, and
// the line must never carry the token itself.
func TestAccessDeniedLogLineIsStableAndHasNoToken(t *testing.T) {
	var buf bytes.Buffer
	h := New(Deps{
		Log:         slog.New(slog.NewJSONHandler(&buf, nil)),
		WebDir:      t.TempDir(),
		AccessHosts: []string{"learnbox.example.com"},
		Access:      access.NewVerifier("team.cloudflareaccess.com", "aud"),
	}).Handler()
	r := httptest.NewRequest(http.MethodGet, "/healthz", nil)
	r.Host = "learnbox.example.com"
	r.Header.Set("Cf-Access-Jwt-Assertion", "secret-token-value")
	h.ServeHTTP(httptest.NewRecorder(), r)

	var line map[string]any
	if err := json.Unmarshal(bytes.TrimSpace(buf.Bytes()), &line); err != nil {
		t.Fatalf("want one JSON log line, got %q: %v", buf.String(), err)
	}
	if line["msg"] != "access denied" || line["level"] != "WARN" {
		t.Errorf("log line = %v, want msg \"access denied\" at WARN", line)
	}
	if line["err"] == nil || line["host"] != "learnbox.example.com" {
		t.Errorf("log line lacks reason or host: %v", line)
	}
	if strings.Contains(buf.String(), "secret-token-value") {
		t.Error("log line leaks the token")
	}
}
