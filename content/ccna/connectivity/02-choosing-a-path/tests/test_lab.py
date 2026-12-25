import pytest

from routing import beats, best_route, is_default, matching

CONNECTED = {"network": "192.168.1.0/24", "distance": 0, "metric": 0}
STATIC = {"network": "192.168.1.0/24", "distance": 1, "metric": 0}
OSPF = {"network": "192.168.1.0/24", "distance": 110, "metric": 2}
OSPF_FAR = {"network": "192.168.1.0/24", "distance": 110, "metric": 20}
SPECIFIC = {"network": "192.168.1.0/26", "distance": 120, "metric": 15}
DEFAULT = {"network": "0.0.0.0/0", "distance": 1, "metric": 0}


def test_matching_finds_every_containing_route():
    found = matching([CONNECTED, SPECIFIC, DEFAULT], "192.168.1.10")
    assert CONNECTED in found and SPECIFIC in found and DEFAULT in found, (
        "all three routes contain 192.168.1.10: keep every route whose network holds it"
    )


def test_matching_excludes_routes_that_do_not_contain_the_address():
    found = matching([CONNECTED, SPECIFIC, DEFAULT], "192.168.1.200")
    assert SPECIFIC not in found, "192.168.1.200 is outside /26: test ip_address(ip) in ip_network(network)"
    assert CONNECTED in found, "the /24 contains 192.168.1.200: keep it"


def test_matching_nothing():
    assert matching([CONNECTED], "10.0.0.1") == [], "nothing matches 10.0.0.1: return an empty list"


def test_longest_prefix_wins_even_with_a_worse_distance():
    best = best_route([CONNECTED, SPECIFIC], "192.168.1.10")
    assert best == SPECIFIC, "a /26 at distance 120 still beats a /24 at distance 0: compare prefix length first"


def test_distance_decides_when_prefixes_are_equal():
    assert best_route([OSPF, STATIC], "192.168.1.10") == STATIC, "static (1) should beat OSPF (110)"
    assert best_route([STATIC, CONNECTED], "192.168.1.10") == CONNECTED, "connected (0) should beat static (1)"


def test_metric_decides_when_prefix_and_distance_are_equal():
    assert best_route([OSPF_FAR, OSPF], "192.168.1.10") == OSPF, "at equal prefix and distance, pick the lower metric"


def test_the_default_route_is_the_last_resort():
    assert best_route([DEFAULT, CONNECTED], "192.168.1.10") == CONNECTED, "the /24 is longer than /0, so it wins"
    assert best_route([DEFAULT, CONNECTED], "8.8.8.8") == DEFAULT, "only the default route matches 8.8.8.8"


def test_no_match_returns_none():
    assert best_route([CONNECTED], "8.8.8.8") is None, "no route matches 8.8.8.8: return None"


def test_is_default():
    assert is_default(DEFAULT), "0.0.0.0/0 is the default route: return True"
    assert not is_default(CONNECTED), "a /24 is not the default route: return False"


def test_beats_applies_the_same_order():
    assert beats(SPECIFIC, CONNECTED), "longer prefix"
    assert beats(STATIC, OSPF), "lower distance"
    assert beats(OSPF, OSPF_FAR), "lower metric"
    assert not beats(CONNECTED, SPECIFIC), "the /24 does not beat the /26: return False"
