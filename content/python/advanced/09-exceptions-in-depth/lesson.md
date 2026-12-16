---
title: Exceptions in depth
summary: Exception hierarchies, chaining with from, notes, ExceptionGroup and except*, and cleanup that always runs.
order: 9
files: [drills.py, errors.py]
run: python -i errors.py
hints:
  - "Write the three exception classes first; the functions raise them. Each function uses one tool from the lesson: `from` chaining, `add_note`, `ExceptionGroup`, and `except*`."
  - "The hierarchy: `class ConfigError(AppError)` and `class NetworkError(AppError)`. `NetworkError.__init__(self, message, retryable)` calls `super().__init__(message)` and stores `self.retryable = retryable`."
  - "`load_port`: `try: port = int(raw[\"port\"])` / `except (KeyError, ValueError) as e: raise ConfigError(\"invalid port\") from e`. After the `try`, an out-of-range port raises `ConfigError(...) from None`."
  - "`with_row_note`: loop with `enumerate`; in `except Exception as e:` call `e.add_note(f\"row {i}\")` and then a bare `raise`. `validate_all`: append every problem to a list; `if errors: raise ExceptionGroup(\"validation failed\", errors)`."
  - "`count_by_kind`: `try: validate_all(records)` / `except* ValueError as eg: counts[\"value\"] = len(eg.exceptions)` / `except* KeyError as eg: ...`. Each `except*` sees only its matching part of the group."
---

## What you'll learn

In a larger program, errors cross many layers. This lesson shows how to
make them precise to catch, keep their cause, carry context, and report
several failures at once.

After this lesson you can:

- design an exception hierarchy that callers can catch broadly or
  precisely;
- translate a low-level error into your own with `raise ... from`,
  keeping the cause;
- add context to an exception with `add_note` and re-raise it;
- raise several errors together with `ExceptionGroup`, and handle them by
  type with `except*`.

Builds on: Beginner lesson 10, *Errors and exceptions*, lesson 1,
*Inheritance, properties and ABCs*, and lesson 8, *asyncio*.

This lesson covers raising and handling exceptions. It does not cover
logging them (Pro lesson 8, *Structured logging and context*).

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **exception hierarchy** | a family of exception classes under one base, so callers can catch the whole family or one member |
| **base exception** | the common parent class of a library's errors |
| **subclass** | `except Base` also catches every subclass of `Base` |
| **`BaseException`** | the parent of all exceptions, including `KeyboardInterrupt` and `SystemExit`, which are not errors |
| **`SystemExit`** | what `sys.exit()` raises to end the program |
| **exception attribute** | data on the exception, such as `e.code`, which code can check |
| **chaining** | translating one exception into another while keeping the original as its cause |
| **`__cause__`** | the original exception, set by `raise ... from e` |
| **`__context__`** | the exception being handled when another was raised without `from` |
| **`__suppress_context__`** | `True` after `from None`, which hides the cause |
| **note** | an extra line attached with `add_note`, printed under the message; kept in `__notes__` |
| **`ExceptionGroup`** | one exception carrying several, in its `exceptions` list (3.11+) |
| **`except*`** | handles the matching part of a group; several can run for one group |
| **port** | a number from 1 to 65535 identifying a network service |
| **validation** | checking every record and collecting all the problems |

### Python syntax and functions

| Name | What it does |
|---|---|
| `class AppError(Exception):` | a base exception for an application |
| `super().__init__(message)` | keeps the message, so `str(e)` still works |
| `except (KeyError, ValueError) as e:` | handles several types the same way |
| `raise ConfigError("...") from e` | raises the new error with `e` as its cause |
| `raise NewError() from None` | raises it with no cause shown |
| `e.add_note(text)` | attaches a note |
| `raise` (bare) | re-raises the same exception object |
| `raise ExceptionGroup("message", errors)` | raises several errors together |
| `except* ValueError as group:` | `group.exceptions` holds only the `ValueError`s |
| `try` / `except` / `else` / `finally` | the full statement: `else` runs only without an exception; `finally` always |
| `enumerate(rows)` | each row with its index, from 0 |
| `repr(e)`, `type(e).__name__` | an exception as code; its class name |

### Errors

| Error | Means |
|---|---|
| `KeyError` | a missing key, such as no `"port"` or no `"id"` |
| `ValueError` | a bad value, such as a port that is not a number, or a negative quantity |
| `OSError` | input/output problems, such as a failed connection |
| `ConfigError`, `NetworkError` | this lesson's own exceptions, both subclasses of `AppError` |
| `KeyboardInterrupt` | Ctrl+C |

---

Beginner lesson 10 covered raising and catching single errors. Larger
programs need more:

- errors organised so callers can catch exactly the ones they care about;
- low-level errors translated into meaningful ones, keeping the original;
- extra context attached on the way up;
- several errors reported together when several things fail at once.

Python has a tool for each, and this lesson goes through them in turn.

## Design an exception hierarchy

`except SomeError` also catches every **subclass** of `SomeError`. That
makes a family of exception classes useful. Libraries define one base
exception, and make all their specific errors subclasses of it. Callers can
then catch "anything from this library" or something specific:

```python
class PaymentError(Exception):
    """Base for everything this module raises."""

class CardDeclined(PaymentError):
    def __init__(self, message, code):
        super().__init__(message)
        self.code = code

class GatewayTimeout(PaymentError):
    pass

try:
    charge(card)
except CardDeclined as e:
    tell_user(e.code)
except PaymentError:
    retry_later()
```

This is a sketch: `charge`, `tell_user` and `retry_later` stand for real
code.

Python checks the `except` clauses from the top and runs the first that
matches. A declined card matches `CardDeclined` and the user is told the
reason. A gateway timeout is not a `CardDeclined`, but it is a
`PaymentError`, so the second clause catches it. Order matters: put the
specific classes before the general one. Otherwise the general clause
catches everything first.

A few rules for designing one:

- Subclass `Exception`, not `BaseException`. `BaseException` is also the
  parent of `KeyboardInterrupt` (Ctrl+C) and `SystemExit` (`sys.exit()`).
  Those are not errors and should not be caught by `except Exception`.
- Put useful data in attributes, not only in the message. `e.code` can be
  checked by code; text inside a message can only be read by a human.
- Call `super().__init__(message)` from a custom `__init__`, so that
  `str(e)` still gives the message.

```pycon
>>> class PaymentError(Exception):
...     pass
...
>>> class CardDeclined(PaymentError):
...     def __init__(self, message, code):
...         super().__init__(message)
...         self.code = code
...
>>> try:
...     raise CardDeclined("insufficient funds", code=51)
... except PaymentError as e:           # caught through its base class
...     print(type(e).__name__, str(e), e.code)
...
CardDeclined insufficient funds 51
```

> Try it: add a `GatewayTimeout(PaymentError)` and raise it in the same `try`.
> Predict what `e.code` does in the `print`.

::drill 1

## Chaining: raise ... from

A function that reads a config file might hit a `KeyError` or a
`ValueError` deep inside. Its callers should not have to know that; they
want a `ConfigError`. But throwing the original away would also throw away
the clue to what went wrong. `raise ... from` translates a low-level error
into your own, keeping the cause:

```python
try:
    port = int(config["port"])
except (KeyError, ValueError) as e:
    raise ConfigError("port missing or not a number") from e
```

An `except` clause can list several types in a tuple, as here, to handle
them the same way.

The traceback then shows both, the original first. They are joined by
Python's line "The above exception was the direct cause of the following
exception". In code, the original is on the new exception's `__cause__`
attribute:

```pycon
>>> class ConfigError(Exception):
...     pass
...
>>> def load(config):
...     try:
...         return int(config["port"])
...     except (KeyError, ValueError) as e:
...         raise ConfigError("port missing or not a number") from e
...
>>> try:
...     load({"port": "http"})
... except ConfigError as err:
...     print(repr(err.__cause__))
...
ValueError("invalid literal for int() with base 10: 'http'")
```

There are two other cases:

- `raise NewError() from None` hides the cause, for when it would only be
  noise. The traceback then shows only the new error, and
  `__suppress_context__` is set to `True` on it.
- Raising inside an `except` block *without* `from` still records the
  original, on `__context__`. The traceback then says "During handling of
  the above exception, another exception occurred". That suggests the
  second error was an accident while dealing with the first. `from e` says
  the translation was deliberate.

> Try it: call `load({})` inside the same `try`, and predict what
> `repr(err.__cause__)` prints this time.

::drill 2

## Notes

Sometimes you do not want to replace an exception, only to add context to
it as it passes up. The context might be a row of a file, a user, or a
request. Since
Python 3.11, `add_note(text)` attaches extra lines that are printed after
the exception's message in the traceback. A bare `raise` re-raises the very
same exception object:

```python
try:
    process(row)
except ValueError as e:
    e.add_note(f"while processing row {i}")
    raise
```

```pycon
>>> try:
...     try:
...         int("x")
...     except ValueError as e:
...         e.add_note("while processing row 7")
...         raise
... except ValueError as e:
...     print(e.__notes__)
...
['while processing row 7']
```

The notes are stored as a list in `__notes__`. The exception's type and
message are unchanged, so callers that catch `ValueError` still work.

::drill 3

## ExceptionGroup and except*

Sometimes several independent things fail at once: three fields of a form
are invalid, or two of five downloads failed. Raising only the first error
hides the others, and the user fixes one problem only to be told about the
next. `ExceptionGroup` (3.11+) carries them together, as one exception
holding a list:

```python
errors = []
for field in fields:
    try:
        validate(field)
    except ValueError as e:
        errors.append(e)
if errors:
    raise ExceptionGroup("invalid form", errors)
```

The group has a message of its own and an `exceptions` attribute with the
list. To handle a group, use `except*` (with a star) instead of `except`.
Each `except*` handles the matching **part** of a group. It receives a
smaller group containing only the exceptions of its type, while everything
else continues to the next `except*`. Whatever is left unhandled is
re-raised:

```python
try:
    run_all()
except* ValueError as group:
    print(len(group.exceptions), "bad values")
except* OSError as group:
    print("I/O problems:", group.exceptions)
```

```pycon
>>> try:
...     raise ExceptionGroup("several", [ValueError("a"), KeyError("b"), ValueError("c")])
... except* ValueError as group:
...     print("values:", len(group.exceptions))
... except* KeyError as group:
...     print("keys:", len(group.exceptions))
...
values: 2
keys: 1
```

Unlike ordinary `except`, *several* `except*` clauses can run for one
group, one per type present. `asyncio.TaskGroup`, from lesson 8, raises
this kind of group when tasks fail.

> Try it: remove the `except* KeyError` clause and predict what happens to
> the `KeyError`. Does the `values:` line still print?

::drill 4

## Optional: else and finally

A full `try` statement has four parts:

```python
try:
    conn = connect()
except OSError:
    log("could not connect")
else:
    use(conn)            # only if connect() did not raise; its errors skip the except
finally:
    cleanup()            # always, even after return or an uncaught exception
```

Why put `use(conn)` in `else` instead of at the end of the `try` block?
Because then an `OSError` raised by `use` itself is *not* caught by the
`except`, which is only meant for connection failures. A mistake in `use`
should surface as itself, not be reported as "could not connect".

That is the general rule: keep the `try` block as small as possible,
ideally one operation, so you only catch the errors you meant to. `finally`
runs however the statement is left: normally, by an exception, or even by a
`return` inside the `try`.

## Your turn

In `errors.py`, write three exception classes and four functions:

- `AppError(Exception)`, `ConfigError(AppError)` and
  `NetworkError(AppError)`. `NetworkError(message, retryable)` stores
  `retryable` as an attribute and keeps the message:
  `str(NetworkError("down", retryable=True))` returns `"down"`.
- `load_port(raw)` returns `int(raw["port"])` when it is between 1 and
  65535 inclusive. The value may be a string such as `"8080"` or already an
  `int`. A missing key or a value that is not a number raises `ConfigError`
  **chained from** the original `KeyError` or `ValueError`. An out-of-range
  number raises `ConfigError` with no cause (`from None`).
- `with_row_note(func, rows)` calls `func(row)` for each row. If a call
  raises, it adds the note `"row <index>"` to the exception, where index is
  the position in `rows` from 0, and re-raises it unchanged.
- `validate_all(records)` checks a list of dicts. Each needs an `"id"` key
  (else a `KeyError`) and a `"qty"` that is not negative (else a
  `ValueError`). Check every record for both problems, so a record with
  neither contributes two errors. Raise one
  `ExceptionGroup("validation failed", [...])` with every problem, or
  return `True` if there are none.
- `count_by_kind(records)` calls `validate_all` and uses `except*` to
  return `{"key": <number of KeyErrors>, "value": <number of ValueErrors>}`.
  Both are `0` when the records are all valid. A test checks that the
  source contains `except*`.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `except Base` catches every subclass: give a module one base exception
  and specific subclasses, and list the specific ones first.
- `raise New(...) from e` keeps the original on `__cause__`; `from None`
  hides it.
- `e.add_note(text)` adds context, and a bare `raise` re-raises the same
  exception.
- `ExceptionGroup(message, errors)` reports several errors at once; each
  `except*` handles the part of the group of its type.

Next: lesson 10, *Performance*, measures where time goes and speeds up
the slow parts.
