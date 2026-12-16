from typing import Generic, Iterable, Protocol, Sequence, TypedDict, TypeVar, runtime_checkable

# One placeholder type, shared by first() and Stack.
T = TypeVar("T")


def first(items: Sequence[T]) -> T | None:
    # Sequence, not list: strings and tuples work too. T | None: may be empty.
    return items[0] if items else None


# Generic[T] lets callers write Stack[int], and the checker tracks T.
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T | None:
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        return len(self._items)


# Any class with area() matches, without inheriting from SupportsArea.
# runtime_checkable makes isinstance() check for the method.
@runtime_checkable
class SupportsArea(Protocol):
    def area(self) -> float: ...


def total_area(shapes: Iterable[SupportsArea]) -> float:
    return sum(s.area() for s in shapes)  # sum of nothing is 0


class Config(TypedDict):
    host: str
    port: int
    debug: bool


def parse_config(raw: dict[str, str]) -> Config:
    return Config(
        host=raw["host"],
        port=int(raw["port"]),
        # A missing key reads as "", which is not in the tuple: False.
        debug=raw.get("debug", "").lower() in ("1", "true", "yes"),
    )
