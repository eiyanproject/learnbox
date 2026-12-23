---
title: "Service monitor 1: the uptime report"
summary: A working program with seven functions removed. It checks services, saves the results and reports how reliable each one is.
order: 1
files: [main.py, watchpost/services.py, watchpost/history.py, watchpost/stats.py, watchpost/summary.py, watchpost/report.py, watchpost/checker.py, watchpost/demo.py, data/services.txt]
run: python main.py
hints:
  - "`parse_service`: split at the `=` first, then split the right-hand part at the `:`. Check that each separator is there before you split, and raise `ValueError` if it is not. `int()` raises `ValueError` for you when the port is not a number."
  - "`load_history`: there are two different problems, so there are two `try` blocks. The outer one is around opening the file and catches `FileNotFoundError`. The inner one is inside the loop, around `parse_result(line)`, and catches `ValueError`."
  - "`group_by_service`: start with an empty dictionary. For each result, make an empty list for its service if there is none yet, then append. `uptime_percent`: deal with the empty list first, then divide the number of `up` results by the number of results."
  - "`longest_outage`: keep two numbers, the length of the current run and the longest one so far. A `down` adds one to the current run; an `up` sets it back to 0."
  - "`Summary.__init__`: store each attribute on `self`. `uptime_percent(results)` and `longest_outage(results)` are already imported. `results[-1]` is the last result, but only when the list is not empty."
  - "`format_row`: `f\"{name:<12}\"` pads on the right to 12 characters, `f\"{number:>7.1f}\"` pads on the left to 7 with one decimal. Build the uptime part first, in an `if`/`else` for `None`, then put the row together."
---

## What you'll learn

In the lessons you wrote functions in small files made for them. At work you
mostly add to programs that already exist. This project is such a program,
**watchpost**, a service monitor, with seven functions taken out.

After this project you can:

- find your way around a program of several files;
- write a function from a description so that it fits the code that calls it;
- use strings, loops, lists, dictionaries, files, exceptions and classes
  together in one program.

Builds on: the whole Beginner section, lessons 1 to 12.

This project covers using what you know inside a larger program. It does not
cover organising files into packages (Intermediate lesson 8, *Modules and
packages*).

## Chapter 0: the words in this lesson

Every term this project uses that its lessons did not, or that is worth a
reminder. Read it first, or come back whenever a word is unfamiliar.

| Term | Meaning |
|---|---|
| **service** | a program that runs all the time and answers others, such as a web shop |
| **monitor** | a program that checks regularly whether services still work |
| **host** | the machine a service runs on, as a name or an address such as `127.0.0.1` |
| **port** | a number that says which service on that machine is meant |
| **uptime** | the share of checks that found the service working, in percent |
| **outage** | a time during which a service does not work; here, a run of `down` results |
| **gap** | a function whose body was removed for you to write |
| **module** | one `.py` file that other files can import from |
| **`NotImplementedError`** | the exception that marks code nobody has written yet |

---

## The program

Watchpost reads a list of services and a file of saved check results. From
those it prints this report:

```text
service       uptime  outage  now
shop          100.0%       0  up
blog           93.8%       3  up
mail           97.9%       1  up
backup         72.9%       6  down
wiki               -       0  unknown

needs attention: blog, backup
```

The work is divided over the files in the `watchpost` folder:

| File | What it does | Gaps |
|---|---|---|
| `main.py` | starts everything | |
| `watchpost/services.py` | reads the list of services | `parse_service` |
| `watchpost/history.py` | reads and saves check results | `load_history` |
| `watchpost/stats.py` | works out the numbers | `group_by_service`, `uptime_percent`, `longest_outage` |
| `watchpost/summary.py` | holds one service's numbers | `Summary.__init__` |
| `watchpost/report.py` | builds the text you see | `format_row` |
| `watchpost/checker.py` | connects to a service to see if it is up | |
| `watchpost/demo.py` | starts pretend services to check | |

A line such as `from watchpost.stats import uptime_percent` takes one function
from the file `watchpost/stats.py`. It is the same `import` you used for
`dataclass`, but the file is part of the program.

Throughout the program, one check result is a dictionary:

```python
{"when": "2026-12-20 09:00", "service": "shop", "status": "up", "ms": 42}
```

> Try it: open `main.py` and find `report`. Follow its three lines into the
> other files, and say which of the seven gaps each one reaches.

## How to work on it

1. Press **Run**. The program starts, reaches the first gap it needs, and
   names it: `Still to write: parse_service() in watchpost/services.py`.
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

- `parse_service(line)` returns a dictionary with `name`, `host` and `port`,
  or raises `ValueError` for a bad line.
- `load_history(path)` returns a list of all good results in the file.
- `group_by_service(results)` returns a dictionary from service name to its
  results.
- `uptime_percent(results)` returns the percentage of `up`, or `None`.
- `longest_outage(results)` returns the longest run of `down`.
- `Summary.__init__(name, results)` stores five attributes.
- `format_row(summary)` returns one line of the report.

When the report appears, type `python main.py check` in the terminal. It
starts four pretend services, really connects to them, and adds the results
to the history. The report after it includes them.

Press **Run** to see how far the program gets, then **Check**. You pass when
every test passes.

## Key points

- Read who calls a function before you write it: the caller shows what goes
  in and what must come out.
- One bad line in a file should cost that line, not the whole program. Put
  the `try` around the smallest step that can fail.
- "No answer" is not the same as 0: return `None`, and let the report decide
  how to show it.
- A class can hold values worked out by functions you already have.

Next: Intermediate lesson 1, *Functions in depth*, or, after that section,
stage 2 of this project, *The outage finder*.
