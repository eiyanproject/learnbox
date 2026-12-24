import email
import re
import shutil
import time
from email import policy

import pytest
from conftest import PASSWORD, ROOT, call, has, load, log_in, make_user, page, submit

M = "app.passwords"
NEW = "purple window frame"


@pytest.fixture
def ann(db):
    shutil.rmtree(ROOT / "outbox", ignore_errors=True)
    return make_user(db, "ann")


def signed(user, mark=None, age=0):
    """A token made without the function under test."""
    from itsdangerous import TimestampSigner

    made = TimestampSigner.get_timestamp
    TimestampSigner.get_timestamp = lambda self: int(time.time()) - age
    try:
        return has(M, "signer")().dumps([user.id, mark or has(M, "fingerprint")(user)])
    finally:
        TimestampSigner.get_timestamp = made


def mails():
    return [email.message_from_bytes(f.read_bytes(), policy=policy.default) for f in sorted((ROOT / "outbox").glob("*.eml"))]


def test_make_token(ann, site):
    with site.test_request_context():
        token = call(M, "make_token", ann)
        assert isinstance(token, str), f"make_token() must return a text, not {type(token).__name__}. Use signer().dumps(...)."
        got = has(M, "signer")().loads(token)
    assert got == [ann.id, has(M, "fingerprint")(ann)], f"The token holds {got}, expected [user.id, fingerprint(user)]."


def test_a_good_token_gives_the_user(ann):
    got = call(M, "user_from_token", signed(ann))
    assert got is not None and got.id == ann.id, "user_from_token() must return the user the token was made for."


def test_a_changed_token_is_refused(ann):
    good = signed(ann)
    for bad in ("", "nonsense", good[:-2] + ("AA" if good[-2:] != "AA" else "BB"), "x" + good):
        assert call(M, "user_from_token", bad) is None, "A token that was changed must give None. Catch BadData."


def test_an_old_token_is_refused(ann):
    assert call(M, "user_from_token", signed(ann, age=59 * 60)) is not None, "A token of 59 minutes still works."
    assert call(M, "user_from_token", signed(ann, age=61 * 60)) is None, "A token older than an hour must give None: loads(token, max_age=TOKEN_SECONDS)."


def test_a_token_works_once(ann, db):
    from werkzeug.security import generate_password_hash

    token = signed(ann)
    ann.password_hash = generate_password_hash(NEW)
    db.session.commit()
    assert call(M, "user_from_token", token) is None, "Once the password has changed, an older token must give None. Compare the fingerprints."


def test_the_user_may_be_gone(ann, db):
    token = signed(ann)
    db.session.delete(ann)
    db.session.commit()
    assert call(M, "user_from_token", token) is None, "When the user does not exist any more, the answer is None, not an error."


def test_send_reset_mail(ann, site, monkeypatch):
    sent = []
    monkeypatch.setattr(load(M), "send_mail", lambda *a, **k: sent.append(a))
    monkeypatch.setattr(load(M), "make_token", lambda user: "TOKEN")
    with site.test_request_context("/", base_url="http://microblog.test:5000"):
        call(M, "send_reset_mail", ann)
    assert len(sent) == 1, "send_reset_mail() must call send_mail() once."
    to, subject, text = sent[0][:3]
    assert (to, subject) == ("ann@example.com", "Reset your password"), f"The mail goes to {to!r} with the subject {subject!r}."
    assert "http://microblog.test:5000/reset_password/TOKEN" in text, "The mail needs the full address of the page. Use url_for(..., _external=True)."
    assert "Hi ann" in text, "Render the template mail/reset_password.txt with user=user."


def test_request_reset(ann, monkeypatch):
    sent = []
    monkeypatch.setattr(load(M), "send_reset_mail", sent.append)
    call(M, "request_reset", "ann@example.com")
    assert [u.username for u in sent] == ["ann"], "request_reset() must send a mail to the user with that address."
    call(M, "request_reset", "nobody@example.com")
    assert len(sent) == 1, "Without a user with that address, nothing is sent."


def test_change_password(ann, db):
    from werkzeug.security import check_password_hash

    call(M, "change_password", ann, NEW)
    db.session.rollback()  # only what was committed is left
    assert check_password_hash(ann.password_hash, NEW), "change_password() must store the new password and commit."


def test_the_whole_way_in_the_browser(ann, client):
    assert 'href="/reset_password"' in page(client, "/login"), "The login page needs a link to /reset_password."
    known = submit(client, "/reset_password", follow=True, email="ann@example.com").text
    unknown = submit(client, "/reset_password", follow=True, email="nobody@example.com").text
    said = [re.findall(r'class="message">([^<]+)', html) for html in (known, unknown)]
    assert said[0] and said[0] == said[1], f"A known and an unknown address must get the same message, not {said}."
    assert len(mails()) == 1, f"There are {len(mails())} mails in outbox/, expected 1."
    link = re.search(r"http://localhost(/reset_password/\S+)", mails()[0].get_content())
    assert link, "The mail in outbox/ has no link to the page for the new password."
    r = submit(client, link.group(1), password=NEW, password2=NEW)
    assert r.status_code == 302 and r.location == "/login", "After the new password, the browser goes to the login page."
    again = client.get(link.group(1))
    assert again.status_code == 302, "The same link must not work a second time."
    r = submit(client, "/login", username="ann", password=PASSWORD)
    assert "/login" in r.location, "The old password still works."
    log_in(client, "ann", NEW)


def test_git_leaves_the_mails_out():
    lines = (ROOT / ".gitignore").read_text(encoding="utf-8").split()
    assert {"outbox/", "outbox", "/outbox/", "/outbox"} & set(lines), "Add a line outbox/ to .gitignore. The mails hold links that work."
