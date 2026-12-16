# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return `"ice"` below 0 degrees, `"steam"` at 100 or above, and `"water"` otherwise. Example: `water_state(-5)` returns `"ice"`.
# Uses: `if`, `elif`, `else`
def water_state(celsius):
    if celsius < 0:
        return "ice"
    elif celsius >= 100:
        return "steam"
    else:
        return "water"


# Drill 2: Return `True` if `n` is between `low` and `high`, both ends included. Example: `in_range(5, 1, 10)` returns `True`.
# Uses: a chained comparison
def in_range(n, low, high):
    # Python reads this as low <= n and n <= high.
    return low <= n <= high


# Drill 3: Return `True` if `a` and `b` are the same word when capitals are ignored. Example: `same_word("Apple", "apple")` returns `True`.
# Uses: `==`, `lower()`
def same_word(a, b):
    # == on strings counts capitals, so compare lower-case copies.
    return a.lower() == b.lower()


# Drill 4: Return `True` only if `age` is at least 18 and `has_licence` is `True`. Example: `can_drive(20, False)` returns `False`.
# Uses: `and`
def can_drive(age, has_licence):
    # Both parts must be true.
    return age >= 18 and has_licence


# Drill 5: Return `True` if `day` is `"Sat"` or `"Sun"`. Example: `is_weekend("Sun")` returns `True`.
# Uses: `or`, a full comparison on each side
def is_weekend(day):
    # Each side of or needs its own ==.
    return day == "Sat" or day == "Sun"


# Drill 6: Return `name`, or `"stranger"` when `name` is the empty string. Example: `name_or_stranger("")` returns `"stranger"`.
# Uses: truthiness, `if not`
def name_or_stranger(name):
    # An empty string is false, so not name is True for "".
    if not name:
        return "stranger"
    return name


# Drill 7: Return `total / count`, or `None` when `count` is 0. Return early for the 0 case. Example: `average_of(6, 0)` returns `None`.
# Uses: returning early
def average_of(total, count):
    # Deal with the special case first and leave.
    if count == 0:
        return None
    return total / count


# Drill 8: Return the larger of `a` and `b`, in one line with a conditional expression. Example: `bigger(3, 8)` returns `8`.
# Uses: `x if test else y`
def bigger(a, b):
    return a if a >= b else b
