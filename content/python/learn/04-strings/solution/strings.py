def initials(full_name):
    # split() with no argument ignores extra spaces, so no word is empty.
    result = ""
    for word in full_name.split():
        result += word[0]
    return result.upper()


def is_palindrome(text):
    # Clean first: keep letters only, in one case, so spaces, punctuation
    # and capitals cannot make two matching ends look different.
    cleaned = ""
    for ch in text.lower():
        if ch.isalpha():
            cleaned += ch
    return cleaned == cleaned[::-1]


def mask_card(number):
    # len(number) - 4 stars keep the result as long as the input; for a
    # four-digit input that is 0 stars, and "*" * 0 is "".
    return "*" * (len(number) - 4) + number[-4:]


def slugify(title):
    # split() drops spaces at the ends and collapses runs between words.
    return "-".join(title.lower().split())
