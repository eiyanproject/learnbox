"""The latest result of every service. Finished code, from stage 3."""
import threading

from watchpost.models import CheckResult


class LatestResults:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._latest: dict[str, CheckResult] = {}

    def record(self, result: CheckResult) -> None:
        with self._lock:
            self._latest[result.service] = result

    def snapshot(self) -> list[CheckResult]:
        with self._lock:
            return sorted(self._latest.values(), key=lambda r: r.service)
