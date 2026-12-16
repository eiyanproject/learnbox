import functools


def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            # Recursive case: a smaller nested list, flattened the same way.
            result.extend(flatten(item))
        else:
            result.append(item)  # base case: an ordinary item
    return result


def binary_search(items, target):
    lo, hi = 0, len(items) - 1  # the first and last positions still in play
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        # mid is checked, so move the bound past it; keeping it could loop forever.
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1  # lo passed hi: nowhere left to look


def permutations(items):
    if not items:
        return [[]]  # one ordering of nothing: the empty one
    result = []
    for i, first in enumerate(items):
        # Every ordering that starts with items[i], in left-to-right order.
        for rest in permutations(items[:i] + items[i + 1:]):
            result.append([first] + rest)
    return result


@functools.cache  # each (rows, cols) is worked out once
def count_paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1  # a single row or column: one straight route
    # The last move came from the square over the finish or the one to its left.
    return count_paths(rows - 1, cols) + count_paths(rows, cols - 1)
