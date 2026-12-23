"""Watchpost, stage 3: check every service at the same time, and keep going.

    python main.py          three rounds of checks on the demo services
    python main.py 10       ten rounds
"""
import asyncio
import sys
import time

from watchpost.alerts import Alert, ConsoleNotifier, FileNotifier, notify_all
from watchpost.demo import start_demo
from watchpost.models import Status
from watchpost.runner import check_all
from watchpost.state import LatestResults
from watchpost.window import RollingWindow


async def watch(checks, notifiers, rounds, every=0.5, timeout=0.5):
    """Check everything `rounds` times, and send an alert on each change."""
    latest = LatestResults()
    windows = {check.name: RollingWindow(5) for check in checks}
    for number in range(1, rounds + 1):
        start = time.perf_counter()
        results = await check_all(checks, timeout=timeout, limit=10)
        took = time.perf_counter() - start
        print(f"round {number}: {len(results)} checks in {took:.2f}s")
        for result in results:
            window = windows[result.service]
            window.add(result)
            print(f"  {result.service:<9}{result.status.value:<6}{window.uptime():>4.0f}%  {result.detail}")
            if latest.record(result):
                await send(notifiers, Alert(result.service, result.status, result.detail))
        if number < rounds:
            await asyncio.sleep(every)
    return latest


async def send(notifiers, alert):
    try:
        await notify_all(notifiers, alert)
    except* OSError as group:
        # One broken way of sending alerts must not stop the watching.
        for error in group.exceptions:
            print(f"  could not send an alert: {error}")


async def run(rounds):
    checks = await start_demo()
    latest = await watch(checks, [ConsoleNotifier(), FileNotifier("data/alerts.log")], rounds)
    down = [r.service for r in latest.snapshot() if r.status is Status.DOWN]
    print("down at the end:", ", ".join(down) or "nothing")


def main(args):
    if len(args) > 1 or (args and not args[0].isdigit()):
        print("usage: python main.py [rounds]")
        return 2
    try:
        asyncio.run(run(int(args[0]) if args else 3))
    except NotImplementedError as gap:
        print(f"Still to write: {gap}")
        return 1
    except KeyboardInterrupt:
        print("stopped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
