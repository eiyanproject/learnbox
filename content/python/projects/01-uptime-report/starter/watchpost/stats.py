"""Numbers worked out from check results.

A result is a dictionary such as
{"when": "2026-12-20 09:00", "service": "shop", "status": "up", "ms": 42}
"""


def group_by_service(results):
    """Return a dictionary from each service name to the list of its results.

    Each list keeps the order the results came in. No results gives {}.

    Practises: Beginner 8, Dictionaries and sets, and Beginner 6, Loops.
    """
    raise NotImplementedError("group_by_service() in watchpost/stats.py")


def uptime_percent(results):
    """Return the share of results whose status is "up", from 0 to 100.

    Three up out of four gives 75.0. Do not round. With no results there is
    no answer, so return None.

    Practises: Beginner 9, Comprehensions, and Beginner 5, Making decisions.
    """
    raise NotImplementedError("uptime_percent() in watchpost/stats.py")


def longest_outage(results):
    """Return the largest number of "down" results in a row.

    up, down, down, up, down gives 2. No "down" at all gives 0.

    Practises: Beginner 6, Loops, and Beginner 5, Making decisions.
    """
    raise NotImplementedError("longest_outage() in watchpost/stats.py")
