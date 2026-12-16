import drills


def test_drill_01_playlist():
    p = drills.Playlist(["a", "b"])
    assert len(p) == 2, "len(Playlist(['a', 'b'])) is " + repr(len(p))
    assert p[1] == "b", "Playlist(['a', 'b'])[1] is " + repr(p[1])
    assert "a" in p and "z" not in p, "in does not work on Playlist"
    assert not drills.Playlist([]), "an empty Playlist should be false: bool falls back on __len__"


def test_drill_02_points():
    got = drills.Points(2) + drills.Points(3)
    assert isinstance(got, drills.Points) and got.n == 5, "Points(2) + Points(3) gave " + repr(got)
    got = sum([drills.Points(1), drills.Points(2), drills.Points(4)])
    assert getattr(got, "n", None) == 7, "sum() of Points 1, 2 and 4 gave " + repr(got) + ": sum starts at 0, so add __radd__"


def test_drill_03_tag():
    assert drills.Tag("Py") == drills.Tag("py"), "Tag('Py') == Tag('py') is False"
    assert drills.Tag("Py") != drills.Tag("Go"), "Tag('Py') == Tag('Go') is True"
    try:
        tags = {drills.Tag("Py"), drills.Tag("py")}
    except TypeError:
        assert False, "Tag is unhashable: defining __eq__ removes __hash__, so add one"
    assert len(tags) == 1, "a set of Tag('Py') and Tag('py') has " + str(len(tags)) + " items, expected 1"
