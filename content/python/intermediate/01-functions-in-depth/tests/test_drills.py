import drills


def test_drill_01_average():
    got = drills.average(2, 4, 9)
    assert got == 5.0, 'average(2, 4, 9) returned ' + repr(got) + ', expected 5.0'
    got = drills.average(7)
    assert got == 7.0, 'average(7) returned ' + repr(got) + ', expected 7.0'
    got = drills.average()
    assert got == None, 'average() returned ' + repr(got) + ', expected None'


def test_drill_02_option_names():
    got = drills.option_names(size=3, colour="red")
    assert got == ["colour", "size"], 'option_names(size=3, colour="red") returned ' + repr(got) + ', expected ["colour", "size"]'
    got = drills.option_names()
    assert got == [], 'option_names() returned ' + repr(got) + ', expected []'


def test_drill_03_greet():
    got = drills.greet("Ana")
    assert got == "Hello, Ana", "greet('Ana') returned " + repr(got) + ", expected 'Hello, Ana'"
    got = drills.greet("Ana", loud=True)
    assert got == "HELLO, ANA!", "greet('Ana', loud=True) returned " + repr(got) + ", expected 'HELLO, ANA!'"
    try:
        drills.greet("Ana", True)
    except TypeError:
        pass
    else:
        assert False, "greet('Ana', True) worked: put * before loud so it can only be passed by name"


def test_drill_04_call_with():
    got = drills.call_with(max, [3, 9, 4])
    assert got == 9, 'call_with(max, [3, 9, 4]) returned ' + repr(got) + ', expected 9'
    got = drills.call_with(pow, [2, 5])
    assert got == 32, 'call_with(pow, [2, 5]) returned ' + repr(got) + ', expected 32'


def test_drill_05_by_last_letter():
    got = drills.by_last_letter(["bob", "ana", "cid"])
    assert got == ["ana", "bob", "cid"], 'by_last_letter(["bob", "ana", "cid"]) returned ' + repr(got) + ', expected ["ana", "bob", "cid"]'
    got = drills.by_last_letter(["xz", "ya"])
    assert got == ["ya", "xz"], 'by_last_letter(["xz", "ya"]) returned ' + repr(got) + ', expected ["ya", "xz"]'


def test_drill_06_append_to():
    got = drills.append_to(1)
    assert got == [1], "append_to(1) returned " + repr(got) + ", expected [1]"
    got = drills.append_to(2)
    assert got == [2], "a second append_to(2) returned " + repr(got) + ", expected [2]: the default list is being shared"
    got = drills.append_to(3, [0])
    assert got == [0, 3], "append_to(3, [0]) returned " + repr(got) + ", expected [0, 3]"
