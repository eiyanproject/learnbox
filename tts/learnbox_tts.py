"""learnbox-tts: reads lesson text aloud for the Listen player.

A small HTTP service on a Unix socket only - no TCP at all. learnbox (the Go
service) is its only client: it extracts the text, keeps the audio cache, and
asks for one chunk at a time:

    POST /render {"text": "...", "voice": "af_heart:50,bf_emma:50", "lang": "en-gb"}
      -> audio/ogg (Opus), header X-Audio-Seconds

plus the homelab service contract: /healthz, /readyz (the model is loaded),
/metrics, and one-line JSON logs to stdout.

systemd starts it on the first connection (learnbox-tts.socket) and it exits
after LEARNBOX_TTS_IDLE seconds without a request, so its memory (~550 MB with
the model loaded) is held only while someone is listening. It also exits after
a render that leaves it above LEARNBOX_TTS_RSS_MAX_MB (900): it holds ~840 MB
after long chunks, so more means something grew, and the unit's MemoryMax
would kill it in the middle of a render. The socket starts a fresh one on the next request.

The voice is Kokoro-82M through kokoro-onnx. Each chunk is then cleaned up with
ffmpeg, a separate program: band-pass, de-esser, compressor, and a two-pass
loudness normalisation to -16 LUFS so every chunk plays at the same level.
"""

from __future__ import annotations

import datetime
import http.server
import json
import math
import os
import re
import socket
import socketserver
import subprocess
import sys
import threading
import time
from collections.abc import Callable
from typing import Any, Protocol

import numpy as np
from prometheus_client import CollectorRegistry, Counter, Gauge, Histogram, generate_latest

SVC = "learnbox-tts"
SAMPLE_RATE = 24000  # Kokoro's output rate
MAX_CHARS = 1000  # learnbox sends ~300; anything longer is a mistake
LANGS = {"en-us", "en-gb"}

# The owner's chain, chosen by ear (2026-12-16). Changing it changes the
# sound of new audio only: learnbox keys its cache on a hash of this file,
# so old audio is re-rendered rather than mixed with new.
PRE = "highpass=f=80,lowpass=f=10000,deesser=i=0.7:m=0.5:f=0.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=1"
LOUDNORM = "loudnorm=I=-16:TP=-1.5:LRA=7"
OPUS = ["-c:a", "libopus", "-b:a", "32k", "-ar", str(SAMPLE_RATE), "-ac", "1", "-f", "ogg"]


def log(level: str, msg: str, **kv: Any) -> None:
    rec = {"ts": datetime.datetime.now(datetime.UTC).isoformat(timespec="milliseconds"), "level": level, "msg": msg, "svc": SVC}
    rec.update(kv)
    print(json.dumps(rec), flush=True)


# --- voices

VOICE_NAME = re.compile(r"^[a-z]{2}_[a-z]+$")


def parse_voice(spec: str) -> list[tuple[str, float]]:
    """'af_heart:50,bf_emma:50' -> [('af_heart', 0.5), ('bf_emma', 0.5)].
    A single name is weight 1. Weights are relative and need not sum to 100."""
    if not spec or len(spec) > 64:
        raise ValueError("voice: give a name like af_heart, or a blend like af_heart:50,bf_emma:50")
    parts: list[tuple[str, float]] = []
    for item in spec.split(","):
        name, _, weight = item.strip().partition(":")
        if not VOICE_NAME.match(name):
            raise ValueError(f"voice: bad name {name!r}")
        try:
            w = float(weight) if weight else 1.0
        except ValueError:
            raise ValueError(f"voice: bad weight {weight!r}") from None
        if not math.isfinite(w) or w <= 0:
            raise ValueError(f"voice: weight must be positive, got {weight!r}")
        parts.append((name, w))
    total = sum(w for _, w in parts)
    return [(n, w / total) for n, w in parts]


class Engine(Protocol):
    voices: list[str]

    def style(self, name: str) -> np.ndarray: ...

    def create(self, text: str, voice: np.ndarray, speed: float, lang: str) -> tuple[np.ndarray, int]: ...


def blend(engine: Engine, parts: list[tuple[str, float]]) -> np.ndarray:
    for name, _ in parts:
        if name not in engine.voices:
            raise ValueError(f"voice: no voice called {name!r}")
    return sum(w * engine.style(n) for n, w in parts)  # type: ignore[return-value]


class KokoroEngine:
    """The real model. One inference thread: measured fastest per CPU second,
    and it leaves the CT's other core to learner checks."""

    def __init__(self, model: str, voices: str, threads: int) -> None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro

        opts = ort.SessionOptions()
        opts.intra_op_num_threads = threads
        opts.inter_op_num_threads = 1
        opts.log_severity_level = 3
        # Memory patterns are planned and kept per input shape, and every
        # chunk is a new length. Measured over 20 renders: up to 200
        # characters peaked at 924 MB with them and 707 MB without; up to 300,
        # 839 MB without (the unit's cap is 1000 MB). Same speed either way.
        opts.enable_mem_pattern = False
        sess = ort.InferenceSession(model, opts, providers=["CPUExecutionProvider"])
        self.k = Kokoro.from_session(sess, voices)
        self.voices = list(self.k.get_voices())

    def style(self, name: str) -> np.ndarray:
        return np.asarray(self.k.get_voice_style(name))

    def create(self, text: str, voice: np.ndarray, speed: float, lang: str) -> tuple[np.ndarray, int]:
        samples, sr = self.k.create(text, voice=voice, speed=speed, lang=lang)
        return np.asarray(samples, dtype=np.float32), int(sr)


# --- post-processing (ffmpeg, a separate program)


def _ffmpeg(args: list[str], data: bytes) -> subprocess.CompletedProcess[bytes]:
    cmd = [os.environ.get("LEARNBOX_TTS_FFMPEG", "ffmpeg"), "-hide_banner", "-nostats", "-nostdin", *args]
    p = subprocess.run(cmd, input=data, capture_output=True, timeout=120, check=False)  # fixed argv, no shell
    if p.returncode != 0:
        raise RuntimeError("ffmpeg failed: " + p.stderr.decode(errors="replace")[-400:])
    return p


def _loudnorm_json(stderr: bytes) -> dict[str, str]:
    text = stderr.decode(errors="replace")
    start = text.rfind("{")
    end = text.rfind("}")
    if start < 0 or end < start:
        raise RuntimeError("ffmpeg loudnorm printed no measurement")
    return json.loads(text[start : end + 1])


def measure(ogg: bytes) -> dict[str, str]:
    """Loudness of encoded audio, as loudnorm reports it (for tests and checks)."""
    p = _ffmpeg(["-i", "pipe:0", "-af", LOUDNORM + ":print_format=json", "-f", "null", "-"], ogg)
    return _loudnorm_json(p.stderr)


def encode(samples: np.ndarray, sr: int) -> bytes:
    """Filters and loudness-normalises float samples, and returns Ogg Opus.
    Two passes: the first measures, the second applies one fixed gain (linear
    loudnorm), so a chunk's own dynamics are kept."""
    raw = np.ascontiguousarray(samples, dtype="<f4").tobytes()
    src = ["-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "pipe:0"]
    first = _ffmpeg([*src, "-af", PRE + "," + LOUDNORM + ":print_format=json", "-f", "null", "-"], raw)
    m = _loudnorm_json(first.stderr)
    try:
        values = [float(m[k]) for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")]
        finite = all(math.isfinite(v) for v in values)
    except (KeyError, ValueError):
        finite = False
    if finite:
        chain = (
            f"{PRE},{LOUDNORM}:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
            f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
            f":offset={m['target_offset']}:linear=true"
        )
    else:
        chain = PRE  # silence, or too short to measure: nothing to normalise
    return _ffmpeg([*src, "-af", chain, *OPUS, "pipe:1"], raw).stdout


class Renderer:
    """Text -> filtered Opus. One render at a time: the model is not shared
    between threads, and the CT has two cores."""

    def __init__(self, engine: Engine, encode: Callable[[np.ndarray, int], bytes] = encode) -> None:
        self.engine = engine
        self.encode = encode
        self.lock = threading.Lock()

    def render(self, text: str, voice: str, lang: str) -> tuple[bytes, float]:
        text = (text or "").strip()
        if not text or len(text) > MAX_CHARS:
            raise ValueError(f"text: 1 to {MAX_CHARS} characters")
        if lang not in LANGS:
            raise ValueError(f"lang: one of {sorted(LANGS)}")
        style = blend(self.engine, parse_voice(voice))
        with self.lock:
            samples, sr = self.engine.create(text, style, 1.0, lang)
            return self.encode(samples, sr), len(samples) / sr


# --- the service


class State:
    def __init__(self, version: str, commit: str) -> None:
        self.ready = threading.Event()
        self.load_error = ""
        self.renderer: Renderer | None = None
        self.last = time.monotonic()
        self.busy = 0
        self.rss_max = 0  # bytes; above it after a render, exit when quiet. 0: never
        self.recycle = False
        self.mu = threading.Lock()
        self.reg = CollectorRegistry()
        Gauge("learnbox_tts_build_info", "Running version.", ["version", "commit"], registry=self.reg).labels(version, commit).set(1)
        self.reqs = Counter("learnbox_tts_requests", "HTTP requests.", ["route", "method", "status"], registry=self.reg)
        self.dur = Histogram(
            "learnbox_tts_request_duration_seconds",
            "HTTP request latency.",
            ["route"],
            buckets=(0.005, 0.05, 0.5, 1, 2.5, 5, 10, 20, 40, 80),
            registry=self.reg,
        )
        self.errs = Counter("learnbox_tts_errors", "Errors by kind.", ["kind"], registry=self.reg)
        self.audio = Counter("learnbox_tts_audio_seconds", "Seconds of audio rendered.", registry=self.reg)


ROUTES = {("GET", "/healthz"), ("GET", "/readyz"), ("GET", "/metrics"), ("POST", "/render")}


class Handler(http.server.BaseHTTPRequestHandler):
    server: Server
    server_version = SVC

    def log_message(self, format: str, *args: Any) -> None:
        pass  # requests are logged once, as JSON, in _serve

    def do_GET(self) -> None:
        self._serve("GET")

    def do_POST(self) -> None:
        self._serve("POST")

    def _serve(self, method: str) -> None:
        st = self.server.state
        start = time.monotonic()
        path = self.path.split("?", 1)[0]
        route = path if (method, path) in ROUTES else "unmatched"
        with st.mu:
            st.busy += 1
        try:
            status = self._route(st, method, path)
        finally:
            with st.mu:
                st.busy -= 1
                st.last = time.monotonic()
        dur = time.monotonic() - start
        st.reqs.labels(route, method, str(status)).inc()
        st.dur.labels(route).observe(dur)
        if method != "GET" or status >= 400:
            log("error" if status >= 500 else "info", "request", route=route, method=method, status=status, dur_ms=int(dur * 1000))

    def _send(self, status: int, body: bytes, ctype: str, extra: dict[str, str] | None = None) -> int:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)
        return status

    def _json(self, status: int, obj: dict[str, Any]) -> int:
        return self._send(status, json.dumps(obj).encode(), "application/json")

    def _route(self, st: State, method: str, path: str) -> int:
        if (method, path) == ("GET", "/healthz"):
            return self._json(200, {"status": "ok"})
        if (method, path) == ("GET", "/readyz"):
            ok = st.ready.is_set() and not st.load_error
            return self._json(200 if ok else 503, {"ready": ok, "error": st.load_error or None})
        if (method, path) == ("GET", "/metrics"):
            return self._send(200, generate_latest(st.reg), "text/plain; version=0.0.4")
        if (method, path) == ("POST", "/render"):
            return self._render(st)
        st.errs.labels("not_found").inc()
        return self._json(404, {"error": "no such endpoint"})

    def _render(self, st: State) -> int:
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 16384:
                raise ValueError("body too large")
            req = json.loads(self.rfile.read(n) or b"null")
            if not isinstance(req, dict):
                raise TypeError("body: a JSON object with text, voice and lang")
            text, voice, lang = req.get("text"), req.get("voice"), req.get("lang")
            if not all(isinstance(v, str) for v in (text, voice, lang)):
                raise TypeError("text, voice and lang are required strings")
        except (ValueError, TypeError) as e:  # json.JSONDecodeError is a ValueError
            st.errs.labels("bad_request").inc()
            return self._json(400, {"error": str(e)})
        st.ready.wait()
        if st.load_error or st.renderer is None:
            st.errs.labels("model").inc()
            return self._json(503, {"error": "model not loaded: " + st.load_error})
        try:
            audio, seconds = st.renderer.render(text, voice, lang)  # type: ignore[arg-type]
        except ValueError as e:
            st.errs.labels("bad_request").inc()
            return self._json(400, {"error": str(e)})
        except Exception as e:  # noqa: BLE001 - reported, never crashes the service
            st.errs.labels("render").inc()
            log("error", "render failed", err=str(e)[:400])
            return self._json(500, {"error": "render failed"})
        st.audio.inc(seconds)
        if st.rss_max and (used := rss()) > st.rss_max:
            with st.mu:
                st.recycle = True
            log("info", "memory high, restarting when idle", rss_mb=used >> 20, max_mb=st.rss_max >> 20)
        return self._send(200, audio, "audio/ogg", {"X-Audio-Seconds": f"{seconds:.3f}"})


class Server(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True
    state: State


def make_server(sock: socket.socket, state: State) -> Server:
    srv = Server("", Handler, bind_and_activate=False)
    srv.socket.close()
    srv.socket = sock
    srv.state = state
    return srv


def listen_socket(fd: int, path: str) -> socket.socket:
    """The socket systemd passed in (socket activation), or, for development,
    a new one at path, readable by its owner only."""
    if os.environ.get("LISTEN_PID") == str(os.getpid()) and int(os.environ.get("LISTEN_FDS", "0")) >= 1:
        return socket.socket(fileno=fd)
    if not path:
        raise SystemExit("no socket: start from learnbox-tts.socket, or set LEARNBOX_TTS_SOCKET")
    if os.path.exists(path):
        os.unlink(path)
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.bind(path)
    os.chmod(path, 0o600)
    s.listen(16)
    return s


def rss() -> int:
    """This process's resident memory in bytes; 0 where /proc is missing."""
    try:
        with open("/proc/self/statm") as f:
            return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE")
    except (OSError, ValueError, IndexError):
        return 0


def idle_watch(server: Any, state: State, idle: float, every: float = 5.0) -> None:
    """Stops the server, with no request in flight, after idle seconds
    without one (0: never), or once a render asked for a restart."""
    while True:
        time.sleep(every)
        with state.mu:
            if state.busy:
                continue
            recycle = state.recycle
            quiet = idle > 0 and time.monotonic() - state.last > idle
        if recycle or quiet:
            log("info", "memory high, exiting" if recycle else "idle, exiting", idle_s=idle)
            server.shutdown()
            return


def load(state: State, model: str, voices: str, threads: int) -> None:
    start = time.monotonic()
    try:
        state.renderer = Renderer(KokoroEngine(model, voices, threads))
        log("info", "model loaded", model=os.path.basename(model), load_s=round(time.monotonic() - start, 2))
    except Exception as e:  # noqa: BLE001 - /readyz reports it
        state.load_error = f"{type(e).__name__}: {e}"[:300]
        state.errs.labels("model").inc()
        log("error", "model load failed", err=state.load_error)
    finally:
        state.ready.set()


def main() -> None:  # pragma: no cover - wiring, exercised end to end
    env = os.environ.get
    home = env("LEARNBOX_TTS_HOME", "/opt/learnbox-tts")
    state = State(version=env("LEARNBOX_TTS_VERSION", "dev"), commit=env("LEARNBOX_TTS_COMMIT", "unknown"))
    sock = listen_socket(3, env("LEARNBOX_TTS_SOCKET", ""))
    threading.Thread(
        target=load,
        args=(
            state,
            env("LEARNBOX_TTS_MODEL", home + "/models/kokoro.onnx"),
            env("LEARNBOX_TTS_VOICES", home + "/models/voices.bin"),
            int(env("LEARNBOX_TTS_THREADS", "1")),
        ),
        daemon=True,
    ).start()
    state.rss_max = int(env("LEARNBOX_TTS_RSS_MAX_MB", "900")) << 20
    srv = make_server(sock, state)
    idle = float(env("LEARNBOX_TTS_IDLE", "600"))
    threading.Thread(target=idle_watch, args=(srv, state, idle), daemon=True).start()
    log("info", "listening", idle_s=idle)
    srv.serve_forever()
    sys.exit(0)


if __name__ == "__main__":  # pragma: no cover
    main()
