import pytest

from decisions import describe_number, grade, is_leap_year, ticket_price


@pytest.mark.parametrize(
    "score, expected",
    [(100, "A"), (90, "A"), (89, "B"), (80, "B"), (79, "C"), (70, "C"), (69, "D"), (60, "D"), (59, "F"), (0, "F")],
)
def test_grade_boundaries(score, expected):
    got = grade(score)
    assert got == expected, (
        f"grade({score}) returned {got!r}; expected {expected!r}. Check the "
        "boundary (>= or >) and that higher bands are tested first"
    )


def test_leap_years():
    assert is_leap_year(2024) is True, "2024 divides by 4 and not by 100: it is a leap year (True)"
    assert is_leap_year(2000) is True, "2000 divides by 400: it is a leap year (True)"


def test_not_leap_years():
    assert is_leap_year(2023) is False, "2023 does not divide by 4: not a leap year (False)"
    assert is_leap_year(1900) is False, (
        "1900 divides by 100 but not by 400: not a leap year (False)"
    )


def test_free_tickets():
    assert ticket_price(2, False) == 0, f"ticket_price(2, False) is {ticket_price(2, False)!r}; under 3 is free (0)"
    assert ticket_price(70, True) == 0, f"ticket_price(70, True) is {ticket_price(70, True)!r}; 65 and over is free (0)"
    assert ticket_price(65, False) == 0, f"ticket_price(65, False) is {ticket_price(65, False)!r}; 65 itself is free: use >= 65"


def test_child_tickets_have_no_weekend_surcharge():
    assert ticket_price(3, False) == 8, f"ticket_price(3, False) is {ticket_price(3, False)!r}; 3 to 12 costs 8"
    assert ticket_price(12, True) == 8, (
        f"ticket_price(12, True) is {ticket_price(12, True)!r}; children pay 8 "
        "at the weekend too"
    )


def test_adult_tickets():
    assert ticket_price(13, False) == 15, f"ticket_price(13, False) is {ticket_price(13, False)!r}; 13 to 64 costs 15 on a weekday"
    assert ticket_price(40, True) == 18, f"ticket_price(40, True) is {ticket_price(40, True)!r}; adults pay 18 at the weekend"
    assert ticket_price(64, True) == 18, f"ticket_price(64, True) is {ticket_price(64, True)!r}; 64 is still an adult: 18 at the weekend"


@pytest.mark.parametrize(
    "n, expected",
    [(0, "zero"), (4, "positive even"), (7, "positive odd"), (-2, "negative even"), (-9, "negative odd")],
)
def test_describe_number(n, expected):
    got = describe_number(n)
    assert got == expected, (
        f"describe_number({n}) returned {got!r}; expected {expected!r} "
        "(sign, one space, then even or odd)"
    )
