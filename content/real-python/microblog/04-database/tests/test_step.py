from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import has, page


def user(name="priya"):
    return has("app.models", "User")(username=name, email=f"{name}@example.com")


def test_the_database_address_comes_from_the_settings(site):
    got = site.config.get("SQLALCHEMY_DATABASE_URI")
    assert got and "microblog_check" in got, "Config.SQLALCHEMY_DATABASE_URI must be the value of the environment variable DATABASE_URL."


def test_a_user_can_be_saved_and_found(db):
    User = has("app.models", "User")
    db.session.add(user())
    db.session.commit()
    db.session.expunge_all()
    found = db.session.scalar(sa.select(User).where(User.username == "priya"))
    assert found is not None and found.email == "priya@example.com", "A saved user could not be found again by username."


@pytest.mark.parametrize("field", ["username", "email"])
def test_two_users_cannot_share_a(db, field):
    first, second = user("priya"), user("omar")
    setattr(second, field, getattr(first, field))
    db.session.add_all([first, second])
    try:
        db.session.commit()
    except sa.exc.IntegrityError:
        return
    pytest.fail(f"The database accepted two users with the same {field}. Give the column unique=True, then make a migration.", pytrace=False)


def test_a_post_belongs_to_its_author(db):
    Post = has("app.models", "Post")
    ann = user("ann")
    db.session.add(Post(body="hello", author=ann))
    db.session.commit()
    db.session.expire_all()
    post = db.session.scalar(sa.select(Post))
    assert post.author.username == "ann", "post.author must be the user who wrote it. Use so.relationship on both sides."
    assert [p.body for p in post.author.posts] == ["hello"], "user.posts must hold the user's posts."


def test_a_post_knows_when_it_was_written(db):
    Post = has("app.models", "Post")
    db.session.add(Post(body="hello", author=user()))
    db.session.commit()
    db.session.expire_all()
    when = db.session.scalar(sa.select(Post)).timestamp
    assert when is not None, "timestamp is empty. Give the column a default: a function that returns the time now."
    assert when.tzinfo is not None, "timestamp has no time zone. Use sa.DateTime(timezone=True)."
    assert abs(when - datetime.now(timezone.utc)) < timedelta(minutes=1), f"timestamp is {when}, expected the time now. Is the default a function, not a value?"


def test_a_post_longer_than_140_characters_is_refused(db):
    Post = has("app.models", "Post")
    db.session.add(Post(body="x" * 140, author=user("ann")))
    db.session.commit()
    db.session.add(Post(body="x" * 141, author=user("bob")))
    try:
        db.session.commit()
    except sa.exc.DataError:
        return
    pytest.fail("The database accepted a body of 141 characters. Use sa.String(140), then make a migration.", pytrace=False)


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two


def test_the_home_page_shows_the_newest_post_first(db, client):
    Post = has("app.models", "Post")
    now = datetime.now(timezone.utc)
    ann, bob = user("ann"), user("bob")
    db.session.add_all(
        [
            Post(body="the middle one", author=bob, timestamp=now - timedelta(hours=2)),
            Post(body="the newest one", author=ann, timestamp=now - timedelta(hours=1)),
            Post(body="the oldest one", author=ann, timestamp=now - timedelta(hours=3)),
        ]
    )
    db.session.commit()
    html = page(client, "/index")
    at = [html.find(f"the {w} one") for w in ("newest", "middle", "oldest")]
    assert -1 not in at, "The home page must show the posts from the database, not a list in the code."
    assert at == sorted(at), "The newest post must come first. Use order_by(Post.timestamp.desc())."
