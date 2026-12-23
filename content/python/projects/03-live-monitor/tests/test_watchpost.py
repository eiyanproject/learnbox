import asyncio
import contextlib
import threading
import time

import main
from watchpost import alerts, checks, errors, runner, state
from watchpost.alerts import Alert
from watchpost.models import CheckResult, Status
from watchpost.window import RollingWindow

UP, DOWN = Status.UP, Status.DOWN


def raised_by(error):
    """What comes out of check_errors("shop") when `error` goes in."""
    try:
        with errors.check_errors("shop"):
            raise error
    except NotImplementedError:
        raise
    except Exception as e:
        return e
    raise AssertionError(f"check_errors swallowed {error!r}; it must raise")


def test_check_errors():
    for error, reason in [
        (TimeoutError(), "timed out"), (ConnectionRefusedError(), "cannot connect"),
        (OSError("no route"), "cannot connect"), (ValueError("HTTP 503"), "HTTP 503"),
    ]:
        got = raised_by(error)
        assert isinstance(got, errors.CheckFailed), f"{error!r} came out as {got!r}; expected a CheckFailed"
        assert (got.service, got.reason) == ("shop", reason), (
            f"{error!r} gave service {got.service!r}, reason {got.reason!r}; expected 'shop', {reason!r}"
        )
        assert got.__cause__ is error, f"the CheckFailed for {error!r} has __cause__ {got.__cause__!r}: use from"


def test_check_errors_leaves_other_errors_alone():
    error = KeyError("bug")
    got = raised_by(error)
    assert got is error, f"a KeyError came out as {got!r}; it should pass through unchanged"
    with errors.check_errors("shop"):
        value = 1
    assert value == 1


async def ask_server(answer, path="/health"):
    """Run an HttpCheck against a server that gives `answer`."""
    seen = {}
    closed = asyncio.Event()

    async def handle(reader, writer):
        seen["request"] = await reader.readuntil(b"\r\n\r\n")
        writer.write(answer)
        await writer.drain()
        await reader.read()  # returns when the check closes its side
        closed.set()
        writer.close()

    server = await asyncio.start_server(handle, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    try:
        async with asyncio.timeout(5):
            seen["result"] = await checks.HttpCheck("shop", "127.0.0.1", port, path).run()
    except (ValueError, TimeoutError) as e:
        seen["result"] = e
    with contextlib.suppress(TimeoutError):
        async with asyncio.timeout(2):
            await closed.wait()
    seen["closed"] = closed.is_set()
    server.close()
    return seen


def test_http_check():
    seen = asyncio.run(ask_server(b"HTTP/1.1 200 OK\r\n\r\n"))
    assert seen["result"] == "HTTP 200", f"for a 200 answer run() gave {seen['result']!r}; expected 'HTTP 200'"
    want = checks.build_request("127.0.0.1", "/health")
    assert seen["request"] == want, f"the server received {seen['request']!r}; expected {want!r}"
    assert seen["closed"], "the connection was still open after run() returned: close the writer"


def test_http_check_reports_other_answers():
    for answer, text in [(b"HTTP/1.1 503 Busy\r\n\r\n", "HTTP 503"), (b"hello\r\n", "not an HTTP answer")]:
        seen = asyncio.run(ask_server(answer))
        got = seen["result"]
        assert isinstance(got, ValueError) and str(got) == text, (
            f"for the answer {answer!r} run() gave {got!r}; expected ValueError({text!r})"
        )
        assert seen["closed"], f"after the answer {answer!r} the connection stayed open: close it in a finally"


class FakeCheck:
    def __init__(self, name, seconds=0, outcome="fine"):
        self.name, self.seconds, self.outcome = name, seconds, outcome

    async def run(self):
        await asyncio.sleep(self.seconds)
        if isinstance(self.outcome, Exception):
            raise self.outcome
        return self.outcome


@contextlib.contextmanager
def fake_check_errors(service):
    """A stand-in, so run_check does not depend on your check_errors."""
    try:
        yield
    except Exception as e:
        raise errors.CheckFailed(service, f"failed with {type(e).__name__}") from e


def test_run_check(monkeypatch):
    monkeypatch.setattr(runner, "check_errors", fake_check_errors)
    got = asyncio.run(runner.run_check(FakeCheck("shop", 0.05), timeout=5))
    assert (got.service, got.status, got.detail) == ("shop", UP, "fine"), f"a good check gave {got!r}"
    assert 40 <= got.ms < 3000, f"a check of 50 ms has ms={got.ms!r}: measure it in milliseconds"
    assert isinstance(got.ms, int), f"ms is {got.ms!r}; expected a whole number"


def test_run_check_that_fails(monkeypatch):
    monkeypatch.setattr(runner, "check_errors", fake_check_errors)
    for check, reason in [
        (FakeCheck("shop", 0, OSError("x")), "failed with OSError"),
        (FakeCheck("shop", 60), "failed with TimeoutError"),
    ]:
        got = asyncio.run(runner.run_check(check, timeout=0.1))
        assert (got.service, got.status, got.detail) == ("shop", DOWN, reason), (
            f"run_check gave {got!r}; expected shop, DOWN and the detail {reason!r}"
        )


def record_overlap(monkeypatch):
    """Replace run_check with one that counts how many run at once."""
    seen = {"now": 0, "most": 0}

    async def run_check(check, timeout):
        seen["now"] += 1
        seen["most"] = max(seen["most"], seen["now"])
        await asyncio.sleep(check.seconds)
        seen["now"] -= 1
        return f"{check.name} {timeout}"

    monkeypatch.setattr(runner, "run_check", run_check)
    return seen


def test_check_all(monkeypatch):
    seen = record_overlap(monkeypatch)
    slow_first = [FakeCheck(f"s{n}", 0.05 * (4 - n)) for n in range(4)]
    got = asyncio.run(runner.check_all(slow_first, timeout=9, limit=10))
    want = ["s0 9", "s1 9", "s2 9", "s3 9"]
    assert list(got) == want, f"check_all gave {got!r}; expected {want!r}, in the order of the checks"
    assert seen["most"] == 4, f"at most {seen['most']} checks ran at once; expected all 4"


def test_check_all_limit(monkeypatch):
    seen = record_overlap(monkeypatch)
    got = asyncio.run(runner.check_all([FakeCheck(f"s{n}", 0.02) for n in range(9)], timeout=9, limit=3))
    assert len(got) == 9, f"9 checks gave {len(got)} results"
    assert seen["most"] == 3, f"with limit=3, {seen['most']} checks ran at once; expected 3"


def window_of(*names):
    w = RollingWindow(3)
    for n in names:
        w.add(CheckResult(n, UP))
    return w


def test_window_len():
    got = [len(window_of()), len(window_of("a", "b")), len(window_of("a", "b", "c", "d"))]
    assert got == [0, 2, 3], f"windows of size 3 with 0, 2 and 4 results added have len {got}; expected [0, 2, 3]"


def test_window_iter():
    w = window_of("a", "b", "c", "d")
    got = [r.service for r in w]
    assert got == ["b", "c", "d"], f"looping over the window gave {got}; expected ['b', 'c', 'd']"
    assert [r.service for r in w] == got, "looping a second time gave something else: return a new iterator"


def test_window_getitem():
    w = window_of("a", "b", "c", "d")
    got = (w[0].service, w[-1].service)
    assert got == ("b", "d"), f"w[0] and w[-1] are {got}; expected ('b', 'd')"


def test_record():
    latest = state.LatestResults()
    steps = [("shop", UP, False), ("shop", UP, False), ("shop", DOWN, True), ("blog", DOWN, True),
             ("shop", DOWN, False), ("shop", UP, True)]
    for service, status, want in steps:
        got = latest.record(CheckResult(service, status))
        assert got is want, f"record({service}, {status.name}) returned {got!r}; expected {want}"
    got = [(r.service, r.status) for r in latest.snapshot()]
    assert got == [("blog", DOWN), ("shop", UP)], f"afterwards the latest results are {got}"


def test_record_holds_the_lock():
    latest = state.LatestResults()
    unlocked, uses = [], []

    class Watched(dict):
        """Notes every use of the dictionary while the lock is free."""

    def watch(name):
        def method(self, *args):
            uses.append(name)
            if not latest._lock.locked():
                unlocked.append(name)
            return getattr(dict, name)(self, *args)
        return method

    for name in ["get", "__getitem__", "__setitem__", "__contains__", "update", "setdefault", "pop"]:
        setattr(Watched, name, watch(name))
    latest._latest = Watched()
    for status in [UP, DOWN]:
        latest.record(CheckResult("shop", status))
    assert not unlocked, f"self._latest was used without the lock ({', '.join(unlocked)}): put it all in one with"
    assert uses, "record never used self._latest"
    assert not latest._lock.locked(), "the lock was still held after record returned"


class FakeNotifier:
    def __init__(self, error=None, barrier=None):
        self.error, self.barrier, self.sent, self.thread = error, barrier, [], None

    def send(self, alert):
        self.thread = threading.current_thread()
        if self.barrier:
            self.barrier.wait(timeout=5)  # passes only when all are in send()
        self.sent.append(alert)
        if self.error:
            raise self.error


def test_notify_all():
    barrier = threading.Barrier(2)
    notifiers = [FakeNotifier(barrier=barrier), FakeNotifier(barrier=barrier)]
    alert = Alert("shop", DOWN)
    try:
        asyncio.run(alerts.notify_all(notifiers, alert))
    except* threading.BrokenBarrierError:
        raise AssertionError("the notifiers ran one after the other; run them at the same time") from None
    got = [n.sent for n in notifiers]
    assert got == [[alert], [alert]], f"the notifiers were sent {got!r}; expected the alert once each"
    assert all(n.thread is not threading.main_thread() for n in notifiers), (
        "send() ran in the event loop's own thread; use asyncio.to_thread"
    )


def test_notify_all_when_some_fail():
    first, last = OSError("no paper"), OSError("no line")
    notifiers = [FakeNotifier(first), FakeNotifier(), FakeNotifier(last)]
    try:
        asyncio.run(alerts.notify_all(notifiers, Alert("shop", DOWN)))
    except ExceptionGroup as group:
        got = group
    else:
        raise AssertionError("two notifiers failed, but notify_all raised nothing")
    assert got.message == "alerts failed", f"the group's message is {got.message!r}; expected 'alerts failed'"
    assert got.exceptions == (first, last), f"the group holds {got.exceptions!r}; expected {(first, last)!r}"
    assert len(notifiers[1].sent) == 1, "the notifier between the two failing ones was not used"


def test_whole_program(capsys):
    async def go():
        notifier = FakeNotifier()
        demo = await main.start_demo()
        start = time.perf_counter()
        latest = await main.watch(demo, [notifier], rounds=2, every=0, timeout=1)
        return latest, notifier, time.perf_counter() - start

    latest, notifier, took = asyncio.run(go())
    got = {r.service: (r.status.value, r.detail) for r in latest.snapshot()}
    want = {
        "shop": ("up", "HTTP 200"), "blog": ("up", "HTTP 200"), "wiki": ("up", "HTTP 200"),
        "photos": ("up", "HTTP 200"), "mail": ("up", "connected"), "api": ("down", "HTTP 503"),
        "search": ("down", "timed out"), "backup": ("down", "cannot connect"),
    }
    assert got == want, f"after two rounds the services are\n{got}; expected\n{want}"
    got = sorted(a.service for a in notifier.sent)
    assert got == ["api", "backup", "search"], f"alerts were sent for {got}; expected api, backup and search, once each"
    assert "round 2: 8 checks" in capsys.readouterr().out, "the program did not print its second round"


def test_whole_program_survives_a_broken_notifier(capsys):
    async def go():
        await main.watch([FakeCheck("shop", 0, OSError("x"))], [FakeNotifier(OSError("no paper"))], rounds=1)

    asyncio.run(go())
    assert "could not send an alert: no paper" in capsys.readouterr().out
