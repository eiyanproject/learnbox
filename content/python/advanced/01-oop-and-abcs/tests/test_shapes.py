import math

import pytest

from shapes import Circle, Rectangle, Shape, Square


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_shape_is_abstract():
    expect_raise(TypeError, Shape, "Shape() should be refused: make Shape an ABC with abstract area and perimeter")


def test_incomplete_subclass_cannot_be_created():
    class Blob(Shape):
        def area(self):
            return 1

    expect_raise(TypeError, Blob, "a Shape with no perimeter() should not be creatable: mark perimeter @abstractmethod")


def test_rectangle():
    r = Rectangle(3, 4)
    assert isinstance(r, Shape), "Rectangle should inherit from Shape"
    assert r.area() == 12, f"Rectangle(3, 4).area() is {r.area()!r}, expected 12"
    assert r.perimeter() == 14, f"Rectangle(3, 4).perimeter() is {r.perimeter()!r}, expected 14"
    got = r.describe()
    assert got == "Rectangle area=12.00 perimeter=14.00", (
        f"describe() returned {got!r}; expected 'Rectangle area=12.00 perimeter=14.00'"
    )


def test_rectangle_validation():
    expect_raise(ValueError, lambda: Rectangle(0, 5), "Rectangle(0, 5): __init__ should assign through the checking property")
    r = Rectangle(1, 1)

    def set_bad():
        r.height = -2

    expect_raise(ValueError, set_bad, "r.height = -2 should be refused by the height setter")
    assert r.height == 1, f"after a refused value, height is {r.height!r}; check before storing"


def test_width_is_a_property():
    assert isinstance(Rectangle.__dict__.get("width"), property), (
        "Rectangle.width should be a property: @property def width(self), plus @width.setter"
    )


def test_square_keeps_sides_equal():
    s = Square(2)
    assert isinstance(s, Rectangle), "Square should inherit from Rectangle"
    s.width = 5
    assert (s.width, s.height) == (5, 5), f"after s.width = 5, the sides are {(s.width, s.height)!r}, expected (5, 5)"
    s.height = 3
    assert (s.width, s.height) == (3, 3), f"after s.height = 3, the sides are {(s.width, s.height)!r}, expected (3, 3)"
    got = s.describe()
    assert got == "Square area=9.00 perimeter=12.00", f"describe() returned {got!r}; use type(self).__name__"


def test_square_from_area():
    s = Square.from_area(49)
    assert type(s) is Square, f"Square.from_area(49) returned a {type(s).__name__}, expected a Square"
    assert s.width == 7, f"Square.from_area(49).width is {s.width!r}, expected 7"


def test_square_from_area_respects_subclass():
    class Tile(Square):
        pass

    got = type(Tile.from_area(4)).__name__
    assert got == "Tile", f"Tile.from_area(4) built a {got}; build with cls(...), not Square(...)"


def test_circle():
    c = Circle(2)
    assert math.isclose(c.area(), 4 * math.pi), f"Circle(2).area() is {c.area()!r}, expected 4 * pi"
    got = c.describe()
    assert got == "Circle area=12.57 perimeter=12.57", f"Circle(2).describe() returned {got!r}"

    def set_bad():
        c.radius = 0

    expect_raise(ValueError, set_bad, "c.radius = 0 should be refused by the radius setter")
