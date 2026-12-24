import sqlalchemy as sa
from flask import render_template
from flask_login import login_required

from app import app, db
from app.models import Post


@app.route("/")
@app.route("/index")
@login_required
def index():
    posts = db.session.scalars(sa.select(Post).order_by(Post.timestamp.desc())).all()
    return render_template("index.html", title="Home", posts=posts)


@app.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}
