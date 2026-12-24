"""Fill the database with a few people and posts to look at.

Run it with:  python seed.py
It does nothing when there are users already.
"""

from datetime import datetime, timedelta, timezone

import sqlalchemy as sa

from app import db
from app.models import Post, User
from microblog import app

POSTS = [
    ("susan", "The new cinema is great."),
    ("john", "Beautiful day in Portland!"),
    ("mary", "Reading a book about databases."),
    ("susan", "Does anyone want to go hiking on Sunday?"),
    ("john", "Yes! Which trail?"),
]


def main():
    if db.session.scalar(sa.select(User).limit(1)):
        print("There are users already: nothing to do.")
        return
    users = {name: User(username=name, email=f"{name}@example.com") for name in ("john", "susan", "mary")}
    db.session.add_all(users.values())
    start = datetime.now(timezone.utc) - timedelta(hours=len(POSTS))
    for hours, (name, body) in enumerate(POSTS):
        db.session.add(Post(author=users[name], body=body, timestamp=start + timedelta(hours=hours)))
    db.session.commit()
    print(f"Added {len(users)} users and {len(POSTS)} posts.")


if __name__ == "__main__":
    with app.app_context():
        main()
