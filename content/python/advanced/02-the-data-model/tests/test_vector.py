import math

import pytest

from vector import Vector


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_repr_and_floats():
    got = repr(Vector([1, 2, 3]))
    assert got == "Vector([1.0, 2.0, 3.0])", f"repr(Vector([1, 2, 3])) is {got!r}; store floats and define __repr__"


def test_container_protocol():
    v = Vector([3, 4, 5])
    assert len(v) == 3, f"len(Vector([3, 4, 5])) is {len(v)!r}; define __len__"
    assert list(v) == [3.0, 4.0, 5.0], f"list(v) is {list(v)!r}; define __iter__"
    assert 4 in v and 9 not in v, "`4 in v` should be True and `9 in v` False"
    assert v[0] == 3.0 and v[-1] == 5.0, f"v[0], v[-1] are {v[0]!r}, {v[-1]!r}; define __getitem__"


def test_slicing_returns_vector():
    s = Vector([1, 2, 3, 4])[1:3]
    assert isinstance(s, Vector), f"a slice of a Vector is a {type(s).__name__}; wrap it in Vector(...)"
    assert s == Vector([2, 3]), f"Vector([1, 2, 3, 4])[1:3] is {s!r}, expected Vector([2.0, 3.0])"


def test_add_sub():
    got = Vector([1, 2]) + Vector([10, 20])
    assert got == Vector([11, 22]), f"Vector([1, 2]) + Vector([10, 20]) is {got!r}"
    got = Vector([5, 5]) - Vector([1, 2])
    assert got == Vector([4, 3]), f"Vector([5, 5]) - Vector([1, 2]) is {got!r}"


def test_length_mismatch():
    expect_raise(ValueError, lambda: Vector([1]) + Vector([1, 2]), "adding vectors of different lengths")


def test_add_wrong_type_is_type_error():
    expect_raise(TypeError, lambda: Vector([1]) + 1, "Vector + int: return NotImplemented from __add__")
    expect_raise(TypeError, lambda: Vector([1]) + [1], "Vector + list: return NotImplemented from __add__")


def test_scalar_multiplication_both_sides():
    assert Vector([1, 2]) * 3 == Vector([3, 6]), "Vector([1, 2]) * 3 should be Vector([3, 6]): define __mul__"
    assert 3 * Vector([1, 2]) == Vector([3, 6]), "3 * Vector([1, 2]) should be Vector([3, 6]): define __rmul__"
    assert -Vector([1, -2]) == Vector([-1, 2]), "-Vector([1, -2]) should be Vector([-1, 2]): define __neg__"


def test_abs_and_bool():
    assert abs(Vector([3, 4])) == 5, f"abs(Vector([3, 4])) is {abs(Vector([3, 4]))!r}, expected 5"
    assert bool(Vector([0, 0])) is False, "bool(Vector([0, 0])) should be False: define __bool__"
    assert bool(Vector([0, 0.1])) is True, "bool(Vector([0, 0.1])) should be True"
    assert bool(Vector([])) is False, "bool(Vector([])) should be False"


def test_hash_and_equality():
    assert Vector([1, 2]) == Vector([1.0, 2.0]), "Vector([1, 2]) should equal Vector([1.0, 2.0])"
    assert Vector([1, 2]) != (1.0, 2.0), "a Vector should never equal a tuple: check isinstance in __eq__"
    got = len({Vector([1, 2]), Vector([1, 2]), Vector([2, 1])})
    assert got == 2, f"a set of two equal vectors and one other has {got} items, expected 2: define __hash__"


def test_ordering_by_magnitude():
    small, big = Vector([1, 1]), Vector([3, 4])
    assert small < big and big > small, "vectors should compare by abs(): define __lt__"
    assert small <= Vector([1, 1]) and big >= small, "<= and >= should work: use @functools.total_ordering"
    assert sorted([big, small]) == [small, big], "sorted() should order vectors from shortest to longest"


def test_immutable_storage():
    v = Vector([1, 2])

    def assign():
        v[0] = 5

    expect_raise(TypeError, assign, "v[0] = 5 should fail: store the numbers in a tuple")
    assert math.isclose(abs(v), math.sqrt(5)), f"abs(Vector([1, 2])) is {abs(v)!r}, expected sqrt(5)"
