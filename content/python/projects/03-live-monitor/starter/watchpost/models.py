"""The values the rest of the program passes around."""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    UP = "up"
    DOWN = "down"


@dataclass(frozen=True)
class CheckResult:
    service: str
    status: Status
    detail: str = ""  # what the check found, or why it failed
    ms: int = 0
