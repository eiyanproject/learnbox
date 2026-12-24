from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user

from app.accounts import create_account, find_user, password_matches, safe_next
from app.auth import bp
from app.auth.forms import LoginForm, RegistrationForm, ResetPasswordForm, ResetRequestForm
from app.passwords import change_password, request_reset, user_from_token


@bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    form = RegistrationForm()
    if form.validate_on_submit():
        create_account(form.username.data, form.email.data, form.password.data)
        flash("You are registered. Log in to begin.")
        return redirect(url_for("auth.login"))
    return render_template("register.html", title="Register", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = find_user(form.username.data)
        if not password_matches(user, form.password.data):
            # The same words for both mistakes: they do not tell a stranger
            # which usernames exist.
            flash("Wrong username or password")
            return redirect(url_for("auth.login"))
        login_user(user, remember=form.remember_me.data)
        return redirect(safe_next(request.args.get("next")) or url_for("main.index"))
    return render_template("login.html", title="Log in", form=form)


@bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("main.index"))


@bp.route("/reset_password", methods=["GET", "POST"])
def reset_request():
    form = ResetRequestForm()
    if form.validate_on_submit():
        request_reset(form.email.data)
        # The same words either way: they do not tell who has an account.
        flash("If this address has an account, a mail with a link is on its way.")
        return redirect(url_for("auth.login"))
    return render_template("reset_request.html", title="Reset password", form=form)


@bp.route("/reset_password/<token>", methods=["GET", "POST"])
def reset_password(token):
    user = user_from_token(token)
    if user is None:
        flash("This link does not work any more. Ask for a new one.")
        return redirect(url_for("auth.reset_request"))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        change_password(user, form.password.data)
        flash("Your password is changed. Log in with the new one.")
        return redirect(url_for("auth.login"))
    return render_template("reset_password.html", title="Reset password", form=form)
