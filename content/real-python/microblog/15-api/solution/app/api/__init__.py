"""The same data for programs: JSON in, JSON out, under /api."""

from flask import Blueprint

bp = Blueprint("api", __name__)

# Last on purpose: they import bp from this file.
from app.api import errors, posts, tokens, users  # noqa: E402, F401
