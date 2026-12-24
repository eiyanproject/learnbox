"""A forgotten password: the token in the link, and the mail that brings it."""

import hashlib
import hmac

import sqlalchemy as sa
from flask import current_app, render_template, url_for
from itsdangerous import BadData, URLSafeTimedSerializer

from app import db
from app.accounts import set_password
from app.mail import send_mail
from app.models import User

TOKEN_SECONDS = 60 * 60


def signer():
    """Signs values with the app's secret key, and checks them again.

    dumps(value) returns a token. loads(token, max_age=seconds) returns the
    value, or raises BadData when the token was changed or is too old.
    """
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt="reset-password")


def fingerprint(user):
    """A short text that changes whenever the user's password does."""
    return hashlib.sha256((user.password_hash or "").encode()).hexdigest()[:16]


def make_token(user):
    """Return a token that holds [user.id, fingerprint(user)]."""
    return signer().dumps([user.id, fingerprint(user)])


def user_from_token(token):
    """Return the user a token was made for, or None.

    None when the token was changed, is older than TOKEN_SECONDS, belongs to a
    user who is gone, or was made before the password last changed. Compare
    the fingerprints with hmac.compare_digest(a, b).
    """
    try:
        user_id, mark = signer().loads(token, max_age=TOKEN_SECONDS)
    except BadData:
        return None
    user = db.session.get(User, user_id)
    # A new password changes the fingerprint, so a used link is worth nothing.
    if user is None or not hmac.compare_digest(mark, fingerprint(user)):
        return None
    return user


def send_reset_mail(user):
    """Send the user a mail with the subject "Reset your password".

    The text is the template mail/reset_password.txt, which needs user and
    url. The url is the full address of the page reset_password for a new
    token: url_for(..., _external=True) adds the machine and the port.
    """
    url = url_for("auth.reset_password", token=make_token(user), _external=True)
    text = render_template("mail/reset_password.txt", user=user, url=url)
    send_mail(user.email, "Reset your password", text)


def request_reset(email):
    """Send a reset mail to the user with this email address.

    Without such a user, do nothing, and give the caller no sign of it.
    """
    user = db.session.scalar(sa.select(User).where(User.email == email))
    if user is not None:
        send_reset_mail(user)


def change_password(user, password):
    """Give the user a new password, and commit."""
    set_password(user, password)
    db.session.commit()
