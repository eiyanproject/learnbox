import types

import main
from watchpost import history, report, services, stats, summary


def result(service, status, when="2026-12-20 09:00", ms=5):
    return {"when": when, "service": service, "status": status, "ms": ms}


def results(*statuses):
    return [result("shop", s) for s in statuses]


def test_parse_service():
    got = services.parse_service("shop = 127.0.0.1:8001")
    want = {"name": "shop", "host": "127.0.0.1", "port": 8001}
    assert got == want, f"parse_service('shop = 127.0.0.1:8001') gave {got!r}; expected {want!r}"
    got = services.parse_service("  my shop=  example.org : 80  ")
    want = {"name": "my shop", "host": "example.org", "port": 80}
    assert got == want, f"with extra spaces it gave {got!r}; expected {want!r}: strip each part"


def test_parse_service_rejects_bad_lines():
    for line in ["shop 127.0.0.1:8001", "shop = 127.0.0.1", "= 127.0.0.1:80", "shop = :80", "shop = a:80a"]:
        try:
            got = services.parse_service(line)
        except ValueError:
            continue
        raise AssertionError(f"parse_service({line!r}) gave {got!r}; expected a ValueError")


def test_load_history(tmp_path):
    path = tmp_path / "history.csv"
    path.write_text("2026-12-20 09:00,shop,up,42\n2026-12-20 10:0\n\n2026-12-20 10:00,blog,down,0\n")
    got = history.load_history(path)
    want = [result("shop", "up", ms=42), result("blog", "down", "2026-12-20 10:00", 0)]
    assert got == want, f"load_history gave {got!r}; expected the two good lines, {want!r}"


def test_load_history_without_a_file(tmp_path):
    got = history.load_history(tmp_path / "missing.csv")
    assert got == [], f"for a file that does not exist it gave {got!r}; expected []"


def test_group_by_service():
    a, b, c = result("shop", "up"), result("blog", "up"), result("shop", "down")
    got = stats.group_by_service([a, b, c])
    want = {"shop": [a, c], "blog": [b]}
    assert got == want, f"group_by_service gave {got!r}; expected {want!r}"
    got = stats.group_by_service([])
    assert got == {}, f"group_by_service([]) gave {got!r}; expected {{}}"


def test_uptime_percent():
    got = stats.uptime_percent(results("up", "down", "up", "up"))
    assert got == 75, f"three up out of four gave {got!r}; expected 75.0"
    got = stats.uptime_percent(results("down"))
    assert got == 0 and got is not None, f"one down result gave {got!r}; expected 0.0"
    got = stats.uptime_percent([])
    assert got is None, f"uptime_percent([]) gave {got!r}; expected None"


def test_longest_outage():
    for statuses, want in [
        (["up", "down", "down", "up", "down"], 2),
        (["down", "up", "down", "down", "down"], 3),
        (["up", "up"], 0),
        ([], 0),
    ]:
        got = stats.longest_outage(results(*statuses))
        assert got == want, f"longest_outage for {statuses} gave {got!r}; expected {want}"


def test_summary(monkeypatch):
    # Stand-ins, so this test does not depend on your two stats functions.
    monkeypatch.setattr(summary, "uptime_percent", lambda rs: ("uptime of", len(rs)))
    monkeypatch.setattr(summary, "longest_outage", lambda rs: ("outage of", len(rs)))
    s = summary.Summary("shop", results("down", "up"))
    got = {k: getattr(s, k, "missing") for k in ["name", "checks", "uptime", "longest_outage", "last_status"]}
    want = {
        "name": "shop", "checks": 2, "uptime": ("uptime of", 2),
        "longest_outage": ("outage of", 2), "last_status": "up",
    }
    assert got == want, f"the attributes are {got!r}; expected {want!r}"
    got = summary.Summary("wiki", []).last_status
    assert got == "unknown", f"with no results last_status is {got!r}; expected 'unknown'"


def test_format_row():
    row = types.SimpleNamespace(name="shop", uptime=99.5, longest_outage=2, last_status="up")
    got, want = report.format_row(row), "shop           99.5%       2  up"
    assert got == want, f"format_row gave\n{got!r}; expected\n{want!r}"
    row = types.SimpleNamespace(name="wiki", uptime=None, longest_outage=0, last_status="unknown")
    got, want = report.format_row(row), "wiki               -       0  unknown"
    assert got == want, f"with no uptime format_row gave\n{got!r}; expected\n{want!r}"


def test_whole_program(tmp_path, capsys):
    services_file, history_file = tmp_path / "services.txt", tmp_path / "history.csv"
    services_file.write_text("# mine\nshop = 127.0.0.1:1\n\nwiki = 127.0.0.1:2\n")
    history_file.write_text(
        "2026-12-20 09:00,shop,up,4\n2026-12-20 10:00,shop,down,0\n2026-12-20 11:0\n"
    )
    main.report(services_file, history_file)
    got = capsys.readouterr().out
    want = (
        "service       uptime  outage  now\n"
        "shop           50.0%       1  down\n"
        "wiki               -       0  unknown\n"
        "\n"
        "needs attention: shop\n"
    )
    assert got == want, f"the report is\n{got}\nexpected\n{want}"


def test_whole_program_checks_services(tmp_path, capsys):
    demo_file, history_file = tmp_path / "demo.txt", tmp_path / "history.csv"
    main.start_demo(demo_file)
    main.check(demo_file, history_file)
    got = {r["service"]: r["status"] for r in history.load_history(history_file)}
    want = {"shop": "up", "blog": "up", "mail": "up", "backup": "down"}
    assert got == want, f"after a check the history says {got!r}; expected {want!r}"
