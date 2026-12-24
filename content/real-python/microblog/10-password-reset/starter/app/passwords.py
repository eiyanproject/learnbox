"""A forgotten password: a mail with a link, and the page behind the link."""

import hashlib
import hmac

import sqlalchemy as sa
from flask import flash, redirect, render_template, url_for
from flask_wtf import FlaskForm
from itsdangerous import BadData, URLSafeTimedSerializer
from wtforms import PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length

from app import app, db
from app.accounts import set_password
from app.mail import send_mail
from app.models import User

TOKEN_SECONDS = 60 * 60


def signer():
    """Signs values with the app's secret key, and checks them again.

    dumps(value) returns a token. loads(token, max_age=seconds) returns the
    value, or raises BadData when the token was changed or is too old.
    """
    return URLSafeTimedSerializer(app.config["SECRET_KEY"], salt="reset-password")


def fingerprint(user):
    """A short text that changes whenever the user's password does."""
    return hashlib.sha256((user.password_hash or "").encode()).hexdigest()[:16]


def make_token(user):
    """Return a token that holds [user.id, fingerprint(user)]."""
    raise NotImplementedError("make_token() in app/passwords.py")


def user_from_token(token):
    """Return the user a token was made for, or None.

    None when the token was changed, is older than TOKEN_SECONDS, belongs to a
    user who is gone, or was made before the password last changed. Compare
    the fingerprints with hmac.compare_digest(a, b).
    """
    raise NotImplementedError("user_from_token() in app/passwords.py")


def send_reset_mail(user):
    """Send the user a mail with the subject "Reset your password".

    The text is the template mail/reset_password.txt, which needs user and
    url. The url is the full address of the page reset_password for a new
    token: url_for(..., _external=True) adds the machine and the port.
    """
    raise NotImplementedError("send_reset_mail() in app/passwords.py")


def request_reset(email):
    """Send a reset mail to the user with this email address.

    Without such a user, do nothing, and give the caller no sign of it.
    """
    raise NotImplementedError("request_reset() in app/passwords.py")


def change_password(user, password):
    """Give the user a new password, and commit."""
    raise NotImplementedError("change_password() in app/passwords.py")


class ResetRequestForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    submit = SubmitField("Send me a link")


class ResetPasswordForm(FlaskForm):
    password = PasswordField("New password", validators=[DataRequired(), Length(min=8)])
    password2 = PasswordField("New password again", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Change password")


@app.route("/reset_password", methods=["GET", "POST"])
def reset_request():
    form = ResetRequestForm()
    if form.validate_on_submit():
        request_reset(form.email.data)
        # The same words either way: they do not tell who has an account.
        flash("If this address has an account, a mail with a link is on its way.")
        return redirect(url_for("login"))
    return render_template("reset_request.html", title="Reset password", form=form)


@app.route("/reset_password/<token>", methods=["GET", "POST"])
def reset_password(token):
    user = user_from_token(token)
    if user is None:
        flash("This link does not work any more. Ask for a new one.")
        return redirect(url_for("reset_request"))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        change_password(user, form.password.data)
        flash("Your password is changed. Log in with the new one.")
        return redirect(url_for("login"))
    return render_template("reset_password.html", title="Reset password", form=form)
