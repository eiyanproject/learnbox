# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import pytest


# Drill 1: Write a check that raises `AssertionError` unless the function `add` adds correctly, with cases chosen to catch an `add` that multiplies or one that always returns 5. Example: `check_add(lambda a, b: a + b)` passes.
# Uses: arrange, act, assert; cases that tell bugs apart
def check_add(add):
    # 2 + 3 catches a multiplier only if the answers differ: 5 vs 6.
    assert add(2, 3) == 5
    # A constant 5 is caught by any other answer.
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


# Drill 2: Write a check that fails unless `parse("x")` raises `ValueError`, using `pytest.raises`. Example: `check_rejects_text(int)` passes.
# Uses: `with pytest.raises(ValueError):`
def check_rejects_text(parse):
    with pytest.raises(ValueError):
        parse("x")
