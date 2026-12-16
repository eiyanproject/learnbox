import drills


def test_drill_01_make_parser():
    args = drills.make_parser().parse_args(["Ana", "--times", "3"])
    assert (args.name, args.times) == ("Ana", 3), "parsed " + repr(vars(args))
    args = drills.make_parser().parse_args(["Bo"])
    assert args.times == 1, "--times left out gave " + repr(args.times) + ", expected 1"


def test_drill_02_greet_main(capsys):
    code = drills.greet_main(["Ana"])
    out, err = capsys.readouterr()
    assert (code, out) == (0, "Hello, Ana\n"), "greet_main(['Ana']) returned " + repr(code) + " and printed " + repr(out)
    code = drills.greet_main([])
    out, err = capsys.readouterr()
    assert code == 2, "greet_main([]) returned " + repr(code) + ", expected 2"
    assert "usage" in err and out == "", "the usage line should go to stderr; stdout got " + repr(out)
