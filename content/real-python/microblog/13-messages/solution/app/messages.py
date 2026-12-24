"""Private messages between two people, and the number of unread ones."""

from datetime import datetime, timezone

import sqlalchemy as sa
import sqlalchemy.orm as so
from flask import Blueprint, abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from flask_wtf import FlaskForm
from wtforms import SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length

from app import db
from app.accounts import find_user
from app.models import User

bp = Blueprint("messages", __name__)


class Message(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    sender_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    recipient_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    body: so.Mapped[str] = so.mapped_column(sa.String(500))
    timestamp: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    # Empty until the recipient opens the message.
    read_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True))

    # Two foreign keys lead to the same table, so each side says which is its own.
    sender: so.Mapped[User] = so.relationship(foreign_keys=sender_id)
    recipient: so.Mapped[User] = so.relationship(foreign_keys=recipient_id)


def send_message(sender, recipient, body):
    """Save a message from sender to recipient, and return it."""
    message = Message(sender_id=sender.id, recipient_id=recipient.id, body=body)
    db.session.add(message)
    db.session.commit()
    return message


def inbox(user):
    """Return a query for the messages sent to user.

    The newest comes first; of two with the same time, the higher id.
    """
    return (
        sa.select(Message)
        .where(Message.recipient_id == user.id)
        .order_by(Message.timestamp.desc(), Message.id.desc())
    )


def unread_count(user):
    """Return how many messages to user have not been read.

    Let the database count: every page shows this number.
    """
    query = (
        sa.select(sa.func.count())
        .select_from(Message)
        .where(Message.recipient_id == user.id, Message.read_at.is_(None))
    )
    return db.session.scalar(query)


def find_message(user, message_id):
    """Return the message with this id if user may read it, and None if not.

    Only the sender and the recipient may. A message that does not exist gives
    None too: a stranger cannot tell the two cases apart.
    """
    message = db.session.get(Message, message_id)
    if message is None or user.id not in (message.sender_id, message.recipient_id):
        return None
    return message


def mark_read(user, message):
    """Set read_at to the time now, and commit.

    Do nothing when user is not the recipient, or when the message was read
    before: read_at keeps the first time.
    """
    if message.recipient_id != user.id or message.read_at is not None:
        return
    message.read_at = datetime.now(timezone.utc)
    db.session.commit()


class MessageForm(FlaskForm):
    body = TextAreaField("Message", validators=[DataRequired(), Length(max=500)])
    submit = SubmitField("Send")


@bp.app_context_processor
def for_templates():
    return {"unread_count": unread_count}


@bp.route("/messages")
@login_required
def messages():
    found = db.session.scalars(inbox(current_user)).all()
    return render_template("messages.html", title="Messages", messages=found)


@bp.route("/messages/<int:message_id>")
@login_required
def message(message_id):
    found = find_message(current_user, message_id) or abort(404)
    mark_read(current_user, found)
    return render_template("message.html", title="Message", message=found)


@bp.route("/messages/unread")
@login_required
def unread():
    """For static/notify.js, which asks every ten seconds."""
    return {"unread": unread_count(current_user)}


@bp.route("/send_message/<username>", methods=["GET", "POST"])
@login_required
def send(username):
    recipient = find_user(username) or abort(404)
    form = MessageForm()
    if form.validate_on_submit():
        send_message(current_user, recipient, form.body.data)
        flash("Your message is sent.")
        return redirect(url_for("main.user", username=username))
    return render_template("send_message.html", title="New message", form=form, recipient=recipient)
