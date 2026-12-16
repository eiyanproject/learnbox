import csv
import json
from pathlib import Path


def count_lines(path):
    count = 0
    with open(path) as f:
        for line in f:  # one line at a time, each ending in "\n"
            if line.strip():  # "" after strip means the line was blank
                count += 1
    return count


def write_report(path, scores):
    # "w" empties the file first, so an old report never survives.
    with open(path, "w") as f:
        for name, score in sorted(scores.items()):
            f.write(f"{name}: {score}\n")  # write adds no line break itself


def average_score(csv_path):
    with open(csv_path, newline="") as f:
        # Every CSV value is a string, so convert before adding up.
        scores = [float(row["score"]) for row in csv.DictReader(f)]
    if not scores:
        return 0.0  # no rows: avoid dividing by zero
    return round(sum(scores) / len(scores), 1)


def update_settings(path, changes):
    path = Path(path)  # accept a str too, and get .exists()
    if path.exists():
        settings = json.loads(path.read_text())
    else:
        settings = {}
    for key, value in changes.items():
        settings[key] = value  # new keys are added, existing ones replaced
    path.write_text(json.dumps(settings, indent=2))
    return settings
