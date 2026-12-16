# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the number of characters in all the words of the list `words` added together. Example: `total_length(["hi", "there"])` returns `7`.
# Uses: `for` over a list
def total_length(words):
    total = 0
    for word in words:
        total += len(word)
    return total


# Drill 2: Return the sum of the even numbers from 0 to `n`, `n` included. Example: `sum_evens(6)` returns `12` (2 + 4 + 6).
# Uses: `range` with a step
def sum_evens(n):
    total = 0
    # Start at 0, stop after n, count in twos.
    for k in range(0, n + 1, 2):
        total += k
    return total


# Drill 3: Return 1 × 2 × ... × `n`, and 1 when `n` is 0. Example: `factorial(5)` returns `120`.
# Uses: `range`, `*=`
def factorial(n):
    # Start at 1: starting at 0 would make every product 0.
    total = 1
    for k in range(1, n + 1):
        total *= k
    return total


# Drill 4: Return a new list with every number in `numbers` doubled. Example: `doubles([1, 2, 3])` returns `[2, 4, 6]`.
# Uses: an empty list, `append`
def doubles(numbers):
    result = []
    for n in numbers:
        result.append(n * 2)
    return result


# Drill 5: Return how many times `n` can be halved with `//` before it reaches 1. Example: `halvings(8)` returns `3` (8, 4, 2, 1).
# Uses: `while`
def halvings(n):
    count = 0
    # The test is checked before every round.
    while n > 1:
        n //= 2
        count += 1
    return count


# Drill 6: Return the first number below 0 in `numbers`, or `None` if there is none. Stop looking once you find it. Example: `first_negative([3, -1, -5])` returns `-1`.
# Uses: `break`
def first_negative(numbers):
    found = None
    for n in numbers:
        if n < 0:
            found = n
            break  # the rest of the list does not matter now
    return found


# Drill 7: Return a new list of the strings in `lines` that are not empty, using `continue` to skip the empty ones. Example: `skip_blanks(["a", "", "b"])` returns `["a", "b"]`.
# Uses: `continue`
def skip_blanks(lines):
    kept = []
    for line in lines:
        if line == "":
            continue  # go straight to the next line
        kept.append(line)
    return kept
