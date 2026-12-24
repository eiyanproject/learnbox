"""Accounts: passwords, and finding and creating users."""

import sqlalchemy as sa
from werkzeug.security import check_password_hash, generate_password_hash

from app import db, login_manager
from app.models import User


@login_manager.user_loader
def load_user(user_id):
    """Flask-Login calls this on every request, with the id from the session."""
    return db.session.get(User, int(user_id))


def set_password(user, password):
    """Store a hash of the password in user.password_hash.

    The password itself is never stored. generate_password_hash() makes one.
    """
    user.password_hash = generate_password_hash(password)


def password_matches(user, password):
    """Return True if the password is the user's.

    Return False when user is None, or when the user has no password yet.
    check_password_hash(stored_hash, password) compares the two.
    """
    if user is None or user.password_hash is None:
        return False
    return check_password_hash(user.password_hash, password)


def find_user(username):
    """Return the user with this username, or None."""
    return db.session.scalar(sa.select(User).where(User.username == username))


def safe_next(target):
    """Return target if it is a page of this site, and None otherwise.

    After the login the browser goes to the page in ?next=. Anyone can send a
    link with another site in it, so only a path is allowed: it starts with
    one "/", and the character after that is not "/" or a backslash.
    target is None when the address has no ?next=.
    """
    if target and target.startswith("/") and target[1:2] not in ("/", "\\"):
        return target
    return None


def create_account(username, email, password):
    """Save a new user with this password, and return the user."""
    user = User(username=username, email=email)
    set_password(user, password)
    db.session.add(user)
    db.session.commit()
    return user
