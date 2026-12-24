"""Helpers for the checks of every Microblog step."""

import functools
import importlib
import os
import re
import sys
import traceback
from pathlib import Path

import pytest

SOCKET = "/run/postgresql"
CHECK_DB = "microblog_check"

# Set before the app is imported: a value that is already there wins over the
# .env file, so a check never touches the learner's own database.
os.environ["DATABASE_URL"] = f"postgresql+psycopg:///{CHECK_DB}?host={SOCKET}"
os.environ["SECRET_KEY"] = "only-for-the-checks"

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def load(name):
    """Import one of the learner's modules, or fail with the reason."""
    try:
        return importlib.import_module(name)
    except Exception as e:
        if isinstance(e, ModuleNotFoundError) and e.name == name:
            pytest.fail(f"There is no {name.replace('.', '/')}.py yet.", pytrace=False)
        pytest.fail(f"`import {name}` stopped with {describe(e)}", pytrace=False)


def describe(e):
    """An exception in one line, with the learner's own line that raised it."""
    mine = [f for f in traceback.extract_tb(e.__traceback__) if f.filename.startswith(str(ROOT)) and "learnbox_checks" not in f.filename]
    where = f" ({Path(mine[-1].filename).relative_to(ROOT)}, line {mine[-1].lineno})" if mine else ""
    return f"{type(e).__name__}: {str(e).splitlines()[0] if str(e) else 'no message'}{where}"


def has(module, name):
    """A name from one of the learner's modules, or a failure that says it is missing."""
    found = getattr(load(module), name, None)
    if found is None:
        pytest.fail(f"{module.replace('.', '/')}.py has no `{name}` yet.", pytrace=False)
    return found


def call(module, name, *args):
    """Call one of the learner's functions, or fail when it is unwritten."""
    try:
        return has(module, name)(*args)
    except NotImplementedError:
        pytest.fail(f"{name}() in {module.replace('.', '/')}.py is still to be written.", pytrace=False)


def flask_app():
    """The learner's Flask app: made in the package at first, by create_app() from step 11 on."""
    if not (ROOT / "app" / "__init__.py").exists():
        pytest.fail("There is no app/__init__.py yet.", pytrace=False)
    package = load("app")
    if hasattr(package, "create_app"):
        return has("microblog", "app")
    app = getattr(package, "app", None)
    if app is None:
        pytest.fail("app/__init__.py has no variable `app` yet. Create it with Flask(__name__).", pytrace=False)
    return app


@pytest.fixture
def site():
    """The learner's Flask app."""
    app = flask_app()
    app.config["TESTING"] = False
    app.config["PROPAGATE_EXCEPTIONS"] = False
    return app


@pytest.fixture
def browsers(site):
    """Makes browsers without a screen, each with its own cookies. A page that
    crashes fails the test with the reason."""
    from flask import g, got_request_exception, has_app_context

    crash = []

    def remember(sender, exception, **_):
        crash.append(exception)

    def between_requests():
        """The db fixture keeps one app context open. Outside a test each
        request has its own: nobody is logged in from the one before, and
        what was not committed is gone."""
        if has_app_context():
            for name in list(g):  # who is logged in, the CSRF token, ...
                g.pop(name)
            if "sqlalchemy" in site.extensions:
                site.extensions["sqlalchemy"].session.rollback()

    def make():
        browser = site.test_client()
        ask = browser.open

        def open_page(*args, **kwargs):
            crash.clear()
            between_requests()
            response = ask(*args, **kwargs)
            between_requests()
            if crash:
                r = response.request
                if isinstance(crash[-1], NotImplementedError):
                    pytest.fail(f"{r.method} {r.path} needs a function that is still to be written: {crash[-1]}", pytrace=False)
                pytest.fail(f"{r.method} {r.path} crashed with {describe(crash[-1])}", pytrace=False)
            return response

        browser.open = open_page
        return browser

    with got_request_exception.connected_to(remember, site):
        yield make


@pytest.fixture
def client(browsers):
    return browsers()


def page(client, path, **more):
    """GET a page that has to work, and return its text."""
    r = client.get(path, **more)
    assert r.status_code != 404, f"GET {path} answered 404, not found. Is there a route for it?"
    assert r.status_code == 200, f"GET {path} answered {r.status_code}, expected a page (200)."
    return r.text


def token(html):
    """The hidden CSRF token of a form."""
    tag = re.search(r'<input[^>]*name="csrf_token"[^>]*>', html)
    value = tag and re.search(r'value="([^"]+)"', tag.group())
    assert value, "The form has no hidden csrf_token field. Put {{ form.hidden_tag() }} inside <form>."
    return value.group(1)


def submit(client, path, follow=False, **fields):
    """Fill in and send the form on a page, the way a browser does."""
    fields["csrf_token"] = token(page(client, path))
    return client.post(path, data=fields, follow_redirects=follow)


@pytest.fixture(scope="session")
def tables():
    """An empty database, built with the learner's own migrations."""
    import psycopg

    try:
        admin = psycopg.connect(host=SOCKET, dbname="postgres", autocommit=True)
    except psycopg.OperationalError as e:
        pytest.fail(f"PostgreSQL is not answering, so this could not be checked: {e}", pytrace=False)
    with admin:
        admin.execute(f"DROP DATABASE IF EXISTS {CHECK_DB} WITH (FORCE)")
        admin.execute(f"CREATE DATABASE {CHECK_DB}")
        # Nobody needs this database after a crash, and it is much faster this way.
        admin.execute(f"ALTER DATABASE {CHECK_DB} SET synchronous_commit = off")
    if not (ROOT / "migrations" / "env.py").exists():
        pytest.fail("There is no migrations folder yet. Run: flask db init", pytrace=False)
    if not list((ROOT / "migrations" / "versions").glob("*.py")):
        pytest.fail('There is no migration yet. Run: flask db migrate -m "users and posts"', pytrace=False)
    app = flask_app()
    import flask_migrate

    with app.app_context():
        try:
            flask_migrate.upgrade(directory=str(ROOT / "migrations"))
        except (Exception, SystemExit) as e:
            pytest.fail(f"`flask db upgrade` stopped on an empty database with {type(e).__name__}: {e}", pytrace=False)
        try:
            flask_migrate.check(directory=str(ROOT / "migrations"))
        except (Exception, SystemExit):
            pytest.fail("The models changed after the last migration. Run: flask db migrate, then flask db upgrade", pytrace=False)
    # Alembic sets up logging for a command of its own, and mutes the app's.
    app.logger.disabled = False
    return app


@pytest.fixture
def db(tables):
    """The learner's db object, with every table empty."""
    db = has("app", "db")
    with tables.app_context():
        names = ", ".join(f'"{t.name}"' for t in db.metadata.sorted_tables)
        if names:
            import sqlalchemy as sa

            db.session.execute(sa.text(f"TRUNCATE {names} RESTART IDENTITY CASCADE"))
            db.session.commit()
        yield db
        db.session.rollback()


# ---------- for the steps after the logins ----------

PASSWORD = "correct horse battery"


@functools.cache
def password_hash():
    """Slow on purpose, so it is worked out once."""
    from werkzeug.security import generate_password_hash

    return generate_password_hash(PASSWORD)


def make_user(db, name, **more):
    """Save an account with the password PASSWORD, and return the user."""
    User = has("app.models", "User")
    for column in more:
        if not hasattr(User, column):
            pytest.fail(f"The User model has no {column} column yet.", pytrace=False)
    user = User(username=name, email=f"{name}@example.com", password_hash=password_hash(), **more)
    db.session.add(user)
    db.session.commit()
    return user


def write_post(db, author, body, when=None):
    """Save a post. when is a datetime; without it, the model fills in now."""
    Post = has("app.models", "Post")
    post = Post(user_id=author.id, body=body, **({"timestamp": when} if when else {}))
    db.session.add(post)
    db.session.commit()
    return post


def log_in(client, name, password=PASSWORD):
    r = submit(client, "/login", username=name, password=password)
    assert r.status_code == 302 and "/login" not in r.location, f"Logging in as {name} did not work. Check step 5 again."
    return client
