# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import threading
from concurrent.futures import ThreadPoolExecutor


# Drill 1: Return the squares of `numbers`, in order, worked out by a `ThreadPoolExecutor` with 4 workers. Example: `squares_in_threads([1, 2, 3])` returns `[1, 4, 9]`.
# Uses: `ThreadPoolExecutor`, `map`
def squares_in_threads(numbers):
    pass


# Drill 2: Run every zero-argument function in `funcs` in a thread pool and return their results in order, with the text `"error"` for each one that raised. Example: `results_or_errors([lambda: 1, lambda: 1 / 0])` returns `[1, "error"]`.
# Uses: `submit`, `future.result()`
def results_or_errors(funcs):
    pass


# Drill 3: Define `SafeTally` with a `total` starting at 0 and an `add(n)` method that is safe to call from many threads at once. Example: 8 threads each calling `add(1)` 1000 times leave `total` at 8000.
# Uses: `threading.Lock`, `with lock:`
class SafeTally:
    def __init__(self):
        self.total = 0
