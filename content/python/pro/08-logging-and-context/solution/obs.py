import asyncio
import contextvars
import json
import logging
import sys
from contextlib import contextmanager
from datetime import datetime, timezone

# One value per context: each asyncio task sees its own copy.
request_id = contextvars.ContextVar("request_id", default=None)


@contextmanager
def bind_request_id(value):
    token = request_id.set(value)  # the token remembers the outer value
    try:
        yield
    finally:
        request_id.reset(token)  # restore it, even if the block raised


class RequestIdFilter(logging.Filter):
    def filter(self, record):
        record.request_id = request_id.get()
        return True  # this filter only adds a field; it never drops a record


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {
            # UTC, so lines from machines in different time zones line up.
            "ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "logger": record.name,
            "msg": record.getMessage(),  # fills in the %s arguments
            "request_id": getattr(record, "request_id", None),
        }
        # Only the fields under extra_fields, not every attribute of the record.
        data.update(record.__dict__.get("extra_fields", {}))
        return json.dumps(data)


def setup_logging(stream):
    logger = logging.getLogger("app")
    # Remove old handlers so a second call does not write every line twice.
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonFormatter())
    handler.addFilter(RequestIdFilter())
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False  # keep the root logger from printing it again
    return logger


async def handle(n):
    log = logging.getLogger("app")
    with bind_request_id(f"req-{n}"):
        log.info("start")
        await asyncio.sleep(0.01 * (3 - n))
        log.info("done", extra={"extra_fields": {"n": n}})


async def main():
    await asyncio.gather(*(handle(i) for i in range(3)))


if __name__ == "__main__":
    setup_logging(sys.stdout)
    asyncio.run(main())
