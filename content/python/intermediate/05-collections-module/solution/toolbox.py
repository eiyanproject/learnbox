import bisect
import heapq
from collections import Counter, defaultdict, deque


def top_words(text, n):
    # lower() first, so "The" and "the" count as one word.
    # most_common already sorts by count and breaks ties by first appearance.
    return Counter(text.lower().split()).most_common(n)


def index_by_tag(items):
    index = defaultdict(list)  # a new tag gets an empty list on first use
    for name, tags in items:
        for tag in tags:
            index[tag].append(name)
    # A plain dict raises KeyError for a missing tag instead of creating it.
    return dict(index)


def moving_average(values, window):
    recent = deque(maxlen=window)  # appending to a full deque drops the oldest
    for v in values:
        recent.append(v)
        if len(recent) == window:  # nothing to yield until the window is full
            yield sum(recent) / window


def k_smallest(items, k):
    # nsmallest returns them sorted, and all of them if there are fewer than k.
    return heapq.nsmallest(k, items)


def grade_for(score):
    # bisect counts the marks at or below score: 0 for under 60, 4 for 90 up.
    # That count is the index into the grade letters.
    return "FDCBA"[bisect.bisect([60, 70, 80, 90], score)]
