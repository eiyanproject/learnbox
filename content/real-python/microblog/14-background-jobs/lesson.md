---
title: "Microblog 14: background jobs"
summary: Exports run in a second program, fed by a queue. A library was upgraded, and now they crash. Behind the first bug wait two more.
order: 14
project: microblog
step: bug
files: [app/exports.py, worker.py, config.py, app/__init__.py, app/templates/user.html, app/templates/exports.html, requirements.txt]
run: flask run --no-debug
hints:
  - "Connect first: `REDIS_URL = os.environ.get(\"REDIS_URL\") or \"unix:///run/redis/redis-server.sock\"` in `Config`, the blueprint `exports` in `create_app()`, and a migration. Then press the button and read the last line of the traceback."
  - "What does a job have, if not `get_id()`? In `flask shell`: `from rq.job import Job`, then `[n for n in dir(Job) if \"id\" in n]`. It is an attribute now, so it has no brackets."
  - "The same call is in `export_posts`. That code runs in the worker, so its traceback is in the worker's terminal, and the page only says `waiting`. `grep -n get_id app/exports.py` finds both. Restart `worker.py` after the change."
  - "For the race: make the id yourself, `export = Export(id=str(uuid.uuid4()), user_id=user.id)`, then add and commit, and only then `queue().enqueue(export_posts, user.id, job_id=export.id)`."
  - "With Redis down, `enqueue` raises after the row was saved. Put `try:` around it, and `except RedisError:` with `set_status(export, \"failed\")` and then `raise`, so that the view function still gives its message."
---

## What you'll learn

Some work takes too long for a page: a big export, a thousand mails, a video.
Web apps hand it to a second program and answer at once. Two programs that work
together also bring a kind of bug you have not met: one that depends on which
of them is faster.

This happened to the real Microblog too. Its code calls a method that a new
version of the library RQ no longer has.

After this step you can:

- move slow work into a queue and a worker;
- find out what changed when an upgrade breaks something;
- debug a program that has no page;
- recognise a race between two programs, and close it.

Builds on: step 7, *Error pages and logs*, and step 10, *Password reset*,
which brought `send_mail`.

This step covers one queue with one worker. It does not cover jobs that run at
fixed times.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **job** | a piece of work: a function to call, with its arguments |
| **queue** | the jobs that wait, the oldest first |
| **worker** | a program that takes jobs from a queue and runs them |
| **Redis** | a small, fast store in memory; here it holds the queue |
| **RQ** | the Python library that puts jobs in Redis and runs them |
| **race condition** | a bug that shows only when one of two things happens first |
| **changelog** | the list of what is different in each version of a library |

---

## Why a second program

While a view function works, the browser waits. After some seconds people
press the button again, and after half a minute the server gives up. So the
page only writes down what is to be done:

```text
browser        web app              Redis            worker.py
   | POST        |                    |                  |
   | ----------> | put a job in ----> | [export_posts]   |
   | <---------- | "it has begun"     | ---------------> | takes it out
   |             |                    |                  | reads the posts
   |  GET        |                    |                  | sends the mail
   | ----------> | reads the row <--- the database <---- | status = done
```

The web app and the worker are two processes. They share no variables. What
one knows, the other can only learn through Redis or the database. That is why
there is a table `Export` with a `status`.

With RQ, a job is a function and its arguments:

```python
from redis import Redis
from rq import Queue

queue = Queue("kitchen", connection=Redis())
queue.enqueue(bake, "bread", minutes=40)    # returns at once
```

The worker imports the same code and calls `bake("bread", minutes=40)`. Hand
over ids and texts, not database objects: those belong to one process.

## The ticket

> Since last week's update nobody can export their posts. The button gives
> "Something went wrong". Nothing about exports was changed. We only installed
> the newest libraries.

Connect the file, run the app, and press the button. You know how to go on
from step 7: the last line of the traceback, then your own file.

## When an upgrade breaks things

The code is the same, and it worked. So the library is different. Three ways
to find out how:

- **Ask the object.** `dir(thing)` lists all its names. Filter them for a part
  of the word you miss.
- **Ask which version you have.** `pip list` shows it. The code was written
  for another.
- **Read the changelog.** Each serious library has one, usually on GitHub. The
  first number of a version goes up when something old stops working. Search it
  for the name in your traceback.

> Try it: find RQ's changelog, and the version that removed this method. How
> long before that was the new way already there?

## A program without a page

Fix the call, and press again. The page is happy: *Your export has begun*. No
mail comes. The status says `waiting`.

Start the worker, in a second terminal:

```bash
python worker.py
```

Its errors are in **its** terminal. No visitor sees them, and neither does the
web app's log. This is how background jobs fail in real life: in silence. When
something never finishes, look at the worker first.

Two things to know:

- The worker does not notice changed code. Stop it with `Ctrl+C` and start it
  again after each fix.
- A job that failed is not tried again by itself. Press the button once more.

## Which one is faster?

Now it works. Or does it? Read `start_export` line by line, and suppose the
worker is very fast:

```text
web app:   put the job in the queue
worker:                               take the job, look for the row
web app:   save the row
```

The worker finds no row, and fails. The web app then saves a row that says
`waiting`, and nobody will ever change it. On your machine this may happen
once in a thousand times, and never while you look. This is a **race
condition**.

You cannot fix a race by hoping, nor by waiting a moment. You fix it by the
order: what the other program needs must be there **before** you tell it to
start. So save the row first.

But the row needs the id of the job, and there is no job yet. The way out:
choose the id yourself. `uuid.uuid4()` gives a random one that nobody else has,
and RQ takes it as `job_id=`.

## What if the first half works and the second does not?

The new order has a hole of its own. The row is saved, and then Redis does not
answer. Again there is a row that waits forever. So catch the error, set the
status to `failed`, and raise it again: the view function has a message for
the visitor.

Look for this wherever code changes two places. Ask what is left behind when
it stops between them.

## Your turn

Connect the file:

- `config.py`: `REDIS_URL`, from the environment, or
  `unix:///run/redis/redis-server.sock` when it is not set.
- `app/__init__.py`: register the blueprint `exports` of `app/exports.py`.
- Make a migration, read it and run it.
- `user.html`: on your own profile, a link to `exports.exports`.
- `requirements.txt`: add `redis` and `rq`. On this machine they are installed.

Then repair `app/exports.py`:

- Find the crash behind the button, and the same mistake in the worker.
- Close the race: the row is saved before the job is in the queue.
- With Redis down, no export stays on `waiting`.

Start the app with **Run**, and `python worker.py` in a second terminal. Press
the button until a mail with your posts lies in `outbox/`. Then press
**Check**. You pass when every test passes. The tests run their own worker.

## Key points

- Slow work goes into a queue, and a second program does it.
- After an upgrade, ask the object, the version and the changelog.
- A worker fails in silence: look at its own output.
- Close a race by the order: first what the other needs, then the signal.
- When two places change, think of what is left when it stops between them.

Next: step 15, *A JSON API*, where other programs use your app.
