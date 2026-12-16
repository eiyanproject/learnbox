# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return a list of the first two items of any iterable, using `iter()` and `next()`. Example: `first_two("hey")` returns `["h", "e"]`.
# Uses: `iter`, `next`
def first_two(iterable):
    it = iter(iterable)
    # Each next() moves the same iterator one step on.
    return [next(it), next(it)]


# Drill 2: Write a generator that yields the even numbers from 0 up to `n`, `n` included. Example: `list(evens_up_to(6))` returns `[0, 2, 4, 6]`.
# Uses: `yield`
def evens_up_to(n):
    k = 0
    while k <= n:
        yield k
        k += 2


# Drill 3: Write a generator that yields 1, 4, 9, 16, ... and never stops. Example: its first three values are `1, 4, 9`.
# Uses: an endless `while True` with `yield`
def squares_forever():
    n = 1
    while True:
        # Each yield pauses here until the next value is asked for.
        yield n * n
        n += 1


# Drill 4: Return the total number of characters in `words`, with `sum` and a generator expression. Example: `total_length(["ab", "cde"])` returns `5`.
# Uses: a generator expression
def total_length(words):
    # No square brackets: no list is built.
    return sum(len(w) for w in words)
