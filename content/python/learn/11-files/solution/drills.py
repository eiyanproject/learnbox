# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import csv
import json
from pathlib import Path


# Drill 1: Return the first line of the file at `path`, without its line break. Example: for a file holding `"hi\nthere\n"`, `first_line(path)` returns `"hi"`.
# Uses: `with open(...)`, a `for` loop, `rstrip`
def first_line(path):
    with open(path) as f:
        for line in f:
            # The first time round is the first line, its \n included;
            # return ends the loop there.
            return line.rstrip("\n")


# Drill 2: Write each string in `lines` to the file at `path`, one per line, replacing what was there. Example: `save_lines(path, ["a", "b"])` leaves the file holding `"a\nb\n"`.
# Uses: mode `"w"`, `write`
def save_lines(path, lines):
    with open(path, "w") as f:
        for line in lines:
            # write adds no line break of its own.
            f.write(line + "\n")


# Drill 3: Return the extension of the file name in `path`, without the dot. Example: `extension("data/scores.csv")` returns `"csv"`.
# Uses: `Path(...).suffix`
def extension(path):
    # suffix is ".csv"; the slice drops the dot.
    return Path(path).suffix[1:]


# Drill 4: Return a list of the `name` column of the CSV file at `path`, which has a header row. Example: for `"name,score\nana,9\nbo,7\n"`, it returns `["ana", "bo"]`.
# Uses: `csv.DictReader`
def names_from_csv(path):
    with open(path, newline="") as f:
        # Each row is a dict keyed by the header.
        return [row["name"] for row in csv.DictReader(f)]


# Drill 5: Return the value under `key` in the JSON file at `path`, which holds one object. Example: for a file holding `{"size": 14}`, `read_setting(path, "size")` returns `14`.
# Uses: `json.loads` or `json.load`
def read_setting(path, key):
    with open(path) as f:
        # json.load reads the file and turns the object into a dict.
        return json.load(f)[key]
