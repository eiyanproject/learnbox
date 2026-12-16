# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import bisect
import heapq
from collections import Counter, defaultdict, deque


# Drill 1: Return the character that appears most often in `text`. Example: `most_common_letter("banana")` returns `"a"`.
# Uses: `Counter`, `most_common`
def most_common_letter(text):
    pass


# Drill 2: Return a dict from each word length to the list of words of that length, in order. Example: `by_length(["ab", "c", "de"])` returns `{2: ["ab", "de"], 1: ["c"]}`.
# Uses: `defaultdict(list)`
def by_length(words):
    pass


# Drill 3: Return a list of the last `n` items of any iterable, reading it once. Example: `last_n(range(10), 3)` returns `[7, 8, 9]`.
# Uses: `deque(maxlen=...)`
def last_n(iterable, n):
    pass


# Drill 4: Return the two largest numbers in `numbers`, largest first. Example: `largest_two([5, 1, 9, 7])` returns `[9, 7]`.
# Uses: `heapq.nlargest`
def largest_two(numbers):
    pass


# Drill 5: Insert `x` into the sorted list `items`, keeping it sorted, and return the list. Example: `insert_sorted([1, 4, 9], 5)` returns `[1, 4, 5, 9]`.
# Uses: `bisect.insort`
def insert_sorted(items, x):
    pass
