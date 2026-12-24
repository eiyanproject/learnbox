"""Helpers for the checks of every Microblog step."""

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


@pytest.fixture
def site():
    """The learner's Flask app."""
    if not (ROOT / "app" / "__init__.py").exists():
        pytest.fail("There is no app/__init__.py yet.", pytrace=False)
    app = getattr(load("app"), "app", None)
    if app is None:
        pytest.fail("app/__init__.py has no variable `app` yet. Create it with Flask(__name__).", pytrace=False)
    app.config["TESTING"] = False
    app.config["PROPAGATE_EXCEPTIONS"] = False
    return app


@pytest.fixture
def client(site):
    """A browser without a screen. A page that crashes fails the test with the reason."""
    from flask import got_request_exception

    crash = []

    def remember(sender, exception, **_):
        crash.append(exception)

    browser = site.test_client()
    ask = browser.open

    def open_page(*args, **kwargs):
        crash.clear()
        response = ask(*args, **kwargs)
        if crash:
            r = response.request
            pytest.fail(f"{r.method} {r.path} crashed with {describe(crash[-1])}", pytrace=False)
        return response

    browser.open = open_page
    with got_request_exception.connected_to(remember, site):
        yield browser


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
    if not (ROOT / "migrations" / "env.py").exists():
        pytest.fail("There is no migrations folder yet. Run: flask db init", pytrace=False)
    if not list((ROOT / "migrations" / "versions").glob("*.py")):
        pytest.fail('There is no migration yet. Run: flask db migrate -m "users and posts"', pytrace=False)
    app = has("app", "app")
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
