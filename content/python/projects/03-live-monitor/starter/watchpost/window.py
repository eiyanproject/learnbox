"""The last few results of one service."""
from collections import deque
from collections.abc import Iterator

from watchpost.models import CheckResult, Status


class RollingWindow:
    """Keeps the newest `size` results; adding one more drops the oldest.

    It should feel like a sequence:

        len(window)              how many results it holds
        for result in window     from oldest to newest
        window[0], window[-1]    the oldest, the newest

    Practises: Advanced 2, The data model.
    """

    def __init__(self, size: int):
        self._results: deque[CheckResult] = deque(maxlen=size)

    def add(self, result: CheckResult) -> None:
        self._results.append(result)

    def __len__(self) -> int:
        raise NotImplementedError("RollingWindow.__len__() in watchpost/window.py")

    def __iter__(self) -> Iterator[CheckResult]:
        raise NotImplementedError("RollingWindow.__iter__() in watchpost/window.py")

    def __getitem__(self, index: int) -> CheckResult:
        raise NotImplementedError("RollingWindow.__getitem__() in watchpost/window.py")

    def uptime(self) -> float:
        """The share of UP in the window, from 0 to 100."""
        if not self:  # an object whose len() is 0 counts as false
            return 0.0
        return sum(r.status is Status.UP for r in self) / len(self) * 100
