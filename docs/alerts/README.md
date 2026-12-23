# alerts/

Log-based alert rules for learnbox, kept beside the code whose log line they
match. They are **not loaded from here**: the monitoring repo
(homelab-monitoring) owns vmalert, so the rule is copied there.

| File | Fires when |
|---|---|
| [learnbox-access-denied.yml](learnbox-access-denied.yml) | more than 5 `access denied` lines in 5 minutes |

The `access denied` line (level `WARN`, keys `host`, `path`, `err`) is written
when a request to a Cloudflare Access hostname has a missing or invalid token.
Its text is pinned by a test; change both together. Logs reach VictoriaLogs
only after `setup-guest-logging.sh --only <ctid>` has run on the guest. The
rule's LogsQL has not been run against a live VictoriaLogs from this repo.
