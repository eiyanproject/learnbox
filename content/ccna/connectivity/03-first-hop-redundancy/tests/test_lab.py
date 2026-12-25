from netlab import build

CONFIGS = {"R1": "r1.ios", "R2": "r2.ios", "CORE": "core.ios"}
VIP = "192.168.1.254"


def configured():
    return build("redundant", CONFIGS)


def test_configs_are_accepted_by_ios():
    _, errors = configured()
    assert errors == [], f"IOS would reject: {errors}. Check the spelling of each line"


def test_both_routers_are_in_the_same_hsrp_group():
    lab, _ = configured()
    for name in ("R1", "R2"):
        groups = lab.device(name).interface("GigabitEthernet0/0").hsrp
        assert 1 in groups, f"{name} is not in HSRP group 1: add standby 1 ip under g0/0"
        assert groups[1].virtual_ip == VIP, f"{name} has the wrong virtual address: use {VIP}"


def test_r1_is_the_active_router():
    lab, _ = configured()
    r1 = lab.device("R1").interface("GigabitEthernet0/0").hsrp[1]
    r2 = lab.device("R2").interface("GigabitEthernet0/0").hsrp[1]
    assert r1.priority > r2.priority, "R1 needs the higher priority to be active: add standby 1 priority 110"
    assert lab._hsrp_owner(VIP).device.name == "R1", "R1 should own the virtual address: check g0/0 is up"


def test_r1_preempts():
    lab, _ = configured()
    assert lab.device("R1").interface("GigabitEthernet0/0").hsrp[1].preempt, (
        "add standby 1 preempt: without it R1 stays standby after it recovers"
    )


def test_the_virtual_address_answers():
    lab, _ = configured()
    result = lab.ping("PC1", VIP)
    assert result.ok, f"PC1 cannot reach its gateway: {result.reason}. Check standby ip and no shutdown"


def test_the_pc_can_reach_the_server_through_the_active_router():
    lab, _ = configured()
    result = lab.ping("PC1", "SRV")
    assert result.ok, f"PC1 cannot reach the server: {result.reason}. Check the uplinks and ip route"
    assert "R1" in result.path, "traffic should go through R1, the active router: check its priority"


def test_the_standby_takes_over_when_the_active_fails():
    """The point of HSRP: pull R1's LAN interface and the gateway still answers.

    Note what this does NOT claim. The gateway survives, so the hosts keep
    working locally and their ARP entry stays valid. Getting the *return*
    traffic to follow the failover needs a routing protocol upstream - CORE
    still has a static route pointing at R1. That is a real limitation of
    static routing, not a gap in the simulation.
    """
    lab, _ = configured()
    assert lab._hsrp_owner(VIP).device.name == "R1", "R1 should be active first: check its priority"
    lab.device("R1").interface("GigabitEthernet0/0").shutdown = True
    assert lab._hsrp_owner(VIP).device.name == "R2", "R2 should become active: it needs standby 1 ip and an up g0/0"
    result = lab.ping("PC1", VIP)
    assert result.ok, f"the virtual address stopped answering after failover: {result.reason}. Check R2's g0/0"
    assert "R2" in result.path, "the standby, R2, should now be forwarding: check its standby line"
