"""One exception for every way a check can fail."""
from contextlib import contextmanager


class CheckFailed(Exception):
    def __init__(self, service: str, reason: str):
        super().__init__(f"{service}: {reason}")
        self.service = service
        self.reason = reason


@contextmanager
def check_errors(service: str):
    """Turn the errors a check can raise into CheckFailed.

        with check_errors("shop"):
            ...                       # anything that may fail

    TimeoutError           becomes CheckFailed(service, "timed out")
    any other OSError      becomes CheckFailed(service, "cannot connect")
    ValueError             becomes CheckFailed(service, <the error's text>)

    Keep the original error as the new one's __cause__. Every other
    exception passes through unchanged.

    Practises: Advanced 9, Exceptions in depth.
    """
    try:
        yield
    except TimeoutError as e:  # first: TimeoutError is a kind of OSError
        raise CheckFailed(service, "timed out") from e
    except OSError as e:
        raise CheckFailed(service, "cannot connect") from e
    except ValueError as e:
        raise CheckFailed(service, str(e)) from e
