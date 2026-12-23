"""Watchpost, stage 2: find the outages in a large log.

    python main.py          read data/watch.log, write and show the report
    python main.py check    check the demo services and add to the log
"""
import sys
from pathlib import Path

from watchpost.checker import check_service
from watchpost.demo import start_demo
from watchpost.logs import from_log, save_result
from watchpost.make_log import make_log
from watchpost.outages import find_outages
from watchpost.report import build_report
from watchpost.stats import count_statuses
from watchpost.tools import atomic_write

LOG = Path("data/watch.log")
REPORT = Path("data/report.txt")


def report(log_path, report_path):
    # The log is read twice, a line at a time, so its size does not matter.
    counts = count_statuses(from_log(log_path))
    outages = find_outages(from_log(log_path))
    text = build_report(counts, outages)
    with atomic_write(report_path) as f:
        f.write(text + "\n")
    print(text)


def check(log_path):
    for name, port in start_demo():
        result = check_service(name, port)
        save_result(log_path, result)
        print(f"checked {name}: {result.status.value}")


def main(args):
    if args not in ([], ["check"]):
        print("usage: python main.py [check]")
        return 2
    if not LOG.exists():
        print("making a sample log, data/watch.log ...")
        make_log(LOG)
    try:
        if args:
            check(LOG)
            print()
        report(LOG, REPORT)
    except NotImplementedError as gap:
        print(f"Still to write: {gap}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
