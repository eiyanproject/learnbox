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
    start = time.perf_counter()
    try:
        # The timeout is inside: its TimeoutError appears as its block ends.
        with check_errors(check.name):
            async with asyncio.timeout(timeout):
                detail = await check.run()
        status = Status.UP
    except CheckFailed as e:
        status, detail = Status.DOWN, e.reason
    ms = round((time.perf_counter() - start) * 1000)
    return CheckResult(check.name, status, detail, ms)


async def check_all(checks: Sequence[Check], timeout: float, limit: int) -> list[CheckResult]:
    """Run every check with run_check, at the same time.

    At most `limit` of them run at any moment. Return the results in the
    order of `checks`, whichever finishes first.

    Practises: Advanced 8, asyncio (gather and Semaphore).
    """
    slots = asyncio.Semaphore(limit)

    async def one(check):
        # Wait for a slot out here, so the wait does not use up the timeout.
        async with slots:
            return await run_check(check, timeout)

    return await asyncio.gather(*(one(check) for check in checks))
