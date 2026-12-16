# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return the first and the last character of `word`, joined. Example: `first_last("python")` returns `"pn"`.
# Uses: indexing, `[-1]`
def first_last(word):
    # [0] is the first character, [-1] the last.
    return word[0] + word[-1]


# Drill 2: Return `word` without its first and last characters. Example: `middle("python")` returns `"ytho"`.
# Uses: slicing
def middle(word):
    # Start at 1, stop one before the end.
    return word[1:-1]


# Drill 3: Return `name` with the spaces at both ends removed, in lower case. Example: `tidy("  Ada ")` returns `"ada"`.
# Uses: `strip()`, `lower()`
def tidy(name):
    # Each method returns a new string, so the calls chain.
    return name.strip().lower()


# Drill 4: Return the words of `sentence` joined with `-` between them, with no spaces left. Example: `dashed("to be or not")` returns `"to-be-or-not"`.
# Uses: `split()`, `join()`
def dashed(sentence):
    # split() with no argument also drops extra spaces;
    # join() then puts "-" between the pieces.
    return "-".join(sentence.split())


# Drill 5: Return `True` if `email` contains an `@`, and `False` if not. Example: `has_at("ana@example.com")` returns `True`.
# Uses: `in`
def has_at(email):
    # in already gives True or False.
    return "@" in email


# Drill 6: Return `word` with a row of `=` on each side, each row as long as `word`. Example: `banner("Box")` returns `"===Box==="`.
# Uses: `+`, `*`, `len()`
def banner(word):
    # "=" * 3 is "===", so the row matches the word's length.
    row = "=" * len(word)
    return row + word + row


# Drill 7: Return how many of the characters in `text` are vowels: a, e, i, o or u, in lower case. Example: `count_vowels("banana")` returns `3`.
# Uses: a `for` loop over characters, `if`, `in`
def count_vowels(text):
    count = 0
    for ch in text:
        # in works on strings: is ch one of these five letters?
        if ch in "aeiou":
            count += 1
    return count
