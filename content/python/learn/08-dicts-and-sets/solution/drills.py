# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the price of `item` from the dict `prices`, or 0 when it is not there. Example: `price_of({"tea": 3}, "jam")` returns `0`.
# Uses: `get` with a default
def price_of(prices, item):
    # get never raises; the second argument is what a missing key gives.
    return prices.get(item, 0)


# Drill 2: Return the sum of all the values in the dict `stock`. Example: `total_value({"a": 2, "b": 5})` returns `7`.
# Uses: `values()`
def total_value(stock):
    total = 0
    for amount in stock.values():
        total += amount
    return total


# Drill 3: Return a dict of how often each character appears in `word`. Example: `letter_counts("noon")` returns `{"n": 2, "o": 2}`.
# Uses: the counting pattern
def letter_counts(word):
    counts = {}
    for ch in word:
        # get(ch, 0) starts each new character at 0.
        counts[ch] = counts.get(ch, 0) + 1
    return counts


# Drill 4: Take a list of `(name, score)` tuples and return a dict from each name to a list of its scores, in order. Example: `scores_by_name([("Ana", 3), ("Bo", 5), ("Ana", 4)])` returns `{"Ana": [3, 4], "Bo": [5]}`.
# Uses: `setdefault(key, [])`
def scores_by_name(pairs):
    groups = {}
    for name, score in pairs:
        groups.setdefault(name, []).append(score)
    return groups


# Drill 5: Return how many different values the list `items` holds. Example: `unique_count([3, 1, 3, 2])` returns `3`.
# Uses: `set()`, `len()`
def unique_count(items):
    # A set keeps one of each value.
    return len(set(items))


# Drill 6: Return a sorted list of the values that are in the list `a` but not in the list `b`, each once. Example: `only_in_first(["x", "y", "x"], ["y"])` returns `["x"]`.
# Uses: set difference, `sorted`
def only_in_first(a, b):
    # - keeps what is in the first set and not the second.
    return sorted(set(a) - set(b))
