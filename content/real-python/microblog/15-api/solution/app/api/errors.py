from werkzeug.exceptions import HTTPException

from app.api import bp


@bp.errorhandler(HTTPException)
def as_json(error):
    """Every abort() in the API answers with JSON."""
    # The error's own headers stay, except those that describe its HTML.
    headers = {k: v for k, v in error.get_headers() if k.lower() != "content-type"}
    return {"error": error.name, "message": error.description}, error.code, headers
