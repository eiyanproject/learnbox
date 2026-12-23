"""Put the word lists into the official Python tutorial's pages.

Each page in content/python/tutorial opens with a Chapter 0, like every other
lesson, so its words show their meaning when you point at them. The lists are
ours, not python.org's: edit scripts/python-tutorial-words/<page>.md, then run
this from the repo root (the importer runs it too):

    python scripts/tutorial_words.py content/python/tutorial

Running it again replaces the lists. A page without a list stops it.
"""

import re
import sys
from pathlib import Path

WORDS = Path(__file__).parent / "python-tutorial-words"
START = "## Chapter 0: the words in this lesson"
INTRO = """\
The words and pieces of code in this chapter that may be new to you, with
what they mean. LearnBox added this list; the text after it is python.org's
own. Read the list first, or point at an underlined word in the text to see
its meaning there (on a phone, tap it)."""
OLD = "Converted to Markdown; the wording is unchanged."
NEW = "Converted to Markdown; the wording is unchanged. Chapter 0, the word list, is LearnBox's own."


def add(page: Path) -> None:
    words = (WORDS / f"{page.parent.name}.md").read_text(encoding="utf-8").strip()
    text = page.read_text(encoding="utf-8")
    _, front, body = text.split("---\n", 2)
    if body.lstrip().startswith(START):
        body = re.split(r"^---\n", body, maxsplit=1, flags=re.M)[1]
    if NEW not in front:
        if OLD not in front:
            raise ValueError(f"{page}: the source line has changed")
        front = front.replace(OLD, NEW)
    page.write_text(
        f"---\n{front}---\n\n{START}\n\n{INTRO}\n\n{words}\n\n---\n\n{body.strip()}\n",
        encoding="utf-8", newline="\n",
    )


def main(tutorial: Path) -> None:
    pages = sorted(tutorial.glob("*/lesson.md"))
    missing = {p.parent.name for p in pages} ^ {w.stem for w in WORDS.glob("*.md")}
    if missing:
        raise SystemExit(f"a page without a word list, or a list without a page: {sorted(missing)}")
    for page in pages:
        add(page)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
