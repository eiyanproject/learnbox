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


def test_drill_03_make_adders():
    adders = drills.make_adders(3)
    got = [f(10) for f in adders]
    assert got == [10, 11, 12], "make_adders(3): calling each function on 10 gave " + repr(got) + ", expected [10, 11, 12]: capture i with a default argument, i=i"
    got = drills.make_adders(0)
    assert got == [], "make_adders(0) returned " + repr(got) + ", expected []"
