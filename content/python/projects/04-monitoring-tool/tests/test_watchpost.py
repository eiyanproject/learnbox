import asyncio
import json
import logging
import re
import signal
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

from watchpost import cli, logs, plugins, server
from watchpost.registry import Registry

HERE = Path(__file__).parent


def parse(*argv):
    try:
        return vars(cli.build_parser().parse_args(argv))
    except SystemExit as e:
        return f"exit {e.code}"


def test_build_parser():
    shared = {"services": "data/services.txt", "demo": False, "verbose": False}
    for argv, want in [
        (["check"], shared | {"command": "check", "timeout": 1.0}),
        (["watch"], shared | {"command": "watch", "timeout": 1.0, "every": 1.0, "rounds": 3}),
        (["serve"], shared | {"command": "serve", "timeout": 1.0, "every": 1.0, "port": 0}),
        (["--demo", "-v", "--services", "a.txt", "watch", "--rounds", "5", "--every", "0.5", "--timeout", "2"],
         {"services": "a.txt", "demo": True, "verbose": True, "command": "watch",
          "timeout": 2.0, "every": 0.5, "rounds": 5}),
        (["serve", "--port", "8090"], shared | {"command": "serve", "timeout": 1.0, "every": 1.0, "port": 8090}),
    ]:
        got = parse(*argv)
        assert got == want, f"{' '.join(argv)!r} was read as\n{got!r}; expected\n{want!r}"


def test_build_parser_rejects(capsys):
    for argv in [[], ["fly"], ["watch", "--rounds", "many"], ["check", "--rounds", "2"], ["check", "--port", "1"]]:
        got = parse(*argv)
        assert got == "exit 2", f"{' '.join(argv)!r} gave {got!r}; expected argparse to exit with status 2"


def test_register():
    reg = Registry()

    class A: ...
    class B: ...

    got = reg.register("http")(A)
    assert got is A, f"the decorator returned {got!r}; it must give the class back"
    reg.register("tcp")(B)
    reg.register("http")(A)  # the same class again is allowed
    assert reg.kinds == {"http": A, "tcp": B}, f"kinds is {reg.kinds!r}; expected http and tcp"
    try:
        reg.register("http")(B)
    except ValueError:
        pass
    else:
        raise AssertionError("a second class for the kind 'http' was accepted; expected a ValueError")
    assert reg.kinds["http"] is A, "the refused class replaced the first one"


def test_load_plugins(tmp_path):
    files = {"b.py": "VALUE = 6 * 7\n", "a.py": "raise RuntimeError('boom')\n", "c.py": "def oops(:\n",
             "d.py": "NAME = __name__\n", "_private.py": "raise RuntimeError('private')\n", "notes.txt": "no\n"}
    for name, text in files.items():
        (tmp_path / name).write_text(text)
    modules, errors = plugins.load_plugins(tmp_path)
    assert sorted(modules) == ["b", "d"], f"loaded {sorted(modules)}; expected b and d"
    assert modules["b"].VALUE == 42, "plugin b was not run"
    assert modules["d"].NAME == "plugins.d", f"plugin d is named {modules['d'].NAME!r}; expected 'plugins.d'"
    assert sorted(errors) == ["a", "c"], f"errors for {sorted(errors)}; expected a and c"
    assert errors["a"] == "RuntimeError: boom", f"the error for a is {errors['a']!r}; expected 'RuntimeError: boom'"
    assert errors["c"].startswith("SyntaxError: "), f"the error for c is {errors['c']!r}"


def record(msg="up in %d ms", args=(42,), level=logging.INFO, exc_info=None, **extra):
    r = logging.LogRecord("watchpost.runner", level, "f.py", 1, msg, args, exc_info)
    vars(r).update(extra)
    return r


def test_service_filter():
    r = record()
    keep = logs.ServiceFilter().filter(r)
    assert keep, f"filter returned {keep!r}; return True, or the record is dropped"
    assert vars(r).get("service", "missing") is None, "outside a check record.service should be None"
    token = logs.current_service.set("shop")
    try:
        r = record()
        logs.ServiceFilter().filter(r)
    finally:
        logs.current_service.reset(token)
    got = vars(r).get("service", "missing")
    assert got == "shop", f"record.service is {got!r}; expected 'shop'"


def test_json_formatter():
    text = logs.JsonFormatter().format(record(service="shop"))
    assert "\n" not in text, "the JSON must be on one line"
    got = json.loads(text)
    when = datetime.fromisoformat(got.pop("ts"))
    assert when.utcoffset() == timedelta(0), f"ts is {when.isoformat()!r}; expected a time in UTC"
    want = {"level": "info", "msg": "up in 42 ms", "service": "shop"}
    assert got == want, f"apart from ts the line holds {got!r}; expected {want!r}"


def test_json_formatter_leaves_out_what_is_missing():
    for r in [record(), record(service=None)]:
        got = json.loads(logs.JsonFormatter().format(r))
        assert sorted(got) == ["level", "msg", "ts"], f"the keys are {sorted(got)}; expected level, msg and ts"


def test_json_formatter_errors():
    try:
        {}["x"]
    except KeyError:
        r = record("check failed", (), logging.ERROR, sys.exc_info())
    got = json.loads(logs.JsonFormatter().format(r))
    assert got.get("error") == "KeyError: 'x'", f"error is {got.get('error')!r}; expected \"KeyError: 'x'\""


class Page(server.StatusPage):
    def answer(self, path):
        return b"answer for " + path.encode()


async def talk(data, then_close=True):
    """Send data to handle() over a real connection. Returns what came back."""
    failures = []

    async def handler(reader, writer):
        try:
            await Page(None).handle(reader, writer)
        except BaseException as e:
            failures.append(e)
            writer.close()

    srv = await asyncio.start_server(handler, "127.0.0.1", 0)
    reader, writer = await asyncio.open_connection(*srv.sockets[0].getsockname())
    writer.write(data)
    if then_close:
        writer.write_eof()
    try:
        async with asyncio.timeout(5):
            got = await reader.read()
    except TimeoutError:
        got = "the connection was never closed"
    writer.close()
    srv.close()
    if failures:
        raise failures[0]
    return got


def test_handle():
    for request, want in [
        (b"GET /status HTTP/1.1\r\nHost: x\r\nAccept: */*\r\n\r\n", b"answer for /status"),
        (b"POST /status HTTP/1.1\r\n\r\n", server.response("405 Method Not Allowed", "only GET\n")),
        (b"nonsense\r\n\r\n", server.response("400 Bad Request", "bad request\n")),
    ]:
        # The connection stays open for writing, as a browser's does.
        got = asyncio.run(talk(request, then_close=False))
        assert got == want, f"for {request!r} it sent {got!r}; expected {want!r}"


def test_handle_does_not_wait_for_ever(monkeypatch):
    monkeypatch.setattr(server, "READ_TIMEOUT", 0.1)
    for request in [b"", b"GET /status HTTP/1.1\r\nHost: x\r\n"]:
        got = asyncio.run(talk(request, then_close=False))
        assert got == b"", f"after sending only {request!r}: {got!r}; expected the connection closed, nothing sent"


async def serving(background, stop_after=None):
    """Run serve_until. Returns what happened."""
    seen = {}
    stop = asyncio.Event()

    async def handler(reader, writer):
        writer.write(b"hi")
        writer.close()

    def announce(srv):
        seen["address"] = srv.sockets[0].getsockname()

    server.announce = announce
    task = asyncio.create_task(server.serve_until(stop, handler, 0, background))
    await asyncio.sleep(0.1)
    if stop_after is not None:
        assert "address" in seen or task.done(), "serve_until did not call announce(server)"
        if not task.done():
            reader, writer = await asyncio.open_connection(*seen["address"])
            seen["reply"] = await reader.read()
            writer.close()
        await asyncio.sleep(stop_after)
        stop.set()
    try:
        async with asyncio.timeout(5):
            await task
    except TimeoutError:
        raise AssertionError("serve_until was still running 5 seconds after it should have ended") from None
    finally:
        try:
            _, w = await asyncio.open_connection(*seen["address"])
            w.close()
            seen["closed"] = False
        except (OSError, KeyError):
            seen["closed"] = True
    return seen


def test_serve_until(monkeypatch):
    monkeypatch.setattr(server, "announce", server.announce)  # put back afterwards
    events = []

    async def background():
        events.append("started")
        try:
            await asyncio.sleep(60)
        except asyncio.CancelledError:
            await asyncio.sleep(0.05)
            events.append("cleaned up")
            raise

    seen = asyncio.run(serving(background, stop_after=0))
    assert seen.get("reply") == b"hi", f"a client was sent {seen.get('reply')!r}; expected the handler's b'hi'"
    assert events == ["started", "cleaned up"], (
        f"the background task went through {events}; expected it to be cancelled and waited for"
    )
    assert seen["closed"], "the server still accepts connections after serve_until returned"


def test_serve_until_when_the_background_fails(monkeypatch):
    monkeypatch.setattr(server, "announce", server.announce)

    async def background():
        await asyncio.sleep(0)
        raise LookupError("checks broke")

    try:
        asyncio.run(serving(background))
    except LookupError as e:
        assert str(e) == "checks broke"
    else:
        raise AssertionError("background() raised LookupError, but serve_until did not")


def program(*argv, **kwargs):
    return subprocess.Popen([sys.executable, "main.py", *argv], cwd=HERE, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def test_whole_program_check():
    out, err = program("--demo", "check").communicate(timeout=30)
    got = {line.split()[0]: line.split()[1] for line in out.splitlines() if line.strip()}
    want = {"shop": "up", "blog": "up", "mail": "up", "disk": "up", "api": "down"}
    assert got == want, f"--demo check printed\n{out}{err}\nexpected {want}"
    log = [json.loads(line) for line in err.splitlines()]
    assert [e["level"] for e in log] == ["warning"], f"the log is {log}; expected one warning, about the broken plugin"


def test_whole_program_serve():
    p = program("--demo", "--verbose", "serve", "--every", "0.2")
    try:
        first = p.stdout.readline()
        url = re.search(r"http://\S+", first)
        assert url, f"serve printed {first!r}{p.stderr.read() if p.poll() is not None else ''}"
        rows = []
        for _ in range(50):
            rows = json.load(urllib.request.urlopen(url[0], timeout=5))
            if rows:
                break
            time.sleep(0.1)
        got = {r["service"]: r["status"] for r in rows}
        assert got == {"shop": "up", "blog": "up", "mail": "up", "disk": "up", "api": "down"}, f"/status says {rows}"
        p.send_signal(signal.SIGINT)
        out, err = p.communicate(timeout=15)
    finally:
        p.kill()
    assert "Traceback" not in err, f"Ctrl+C ended in a traceback:\n{err}"
    assert "shop" in out, f"after Ctrl+C the program printed {out!r}; expected the last results"
    log = [json.loads(line) for line in err.splitlines()]
    assert any(e.get("service") == "api" and "HTTP 503" in e["msg"] for e in log), "no log line for the service api"
