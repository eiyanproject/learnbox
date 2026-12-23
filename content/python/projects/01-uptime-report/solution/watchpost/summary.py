"""One service's results, boiled down to what the report shows."""
from watchpost.stats import longest_outage, uptime_percent


class Summary:
    def __init__(self, name, results):
        """Work out and store the attributes the rest of the class uses.

        name            the service's name
        checks          how many results there are
        uptime          what uptime_percent gives for the results
        longest_outage  what longest_outage gives for the results
        last_status     the status of the last result, or "unknown" when
                        there are no results

        Practises: Beginner 12, Classes, and Beginner 7, Lists and tuples.
        """
        self.name = name
        self.checks = len(results)
        # Reuse the functions rather than repeat their work here.
        self.uptime = uptime_percent(results)
        self.longest_outage = longest_outage(results)
        self.last_status = results[-1]["status"] if results else "unknown"

    def needs_attention(self):
        """True for a service that is down now, or was down too often."""
        if self.last_status == "down":
            return True
        return self.uptime is not None and self.uptime < 95

    def __repr__(self):
        return f"Summary({self.name!r}, checks={self.checks}, uptime={self.uptime})"
