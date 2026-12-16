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


def test_drill_04_word_count():
    got = drills.word_count("to be or not")
    assert got == 4, 'word_count("to be or not") returned ' + repr(got) + ', expected 4'
    got = drills.word_count("  one   two ")
    assert got == 2, 'word_count("  one   two ") returned ' + repr(got) + ', expected 2'
    got = drills.word_count("")
    assert got == 0, 'word_count("") returned ' + repr(got) + ', expected 0'


def test_drill_05_has_at():
    got = drills.has_at("ana@example.com")
    assert got == True, 'has_at("ana@example.com") returned ' + repr(got) + ', expected True'
    got = drills.has_at("ana.example.com")
    assert got == False, 'has_at("ana.example.com") returned ' + repr(got) + ', expected False'


def test_drill_06_underline():
    got = drills.underline("Box")
    assert got == "Box\n---", 'underline("Box") returned ' + repr(got) + ', expected "Box\\n---"'
    got = drills.underline("Python")
    assert got == "Python\n------", 'underline("Python") returned ' + repr(got) + ', expected "Python\\n------"'


def test_drill_07_count_vowels():
    got = drills.count_vowels("banana")
    assert got == 3, 'count_vowels("banana") returned ' + repr(got) + ', expected 3'
    got = drills.count_vowels("rhythm")
    assert got == 0, 'count_vowels("rhythm") returned ' + repr(got) + ', expected 0'
    got = drills.count_vowels("aeiou")
    assert got == 5, 'count_vowels("aeiou") returned ' + repr(got) + ', expected 5'
