import drills


def test_drill_01_first_two():
    got = drills.first_two("hey")
    assert got == ["h", "e"], 'first_two("hey") returned ' + repr(got) + ', expected ["h", "e"]'
    got = drills.first_two(range(5, 10))
    assert got == [5, 6], 'first_two(range(5, 10)) returned ' + repr(got) + ', expected [5, 6]'


def test_drill_02_evens_up_to():
    import types
    g = drills.evens_up_to(6)
    assert isinstance(g, types.GeneratorType), "evens_up_to(6) returned " + repr(g) + ": use yield, not return"
    got = list(g)
    assert got == [0, 2, 4, 6], "list(evens_up_to(6)) is " + repr(got) + ", expected [0, 2, 4, 6]"


def test_drill_03_squares_forever():
    from itertools import islice
    got = list(islice(drills.squares_forever(), 4))
    assert got == [1, 4, 9, 16], "the first four values are " + repr(got) + ", expected [1, 4, 9, 16]"


def test_drill_04_total_length():
    got = drills.total_length(["ab", "cde"])
    assert got == 5, 'total_length(["ab", "cde"]) returned ' + repr(got) + ', expected 5'
    got = drills.total_length([])
    assert got == 0, 'total_length([]) returned ' + repr(got) + ', expected 0'
