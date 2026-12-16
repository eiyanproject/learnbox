# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import json


# Drill 1: Rebuild a dict from a log of JSON lines, each `{"op": "set", "key": ..., "value": ...}` or `{"op": "del", "key": ...}`. Deleting a missing key is not an error. Example: set a 1, set a 2, del b gives `{"a": 2}`.
# Uses: `json.loads`, replaying in order
def replay(lines):
    pass


# Drill 2: Return the shortest log that rebuilds `data`: one `set` JSON line per key, sorted by key. Example: `compact({"b": 1, "a": 2})` returns two lines, the one for `"a"` first.
# Uses: `json.dumps`, `sorted`
def compact(data):
    pass
