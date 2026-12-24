"""The pages for people who are logged in."""

from flask import Blueprint

bp = Blueprint("main", __name__)

# Last on purpose: it imports bp from this file.
from app.main import routes  # noqa: E402, F401
