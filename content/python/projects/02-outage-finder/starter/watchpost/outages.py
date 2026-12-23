"""Finding outages in a stream of results."""
from watchpost.models import Outage, Status


def find_outages(results):
    """Yield an Outage for each run of DOWN results of one service.

    results is in time order, with the services mixed together, so several
    outages can be going on at once. For each one:

      start   when its first DOWN result was
      checks  how many DOWN results it had
      end     when the service's next UP result was

    Yield an outage as soon as it ends. After the last result, yield the ones
    still going on, with end None, in the order they started.

    Practises: Intermediate 4, Iterators and generators, and Intermediate 6,
    Dataclasses and enums.
    """
    raise NotImplementedError("find_outages() in watchpost/outages.py")
