---
title: "Service monitor 2: the outage finder"
summary: The monitor now reads a 50,000-line log one line at a time and finds every outage. Seven functions are missing.
order: 2
files: [main.py, watchpost/models.py, watchpost/logs.py, watchpost/outages.py, watchpost/stats.py, watchpost/tools.py, watchpost/report.py, watchpost/checker.py, watchpost/demo.py, watchpost/make_log.py]
run: python main.py
hints:
  - "`parse_line`: use `re.fullmatch`, so nothing may come before or after. Give each part a named group, `(?P<service>...)`, and escape the square brackets of the line: `\\[` and `\\]`. `match.groupdict()` is the dictionary you need. For the last part, match either digits followed by `ms`, or a `-`: a group that took no part is `None`."
  - "`to_result`: `Status(\"up\")` finds the member with that value, and raises `ValueError` for an unknown one. `read_results`: one loop with a `yield` in it. Put only `to_result` inside the `try`, and the `yield` after it."
  - "`find_outages`: keep a dictionary from service name to the `Outage` it is in now. DOWN either starts one or adds to its `checks`. UP ends one if there is one: take it out, set its `end`, and yield it. What is left after the loop is still going on."
  - "`count_statuses`: `defaultdict(Counter)` gives every new service its own empty `Counter`, so the loop needs one line."
  - "`retry`: three levels. `retry(...)` returns `decorate`, `decorate(fn)` returns `wrapper`, and `wrapper(*args, **kwargs)` has the loop. Return from inside the `try` when the call works. In the `except`, a bare `raise` on the last attempt lets the exception out."
  - "`atomic_write`: `yield` the open file inside `with open(tmp, \"w\") as f:`. Rename after that `with` block, when the file is closed. Put a `try` around both, and in its `except` remove the `.tmp` file and `raise`."
---

## What you'll learn

The first version of watchpost read the whole history into a list. That
stops working when the log grows to millions of lines. This version reads
one line at a time, and finds out when each service was down, and for how
long.

After this project you can:

- pass data through a chain of generators without loading it all;
- follow several things at once in one stream of data;
- write a decorator and a context manager that a program depends on;
- turn text into dataclasses and enums at the edge of a program.

Builds on: stage 1 of this project (its ideas, not your code), and
Intermediate lessons 2 to 9.

This project covers a program that checks services one after the other. It
does not cover checking many at the same time (stage 3, *The live monitor*).

## Chapter 0: the words in this lesson

Every term this project uses that its lessons did not, or that is worth a
reminder. Read it first, or come back whenever a word is unfamiliar.

| Term | Meaning |
|---|---|
| **log** | a file a program adds a line to for each thing that happens |
| **stream** | data that arrives one piece at a time, perhaps without an end |
| **pipeline** | generators connected in a row, each one feeding the next |
| **lazy** | doing the work only when the next value is asked for |
| **outage** | a run of failed checks of one service, from the first `down` to the next `up` |
| **retry** | trying again after a failure that may pass by itself |
| **atomic** | done completely or not at all, with no half-finished moment in between |
| **`os.replace(a, b)`** | renames file `a` to `b`, replacing `b` in one step |
| **`datetime.fromisoformat(text)`** | turns `"2026-12-20T09:00:00"` into a `datetime` |
| **`Counter.total()`** | the sum of all counts in a `Counter` |

---

## The program

The first run makes a sample log of 50,000 lines, `data/watch.log`. The lines
look like this, and a few are damaged:

```text
2026-12-01T00:00:00 [shop] up 86ms
2026-12-01T00:00:00 [blog] down -
```

The finished program turns it into a report on the screen and in
`data/report.txt`:

```text
service      checks   uptime
backup        12499   84.73%
blog          12498   95.62%
mail          12499   96.66%
shop          12497   99.00%

70 outages ended. The longest:
  blog      2026-12-02 06:31   88 min
  backup    2026-12-07 04:07   86 min
  backup    2026-12-04 09:43   85 min
  backup    2026-12-07 13:42   85 min
  mail      2026-12-01 05:10   83 min
STILL DOWN: backup since 2026-12-09 15:55, 25 checks
```

| File | What it does | Gaps |
|---|---|---|
| `watchpost/models.py` | `Status`, `CheckResult` and `Outage` | |
| `watchpost/logs.py` | turns log lines into results | `parse_line`, `to_result`, `read_results` |
| `watchpost/outages.py` | finds the outages | `find_outages` |
| `watchpost/stats.py` | counts results | `count_statuses` |
| `watchpost/tools.py` | general helpers | `retry`, `atomic_write` |
| `watchpost/report.py` | builds the report | |
| `watchpost/checker.py`, `demo.py`, `make_log.py` | checking, pretend services, the sample log | |

What changed since stage 1: results are `CheckResult` objects, no longer
dictionaries, and the saved history is a log.

The results never sit in memory together. Each function takes one item, works
on it and passes it on:

```text
lines of the file -> read_results -> find_outages -> the report
```

> Try it: read `find_outages`' description, then follow these results on
> paper: shop down, blog down, shop up, blog down. Which outage is yielded
> first, and what is remembered at each step?

## How to work on it

1. Press **Run**. The program starts, reaches the first gap it needs, and
   names it: `Still to write: count_statuses() in watchpost/stats.py`.
2. Open that file. The text under the `def` line says what the function has
   to do, and which lesson it practises. Read the code around it too: who
   calls this function, and with what?
3. Replace the `raise NotImplementedError(...)` line with your code.
4. Press **Run** again. The program gets further, up to the next gap.

**Check** tests each gap on its own, so you can check after every function
and write them in any order. The tests named *whole program* pass last, when
nothing is missing. Everything outside the gaps is finished and works. You
can change it, but you do not need to.

## Your turn

Fill in the seven gaps:

- `parse_line(line)` returns a dictionary of four texts, or `None`.
- `to_result(fields)` returns a `CheckResult`, or raises `ValueError`.
- `read_results(lines)` yields a result for each good line.
- `find_outages(results)` yields each `Outage` when it ends.
- `count_statuses(results)` returns a `Counter` for each service.
- `retry(times, on, delay)` returns a decorator that tries again.
- `atomic_write(path)` is a context manager that replaces a file safely.

Then type `python main.py check` in the terminal. One of the pretend services
hangs up on its first two callers, so it is only found up when `retry` works.

Press **Run** to see how far the program gets, then **Check**. You pass when
every test passes.

## Key points

- A chain of generators handles a file of any size, because only one item is
  in memory at a time.
- Turn text into proper objects as soon as it comes in. The rest of the
  program then never sees a bad line.
- To follow several services in one stream, keep a dictionary with the state
  of each.
- Write to a second file and rename it, and nobody ever reads half a file.
- Retry only errors that may pass by themselves, and let the last one out.

Next: Advanced lesson 1, *Inheritance, properties and ABCs*, or, after that
section, stage 3 of this project, *The live monitor*.
