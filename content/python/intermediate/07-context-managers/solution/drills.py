# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

from contextlib import contextmanager


# Drill 1: Define a class `Recorder` for `with`: entering gives back the recorder and adds `"enter"` to its `events` list, leaving adds `"exit"`. Errors in the block are not hidden. Example: after `with Recorder() as r: pass`, `r.events` is `["enter", "exit"]`.
# Uses: `__enter__`, `__exit__`
class Recorder:
    def __init__(self):
        self.events = []

    def __enter__(self):
        self.events.append("enter")
        return self  # what as binds

    def __exit__(self, exc_type, exc, tb):
        self.events.append("exit")
        return False  # let any error carry on


# Drill 2: Write a `@contextmanager` that appends `"<name>"` to the list `log` before the block and `"</name>"` after it, even when the block raises. Example: `with tagged(log, "p"):` leaves `log` as `["<p>", "</p>"]`.
# Uses: `@contextmanager`, `try`/`finally` around `yield`
@contextmanager
def tagged(log, name):
    log.append(f"<{name}>")
    try:
        yield
    finally:
        # Runs whether the block finished or raised.
        log.append(f"</{name}>")
