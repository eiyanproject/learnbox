from flask import Flask

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Last on purpose: routes.py imports app, so app has to exist first.
from app import routes  # noqa: E402, F401
