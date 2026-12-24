from datetime import datetime, timezone

import sqlalchemy as sa
from flask import abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app import app, db
from app.accounts import find_user
from app.forms import EditProfileForm, PostForm
from app.models import Post
from app.social import feed


@app.before_request
def remember_last_seen():
    if current_user.is_authenticated:
        current_user.last_seen = datetime.now(timezone.utc)
        db.session.commit()


def one_page(query):
    """The posts of one page of a query. The number comes from ?page= in the address."""
    # error_out=False: a page that does not exist is an empty page, not a 404.
    return db.paginate(query, per_page=app.config["POSTS_PER_PAGE"], error_out=False)


@app.route("/", methods=["GET", "POST"])
@app.route("/index", methods=["GET", "POST"])
@login_required
def index():
    form = PostForm()
    if form.validate_on_submit():
        db.session.add(Post(body=form.body.data, author=current_user))
        db.session.commit()
        flash("Your post is live.")
        return redirect(url_for("index"))
    return render_template("index.html", title="Home", form=form, posts=one_page(feed(current_user)))


@app.route("/explore")
@login_required
def explore():
    query = sa.select(Post).order_by(Post.timestamp.desc(), Post.id.desc())
    return render_template("explore.html", title="Explore", posts=one_page(query))


@app.route("/user/<username>")
@login_required
def user(username):
    person = find_user(username)
    if person is None:
        abort(404)
    query = sa.select(Post).where(Post.user_id == person.id).order_by(Post.timestamp.desc(), Post.id.desc())
    # The links to other pages need the username too.
    return render_template(
        "user.html", title=person.username, user=person, posts=one_page(query), link={"username": person.username}
    )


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
