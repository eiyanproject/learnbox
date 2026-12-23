"""The latest result of every service, safe to use from several threads."""
import threading

from watchpost.models import CheckResult, Status


class LatestResults:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._latest: dict[str, CheckResult] = {}  # service name -> result

    def record(self, result: CheckResult) -> bool:
        """Store the result, and say whether the service's status changed.

        Return True when the status differs from the last one stored for the
        same service. For a service seen for the first time, return True
        only when it is DOWN: being up is no news.

        Another thread may call this at the same moment. Hold self._lock from
        the first look at self._latest until the new result is stored.

        Practises: Advanced 7, Threads and futures.
        """
        raise NotImplementedError("LatestResults.record() in watchpost/state.py")

    def snapshot(self) -> list[CheckResult]:
        """A copy of the latest results, sorted by service name."""
        with self._lock:
            return sorted(self._latest.values(), key=lambda r: r.service)
