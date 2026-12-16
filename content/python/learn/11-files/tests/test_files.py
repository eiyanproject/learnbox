import json

from files import average_score, count_lines, update_settings, write_report


def test_count_lines_skips_blank(tmp_path):
    p = tmp_path / "notes.txt"
    p.write_text("one\n\ntwo\n   \nthree\n")
    got = count_lines(p)
    assert got == 3, (
        f"count_lines returned {got!r} for 'one', '', 'two', '   ', 'three'; "
        "expected 3. A line of only spaces is blank: test line.strip()"
    )


def test_count_lines_accepts_str_path(tmp_path):
    p = tmp_path / "a.txt"
    p.write_text("x\ny")
    got = count_lines(str(p))
    assert got == 2, (
        f"count_lines(a str path) returned {got!r}; expected 2. open() "
        "accepts a str or a Path, and the last line may have no line break"
    )


def test_write_report_sorted(tmp_path):
    p = tmp_path / "report.txt"
    write_report(p, {"budi": 81, "ana": 92})
    got = p.read_text()
    assert got == "ana: 92\nbudi: 81\n", (
        f"the report file holds {got!r}; expected 'ana: 92\\nbudi: 81\\n': "
        "sorted by name, each line ending in \\n"
    )


def test_write_report_overwrites(tmp_path):
    p = tmp_path / "report.txt"
    p.write_text("old contents\n")
    write_report(p, {"x": 1})
    got = p.read_text()
    assert got == "x: 1\n", (
        f"the report file holds {got!r}; expected only 'x: 1\\n'. Open "
        "with \"w\" so the old contents are replaced"
    )


def test_average_score(tmp_path):
    p = tmp_path / "scores.csv"
    p.write_text("name,score\nana,90\nbudi,75\ncitra,82\n")
    got = average_score(p)
    assert got == 82.3, (
        f"average_score returned {got!r} for scores 90, 75, 82; expected "
        "82.3 (247 / 3 rounded to 1 decimal)"
    )


def test_average_score_empty(tmp_path):
    p = tmp_path / "scores.csv"
    p.write_text("name,score\n")
    got = average_score(p)
    assert got == 0.0, (
        f"average_score returned {got!r} for a file with only a header; "
        "expected 0.0. Check for no rows before dividing"
    )


def test_update_settings_new_file(tmp_path):
    p = tmp_path / "settings.json"
    got = update_settings(p, {"theme": "dark"})
    assert got == {"theme": "dark"}, (
        f"update_settings on a missing file returned {got!r}; start from {{}} "
        "and return {'theme': 'dark'}"
    )
    assert p.exists(), "update_settings must write the file, even when it did not exist"
    saved = json.loads(p.read_text())
    assert saved == {"theme": "dark"}, f"the file holds {saved!r}; expected {{'theme': 'dark'}} as JSON"


def test_update_settings_merges(tmp_path):
    p = tmp_path / "settings.json"
    p.write_text(json.dumps({"theme": "light", "size": 14}))
    result = update_settings(p, {"theme": "dark"})
    assert result == {"theme": "dark", "size": 14}, (
        f"update_settings returned {result!r}; expected {{'theme': 'dark', "
        "'size': 14}: keep 'size' from the file and replace 'theme'"
    )
    saved = json.loads(p.read_text())
    assert saved == {"theme": "dark", "size": 14}, (
        f"the file holds {saved!r}; write the merged settings back as JSON"
    )
