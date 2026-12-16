---
title: "Capstone: a persistent key-value store"
summary: An append-only log with crash recovery, compaction with atomic replace, thread safety, a context manager API and a CLI.
order: 10
files: [drills.py, kvstore.py]
run: python kvstore.py demo.db keys
hints:
  - "Build it in stages and run the tests after each one: opening and replay, then `set`/`get`/`delete` with the log, then the torn last line, then `compact`, then the lock, then `main`. Each stage has its own test."
  - "Opening: create the file if missing (`open(path, \"a\").close()`), then replay it line by line with `json.loads`, applying `set` and `del` entries to a dict. A line that fails to parse can only be the last one, from a crash mid-write: stop there. Then open the file again for appending."
  - "Writing: `self._file.write(json.dumps(entry) + \"\\n\")` and `self._file.flush()`, inside `with self._lock:` together with the dict update, so the log and memory never disagree."
  - "`compact()`: write one `set` line per current key to `self.path + \".tmp\"`, then `flush` and `os.fsync(f.fileno())`. Close the append handle, call `os.replace(tmp, self.path)`, then reopen for appending. `os.replace` is atomic."
  - "`main(argv)`: `db, command, *args = argv`, then `with KVStore(db) as store:` and dispatch on `command`. Values given on the command line are stored as strings. `get` of a missing key prints `not found: KEY` with `file=sys.stderr` and returns 1."
---

## What you'll learn

This capstone combines the course into one small, real system: a database
in a file. It survives being killed at the worst moment, works from several
threads, and has a command-line tool.

After this lesson you can:

- store data as an append-only log of JSON lines, and rebuild the state by
  replaying it;
- recover from a crash that left a half-written last line;
- compact the log with a temporary file and an atomic `os.replace`;
- make writes thread-safe with a lock, and give the store a Pythonic API
  and a CLI.

Builds on: Beginner lesson 11, *Files and data*, Intermediate lesson 7,
*Context managers*, Advanced lesson 2, *The data model*, Advanced lesson 7,
*Threads and futures*, and lesson 2, *Command-line tools*.

This lesson covers a store used by one process. It does not cover
serving it over the network (lesson 5, *An async network server*) or
several processes writing one file at once.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **key-value store** | a database of values looked up by key |
| **persistent** | kept on disk, so it survives the program ending |
| **append-only log** | a file where every change is added as a new line, never modified in place |
| **write-ahead log** | the same idea inside PostgreSQL and SQLite |
| **replay** | rebuild the in-memory state by applying every log line in order |
| **crash recovery** | coping with a program killed mid-write: keep every complete line, drop a torn last one |
| **truncated** (torn) | cut off part way, so the line is not valid JSON |
| **acknowledged** | reported to the caller as done; an unacknowledged change may be lost |
| **buffer** | memory where written data waits before going further |
| **flush** | hand Python's buffered data to the operating system |
| **fsync** | ask the operating system to write its buffers to the physical disk |
| **compaction** | rewriting the log with one `set` line per live key |
| **atomic** | happening as one indivisible step, with no half-done moment in between |
| **temporary file** | a scratch file, here in the same directory so the rename is atomic |
| **interleave** | two threads' writes mixed together line by line |
| **thread-safe** | correct when several threads use it at once |
| **mapping** | a dict-like object supporting `in`, `len` and lookup |
| **exit code** | the number a command finishes with: `0` success, `1` here for a missing key |

### Python names and functions

| Name | What it does |
|---|---|
| `json.loads(line)`, `json.dumps(entry)` | parse one log line; write one |
| `open(path, "a")` | open for appending, creating the file if needed |
| `f.write(s)`, `f.flush()`, `f.close()` | write; flush; close |
| `os.fsync(f.fileno())` | force the file to disk |
| `os.replace(tmp, path)` | atomically swap the new file in |
| `os.path.join`, `os.path.exists`, `tempfile.mkdtemp()` | build a path; check it exists; a scratch folder |
| `threading.Lock()`, `with self._lock:` | make "write, then update the dict" one step |
| `__len__`, `__contains__` | make `len(db)` and `key in db` work |
| `__enter__`, `__exit__` | make `with KVStore(path) as db:` work, closing the file at the end |
| `db, command, *args = argv` | unpack the command-line arguments |
| `print(..., file=sys.stderr)` | write an error message |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python kvstore.py demo.db keys` | lists the keys |
| `python kvstore.py demo.db set name Ana` | stores a value |
| `cat demo.db` | prints the log file itself |

### Errors

| Error | Means |
|---|---|
| `JSONDecodeError` | a line that is not valid JSON, such as a torn last line; a subclass of `ValueError` |

---

Time to combine the course into one small, real system: a database that
stores keys and values in a file. It survives the program being killed at
the worst possible moment, can be used safely from several threads, and
comes with a command-line tool. It uses files and JSON, context managers,
the data model, threads and locks, and the CLI patterns from lesson 2.

Databases like Bitcask, and the write-ahead logs inside PostgreSQL and
SQLite, rest on the same idea: **never modify data in place; append a
record of every change**. Rewriting a file in place is dangerous. A crash
halfway through leaves it half old and half new. Adding to the end of a
file is much safer: a crash can only damage the part being added.

## The log

The file is a **log**: one JSON object per line, each describing one
change, in the order the changes happened:

```json
{"op": "set", "key": "name", "value": "Ana"}
{"op": "set", "key": "age", "value": 31}
{"op": "del", "key": "name"}
```

Reading it from the start: `name` was set to `"Ana"`, then `age` to `31`,
then `name` was deleted. So the current contents are `{"age": 31}`.

- **Writes** append a line: fast, and a crash can only damage the last line.
- **Opening** replays every line into an in-memory dict: start from `{}`,
  and apply each `set` and `del` in order. After replay, reads are dict
  lookups, as fast as any dict.
- The in-memory state is always "the result of applying the log". If you
  ever doubt it, throw the dict away and replay the file: you get the same
  thing.

```pycon
>>> import json
>>> lines = [
...     '{"op": "set", "key": "name", "value": "Ana"}',
...     '{"op": "set", "key": "age", "value": 31}',
...     '{"op": "del", "key": "name"}',
... ]
>>> data = {}
>>> for line in lines:
...     entry = json.loads(line)
...     if entry["op"] == "set":
...         data[entry["key"]] = entry["value"]
...     elif entry["op"] == "del" and entry["key"] in data:
...         del data[entry["key"]]
...
>>> data
{'age': 31}
```

Values can be anything JSON can hold: strings, numbers, lists, dicts,
`True` and `None`. So the store can keep structured data, not only text.

> Try it: add a fourth line, `'{"op": "set", "key": "age", "value": 32}'`,
> and a fifth that deletes `"missing"`. Predict `data` after the replay.

::drill 1

## Crash recovery

If the process dies halfway through writing, the last line is truncated
JSON, cut off part way, and `json.loads` cannot parse it. Everything before
it is intact, because those lines were complete before the crash began. So
on replay, apply lines until one fails to parse, then stop.

```pycon
>>> torn = '{"op": "set", "key": "half", "va'
>>> json.loads(torn)
Traceback (most recent call last):
  ...
json.decoder.JSONDecodeError: Unterminated string starting at: line 1 column 30 (char 29)
```

`JSONDecodeError` is a subclass of `ValueError`, so `except ValueError`
catches it. Losing the half-written final change is correct: it was never
**acknowledged**. The `set` call that was writing it had not returned yet,
so no caller was ever told it succeeded.

Two calls control when data really reaches the disk. `flush()` hands
Python's buffered data to the operating system. `os.fsync(f.fileno())`
asks the operating system to write its own buffers to the physical disk,
which is slower. Without `flush`, a write may sit inside your program.
Without `fsync`, it may sit in the operating system for a few seconds, and
be lost if the whole machine loses power. Real databases fsync on commit.
Here, flushing each write is enough, and compaction fsyncs.

## Compaction

A key set a million times leaves a million lines, though only the last
one matters. **Compaction** rewrites the log with only the current state:
one `set` line per live key. It must never leave a half-written database
behind, so:

1. write the new log to a temporary file in the same directory;
2. flush and fsync it, so it is completely on disk;
3. call `os.replace(tmp, path)`, which swaps it in atomically. Readers see
   either the old complete file or the new complete file, never a mix.

**Atomic** means it happens as one indivisible step: there is no moment in
between at which the file is half replaced. `os.replace` is a rename. The
operating system performs it atomically when both files are on the same
disk, which is why the temporary file goes in the same directory. If the
program crashes before step 3, the old log is untouched, and the temporary
file is only clutter. If it crashes after, the new log is complete.

```pycon
>>> import os, tempfile
>>> folder = tempfile.mkdtemp()
>>> path = os.path.join(folder, "db")
>>> with open(path, "w") as f:
...     _ = f.write("old\n")
...
>>> with open(path + ".tmp", "w") as f:
...     _ = f.write("new\n")
...     f.flush()
...     os.fsync(f.fileno())
...
>>> os.replace(path + ".tmp", path)
>>> open(path).read(), os.path.exists(path + ".tmp")
('new\n', False)
```

::drill 2

## Concurrency

> Try it: before `os.replace`, predict `open(path).read()`. Then imagine
> the program crashed at that point: which file would the next run open,
> and what would it hold?

If two threads call `set` at once, their lines could interleave in the
file. Or one thread could update the dict while the other is writing,
leaving the dict and the log disagreeing. Put a `threading.Lock` around
"append to the file, then update the dict". Each write then becomes one
indivisible step, so the two stay in step when several threads write at
once. These are the race conditions from Advanced lesson 7.

## API design

The store should feel like a Python object, not a file format:

```python
with KVStore("app.db") as db:
    db.set("user:1", {"name": "Ana"})
    db.get("user:1")
    "user:1" in db
    len(db)
```

A context manager guarantees the file is closed when the block ends, even
if it raises. Supporting `in` (`__contains__`) and `len` (`__len__`) makes
the store feel like a mapping (Advanced lesson 2). Callers can then use it
with the syntax they already know. Keys such as `"user:1"` are a common
convention for grouping keys in a flat store: the prefix says what kind of
record it is.

## Your turn

In `kvstore.py`, write `KVStore(path)`. The starter has the methods'
names; you also need to add `__len__`, `__contains__`, `__enter__` and
`__exit__`.

- Opening a store creates the file if it does not exist, and replays it.
- `set(key, value)` stores a value. `get(key, default=None)` returns the
  value, or `default` for a missing key.
- `delete(key)` returns `True` if the key existed and `False` if not.
  Deleting a missing key writes nothing to the log.
- `keys()` returns a sorted list. `len(db)` returns the number of keys, and
  `key in db` returns whether a key is present.
- The data survives reopening, through the append-only JSON-lines log.
  Each entry is exactly `{"op": "set", "key": ..., "value": ...}` or
  `{"op": "del", "key": ...}`, one per line; a test reads the file directly.
- Opening tolerates a corrupt **final** line, and keeps everything before
  it.
- `log_entries()` returns the number of lines in the log file.
- `compact()` rewrites the log atomically with one line per live key,
  through a temporary file that must not be left behind. Writes after
  compacting must keep working.
- Writes are thread-safe: six threads writing 200 keys each must give 1200
  keys, both in memory and in the file.
- `close()` closes the file, and the store works as a context manager.

Then write `main(argv)` for the command line. `argv` is the list of
arguments, database path first, and `main` returns an exit code:

- `DB set KEY VALUE` stores the value as a string and prints `OK`.
- `DB get KEY` prints the value. If the key is missing, it prints
  `not found: KEY` to stderr and returns `1`.
- `DB del KEY` prints `1` or `0`. `DB keys` prints one key per line,
  sorted.
- `DB compact` prints `compacted <before> -> <after>`, the log's line count
  before and after. After `set greeting`, `set a` and `del a`, compacting
  prints `compacted 3 -> 1`.

Press **Run** to list the keys in `demo.db`. In the terminal, try
`python kvstore.py demo.db set name Ana` and the other commands, then
`cat demo.db` to see the log itself. Then press **Check**. You pass when
every test passes.

## Key points

- An append-only log of JSON lines is the data; replaying it from the
  start rebuilds the current state.
- A crash can only tear the last line: stop the replay at the first line
  that fails to parse.
- Compact by writing a temporary file in the same folder, `fsync` it, then
  `os.replace` it in one atomic step.
- One lock around "append, then update the dict" keeps the log and memory
  in step across threads; `__enter__`, `__exit__`, `__len__` and
  `__contains__` make the store feel like Python.

Next: this is the last Pro lesson. The Arena section's timed challenges
and the Practice exercises test what you have built up.
