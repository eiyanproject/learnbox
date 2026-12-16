from strings import initials, is_palindrome, mask_card, slugify


def test_initials_two_words():
    got = initials("ada lovelace")
    assert got == "AL", (
        f"initials('ada lovelace') returned {got!r}; expected 'AL': the "
        "first letter of each word, upper-cased"
    )


def test_initials_three_words_and_extra_spaces():
    got = initials("  grace  brewster hopper ")
    assert got == "GBH", (
        f"initials('  grace  brewster hopper ') returned {got!r}; expected "
        "'GBH'. split() with no argument skips the extra spaces"
    )


def test_palindrome_plain_words():
    assert is_palindrome("racecar") is True, "'racecar' reads the same backwards: return True"
    assert is_palindrome("python") is False, "'python' is not a palindrome: return False"


def test_palindrome_ignores_case_spaces_and_punctuation():
    assert is_palindrome("Never odd or even") is True, (
        "'Never odd or even' should be True: lower-case it and keep only "
        "the letters before comparing"
    )
    assert is_palindrome("A man, a plan, a canal: Panama!") is True, (
        "'A man, a plan, a canal: Panama!' should be True: commas, colons "
        "and ! must be dropped too (ch.isalpha())"
    )


def test_mask_card():
    got = mask_card("4111111111111111")
    assert got == "************1111", (
        f"mask_card('4111111111111111') returned {got!r}; expected 12 stars "
        "then '1111'"
    )
    got = mask_card("12345")
    assert got == "*2345", f"mask_card('12345') returned {got!r}; expected '*2345'"


def test_mask_card_short():
    got = mask_card("1234")
    assert got == "1234", (
        f"mask_card('1234') returned {got!r}; with only four characters "
        "there is nothing to hide"
    )


def test_slugify():
    got = slugify("  Hello World  From Python ")
    assert got == "hello-world-from-python", (
        f"slugify returned {got!r}; expected 'hello-world-from-python': "
        "lower case, single hyphens, no spaces at the ends"
    )
    got = slugify("Learnbox")
    assert got == "learnbox", f"slugify('Learnbox') returned {got!r}; expected 'learnbox'"
