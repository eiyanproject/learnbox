import drills


def test_drill_01_sum_list():
    got = drills.sum_list([1, 2, 3])
    assert got == 6, 'sum_list([1, 2, 3]) returned ' + repr(got) + ', expected 6'
    got = drills.sum_list([])
    assert got == 0, 'sum_list([]) returned ' + repr(got) + ', expected 0'


def test_drill_02_stairs():
    got = drills.stairs(4)
    assert got == 5, 'stairs(4) returned ' + repr(got) + ', expected 5'
    got = drills.stairs(1)
    assert got == 1, 'stairs(1) returned ' + repr(got) + ', expected 1'
    got = drills.stairs(80)
    assert got == 37889062373143906, 'stairs(80) returned ' + repr(got) + ', expected 37889062373143906'


def test_drill_03_has_duplicates():
    got = drills.has_duplicates([3, 1, 3])
    assert got == True, 'has_duplicates([3, 1, 3]) returned ' + repr(got) + ', expected True'
    got = drills.has_duplicates([1, 2, 3])
    assert got == False, 'has_duplicates([1, 2, 3]) returned ' + repr(got) + ', expected False'
    got = drills.has_duplicates(list(range(100000)) + [5])
    assert got == True, 'has_duplicates(list(range(100000)) + [5]) returned ' + repr(got) + ', expected True'


def test_drill_04_subsets():
    got = drills.subsets([1, 2])
    assert got is not None and sorted(got) == [[], [1], [1, 2], [2]], "subsets([1, 2]) returned " + repr(got)
    got = drills.subsets([1, 2, 3])
    assert got is not None and len(got) == 8, "subsets([1, 2, 3]) should have 8 subsets, got " + repr(got)
    assert sorted(got) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]], "subsets([1, 2, 3]) returned " + repr(got)
