"""Do the newest libraries work together? install-projects.sh runs this before
it switches to them. No database server is needed."""

import email_validator  # noqa: F401
import flask_migrate
import gunicorn.app.wsgiapp  # noqa: F401
import psycopg  # noqa: F401
import redis
import rq
import rq.job
import sqlalchemy as sa
import sqlalchemy.orm as so
from flask import Flask, render_template_string
from flask_login import LoginManager, UserMixin, current_user, login_user
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from itsdangerous import URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash
from wtforms import StringField

app = Flask(__name__)
app.config.update(SECRET_KEY="smoke", SQLALCHEMY_DATABASE_URI="sqlite://")
db = SQLAlchemy(app)
flask_migrate.Migrate(app, db)
login = LoginManager(app)


class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(20))


class Form(FlaskForm):
    name = StringField("Name")


@login.user_loader
def load(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def index():
    db.create_all()
    db.session.add(User(name="ann"))
    db.session.commit()
    login_user(db.session.scalar(sa.select(User)))
    return render_template_string("{{ form.hidden_tag() }}{{ user.name }}", form=Form(), user=current_user)


page = app.test_client().get("/")
assert page.status_code == 200 and "csrf_token" in page.text and page.text.endswith("ann"), page.text
assert check_password_hash(generate_password_hash("x"), "x")

signer = URLSafeTimedSerializer("smoke")
assert signer.loads(signer.dumps(1), max_age=60) == 1

# Step 14 is about this name. A connection is only opened when it is used.
job = rq.job.Job.create(print, connection=redis.Redis(), id="smoke")
assert job.id == "smoke"
