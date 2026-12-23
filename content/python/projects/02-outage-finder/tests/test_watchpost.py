import itertools
import types
from datetime import datetime

import main
from watchpost import logs, outages, stats, tools
from watchpost.models import CheckResult, Outage, Status

UP, DOWN = Status.UP, Status.DOWN


def at(minute):
    return datetime(2026, 12, 20, 9, minute)


def check(service, minute, status):
    return CheckResult(at(minute), service, status)


def test_parse_line():
    line = "2026-12-20T09:00:00 [shop] up 42ms\n"
    want = {"when": "2026-12-20T09:00:00", "service": "shop", "status": "up", "ms": "42"}
    got = logs.parse_line(line)
    assert got == want, f"parse_line({line!r}) gave {got!r}; expected {want!r}"
    line = "2026-12-20T09:01:00 [db-1.lan] down -"
    want = {"when": "2026-12-20T09:01:00", "service": "db-1.lan", "status": "down", "ms": None}
    got = logs.parse_line(line)
    assert got == want, f"parse_line({line!r}) gave {got!r}; expected {want!r}"


def test_parse_line_rejects_other_lines():
    for line in [
        "", "2026-12-20T09:0", "2026-12-20T09:00:00 [shop] up", "2026-12-20T09:00:00 [] up 4ms",
        "2026-12-20T09:00:00 [shop] up 42ms and more", "x 2026-12-20T09:00:00 [shop] up 42ms",
    ]:
        got = logs.parse_line(line)
        assert got is None, f"parse_line({line!r}) gave {got!r}; expected None: match the whole line"


def test_to_result():
    fields = {"when": "2026-12-20T09:00:00", "service": "shop", "status": "up", "ms": "42"}
    got, want = logs.to_result(fields), CheckResult(at(0), "shop", UP, 42)
    assert got == want, f"to_result gave {got!r}; expected {want!r}"
    got = logs.to_result(fields | {"status": "down", "ms": None})
    want = CheckResult(at(0), "shop", DOWN, None)
    assert got == want, f"to_result gave {got!r}; expected {want!r}"


def test_to_result_rejects_bad_values():
    good = {"when": "2026-12-20T09:00:00", "service": "shop", "status": "up", "ms": "42"}
    for bad in [{"status": "asleep"}, {"when": "2026-13-45T09:00:00"}]:
        try:
            got = logs.to_result(good | bad)
        except ValueError:
            continue
        raise AssertionError(f"to_result with {bad} gave {got!r}; expected a ValueError")


def fake_parsers(monkeypatch):
    """Stand-ins, so read_results does not depend on your two parsers."""
    def to_result(fields):
        if fields["n"] == "bad":
            raise ValueError("bad value")
        return "result " + fields["n"]

    monkeypatch.setattr(logs, "parse_line", lambda line: None if line == "junk" else {"n": line})
    monkeypatch.setattr(logs, "to_result", to_result)


def test_read_results(monkeypatch):
    fake_parsers(monkeypatch)
    got = list(logs.read_results(["1", "junk", "2", "bad", "3"]))
    want = ["result 1", "result 2", "result 3"]
    assert got == want, f"read_results gave {got!r}; expected {want!r}: skip only the bad lines"


def test_read_results_is_lazy(monkeypatch):
    fake_parsers(monkeypatch)
    taken = []

    def endless():
        for n in itertools.count():
            assert n < 100, "read_results read 100 lines before giving one result: yield as you go"
            taken.append(n)
            yield str(n)

    got = list(itertools.islice(logs.read_results(endless()), 2))
    assert got == ["result 0", "result 1"], f"the first two results are {got!r}"
    assert taken == [0, 1], f"for two results it read lines {taken}; expected only the first two"


def test_find_outages():
    found = list(outages.find_outages([
        check("shop", 0, UP), check("blog", 0, DOWN),
        check("shop", 1, DOWN), check("blog", 1, DOWN),
        check("shop", 2, UP), check("blog", 2, DOWN),
        check("shop", 3, UP), check("blog", 3, UP),
    ]))
    want = [Outage("shop", at(1), at(2), 1), Outage("blog", at(0), at(3), 3)]
    assert found == want, f"find_outages gave\n{found}; expected\n{want}"


def test_find_outages_still_going_on():
    found = list(outages.find_outages([
        check("mail", 0, DOWN), check("shop", 1, DOWN), check("shop", 2, UP),
        check("shop", 3, DOWN), check("mail", 4, DOWN),
    ]))
    want = [Outage("shop", at(1), at(2), 1), Outage("mail", at(0), None, 2), Outage("shop", at(3), None, 1)]
    assert found == want, f"find_outages gave\n{found}; expected\n{want}"


def test_find_outages_yields_as_soon_as_one_ends():
    def results():
        yield check("shop", 0, DOWN)
        yield check("shop", 1, UP)
        raise AssertionError("the outage had ended, but find_outages read on before yielding it")

    got = next(outages.find_outages(results()))
    assert got == Outage("shop", at(0), at(1), 1), f"the first outage is {got!r}"


def test_count_statuses():
    got = stats.count_statuses(iter([
        check("shop", 0, UP), check("blog", 0, DOWN), check("shop", 1, UP), check("shop", 2, DOWN),
    ]))
    want = {"shop": {UP: 2, DOWN: 1}, "blog": {DOWN: 1}}
    assert got == want, f"count_statuses gave {got!r}; expected {want!r}"
    assert got["blog"][UP] == 0, "a status that never happened should count 0: use Counter"


def failing(times, error):
    """A function that raises `times` times, then returns its arguments."""
    calls = []

    def fetch(*args, **kwargs):
        """Fetch it."""
        calls.append(args)
        if len(calls) <= times:
            raise error
        return args, kwargs

    return fetch, calls


def test_retry(monkeypatch):
    waits = []
    monkeypatch.setattr(tools, "time", types.SimpleNamespace(sleep=waits.append))
    fetch, calls = failing(2, OSError("busy"))
    got = tools.retry(times=3, on=OSError, delay=0.5)(fetch)("a", key=1)
    assert got == (("a",), {"key": 1}), f"the third try worked, but the call returned {got!r}"
    assert len(calls) == 3, f"it called the function {len(calls)} times; expected 3"
    assert waits == [0.5, 0.5], f"it waited {waits}; expected 0.5 s between tries: [0.5, 0.5]"


def test_retry_gives_up():
    for times_it_fails, error, want_calls in [(9, OSError("busy"), 3), (9, KeyError("x"), 1)]:
        fetch, calls = failing(times_it_fails, error)
        try:
            got = tools.retry(times=3, on=OSError)(fetch)()
        except type(error):
            pass
        else:
            raise AssertionError(f"it always raised {error!r}, but the call returned {got!r}; let it through")
        assert len(calls) == want_calls, f"for {error!r} it made {len(calls)} calls; expected {want_calls}"


def test_retry_keeps_the_name():
    fetch, _ = failing(0, None)
    got = tools.retry(times=2, on=OSError)(fetch)
    assert (got.__name__, got.__doc__) == ("fetch", "Fetch it."), (
        f"the decorated function is called {got.__name__!r}; use functools.wraps"
    )


def test_atomic_write(tmp_path):
    path = tmp_path / "report.txt"
    path.write_text("old")
    with tools.atomic_write(path) as f:
        f.write("new")
        f.flush()
        during = path.read_text()
        assert during == "old", f"inside the block the real file already says {during!r}; write to .tmp"
        assert (tmp_path / "report.txt.tmp").exists(), "there is no report.txt.tmp during the block"
    got = path.read_text()
    assert got == "new", f"after the block the file says {got!r}; expected 'new'"
    left = sorted(p.name for p in tmp_path.iterdir())
    assert left == ["report.txt"], f"after the block the folder holds {left}; expected only report.txt"


def test_atomic_write_when_the_block_fails(tmp_path):
    path = tmp_path / "report.txt"
    path.write_text("old")
    try:
        with tools.atomic_write(path) as f:
            f.write("half")
            raise KeyError("stopped")
    except KeyError:
        pass
    else:
        raise AssertionError("the block raised KeyError, but atomic_write swallowed it")
    assert path.read_text() == "old", "a failed block changed the real file"
    left = sorted(p.name for p in tmp_path.iterdir())
    assert left == ["report.txt"], f"after a failed block the folder holds {left}; remove the .tmp file"


def test_whole_program(tmp_path, capsys):
    log, report = tmp_path / "watch.log", tmp_path / "report.txt"
    main.make_log(log, checks=2000)
    main.report(log, report)
    shown = capsys.readouterr().out
    assert report.read_text() == shown, "the report file and the printed report differ"
    for line in ["backup         2000", "STILL DOWN: backup since 2026-12-02 08:55, 25 checks"]:
        assert line in shown, f"the report has no line starting {line!r}:\n{shown}"


def test_whole_program_checks_services(tmp_path):
    log = tmp_path / "watch.log"
    main.check(log)
    got = {r.service: r.status.value for r in logs.from_log(log)}
    want = {"shop": "up", "blog": "up", "mail": "up", "backup": "down"}
    assert got == want, f"after a check the log says {got!r}; expected {want!r} (mail needs retry)"
