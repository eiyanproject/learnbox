"""Telling somebody that a service changed."""
import asyncio
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from watchpost.models import Status


@dataclass(frozen=True)
class Alert:
    service: str
    status: Status
    detail: str = ""

    def __str__(self) -> str:
        return f"{self.service} is {self.status.value} ({self.detail})"


class Notifier(Protocol):
    def send(self, alert: Alert) -> None:
        """Send one alert. May take a while; raises OSError if it cannot."""
        ...


class ConsoleNotifier:
    def send(self, alert: Alert) -> None:
        print(f"  ALERT {alert}")


class FileNotifier:
    def __init__(self, path: str):
        self.path = path

    def send(self, alert: Alert) -> None:
        with open(self.path, "a") as f:
            f.write(f"{alert}\n")


async def notify_all(notifiers: Sequence[Notifier], alert: Alert) -> None:
    """Send the alert with every notifier, all at the same time.

    send() is an ordinary function that may block, so call each one in a
    thread and keep the event loop free.

    Every notifier gets its turn, even when another one fails. When all have
    finished and some raised, raise an ExceptionGroup with the message
    "alerts failed" holding their exceptions, in the order of `notifiers`.

    Practises: Advanced 9, Exceptions in depth (groups), and Advanced 8,
    asyncio (to_thread).
    """
    outcomes = await asyncio.gather(
        *(asyncio.to_thread(n.send, alert) for n in notifiers),
        return_exceptions=True,  # a failure must not hide the other outcomes
    )
    errors = [o for o in outcomes if isinstance(o, Exception)]
    if errors:
        raise ExceptionGroup("alerts failed", errors)
