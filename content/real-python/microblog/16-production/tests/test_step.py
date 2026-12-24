import http.client
import json
import os
import re
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from conftest import ROOT, page

BIN = Path(sys.executable).parent
KEY = "a-key-for-the-checks-only"


def environment(**more):
    return {**os.environ, "APP_ENV": "production", "SECRET_KEY": KEY, "TRUSTED_HOSTS": "", **more}


class Server:
    """The learner's app in gunicorn, as on a real server."""

    def __init__(self, tmp_path, **env):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        self.out, self.err = tmp_path / "out", tmp_path / "err"
        with self.out.open("wb") as out, self.err.open("wb") as err:
            self.process = subprocess.Popen(
                [BIN / "gunicorn", "microblog:app", "--bind", f"127.0.0.1:{self.port}"],
                cwd=ROOT, env=environment(**env), stdout=out, stderr=err,
            )  # fmt: skip
        end = time.monotonic() + 45
        while time.monotonic() < end:
            if self.process.poll() is not None:
                break
            try:
                self.get("/healthz")
                return
            except OSError:
                time.sleep(0.2)
        self.stop()
        said = self.err.read_text(encoding="utf-8").strip().splitlines() or ["nothing"]
        pytest.fail(f"gunicorn did not start. Its last line: {said[-1]}", pytrace=False)

    def get(self, path, host=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=20)
        c.request("GET", path, headers={"Host": host} if host else {})
        r = c.getresponse()
        body = r.read().decode()
        c.close()
        return r.status, body

    def stop(self):
        """Ask it to stop, and return how it ended."""
        if self.process.poll() is None:
            self.process.send_signal(signal.SIGTERM)
        try:
            return self.process.wait(20)
        except subprocess.TimeoutExpired:
            self.process.kill()
            return None

    def lines(self):
        """Its log: standard output, line by line."""
        return [x for x in self.out.read_text(encoding="utf-8").splitlines() if x.strip()]


@pytest.fixture
def serve(tables, tmp_path):
    started = []

    def start(**env):
        started.append(Server(tmp_path, **env))
        return started[-1]

    yield start
    for server in started:
        server.stop()


def parsed(lines):
    out = []
    for line in lines:
        try:
            out.append(json.loads(line))
        except ValueError:
            pytest.fail(f"In production, every line on standard output must be JSON. This one is not: {line[:200]}", pytrace=False)
    return out


def test_no_secret_key_no_app():
    code = "import microblog"
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=environment(SECRET_KEY=""), capture_output=True, text=True, timeout=60)
    assert r.returncode != 0, "With APP_ENV=production and no SECRET_KEY, the app started. create_app() must raise a RuntimeError."
    assert "SECRET_KEY" in r.stderr.strip().splitlines()[-1], "The error must name SECRET_KEY, so that people know what to set."
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=environment(SECRET_KEY="", APP_ENV=""), capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, "On your own machine, without APP_ENV, the app must still start without a SECRET_KEY."


def test_the_settings_of_gunicorn():
    file = ROOT / "gunicorn.conf.py"
    assert file.exists(), "There is no gunicorn.conf.py yet."
    settings = {}
    exec(compile(file.read_text(encoding="utf-8"), str(file), "exec"), settings)
    assert settings.get("bind") == "0.0.0.0:5000", f"bind is {settings.get('bind')!r}, expected '0.0.0.0:5000'."
    assert settings.get("workers", 1) >= 2, "Set workers to 2, so that one can crash while the other answers."


def test_healthz_and_readyz(tables, client):
    r = client.get("/healthz")
    assert r.status_code == 200 and r.json == {"status": "ok"}, '/healthz must answer 200 and {"status": "ok"}.'
    r = client.get("/readyz")
    assert r.status_code == 200, f"/readyz answered {r.status_code} with {r.text.strip()[:200]}. The database and Redis are up."
    assert r.json == {"status": "ok", "database": "ok", "redis": "ok"}, f"/readyz gave {r.json}."


def test_readyz_when_redis_is_down(tables, client, site, monkeypatch):
    monkeypatch.setitem(site.config, "REDIS_URL", "unix:///nowhere/redis.sock")
    r = client.get("/readyz")
    assert r.status_code == 503 and r.json == {"status": "down", "database": "ok", "redis": "down"}, f"With Redis down, /readyz answered {r.status_code} and {r.text.strip()[:200]}."
    assert client.get("/healthz").status_code == 200, "/healthz must not depend on Redis."


def test_it_runs_in_gunicorn_and_logs_json(serve):
    server = serve()
    assert server.get("/login")[0] == 200, "The login page does not work in gunicorn."
    server.get("/reset_password/a-real-token")
    server.get("/nowhere")
    ended = server.stop()
    assert ended == 0, "gunicorn did not stop in 20 seconds when it was asked to."
    log = parsed(server.lines())
    for line in log:
        assert {"ts", "level", "msg", "svc"} <= set(line), f"Each line needs ts, level, msg and svc. This one has: {', '.join(line)}."
        assert line["svc"] == "microblog", f"svc is {line['svc']!r}, expected 'microblog'."
    requests = [(x.get("method"), x.get("route"), x.get("status")) for x in log if "route" in x]
    assert ("GET", "/login", 200) in requests, f"Every request needs one line with method, route and status. Found: {requests[:5]}"
    assert requests.count(("GET", "/login", 200)) == 1, "The request to /login is in the log more than once."
    assert ("GET", "/reset_password/<token>", 302) in requests, "route must be the rule of the route, /reset_password/<token>: request.url_rule.rule."
    assert any(route == "none" and status == 404 for _, route, status in requests), 'A request that has no route must be logged too, with the route "none".'
    assert " INFO in " not in server.err.read_text(encoding="utf-8"), "Flask's own handler writes each line a second time. Remove it: app.logger.removeHandler(default_handler)."
    everything = server.out.read_text(encoding="utf-8") + server.err.read_text(encoding="utf-8")
    assert "a-real-token" not in everything, "The token from the address is in the log. Whoever reads the log could use it."


def test_when_the_database_is_down(serve):
    server = serve(DATABASE_URL="postgresql+psycopg:///no_such_database?host=/run/postgresql")
    assert server.get("/healthz")[0] == 200, "/healthz must answer 200 without the database: the process is alive."
    status, body = server.get("/readyz")
    assert status == 503 and json.loads(body)["database"] == "down", f"Without the database, /readyz answered {status}, expected 503."
    assert "no_such_database" not in body, "/readyz is open to everyone. The reason belongs in the log only."
    server.stop()
    parsed(server.lines())


def test_a_crash_is_one_line_of_the_log(serve):
    import base64

    server = serve(DATABASE_URL="postgresql+psycopg:///no_such_database?host=/run/postgresql")
    c = http.client.HTTPConnection("127.0.0.1", server.port, timeout=20)
    c.request("POST", "/api/tokens", headers={"Authorization": "Basic " + base64.b64encode(b"ann:x").decode(), "Content-Length": "0"})
    assert c.getresponse().status == 500
    c.close()
    server.stop()
    errors = [x for x in parsed(server.lines()) if x["level"].lower() == "error"]
    assert len(errors) == 1, f"One crash gave {len(errors)} lines with the level error, expected 1."
    assert "Traceback" in json.dumps(errors[0]), "The line of a crash needs the traceback, in a field such as error."


def test_only_known_names_are_answered(serve):
    server = serve(TRUSTED_HOSTS="blog.test, localhost")
    assert server.get("/login", host="blog.test")[0] == 200, "TRUSTED_HOSTS has blog.test, so that name must be answered."
    assert server.get("/login", host=f"localhost:{server.port}")[0] == 200, "The port does not matter for TRUSTED_HOSTS."
    status, _ = server.get("/login", host="evil.example")
    assert status == 400, f"A request for evil.example answered {status}, expected 400. Links in mails would lead there."


def test_the_cookie(client):
    page(client, "/login")
    cookie = client.get_cookie("session")
    assert cookie is not None and cookie.http_only and cookie.same_site == "Lax", 'The session cookie needs SameSite: SESSION_COOKIE_SAMESITE = "Lax".'


def test_the_new_library_is_written_down():
    assert re.search(r"^gunicorn", (ROOT / "requirements.txt").read_text(encoding="utf-8"), re.M), "Add gunicorn to requirements.txt."
