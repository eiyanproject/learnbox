# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import csv
import json
from pathlib import Path


# Drill 1: Return the first line of the file at `path`, without its line break. Example: for a file holding `"hi\nthere\n"`, `first_line(path)` returns `"hi"`.
# Uses: `with open(...)`, `readline` or a `for` loop, `rstrip`
def first_line(path):
    pass


# Drill 2: Write each string in `lines` to the file at `path`, one per line, replacing what was there. Example: `save_lines(path, ["a", "b"])` leaves the file holding `"a\nb\n"`.
# Uses: mode `"w"`, `write`
def save_lines(path, lines):
    pass


# Drill 3: Return the extension of the file name in `path`, without the dot. Example: `extension("data/scores.csv")` returns `"csv"`.
# Uses: `Path(...).suffix`
def extension(path):
    pass


# Drill 4: Return a list of the `name` column of the CSV file at `path`, which has a header row. Example: for `"name,score\nana,9\nbo,7\n"`, it returns `["ana", "bo"]`.
# Uses: `csv.DictReader`
def names_from_csv(path):
    pass


# Drill 5: Return the value under `key` in the JSON file at `path`, which holds one object. Example: for a file holding `{"size": 14}`, `read_setting(path, "size")` returns `14`.
# Uses: `json.loads` or `json.load`
def read_setting(path, key):
    pass
