"""Turn the official Python tutorial into the lessons in content/python/tutorial.

The text is the Python documentation's own, unchanged; only the format goes
from reStructuredText to Markdown. Links into the rest of the Python docs
become full docs.python.org addresses, links between chapters become lesson
links. The licence is in THIRD-PARTY-NOTICES.md.

To bring in a newer version, from the repo root (the 3.X branch is what
docs.python.org shows; a release tag misses later corrections):

    git clone --depth 1 --branch 3.X https://github.com/python/cpython.git /tmp/cpython
    docker run --rm -v "$PWD:/w" -v /tmp/cpython/Doc:/doc:ro python:3 sh -c \
      'pip install -q sphinx && python /w/scripts/import-python-tutorial.py /doc 3.X.Y /w/content/python/tutorial'

Lesson folders are named after the chapter files, so progress survives. Each
page's Chapter 0 word list is ours and comes from python-tutorial-words, put in
by tutorial_words.py; a new chapter needs a list there first.
"""

import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from docutils import nodes
from sphinx import addnodes
from sphinx.application import Sphinx
from sphinx.builders import Builder

import tutorial_words

DOCS = "https://docs.python.org/3/"
LESSONS = "/learn/python/tutorial/"
STARTER = "# A blank file for trying things out while you read.\n# Run opens it in the interactive interpreter.\n"

slugs: dict[str, str] = {}  # docname -> lesson folder


class LessonBuilder(Builder):
    """Exists so Sphinx resolves chapter links to lesson addresses."""

    name = "lesson"
    format = "html"
    allow_parallel = False

    def init(self):
        pass

    def get_outdated_docs(self):
        return []

    def get_target_uri(self, docname, typ=None):
        return LESSONS + slugs.get(docname, docname)

    def get_relative_uri(self, from_, to, typ=None):
        return self.get_target_uri(to)

    def prepare_writing(self, docnames):
        pass

    def write_doc(self, docname, doctree):
        pass


def esc(text: str) -> str:
    text = re.sub(r"([\\`*_\[\]<>~|])", r"\\\1", text)
    return re.sub(r"&(?=#?\w+;)", r"\\&", text)


def code_span(text: str) -> str:
    text = text.replace("\n", " ")
    if not text.strip():
        return text
    ticks = "`" * (max((len(m) for m in re.findall("`+", text)), default=0) + 1)
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{ticks}{pad}{text}{pad}{ticks}"


def indent(text: str, by: str) -> str:
    return "\n".join(by + line if line else "" for line in text.split("\n"))


class Writer:
    def __init__(self, numbers):
        self.numbers = numbers  # section id -> "4.1."

    def number(self, section, top=False) -> str:
        for i in [""] if top else ["#" + x for x in section["ids"]]:
            if i in self.numbers:
                return ".".join(map(str, self.numbers[i])) + ". "
        return ""

    # ---- inline

    def inline(self, node) -> str:
        return "".join(self.one(c) for c in node.children)

    def one(self, n) -> str:
        match n:
            case nodes.Text():
                return esc(n.astext()).replace("\n", " ")
            case nodes.literal():
                return code_span(n.astext())
            case nodes.reference():
                inner = self.inline(n)
                if n.get("secnumber"):  # an entry in the table of contents
                    inner = ".".join(map(str, n["secnumber"])) + ". " + inner
                uri = n.get("refuri")
                # A link within the page: headings have no anchors here.
                if not uri or uri.startswith("#"):
                    return inner
                if uri.startswith(LESSONS):
                    uri = uri.split("#")[0]
                return f"[{inner}](<{uri}>)"
            case nodes.strong():
                return f"**{self.inline(n)}**"
            case nodes.emphasis() | nodes.title_reference() | addnodes.literal_emphasis():
                return f"*{self.inline(n)}*"
            case nodes.footnote_reference():
                return f" \\[{n.astext()}\\]"
            case nodes.inline():
                if "kbd" in n.get("classes", []):
                    return code_span(n.astext())
                if "dfn" in n.get("classes", []):
                    return f"*{self.inline(n)}*"
                return self.inline(n)
            case nodes.target() | addnodes.index() | nodes.comment() | nodes.system_message():
                return self.inline(n) if isinstance(n, nodes.target) else ""
            case nodes.problematic():
                raise ValueError(f"unresolved markup: {n.astext()}")
            case _:
                raise ValueError(f"inline {type(n).__name__}: {n.astext()[:80]}")

    # ---- blocks

    def blocks(self, parent, level: int) -> str:
        out = [self.block(c, level) for c in parent.children]
        return "\n\n".join(b for b in out if b)

    def items(self, node, marks, level) -> str:
        out = []
        for item, mark in zip(node.children, marks):
            body = self.blocks(item, level)
            out.append(mark + indent(body, " " * len(mark)).lstrip(" "))
        return "\n\n".join(out)

    def block(self, n, level: int) -> str:
        match n:
            case nodes.section():
                title = n.next_node(nodes.title)
                head = f"{'#' * level} {esc(self.number(n))}{self.inline(title)}"
                rest = nodes.container("", *[c for c in n.children if c is not title])
                return head + "\n\n" + self.blocks(rest, level + 1)
            case addnodes.compact_paragraph() if isinstance(n[0], nodes.bullet_list):
                return self.blocks(n, level)  # the table of contents
            case nodes.paragraph() | addnodes.compact_paragraph():
                return self.guard(self.inline(n))
            case nodes.rubric():
                return f"**{self.inline(n)}**"
            case nodes.literal_block() | nodes.doctest_block():
                return self.code(n)
            case nodes.bullet_list():
                return self.items(n, ["- "] * len(n.children), level)
            case nodes.enumerated_list():
                start = n.get("start", 1)
                return self.items(n, [f"{start + i}. " for i in range(len(n.children))], level)
            case nodes.definition_list():
                out = []
                for item in n.children:
                    terms = ", ".join(self.inline(t) for t in item.children if isinstance(t, nodes.term))
                    body = "\n\n".join(
                        self.blocks(d, level) for d in item.children if isinstance(d, nodes.definition)
                    )
                    out.append(f"- {terms}\n\n{indent(body, '  ')}")
                return "\n\n".join(out)
            case addnodes.desc():
                sigs = [code_span(self.signature(s)) for s in n.children if isinstance(s, addnodes.desc_signature)]
                body = "\n\n".join(
                    self.blocks(c, level) for c in n.children if isinstance(c, addnodes.desc_content)
                )
                return "- " + ", ".join(sigs) + (f"\n\n{indent(body, '  ')}" if body else "")
            case nodes.block_quote():
                return self.quote(self.blocks(n, level))
            case nodes.note() | nodes.tip() | nodes.warning() | addnodes.seealso():
                name = {"note": "Note", "tip": "Tip", "warning": "Warning", "seealso": "See also"}[type(n).__name__]
                return self.quote(f"**{name}**\n\n{self.blocks(n, level)}")
            case nodes.footnote():
                label = n.next_node(nodes.label)
                rest = nodes.container("", *[c for c in n.children if c is not label])
                return f"\\[{label.astext()}\\] " + self.blocks(rest, level)
            case nodes.line_block():
                return "\\\n".join(self.inline(x) for x in n.children)
            case nodes.container() | nodes.compound() | addnodes.only():
                return self.blocks(n, level)
            case (
                nodes.comment() | nodes.target() | nodes.substitution_definition()
                | addnodes.index() | addnodes.highlightlang()
            ):
                return ""
            case _:
                raise ValueError(f"block {type(n).__name__}: {n.astext()[:80]}")

    def signature(self, n) -> str:
        """A method heading as the site prints it: index(value[, start[, stop]])."""
        if not n.children:
            return n.astext()
        if not isinstance(n, (addnodes.desc_parameterlist, addnodes.desc_optional)):
            return "".join(self.signature(c) for c in n.children)
        optional = isinstance(n, addnodes.desc_optional)
        out = ", " if optional else ""
        for i, c in enumerate(n.children):
            comma = i and not isinstance(c, addnodes.desc_optional)
            out += (", " if comma else "") + self.signature(c)
        return f"[{out}]" if optional else f"({out})"

    @staticmethod
    def guard(text: str) -> str:
        """Keep a paragraph from being read as a list, heading or rule."""
        text = re.sub(r"^(\d+)([.)])(?=\s)", r"\1\\\2", text)
        return re.sub(r"^([-+#=])", r"\\\1", text)

    @staticmethod
    def quote(text: str) -> str:
        return "\n".join(("> " + line).rstrip() for line in text.split("\n"))

    @staticmethod
    def code(n) -> str:
        text = n.astext().rstrip("\n")
        lang = n.get("language", "python3")
        if ">>>" in text and lang in ("python3", "python", "default", "pycon", "pycon3"):
            tag = "pycon"
        else:
            tag = {"python3": "python", "default": "python", "shell-session": "console",
                   "none": "text"}.get(lang, lang)
        fence = "`" * max(3, *(len(m) + 1 for m in re.findall("`+", text)), 3)
        return f"{fence}{tag}\n{text}\n{fence}"


def loose_reference(app, env, node, contnode):
    """:func:`range` names a class; the real docs link it all the same."""
    for kind, items in env.intersphinx_inventory.items():
        if kind.startswith("py:") and node.get("reftarget") in items:
            return nodes.reference("", "", contnode, refuri=items[node["reftarget"]].uri, internal=False)
    return None


def main(doc: Path, version: str, out: Path) -> None:
    work = Path(tempfile.mkdtemp())
    src = work / "src"
    shutil.copytree(doc / "tutorial", src / "tutorial")
    (src / "contents.rst").write_text("Contents\n========\n\n.. toctree::\n\n   tutorial/index\n")
    (src / "conf.py").write_text(
        "project = 'Python'\n"
        f"version = {version.rsplit('.', 1)[0]!r}\nrelease = {version!r}\n"
        "root_doc = 'contents'\nhighlight_language = 'python3'\n"
        "extensions = ['sphinx.ext.intersphinx', 'sphinx.ext.doctest', 'sphinx.ext.extlinks']\n"
        f"intersphinx_mapping = {{'python': ({DOCS!r}, None)}}\n"
        f"extlinks = {{'source': ('https://github.com/python/cpython/tree/{version.rsplit('.', 1)[0]}/%s', '%s')}}\n"
        "nitpicky = True\n"
        # The two names Python's own conf.py defines for the interpreter chapter.
        "rst_epilog = '.. |python_x_dot_y_literal| replace:: ``python{0}``\\n"
        ".. |usr_local_bin_python_x_dot_y_literal| replace:: ``/usr/local/bin/python{0}``'.format(version)\n"
    )
    index = (src / "tutorial/index.rst").read_text(encoding="utf-8")
    toc = index[index.index(".. toctree::"):]
    chapters = [m for m in re.findall(r"^   (\w+)\.rst\s*$", toc, re.M)]
    for i, name in enumerate(["index", *chapters]):
        slugs[f"tutorial/{name}"] = f"{i:02d}-{'about' if name == 'index' else name}"

    app = Sphinx(src, src, work / "out", work / "trees", "dummy", status=None, tags=["html"])
    app.add_builder(LessonBuilder)
    app.connect("missing-reference", loose_reference, priority=900)  # after intersphinx
    app.build(force_all=True)
    builder = LessonBuilder(app, app.env)
    app.builder = builder

    if out.exists():
        shutil.rmtree(out)
    for order, (docname, slug) in enumerate(slugs.items()):
        tree = app.env.get_and_resolve_doctree(docname, builder, tags=app.tags)
        w = Writer(app.env.toc_secnumbers.get(docname, {}))
        section = tree.next_node(nodes.section)
        title_node = section.next_node(nodes.title)
        title = w.number(section, top=True) + title_node.astext()
        body = w.blocks(nodes.container("", *[c for c in section.children if c is not title_node]), 2)
        heads = [s.next_node(nodes.title).astext() for s in section.children if isinstance(s, nodes.section)]
        summary = "; ".join(heads) or "From the official Python tutorial."
        page = DOCS + docname + ".html"
        source = (
            f"[{title}]({page}) from the Python {version} documentation, "
            "© 2001 Python Software Foundation, under the "
            f"[PSF License Version 2]({DOCS}license.html). "
            "Converted to Markdown; the wording is unchanged."
        )
        front = {"title": title, "summary": summary, "order": order, "files": ["try.py"],
                 "run": "python -i try.py", "source": source}
        lesson = out / slug
        (lesson / "starter").mkdir(parents=True)
        text = "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in front.items())
        (lesson / "lesson.md").write_text(f"{text}---\n\n{body}\n", encoding="utf-8", newline="\n")
        (lesson / "starter/try.py").write_text(STARTER, encoding="utf-8", newline="\n")
        print(f"{slug:24} {title}")
    tutorial_words.main(out)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
