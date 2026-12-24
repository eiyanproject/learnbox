---
title: "Microblog 11: blueprints"
summary: The app works, but its files have grown together. You give it a better shape without changing what it does.
order: 11
project: microblog
step: build
files: [app/__init__.py, microblog.py, app/errors.py, app/auth/__init__.py, app/auth/routes.py, app/auth/forms.py, app/main/__init__.py, app/main/routes.py, app/main/forms.py, app/accounts.py, app/social.py, app/passwords.py, app/log.py, seed.py]
remove: [app/routes.py, app/forms.py]
run: flask run
hints:
  - "Commit first. Then go one blueprint at a time, `errors` first: it is the smallest. In `app/errors.py`: `bp = Blueprint(\"errors\", __name__)` and `@bp.app_errorhandler(404)`. While `app` is still a global name, register it at the end of `app/__init__.py` with `app.register_blueprint(bp)`."
  - "`app/auth/__init__.py` makes `bp = Blueprint(\"auth\", __name__)` and imports `routes` on its last line. In `app/auth/routes.py`, `from app.auth import bp`, and each `@app.route` becomes `@bp.route`."
  - "Find every address that needs its new name: `grep -rn \"url_for(\" app`. `url_for('login')` becomes `url_for('auth.login')`, also in the templates, and `login_manager.login_view` is `\"auth.login\"`. `static` stays as it is."
  - "For whole-app hooks, a blueprint has other names: `before_request` becomes `@bp.before_app_request`, `context_processor` becomes `@bp.app_context_processor`. In view functions, `app.config` becomes `current_app.config`."
  - "`create_app(config_class=Config)` makes the `Flask` object, loads the settings, calls `db.init_app(app)`, `migrate.init_app(app, db)`, `login_manager.init_app(app)` and `start_log(app)`, imports and registers the blueprints, and returns the app. `microblog.py` has `app = create_app()`."
---

## What you'll learn

`app/routes.py` has pages about posts, profiles and everything else.
`accounts.py`, `social.py` and `passwords.py` each mix pages with the work
behind them. Every file imports `app`, so nothing can be used without the
whole. It works, and each new feature makes it harder to change.

Improving the shape of code without changing what it does is called
**refactoring**. It is a large part of real work, and it has a method.

After this step you can:

- split an app into blueprints;
- create the app in a function, with the settings you choose;
- move code in small steps, with a working app after each;
- use Git to keep that safe.

Builds on: all steps so far, above all step 1, *A page in the browser*, where
the circular import began.

This step covers the shape only. Nobody who uses the app should notice.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **refactoring** | changing the shape of code, and not what it does |
| **blueprint** | a group of routes that can be added to an app |
| **register** | to add a blueprint to an app |
| **app factory** | a function that makes and returns an app |
| **extension** | a library that connects to Flask, such as Flask-Login |
| **endpoint** | Flask's name for a route, now with its blueprint in front |
| **namespace** | a prefix that keeps equal names apart |

---

## The new shape

```text
microblog.py          app = create_app()
app/__init__.py       db, migrate, login_manager and create_app()
app/errors.py         blueprint "errors": the pages for 404 and 500
app/auth/             blueprint "auth": register, login, logout, reset
    __init__.py       makes bp
    routes.py         the view functions
    forms.py          their forms
app/main/             blueprint "main": all other pages
    __init__.py
    routes.py
    forms.py
app/models.py         the tables
app/accounts.py       set_password, find_user, ...    no pages any more
app/passwords.py      make_token, send_reset_mail, ...    no pages any more
app/social.py         Follow, follow, feed, ...    no pages any more
app/mail.py, log.py
```

There are two kinds of files now. Some answer requests: they read a form and
choose a page. Others do the work, and know nothing about pages. You can use
the second kind in a script, a test or an API. Step 15 does.

## A blueprint

A blueprint collects routes before there is an app:

```python
# shop/orders/__init__.py
from flask import Blueprint

bp = Blueprint("orders", __name__)

from shop.orders import routes
```

```python
# shop/orders/routes.py
from shop.orders import bp


@bp.route("/orders")
def show():
    ...
```

The last import is the trick from step 1 again, in a smaller place: `bp`
exists by the time `routes.py` asks for it.

The function's endpoint is now `orders.show`. The name of the blueprint is a
**namespace**: another blueprint can have a `show` too. So every `url_for`
needs the longer name. A missing one raises `BuildError` when the page is
opened, and the message names the endpoint it did not find.

Some hooks are for one blueprint only. For the whole app they have `app` in
their name: `before_app_request`, `app_context_processor`, `app_errorhandler`.

## The app in a function

Until now, importing the package created *the* app. There could be only one,
with one set of settings. With a function you can make as many as you like:

```python
db = SQLAlchemy()                       # not connected to any app yet


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    db.init_app(app)                    # connected now
    from shop.orders import bp as orders_bp
    app.register_blueprint(orders_bp)
    return app
```

The extensions stay outside, so that other files can import `db`. The
blueprints are imported inside, because their files import `db` from this one.

A test can now have an app of its own: `create_app(TestConfig)`.

There is no name `app` to import any more. Code that runs during a request
uses `current_app`, which is the app that is answering:

```python
from flask import current_app

size = current_app.config["POSTS_PER_PAGE"]
```

Outside a request, as in `seed.py`, take the app from `microblog.py`.

## What now happens twice

Code that ran once may run again with each `create_app()`. All apps of the
package share one logger. A second app would add a second handler, and then
each line stands in the log twice. `start_log` has to look first:

```python
if any(isinstance(h, RotatingFileHandler) for h in app.logger.handlers):
    return
```

## Small steps

Do not move everything and then see what is broken. This order keeps the app
working:

1. Commit. `git status` must be clean, so you can always go back.
2. `errors`, then `auth`, then `main`. After each: start the app, open its
   pages, commit.
3. `create_app()` comes last, when no file imports `app` any more.

`git mv app/routes.py app/main/routes.py` moves a file. `git diff` shows what
you changed since the last commit. `git restore <file>` takes a file back to
it.

These commands find what is left to change:

```bash
grep -rn "url_for(" app
grep -rn "import app" app seed.py
flask routes
```

`flask routes` lists each address with its endpoint. Save its output before
you begin, and compare at the end: the same addresses must be there.

> Try it: before you change anything, run `flask routes > /tmp/before.txt`.
> At the end, run it again and compare the two with `diff`.

## Your turn

Give the app the new shape:

- `create_app(config_class=Config)` in `app/__init__.py`, and
  `app = create_app()` in `microblog.py`. The package has no `app` any more.
- The blueprints `errors`, `auth` and `main`, with the pages as listed in the
  tree. Every address stays the same.
- `app/accounts.py`, `app/passwords.py` and `app/social.py` keep their
  functions. Their pages and forms move out. `mail.py` needs no change.
- `app/routes.py` and `app/forms.py` are gone at the end.
- `start_log` adds one handler, however many apps there are.
- `python seed.py` still works.

Press **Run**, then **Open app**, and click through every page. Then press
**Check**. You pass when every test passes: they visit each page, and look at
the new shape.

## Key points

- Refactoring changes the shape, not the behaviour. Work in small steps with a
  commit after each.
- A blueprint is a group of routes, and its name goes in front of each
  endpoint.
- `create_app()` makes an app with the settings you give it; `current_app` is
  the one that is answering.
- Keep the code that answers requests apart from the code that does the work.

Next: step 12, *Search*, where the database learns to read.
