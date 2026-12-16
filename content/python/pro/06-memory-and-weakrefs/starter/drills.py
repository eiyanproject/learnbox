# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import weakref


# Drill 1: Define `Registry` with `add(key, obj)` and `get(key)` that holds objects weakly: once nothing else refers to an object, `get` returns `None`. Example: after `del` of the only other reference, `get("a")` returns `None`.
# Uses: `weakref.WeakValueDictionary`
class Registry:
    pass


# Drill 2: Arrange for `"freed"` to be appended to the list `log` when `obj` is freed, without keeping `obj` alive. Example: after `on_free(obj, log)` and `del obj`, `log` is `["freed"]`.
# Uses: `weakref.finalize`
def on_free(obj, log):
    pass
