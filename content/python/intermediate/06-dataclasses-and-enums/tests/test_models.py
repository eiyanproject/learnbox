import dataclasses

import pytest

from models import Money, Priority, Task


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_priority_enum():
    got = [p.name for p in Priority]
    assert got == ["LOW", "MEDIUM", "HIGH"], f"Priority's members are {got!r}; make it an Enum with LOW, MEDIUM, HIGH"
    assert Priority(3) is Priority.HIGH, "Priority(3) should be Priority.HIGH: give HIGH the value 3"
    assert Priority.LOW.value == 1, f"Priority.LOW.value is {Priority.LOW.value!r}, expected 1"


def test_task_is_a_dataclass_with_defaults():
    assert dataclasses.is_dataclass(Task), "Task should be a dataclass: put @dataclass(order=True) on it"
    t = Task("write tests")
    assert t.priority is Priority.MEDIUM, f"a new Task's priority is {t.priority!r}, expected Priority.MEDIUM"
    assert t.tags == [], f"a new Task's tags are {t.tags!r}, expected []"
    assert t.done is False, f"a new Task's done is {t.done!r}, expected False"


def test_task_tags_not_shared():
    a, b = Task("a"), Task("b")
    a.tags.append("x")
    assert b.tags == [], (
        f"adding a tag to one task gave another tags {b.tags!r}: use field(default_factory=list)"
    )


def test_task_repr_hides_sort_key():
    r = repr(Task("x", Priority.HIGH))
    assert "sort_key" not in r, f"repr(task) is {r!r}; hide sort_key with field(repr=False)"
    assert "title='x'" in r, f"repr(task) is {r!r}; it should show title='x'"


def test_sort_key_is_not_an_init_argument():
    expect_raise(
        TypeError,
        lambda: Task(sort_key=(0, ""), title="x"),
        "Task(sort_key=...) should be refused: mark sort_key with field(init=False)",
    )


def test_tasks_sort_by_priority_then_title():
    tasks = [
        Task("b-low", Priority.LOW),
        Task("z-high", Priority.HIGH),
        Task("a-high", Priority.HIGH, tags=["urgent"]),
        Task("m-medium"),
    ]
    got = [t.title for t in sorted(tasks)]
    assert got == ["a-high", "z-high", "m-medium", "b-low"], (
        f"sorted tasks came out as {got!r}; expected highest priority first, then by title. "
        "Set sort_key = (-priority.value, title) and compare only sort_key"
    )


def test_money_is_frozen_and_hashable():
    m = Money(500, "IDR")

    def assign():
        m.amount = 1

    expect_raise(dataclasses.FrozenInstanceError, assign, "Money should be frozen: @dataclass(frozen=True)")
    assert {m, Money(500, "IDR")} == {m}, "two equal Money values should be one item in a set"


def test_money_rejects_negative():
    expect_raise(ValueError, lambda: Money(-1, "USD"), "Money(-1, 'USD'): check the amount in __post_init__")


def test_money_addition():
    got = Money(150, "USD") + Money(250, "USD")
    assert got == Money(400, "USD"), f"Money(150, 'USD') + Money(250, 'USD') is {got!r}, expected Money(400, 'USD')"
    expect_raise(
        ValueError,
        lambda: Money(1, "USD") + Money(1, "EUR"),
        "adding USD to EUR should be refused in __add__",
    )
