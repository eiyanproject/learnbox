from datetime import datetime, timezone

import sqlalchemy as sa
import sqlalchemy.orm as so
from flask_login import UserMixin
from sqlalchemy.dialects.postgresql import TSVECTOR

from app import db


class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), unique=True)
    # Empty for the users that were there before passwords.
    password_hash: so.Mapped[str | None] = so.mapped_column(sa.String(256))
    # Both may be empty: the rows that are there already have no value for them.
    about_me: so.Mapped[str | None] = so.mapped_column(sa.String(140))
    last_seen: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True))

    posts: so.Mapped[list["Post"]] = so.relationship(back_populates="author")

    def __repr__(self):
        return f"<User {self.username}>"


class Post(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    body: so.Mapped[str] = so.mapped_column(sa.String(140))
    # With a time zone, so the moment is the same wherever the server is.
    timestamp: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), index=True, default=lambda: datetime.now(timezone.utc)
    )
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    # PostgreSQL works this out from body on every change. deferred: a list of
    # posts does not load it.
    search: so.Mapped[str] = so.mapped_column(
        TSVECTOR, sa.Computed("to_tsvector('english', body)", persisted=True), deferred=True
    )

    __table_args__ = (sa.Index("ix_post_search", "search", postgresql_using="gin"),)

    author: so.Mapped[User] = so.relationship(back_populates="posts")

    def __repr__(self):
        return f"<Post {self.body}>"


class Token(db.Model):
    """Lets a program use the API as a user, for a while."""

    # A hash, as with passwords: a stolen database opens no account.
    token_hash: so.Mapped[str] = so.mapped_column(sa.String(64), primary_key=True)
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    expires: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True))
