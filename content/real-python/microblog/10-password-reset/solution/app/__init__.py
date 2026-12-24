from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()  # before config, which reads the settings

from app.log import start_log  # noqa: E402
from config import Config  # noqa: E402

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login_manager = LoginManager(app)
login_manager.login_view = "login"  # where login_required sends people
start_log(app)

# Last on purpose: they import app and db, which have to exist first.
from app import accounts, errors, models, passwords, routes, social  # noqa: E402, F401
