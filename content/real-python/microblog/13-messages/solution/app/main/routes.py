from datetime import datetime, timezone

import sqlalchemy as sa
from flask import abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app import db
from app.accounts import find_user
from app.main import bp
from app.main.forms import EditProfileForm, FollowForm, PostForm
from app.models import Post
from app.search import search_posts
from app.social import count_followers, count_following, feed, follow, followers_of, is_following, unfollow


@bp.before_app_request
def remember_last_seen():
    # notify.js asks by itself, from every open tab: that is not a visit.
    if current_user.is_authenticated and request.endpoint != "messages.unread":
        current_user.last_seen = datetime.now(timezone.utc)
        db.session.commit()


def one_page(query):
    """The posts of one page of a query. The number comes from ?page= in the address."""
    # error_out=False: a page that does not exist is an empty page, not a 404.
    return db.paginate(query, per_page=current_app.config["POSTS_PER_PAGE"], error_out=False)


@bp.route("/", methods=["GET", "POST"])
@bp.route("/index", methods=["GET", "POST"])
@login_required
def index():
    form = PostForm()
    if form.validate_on_submit():
        db.session.add(Post(body=form.body.data, author=current_user))
        db.session.commit()
        flash("Your post is live.")
        return redirect(url_for("main.index"))
    return render_template("index.html", title="Home", form=form, posts=one_page(feed(current_user)))


@bp.route("/explore")
@login_required
def explore():
    query = sa.select(Post).order_by(Post.timestamp.desc(), Post.id.desc())
    return render_template("explore.html", title="Explore", posts=one_page(query))


@bp.route("/search")
@login_required
def search():
    text = request.args.get("q", "").strip()
    if not text:
        return redirect(url_for("main.explore"))
    return render_template("search.html", title="Search", text=text, posts=one_page(search_posts(text)), link={"q": text})


@bp.route("/user/<username>")
@login_required
def user(username):
    person = find_user(username)
    if person is None:
        abort(404)
    query = sa.select(Post).where(Post.user_id == person.id).order_by(Post.timestamp.desc(), Post.id.desc())
    # The links to other pages need the username too.
    return render_template(
        "user.html", title=person.username, user=person, posts=one_page(query), link={"username": person.username}
    )


@bp.route("/edit_profile", methods=["GET", "POST"])
@login_required
def edit_profile():
    # obj fills the fields with what is stored, until something was sent.
    form = EditProfileForm(obj=current_user)
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.about_me = form.about_me.data
        db.session.commit()
        flash("Your changes are saved.")
        return redirect(url_for("main.user", username=current_user.username))
    return render_template("edit_profile.html", title="Edit profile", form=form)


@bp.route("/health")
def health():
    # Flask turns a dictionary into JSON.
    return {"status": "ok"}


@bp.app_context_processor
def for_templates():
    """Names that every template may use."""
    return {
        "FollowForm": FollowForm,
        "is_following": is_following,
        "count_followers": count_followers,
        "count_following": count_following,
    }


# POST, not GET: these change something. A browser may load a link ahead of
# time, and another site can put your address in a picture.


@bp.route("/follow/<username>", methods=["POST"])
@login_required
def follow_user(username):
    other = find_user(username) or abort(404)
    if FollowForm().validate_on_submit():
        follow(current_user, other)
        flash(f"You follow {username}.")
    return redirect(url_for("main.user", username=username))


@bp.route("/unfollow/<username>", methods=["POST"])
@login_required
def unfollow_user(username):
    other = find_user(username) or abort(404)
    if FollowForm().validate_on_submit():
        unfollow(current_user, other)
        flash(f"You no longer follow {username}.")
    return redirect(url_for("main.user", username=username))


@bp.route("/user/<username>/followers")
@login_required
def followers(username):
    person = find_user(username) or abort(404)
    title = f"Followers of {username}"
    return render_template("followers.html", title=title, user=person, people=followers_of(person))
