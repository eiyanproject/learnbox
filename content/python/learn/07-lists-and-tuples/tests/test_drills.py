import drills


def test_drill_01_last_three():
    got = drills.last_three([1, 2, 3, 4, 5])
    assert got == [3, 4, 5], 'last_three([1, 2, 3, 4, 5]) returned ' + repr(got) + ', expected [3, 4, 5]'
    got = drills.last_three([7])
    assert got == [7], 'last_three([7]) returned ' + repr(got) + ', expected [7]'
    got = drills.last_three([])
    assert got == [], 'last_three([]) returned ' + repr(got) + ', expected []'


def test_drill_02_spread():
    got = drills.spread([5, 2, 9, 1])
    assert got == 8, 'spread([5, 2, 9, 1]) returned ' + repr(got) + ', expected 8'
    got = drills.spread([4])
    assert got == 0, 'spread([4]) returned ' + repr(got) + ', expected 0'


def test_drill_03_shortest_first():
    words = ["ccc", "a", "bb"]
    got = drills.shortest_first(words)
    assert got == ["a", "bb", "ccc"], "shortest_first(['ccc', 'a', 'bb']) returned " + repr(got) + ", expected ['a', 'bb', 'ccc']"
    assert words == ["ccc", "a", "bb"], "shortest_first changed the list it was given: use sorted(), not .sort()"


def test_drill_04_with_item():
    items = [1, 2]
    got = drills.with_item(items, 3)
    assert got == [1, 2, 3], "with_item([1, 2], 3) returned " + repr(got) + ", expected [1, 2, 3]"
    assert items == [1, 2], "with_item changed the list it was given to " + repr(items) + ": append to a copy"


def test_drill_05_midpoint():
    got = drills.midpoint((0, 0), (4, 2))
    assert got == (2.0, 1.0), 'midpoint((0, 0), (4, 2)) returned ' + repr(got) + ', expected (2.0, 1.0)'
    got = drills.midpoint((1, 5), (3, -1))
    assert got == (2.0, 2.0), 'midpoint((1, 5), (3, -1)) returned ' + repr(got) + ', expected (2.0, 2.0)'


def test_drill_06_diagonal():
    got = drills.diagonal([[1, 2], [3, 4]])
    assert got == [1, 4], 'diagonal([[1, 2], [3, 4]]) returned ' + repr(got) + ', expected [1, 4]'
    got = drills.diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert got == [1, 5, 9], 'diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) returned ' + repr(got) + ', expected [1, 5, 9]'
