# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

from typing import Protocol, runtime_checkable


# Drill 1: Return the longest string in `words`, or `None` when it is empty, with type hints on the parameter and the return. Example: `longest(["a", "abc"])` returns `"abc"`.
# Uses: `list[str]`, `str | None`
def longest(words: list[str]) -> str | None:
    if not words:
        return None
    return max(words, key=len)


# Drill 2: Write a generic function `last` that returns the last item of a list, typed so the result has the list's item type. Example: `last([1, 2, 3])` returns `3`.
# Uses: `def last[T](items: list[T]) -> T`
def last[T](items: list[T]) -> T:
    # T is whatever item type the caller's list holds.
    return items[-1]


# Drill 3: Define a runtime-checkable protocol `Greets` for any object with a `greet()` method returning `str`. Example: `isinstance(obj, Greets)` is `True` for any object with `greet`, whatever its class.
# Uses: `Protocol`, `@runtime_checkable`
@runtime_checkable
class Greets(Protocol):
    def greet(self) -> str: ...
