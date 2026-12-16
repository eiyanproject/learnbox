import drills


def test_drill_01_make_greeter():
    got = drills.make_greeter("Hi")("Ana")
    assert got == "Hi, Ana!", 'make_greeter("Hi")("Ana") returned ' + repr(got) + ', expected "Hi, Ana!"'
    got = drills.make_greeter("Yo")("Bo")
    assert got == "Yo, Bo!", 'make_greeter("Yo")("Bo") returned ' + repr(got) + ', expected "Yo, Bo!"'


def test_drill_02_make_toggle():
    t = drills.make_toggle()
    got = [t(), t(), t()]
    assert got == [True, False, True], "three calls gave " + repr(got) + ", expected [True, False, True]"
    other = drills.make_toggle()
    assert other() is True, "a second toggle should start again at True"


def test_drill_03_make_limit():
    f = drills.make_limit(2)
    got = [f(), f(), f()]
    assert got == [True, True, False], "make_limit(2): three calls gave " + repr(got) + ", expected [True, True, False]"
