import drills


def test_drill_01_double_result():
    @drills.double_result
    def add(a, b):
        return a + b
    got = add(2, 3)
    assert got == 10, "add(2, 3) decorated with double_result returned " + repr(got) + ", expected 10"


def test_drill_02_negate():
    @drills.negate
    def five():
        return 5
    got = five()
    assert got == -5, "five() decorated with negate returned " + repr(got) + ", expected -5"
    assert five.__name__ == "five", "the decorated function is named " + repr(five.__name__) + ": use functools.wraps"


def test_drill_03_remember_last():
    @drills.remember_last
    def sq(n):
        return n * n
    assert sq.last is None, "before any call, .last is " + repr(sq.last) + ", expected None"
    got = sq(3)
    assert got == 9, "sq(3) returned " + repr(got) + ", expected 9"
    assert sq.last == 9, "after sq(3), .last is " + repr(sq.last) + ", expected 9"


def test_drill_04_add_suffix():
    @drills.add_suffix("!")
    def hi(name):
        return "hi " + name
    got = hi("ana")
    assert got == "hi ana!", "hi('ana') decorated with add_suffix('!') returned " + repr(got) + ", expected 'hi ana!'"
