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
    open_outages = {}  # service name -> its Outage, while it lasts
    for result in results:
        outage = open_outages.get(result.service)
        if result.status is Status.DOWN:
            if outage is None:
                open_outages[result.service] = Outage(result.service, result.when)
            else:
                outage.checks += 1
        elif outage is not None:
            del open_outages[result.service]
            outage.end = result.when
            yield outage
    # A dict keeps insertion order, so these come out in starting order.
    yield from open_outages.values()
