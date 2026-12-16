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


# Drill 3: Return a list of functions, one per name in `names`, each taking no argument and returning `"Hi, <name>"` for its own name. Example: `hello_functions(["Ana", "Bo"])[0]()` returns `"Hi, Ana"`.
# Uses: `lambda`, a default argument to capture the loop value
def hello_functions(names):
    # name=name stores the current name in each lambda. Without it, every
    # lambda would look up name when called, and see the last one.
    return [lambda name=name: f"Hi, {name}" for name in names]
