"""Watchpost, stage 1: which services are up, and how reliable are they?

    python main.py          report on the saved results in data/history.csv
    python main.py check    start demo services, check them, then report
"""
import sys

from watchpost.checker import check_service
from watchpost.demo import start_demo
from watchpost.history import load_history, save_result
from watchpost.report import build_report
from watchpost.services import read_services

SERVICES = "data/services.txt"
DEMO_SERVICES = "data/demo_services.txt"
HISTORY = "data/history.csv"


def report(services_path, history_path):
    services = read_services(services_path)
    results = load_history(history_path)
    print(build_report(services, results))


def check(services_path, history_path):
    for service in read_services(services_path):
        result = check_service(service)
        save_result(history_path, result)
        print(f"checked {result['service']}: {result['status']}")


def main(args):
    try:
        if args == ["check"]:
            start_demo(DEMO_SERVICES)
            check(DEMO_SERVICES, HISTORY)
            print()
        elif args:
            print("usage: python main.py [check]")
            return 2
        report(SERVICES, HISTORY)
    except NotImplementedError as gap:
        print(f"Still to write: {gap}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
