# Real World Projects, part 2 - Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans.
> The owner's standing rule: built natively in one session, never by subagents.

**Goal:** Microblog steps 6 to 16, and Redis for the background jobs.

**Architecture:** content only, on the machinery of part 1. No Go or web
change. Redis joins PostgreSQL in `install-projects.sh`.

**Tech Stack:** Flask 3, SQLAlchemy 2, itsdangerous, RQ 3, Redis (Debian's),
gunicorn, pytest.

**Spec:** `docs/superpowers/specs/2026-12-24-real-world-projects-design.md`

## Global Constraints

Those of part 1, and:

- Redis: local socket only (`/run/redis/redis-server.sock`), `port 0`, a
  memory cap of its own.
- A step's checks use only names its text gives. Pages are tested by address,
  so a learner's own way of writing them passes.
- No table change may fail on a database that has rows in it.
- No mail and no page needs the internet.

## What each step fixes in place

| Step | Brings (starter) | Names later steps use |
|---|---|---|
| 6 | - | `User.about_me`, `User.last_seen` (both may be empty), `/user/<username>`, `/edit_profile` |
| 7 | `incident.txt` | `app/errors.py`, `logs/microblog.log` |
| 8 | `app/social.py`, `_follow.html` | `Follow`, `follow`, `unfollow`, `is_following`, `count_followers`, `count_following`, `feed` |
| 9 | - | `POSTS_PER_PAGE`, `/explore`, `_post.html`, `?page=` |
| 10 | `app/mail.py`, `app/passwords.py`, 2 templates | `send_mail`, `outbox/`, `/reset_password/<token>` |
| 11 | - | `create_app(config_class=Config)`, blueprints `main`, `auth`, `errors`; `microblog.app` |
| 12 | - | `app/search.py`: `search_posts(text)`; `Post.search` (generated column, GIN index); `/search?q=` |
| 13 | `app/messages.py`, 3 templates, `notify.js` | `Message`, `send_message`, `inbox`, `unread_count`, `mark_read`, `find_message` |
| 14 | `app/exports.py`, `worker.py`, `exports.html` | `Export`, `REDIS_URL` |
| 15 | - | `app/api/`: `/api/tokens`, `/api/users/<id>`, `/api/posts`, `/api/posts/<id>`; `Token` |
| 16 | - | `/healthz`, `/readyz`, JSON logs, `gunicorn.conf.py`, `APP_ENV`, `TRUSTED_HOSTS` |

## Calls made here

- No pictures of people: Gravatar would send a hash of every address to
  another company.
- Reset tokens are signed with itsdangerous, which Flask already brings, and
  stop working once the password has changed.
- API tokens are stored as hashes, not as the original does.
- The job queue is named after the database, so profiles and checks never take
  each other's jobs, and `.env` needs no change.
- Step 14's bug is upstream's own: `job.get_id()` is gone in RQ 3. It is in
  two places, one in the web app and one in the worker.

## Review Focus

1. Rows from before a migration: no `last_seen`, no password.
2. A learner whose code is laid out differently after step 11.
3. The worker is not running, or Redis is stopped.
4. Someone else's private message, export or token.
5. Two posts with the same time on two pages of results.

## Tasks

- [x] 1. Redis, new libraries and `smoke.py`; shellcheck; install in the dev box.
- [x] 2. Steps 6 to 10; migrations made by Flask in the dev box; verify.
- [x] 3. Steps 11 to 16; the same.
- [x] 4. Full proof: `verify real-python`, unwritten and half-written states
  read for their messages, Catch up at 11 and 16, the pages in a browser, a
  worker and gunicorn within the learner's limits, Redis stopped.
- [x] 5. README, DETAILS, notices, spec status; push to `main`; vault notes.
