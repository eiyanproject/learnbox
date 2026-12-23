"""Runs the checks. Finished code, from stage 3, with logging added."""
import asyncio
import logging
import time

from watchpost.logs import current_service
from watchpost.models import CheckResult, Status

log = logging.getLogger("watchpost.runner")


async def run_check(check, timeout: float) -> CheckResult:
    # Every log line from here on, in this task, carries the service's name.
    current_service.set(check.name)
    start = time.perf_counter()
    status = Status.DOWN
    try:
        async with asyncio.timeout(timeout):
            detail = await check.run()
        status = Status.UP
    except TimeoutError:
        detail = "timed out"
    except OSError:
        detail = "cannot connect"
    except ValueError as e:
        detail = str(e)
    except Exception:  # a bug in a plugin counts as down, and is logged
        detail = "the check itself failed"
        log.exception("check failed")
    ms = round((time.perf_counter() - start) * 1000)
    log.info("%s in %d ms: %s", status.value, ms, detail)
    return CheckResult(check.name, status, detail, ms)


async def check_all(checks, timeout: float, limit: int) -> list[CheckResult]:
    slots = asyncio.Semaphore(limit)

    async def one(check):
        async with slots:
            return await run_check(check, timeout)

    # gather gives each check its own task, so its own current_service.
    return await asyncio.gather(*(one(check) for check in checks))
