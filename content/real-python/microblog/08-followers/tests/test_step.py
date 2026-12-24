from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import call, has, log_in, make_user, page, token, write_post

M = "app.social"
NOON = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)


@pytest.fixture
def people(db, site):
    if "/follow/<username>" not in {rule.rule for rule in site.url_map.iter_rules()}:
        pytest.fail("app/social.py is not connected yet. Import social at the end of app/__init__.py, with the others.", pytrace=False)
    return {name: make_user(db, name) for name in ("ann", "ben", "cat", "dan")}


def pairs(db):
    Follow = has(M, "Follow")
    db.session.rollback()  # only what was committed is left
    return set(db.session.execute(sa.select(Follow.follower_id, Follow.followed_id)).tuples())


def add(db, *follows):
    """Save follows without the functions under test."""
    Follow = has(M, "Follow")
    db.session.add_all(Follow(follower_id=a.id, followed_id=b.id) for a, b in follows)
    db.session.commit()


def test_is_following(people, db):
    ann, ben = people["ann"], people["ben"]
    add(db, (ann, ben))
    assert call(M, "is_following", ann, ben) is True, "ann follows ben, so is_following(ann, ben) must be True."
    assert call(M, "is_following", ben, ann) is False, "ben does not follow ann back, so is_following(ben, ann) must be False."


def test_follow(people, db):
    ann, ben = people["ann"], people["ben"]
    call(M, "follow", ann, ben)
    assert pairs(db) == {(ann.id, ben.id)}, "After follow(ann, ben) there must be one row, with ann as the follower. Did you commit?"
    call(M, "follow", ann, ben)
    assert len(pairs(db)) == 1, "Following someone twice must change nothing."


def test_nobody_follows_themselves(people, db):
    call(M, "follow", people["ann"], people["ann"])
    assert not pairs(db), "follow(ann, ann) saved a row. People cannot follow themselves."


def test_unfollow(people, db):
    ann, ben, cat = people["ann"], people["ben"], people["cat"]
    add(db, (ann, ben), (ann, cat), (ben, ann))
    call(M, "unfollow", ann, ben)
    assert pairs(db) == {(ann.id, cat.id), (ben.id, ann.id)}, "unfollow(ann, ben) must remove that one row and no other. Did you commit?"
    call(M, "unfollow", ann, ben)  # not an error


def test_count_following(people, db):
    ann, ben, cat = people["ann"], people["ben"], people["cat"]
    add(db, (ann, ben), (ann, cat), (ben, ann))
    got = call(M, "count_following", ann), call(M, "count_following", cat)
    assert got == (2, 0), f"ann follows 2 people and cat nobody, but count_following gave {got}."


def test_followers_of(people, db):
    ann, ben, cat, dan = people.values()
    add(db, (dan, ann), (ben, ann), (ann, cat))
    got = [u.username for u in call(M, "followers_of", ann)]
    assert got == ["ben", "dan"], f"ben and dan follow ann. followers_of(ann) gave {got}. Sort by username."


def bodies(db, user):
    return [p.body for p in db.session.scalars(call(M, "feed", user))]


def test_feed_has_your_posts_and_theirs(people, db):
    ann, ben, cat, dan = people.values()
    add(db, (ann, ben), (ann, cat), (dan, ann))
    for hours, (who, body) in enumerate([(ann, "a"), (ben, "b"), (cat, "c"), (dan, "d")]):
        write_post(db, who, body, NOON + timedelta(hours=hours))
    assert bodies(db, ann) == ["c", "b", "a"], (
        f"ann follows ben and cat. Her feed is {bodies(db, ann)}, expected c, b, a: theirs and her own, the newest first."
    )
    assert bodies(db, ben) == ["b"], f"ben follows nobody. His feed is {bodies(db, ben)}, expected only his own post."


def test_feed_has_each_post_once(people, db):
    ann, ben, cat, dan = people.values()
    add(db, (ann, ben), (cat, ben), (dan, ben), (ben, ann), (cat, ann))
    write_post(db, ben, "b")
    write_post(db, ann, "a")
    got = sorted(bodies(db, ann))
    assert got == ["a", "b"], f"Several people follow ben, and ann's feed is {got}. Each post must be there once."


def test_feed_orders_posts_with_the_same_time(people, db):
    for body in "xyz":
        write_post(db, people["ann"], body, NOON)
    assert bodies(db, people["ann"]) == ["z", "y", "x"], "Of posts with the same time, the one with the higher id comes first."


def test_the_button_on_a_profile(people, client, db):
    log_in(client, "ann")
    html = page(client, "/user/ben")
    assert "Followers: 0" in html, "The profile page must include the template _follow.html."
    assert 'action="/follow/ben"' in html, "ben's profile needs the Follow button for ann."
    r = client.post("/follow/ben", data={"csrf_token": token(html)})
    assert r.status_code == 302 and pairs(db) == {(1, 2)}, "Pressing Follow on ben's profile must save that ann follows ben."
    html = page(client, "/user/ben")
    assert "Followers: 1" in html and 'action="/unfollow/ben"' in html, "Once ann follows ben, his profile shows 1 follower and Unfollow."
    client.post("/unfollow/ben", data={"csrf_token": token(html)})
    assert not pairs(db), "Pressing Unfollow must remove the row."
    assert 'action="/follow/ann"' not in page(client, "/user/ann"), "Your own profile has no Follow button."


def test_a_link_cannot_make_you_follow(people, client, db):
    log_in(client, "ann")
    assert client.get("/follow/ben").status_code == 405, "/follow/... must refuse a GET request."
    client.post("/follow/ben")
    assert not pairs(db), "A POST without the CSRF token must not follow anyone."


def test_the_home_page_shows_the_feed(people, client, db):
    add(db, (people["ann"], people["ben"]))
    write_post(db, people["ben"], "From ben")
    write_post(db, people["cat"], "From cat")
    html = page(log_in(client, "ann"), "/index")
    assert "From ben" in html, "ann follows ben, but her home page does not show his post."
    assert "From cat" not in html, "ann does not follow cat, but her home page shows cat's post. Use feed(current_user) in index()."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
