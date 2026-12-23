"""The report. Finished code: read, do not edit."""
from watchpost.stats import uptime_percent


def build_report(counts, outages, longest=5):
    """Uptime per service, then the longest outages and the open ones."""
    lines = ["service      checks   uptime"]
    for name, counter in sorted(counts.items()):
        lines.append(f"{name:<12}{counter.total():>7}{uptime_percent(counter):>8.2f}%")

    ended, still_open = [], []
    for outage in outages:
        (still_open if outage.end is None else ended).append(outage)

    lines += ["", f"{len(ended)} outages ended. The longest:"]
    for o in sorted(ended, key=lambda o: o.minutes(), reverse=True)[:longest]:
        lines.append(f"  {o.service:<10}{o.start:%Y-%m-%d %H:%M}{o.minutes():>5} min")
    for o in still_open:
        lines.append(f"STILL DOWN: {o.service} since {o.start:%Y-%m-%d %H:%M}, {o.checks} checks")
    return "\n".join(lines)
