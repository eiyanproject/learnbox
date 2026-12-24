import sqlalchemy as sa
from flask import abort, g, request, url_for

from app import db
from app.api import bp
from app.api.tokens import token_required
from app.models import Post


def post_json(post):
    return {
        "id": post.id,
        "body": post.body,
        "timestamp": post.timestamp.isoformat(),
        "author": {"id": post.author.id, "username": post.author.username},
    }


@bp.route("/posts")
@token_required
def get_posts():
    # max_per_page: one request must not be able to ask for a million rows.
    per_page = request.args.get("per_page", 10, type=int)
    query = sa.select(Post).order_by(Post.timestamp.desc(), Post.id.desc())
    posts = db.paginate(query, per_page=max(per_page, 1), max_per_page=100, error_out=False)
    return {
        "items": [post_json(p) for p in posts],
        "page": posts.page,
        "pages": posts.pages,
        "total": posts.total,
    }


@bp.route("/posts/<int:post_id>")
@token_required
def get_post(post_id):
    return post_json(db.session.get(Post, post_id) or abort(404, "There is no such post."))


@bp.route("/posts", methods=["POST"])
@token_required
def create_post():
    data = request.get_json()  # 400 or 415 by itself, when it is not JSON
    body = data.get("body") if isinstance(data, dict) else None
    if not isinstance(body, str) or not body.strip() or len(body) > 140:
        abort(400, "body must be a text of 1 to 140 characters.")
    post = Post(body=body, author=g.api_user)
    db.session.add(post)
    db.session.commit()
    return post_json(post), 201, {"Location": url_for("api.get_post", post_id=post.id)}
