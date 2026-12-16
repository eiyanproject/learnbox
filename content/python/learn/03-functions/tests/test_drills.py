import drills


def test_drill_01_triple():
    got = drills.triple(4)
    assert got == 12, 'triple(4) returned ' + repr(got) + ', expected 12'
    got = drills.triple(0)
    assert got == 0, 'triple(0) returned ' + repr(got) + ', expected 0'
    got = drills.triple(-2)
    assert got == -6, 'triple(-2) returned ' + repr(got) + ', expected -6'


def test_drill_02_perimeter():
    got = drills.perimeter(3, 4)
    assert got == 14, 'perimeter(3, 4) returned ' + repr(got) + ', expected 14'
    got = drills.perimeter(1, 1)
    assert got == 4, 'perimeter(1, 1) returned ' + repr(got) + ', expected 4'
    got = drills.perimeter(10, 0)
    assert got == 20, 'perimeter(10, 0) returned ' + repr(got) + ', expected 20'


def test_drill_03_shout():
    got = drills.shout("hi")
    assert got == "hi!", 'shout("hi") returned ' + repr(got) + ', expected "hi!"'
    got = drills.shout("stop")
    assert got == "stop!", 'shout("stop") returned ' + repr(got) + ', expected "stop!"'


def test_drill_04_power():
    got = drills.power(3)
    assert got == 9, 'power(3) returned ' + repr(got) + ', expected 9'
    got = drills.power(2, 3)
    assert got == 8, 'power(2, 3) returned ' + repr(got) + ', expected 8'
    got = drills.power(5, exponent=1)
    assert got == 5, 'power(5, exponent=1) returned ' + repr(got) + ', expected 5'


def test_drill_05_price_tag():
    got = drills.price_tag("tea", 300)
    assert got == "tea costs 300 yen", 'price_tag("tea", 300) returned ' + repr(got) + ', expected "tea costs 300 yen"'
    got = drills.price_tag("bread", 120)
    assert got == "bread costs 120 yen", 'price_tag("bread", 120) returned ' + repr(got) + ', expected "bread costs 120 yen"'


def test_drill_06_hours_and_minutes():
    got = drills.hours_and_minutes(135)
    assert got == (2, 15), 'hours_and_minutes(135) returned ' + repr(got) + ', expected (2, 15)'
    got = drills.hours_and_minutes(60)
    assert got == (1, 0), 'hours_and_minutes(60) returned ' + repr(got) + ', expected (1, 0)'
    got = drills.hours_and_minutes(45)
    assert got == (0, 45), 'hours_and_minutes(45) returned ' + repr(got) + ', expected (0, 45)'
