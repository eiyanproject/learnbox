import pytest

from fields import Field, NonNegativeInt, Positive, Product, String


def expect_raise(error, call, why, word=None):
    """Run call(); fail unless it raises error (whose message has word, if given)."""
    try:
        call()
    except error as e:
        if word is not None:
            assert word in str(e), f"the {error.__name__} message {str(e)!r} should name the field, {word!r}"
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def setter(obj, attr, value):
    return lambda: setattr(obj, attr, value)


def test_product_happy_path():
    p = Product("kopi", 25000, 3)
    got = (p.name, p.price, p.quantity)
    assert got == ("kopi", 25000, 3), f"Product('kopi', 25000, 3) has (name, price, quantity) {got!r}"
    assert p.total() == 75000, f"total() is {p.total()!r}, expected 75000"


def test_descriptors_are_class_attributes():
    for attr, kind in [("name", String), ("price", Positive), ("quantity", NonNegativeInt)]:
        d = Product.__dict__.get(attr)
        assert isinstance(d, kind) and isinstance(d, Field), (
            f"Product.{attr} should be a {kind.__name__}() class attribute, got {d!r}"
        )
        assert getattr(Product, attr) is d, f"Product.{attr} should return the descriptor: `if obj is None: return self`"
        assert d.name == attr, f"the {attr} descriptor's name is {d.name!r}: set it in __set_name__"


def test_string_validation():
    expect_raise(TypeError, lambda: Product(123, 1, 1), "a name of 123 is not a str")
    expect_raise(ValueError, lambda: Product("x" * 41, 1, 1), "a name of 41 characters is too long", "name")
    Product("x" * 40, 1, 1)


def test_positive_validation():
    p = Product("a", 1.5, 1)
    expect_raise(ValueError, setter(p, "price", 0), "a price of 0 is not positive", "price")
    expect_raise(TypeError, setter(p, "price", "10"), "a price of '10' is not a number")
    expect_raise(TypeError, setter(p, "price", True), "True is a bool; reject bools before the int check")
    assert p.price == 1.5, f"after refused values, price is {p.price!r}; validate before storing"


def test_non_negative_int_validation():
    p = Product("a", 1, 0)
    expect_raise(ValueError, setter(p, "quantity", -1), "a quantity of -1 is negative", "quantity")
    expect_raise(TypeError, setter(p, "quantity", 2.5), "a quantity of 2.5 is not an int")
    expect_raise(TypeError, setter(p, "quantity", False), "False is a bool, not a quantity")


def test_same_descriptor_class_reused_independently():
    class Box:
        width = Positive()
        height = Positive()

    b = Box()
    b.width, b.height = 2, 3
    got = (b.width, b.height)
    assert got == (2, 3), f"two Positive fields on one class gave {got!r}; store each under its own _name"


def test_slots_block_new_attributes():
    p = Product("a", 1, 1)
    assert not hasattr(p, "__dict__"), "Product instances have a __dict__: add __slots__ with the storage names"
    expect_raise(AttributeError, setter(p, "colour", "red"), "p.colour = 'red' should be refused by __slots__")
