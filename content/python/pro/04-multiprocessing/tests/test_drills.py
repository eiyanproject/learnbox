import drills


def test_drill_01_is_picklable():
    assert drills.is_picklable([1, 2]) is True, "a list should be picklable"
    assert drills.is_picklable(len) is True, "a built-in function should be picklable"
    assert drills.is_picklable(lambda x: x) is False, "a lambda cannot be pickled"


def test_drill_02_split_evenly():
    got = drills.split_evenly([1, 2, 3, 4, 5], 2)
    assert got == [[1, 2, 3], [4, 5]], 'split_evenly([1, 2, 3, 4, 5], 2) returned ' + repr(got) + ', expected [[1, 2, 3], [4, 5]]'
    got = drills.split_evenly([1, 2, 3], 3)
    assert got == [[1], [2], [3]], 'split_evenly([1, 2, 3], 3) returned ' + repr(got) + ', expected [[1], [2], [3]]'
    got = drills.split_evenly(list(range(10)), 3)
    assert got == [[0, 1, 2, 3], [4, 5, 6], [7, 8, 9]], 'split_evenly(list(range(10)), 3) returned ' + repr(got) + ', expected [[0, 1, 2, 3], [4, 5, 6], [7, 8, 9]]'
