"""Everything about getting into an account."""

from flask import Blueprint

bp = Blueprint("auth", __name__)

# Last on purpose: it imports bp from this file.
from app.auth import routes  # noqa: E402, F401
