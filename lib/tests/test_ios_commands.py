"""Commands the CCNA lessons teach that the console used to reject or misreport."""

import pytest
from test_protocols import (
    EDGE_BASE,
    EDGE_PAT,
    ISP,
    R1_OSPF,
    R2_OSPF,
    SVI_CONFIG,
)

from netlab import Console, apply_config, topology


def show(lab, device, command):
    con = Console(lab, device)
    con.mode = "enable"
    return con.run(command)


def edge(config):
    lab = topology("edge")
    assert apply_config(lab, "EDGE", config) == []
    assert apply_config(lab, "ISP", ISP) == []
    return lab


# ---------- access lists ----------


@pytest.mark.parametrize("number", ["100", "2000"])
def test_a_numbered_extended_acl_matches_the_destination(number):
    lab = edge(
        EDGE_PAT
        + f"access-list {number} deny ip host 192.168.10.11 host 8.8.8.8\n"
        + f"access-list {number} permit ip any any\n"
        + f"interface GigabitEthernet0/0\n ip access-group {number} in\n"
    )
    assert not lab.ping("PC1", "WEB")
    assert lab.ping("PC2", "WEB")
    assert lab.ping("PC1", "203.0.113.1"), "only 8.8.8.8 is denied"


def test_a_standard_acl_takes_a_bare_host_address():
    lab = edge(
        EDGE_PAT
        + "access-list 20 deny 192.168.10.12\naccess-list 20 permit any\n"
        + "interface GigabitEthernet0/0\n ip access-group 20 in\n"
    )
    assert lab.ping("PC1", "WEB")
    assert not lab.ping("PC2", "WEB")


def test_a_named_standard_acl_matches_the_source():
    lab = edge(
        EDGE_PAT
        + "ip access-list standard NO_PC2\n deny host 192.168.10.12\n permit any\n"
        + "interface GigabitEthernet0/0\n ip access-group NO_PC2 in\n"
    )
    assert lab.ping("PC1", "WEB")
    assert not lab.ping("PC2", "WEB")


@pytest.mark.parametrize(
    "line",
    [
        "access-list 100 deny any any",
        "access-list 10 permit nonsense 0.0.0.255",
        "access-list LAN permit any",
        "access-list 500 permit any",
        "ip access-list extended",
        "vlan ten",
    ],
)
def test_a_malformed_line_is_reported_and_does_not_crash(line):
    assert len(apply_config(topology("l3-switch"), "SW1", line)) == 1


# ---------- NAT ----------


def test_pat_needs_the_inside_mark():
    lab = edge(EDGE_PAT.replace(" ip nat inside\n", ""))
    assert not lab.ping("PC1", "WEB")


def test_pat_translates_only_hosts_the_access_list_permits():
    lab = edge(EDGE_PAT.replace("192.168.10.0 0.0.0.255", "host 192.168.10.11"))
    assert lab.ping("PC1", "WEB")
    assert not lab.ping("PC2", "WEB")


def test_pat_with_an_undefined_access_list_translates_nobody():
    lab = edge(EDGE_PAT.replace("source list 1", "source list 9"))
    assert not lab.ping("PC1", "WEB")


def test_without_overload_only_one_host_gets_the_address():
    lab = edge(EDGE_PAT.replace(" overload", ""))
    assert lab.ping("PC1", "WEB")
    assert not lab.ping("PC2", "WEB")
    assert lab.ping("PC1", "WEB"), "the first host keeps the address"


def test_the_edge_router_itself_reaches_the_internet():
    """Its own packets leave with the outside address, so they need no NAT."""
    assert edge(EDGE_BASE).ping("EDGE", "WEB")


def test_static_nat_lets_the_outside_reach_an_inside_host():
    lab = edge(EDGE_BASE + "ip nat inside source static 192.168.10.11 203.0.113.2\n")
    result = lab.ping("WEB", "203.0.113.2")
    assert result.ok, result.reason
    assert result.path[-1] == "PC1"


def test_static_nat_works_for_an_address_no_interface_has():
    lab = topology("edge")
    config = EDGE_BASE.replace("255.255.255.252", "255.255.255.240")
    static = "ip nat inside source static 192.168.10.11 203.0.113.10\n"
    apply_config(lab, "EDGE", config + static)
    apply_config(lab, "ISP", ISP.replace("255.255.255.252", "255.255.255.240"))
    assert lab.ping("PC1", "WEB")
    assert lab.ping("WEB", "203.0.113.10").path[-1] == "PC1"


def test_a_reply_through_pat_is_filtered_on_its_way_to_the_host():
    lab = edge(
        EDGE_PAT
        + "access-list 60 deny any\ninterface GigabitEthernet0/0\n ip access-group 60 out\n"
    )
    assert not lab.ping("PC1", "WEB")


# ---------- show ----------


def test_show_ip_route_marks_ospf_routes():
    lab = topology("two-routers")
    apply_config(lab, "R1", R1_OSPF)
    apply_config(lab, "R2", R2_OSPF)
    out = show(lab, "R1", "show ip route")
    assert "O        192.168.3.0/24 [110/2] via 10.0.0.2" in out
    assert "O - OSPF" in out


def test_show_ip_route_works_on_a_layer_3_switch():
    lab = topology("l3-switch")
    apply_config(lab, "SW1", SVI_CONFIG)
    assert "10.0.10.0/24" in show(lab, "SW1", "show ip route")
    apply_config(lab, "SW1", "no ip routing")
    assert "not enabled" in show(lab, "SW1", "show ip route")


def test_a_working_svi_shows_up_in_both_columns():
    lab = topology("l3-switch")
    apply_config(lab, "SW1", SVI_CONFIG)
    out = show(lab, "SW1", "show ip interface brief")
    row = next(line for line in out.splitlines() if line.startswith("Vlan10"))
    assert row.split()[-2:] == ["up", "up"]


def test_show_vlan_lists_ports_and_not_svis():
    lab = topology("l3-switch")
    apply_config(lab, "SW1", SVI_CONFIG)
    assert ", Vlan" not in show(lab, "SW1", "show vlan brief")
    assert "Vlan20" not in show(lab, "SW1", "show vlan brief")


HSRP = """
interface GigabitEthernet0/0
 ip address 192.168.1.{n} 255.255.255.0
 standby 1 ip 192.168.1.254
 standby 1 priority {priority}
 no shutdown
"""


def test_show_standby_brief_names_the_active_and_standby_router():
    lab = topology("redundant")
    apply_config(lab, "R1", HSRP.format(n=1, priority=110))
    apply_config(lab, "R2", HSRP.format(n=2, priority=100))
    row1 = show(lab, "R1", "show standby brief").splitlines()[-1].split()
    row2 = show(lab, "R2", "show standby brief").splitlines()[-1].split()
    assert row1 == [
        "GigabitEthernet0/0",
        "1",
        "110",
        "Active",
        "local",
        "192.168.1.2",
        "192.168.1.254",
    ]
    assert row2 == [
        "GigabitEthernet0/0",
        "1",
        "100",
        "Standby",
        "192.168.1.1",
        "local",
        "192.168.1.254",
    ]


def test_an_hsrp_tie_goes_to_the_numerically_higher_address():
    lab = topology("redundant")
    apply_config(lab, "R1", HSRP.format(n=9, priority=100))
    apply_config(lab, "R2", HSRP.format(n=20, priority=100))
    assert "Active" in show(lab, "R2", "show standby brief")


# ---------- trunks ----------

ACCESS_AND_TRUNK = """
interface FastEthernet0/1
 switchport mode access
 switchport access vlan {vlan}
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk native vlan {native}
"""


def two_switches(native1, native2, vlan1=10, vlan2=10):
    lab = topology("two-switches")
    for sw, native, vlan in (("SW1", native1, vlan1), ("SW2", native2, vlan2)):
        assert (
            apply_config(lab, sw, ACCESS_AND_TRUNK.format(native=native, vlan=vlan))
            == []
        )
    return lab


def test_a_matching_native_vlan_changes_nothing():
    assert two_switches(99, 99).ping("PC1", "PC3")


def test_a_native_vlan_mismatch_joins_two_vlans():
    assert two_switches(10, 30, vlan1=10, vlan2=30).ping("PC1", "PC3")
    assert not two_switches(99, 99, vlan1=10, vlan2=30).ping("PC1", "PC3")


def test_show_interfaces_trunk():
    lab = two_switches(99, 99)
    apply_config(
        lab,
        "SW1",
        "interface GigabitEthernet0/1\n switchport trunk allowed vlan 10,20-22\n",
    )
    out = show(lab, "SW1", "show interfaces trunk")
    rows = [line.split() for line in out.splitlines()]
    assert ["GigabitEthernet0/1", "on", "802.1q", "trunking", "99"] in rows
    assert ["GigabitEthernet0/1", "10,20-22"] in rows
    assert "FastEthernet0/1" not in out


# ---------- port security ----------


def test_port_security_is_rejected_on_a_dynamic_port():
    errors = apply_config(
        topology("switched"),
        "SW1",
        "interface FastEthernet0/1\n switchport port-security\n",
    )
    assert len(errors) == 1 and "dynamic port" in errors[0]


def test_setting_a_maximum_does_not_turn_port_security_on():
    lab = topology("switched")
    apply_config(
        lab,
        "SW1",
        "interface FastEthernet0/1\n switchport mode access\n switchport port-security maximum 2\n",
    )
    assert not lab.device("SW1").interface("Fa0/1").port_security


def test_show_port_security_interface():
    lab = topology("switched")
    config = """
errdisable recovery cause psecure-violation
errdisable recovery interval 300
interface FastEthernet0/1
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security mac-address sticky
"""
    assert apply_config(lab, "SW1", config) == []
    out = show(lab, "SW1", "show port-security interface Fa0/1")
    facts = dict(line.split(" : ") for line in out.splitlines())
    facts = {k.strip(): v for k, v in facts.items()}
    assert facts["Port Security"] == "Enabled"
    assert facts["Port Status"] == "Secure-up"
    assert facts["Violation Mode"] == "Restrict"
    assert facts["Maximum MAC Addresses"] == "2"
    assert facts["Sticky Learning"] == "Enabled"
    off = show(lab, "SW1", "show port-security interface Fa0/2")
    assert "Disabled" in off and "Secure-down" in off


# ---------- services ----------


def test_the_service_commands_are_accepted_and_kept():
    lab = topology("one-router")
    config = """
ntp server 216.239.35.0
logging host 192.168.1.50
logging trap informational
ip dhcp pool LAN
 network 192.168.1.0 255.255.255.0
 lease 7
interface GigabitEthernet0/0
 ip helper-address 10.0.0.5
"""
    assert apply_config(lab, "R1", config) == []
    r1 = lab.device("R1")
    assert r1.ntp_servers == ["216.239.35.0"]
    assert r1.logging_hosts == ["192.168.1.50"]
    assert r1.logging_trap == 6
    assert r1.dhcp_pools["LAN"].lease == "7"
    assert r1.interface("g0/0").helper_addresses == ["10.0.0.5"]


@pytest.mark.parametrize(
    "line",
    [
        "ntp server",
        "ntp server nowhere",
        "logging trap loud",
        "logging trap 8",
        "logging host",
        "ip dhcp pool LAN\n lease soon",
        "interface g0/0\n ip helper-address",
        "interface g0/0\n ip helper-address nowhere",
    ],
)
def test_a_bad_service_command_is_reported(line):
    assert len(apply_config(topology("one-router"), "R1", line)) == 1
