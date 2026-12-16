# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import re


# Drill 1: Return a list of every run of exactly four digits in `text`, as strings. Example: `find_years("born 1990, moved 2015")` returns `["1990", "2015"]`.
# Uses: `re.findall`, `\d{4}`, `\b`
def find_years(text):
    pass


# Drill 2: Return `True` if the whole of `s` is `#` and then six hex digits (0-9, a-f, A-F). Example: `is_hex_colour("#1a2B3c")` returns `True`.
# Uses: `re.fullmatch`, a character class
def is_hex_colour(s):
    pass


# Drill 3: Return the year, month and day of a `YYYY-MM-DD` date as a tuple of ints, or `None` when `s` is not one. Example: `split_date("2026-12-16")` returns `(2026, 12, 16)`.
# Uses: groups, `m.groups()`
def split_date(s):
    pass


# Drill 4: Turn every `"Last, First"` in `text` into `"First Last"`. Example: `swap_names("Lovelace, Ada")` returns `"Ada Lovelace"`.
# Uses: `re.sub` with `\1` and `\2`
def swap_names(text):
    pass
