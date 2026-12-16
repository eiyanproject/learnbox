import itertools


def countdown(n):
    # n is a local variable, so it keeps its value while the generator pauses.
    while n > 0:
        yield n
        n -= 1


def read_records(lines):
    # One line in, at most one record out: nothing is read ahead, so this
    # stays lazy even when lines is a generator.
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        yield line.split(",")


def fibonacci():
    a, b = 0, 1
    while True:  # infinite, but each yield pauses it
        yield a
        a, b = b, a + b  # both sides are worked out before either is assigned


def take(n, iterable):
    # islice stops after n items, so an infinite iterable is fine;
    # list(iterable)[:n] would never finish.
    return list(itertools.islice(iterable, n))


def chunked(iterable, size):
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []  # a new list: the one just yielded belongs to the caller
    if chunk:  # the shorter last chunk, if any
        yield chunk
