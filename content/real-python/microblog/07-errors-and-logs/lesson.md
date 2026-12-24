---
title: "Microblog 7: error pages and logs"
summary: "A user reports a crash. You find the reason in the log and fix it. Then you give the app what it lacks: a log file and pages for errors."
order: 7
project: microblog
step: bug
files: [incident.txt, app/forms.py, app/errors.py, app/log.py, app/__init__.py, app/templates/404.html, app/static/500.html]
run: flask run --no-debug
hints:
  - "In `incident.txt`, look for ERROR lines near the time susan gives. The one at 03:04 is from another hour and another page. In the right traceback, read the last line, then the line with `/srv/microblog/app/`: that file is yours."
  - "The form must refuse the name before the database does. In `EditProfileForm`, add a method `validate_username(self, field)`, as `RegistrationForm` in `app/accounts.py` has. Your own name must stay allowed."
  - "The query for someone else with that name: `sa.select(User).where(User.username == field.data, User.id != current_user.id)`. When it finds a person, `raise ValidationError(\"Please use a different username.\")`."
  - "`app/errors.py` has two functions, with `@app.errorhandler(404)` and `@app.errorhandler(500)`. Each takes `error` and returns two values: `return render_template(\"404.html\", title=\"Not found\"), 404`. Import `errors` at the end of `app/__init__.py`. The one for 500 returns a text that was read from `app/static/500.html`, with `, 500`."
  - "The log: `handler = RotatingFileHandler(\"logs/microblog.log\", maxBytes=1_000_000, backupCount=3)`, `handler.setFormatter(logging.Formatter(\"%(asctime)s %(levelname)s %(message)s\"))`, `app.logger.addHandler(handler)`, `app.logger.setLevel(logging.INFO)`. Create the folder first."
---

## What you'll learn

Programs crash, and the person who sees it rarely knows why. This step begins
as such days do at work: a message from a user, and a log. You find the cause,
make the crash happen on your own machine, and repair it. Then you improve what
made the search hard.

After this step you can:

- find the one traceback that matters in a log, and read it;
- reproduce a bug before you fix it;
- keep a log file that does not grow forever;
- show visitors a page of your own when something breaks.

Builds on: step 5, *Logins*, and step 6, *Profile pages*.

This step covers a log for people to read. A log for programs comes with
step 16, *Run it like production*.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **incident** | something that went wrong for real users |
| **reproduce** | to make a bug happen again, on purpose |
| **constraint** | a rule the database enforces, such as "no two the same" |
| **log level** | how serious a log line is: INFO, WARNING or ERROR |
| **handler** | the part of Python's logging that decides where lines go |
| **rotate** | to put a full log file aside and begin a new one |

---

## Start with the report

Open `incident.txt`. It has a message from susan, and the server's log of that
day. Before you look at any code, write down what you know:

- What did she do, and on which page?
- What did she expect, and what did she get?
- When was it?
- What does work? She says it herself, and it narrows the search.

## Reading a traceback

The log has more than one traceback. The time and the page tell you which one
is hers. An error at another hour may be real, and not be this bug.

A traceback is the list of calls that led to the crash, the first call at the
start. Read it from the end:

1. **The last line** says what went wrong.
2. Then look for **your own files**. Most lines are from libraries. The bug is
   rarely there.
3. `The above exception was the direct cause of...` joins two tracebacks. One
   library caught an error and raised its own. The first one is often clearer.

> Try it: say in one sentence what the database refused, and why. Do this
> before you read on.

## Make it happen again

A bug you cannot repeat is a bug you cannot fix: you would never know whether
it is gone. So do what susan did, in your own app. You need two people, and
`seed.py` made some.

This step's **Run** uses `flask run --no-debug`. With debugging on, Flask lets
errors through to the terminal, and neither your error page nor your log would
see them. But then the app does not restart when you save. Stop it
with `Ctrl+C` and run it again.

## Two guards for one rule

`unique=True` did its work: there are never two people named mary. But a
database can only refuse. It cannot tell susan why, so she got a crash.

The registration form has both guards already. Compare it with the edit form,
and you see what is missing. One thing differs: a person who changes only
their text keeps their name, and that name is taken, by themselves.

This is how the form tells the two cases apart, in a shop where each product
has a code:

```python
def validate_code(self, field):
    query = sa.select(Product).where(Product.code == field.data, Product.id != self.product_id)
    if db.session.scalar(query):
        raise ValidationError("Another product has this code.")
```

Conditions in one `where`, with a comma between them, must all be true.

## Pages for errors

Visitors now see a bare "Internal Server Error". An **error handler** is a view
function for a status code:

```python
@app.errorhandler(403)
def forbidden(error):
    return render_template("403.html", title="Not allowed"), 403
```

The number at the end is the status code. Without it, the page would go out as
200, "all fine", and monitors and search engines would believe it.

The page for 404 can use the layout. The page for 500 is another matter. Your
layout asks who is logged in, and that asks the database. If the database is
what broke, the error page would crash as well.

Leaving out `{% extends %}` does not help. Flask-Login looks up the user each
time **any** template is rendered. So `500.html` is no template at all: it is
plain HTML in the folder `static`, and your code reads it once, at the start:

```python
from pathlib import Path

SORRY = (Path(__file__).parent / "static" / "sorry.html").read_text(encoding="utf-8")
```

A view function can return such a text as it is. The file has no `{{ }}`, so
its links are written out, such as `/static/style.css`.

Never show the error itself to visitors. It can hold names of tables, pieces
of data and paths on your server. That belongs in the log.

## A log file

`app.logger` is the app's own logger. Flask writes every crash to it. You
decide where the lines go, with a handler:

```python
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler("logs/shop.log", maxBytes=500_000, backupCount=2)
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
shop.logger.addHandler(handler)
shop.logger.setLevel(logging.INFO)
```

- `RotatingFileHandler` starts a new file when one is full, and keeps
  `backupCount` old ones. A log that only grows fills the disk one day, and
  then everything stops.
- The formatter puts the time and the level in front. You saw why they matter.
- `setLevel(logging.INFO)` lets normal messages through, not only problems.

A line when the app starts is worth having: `app.logger.info("Microblog
started")`. In the incident, such a line explains the crash at 03:04.

`.gitignore` leaves out `logs/`. Logs belong to a machine, not to the code.

## Your turn

- Find susan's crash in `incident.txt`, and make it happen in your app.
- `app/forms.py`: `EditProfileForm` refuses a name that someone else has, with
  the message `Please use a different username.` Keeping your own name works.
- `app/log.py`: a function that gives the app a log file,
  `logs/microblog.log`, with the time and the level on each line. It creates
  the folder when there is none, and logs `Microblog started`. Call it in
  `app/__init__.py`.
- `app/errors.py`: handlers for 404 and 500. Import the file at the end of
  `app/__init__.py`, with the others.
- `404.html` uses the layout and says `There is no such page`.
- `app/static/500.html` is plain HTML and says `Something went wrong`. The
  handler returns its text, without `render_template`.

To see your 500 page, put `1 / 0` in a view function, and look in
`logs/microblog.log` as well. Take it out again. Then press **Check**. You
pass when every test passes.

## Key points

- Match the report and the log by time and page, then read the traceback from
  its last line.
- Reproduce a bug first; it is fixed when the same steps work.
- The form explains a rule, and the database enforces it. You need both.
- An error page must not need what may be broken, and must not show the error.
- A log needs times, levels and a limit on its size.

Next: step 8, *Followers*, where people are connected to each other.
