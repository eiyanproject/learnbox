# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Define `Playlist(songs)` that works with `len()`, indexing and `in`, using the list it was given. Example: `len(Playlist(["a", "b"]))` is `2` and `Playlist(["a"])[0]` is `"a"`.
# Uses: `__len__`, `__getitem__`, `__contains__`
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)


# Drill 2: Define `Points(n)` where `a + b` gives a new `Points` of the two totals, and `sum()` of a list of them works too. Example: `(Points(2) + Points(3)).n` is `5`.
# Uses: `__add__`, `__radd__`
class Points:
    def __init__(self, n):
        self.n = n


# Drill 3: Define `Tag(name)` where tags are equal when their names match with capitals ignored, and equal tags hash the same. Example: `Tag("Py") == Tag("py")` is `True` and `{Tag("Py"), Tag("py")}` has one item.
# Uses: `__eq__`, `__hash__`
class Tag:
    def __init__(self, name):
        self.name = name
