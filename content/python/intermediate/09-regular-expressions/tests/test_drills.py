import drills


def test_drill_01_find_years():
    got = drills.find_years("born 1990, moved 2015")
    assert got == ["1990", "2015"], 'find_years("born 1990, moved 2015") returned ' + repr(got) + ', expected ["1990", "2015"]'
    got = drills.find_years("code 123456")
    assert got == [], 'find_years("code 123456") returned ' + repr(got) + ', expected []'


def test_drill_02_is_hex_colour():
    got = drills.is_hex_colour("#1a2B3c")
    assert got == True, 'is_hex_colour("#1a2B3c") returned ' + repr(got) + ', expected True'
    got = drills.is_hex_colour("#1a2B3")
    assert got == False, 'is_hex_colour("#1a2B3") returned ' + repr(got) + ', expected False'
    got = drills.is_hex_colour("#1a2B3cd")
    assert got == False, 'is_hex_colour("#1a2B3cd") returned ' + repr(got) + ', expected False'
    got = drills.is_hex_colour("1a2B3c")
    assert got == False, 'is_hex_colour("1a2B3c") returned ' + repr(got) + ', expected False'


def test_drill_03_split_date():
    got = drills.split_date("2026-12-16")
    assert got == (2026, 12, 16), 'split_date("2026-12-16") returned ' + repr(got) + ', expected (2026, 12, 16)'
    got = drills.split_date("16/12/2026")
    assert got == None, 'split_date("16/12/2026") returned ' + repr(got) + ', expected None'


def test_drill_04_swap_names():
    got = drills.swap_names("Lovelace, Ada")
    assert got == "Ada Lovelace", 'swap_names("Lovelace, Ada") returned ' + repr(got) + ', expected "Ada Lovelace"'
    got = drills.swap_names("Turing, Alan and Hopper, Grace")
    assert got == "Alan Turing and Grace Hopper", 'swap_names("Turing, Alan and Hopper, Grace") returned ' + repr(got) + ', expected "Alan Turing and Grace Hopper"'
