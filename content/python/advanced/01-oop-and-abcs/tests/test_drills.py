import drills


def test_drill_01_cat():
    got = drills.Cat("Tom", True).describe()
    assert got == "Tom makes a sound (indoor)", "Cat('Tom', True).describe() returned " + repr(got)
    got = drills.Cat("Kit", False).describe()
    assert got == "Kit makes a sound", "Cat('Kit', False).describe() returned " + repr(got)


def test_drill_02_temperature():
    t = drills.Temperature(20)
    assert t.celsius == 20, "Temperature(20).celsius is " + repr(t.celsius)
    for make in (lambda: drills.Temperature(-300), lambda: setattr(t, "celsius", -500)):
        try:
            make()
        except ValueError:
            pass
        else:
            assert False, "a temperature below -273.15 was accepted: check it in the property's setter"


def test_drill_03_colour():
    c = drills.Colour.from_hex("#ff8000")
    assert (c.red, c.green, c.blue) == (255, 128, 0), "Colour.from_hex('#ff8000') gave " + repr((c.red, c.green, c.blue))
    class Sub(drills.Colour):
        pass
    assert type(Sub.from_hex("#000000")) is Sub, "Sub.from_hex should make a Sub: call cls(...), not Colour(...)"


def test_drill_04_polite():
    try:
        p = drills.Polite()
    except TypeError as e:
        assert False, "Polite() cannot be made yet: " + str(e)
    got = p.greet("Ana")
    assert got == "Good day, Ana.", "Polite().greet('Ana') returned " + repr(got)
    assert isinstance(p, drills.Greeter), "Polite must subclass Greeter"
