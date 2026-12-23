"""Logging: one line of JSON per event, on stderr."""
import contextvars
import json
import logging
from datetime import datetime, timezone

# The service being checked. Every asyncio task has its own value.
current_service = contextvars.ContextVar("current_service", default=None)


class ServiceFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        """Put the value of current_service on the record, as record.service.

        Never drop a record.

        Practises: Pro 8, Structured logging and context.
        """
        raise NotImplementedError("ServiceFilter.filter() in watchpost/logs.py")


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        """Return the record as one line of JSON, with these keys:

        ts       record.created as ISO 8601 text, in UTC
        level    the level's name in lower case
        msg      the message, with its arguments filled in
        service  record.service; leave the key out when it is None or missing
        error    only for a record with exc_info: "KeyError: 'x'", that is
                 the exception's type name and text

        Practises: Pro 8, Structured logging and context.
        """
        raise NotImplementedError("JsonFormatter.format() in watchpost/logs.py")


def setup_logging(stream, verbose=False) -> None:
    """Send the program's log to `stream`. With verbose, include INFO."""
    logger = logging.getLogger("watchpost")
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
    handler = logging.StreamHandler(stream)
    handler.addFilter(ServiceFilter())
    handler.setFormatter(JsonFormatter())
    # logging hides errors raised inside a handler; here they are your gaps.
    handler.handleError = _raise_gap
    logger.addHandler(handler)
    logger.setLevel(logging.INFO if verbose else logging.WARNING)
    logger.propagate = False


def _raise_gap(record):
    raise  # the exception being handled
