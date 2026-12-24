from flask import flash, redirect, render_template, url_for

from app import app
from app.forms import LoginForm


@app.route("/")
@app.route("/index")
def index():
    # Made up until there is a database (step 4).
    user = {"username": "Ann"}
    posts = [
        {"author": {"username": "John"}, "body": "Beautiful day in Portland!"},
        {"author": {"username": "Susan"}, "body": "The new cinema is great."},
    ]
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
