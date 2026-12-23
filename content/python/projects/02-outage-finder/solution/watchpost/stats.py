"""Counts worked out from check results."""
from collections import Counter, defaultdict

from watchpost.models import Status


def count_statuses(results):
    """Count each service's results by status, in one pass.

    Return a dictionary from service name to a Counter of Status values:
    {"shop": Counter({Status.UP: 3, Status.DOWN: 1})}

    results may be a generator, so you can go through it only once.

    Practises: Intermediate 5, The collections toolbox.
    """
    counts = defaultdict(Counter)  # a new service starts with an empty Counter
    for result in results:
        counts[result.service][result.status] += 1
    return counts


def uptime_percent(counter):
    """The share of UP in one of count_statuses' Counters, from 0 to 100."""
    return counter[Status.UP] / counter.total() * 100
