---
title: "Microblog 16: run it like production"
summary: The development server was for building. Now the app runs as it would on a real server, and tells others how it is doing.
order: 16
project: microblog
step: build
files: [gunicorn.conf.py, config.py, app/__init__.py, app/health.py, app/log.py, .env, requirements.txt]
run: gunicorn microblog:app
hints:
  - "In `config.py`: `PRODUCTION = os.environ.get(\"APP_ENV\") == \"production\"`, and `SECRET_KEY = os.environ.get(\"SECRET_KEY\") or (None if PRODUCTION else \"only-for-development\")`. In `create_app()`, after the settings: `if not app.config[\"SECRET_KEY\"]: raise RuntimeError(...)`."
  - "`gunicorn.conf.py` is Python: `bind = \"0.0.0.0:5000\"`, `workers = 2`, `threads = 4`. gunicorn reads it by itself."
  - "`/readyz` tries `db.session.execute(sa.text(\"SELECT 1\"))` and `Redis.from_url(...).ping()`, each in its own `try`. When one raises, the answer is 503. Give Redis `socket_connect_timeout=2`."
  - "A formatter is a class with one method: `class JsonFormatter(logging.Formatter)` with `def format(self, record)`, which returns `json.dumps({...})`. The text is `record.getMessage()`, the level `record.levelname.lower()`. When `record.exc_info` is set, add `self.formatException(record.exc_info)`."
  - "One line per request: `@app.after_request` on a function that takes `response` and returns it. The route is `request.url_rule.rule if request.url_rule else \"none\"`. Extra fields travel with `app.logger.info(\"request\", extra={\"fields\": {...}})`, and the formatter reads `getattr(record, \"fields\", {})`."
---

## What you'll learn

Since step 1, Flask has warned you: *This is a development server. Do not use
it in a production deployment.* This step answers it. The app stays the same,
and what is around it changes: the server that runs it, its settings, and what
it tells the people who look after it.

After this step you can:

- run a Python web app in a real server;
- let an app refuse to start with dangerous settings;
- tell "alive" from "ready";
- write logs that programs can search, without secrets in them.

Builds on: step 7, *Error pages and logs*, step 11, *Blueprints*, and step 14,
*Background jobs*.

This step covers the app itself. It does not cover the web server in front of
it, HTTPS or containers.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **production** | where real people use the app |
| **gunicorn** | a server that runs Python web apps |
| **WSGI** | the agreed way for a server to call a Python web app |
| **process** | a running program with its own memory |
| **thread** | one of several lines of work inside a process |
| **liveness** | is the process alive? |
| **readiness** | can it do its work right now? |
| **standard output** | where a program prints; often called stdout |
| **deployment** | bringing a new version to where people use it |

---

## A real server

`flask run` is made for one person who is building. It is slow and hardly
protected against strange requests. **gunicorn** is made for many people:

```bash
gunicorn microblog:app
```

`microblog:app` means: in the module `microblog`, the name `app`. This works
for every Python web framework, because they all follow one agreement,
**WSGI**.

gunicorn starts several **processes** with your app, its workers. When one
crashes or gets stuck, the others go on answering, and a new one takes its
place. Each can handle a few requests at once, with **threads**.

The settings go in `gunicorn.conf.py`. It is a Python file, and gunicorn reads
it when it stands in the folder:

```python
bind = "0.0.0.0:8080"
workers = 3
threads = 2
timeout = 30
```

Several processes share no variables. A counter in a global name would count
in each of them alone. What all must know belongs in the database or in Redis.
You learned this in step 14, and it now holds for the web app too.

## Settings that protect

Your `SECRET_KEY` has a second value for development, and that value is in the
code. On a real server it would be a disaster: everyone who has read the code
could sign a session, and be anyone.

A warning would be overlooked. So in production the app **refuses to start**:

```python
if not app.config["SECRET_KEY"]:
    raise RuntimeError("Set SECRET_KEY.")
```

One setting says where the app runs: `APP_ENV=production`. Make a key with
Python and put both in `.env`:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Two more settings close holes:

- **`TRUSTED_HOSTS`**. The link in your mails begins with the name from the
  request, and a request can claim any name. An attacker asks for a new
  password for you, under the name of their own site. You get a real mail with
  a link to them, and your token with it. With a list of allowed names, Flask
  answers 400 to all others.
- **`SESSION_COOKIE_SAMESITE = "Lax"`**. The browser then keeps the cookie to
  itself when another site sends a form to yours.

## Alive or ready?

Programs watch over other programs. They ask an address every few seconds. Two
questions are worth asking, and they are not the same:

| Address | Question | When not |
|---|---|---|
| `/healthz` | Is the process alive? | restart it |
| `/readyz` | Can it do its work? | send no one there for now |

Suppose the database is down. The app is alive, but not ready. If `/healthz`
asked the database, every copy of the app would be restarted, again and again,
and that repairs nothing. So `/healthz` asks nothing at all.

`/readyz` tries what the app needs: a tiny query, and a `ping` to Redis. If
something does not answer, the status is **503**, "not at the moment".

Both are open to everyone, so they say *what* is down and not *why*. The
reason goes to the log.

## Logs for programs

On your machine, you read the log. On a server, a program collects the logs of
all apps, and people search them. Two things change:

**Where they go.** Not into a file, but to **standard output**. The system
that runs the app collects it. Then no file can fill the disk, and all apps
do it alike.

**How they look.** One line of JSON for each event:

```json
{"ts": "2026-12-24T10:12:01+00:00", "level": "info", "msg": "request", "svc": "microblog", "method": "GET", "route": "/user/<username>", "status": 200, "ms": 12.4}
```

Now a program can answer "which route is slow?" or "show me every 500 since
nine". `svc` says which app it was.

A traceback has many lines. In JSON its line breaks become `\n`, so the whole
crash is one event. Nobody has to guess where it ends.

Flask has a handler of its own, which prints to the terminal in another form.
In production it would write every line a second time. Take it away with
`app.logger.removeHandler(default_handler)`; the name comes from
`flask.logging`.

You decide the form with a **formatter**:

```python
class ShoutingFormatter(logging.Formatter):
    def format(self, record):
        return record.getMessage().upper()
```

## What must not be in a log

Look at the field `route`: `/user/<username>`, the rule, and not the address
that was asked for. There are two reasons:

- You want one number for the profile page, not one for each person.
- Think of `/reset_password/<token>`. The full address holds a token that
  opens an account, and many people can read logs.

The same goes for passwords, cookies and the header `Authorization`. When you
write a log line, imagine it on a screen in a meeting.

## Bringing out a new version

For an app like this, the order is:

1. get the new code, and install `requirements.txt`;
2. `flask db upgrade`, so that the tables fit;
3. restart the app **and** the worker;
4. ask `/readyz`.

`Ctrl+C`, or the signal TERM on a server, lets gunicorn finish the requests it
has before it stops.

> Try it: run the app with **Run** and write some posts. In a second terminal,
> find a worker with `ps aux | grep gunicorn`, stop it with `kill`, and keep
> clicking. What does the first terminal say?

## Your turn

- `gunicorn.conf.py`: port 5000 on all addresses, and at least 2 workers.
  `requirements.txt` gets `gunicorn`.
- `config.py`:
  - `SECRET_KEY` has a second value only when `APP_ENV` is not `production`;
  - `TRUSTED_HOSTS` is a list, from an environment variable with commas, or
    `None` when it is not set;
  - `SESSION_COOKIE_SAMESITE`.
- `create_app()` raises a `RuntimeError` that names `SECRET_KEY` when there is
  none.
- `app/health.py`: a blueprint with `/healthz`, which answers
  `{"status": "ok"}`, and `/readyz`, which answers
  `{"status": "ok", "database": "ok", "redis": "ok"}`. When something is down,
  it says `"down"` there and in `status`, with 503.
- `app/log.py`: with `APP_ENV=production`, the log goes to standard output, as
  one line of JSON for each event with `ts`, `level`, `msg` and `svc`. There is
  one line for each request with `method`, `route` (or `"none"`), `status` and
  `ms`. On your own machine, the file stays as it was.

Put `APP_ENV=production`, your `SECRET_KEY` and `TRUSTED_HOSTS` in `.env`. The
last one is the name or number in the address you open the app with. Press
**Run**, then **Open app**, and read the log. Then press **Check**. You pass
when every test passes.

## Key points

- gunicorn runs several copies of the app, and replaces those that fail.
- An app with dangerous settings must not start.
- `/healthz` asks whether the process lives, `/readyz` whether it can work.
- Logs go to standard output as JSON, with the route and never with a secret.
- Migrate first, then restart the app and the worker.

You built a whole web app: 16 steps, one codebase. The next project turns this
around: you join an app that others wrote.
