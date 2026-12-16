# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import threading
from concurrent.futures import ThreadPoolExecutor


# Drill 1: Return the squares of `numbers`, in order, worked out by a `ThreadPoolExecutor` with 4 workers. Example: `squares_in_threads([1, 2, 3])` returns `[1, 4, 9]`.
# Uses: `ThreadPoolExecutor`, `map`
def squares_in_threads(numbers):
    with ThreadPoolExecutor(max_workers=4) as pool:
        # map keeps the input order, whatever order the threads finish in.
        return list(pool.map(lambda n: n * n, numbers))


# Drill 2: Run every zero-argument function in `funcs` in a thread pool and return their results in order, with the text `"error"` for each one that raised. Example: `results_or_errors([lambda: 1, lambda: 1 / 0])` returns `[1, "error"]`.
# Uses: `submit`, `future.result()`
def results_or_errors(funcs):
    with ThreadPoolExecutor() as pool:
        futures = [pool.submit(f) for f in funcs]
        results = []
        for fut in futures:
            try:
                # result() re-raises the function's own exception here.
                results.append(fut.result())
            except Exception:
                results.append("error")
        return results


# Drill 3: Define `SafeTally` with a `total` starting at 0 and an `add(n)` method that is safe to call from many threads at once. Example: 8 threads each calling `add(1)` 1000 times leave `total` at 8000.
# Uses: `threading.Lock`, `with lock:`
class SafeTally:
    def __init__(self):
        self.total = 0
        self._lock = threading.Lock()

    def add(self, n):
        # Read, add and write happen as one step under the lock.
        with self._lock:
            self.total += n
