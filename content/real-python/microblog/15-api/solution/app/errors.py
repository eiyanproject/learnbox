"""The pages people see when something goes wrong, in any blueprint."""

from pathlib import Path

from flask import Blueprint, render_template, request

bp = Blueprint("errors", __name__)

# Read once, and not rendered. Rendering any template asks the database who
# is logged in, and the database may be what is broken.
CRASH_PAGE = (Path(__file__).parent / "static" / "500.html").read_text(encoding="utf-8")


def for_a_program():
    """Is this request for the API? Then a page of HTML is no use."""
    return request.path.startswith("/api/")


@bp.app_errorhandler(404)
def not_found(error):
    if for_a_program():
        return {"error": "Not Found", "message": "There is no such address."}, 404
    return render_template("404.html", title="Not found"), 404


@bp.app_errorhandler(500)
def crashed(error):
    # Flask has written the traceback to the log. The visitor sees none of it.
    if for_a_program():
        return {"error": "Internal Server Error", "message": "That is our mistake, and it is in our log."}, 500
    return CRASH_PAGE, 500
