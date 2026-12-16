from patterns import find_hashtags, is_valid_username, mask_emails, normalize_phone, parse_log_line


def test_hashtags():
    got = find_hashtags("#python and #re_2, not a#b? #3d")
    assert got == ["python", "re_2", "b", "3d"], (
        f"find_hashtags gave {got!r}; expected ['python', 're_2', 'b', '3d']: capture \\w+ after each #"
    )
    got = find_hashtags("no tags")
    assert got == [], f"find_hashtags('no tags') gave {got!r}, expected []"


def test_parse_log_line():
    got = parse_log_line("2026-09-18 ERROR disk full")
    assert got == {"date": "2026-09-18", "level": "ERROR", "message": "disk full"}, (
        f"parse_log_line('2026-09-18 ERROR disk full') returned {got!r}"
    )
    got = parse_log_line("2026-01-02 INFO started worker 3\n")
    assert got is not None and got["message"] == "started worker 3", (
        f"a line ending in a newline gave {got!r}; strip the line before matching"
    )


def test_parse_log_line_rejects():
    for line in ["18-09-2026 ERROR x", "2026-09-18 error lowercase level", "2026-09-18 WARN", ""]:
        got = parse_log_line(line)
        assert got is None, f"parse_log_line({line!r}) returned {got!r}; that line has the wrong shape, so return None"


def test_valid_usernames():
    for ok in ["ana", "budi_99", "a" * 16, "x_1"]:
        assert is_valid_username(ok), f"is_valid_username({ok!r}) is false, but it is a valid name"


def test_invalid_usernames():
    for bad in ["an", "a" * 17, "9lives", "Ana", "ana-b", "ana b", "_ana", "ana\n"]:
        assert not is_valid_username(bad), (
            f"is_valid_username({bad!r}) is true, but it is not valid: use re.fullmatch so the whole name is checked"
        )


def test_normalize_phone():
    for raw, want in [("0812-3456 789", "628123456789"), ("+62 812 3456 789", "628123456789"),
                      ("(021) 555 0100", "62215550100")]:
        got = normalize_phone(raw)
        assert got == want, f"normalize_phone({raw!r}) returned {got!r}, expected {want!r}"


def test_normalize_phone_only_leading_zero():
    got = normalize_phone("8100")
    assert got == "8100", f"normalize_phone('8100') returned {got!r}; only a leading 0 becomes 62"


def test_mask_emails():
    for text, want in [("mail ana.b@x.io now", "mail ***@x.io now"),
                       ("a@b.com, c+d@mail.co.id", "***@b.com, ***@mail.co.id"),
                       ("no email @ here", "no email @ here")]:
        got = mask_emails(text)
        assert got == want, f"mask_emails({text!r}) returned {got!r}, expected {want!r}"
