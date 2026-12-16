import os
import time
from contextlib import contextmanager


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self  # so `with Timer() as t` gives the Timer itself

    def __exit__(self, exc_type, exc, tb):
        # __exit__ runs even when the block raised, so elapsed is always set.
        self.elapsed = time.perf_counter() - self.start
        return False  # pass any exception on


@contextmanager
def changed_dir(path):
    old = os.getcwd()  # remember where we were before changing anything
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)  # finally: runs whether the block raised or not


@contextmanager
def ignore_errors(*exception_types):
    try:
        yield
    except exception_types:  # a tuple of classes: catches only these
        pass  # swallowing the exception here suppresses it


class Transaction:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        self.working = dict(self.data)  # a copy, so data is untouched for now
        return self.working

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            # Commit in place: the caller holds this same dict object.
            # clear() first, so keys deleted from the copy go too.
            self.data.clear()
            self.data.update(self.working)
        return False  # on an error, data is unchanged and the error goes on
