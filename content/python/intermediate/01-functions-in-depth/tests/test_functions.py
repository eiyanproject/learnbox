import pytest

from functions import apply_all, describe, make_tag, sort_people, total


def test_total():
    assert total() == 0, f"total() returned {total()!r}; with no numbers it should be start, 0"
    assert total(1, 2, 3) == 6, f"total(1, 2, 3) returned {total(1, 2, 3)!r}, expected 6"
    got = total(1, 2, start=10)
    assert got == 13, f"total(1, 2, start=10) returned {got!r}, expected 13: add start to the sum"


def test_total_unpacking():
    nums = [4, 5, 6]
    got = total(*nums)
    assert got == 15, f"total(*[4, 5, 6]) returned {got!r}, expected 15"


def test_describe_plain():
    got = describe("cat")
    assert got == "cat", f"describe('cat') returned {got!r}; with no attributes return the name alone"


def test_describe_sorted_attributes():
    got = describe("cat", color="grey", age=3)
    assert got == "cat (age=3, color=grey)", (
        f"describe('cat', color='grey', age=3) returned {got!r}; "
        "expected 'cat (age=3, color=grey)', with the keys sorted"
    )


def test_make_tag():
    got = make_tag("p", "hi")
    assert got == "<p>hi</p>", f"make_tag('p', 'hi') returned {got!r}, expected '<p>hi</p>'"
    got = make_tag("p", "hi", cls="note")
    assert got == '<p class="note">hi</p>', (
        f"make_tag('p', 'hi', cls='note') returned {got!r}; expected '<p class=\"note\">hi</p>'"
    )
    got = make_tag("span", "x", id="a", cls="b")
    assert got == '<span class="b" id="a">x</span>', (
        f"make_tag('span', 'x', id='a', cls='b') returned {got!r}; class must come before id"
    )


def test_make_tag_keyword_only():
    try:
        make_tag("p", "hi", "note")
    except TypeError:
        return
    pytest.fail(
        "make_tag('p', 'hi', 'note') was accepted; cls must be keyword-only: "
        "put a bare * before cls in the parameter list"
    )


def test_apply_all():
    got = apply_all([str.upper, len, lambda s: s[::-1]], "abc")
    assert got == ["ABC", 3, "cba"], f"apply_all([str.upper, len, reverse], 'abc') returned {got!r}"
    assert apply_all([], 1) == [], "apply_all([], 1) should return an empty list"


def test_sort_people():
    people = [("dewi", 30), ("ana", 41), ("budi", 30), ("citra", 25)]
    got = sort_people(people)
    assert got == [("ana", 41), ("budi", 30), ("dewi", 30), ("citra", 25)], (
        f"sort_people returned {got!r}; expected oldest first, same ages in name order"
    )
    assert people[0] == ("dewi", 30), "sort_people changed the input list: use sorted(), not .sort()"
