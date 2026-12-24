import sqlalchemy as sa
from flask import flash, redirect, render_template, url_for

from app import app, db
from app.forms import LoginForm
from app.models import Post


@app.route("/")
@app.route("/index")
def index():
    # Made up until people can log in (step 5).
    user = {"username": "Ann"}
    posts = db.session.scalars(sa.select(Post).order_by(Post.timestamp.desc())).all()
    return render_template("index.html", title="Home", user=user, posts=posts)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash(f"Login requested for {form.username.data}, remember me: {form.remember_me.data}")
        # A redirect after a form: reloading the next page sends nothing twice.
        return redirect(url_for("index"))
    return render_template("login.html", title="Log in", form=form)


@app.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}
