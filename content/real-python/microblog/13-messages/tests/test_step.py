from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import call, has, log_in, make_user, page, submit

M = "app.messages"
NOON = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)


@pytest.fixture
def people(db, site):
    if "messages" not in site.blueprints:
        pytest.fail("The blueprint messages is not registered yet. Do that in create_app().", pytrace=False)
    return [make_user(db, name) for name in ("ann", "ben", "eve")]


def save(db, sender, recipient, body, when=NOON, read_at=None):
    """Save a message without the functions under test."""
    message = has(M, "Message")(sender_id=sender.id, recipient_id=recipient.id, body=body, timestamp=when, read_at=read_at)
    db.session.add(message)
    db.session.commit()
    return message


def test_send_message(people, db):
    ann, ben, _ = people
    call(M, "send_message", ann, ben, "Tea at four?")
    db.session.rollback()  # only what was committed is left
    found = db.session.scalars(sa.select(has(M, "Message"))).all()
    assert len(found) == 1, f"After send_message() there are {len(found)} messages, expected 1. Add it, then commit."
    m = found[0]
    assert (m.sender_id, m.recipient_id, m.body) == (ann.id, ben.id, "Tea at four?"), "The message has the wrong sender, recipient or text."
    assert m.read_at is None, "A new message has not been read: leave read_at empty."


def test_inbox(people, db):
    ann, ben, eve = people
    save(db, ann, ben, "first", NOON)
    save(db, eve, ben, "third", NOON + timedelta(hours=1))
    save(db, ann, ben, "second", NOON)
    save(db, ben, ann, "sent by ben")
    got = [m.body for m in db.session.scalars(call(M, "inbox", ben))]
    assert got == ["third", "second", "first"], f"ben's inbox is {got}, expected third, second, first: only messages to him, the newest first, then the higher id."


def test_unread_count(people, db):
    ann, ben, eve = people
    save(db, ann, ben, "new")
    save(db, eve, ben, "new too")
    save(db, ann, ben, "old", read_at=NOON)
    save(db, ben, ann, "sent by ben")
    got = call(M, "unread_count", ben), call(M, "unread_count", eve)
    assert got == (2, 0), f"ben has 2 unread messages and eve none, but unread_count gave {got}. Use read_at.is_(None)."


def test_find_message(people, db):
    ann, ben, eve = people
    m = save(db, ann, ben, "For ben only")
    for who in (ann, ben):
        got = call(M, "find_message", who, m.id)
        assert got is not None and got.id == m.id, "The sender and the recipient may both read the message."
    assert call(M, "find_message", eve, m.id) is None, "eve is neither the sender nor the recipient: find_message() must give None."
    assert call(M, "find_message", ann, 999) is None, "A message that does not exist gives None."


def test_mark_read(people, db):
    ann, ben, _ = people
    m = save(db, ann, ben, "Read me")
    call(M, "mark_read", ann, m)
    db.session.rollback()
    assert m.read_at is None, "ann sent the message. Her looking at it does not make it read."
    call(M, "mark_read", ben, m)
    db.session.rollback()
    assert m.read_at is not None and datetime.now(timezone.utc) - m.read_at < timedelta(minutes=1), "After mark_read(ben, m), read_at must be the time now. Did you commit?"


def test_mark_read_keeps_the_first_time(people, db):
    ann, ben, _ = people
    m = save(db, ann, ben, "Read before", read_at=NOON)
    call(M, "mark_read", ben, m)
    assert m.read_at == NOON, "Opening a message again must not change read_at."


def test_from_one_browser_to_another(people, browsers):
    ann, ben = log_in(browsers(), "ann"), log_in(browsers(), "ben")
    assert 'href="/send_message/ben"' in page(ann, "/user/ben"), "ben's profile needs a link to /send_message/ben."
    assert 'href="/send_message/ann"' not in page(ann, "/user/ann"), "Your own profile has no link to send a message."
    submit(ann, "/send_message/ben", body="Tea at <b>four</b>?")
    home = page(ben, "/index")
    assert 'href="/messages"' in home, "The menu needs a link to /messages."
    assert 'id="unread"' in home and 'data-url="/messages/unread"' in home and "notify.js" in home, (
        'The menu needs an element with id="unread" and data-url, and base.html must load notify.js.'
    )
    assert ben.get("/messages/unread").json == {"unread": 1}, "ben has one unread message."
    assert "From ann" in page(ben, "/messages"), "ben's messages must list the one from ann."
    html = page(ben, "/messages/1")
    assert "four" in html and "<b>four" not in html, "The message must show its text, as text."
    assert ben.get("/messages/unread").json == {"unread": 0}, "After ben opened the message, none is unread."


def test_a_stranger_gets_a_404(people, browsers, db):
    ann, ben, _ = people
    save(db, ann, ben, "The key is under the mat")
    eve = log_in(browsers(), "eve")
    r = eve.get("/messages/1")
    assert "under the mat" not in r.text, "eve can read a message between ann and ben by changing the number in the address."
    assert r.status_code == 404 == eve.get("/messages/999").status_code, "A message of others and one that does not exist must both be a 404."


def test_asking_for_the_number_is_not_a_visit(people, client, db):
    ann = people[0]
    log_in(client, "ann")
    ann.last_seen = NOON
    db.session.commit()
    client.get("/messages/unread")
    assert ann.last_seen == NOON, (
        "notify.js asks every ten seconds, and each time last_seen changed: people with an open tab look present all day. "
        "Leave the endpoint messages.unread out in your before-request hook."
    )
    page(client, "/index")
    assert ann.last_seen != NOON, "Opening a real page must still set last_seen."


def test_visitors_without_a_login(people, client):
    assert "notify.js" not in page(client, "/login"), "Load notify.js only for people who are logged in."
    assert client.get("/messages").status_code == 302, "/messages needs a login."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
