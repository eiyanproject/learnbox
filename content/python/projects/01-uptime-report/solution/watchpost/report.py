"""The report the program prints."""
from watchpost.stats import group_by_service
from watchpost.summary import Summary

HEADER = "service       uptime  outage  now"


def format_row(summary):
    """Return one line of the report, lined up under HEADER.

    In this order, with nothing else between them:
      the name            left-aligned, 12 characters wide
      the uptime          one decimal place, right-aligned, 7 wide, then "%"
      the longest outage  right-aligned, 8 wide
      two spaces, then the last status

    "shop", 99.5, 2 and "up" give
    "shop           99.5%       2  up"
    When the uptime is None, put "-" right-aligned 8 wide in place of the
    number and its "%".

    Practises: Beginner 4, Strings (f-string formats).
    """
    if summary.uptime is None:
        uptime = f"{'-':>8}"
    else:
        uptime = f"{summary.uptime:>7.1f}%"
    return f"{summary.name:<12}{uptime}{summary.longest_outage:>8}  {summary.last_status}"


def build_report(services, results):
    """The whole report: a header, a row per service, and what needs a look."""
    groups = group_by_service(results)
    summaries = [Summary(s["name"], groups.get(s["name"], [])) for s in services]

    lines = [HEADER]
    lines += [format_row(s) for s in summaries]
    worrying = [s.name for s in summaries if s.needs_attention()]
    if worrying:
        lines += ["", "needs attention: " + ", ".join(worrying)]
    return "\n".join(lines)
