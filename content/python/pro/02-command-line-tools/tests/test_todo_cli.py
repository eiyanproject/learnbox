import json
import subprocess
import sys
from pathlib import Path

import pytest

from todo_cli import main

HERE = Path(__file__).parent


def run(tmp_path, *args):
    return main(["--file", str(tmp_path / "todo.json"), *args])


def exit_code(call, why):
    """Run call(); return the SystemExit code, or fail if there was none."""
    try:
        call()
    except SystemExit as e:
        return e.code
    pytest.fail(f"argparse should have exited: {why}")


def test_add_assigns_increasing_ids(tmp_path, capsys):
    assert run(tmp_path, "add", "write tests") == 0, "add should return 0"
    assert run(tmp_path, "add", "ship", "--priority", "3") == 0, "add with --priority 3 should return 0"
    out = capsys.readouterr().out
    assert out == "added 1\nadded 2\n", f"two adds printed {out!r}, expected 'added 1\\nadded 2\\n'"
    path = tmp_path / "todo.json"
    assert path.exists(), "add should save the tasks to the --file path"
    stored = json.loads(path.read_text())
    want = {"id": 2, "title": "ship", "priority": 3, "done": False}
    assert len(stored) == 2 and stored[1] == want, f"the file holds {stored!r}; the second task should be {want!r}"


def test_list_sorted_by_priority(tmp_path, capsys):
    run(tmp_path, "add", "low", "--priority", "1")
    run(tmp_path, "add", "mid")
    run(tmp_path, "add", "high", "--priority", "3")
    capsys.readouterr()
    assert run(tmp_path, "list") == 0, "list should return 0"
    out = capsys.readouterr().out
    want = "[ ] 3 (p3) high\n[ ] 2 (p2) mid\n[ ] 1 (p1) low\n"
    assert out == want, f"list printed {out!r}, expected {want!r} (highest priority first)"


def test_done_hides_task_from_list(tmp_path, capsys):
    run(tmp_path, "add", "a")
    run(tmp_path, "add", "b")
    assert run(tmp_path, "done", "1") == 0, "done 1 should return 0"
    out = capsys.readouterr().out
    assert out.endswith("done 1\n"), f"done 1 printed {out!r}; it should print 'done 1'"
    run(tmp_path, "list")
    out = capsys.readouterr().out
    assert out == "[ ] 2 (p2) b\n", f"after done 1, list printed {out!r}; finished tasks are hidden without --all"


def test_list_all_includes_done(tmp_path, capsys):
    run(tmp_path, "add", "a")
    run(tmp_path, "add", "b")
    run(tmp_path, "done", "1")
    capsys.readouterr()
    run(tmp_path, "list", "--all")
    out = capsys.readouterr().out
    want = "[x] 1 (p2) a\n[ ] 2 (p2) b\n"
    assert out == want, f"list --all printed {out!r}, expected {want!r}"


def test_done_unknown_id_goes_to_stderr(tmp_path, capsys):
    code = run(tmp_path, "done", "42")
    captured = capsys.readouterr()
    assert code == 1, f"done 42 with no such task returned {code!r}, expected 1"
    assert captured.out == "", f"the error went to stdout ({captured.out!r}); print it with file=sys.stderr"
    assert captured.err.strip() == "error: no task 42", f"stderr was {captured.err!r}, expected 'error: no task 42'"


def test_bad_arguments_exit_2(tmp_path):
    code = exit_code(lambda: run(tmp_path, "add", "x", "--priority", "5"), "priority 5 is not 1, 2 or 3; use choices=range(1, 4)")
    assert code == 2, f"a bad priority exited with {code!r}, expected 2"
    code = exit_code(lambda: run(tmp_path), "no subcommand was given; use add_subparsers(..., required=True)")
    assert code == 2, f"no subcommand exited with {code!r}, expected 2"


def test_runs_as_a_script(tmp_path):
    db = tmp_path / "t.json"
    script = HERE / "todo_cli.py"
    add = subprocess.run([sys.executable, script, "--file", db, "add", "from shell"], capture_output=True, text=True)
    assert add.returncode == 0 and add.stdout == "added 1\n", (
        f"running the script with add gave exit {add.returncode}, output {add.stdout!r}, errors {add.stderr!r}"
    )
    bad = subprocess.run([sys.executable, script, "--file", db, "done", "9"], capture_output=True, text=True)
    assert bad.returncode == 1 and "no task 9" in bad.stderr, (
        f"done 9 as a script gave exit {bad.returncode} and stderr {bad.stderr!r}; keep sys.exit(main())"
    )
