"""Pages for the programs that watch over the app. They need no login."""

import sqlalchemy as sa
from flask import Blueprint, current_app
from redis import Redis

from app import db

bp = Blueprint("health", __name__)


@bp.route("/healthz")
def healthz():
    """Is the process alive? It asks nothing else: a restart would not repair
    a database that is down."""
    return {"status": "ok"}


@bp.route("/readyz")
def readyz():
    """Can the app do its work? Then what it depends on has to answer."""
    checks = {"database": ask_database, "redis": ask_redis}
    found = {name: answers(name, check) for name, check in checks.items()}
    ready = all(found.values())
    parts = {name: "ok" if ok else "down" for name, ok in found.items()}
    return {"status": "ok" if ready else "down", **parts}, 200 if ready else 503


def answers(name, check):
    try:
        check()
        return True
    except Exception as e:
        # The reason goes to the log only: this page is open to everyone.
        current_app.logger.warning("%s is not answering: %s", name, type(e).__name__)
        return False


def ask_database():
    db.session.execute(sa.text("SELECT 1"))


def ask_redis():
    Redis.from_url(current_app.config["REDIS_URL"], socket_connect_timeout=2, socket_timeout=2).ping()
