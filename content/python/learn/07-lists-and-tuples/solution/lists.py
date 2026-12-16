def second_largest(numbers):
    # set() keeps one of each value, so [4, 9, 9] has distinct values [4, 9].
    distinct = sorted(set(numbers))
    if len(distinct) < 2:
        return None
    return distinct[-2]


def chunk(items, size):
    # Slices make new lists, so the input is never changed; a slice past the
    # end stops quietly, which gives the shorter last chunk.
    result = []
    for start in range(0, len(items), size):
        result.append(items[start:start + size])
    return result


def rotate(items, k):
    if not items:
        return []  # before the %: len(items) would be 0
    k = k % len(items)
    if k == 0:
        return items[:]  # items[-0:] would be the whole list, doubled below
    return items[-k:] + items[:-k]


def bounding_box(points):
    xs = []
    ys = []
    for x, y in points:  # unpack each (x, y) tuple
        xs.append(x)
        ys.append(y)
    return (min(xs), min(ys)), (max(xs), max(ys))
