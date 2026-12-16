"""Tests for the TTS sidecar. The model is faked: these need no download.
Tests marked ffmpeg run the real post-processing and skip without ffmpeg."""

import http.client
import json
import os
import shutil
import socket
import tempfile
import threading
import time
from typing import ClassVar

import numpy as np
import pytest

import learnbox_tts as t

needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")


class FakeEngine:
    """Stands in for Kokoro: a 220 Hz tone, a tenth of a second per word."""

    voices: ClassVar[list[str]] = ["af_heart", "bf_emma", "am_michael"]

    def __init__(self):
        self.calls = []

    def style(self, name):
        return np.full(4, float(self.voices.index(name) + 1))

    def create(self, text, voice, speed, lang):
        self.calls.append((text, voice, speed, lang))
        n = int(0.1 * len(text.split()) * t.SAMPLE_RATE)
        x = 0.1 * np.sin(2 * np.pi * 220 * np.arange(n) / t.SAMPLE_RATE)
        return x.astype(np.float32), t.SAMPLE_RATE


def fake_encode(samples, sr):
    return b"OggS" + len(samples).to_bytes(4, "big")


# --- voice specs


def test_parse_voice_single_and_blend():
    assert t.parse_voice("af_heart") == [("af_heart", 1.0)]
    assert t.parse_voice("af_heart:50,bf_emma:50") == [("af_heart", 0.5), ("bf_emma", 0.5)]
    assert t.parse_voice(" af_heart:3 , bf_emma:1 ") == [("af_heart", 0.75), ("bf_emma", 0.25)]


@pytest.mark.parametrize("bad", ["", "af_heart:0", "af_heart:-1", "x:y", "af_heart:50,", "../etc:1", "a" * 65])
def test_parse_voice_rejects(bad):
    with pytest.raises(ValueError):
        t.parse_voice(bad)


def test_blend_weights_the_styles():
    e = FakeEngine()
    got = t.blend(e, [("af_heart", 0.5), ("bf_emma", 0.5)])
    assert np.allclose(got, 1.5)
    with pytest.raises(ValueError):
        t.blend(e, [("nobody", 1.0)])


# --- rendering


def test_render_passes_voice_lang_and_encodes():
    e = FakeEngine()
    r = t.Renderer(e, encode=fake_encode)
    audio, seconds = r.render("one two three four", "af_heart:50,bf_emma:50", "en-gb")
    assert audio.startswith(b"OggS")
    assert seconds == pytest.approx(0.4, abs=0.01)
    text, voice, speed, lang = e.calls[0]
    assert text == "one two three four" and lang == "en-gb" and speed == 1.0
    assert np.allclose(voice, 1.5)


@pytest.mark.parametrize("text", ["", "   ", "x" * (t.MAX_CHARS + 1)])
def test_render_rejects_bad_text(text):
    with pytest.raises(ValueError):
        t.Renderer(FakeEngine(), encode=fake_encode).render(text, "af_heart", "en-gb")


def test_render_rejects_unknown_lang():
    with pytest.raises(ValueError):
        t.Renderer(FakeEngine(), encode=fake_encode).render("hi", "af_heart", "ja")


@needs_ffmpeg
def test_encode_is_ogg_opus_at_the_target_loudness():
    sr = t.SAMPLE_RATE
    n = 4 * sr
    # Speech-like: a quiet, wobbling tone with gaps, about -30 LUFS.
    x = 0.03 * np.sin(2 * np.pi * 200 * np.arange(n) / sr) * (np.sin(2 * np.pi * 2 * np.arange(n) / sr) > -0.3)
    out = t.encode(x.astype(np.float32), sr)
    assert out[:4] == b"OggS" and b"OpusHead" in out[:200]
    lufs = t.measure(out)["input_i"]
    assert -17.5 < float(lufs) < -14.5


@needs_ffmpeg
def test_encode_handles_very_short_audio():
    out = t.encode(np.zeros(t.SAMPLE_RATE // 10, dtype=np.float32), t.SAMPLE_RATE)
    assert out[:4] == b"OggS"


# --- the HTTP service over a Unix socket


class Client:
    def __init__(self, path):
        self.path = path

    def req(self, method, url, body=None):
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.connect(self.path)
        c = http.client.HTTPConnection("localhost")
        c.sock = s
        c.request(method, url, body=json.dumps(body) if body is not None else None, headers={"Content-Type": "application/json"})
        r = c.getresponse()
        data = r.read()
        c.close()
        return r.status, dict(r.getheaders()), data


@pytest.fixture
def svc():
    d = tempfile.mkdtemp()
    path = os.path.join(d, "tts.sock")
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    sock.bind(path)
    sock.listen(8)
    state = t.State(version="test", commit="abc")
    state.renderer = t.Renderer(FakeEngine(), encode=fake_encode)
    state.ready.set()
    srv = t.make_server(sock, state)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    yield Client(path), state, srv
    srv.shutdown()
    srv.server_close()
    shutil.rmtree(d)


def test_health_ready_metrics(svc):
    c, state, _ = svc
    assert c.req("GET", "/healthz")[0] == 200
    assert c.req("GET", "/readyz")[0] == 200
    state.ready.clear()
    assert c.req("GET", "/readyz")[0] == 503
    state.ready.set()
    c.req("POST", "/render", {"text": "hello there", "voice": "af_heart", "lang": "en-gb"})
    status, _, body = c.req("GET", "/metrics")
    text = body.decode()
    assert status == 200
    assert 'learnbox_tts_build_info{commit="abc",version="test"} 1.0' in text
    assert 'learnbox_tts_requests_total{method="POST",route="/render",status="200"} 1.0' in text
    assert "learnbox_tts_request_duration_seconds_bucket" in text
    assert "learnbox_tts_audio_seconds_total 0.2" in text


def test_render_route(svc):
    c, _, _ = svc
    status, headers, body = c.req("POST", "/render", {"text": "one two three", "voice": "af_heart:50,bf_emma:50", "lang": "en-gb"})
    assert status == 200
    assert headers["Content-Type"] == "audio/ogg"
    assert float(headers["X-Audio-Seconds"]) == pytest.approx(0.3, abs=0.01)
    assert body.startswith(b"OggS")


@pytest.mark.parametrize(
    "body,kind",
    [
        ({"text": "", "voice": "af_heart", "lang": "en-gb"}, "bad_request"),
        ({"text": "hi", "voice": "nobody", "lang": "en-gb"}, "bad_request"),
        ({"text": "hi", "voice": "af_heart", "lang": "xx"}, "bad_request"),
        ({"voice": "af_heart"}, "bad_request"),
    ],
)
def test_render_rejects(svc, body, kind):
    c, _, _ = svc
    status, _, data = c.req("POST", "/render", body)
    assert status == 400
    assert json.loads(data)["error"]
    assert f'learnbox_tts_errors_total{{kind="{kind}"}} 1.0' in c.req("GET", "/metrics")[2].decode()


def test_unknown_route_and_bad_json(svc):
    c, _, _ = svc
    assert c.req("GET", "/nope")[0] == 404
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(c.path)
    s.sendall(b"POST /render HTTP/1.1\r\nHost: x\r\nContent-Length: 3\r\n\r\n{{{")
    assert b" 400 " in s.recv(200)
    s.close()


def test_render_waits_for_the_model(svc):
    c, state, _ = svc
    state.ready.clear()
    threading.Timer(0.2, state.ready.set).start()
    start = time.monotonic()
    assert c.req("POST", "/render", {"text": "hi", "voice": "af_heart", "lang": "en-gb"})[0] == 200
    assert time.monotonic() - start >= 0.15


def test_render_fails_cleanly_when_the_model_failed(svc):
    c, state, _ = svc
    state.ready.clear()
    state.load_error = "model file missing"
    state.ready.set()
    status, _, data = c.req("POST", "/render", {"text": "hi", "voice": "af_heart", "lang": "en-gb"})
    assert status == 503 and b"model file missing" in data
    assert c.req("GET", "/readyz")[0] == 503


# --- startup plumbing


def test_listen_socket_from_systemd(monkeypatch):
    a, b = socket.socketpair()
    monkeypatch.setenv("LISTEN_PID", str(os.getpid()))
    monkeypatch.setenv("LISTEN_FDS", "1")
    got = t.listen_socket(fd=a.fileno(), path="")
    assert got.fileno() == a.fileno()
    b.close()


def test_listen_socket_binds_a_path_without_systemd(monkeypatch, tmp_path):
    monkeypatch.delenv("LISTEN_PID", raising=False)
    path = str(tmp_path / "s.sock")
    s = t.listen_socket(fd=3, path=path)
    assert os.path.exists(path) and oct(os.stat(path).st_mode & 0o777) == "0o600"
    s.close()
    with pytest.raises(SystemExit):
        t.listen_socket(fd=3, path="")


def test_idle_watch_stops_the_server():
    state = t.State(version="x", commit="y")
    stopped = threading.Event()

    class S:
        def shutdown(self):
            stopped.set()

    state.last = time.monotonic() - 10
    threading.Thread(target=t.idle_watch, args=(S(), state, 0.05, 0.01), daemon=True).start()
    assert stopped.wait(2)


def test_a_render_that_leaves_memory_high_asks_for_a_restart(svc, monkeypatch):
    c, state, _ = svc
    state.rss_max = 800 << 20
    monkeypatch.setattr(t, "rss", lambda: 700 << 20)
    assert c.req("POST", "/render", {"text": "hello", "voice": "af_heart", "lang": "en-gb"})[0] == 200
    assert not state.recycle
    monkeypatch.setattr(t, "rss", lambda: 900 << 20)
    status, _, body = c.req("POST", "/render", {"text": "hello", "voice": "af_heart", "lang": "en-gb"})
    assert status == 200 and body.startswith(b"OggS")  # this one is still answered
    assert state.recycle


def test_rss_max_zero_never_recycles(svc, monkeypatch):
    c, state, _ = svc
    state.rss_max = 0
    monkeypatch.setattr(t, "rss", lambda: 1 << 40)
    c.req("POST", "/render", {"text": "hello", "voice": "af_heart", "lang": "en-gb"})
    assert not state.recycle


def test_rss_reads_this_process():
    assert t.rss() > 1 << 20 or not os.path.exists("/proc/self/statm")


def test_idle_watch_exits_for_a_recycle_once_nothing_is_in_flight():
    state = t.State(version="x", commit="y")
    stopped = threading.Event()

    class S:
        def shutdown(self):
            stopped.set()

    state.recycle = True
    state.busy = 1
    threading.Thread(target=t.idle_watch, args=(S(), state, 0, 0.01), daemon=True).start()
    assert not stopped.wait(0.1)  # a request is still being answered
    with state.mu:
        state.busy = 0
    assert stopped.wait(2)


def test_log_is_one_json_line(capsys):
    t.log("info", "hello", n=1)
    line = capsys.readouterr().out
    assert line.count("\n") == 1
    rec = json.loads(line)
    assert rec["msg"] == "hello" and rec["svc"] == "learnbox-tts" and rec["level"] == "info" and rec["n"] == 1 and rec["ts"]
