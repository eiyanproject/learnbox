"""Runs checks: one with a time limit, or many at the same time."""
import asyncio
import time
from collections.abc import Sequence

from watchpost.checks import Check
from watchpost.errors import CheckFailed, check_errors
from watchpost.models import CheckResult, Status


async def run_check(check: Check, timeout: float) -> CheckResult:
    """Run one check for at most `timeout` seconds, and describe how it went.

    When check.run() returns, the result has the check's name, Status.UP and
    the returned text as its detail. When it fails or takes too long, the
    result has Status.DOWN and the reason from CheckFailed as its detail.

    Use check_errors to get a CheckFailed out of every failure. In both
    cases ms is the time taken in whole milliseconds.

    Practises: Advanced 8, asyncio (timeouts), and Advanced 9, Exceptions in
    depth.
    """
    raise NotImplementedError("run_check() in watchpost/runner.py")


async def check_all(checks: Sequence[Check], timeout: float, limit: int) -> list[CheckResult]:
    """Run every check with run_check, at the same time.

    At most `limit` of them run at any moment. Return the results in the
    order of `checks`, whichever finishes first.

    Practises: Advanced 8, asyncio (gather and Semaphore).
    """
    raise NotImplementedError("check_all() in watchpost/runner.py")
