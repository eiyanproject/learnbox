---
title: "Service monitor 4: the monitoring tool"
summary: The monitor becomes a real command-line tool, with plugins, JSON logs and a status page. Seven functions are missing.
order: 4
files: [main.py, watchpost/cli.py, watchpost/registry.py, watchpost/plugins.py, watchpost/logs.py, watchpost/server.py, watchpost/runner.py, watchpost/services.py, watchpost/models.py, watchpost/state.py, watchpost/demo.py, plugins/http.py, plugins/tcp.py, plugins/disk.py, plugins/broken.py, data/services.txt]
run: python main.py --demo check
hints:
  - "`build_parser`: options before the command belong to the main parser; the others to the parser that `commands.add_parser(\"check\")` returns. `add_subparsers(dest=\"command\", required=True)` makes the command compulsory. `type=float` and `action=\"store_true\"` do the converting."
  - "`Registry.register`: it takes `kind` and returns a function that takes the class. That function checks `self.kinds`, stores the class and returns it. Compare with `is` to allow the same class twice."
  - "`load_plugins`: `sorted(Path(folder).glob(\"*.py\"))`, skip names with `_`, then the three `importlib.util` steps. Only `exec_module` runs the plugin's code, so that is the step to put in a `try` with `except Exception`."
  - "`ServiceFilter.filter`: one assignment from `current_service.get()`, then `return True`. `JsonFormatter.format`: `record.getMessage()` fills in the arguments, `getattr(record, \"service\", None)` copes with a missing attribute, and `record.exc_info[1]` is the exception."
  - "`StatusPage.handle`: put `async with asyncio.timeout(READ_TIMEOUT):` around the reading only. `readline()` returns `b\"\"` at the end of the input, and a blank line is `b\"\\r\\n\"`; `.strip()` makes both empty. `TimeoutError` is a kind of `OSError`."
  - "`serve_until`: make one task of `background()` and one of `stop.wait()`, and give both to `asyncio.wait(..., return_when=asyncio.FIRST_COMPLETED)`. In a `finally`, cancel both and wait for them with `gather(..., return_exceptions=True)`. `async with server:` closes the server. At the end, look at `task.exception()`, but only if the task was not cancelled."
---

## What you'll learn

The engine works. What makes it a tool other people can run is everything
around it: a clear command line, a way to add checks without touching the
program, logs a machine can read, and a clean way to stop.

After this project you can:

- describe a command line with subcommands and typed options;
- let a program grow through plugins that register themselves;
- write structured logs that say which service each line is about;
- run a small web server beside other work, and shut both down cleanly.

Builds on: stage 3 of this project (its ideas, not your code), and Pro
lessons 2, 5, 8 and 9.

This project covers a tool you run on one machine. It does not cover
installing it as a package or starting it at boot.

## Chapter 0: the words in this lesson

Every term this project uses that its lessons did not, or that is worth a
reminder. Read it first, or come back whenever a word is unfamiliar.

| Term | Meaning |
|---|---|
| **subcommand** | the word after the program's name that says what to do, such as `watch` |
| **flag** | an option without a value: it is there or it is not |
| **exit status** | the number a program ends with; 0 means success |
| **plugin** | a file the program finds and runs by itself, adding a feature |
| **registry** | an object that knows which class handles which kind of thing |
| **structured log** | a log where every line is data with named fields, here JSON |
| **context variable** | a variable with its own value in every asyncio task |
| **status page** | a page that shows how the monitored services are doing |
| **graceful shutdown** | stopping by finishing up: tasks ended, connections closed |
| **`asyncio.wait`** | waits for the first or for all of several tasks, without raising their errors |
| **`curl`** | a command that fetches a web address and prints the answer |

---

## The program

```text
$ python main.py --demo check
{"ts": "...", "level": "warning", "msg": "plugin broken not loaded: ..."}
api       down      4ms  HTTP 503
blog      up        5ms  HTTP 200
disk      up        0ms  90% free
mail      up        2ms  connected
shop      up        7ms  HTTP 200
```

The exit status is 1 when a service is down, so a script can act on it. The
warning is meant to be there: `plugins/broken.py` is broken on purpose, and
the program has to run without it.

| File | What it does | Gaps |
|---|---|---|
| `watchpost/cli.py` | the options, and what each command does | `build_parser` |
| `watchpost/registry.py` | which class checks which kind of service | `Registry.register` |
| `watchpost/plugins.py` | loads the `plugins` folder | `load_plugins` |
| `watchpost/logs.py` | JSON log lines | `ServiceFilter.filter`, `JsonFormatter.format` |
| `watchpost/server.py` | the status page | `StatusPage.handle`, `serve_until` |
| `watchpost/runner.py`, `state.py` | the engine from stage 3 | |
| `watchpost/services.py`, `models.py`, `demo.py` | the list, the values, pretend services | |
| `plugins/` | one file for each kind of check | |

A service is now a web address, such as `tcp://127.0.0.1:8003`. The part before
`://` is its kind, and decides which plugin checks it.

> Try it: open `plugins/tcp.py` and `Registry.create`. Follow how the class
> ends up being used for `mail`, although nothing imports that file.

## How to work on it

1. Press **Run**. The program starts, reaches the first gap it needs, and
   names it: `Still to write: build_parser() in watchpost/cli.py`.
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

- `build_parser()` returns the parser for `check`, `watch` and `serve`.
- `Registry.register(kind)` returns a decorator that adds a class.
- `load_plugins(folder)` returns the loaded modules and the errors.
- `ServiceFilter.filter(record)` adds the current service to a log record.
- `JsonFormatter.format(record)` returns the record as one line of JSON.
- `StatusPage.handle(reader, writer)` answers one web request.
- `serve_until(stop, handler, port, background)` serves until told to stop.

When `check` works, try the status page. Type `python main.py --demo serve` in
this terminal, open the scratch terminal from the menu, and fetch the address it
prints with `curl`. Ctrl+C in the first terminal stops it.

Press **Run** to see how far the program gets, then **Check**. You pass when
every test passes.

## Optional: a plugin of your own

Add `plugins/file.py` with a check of kind `file` that is up while a file
exists, and a line for it in `data/services.txt`. You should not have to change
anything in `watchpost`. Run it with `python main.py check`, without `--demo`.

## Key points

- Let argparse do the checking: types, defaults, required commands and the
  error messages.
- Plugins that register themselves let a program grow without changing it,
  and one broken plugin must never stop it.
- A context variable puts the right service on each log line, even with many
  checks running at once.
- Give everything that reads from the network a time limit.
- Stopping cleanly means: cancel, wait for the cancelled task, close, and
  pass on an error if there was one.

Next: watchpost is finished. For more, go to the Exam sections or the Arena, or
change the program to watch something of your own.
