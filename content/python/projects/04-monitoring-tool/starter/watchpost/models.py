"""The values the rest of the program passes around."""
from dataclasses import dataclass
from enum import Enum


class Status(Enum):
    UP = "up"
    DOWN = "down"


@dataclass(frozen=True)
class Service:
    name: str
    kind: str  # which plugin checks it: "http", "tcp", ...
    host: str
    port: int | None
    path: str


@dataclass(frozen=True)
class CheckResult:
    service: str
    status: Status
    detail: str = ""
    ms: int = 0
