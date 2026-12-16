import pytest

import shopping


def test_apples_total():
    assert shopping.apples_total == pytest.approx(5.40), (
        f"apples_total is {shopping.apples_total!r}; it should be "
        "apple_price * apple_count"
    )


def test_bread_total():
    assert shopping.bread_total == pytest.approx(4.70), (
        f"bread_total is {shopping.bread_total!r}; it should be "
        "bread_price * bread_count"
    )


def test_total_is_rounded():
    assert shopping.total == 10.10, (
        f"total is {shopping.total!r}; add the two totals and wrap the sum "
        "in round(..., 2)"
    )


def test_change():
    assert shopping.change == 9.90, (
        f"change is {shopping.change!r}; it should be paid - total, "
        "rounded to 2 decimal places"
    )


def test_full_boxes_of_six():
    assert shopping.boxes == 6, (
        f"boxes is {shopping.boxes!r}; 40 eggs fill 6 full boxes of 6: "
        "use eggs // 6"
    )
    assert isinstance(shopping.boxes, int), (
        "boxes must be a whole number (int): use // rather than /"
    )


def test_loose_eggs():
    assert shopping.loose_eggs == 4, (
        f"loose_eggs is {shopping.loose_eggs!r}; the eggs left over after "
        "the full boxes are eggs % 6"
    )


def test_prices_were_not_changed():
    assert (shopping.apple_price, shopping.apple_count) == (0.45, 12), (
        "leave apple_price and apple_count as the starter set them"
    )
    assert (shopping.bread_price, shopping.bread_count, shopping.eggs) == (2.35, 2, 40), (
        "leave bread_price, bread_count and eggs as the starter set them"
    )
