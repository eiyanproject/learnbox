# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import timeit


# Drill 1: Return `"a"` when the statement `a` runs faster than the statement `b`, and `"b"` otherwise. Time each 1,000 times with `timeit`, running `setup` first. Example: `faster("x in s", "x in items", "items = list(range(10_000)); s = set(items); x = 9_999")` returns `"a"`.
# Uses: `timeit.timeit` with `setup` and `number`
def faster(a, b, setup):
    pass


# Drill 2: Return how many words in `words` are in the list `wanted`, turning `wanted` into a set first so each check is fast. Example: `count_wanted(["a", "b", "a"], ["a"])` returns `2`.
# Uses: a set for repeated `in` checks
def count_wanted(words, wanted):
    pass
