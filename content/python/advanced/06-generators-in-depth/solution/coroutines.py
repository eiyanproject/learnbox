import functools


def primed(genfunc):
    @functools.wraps(genfunc)
    def start(*args, **kwargs):
        gen = genfunc(*args, **kwargs)
        next(gen)  # run to the first yield, so send() works at once
        return gen

    return start


@primed
def running_average():
    # The state lives in local variables, kept between sends.
    total = count = 0
    average = None
    while True:
        # Hand out the current average, then wait for the next number.
        value = yield average
        total += value
        count += 1
        average = total / count


def accumulate_until_none():
    total = 0
    while True:
        value = yield
        if value is None:
            return total  # becomes StopIteration.value
        total += value


@primed
def batch_totals(results):
    """Send numbers; send None to close a batch. Each batch total is appended to results."""
    while True:
        # yield from passes each send through, and evaluates to the
        # sub-generator's return value when it finishes.
        total = yield from accumulate_until_none()
        results.append(total)
