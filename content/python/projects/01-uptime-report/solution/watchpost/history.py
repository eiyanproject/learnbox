"""Saved check results: one line per check in a CSV file.

A line looks like this:   2026-12-20 09:00,shop,up,42
which is the time, the service, its status, and the milliseconds it took.
"""


def parse_result(line):
    """Turn one line into a dictionary. Raise ValueError for a bad line."""
    parts = line.strip().split(",")
    if len(parts) != 4:
        raise ValueError(f"expected 4 values, got {len(parts)}: {line!r}")
    when, service, status, ms = parts
    if status not in ("up", "down"):
        raise ValueError(f"unknown status {status!r}")
    return {"when": when, "service": service, "status": status, "ms": int(ms)}


def load_history(path):
    """Read the whole history file and return a list of result dictionaries.

    Use parse_result for each line. A line it rejects with ValueError (a
    half-written one, say) is skipped, and the rest are still read.
    A file that does not exist yet gives an empty list.

    Practises: Beginner 11, Files and data, and Beginner 10, Errors and
    exceptions.
    """
    results = []
    try:
        with open(path) as f:
            for line in f:
                try:
                    results.append(parse_result(line))
                except ValueError:
                    continue  # one bad line must not lose the others
    except FileNotFoundError:
        return []  # nothing has been checked yet
    return results


def save_result(path, result):
    """Add one result to the end of the history file."""
    with open(path, "a") as f:
        f.write(f"{result['when']},{result['service']},{result['status']},{result['ms']}\n")
