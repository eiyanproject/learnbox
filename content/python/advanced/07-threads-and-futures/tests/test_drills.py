import drills
import threading


def test_drill_01_squares_in_threads():
    got = drills.squares_in_threads([1, 2, 3])
    assert got == [1, 4, 9], 'squares_in_threads([1, 2, 3]) returned ' + repr(got) + ', expected [1, 4, 9]'
    got = drills.squares_in_threads([])
    assert got == [], 'squares_in_threads([]) returned ' + repr(got) + ', expected []'


def test_drill_02_results_or_errors():
    got = drills.results_or_errors([lambda: 1, lambda: 1 / 0, lambda: 3])
    assert got == [1, "error", 3], 'results_or_errors([lambda: 1, lambda: 1 / 0, lambda: 3]) returned ' + repr(got) + ', expected [1, "error", 3]'


def test_drill_03_safe_tally():
    import sys
    t = drills.SafeTally()
    old = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)  # switch threads often, so a race shows up
    try:
        def work():
            for _ in range(1000):
                t.add(1)
        threads = [threading.Thread(target=work) for _ in range(8)]
        for th in threads:
            th.start()
        for th in threads:
            th.join()
    finally:
        sys.setswitchinterval(old)
    assert t.total == 8000, "total is " + repr(t.total) + ", expected 8000"
    assert any(isinstance(v, type(threading.Lock())) for v in vars(t).values()), "SafeTally holds no Lock: guard add with one"
