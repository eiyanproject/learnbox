"""The values the rest of the program passes around."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Status(Enum):
    UP = "up"
    DOWN = "down"


@dataclass(frozen=True)
class CheckResult:
    when: datetime
    service: str
    status: Status
    ms: int | None = None  # how long the check took; None when it failed


@dataclass
class Outage:
    service: str
    start: datetime
    end: datetime | None = None  # None while it is still going on
    checks: int = 1  # how many checks failed during it

    def minutes(self):
        """How long it lasted, or None while it is still going on."""
        if self.end is None:
            return None
        return round((self.end - self.start).total_seconds() / 60)
