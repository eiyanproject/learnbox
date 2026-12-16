# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return a function that takes a `name` and returns `"<greeting>, <name>!"`. Example: `make_greeter("Hi")("Ana")` returns `"Hi, Ana!"`.
# Uses: a closure
def make_greeter(greeting):
    def greet(name):
        # greeting comes from the enclosing call.
        return f"{greeting}, {name}!"
    return greet


# Drill 2: Return a function that returns `True`, then `False`, then `True`, and so on, each time it is called. Example: three calls give `True`, `False`, `True`.
# Uses: `nonlocal`
def make_toggle():
    state = False

    def toggle():
        # Without nonlocal, assigning state would make a new local name.
        nonlocal state
        state = not state
        return state
    return toggle


# Drill 3: Return a function that returns `True` for its first `max_calls` calls and `False` after that. Example: with `max_calls` 2, three calls give `True`, `True`, `False`.
# Uses: `nonlocal`, a counter in the enclosing scope
def make_limit(max_calls):
    calls = 0

    def allowed():
        nonlocal calls
        calls += 1
        return calls <= max_calls
    return allowed
