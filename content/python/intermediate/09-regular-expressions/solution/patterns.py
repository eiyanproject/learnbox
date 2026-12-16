import re

# Compiled once, at import; named groups give the dict keys directly.
LOG_LINE = re.compile(r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>[A-Z]+) (?P<message>.+)")


def find_hashtags(text):
    # With one group, findall returns only the group: the tag without #.
    return re.findall(r"#(\w+)", text)


def parse_log_line(line):
    # strip() drops the trailing newline; fullmatch rejects anything extra.
    m = LOG_LINE.fullmatch(line.strip())
    return m.groupdict() if m else None


def is_valid_username(name):
    # One letter, then 2 to 15 more: 3 to 16 in total. fullmatch, not
    # search, so "ana\n" or "xx_ana" cannot pass on a valid part.
    return re.fullmatch(r"[a-z][a-z0-9_]{2,15}", name) is not None


def normalize_phone(s):
    digits = re.sub(r"\D", "", s)  # \D is any non-digit
    return re.sub(r"^0", "62", digits)  # ^ anchors it: only a leading 0


def mask_emails(text):
    # Group 1 captures the domain so \1 can put it back; (?:...) repeats
    # ".part" without adding another group.
    return re.sub(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)", r"***@\1", text)
