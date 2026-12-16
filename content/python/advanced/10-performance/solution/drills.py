# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the items of `items` without repeats, in first-seen order, in one pass with a set. Example: `unique_in_order([3, 1, 3, 2, 1])` returns `[3, 1, 2]`.
# Uses: a set of seen items
def unique_in_order(items):
    seen = set()
    result = []
    for x in items:
        if x not in seen:  # O(1), where `x in result` would be O(n)
            seen.add(x)
            result.append(x)
    return result


# Drill 2: Return how many words in `words` are in the list `wanted`, turning `wanted` into a set first so each check is fast. Example: `count_wanted(["a", "b", "a"], ["a"])` returns `2`.
# Uses: a set for repeated `in` checks
def count_wanted(words, wanted):
    wanted = set(wanted)  # one O(n) build, then every lookup is O(1)
    return sum(1 for w in words if w in wanted)
