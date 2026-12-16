# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import importlib.util


# Drill 1: Load the Python file at `path` as a module called `name` and return the module. Example: for a file holding `X = 1`, `load_from_path("m", path).X` is `1`.
# Uses: `spec_from_file_location`, `module_from_spec`, `exec_module`
def load_from_path(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # runs the file's code
    return module


# Drill 2: Call `func()` and return `None`, or, if it raises an `Exception`, return `"<type name>: <message>"`. Example: a `func` raising `RuntimeError("boom")` gives `"RuntimeError: boom"`.
# Uses: `except Exception as e`, `type(e).__name__`
def describe_failure(func):
    try:
        func()
    except Exception as e:  # not BaseException: Ctrl+C still stops us
        return f"{type(e).__name__}: {e}"
    return None
