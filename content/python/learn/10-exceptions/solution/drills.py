# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return `text` as an `int`, or 0 when it is not a whole number. Catch the `ValueError` that `int()` raises. Example: `to_number("x")` returns `0`.
# Uses: `try`, `except ValueError`
def to_number(text):
    try:
        return int(text)
    except ValueError:
        # int("x") raised; give the fallback instead.
        return 0


# Drill 2: Return `d[key]`, or the text `"missing"` when the key is not there. Use `try` and `except KeyError`, not `get`. Example: `lookup({"a": 1}, "b")` returns `"missing"`.
# Uses: `except KeyError`
def lookup(d, key):
    try:
        return d[key]
    except KeyError:
        return "missing"


# Drill 3: Return `n` when it is from 0 to 100, and raise `ValueError` with a message otherwise. Example: `check_percent(50)` returns `50`; `check_percent(120)` raises `ValueError`.
# Uses: `raise ValueError(...)`
def check_percent(n):
    if not 0 <= n <= 100:
        # The message says what was wrong, for whoever reads the traceback.
        raise ValueError(f"{n} is not a percentage")
    return n


# Drill 4: Define an exception type `TooCold`, a subclass of `Exception`, with nothing else in it. Example: `raise TooCold("-40")` can be caught with `except TooCold:`.
# Uses: `class Name(Exception)`, `pass`
class TooCold(Exception):
    pass
