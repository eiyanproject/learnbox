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


def test_drill_03_hello_functions():
    got = [f() for f in drills.hello_functions(["Ana", "Bo", "Cy"])]
    assert got == ["Hi, Ana", "Hi, Bo", "Hi, Cy"], "calling each function gave " + repr(got) + ", expected ['Hi, Ana', 'Hi, Bo', 'Hi, Cy']: capture name with a default argument, name=name"
    got = drills.hello_functions([])
    assert got == [], "hello_functions([]) returned " + repr(got) + ", expected []"
