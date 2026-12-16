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


# Drill 3: Return a list of `n` functions, where the function at position `i` adds `i` to its argument. Example: `make_adders(3)[2](10)` returns `12`.
# Uses: `lambda`, a default argument to capture the loop value
def make_adders(n):
    # i=i stores the current i in each lambda. Without it, every
    # lambda would look up i when called, and see its last value.
    return [lambda x, i=i: x + i for i in range(n)]
