import importlib
import io
import pathlib
from contextlib import redirect_stdout

import pytest

HERE = pathlib.Path(__file__).parent


def test_package_exports():
    shop = importlib.import_module("shop")
    names = getattr(shop, "__all__", None)
    assert names is not None and set(names) == {"Cart", "apply_discount", "TAX_RATE"}, (
        f"shop.__all__ is {names!r}; set it in shop/__init__.py to ['Cart', 'apply_discount', 'TAX_RATE']"
    )
    assert shop.TAX_RATE == 0.11, f"shop.TAX_RATE is {shop.TAX_RATE!r}; import it in __init__.py"
    assert shop.Cart is importlib.import_module("shop.cart").Cart, (
        "shop.Cart should be the Cart from shop/cart.py: from .cart import Cart"
    )


def test_cart_uses_relative_import():
    source = (HERE / "shop" / "cart.py").read_text()
    assert "from .pricing import" in source, (
        "shop/cart.py should import from its sibling with a relative import: from .pricing import ..."
    )


def test_apply_discount():
    from shop import apply_discount

    for amount, percent, want in ((200, 25, 150), (99, 0, 99), (50, 100, 0)):
        got = apply_discount(amount, percent)
        assert got == want, f"apply_discount({amount}, {percent}) returned {got!r}, expected {want}"
    for bad in (-1, 101):
        try:
            apply_discount(10, bad)
        except ValueError:
            continue
        pytest.fail(f"apply_discount(10, {bad}) should raise ValueError: percent must be from 0 to 100")


def test_cart_add_and_count():
    from shop import Cart

    c = Cart()
    c.add("tea", 10000)
    c.add("tea", 10000, 2)
    c.add("cake", 15000)
    got = c.count()
    assert got == 4, (
        f"one tea, two more teas and a cake: count() returned {got!r}, expected 4. "
        "Adding a name again should increase its quantity"
    )


def test_cart_total_with_tax_and_discount():
    from shop import Cart

    c = Cart()
    c.add("coffee", 25000, 2)
    c.add("bread", 18000)
    got = c.total()
    assert got == 75480.0, f"total() for 68000 of goods is {got!r}; expected 75480.0 (68000 plus 11% tax)"
    got = c.total(discount_percent=10)
    assert got == 67932.0, (
        f"total(discount_percent=10) is {got!r}; expected 67932.0: take 10% off first, then add tax"
    )


def test_empty_cart():
    from shop import Cart

    got = Cart().total()
    assert got == 0, f"an empty cart's total() is {got!r}, expected 0"


def test_main_has_guard():
    buf = io.StringIO()
    with redirect_stdout(buf):
        main = importlib.import_module("main")
    assert buf.getvalue() == "", (
        f"importing main.py printed {buf.getvalue()!r}; move the code into main() under the __main__ guard"
    )
    assert hasattr(main, "main"), "main.py should define a function main()"
    with redirect_stdout(buf):
        main.main()
    assert "67932.0" in buf.getvalue(), f"main() printed {buf.getvalue()!r}; it should print the total, 67932.0"
