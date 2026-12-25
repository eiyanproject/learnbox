from netlab import build


def configured():
    return build("one-router", {"R1": "r1.ios"})


def test_config_is_accepted_by_ios():
    _, errors = configured()
    assert errors == [], f"IOS would reject: {errors}. Check the spelling of each line"


def test_both_interfaces_are_addressed_and_up():
    lab, _ = configured()
    r1 = lab.device("R1")
    for name, ip in (("GigabitEthernet0/0", "192.168.1.1"), ("GigabitEthernet0/1", "192.168.2.1")):
        iface = r1.interface(name)
        assert iface.ip == ip, f"{name} should have {ip}, has {iface.ip}: use ip address under it"
        assert iface.mask == "255.255.255.0", f"{name} needs the mask 255.255.255.0, has {iface.mask}"
        assert not iface.shutdown, f"{name} is still administratively down: add no shutdown under it"


def test_the_router_has_a_connected_route_to_each_subnet():
    lab, _ = configured()
    nets = {str(r.network) for r in lab.device("R1").routing_table() if r.source == "C"}
    assert "192.168.1.0/24" in nets, "no connected route to 192.168.1.0/24: address g0/0 and switch it on"
    assert "192.168.2.0/24" in nets, "no connected route to 192.168.2.0/24: address g0/1 and switch it on"


def test_pc1_reaches_pc2():
    lab, _ = configured()
    result = lab.ping("PC1", "PC2")
    assert result.ok, f"PC1 cannot reach PC2: {result.reason}. Check both interfaces with show ip interface brief"


def test_the_path_goes_through_the_router():
    lab, _ = configured()
    assert lab.ping("PC1", "PC2").path == ["PC1", "R1", "PC2"], (
        "the ping should go PC1, R1, PC2: check both interfaces of R1"
    )


def test_no_static_routes_were_needed():
    lab, _ = configured()
    assert lab.device("R1").static_routes == [], (
        "connected routes are enough here: remove the ip route lines from r1.ios"
    )
