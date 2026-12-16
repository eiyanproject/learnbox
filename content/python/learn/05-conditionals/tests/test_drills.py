import drills


def test_drill_01_water_state():
    got = drills.water_state(-5)
    assert got == "ice", 'water_state(-5) returned ' + repr(got) + ', expected "ice"'
    got = drills.water_state(0)
    assert got == "water", 'water_state(0) returned ' + repr(got) + ', expected "water"'
    got = drills.water_state(99)
    assert got == "water", 'water_state(99) returned ' + repr(got) + ', expected "water"'
    got = drills.water_state(100)
    assert got == "steam", 'water_state(100) returned ' + repr(got) + ', expected "steam"'


def test_drill_02_in_range():
    got = drills.in_range(5, 1, 10)
    assert got == True, 'in_range(5, 1, 10) returned ' + repr(got) + ', expected True'
    got = drills.in_range(10, 1, 10)
    assert got == True, 'in_range(10, 1, 10) returned ' + repr(got) + ', expected True'
    got = drills.in_range(11, 1, 10)
    assert got == False, 'in_range(11, 1, 10) returned ' + repr(got) + ', expected False'
    got = drills.in_range(0, 1, 10)
    assert got == False, 'in_range(0, 1, 10) returned ' + repr(got) + ', expected False'


def test_drill_03_same_word():
    got = drills.same_word("Apple", "apple")
    assert got == True, 'same_word("Apple", "apple") returned ' + repr(got) + ', expected True'
    got = drills.same_word("apple", "apples")
    assert got == False, 'same_word("apple", "apples") returned ' + repr(got) + ', expected False'


def test_drill_04_can_drive():
    got = drills.can_drive(20, True)
    assert got == True, 'can_drive(20, True) returned ' + repr(got) + ', expected True'
    got = drills.can_drive(20, False)
    assert got == False, 'can_drive(20, False) returned ' + repr(got) + ', expected False'
    got = drills.can_drive(17, True)
    assert got == False, 'can_drive(17, True) returned ' + repr(got) + ', expected False'


def test_drill_05_is_weekend():
    got = drills.is_weekend("Sun")
    assert got == True, 'is_weekend("Sun") returned ' + repr(got) + ', expected True'
    got = drills.is_weekend("Sat")
    assert got == True, 'is_weekend("Sat") returned ' + repr(got) + ', expected True'
    got = drills.is_weekend("Mon")
    assert got == False, 'is_weekend("Mon") returned ' + repr(got) + ', expected False'


def test_drill_06_name_or_stranger():
    got = drills.name_or_stranger("")
    assert got == "stranger", 'name_or_stranger("") returned ' + repr(got) + ', expected "stranger"'
    got = drills.name_or_stranger("Ana")
    assert got == "Ana", 'name_or_stranger("Ana") returned ' + repr(got) + ', expected "Ana"'


def test_drill_07_average_of():
    got = drills.average_of(6, 3)
    assert got == 2.0, 'average_of(6, 3) returned ' + repr(got) + ', expected 2.0'
    got = drills.average_of(6, 0)
    assert got == None, 'average_of(6, 0) returned ' + repr(got) + ', expected None'
    got = drills.average_of(0, 5)
    assert got == 0.0, 'average_of(0, 5) returned ' + repr(got) + ', expected 0.0'


def test_drill_08_bigger():
    got = drills.bigger(3, 8)
    assert got == 8, 'bigger(3, 8) returned ' + repr(got) + ', expected 8'
    got = drills.bigger(9, 2)
    assert got == 9, 'bigger(9, 2) returned ' + repr(got) + ', expected 9'
    got = drills.bigger(4, 4)
    assert got == 4, 'bigger(4, 4) returned ' + repr(got) + ', expected 4'
