# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

from functools import cache


# Drill 1: Return the sum of the numbers in `items`, written recursively: no loop and no `sum`. Example: `sum_list([1, 2, 3])` returns `6`.
# Uses: a base case and a recursive case
def sum_list(items):
    pass


# Drill 2: Return how many ways there are to climb `n` stairs taking 1 or 2 at a time, fast even for `n` = 80. Example: `stairs(4)` returns `5`.
# Uses: recursion, `@cache`
@cache
def stairs(n):
    pass


# Drill 3: Return `True` if any value appears twice in `items`, in one pass with a set rather than comparing every pair. Example: `has_duplicates([3, 1, 3])` returns `True`.
# Uses: a set for O(1) `in`
def has_duplicates(items):
    pass


# Drill 4: Return a list of every subset of `items`, each a list keeping the original order. Example: `subsets([1, 2])` returns `[[], [2], [1], [1, 2]]` in any order.
# Uses: recursion: with and without the first item
def subsets(items):
    pass
