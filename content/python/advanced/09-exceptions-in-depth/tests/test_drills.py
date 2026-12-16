import drills


def test_drill_01_shop_errors():
    assert issubclass(drills.ShopError, Exception), "ShopError must subclass Exception"
    OutOfStock = getattr(drills, "OutOfStock", None)
    assert OutOfStock is not None, "define OutOfStock too"
    assert issubclass(OutOfStock, drills.ShopError), "OutOfStock must subclass ShopError"
    e = OutOfStock("tea")
    assert e.item == "tea", "OutOfStock('tea').item is " + repr(e.item)
    assert "tea" in str(e), "the message " + repr(str(e)) + " should name the item"


def test_drill_02_parse_port():
    assert drills.parse_port("80") == 80, "parse_port('80') should return 80"
    try:
        drills.parse_port("x")
    except RuntimeError as e:
        assert isinstance(e.__cause__, ValueError), "__cause__ is " + repr(e.__cause__) + ": raise ... from e"
    else:
        assert False, "parse_port('x') did not raise RuntimeError"


def test_drill_03_checked_int():
    assert drills.checked_int("7", "age") == 7, "checked_int('7', 'age') should return 7"
    try:
        drills.checked_int("x", "age")
    except ValueError as e:
        notes = getattr(e, "__notes__", [])
        assert notes == ["field: age"], "the notes are " + repr(notes) + ", expected ['field: age']"
    else:
        assert False, "checked_int('x', 'age') did not raise ValueError"


def test_drill_04_run_all():
    assert drills.run_all([lambda: 1, lambda: 2]) == [1, 2], "with no failures run_all should return [1, 2]"
    def bad_value():
        raise ValueError("v")
    def bad_key():
        raise KeyError("k")
    try:
        drills.run_all([bad_value, lambda: 3, bad_key])
    except ExceptionGroup as eg:
        kinds = sorted(type(e).__name__ for e in eg.exceptions)
        assert kinds == ["KeyError", "ValueError"], "the group holds " + repr(kinds)
    else:
        assert False, "run_all did not raise an ExceptionGroup"
