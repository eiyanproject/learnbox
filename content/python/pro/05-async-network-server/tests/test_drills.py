import drills


def test_drill_01_parse_command():
    got = drills.parse_command(b"set k hello world\n")
    assert got == ("SET", ["k", "hello world"]), 'parse_command(b"set k hello world\\n") returned ' + repr(got) + ', expected ("SET", ["k", "hello world"])'
    got = drills.parse_command(b"GET k\n")
    assert got == ("GET", ["k"]), 'parse_command(b"GET k\\n") returned ' + repr(got) + ', expected ("GET", ["k"])'
    got = drills.parse_command(b"   \n")
    assert got == None, 'parse_command(b"   \\n") returned ' + repr(got) + ', expected None'


def test_drill_02_reply():
    got = drills.reply(True, "1")
    assert got == b"OK 1\n", 'reply(True, "1") returned ' + repr(got) + ', expected b"OK 1\\n"'
    got = drills.reply(False, "no key")
    assert got == b"ERR no key\n", 'reply(False, "no key") returned ' + repr(got) + ', expected b"ERR no key\\n"'
