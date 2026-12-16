# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import json
from contextvars import ContextVar

request_id = ContextVar("request_id", default="-")


# Drill 1: Return one JSON line with the keys `level` and `msg`, then any extra keyword arguments as more keys. Example: `json_line("info", "started", port=80)` returns `'{"level": "info", "msg": "started", "port": 80}'`.
# Uses: `json.dumps`, `**fields`
def json_line(level, msg, **fields):
    return json.dumps({"level": level, "msg": msg, **fields})


# Drill 2: Set the context variable `request_id` to `rid`, call `func()` and return its result, then put the old value back, even if `func` raises. Example: inside, `request_id.get()` is `rid`; afterwards it is `"-"` again.
# Uses: `ContextVar.set`, `reset(token)`
def with_request_id(rid, func):
    token = request_id.set(rid)
    try:
        return func()
    finally:
        request_id.reset(token)  # back to whatever it was before
