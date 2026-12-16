from toolbox import grade_for, index_by_tag, k_smallest, moving_average, top_words


def test_top_words():
    text = "the cat and The dog and THE bird"
    got = top_words(text, 2)
    assert got == [("the", 3), ("and", 2)], (
        f"top_words(text, 2) returned {got!r}; expected [('the', 3), ('and', 2)]: lower-case before counting"
    )
    got = top_words("", 3)
    assert got == [], f"top_words('', 3) returned {got!r}, expected []"


def test_index_by_tag():
    items = [("ana", ["red", "admin"]), ("budi", ["blue"]), ("citra", ["red"])]
    result = index_by_tag(items)
    assert result == {"red": ["ana", "citra"], "admin": ["ana"], "blue": ["budi"]}, (
        f"index_by_tag returned {result!r}; expected each tag mapped to its names in order"
    )
    assert type(result) is dict, (
        f"index_by_tag returned a {type(result).__name__}; convert it with dict(...) before returning"
    )


def test_moving_average():
    got = list(moving_average([1, 2, 3, 4, 5], 2))
    assert got == [1.5, 2.5, 3.5, 4.5], f"moving_average([1, 2, 3, 4, 5], 2) gave {got!r}"
    got = list(moving_average([10, 20, 30], 3))
    assert got == [20.0], f"moving_average([10, 20, 30], 3) gave {got!r}, expected [20.0]"
    got = list(moving_average([1, 2], 3))
    assert got == [], f"moving_average([1, 2], 3) gave {got!r}; a list shorter than the window yields nothing"


def test_moving_average_is_lazy():
    def forever():
        n = 0
        while True:
            n += 1
            yield n

    avg = moving_average(forever(), 3)
    got = [next(avg), next(avg)]
    assert got == [2.0, 3.0], (
        f"the first two averages of 1, 2, 3, ... with window 3 are {got!r}, expected [2.0, 3.0]"
    )


def test_k_smallest():
    got = k_smallest([5, 1, 9, 3, 7], 3)
    assert got == [1, 3, 5], f"k_smallest([5, 1, 9, 3, 7], 3) returned {got!r}, expected [1, 3, 5]"
    got = k_smallest([2], 5)
    assert got == [2], f"k_smallest([2], 5) returned {got!r}; with fewer than k items, return them all"


def test_grades():
    for score, grade in zip((0, 59, 60, 69, 70, 79, 80, 89, 90, 100), "FFDDCCBBAA"):
        got = grade_for(score)
        assert got == grade, f"grade_for({score}) returned {got!r}, expected {grade!r}"
