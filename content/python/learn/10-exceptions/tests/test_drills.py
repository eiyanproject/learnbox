import drills


def test_drill_01_to_number():
    got = drills.to_number("42")
    assert got == 42, 'to_number("42") returned ' + repr(got) + ', expected 42'
    got = drills.to_number("x")
    assert got == 0, 'to_number("x") returned ' + repr(got) + ', expected 0'
    got = drills.to_number("4.5")
    assert got == 0, 'to_number("4.5") returned ' + repr(got) + ', expected 0'


def test_drill_02_lookup():
    got = drills.lookup({"a": 1}, "a")
    assert got == 1, 'lookup({"a": 1}, "a") returned ' + repr(got) + ', expected 1'
    got = drills.lookup({"a": 1}, "b")
    assert got == "missing", 'lookup({"a": 1}, "b") returned ' + repr(got) + ', expected "missing"'


def test_drill_03_check_percent():
    got = drills.check_percent(50)
    assert got == 50, "check_percent(50) returned " + repr(got) + ", expected 50"
    for bad in (120, -1):
        try:
            drills.check_percent(bad)
        except ValueError:
            pass
        else:
            assert False, f"check_percent({bad}) did not raise ValueError"


def test_drill_04_too_cold():
    assert issubclass(drills.TooCold, Exception), "TooCold must be a subclass of Exception: class TooCold(Exception):"
    try:
        raise drills.TooCold("-40")
    except drills.TooCold as e:
        assert str(e) == "-40", "str(TooCold('-40')) gave " + repr(str(e)) + ", expected '-40'"
