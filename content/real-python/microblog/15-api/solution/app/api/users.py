from flask import abort, g

from app import db
from app.api import bp
from app.api.tokens import token_required
from app.models import User
from app.social import count_followers, count_following


def user_json(user):
    # Field by field, and not "all columns": a new column must not end up on
    # the internet by itself.
    data = {
        "id": user.id,
        "username": user.username,
        "about_me": user.about_me,
        "last_seen": user.last_seen.isoformat() if user.last_seen else None,
        "followers": count_followers(user),
        "following": count_following(user),
    }
    if user.id == g.api_user.id:
        data["email"] = user.email
    return data


@bp.route("/users/<int:user_id>")
@token_required
def get_user(user_id):
    user = db.session.get(User, user_id) or abort(404, "There is no such user.")
    return user_json(user)
