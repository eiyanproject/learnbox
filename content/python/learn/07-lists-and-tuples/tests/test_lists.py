from lists import bounding_box, chunk, rotate, second_largest


def test_second_largest():
    got = second_largest([4, 9, 9, 2])
    assert got == 4, (
        f"second_largest([4, 9, 9, 2]) returned {got!r}; expected 4: the two 9s "
        "count as one value"
    )
    got = second_largest([1, 2])
    assert got == 1, f"second_largest([1, 2]) returned {got!r}; expected 1"
    got = second_largest([-5, -1, -3])
    assert got == -3, f"second_largest([-5, -1, -3]) returned {got!r}; expected -3"


def test_second_largest_none():
    got = second_largest([7, 7, 7])
    assert got is None, (
        f"second_largest([7, 7, 7]) returned {got!r}; there is only one "
        "distinct value, so return None"
    )
    got = second_largest([])
    assert got is None, f"second_largest([]) returned {got!r}; expected None"


def test_second_largest_does_not_change_input():
    data = [3, 1, 2]
    second_largest(data)
    assert data == [3, 1, 2], (
        f"second_largest changed the list it was given to {data!r}: use "
        "sorted(), not .sort()"
    )


def test_chunk():
    got = chunk([1, 2, 3, 4, 5], 2)
    assert got == [[1, 2], [3, 4], [5]], (
        f"chunk([1, 2, 3, 4, 5], 2) returned {got!r}; expected "
        "[[1, 2], [3, 4], [5]]: the last chunk may be shorter"
    )
    got = chunk([1, 2, 3], 3)
    assert got == [[1, 2, 3]], f"chunk([1, 2, 3], 3) returned {got!r}; expected [[1, 2, 3]]"
    got = chunk([], 4)
    assert got == [], f"chunk([], 4) returned {got!r}; an empty list has no chunks: []"


def test_rotate():
    got = rotate([1, 2, 3, 4, 5], 2)
    assert got == [4, 5, 1, 2, 3], (
        f"rotate([1, 2, 3, 4, 5], 2) returned {got!r}; expected [4, 5, 1, 2, 3]: "
        "the last 2 items move to the front"
    )
    got = rotate([1, 2, 3], 0)
    assert got == [1, 2, 3], (
        f"rotate([1, 2, 3], 0) returned {got!r}; rotating by 0 changes nothing. "
        "Careful: items[-0:] is the whole list"
    )


def test_rotate_wraps_large_k():
    got = rotate([1, 2, 3], 4)
    assert got == [3, 1, 2], (
        f"rotate([1, 2, 3], 4) returned {got!r}; expected [3, 1, 2]. Rotating "
        "by 4 is the same as by 4 % 3 = 1"
    )


def test_rotate_empty_and_unchanged_input():
    got = rotate([], 3)
    assert got == [], f"rotate([], 3) returned {got!r}; expected []. Check for an empty list before using %"
    data = [1, 2, 3]
    rotate(data, 1)
    assert data == [1, 2, 3], (
        f"rotate changed the list it was given to {data!r}: build and return "
        "a new list"
    )


def test_bounding_box():
    got = bounding_box([(1, 5), (-2, 3), (4, -1)])
    assert got == ((-2, -1), (4, 5)), (
        f"bounding_box([(1, 5), (-2, 3), (4, -1)]) returned {got!r}; expected "
        "((-2, -1), (4, 5)): smallest x and y, then largest x and y"
    )
    got = bounding_box([(0, 0)])
    assert got == ((0, 0), (0, 0)), (
        f"bounding_box([(0, 0)]) returned {got!r}; one point is both corners: "
        "((0, 0), (0, 0))"
    )
