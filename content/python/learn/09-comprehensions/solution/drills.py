# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return a new list of the words in `words`, each in upper case, using a comprehension. Example: `upper_all(["a", "bc"])` returns `["A", "BC"]`.
# Uses: a list comprehension
def upper_all(words):
    return [w.upper() for w in words]


# Drill 2: Return a list of the numbers in `numbers` that are above 0. Example: `positives([3, -1, 0, 5])` returns `[3, 5]`.
# Uses: a comprehension with `if`
def positives(numbers):
    # The if at the end decides which items go in.
    return [n for n in numbers if n > 0]


# Drill 3: Return a list the same length as `numbers`, with every number below 0 replaced by 0. Example: `clip([3, -1, 5])` returns `[3, 0, 5]`.
# Uses: `x if test else y` in a comprehension
def clip(numbers):
    # The if ... else at the front chooses each value; nothing is dropped.
    return [n if n >= 0 else 0 for n in numbers]


# Drill 4: Return the set of first letters of the words in `words`. Example: `first_letters(["ant", "asp", "bee"])` returns `{"a", "b"}`.
# Uses: a set comprehension
def first_letters(words):
    return {w[0] for w in words}


# Drill 5: Return a dict from each number 1 to `n` to its square. Example: `squares_dict(3)` returns `{1: 1, 2: 4, 3: 9}`.
# Uses: a dict comprehension
def squares_dict(n):
    return {k: k * k for k in range(1, n + 1)}


# Drill 6: Return a list of every `(x, y)` tuple with `x` from `a` and `y` from `b`, `a`'s items in the outer loop. Example: `all_pairs([1, 2], ["a", "b"])` returns `[(1, "a"), (1, "b"), (2, "a"), (2, "b")]`.
# Uses: two `for` parts in one comprehension
def all_pairs(a, b):
    # The first for is the outer loop, as in two nested for statements.
    return [(x, y) for x in a for y in b]
