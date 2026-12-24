from flask import render_template

from app import app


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


@app.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}
