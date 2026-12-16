from functions import bmi, greet, split_bill, square


def test_square():
    assert square(4) == 16, f"square(4) returned {square(4)!r}; it should be 4 * 4 = 16"
    assert square(-3) == 9, f"square(-3) returned {square(-3)!r}; a negative times itself is positive, 9"
    assert square(0) == 0, f"square(0) returned {square(0)!r}; it should be 0"


def test_square_returns_rather_than_prints():
    assert square(5) is not None, (
        "square() gave back None: it needs a return statement, not print()"
    )


def test_greet_default():
    assert greet("Ana") == "Hello, Ana!", (
        f"greet('Ana') returned {greet('Ana')!r}; it should be 'Hello, Ana!' "
        "(greeting, comma, space, name, exclamation mark)"
    )


def test_greet_custom_greeting():
    assert greet("Budi", "Hi") == "Hi, Budi!", (
        f"greet('Budi', 'Hi') returned {greet('Budi', 'Hi')!r}; a second "
        "argument replaces Hello"
    )
    assert greet(greeting="Welcome", name="Citra") == "Welcome, Citra!", (
        "greet(greeting='Welcome', name='Citra') should be 'Welcome, Citra!': "
        "keep the parameter names name and greeting"
    )


def test_bmi_rounded():
    assert bmi(70, 1.75) == 22.9, (
        f"bmi(70, 1.75) returned {bmi(70, 1.75)!r}; it should be "
        "70 / 1.75 ** 2 rounded to 1 decimal place, 22.9"
    )
    assert bmi(50, 1.6) == 19.5, f"bmi(50, 1.6) returned {bmi(50, 1.6)!r}; expected 19.5"


def test_split_bill_even():
    assert split_bill(90, 3) == (30.0, 0.0), (
        f"split_bill(90, 3) returned {split_bill(90, 3)!r}; expected two "
        "values, (30.0, 0.0)"
    )


def test_split_bill_leftover():
    result = split_bill(100, 3)
    assert isinstance(result, tuple) and len(result) == 2, (
        f"split_bill(100, 3) returned {result!r}; return two values: "
        "return share, leftover"
    )
    share, leftover = result
    assert share == 33.33, f"the share is {share!r}; it should be round(100 / 3, 2) = 33.33"
    assert leftover == 0.01, (
        f"the leftover is {leftover!r}; it should be 100 - 33.33 * 3, "
        "rounded to 2 decimals: 0.01"
    )
