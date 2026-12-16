import drills


def test_drill_01_constant():
    class C:
        x = drills.Constant(5)
    got = C().x
    assert got == 5, "C().x with x = Constant(5) is " + repr(got)


def test_drill_02_own_name():
    class C:
        colour = drills.OwnName()
        size = drills.OwnName()
    assert C().colour == "colour", "C().colour is " + repr(C().colour)
    assert C().size == "size", "C().size is " + repr(C().size)


def test_drill_03_not_empty():
    class Book:
        title = drills.NotEmpty()
    a, b = Book(), Book()
    a.title, b.title = "Dune", "Emma"
    assert (a.title, b.title) == ("Dune", "Emma"), "two books read back " + repr((a.title, b.title)) + ": store the value on the object, not the descriptor"
    try:
        a.title = ""
    except ValueError:
        pass
    else:
        assert False, "setting title to '' did not raise ValueError"


def test_drill_04_pixel():
    p = drills.Pixel(1, 2)
    assert (p.x, p.y) == (1, 2), "Pixel(1, 2) holds " + repr((p.x, p.y))
    try:
        p.z = 3
    except AttributeError:
        pass
    else:
        assert False, "Pixel(1, 2).z = 3 worked: add __slots__ = ('x', 'y')"
