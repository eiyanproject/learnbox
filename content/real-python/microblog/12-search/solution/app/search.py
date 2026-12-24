"""Searching in posts, with PostgreSQL's full-text search."""

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import websearch_to_tsquery

from app.models import Post


def search_posts(text):
    """Return a query for the posts that match, the best match first."""
    # Reads what people type, quotes and minus signs too, and never fails.
    wanted = websearch_to_tsquery("english", text)
    return (
        sa.select(Post)
        .where(Post.search.op("@@")(wanted))
        .order_by(sa.func.ts_rank(Post.search, wanted).desc(), Post.timestamp.desc(), Post.id.desc())
    )
