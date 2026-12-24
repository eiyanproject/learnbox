from flask import Flask

app = Flask(__name__)

# Last on purpose: routes.py imports app, so app has to exist first.
from app import routes  # noqa: E402, F401
