"""The pages people see when something goes wrong."""

from pathlib import Path

from flask import render_template

from app import app

# Read once, and not rendered. Rendering any template asks the database who
# is logged in, and the database may be what is broken.
CRASH_PAGE = (Path(__file__).parent / "static" / "500.html").read_text(encoding="utf-8")


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html", title="Not found"), 404


@app.errorhandler(500)
def crashed(error):
    # Flask has written the traceback to the log. The visitor sees none of it.
    return CRASH_PAGE, 500
