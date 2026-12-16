from comprehensions import evens_squared, flatten, lengths, multiplication_table


def test_evens_squared():
    got = evens_squared([1, 2, 3, 4, 5, 6])
    assert got == [4, 16, 36], (
        f"evens_squared([1, 2, 3, 4, 5, 6]) returned {got!r}; expected [4, 16, 36]. "
        "Filter with an if at the end, then square what is left"
    )
    got = evens_squared([1, 3])
    assert got == [], f"evens_squared([1, 3]) returned {got!r}; no even numbers means []"
    got = evens_squared([-2, 0])
    assert got == [4, 0], f"evens_squared([-2, 0]) returned {got!r}; -2 and 0 are even: [4, 0]"


def test_lengths():
    got = lengths(["ana", "budi", ""])
    assert got == {"ana": 3, "budi": 4, "": 0}, (
        f"lengths(['ana', 'budi', '']) returned {got!r}; expected "
        "{'ana': 3, 'budi': 4, '': 0}: word: len(word) for each word"
    )


def test_flatten():
    got = flatten([[1, 2], [3], [], [4, 5]])
    assert got == [1, 2, 3, 4, 5], (
        f"flatten([[1, 2], [3], [], [4, 5]]) returned {got!r}; expected "
        "[1, 2, 3, 4, 5]. Outer for over the rows, inner for over each row"
    )
    got = flatten([])
    assert got == [], f"flatten([]) returned {got!r}; expected []"


def test_multiplication_table_small():
    got = multiplication_table(1)
    assert got == [[1]], f"multiplication_table(1) returned {got!r}; expected [[1]]"
    got = multiplication_table(2)
    assert got == [[1, 2], [2, 4]], (
        f"multiplication_table(2) returned {got!r}; expected [[1, 2], [2, 4]]. "
        "range starts at 0, so use (i + 1) * (j + 1)"
    )


def test_multiplication_table_five():
    table = multiplication_table(5)
    assert len(table) == 5, f"multiplication_table(5) has {len(table)} rows; expected 5"
    assert all(len(row) == 5 for row in table), "every row of multiplication_table(5) needs 5 numbers"
    assert table[2][3] == 12, f"row 2, column 3 is {table[2][3]!r}; expected 3 * 4 = 12"
    assert table[4] == [5, 10, 15, 20, 25], (
        f"the last row is {table[4]!r}; expected [5, 10, 15, 20, 25]"
    )
