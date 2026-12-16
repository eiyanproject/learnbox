def evens_squared(numbers):
    # The if at the end filters: odd numbers never reach n * n.
    return [n * n for n in numbers if n % 2 == 0]


def lengths(words):
    # key: value before the for makes a dict.
    return {word: len(word) for word in words}


def flatten(grid):
    # Same order as the nested loops: for row in grid, then for x in row.
    return [x for row in grid for x in row]


def multiplication_table(n):
    # The outer comprehension makes the rows; for each row it builds the
    # whole inner list. range counts from 0, so add 1 to both factors.
    return [[(i + 1) * (j + 1) for j in range(n)] for i in range(n)]
