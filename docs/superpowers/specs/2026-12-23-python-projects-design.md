# Python projects: the service monitor - design

Date: 2026-12-23. Branch `python-projects`, from main `10125b3`. The approach
was agreed with the owner the same day: one program that grows, not four
unrelated ones.

## Why

Lessons ask for functions in files of at most 43 lines, mostly empty. None
asks the learner to read a working program and fit code into it, which is
what using Python at work is. The owner wants a real program with a few
functions removed, each one practising a lesson.

## Goals

- A **Projects** section in the Python track: `watchpost`, a service monitor,
  in four stages, one per level. Each stage is a complete program with 6 or 7
  functions ("gaps") removed.
- A gap says what the function must do and which lesson it practises, not how
  to write it. Progressive hints are there for whoever wants them.
- The program starts from the first minute; when it reaches a gap it names
  the function and its file.
- Check tests each gap on its own (a missing neighbour does not fail it),
  then the whole program.
- Each stage starts from finished earlier code, so stages can be done in any
  order.
- It watches small demo services on 127.0.0.1. No network, no installs.

## Non-goals

- No change to the app: these are ordinary lessons with several files.
- No Rust or other languages yet; Python is first.

## Approaches

1. **One program over four stages** (chosen): the learner gets to know one
   codebase as it grows, as at work.
2. Four unrelated programs: more variety, but each stays small and every one
   starts from nothing.

## The stages

| Stage | The program | Gaps |
|---|---|---|
| 1 Beginner | reads services and saved results, prints an uptime report | `parse_service`, `load_history`, `group_by_service`, `uptime_percent`, `longest_outage`, `Summary.__init__`, `format_row` |
| 2 Intermediate | reads a 50,000-line log, finds outages, writes the report safely | `parse_line`, `to_result`, `read_results`, `find_outages`, `count_statuses`, `retry`, `atomic_write` |
| 3 Advanced | checks every service at once, keeps a rolling window, sends alerts | `check_errors`, `HttpCheck.run`, `run_check`, `check_all`, `RollingWindow`, `LatestResults.record`, `notify_all` |
| 4 Pro | a command-line tool with check plugins, JSON logs and a status page | `build_parser`, `Registry.register`, `load_plugins`, `ServiceFilter.filter`, `JsonFormatter.format`, `handle`, `serve_until` |

XP per stage: 200. The track badge counts guided lessons, so it now needs the
projects too.

## Python 3.15

Asked for in the same session: the learner's Python moves from Debian's 3.13
to the newest stable release (3.15.3 today) to match the Official Tutorial.
`scripts/install-python.sh` installs python-build-standalone's build, checked
against its published SHA-256, and rebuilds `~/.venv`. The AWS
tools move with it, because a check loads the emulator into the learner's
pytest. The voice service stays on Debian's Python: kokoro-onnx does not
install on 3.14 or later. Every pytest-graded track is re-verified on 3.15.
