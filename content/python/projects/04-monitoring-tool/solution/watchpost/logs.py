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
        record.service = current_service.get()
        return True  # False would drop the record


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
        data = {
            "ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "msg": record.getMessage(),
        }
        service = getattr(record, "service", None)
        if service is not None:
            data["service"] = service
        if record.exc_info:
            error = record.exc_info[1]  # (type, exception, traceback)
            data["error"] = f"{type(error).__name__}: {error}"
        return json.dumps(data)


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
