"""Reading and writing the log.

A good line looks like one of these:

    2026-12-20T09:00:00 [shop] up 42ms
    2026-12-20T09:01:00 [shop] down -
"""
import re
from datetime import datetime

from watchpost.models import CheckResult, Status


def parse_line(line):
    """Split one log line into its parts, using a regular expression.

    "2026-12-20T09:00:00 [shop] up 42ms" gives
    {"when": "2026-12-20T09:00:00", "service": "shop",
     "status": "up", "ms": "42"}

    Every value is still text. For a "-" in place of the time taken, "ms" is
    None. A service name is letters, digits, "-" and "."; a status is one
    word. Return None when the whole line does not have this shape. A newline
    at the end is allowed.

    Practises: Intermediate 9, Regular expressions (named groups).
    """
    match = re.fullmatch(
        r"(?P<when>\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d) "
        r"\[(?P<service>[A-Za-z0-9.-]+)\] "
        r"(?P<status>\w+) "
        r"(?:(?P<ms>\d+)ms|-)",  # a group that took no part is None
        line.rstrip("\n"),
    )
    return match.groupdict() if match else None


def to_result(fields):
    """Turn a dictionary from parse_line into a CheckResult.

    "when" becomes a datetime (datetime.fromisoformat reads this format),
    "status" a Status, and "ms" an int, or None if it is None. A status that
    Status does not have, or a date that does not exist, raises ValueError.

    Practises: Intermediate 6, Dataclasses and enums.
    """
    return CheckResult(
        when=datetime.fromisoformat(fields["when"]),
        service=fields["service"],
        status=Status(fields["status"]),  # ValueError if there is no such one
        ms=None if fields["ms"] is None else int(fields["ms"]),
    )


def read_results(lines):
    """Yield a CheckResult for each good line, one at a time.

    lines is anything you can loop over, and it may never end: take a line,
    yield its result, and only then take the next. Skip a line when
    parse_line returns None or to_result raises ValueError.

    Practises: Intermediate 4, Iterators and generators.
    """
    for line in lines:
        fields = parse_line(line)
        if fields is None:
            continue
        try:
            result = to_result(fields)
        except ValueError:
            continue
        yield result  # outside the try: the caller's errors are not ours


def from_log(path):
    """Yield the results in a log file, keeping it open only while reading."""
    with open(path) as f:
        yield from read_results(f)


def save_result(path, result):
    """Add one result to the end of the log."""
    ms = "-" if result.ms is None else f"{result.ms}ms"
    with open(path, "a") as f:
        f.write(f"{result.when.isoformat()} [{result.service}] {result.status.value} {ms}\n")
