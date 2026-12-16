import drills


def test_drill_01_first_line(tmp_path):
    p = tmp_path / "a.txt"
    p.write_text("hi\nthere\n")
    got = drills.first_line(p)
    assert got == "hi", "first_line on a file of 'hi\\nthere\\n' returned " + repr(got) + ", expected 'hi'"


def test_drill_02_save_lines(tmp_path):
    p = tmp_path / "out.txt"
    p.write_text("old\n")
    drills.save_lines(p, ["a", "b"])
    got = p.read_text()
    assert got == "a\nb\n", "after save_lines(path, ['a', 'b']) the file holds " + repr(got) + ", expected 'a\\nb\\n'"


def test_drill_03_extension():
    got = drills.extension("data/scores.csv")
    assert got == "csv", 'extension("data/scores.csv") returned ' + repr(got) + ', expected "csv"'
    got = drills.extension("notes.txt")
    assert got == "txt", 'extension("notes.txt") returned ' + repr(got) + ', expected "txt"'
    got = drills.extension("README")
    assert got == "", 'extension("README") returned ' + repr(got) + ', expected ""'


def test_drill_04_names_from_csv(tmp_path):
    p = tmp_path / "s.csv"
    p.write_text("name,score\nana,9\nbo,7\n")
    got = drills.names_from_csv(p)
    assert got == ["ana", "bo"], "names_from_csv returned " + repr(got) + ", expected ['ana', 'bo']"


def test_drill_05_read_setting(tmp_path):
    p = tmp_path / "s.json"
    p.write_text('{"theme": "dark", "size": 14}')
    got = drills.read_setting(p, "size")
    assert got == 14, "read_setting(path, 'size') returned " + repr(got) + ", expected 14"
