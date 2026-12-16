import asyncio
import contextvars
import io
import json
import logging
from datetime import datetime

import obs


def lines(stream):
    text = stream.getvalue()
    try:
        return [json.loads(line) for line in text.splitlines()]
    except json.JSONDecodeError:
        raise AssertionError(f"every log line should be one JSON object; the handler wrote {text!r}") from None


def test_request_id_var():
    assert isinstance(obs.request_id, contextvars.ContextVar), "request_id should be a contextvars.ContextVar"
    assert obs.request_id.get() is None, "request_id should default to None"


def test_bind_restores_previous_value():
    with obs.bind_request_id("outer"):
        with obs.bind_request_id("inner"):
            assert obs.request_id.get() == "inner", "inside the inner block, the id should be 'inner'"
        got = obs.request_id.get()
        assert got == "outer", f"after the inner block the id is {got!r}, expected 'outer'; reset(token) restores it"
    got = obs.request_id.get()
    assert got is None, f"after both blocks the id is {got!r}, expected None"


def test_bind_restores_after_exception():
    try:
        with obs.bind_request_id("x"):
            raise RuntimeError
    except RuntimeError:
        pass
    got = obs.request_id.get()
    assert got is None, f"after a block that raised, the id is {got!r}; reset it in a finally"


def test_json_lines():
    stream = io.StringIO()
    log = obs.setup_logging(stream)
    with obs.bind_request_id("r-17"):
        log.info("user %s logged in", "ana", extra={"extra_fields": {"route": "/login"}})
    log.debug("hidden")
    log.warning("no context")
    records = lines(stream)
    assert len(records) == 2, f"expected 2 lines (the debug call is below INFO), got {len(records)}: {records}"
    first, second = records
    assert first.get("msg") == "user ana logged in", f"msg is {first.get('msg')!r}; use record.getMessage()"
    assert (first.get("level"), first.get("logger")) == ("info", "app"), f"level and logger are {first.get('level')!r}, {first.get('logger')!r}"
    assert first.get("request_id") == "r-17", f"request_id is {first.get('request_id')!r}, expected 'r-17'"
    assert first.get("route") == "/login", "the extra_fields keys should be copied into the JSON"
    ts = datetime.fromisoformat(first["ts"])
    assert ts.utcoffset() is not None and ts.utcoffset().total_seconds() == 0, f"ts is {first['ts']!r}; it should be in UTC"
    assert (second.get("level"), second.get("request_id")) == ("warning", None), f"a line outside any request gave {second}"


def test_setup_is_idempotent_and_does_not_propagate():
    stream = io.StringIO()
    obs.setup_logging(io.StringIO())
    log = obs.setup_logging(stream)
    assert len(log.handlers) == 1, f"after two setup_logging calls the logger has {len(log.handlers)} handlers, expected 1"
    assert log.propagate is False, "the app logger should not propagate to the root logger"
    assert log.level == logging.INFO, f"the logger level is {logging.getLevelName(log.level)}, expected INFO"
    log.info("once")
    assert len(lines(stream)) == 1, "one log call should write one line"


def test_context_is_per_async_task():
    stream = io.StringIO()
    obs.setup_logging(stream)

    async def main():
        await asyncio.gather(*(obs.handle(i) for i in range(3)))

    asyncio.run(main())
    records = lines(stream)
    assert len(records) == 6, f"three requests should log 6 lines, got {len(records)}"
    for record in records:
        if record.get("msg") == "done":
            assert record.get("request_id") == f"req-{record.get('n')}", f"request {record.get('n')} logged with id {record.get('request_id')!r}"
    order = [r.get("request_id") for r in records if r.get("msg") == "done"]
    assert order == ["req-2", "req-1", "req-0"], f"the done lines came in the order {order}"
