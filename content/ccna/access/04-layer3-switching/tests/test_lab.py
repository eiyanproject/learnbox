from netlab import build


def configured():
    return build("l3-switch", {"SW1": "sw1.ios"})


def test_config_is_accepted_by_ios():
    _, errors = configured()
    assert errors == [], f"IOS would reject: {errors}. Check the spelling of each line"


def test_ip_routing_is_enabled():
    lab, _ = configured()
    assert lab.device("SW1").ip_routing, (
        "add 'ip routing': without it the SVIs answer pings but pass nothing between VLANs"
    )


def test_both_svis_exist_with_the_right_addresses():
    lab, _ = configured()
    sw = lab.device("SW1")
    assert sw.interface("Vlan10").ip == "10.0.10.1", "Vlan10 should have 10.0.10.1: use ip address under it"
    assert sw.interface("Vlan20").ip == "10.0.20.1", "Vlan20 should have 10.0.20.1: use ip address under it"


def test_ports_are_in_their_vlans():
    lab, _ = configured()
    sw = lab.device("SW1")
    assert sw.interface("FastEthernet0/1").vlan == 10, "Fa0/1 should be in VLAN 10: use switchport access vlan 10"
    assert sw.interface("FastEthernet0/2").vlan == 20, "Fa0/2 should be in VLAN 20: use switchport access vlan 20"
    assert sw.interface("FastEthernet0/3").vlan == 10, "Fa0/3 should be in VLAN 10: use switchport access vlan 10"


def test_a_pc_can_reach_its_gateway():
    lab, _ = configured()
    assert lab.ping("PC1", "10.0.10.1").ok, "PC1 cannot reach 10.0.10.1: check Vlan10 and Fa0/1"
    assert lab.ping("PC2", "10.0.20.1").ok, "PC2 cannot reach 10.0.20.1: check Vlan20 and Fa0/2"


def test_inter_vlan_routing_works():
    lab, _ = configured()
    result = lab.ping("PC1", "PC2")
    assert result.ok, f"the switch is not routing between VLANs: {result.reason}. Check ip routing and both SVIs"


def test_same_vlan_traffic_still_switches():
    lab, _ = configured()
    assert lab.ping("PC1", "PC3").ok, "PC1 cannot reach PC3: put Fa0/1 and Fa0/3 both in VLAN 10"


def test_there_is_no_router_in_this_topology():
    """The point of the lesson: the switch did all of it."""
    lab, _ = configured()
    assert lab.ping("PC1", "PC2").path == ["PC1", "SW1", "PC2"], (
        "the ping should go PC1, SW1, PC2: check ip routing and both SVIs"
    )
