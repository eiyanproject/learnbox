import drills


def test_drill_01_first_last():
    got = drills.first_last("python")
    assert got == "pn", 'first_last("python") returned ' + repr(got) + ', expected "pn"'
    got = drills.first_last("ab")
    assert got == "ab", 'first_last("ab") returned ' + repr(got) + ', expected "ab"'
    got = drills.first_last("x")
    assert got == "xx", 'first_last("x") returned ' + repr(got) + ', expected "xx"'


def test_drill_02_middle():
    got = drills.middle("python")
    assert got == "ytho", 'middle("python") returned ' + repr(got) + ', expected "ytho"'
    got = drills.middle("cat")
    assert got == "a", 'middle("cat") returned ' + repr(got) + ', expected "a"'
    got = drills.middle("ab")
    assert got == "", 'middle("ab") returned ' + repr(got) + ', expected ""'


def test_drill_03_tidy():
    got = drills.tidy("  Ada ")
    assert got == "ada", 'tidy("  Ada ") returned ' + repr(got) + ', expected "ada"'
    got = drills.tidy("BOX")
    assert got == "box", 'tidy("BOX") returned ' + repr(got) + ', expected "box"'
    got = drills.tidy("   ")
    assert got == "", 'tidy("   ") returned ' + repr(got) + ', expected ""'


def test_drill_04_dashed():
    got = drills.dashed("to be or not")
    assert got == "to-be-or-not", 'dashed("to be or not") returned ' + repr(got) + ', expected "to-be-or-not"'
    got = drills.dashed("  one   two ")
    assert got == "one-two", 'dashed("  one   two ") returned ' + repr(got) + ', expected "one-two": split() with no argument drops the extra spaces'
    got = drills.dashed("solo")
    assert got == "solo", 'dashed("solo") returned ' + repr(got) + ', expected "solo": one word needs no dash'


def test_drill_05_has_at():
    got = drills.has_at("ana@example.com")
    assert got == True, 'has_at("ana@example.com") returned ' + repr(got) + ', expected True'
    got = drills.has_at("ana.example.com")
    assert got == False, 'has_at("ana.example.com") returned ' + repr(got) + ', expected False'


def test_drill_06_banner():
    got = drills.banner("Box")
    assert got == "===Box===", 'banner("Box") returned ' + repr(got) + ', expected "===Box==="'
    got = drills.banner("Python")
    assert got == "======Python======", 'banner("Python") returned ' + repr(got) + ', expected "======Python======": each row is as long as the word'
    got = drills.banner("")
    assert got == "", 'banner("") returned ' + repr(got) + ', expected "": an empty word has empty rows'


def test_drill_07_count_vowels():
    got = drills.count_vowels("banana")
    assert got == 3, 'count_vowels("banana") returned ' + repr(got) + ', expected 3'
    got = drills.count_vowels("rhythm")
    assert got == 0, 'count_vowels("rhythm") returned ' + repr(got) + ', expected 0'
    got = drills.count_vowels("aeiou")
    assert got == 5, 'count_vowels("aeiou") returned ' + repr(got) + ', expected 5'
