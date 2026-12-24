"""Getting, using and giving back tokens."""

import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from functools import wraps

from flask import abort, g, request
from werkzeug.datastructures import WWWAuthenticate

from app import db
from app.accounts import find_user, password_matches
from app.api import bp
from app.models import Token, User

LIFETIME = timedelta(hours=1)


def hash_of(token):
    # A token is long and random, so nobody can guess it. A fast hash will do.
    return hashlib.sha256(token.encode()).hexdigest()


def token_required(view):
    """Let only requests with a good token in, and put the user in g.api_user."""

    @wraps(view)
    def check_first(*args, **kwargs):
        sent = request.authorization
        text = sent.token if sent is not None and sent.type == "bearer" else None
        row = db.session.get(Token, hash_of(text)) if text else None
        if row is None or row.expires <= datetime.now(timezone.utc):
            abort(401, "Send a token: Authorization: Bearer ...", www_authenticate=WWWAuthenticate("bearer"))
        g.api_token = row
        g.api_user = db.session.get(User, row.user_id)
        return view(*args, **kwargs)

    return check_first


@bp.route("/tokens", methods=["POST"])
def create_token():
    sent = request.authorization
    basic = sent is not None and sent.type == "basic"
    user = find_user(sent.username) if basic else None
    if not password_matches(user, sent.password if basic else ""):
        abort(401, "Send your username and password.", www_authenticate=WWWAuthenticate("basic", {"realm": "Microblog"}))
    token = secrets.token_urlsafe(32)
    expires = datetime.now(timezone.utc) + LIFETIME
    db.session.add(Token(token_hash=hash_of(token), user_id=user.id, expires=expires))
    db.session.commit()
    # The only time anyone sees it: the database has the hash.
    return {"token": token, "expires": expires.isoformat()}, 201


@bp.route("/tokens", methods=["DELETE"])
@token_required
def delete_token():
    db.session.delete(g.api_token)
    db.session.commit()
    return "", 204
