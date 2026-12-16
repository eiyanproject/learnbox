# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

from dataclasses import dataclass, field
from enum import Enum


class Light(Enum):
    RED = 1
    AMBER = 2
    GREEN = 3


# Drill 1: Define a dataclass `Point` with two fields, `x` and `y`, both `int`. Example: `Point(1, 2) == Point(1, 2)` is `True` and `repr(Point(1, 2))` is `"Point(x=1, y=2)"`.
# Uses: `@dataclass`
@dataclass
class Point:
    x: int
    y: int


# Drill 2: Define a dataclass `Basket` with an `owner: str` and an `items: list` that starts empty and is not shared between baskets. Example: adding to `Basket("Ana").items` leaves `Basket("Bo").items` empty.
# Uses: `field(default_factory=list)`
@dataclass
class Basket:
    owner: str
    # A plain [] default would be one list shared by every Basket.
    items: list = field(default_factory=list)


# Drill 3: Define a dataclass `Span` with `low` and `high`, that raises `ValueError` when `low` is greater than `high`. Example: `Span(1, 5)` works; `Span(5, 1)` raises `ValueError`.
# Uses: `__post_init__`
@dataclass
class Span:
    low: int
    high: int

    def __post_init__(self):
        # Runs right after the generated __init__ has set the fields.
        if self.low > self.high:
            raise ValueError(f"low {self.low} is above high {self.high}")


# Drill 4: Return the light that follows `light` in the `Light` enum at the top of the file: RED, then GREEN, then AMBER, then RED again. Example: `next_light(Light.GREEN)` returns `Light.AMBER`.
# Uses: enum members, `is` or `==`
def next_light(light):
    if light is Light.RED:
        return Light.GREEN
    if light is Light.GREEN:
        return Light.AMBER
    return Light.RED
