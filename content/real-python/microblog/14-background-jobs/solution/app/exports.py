"""Exports: all your posts in one file, by mail.

Collecting them can take long, so the page does not do it. It puts a job in a
queue in Redis. worker.py, a program of its own, takes jobs out and runs them.
"""

import json
import uuid
from datetime import datetime, timezone

import sqlalchemy as sa
import sqlalchemy.orm as so
from flask import Blueprint, current_app, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from flask_wtf import FlaskForm
from redis import Redis
from redis.exceptions import RedisError
from rq import Queue, get_current_job

from app import db
from app.mail import send_mail
from app.models import Post, User

bp = Blueprint("exports", __name__)


class Export(db.Model):
    """One export. Its id is the id of the job that does the work."""

    id: so.Mapped[str] = so.mapped_column(sa.String(36), primary_key=True)
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    created: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    # waiting, running, done or failed
    status: so.Mapped[str] = so.mapped_column(sa.String(10), default="waiting")


def queue():
    """The queue of this app. It has the name of the database, so two copies of
    the app on one machine never take each other's jobs."""
    return Queue(db.engine.url.database, connection=Redis.from_url(current_app.config["REDIS_URL"]))


def start_export(user):
    """Put an export of the user's posts in the queue. The page calls this."""
    # The row comes first, with an id of our own. The worker may start the
    # moment the job is in the queue, and it looks for the row.
    export = Export(id=str(uuid.uuid4()), user_id=user.id)
    db.session.add(export)
    db.session.commit()
    try:
        queue().enqueue(export_posts, user.id, job_id=export.id)
    except RedisError:
        set_status(export, "failed")
        raise


def set_status(export, status):
    export.status = status
    db.session.commit()


def export_posts(user_id):
    """The job itself. This runs in the worker, not in the web app."""
    job = get_current_job()
    export = db.session.get(Export, job.id)
    set_status(export, "running")
    try:
        user = db.session.get(User, user_id)
        query = sa.select(Post).where(Post.user_id == user_id).order_by(Post.timestamp, Post.id)
        posts = [{"body": p.body, "timestamp": p.timestamp.isoformat()} for p in db.session.scalars(query)]
        send_mail(
            user.email,
            "Your posts",
            f"Hi {user.username},\n\nyour posts are in the file posts.json.\n",
            attachments=[("posts.json", json.dumps(posts, indent=2, ensure_ascii=False))],
        )
    except Exception:
        db.session.rollback()
        set_status(export, "failed")
        raise  # the worker writes the traceback
    set_status(export, "done")


class ExportForm(FlaskForm):
    """Nothing to fill in: it is here for its hidden CSRF token."""


@bp.route("/exports", methods=["GET", "POST"])
@login_required
def exports():
    form = ExportForm()
    if form.validate_on_submit():
        try:
            start_export(current_user)
            flash("Your export has begun. You get a mail when it is ready.")
        except RedisError:
            current_app.logger.exception("Redis is not answering")
            flash("Exports do not work at the moment. Try again later.")
        return redirect(url_for("exports.exports"))
    query = sa.select(Export).where(Export.user_id == current_user.id).order_by(Export.created.desc())
    found = db.session.scalars(query).all()
    return render_template("exports.html", title="Exports", form=form, exports=found)
