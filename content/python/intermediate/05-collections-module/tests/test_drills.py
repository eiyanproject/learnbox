import drills


def test_drill_01_most_common_letter():
    got = drills.most_common_letter("banana")
    assert got == "a", 'most_common_letter("banana") returned ' + repr(got) + ', expected "a"'
    got = drills.most_common_letter("mississippi")
    assert got == "i", 'most_common_letter("mississippi") returned ' + repr(got) + ', expected "i"'


def test_drill_02_by_length():
    got = drills.by_length(["ab", "c", "de"])
    assert got == {2: ["ab", "de"], 1: ["c"]}, "by_length(['ab', 'c', 'de']) returned " + repr(got)
    assert type(got) is dict, "return a plain dict: dict(groups)"


def test_drill_03_last_n():
    got = drills.last_n(range(10), 3)
    assert got == [7, 8, 9], 'last_n(range(10), 3) returned ' + repr(got) + ', expected [7, 8, 9]'
    got = drills.last_n([1], 3)
    assert got == [1], 'last_n([1], 3) returned ' + repr(got) + ', expected [1]'


def test_drill_04_largest_two():
    got = drills.largest_two([5, 1, 9, 7])
    assert got == [9, 7], 'largest_two([5, 1, 9, 7]) returned ' + repr(got) + ', expected [9, 7]'
    got = drills.largest_two([3])
    assert got == [3], 'largest_two([3]) returned ' + repr(got) + ', expected [3]'


def test_drill_05_insert_sorted():
    got = drills.insert_sorted([1, 4, 9], 5)
    assert got == [1, 4, 5, 9], 'insert_sorted([1, 4, 9], 5) returned ' + repr(got) + ', expected [1, 4, 5, 9]'
    got = drills.insert_sorted([], 2)
    assert got == [2], 'insert_sorted([], 2) returned ' + repr(got) + ', expected [2]'
