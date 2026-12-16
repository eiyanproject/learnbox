from dataclasses import dataclass, field
from enum import Enum


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass(order=True)
class Task:
    # order=True compares the compared fields as a tuple, in declaration
    # order. sort_key is the only one compared, so it alone decides sorting.
    sort_key: tuple = field(init=False, repr=False)
    title: str = field(compare=False)
    priority: Priority = field(default=Priority.MEDIUM, compare=False)
    tags: list[str] = field(default_factory=list, compare=False)  # a new list per task
    done: bool = field(default=False, compare=False)

    def __post_init__(self):
        # Enum members cannot be compared with <, but their values can.
        # Negating the value puts HIGH (3) first; the title breaks ties.
        self.sort_key = (-self.priority.value, self.title)


@dataclass(frozen=True)
class Money:
    amount: int
    currency: str

    def __post_init__(self):
        # Checking here means no Money with a bad amount can ever exist.
        if self.amount < 0:
            raise ValueError(f"amount cannot be negative, got {self.amount}")

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"cannot add {self.currency} and {other.currency}")
        # Frozen, so build a new object instead of changing self.
        return Money(self.amount + other.amount, self.currency)
