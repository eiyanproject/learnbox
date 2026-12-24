from datetime import datetime, timezone

import sqlalchemy as sa
from flask import abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app import app, db
from app.accounts import find_user
from app.forms import EditProfileForm
from app.models import Post


@app.before_request
def remember_last_seen():
    if current_user.is_authenticated:
        current_user.last_seen = datetime.now(timezone.utc)
        db.session.commit()


@app.route("/")
@app.route("/index")
@login_required
def index():
    posts = db.session.scalars(sa.select(Post).order_by(Post.timestamp.desc())).all()
    return render_template("index.html", title="Home", posts=posts)


@app.route("/user/<username>")
@login_required
def user(username):
    person = find_user(username)
    if person is None:
        abort(404)
    query = sa.select(Post).where(Post.user_id == person.id).order_by(Post.timestamp.desc())
    posts = db.session.scalars(query).all()
    return render_template("user.html", title=person.username, user=person, posts=posts)


@app.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    # obj fills the fields with what is stored, until something was sent.
    form = EditProfileForm(obj=current_user)
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.about_me = form.about_me.data
        db.session.commit()
        flash("Your changes are saved.")
        return redirect(url_for("user", username=current_user.username))
    return render_template("edit_profile.html", title="Edit profile", form=form)


@app.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}
