"""Following people: who follows whom, and whose posts you see."""

import sqlalchemy as sa
import sqlalchemy.orm as so
from flask import abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from flask_wtf import FlaskForm

from app import app, db
from app.accounts import find_user
from app.models import Post, User


class Follow(db.Model):
    """One row: the person follower_id follows the person followed_id.

    The two columns together are the primary key, so the database refuses the
    same pair twice.
    """

    follower_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), primary_key=True)
    followed_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), primary_key=True, index=True)


def is_following(user, other):
    """Return True if user follows other, and False if not.

    db.session.get(Follow, (a, b)) finds a row by its two-part primary key, in
    the order of the columns. It returns None when there is no such row.
    """
    return db.session.get(Follow, (user.id, other.id)) is not None


def follow(user, other):
    """Make user follow other, and commit.

    Do nothing when the two are the same person, or when user follows other
    already.
    """
    if user.id == other.id or is_following(user, other):
        return
    db.session.add(Follow(follower_id=user.id, followed_id=other.id))
    db.session.commit()


def unfollow(user, other):
    """Make user stop following other, and commit.

    Do nothing when user does not follow other. db.session.delete(row) removes
    a row.
    """
    row = db.session.get(Follow, (user.id, other.id))
    if row is not None:
        db.session.delete(row)
        db.session.commit()


def count_followers(user):
    """Return how many people follow user."""
    query = sa.select(sa.func.count()).select_from(Follow).where(Follow.followed_id == user.id)
    return db.session.scalar(query)


def count_following(user):
    """Return how many people user follows."""
    query = sa.select(sa.func.count()).select_from(Follow).where(Follow.follower_id == user.id)
    return db.session.scalar(query)


def followers_of(user):
    """Return a list of the people (User objects) who follow user, by username.

    This needs both tables: Follow knows who follows whom, User has the names.
    """
    query = (
        sa.select(User)
        .join(Follow, Follow.follower_id == User.id)
        .where(Follow.followed_id == user.id)
        .order_by(User.username)
    )
    return db.session.scalars(query).all()


def feed(user):
    """Return a query, not a list, for the posts on user's home page.

    These are the posts of everyone user follows, and user's own. Each post is
    there once. The newest comes first; of two posts with the same time, the
    one with the higher id comes first.
    """
    # "Is the author one of these?" asks once per post. A join would give one
    # row per follower, and with it the same post several times.
    followed = sa.select(Follow.followed_id).where(Follow.follower_id == user.id)
    return (
        sa.select(Post)
        .where(sa.or_(Post.user_id == user.id, Post.user_id.in_(followed)))
        .order_by(Post.timestamp.desc(), Post.id.desc())
    )


class FollowForm(FlaskForm):
    """Nothing to fill in: it is here for its hidden CSRF token."""


@app.context_processor
def for_templates():
    """Names that every template may use."""
    return {
        "FollowForm": FollowForm,
        "is_following": is_following,
        "count_followers": count_followers,
        "count_following": count_following,
    }


# POST, not GET: these change something. A browser may load a link ahead of
# time, and another site can put your address in a picture.


@app.route("/follow/<username>", methods=["POST"])
@login_required
def follow_user(username):
    other = find_user(username) or abort(404)
    if FollowForm().validate_on_submit():
        follow(current_user, other)
        flash(f"You follow {username}.")
    return redirect(url_for("user", username=username))


@app.route("/unfollow/<username>", methods=["POST"])
@login_required
def unfollow_user(username):
    other = find_user(username) or abort(404)
    if FollowForm().validate_on_submit():
        unfollow(current_user, other)
        flash(f"You no longer follow {username}.")
    return redirect(url_for("user", username=username))


@app.route("/user/<username>/followers")
@login_required
def followers(username):
    person = find_user(username) or abort(404)
    title = f"Followers of {username}"
    return render_template("followers.html", title=title, user=person, people=followers_of(person))
