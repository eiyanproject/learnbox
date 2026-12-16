import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run():
    return subprocess.run(
        [sys.executable, str(HERE / "hello.py")],
        capture_output=True, text=True, timeout=10,
    )


def test_program_runs_without_errors():
    result = run()
    assert result.returncode == 0, (
        "hello.py stopped with an error. Press Run and read the last line "
        "of the traceback:\n" + result.stderr
    )


def test_first_line_greets_learnbox():
    lines = run().stdout.splitlines()
    assert lines, "the program printed nothing: it needs print() calls"
    assert lines[0] == "Hello, learnbox!", (
        f"the first line is {lines[0]!r}; it should be 'Hello, learnbox!' "
        "(capital H, a comma, an exclamation mark)"
    )


def test_second_line():
    lines = run().stdout.splitlines()
    assert len(lines) >= 2, (
        f"expected two lines of output, got {len(lines)}: "
        "each print() call writes one line"
    )
    assert lines[1] == "Python is running.", (
        f"the second line is {lines[1]!r}; it should be "
        "'Python is running.' with a full stop at the end"
    )


def test_exactly_two_lines():
    lines = run().stdout.splitlines()
    assert len(lines) == 2, (
        f"expected exactly two lines, got {len(lines)}: remove any extra "
        "print() calls"
    )
