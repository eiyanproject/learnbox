"""The pages people see when something goes wrong, in any blueprint."""

from pathlib import Path

from flask import Blueprint, render_template

bp = Blueprint("errors", __name__)

# Read once, and not rendered. Rendering any template asks the database who
# is logged in, and the database may be what is broken.
CRASH_PAGE = (Path(__file__).parent / "static" / "500.html").read_text(encoding="utf-8")


@bp.app_errorhandler(404)
def not_found(error):
    return render_template("404.html", title="Not found"), 404


@bp.app_errorhandler(500)
def crashed(error):
    # Flask has written the traceback to the log. The visitor sees none of it.
    return CRASH_PAGE, 500
