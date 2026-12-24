"""Accounts: registering, logging in and logging out."""

import sqlalchemy as sa
from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user
from flask_wtf import FlaskForm
from werkzeug.security import check_password_hash, generate_password_hash
from wtforms import PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

from app import app, db, login_manager
from app.forms import LoginForm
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


class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=64)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=8)])
    password2 = PasswordField("Password again", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Register")

    # WTForms calls a method named validate_<field> by itself.

    def validate_username(self, field):
        """Raise ValidationError("Please use a different username.") if it is taken."""
        if find_user(field.data):
            raise ValidationError("Please use a different username.")

    def validate_email(self, field):
        if db.session.scalar(sa.select(User).where(User.email == field.data)):
            raise ValidationError("Please use a different email address.")


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = RegistrationForm()
    if form.validate_on_submit():
        create_account(form.username.data, form.email.data, form.password.data)
        flash("You are registered. Log in to begin.")
        return redirect(url_for("login"))
    return render_template("register.html", title="Register", form=form)


def create_account(username, email, password):
    """Save a new user with this password, and return the user."""
    user = User(username=username, email=email)
    set_password(user, password)
    db.session.add(user)
    db.session.commit()
    return user


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = find_user(form.username.data)
        if not password_matches(user, form.password.data):
            # The same words for both mistakes: they do not tell a stranger
            # which usernames exist.
            flash("Wrong username or password")
            return redirect(url_for("login"))
        login_user(user, remember=form.remember_me.data)
        return redirect(safe_next(request.args.get("next")) or url_for("index"))
    return render_template("login.html", title="Log in", form=form)


@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("index"))
