# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return a new list of the last three items of `items`, or all of them when there are fewer. Example: `last_three([1, 2, 3, 4, 5])` returns `[3, 4, 5]`.
# Uses: slicing a list
def last_three(items):
    # A slice never goes out of range: [-3:] of a short list is the whole list.
    return items[-3:]


# Drill 2: Return the largest number in `numbers` minus the smallest. Example: `spread([5, 2, 9, 1])` returns `8`.
# Uses: `max`, `min`
def spread(numbers):
    return max(numbers) - min(numbers)


# Drill 3: Return a new list of `words` sorted from shortest to longest. Example: `shortest_first(["bb", "a", "ccc"])` returns `["a", "bb", "ccc"]`.
# Uses: `sorted` with `key=len`
def shortest_first(words):
    # sorted gives a new list; key=len sorts by each word's length.
    return sorted(words, key=len)


# Drill 4: Return a copy of `items` with `item` added at the end, and leave `items` itself unchanged. Example: `with_item([1, 2], 3)` returns `[1, 2, 3]`.
# Uses: `copy()`, `append`
def with_item(items, item):
    # Copy first, so the caller's list is not changed.
    result = items.copy()
    result.append(item)
    return result


# Drill 5: Return the point halfway between the points `a` and `b`, each an `(x, y)` tuple. Example: `midpoint((0, 0), (4, 2))` returns `(2.0, 1.0)`.
# Uses: unpacking tuples
def midpoint(a, b):
    ax, ay = a
    bx, by = b
    return (ax + bx) / 2, (ay + by) / 2


# Drill 6: Return a list of the items on the diagonal of the square grid `grid`: row 0 column 0, row 1 column 1, and so on. Example: `diagonal([[1, 2], [3, 4]])` returns `[1, 4]`.
# Uses: `grid[row][col]`, `range(len(...))`
def diagonal(grid):
    result = []
    for i in range(len(grid)):
        # On the diagonal, the row and column numbers are the same.
        result.append(grid[i][i])
    return result
