import drills


def test_drill_01_upper_all():
    got = drills.upper_all(["a", "bc"])
    assert got == ["A", "BC"], 'upper_all(["a", "bc"]) returned ' + repr(got) + ', expected ["A", "BC"]'
    got = drills.upper_all([])
    assert got == [], 'upper_all([]) returned ' + repr(got) + ', expected []'


def test_drill_02_positives():
    got = drills.positives([3, -1, 0, 5])
    assert got == [3, 5], 'positives([3, -1, 0, 5]) returned ' + repr(got) + ', expected [3, 5]'
    got = drills.positives([-2])
    assert got == [], 'positives([-2]) returned ' + repr(got) + ', expected []'


def test_drill_03_clip():
    got = drills.clip([3, -1, 5])
    assert got == [3, 0, 5], 'clip([3, -1, 5]) returned ' + repr(got) + ', expected [3, 0, 5]'
    got = drills.clip([-4, -2])
    assert got == [0, 0], 'clip([-4, -2]) returned ' + repr(got) + ', expected [0, 0]'


def test_drill_04_first_letters():
    got = drills.first_letters(["ant", "asp", "bee"])
    assert got == {"a", "b"}, 'first_letters(["ant", "asp", "bee"]) returned ' + repr(got) + ', expected {"a", "b"}'
    got = drills.first_letters([])
    assert got == set(), 'first_letters([]) returned ' + repr(got) + ', expected set()'


def test_drill_05_squares_dict():
    got = drills.squares_dict(3)
    assert got == {1: 1, 2: 4, 3: 9}, 'squares_dict(3) returned ' + repr(got) + ', expected {1: 1, 2: 4, 3: 9}'
    got = drills.squares_dict(0)
    assert got == {}, 'squares_dict(0) returned ' + repr(got) + ', expected {}'


def test_drill_06_all_pairs():
    got = drills.all_pairs([1, 2], ["a", "b"])
    assert got == [(1, "a"), (1, "b"), (2, "a"), (2, "b")], 'all_pairs([1, 2], ["a", "b"]) returned ' + repr(got) + ', expected [(1, "a"), (1, "b"), (2, "a"), (2, "b")]'
    got = drills.all_pairs([], [1])
    assert got == [], 'all_pairs([], [1]) returned ' + repr(got) + ', expected []'
