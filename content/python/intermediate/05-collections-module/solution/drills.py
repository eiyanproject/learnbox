# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import bisect
import heapq
from collections import Counter, defaultdict, deque


# Drill 1: Return the character that appears most often in `text`. Example: `most_common_letter("banana")` returns `"a"`.
# Uses: `Counter`, `most_common`
def most_common_letter(text):
    # most_common(1) is a list holding one (item, count) pair.
    return Counter(text).most_common(1)[0][0]


# Drill 2: Return a dict from each word length to the list of words of that length, in order. Example: `by_length(["ab", "c", "de"])` returns `{2: ["ab", "de"], 1: ["c"]}`.
# Uses: `defaultdict(list)`
def by_length(words):
    groups = defaultdict(list)
    for w in words:
        groups[len(w)].append(w)
    # Hand back a plain dict, so a missing key raises as callers expect.
    return dict(groups)


# Drill 3: Return a list of the last `n` items of any iterable, reading it once. Example: `last_n(range(10), 3)` returns `[7, 8, 9]`.
# Uses: `deque(maxlen=...)`
def last_n(iterable, n):
    # A full deque drops its oldest item as each new one arrives.
    return list(deque(iterable, maxlen=n))


# Drill 4: Return the two largest numbers in `numbers`, largest first. Example: `largest_two([5, 1, 9, 7])` returns `[9, 7]`.
# Uses: `heapq.nlargest`
def largest_two(numbers):
    return heapq.nlargest(2, numbers)


# Drill 5: Insert `x` into the sorted list `items`, keeping it sorted, and return the list. Example: `insert_sorted([1, 4, 9], 5)` returns `[1, 4, 5, 9]`.
# Uses: `bisect.insort`
def insert_sorted(items, x):
    # insort finds the place with a binary search and inserts there.
    bisect.insort(items, x)
    return items
