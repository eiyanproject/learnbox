import drills


def test_drill_01_total_length():
    got = drills.total_length(["hi", "there"])
    assert got == 7, 'total_length(["hi", "there"]) returned ' + repr(got) + ', expected 7'
    got = drills.total_length([])
    assert got == 0, 'total_length([]) returned ' + repr(got) + ', expected 0'


def test_drill_02_sum_evens():
    got = drills.sum_evens(6)
    assert got == 12, 'sum_evens(6) returned ' + repr(got) + ', expected 12'
    got = drills.sum_evens(7)
    assert got == 12, 'sum_evens(7) returned ' + repr(got) + ', expected 12'
    got = drills.sum_evens(0)
    assert got == 0, 'sum_evens(0) returned ' + repr(got) + ', expected 0'


def test_drill_03_factorial():
    got = drills.factorial(5)
    assert got == 120, 'factorial(5) returned ' + repr(got) + ', expected 120'
    got = drills.factorial(1)
    assert got == 1, 'factorial(1) returned ' + repr(got) + ', expected 1'
    got = drills.factorial(0)
    assert got == 1, 'factorial(0) returned ' + repr(got) + ', expected 1'


def test_drill_04_doubles():
    got = drills.doubles([1, 2, 3])
    assert got == [2, 4, 6], 'doubles([1, 2, 3]) returned ' + repr(got) + ', expected [2, 4, 6]'
    got = drills.doubles([])
    assert got == [], 'doubles([]) returned ' + repr(got) + ', expected []'


def test_drill_05_halvings():
    got = drills.halvings(8)
    assert got == 3, 'halvings(8) returned ' + repr(got) + ', expected 3'
    got = drills.halvings(1)
    assert got == 0, 'halvings(1) returned ' + repr(got) + ', expected 0'
    got = drills.halvings(10)
    assert got == 3, 'halvings(10) returned ' + repr(got) + ', expected 3'


def test_drill_06_first_negative():
    got = drills.first_negative([3, -1, -5])
    assert got == -1, 'first_negative([3, -1, -5]) returned ' + repr(got) + ', expected -1'
    got = drills.first_negative([1, 2])
    assert got == None, 'first_negative([1, 2]) returned ' + repr(got) + ', expected None'
    got = drills.first_negative([])
    assert got == None, 'first_negative([]) returned ' + repr(got) + ', expected None'


def test_drill_07_skip_blanks():
    got = drills.skip_blanks(["a", "", "b"])
    assert got == ["a", "b"], 'skip_blanks(["a", "", "b"]) returned ' + repr(got) + ', expected ["a", "b"]'
    got = drills.skip_blanks(["", ""])
    assert got == [], 'skip_blanks(["", ""]) returned ' + repr(got) + ', expected []'
