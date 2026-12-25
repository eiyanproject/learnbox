from netlab import build

CONFIGS = {"EDGE": "edge.ios", "ISP": "isp.ios"}


def configured():
    return build("edge", CONFIGS)


def test_config_is_accepted_by_ios():
    _, errors = configured()
    assert errors == [], f"IOS would reject: {errors}. Check the spelling of each line"


def test_the_nat_boundary_is_marked():
    lab, _ = configured()
    edge = lab.device("EDGE")
    assert edge.interface("GigabitEthernet0/0").nat_side == "inside", "Gi0/0 faces the LAN, so it must be marked: add ip nat inside"
    assert edge.interface("GigabitEthernet0/1").nat_side == "outside", "Gi0/1 faces the ISP, so it must be marked: add ip nat outside"


def test_there_is_a_default_route():
    lab, _ = configured()
    route = lab.device("EDGE").lookup("8.8.8.8")
    assert route is not None, "EDGE has no route towards 8.8.8.8: add a default route with ip route"
    assert route.network.prefixlen == 0, f"expected a default route (0.0.0.0 0.0.0.0) to the ISP, got a route to {route.network}"


def test_overload_is_configured():
    lab, _ = configured()
    nat = lab.device("EDGE").nat
    assert nat.overload_interface, "no PAT found: add ip nat inside source list ... overload"


def test_both_hosts_reach_the_server():
    lab, _ = configured()
    for pc in ("PC1", "PC2"):
        result = lab.ping(pc, "WEB")
        assert result.ok, f"{pc} cannot reach the server: {result.reason}. Check the NAT marks, the default route and PAT"


def test_it_is_nat_doing_the_work():
    """Remove the translation and the reply has nowhere to go."""
    lab, errors = configured()
    lab.device("EDGE").nat.overload_interface = None
    result = lab.ping("PC1", "WEB")
    assert not result.ok, "without PAT the ping should fail: remove any route or setting that skips NAT"
    assert "192.168.10" in result.reason, (
        f"expected the reply to fail at a 192.168.10 address, got: {result.reason}. Check your interface addresses"
    )
