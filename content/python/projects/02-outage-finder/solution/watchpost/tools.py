"""General helpers that know nothing about services."""
import functools
import os
import time
from contextlib import contextmanager


def retry(times, on, delay=0):
    """Return a decorator that calls a function again when it fails.

    The decorated function is called up to `times` times in all. When it
    raises the exception type `on`, wait `delay` seconds with time.sleep and
    try again. After the last try, let the exception through. Any other
    exception goes straight through. On success, return the function's value.

    The decorated function takes any arguments, and keeps its own name and
    docstring.

    Practises: Intermediate 3, Decorators, and Intermediate 2, Scope and
    closures.
    """
    def decorate(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except on:
                    if attempt == times:
                        raise  # the last try: the caller has to know
                    time.sleep(delay)
        return wrapper
    return decorate


@contextmanager
def atomic_write(path):
    """A context manager for replacing a file all at once.

        with atomic_write("report.txt") as f:
            f.write("...")

    A reader never sees half a file, because the text goes to a second file
    first: the same path with ".tmp" added. When the block ends well, close
    that file and rename it over the real one with os.replace(tmp, path).
    When the block raises, close and remove the .tmp file, leave the real
    file as it was, and let the exception through.

    Practises: Intermediate 7, Context managers.
    """
    tmp = f"{path}.tmp"
    try:
        with open(tmp, "w") as f:
            yield f
        # Only after the with block has closed, and so flushed, the file.
        os.replace(tmp, path)
    except BaseException:  # Ctrl+C too must not leave the .tmp file behind
        if os.path.exists(tmp):
            os.remove(tmp)
        raise
