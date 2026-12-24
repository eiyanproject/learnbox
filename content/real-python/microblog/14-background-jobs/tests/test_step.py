import email
import json
import shutil
from email import policy

import pytest
import sqlalchemy as sa
from conftest import ROOT, has, load, log_in, make_user, page, submit, write_post

M = "app.exports"


@pytest.fixture
def ann(db, site):
    if "exports" not in site.blueprints:
        pytest.fail("The blueprint exports is not registered yet. Do that in create_app().", pytrace=False)
    if "REDIS_URL" not in site.config:
        pytest.fail("config.py has no REDIS_URL yet.", pytrace=False)
    from redis.exceptions import RedisError

    try:
        jobs().empty()
        for registry in (jobs().failed_job_registry, jobs().finished_job_registry):
            for job_id in registry.get_job_ids():
                registry.remove(job_id, delete_job=True)
    except RedisError as e:
        pytest.fail(f"Redis is not answering, so this could not be checked: {e}", pytrace=False)
    shutil.rmtree(ROOT / "outbox", ignore_errors=True)
    ann, ben = make_user(db, "ann"), make_user(db, "ben")
    for body in ("one", "two", "three"):
        write_post(db, ann, body)
    write_post(db, ben, "not ann's")
    return ann


def jobs():
    return has(M, "queue")()


def work():
    """What worker.py does, until the queue is empty."""
    from rq import SimpleWorker

    queue = jobs()
    SimpleWorker([queue], connection=queue.connection).work(burst=True)
    failed = queue.failed_job_registry.get_job_ids()
    return [queue.fetch_job(i).latest_result().exc_string.strip().splitlines()[-1] for i in failed]


def rows(db):
    db.session.rollback()
    return db.session.scalars(sa.select(has(M, "Export"))).all()


def mails():
    return [email.message_from_bytes(f.read_bytes(), policy=policy.default) for f in sorted((ROOT / "outbox").glob("*.eml"))]


def test_pressing_the_button(ann, client, db):
    log_in(client, "ann")
    r = submit(client, "/exports")
    assert r.status_code == 302, f"The button answered {r.status_code}, expected a redirect."
    found = rows(db)
    assert len(found) == 1 and found[0].status == "waiting", "Pressing the button must save one export that is waiting."
    assert jobs().get_job_ids() == [found[0].id], "The export's id must be the id of the job in the queue."
    assert "waiting" in page(client, "/exports"), "The page must list the export."


def test_the_worker_sends_the_posts(ann, client, db):
    submit(log_in(client, "ann"), "/exports")
    errors = work()
    assert not errors, f"The job failed in the worker with: {errors[-1]}"
    assert [e.status for e in rows(db)] == ["done"], "After the worker ran, the export must be done."
    assert len(mails()) == 1 and mails()[0]["To"] == "ann@example.com", "ann must get one mail."
    files = list(mails()[0].iter_attachments())
    assert [f.get_filename() for f in files] == ["posts.json"], "The mail must have the file posts.json."
    assert [p["body"] for p in json.loads(files[0].get_content())] == ["one", "two", "three"], "The file must hold ann's posts and nobody else's, the oldest first."


def test_a_worker_that_is_faster_than_the_page(ann, client, db, monkeypatch):
    """The worker takes the job the moment it is in the queue."""
    import rq

    put = rq.Queue.enqueue
    errors = []

    def put_and_run(self, *args, **kwargs):
        job = put(self, *args, **kwargs)
        errors.extend(work())
        return job

    monkeypatch.setattr(rq.Queue, "enqueue", put_and_run)
    submit(log_in(client, "ann"), "/exports")
    got = [e.status for e in rows(db)]
    assert got == ["done"], (
        f"The worker was faster than the page, and the export is {got[0] if got else 'missing'}. "
        "Save the row before the job goes into the queue: choose the id yourself and pass it as job_id."
    )


def test_when_the_work_fails(ann, client, db, monkeypatch):
    def broken(*args, **kwargs):
        raise OSError("the disk is full")

    monkeypatch.setattr(load(M), "send_mail", broken)
    log_in(client, "ann")
    submit(client, "/exports")
    errors = work()
    assert errors and "the disk is full" in errors[-1], f"The worker must show the real error, not: {errors[-1] if errors else 'none'}"
    assert "failed" in page(client, "/exports"), "When the work fails, the page must say failed."


def test_when_redis_is_down(ann, client, db, site, monkeypatch):
    log_in(client, "ann")
    monkeypatch.setitem(site.config, "REDIS_URL", "unix:///nowhere/redis.sock")
    r = submit(client, "/exports", follow=True)
    assert "Exports do not work at the moment" in r.text, "With Redis down, the page must say: Exports do not work at the moment."
    assert not [e for e in rows(db) if e.status == "waiting"], (
        "Redis is down, and an export is waiting for a job that does not exist. Set it to failed when enqueue raises RedisError."
    )


def test_the_link_on_your_profile(ann, client):
    log_in(client, "ann")
    assert 'href="/exports"' in page(client, "/user/ann"), "Your own profile needs a link to /exports."
    assert 'href="/exports"' not in page(client, "/user/ben"), "Someone else's profile has no link to /exports."


def test_the_new_libraries_are_written_down():
    lines = (ROOT / "requirements.txt").read_text(encoding="utf-8").lower().split()
    names = {line.split("=")[0].split(">")[0].split("[")[0] for line in lines}
    assert {"redis", "rq"} <= names, "Add redis and rq to requirements.txt, so that others can install the app."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
