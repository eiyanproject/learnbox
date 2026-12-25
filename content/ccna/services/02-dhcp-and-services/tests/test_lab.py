from netlab import build


def configured():
    return build("one-router", {"R1": "r1.ios"})


def test_config_is_accepted_by_ios():
    _, errors = configured()
    assert errors == [], f"IOS would reject: {errors}. Check the spelling of each line"


def test_the_lan_interface_is_up_and_addressed():
    lab, _ = configured()
    iface = lab.device("R1").interface("GigabitEthernet0/0")
    assert iface.ip == "192.168.1.1", f"Gi0/0 should be 192.168.1.1, is {iface.ip}: add ip address"
    assert not iface.shutdown, "Gi0/0 should be up: add no shutdown"


def test_a_pool_exists():
    lab, _ = configured()
    pools = lab.device("R1").dhcp_pools
    assert pools, "no DHCP pool found: add ip dhcp pool LAN"
    assert "LAN" in pools, f"expected a pool named LAN, found {list(pools)}: use ip dhcp pool LAN"


def test_the_pool_covers_the_right_subnet():
    lab, _ = configured()
    pool = lab.device("R1").dhcp_pools["LAN"]
    assert pool.network is not None, "the pool has no subnet: add a network line inside the pool"
    assert str(pool.network) == "192.168.1.0/24", (
        f"the pool should cover 192.168.1.0/24, covers {pool.network}: check the network line"
    )


def test_the_pool_hands_out_a_gateway():
    lab, _ = configured()
    pool = lab.device("R1").dhcp_pools["LAN"]
    assert pool.default_router == "192.168.1.1", (
        f"the gateway should be 192.168.1.1, is {pool.default_router}: add default-router, or clients cannot leave the subnet"
    )


def test_the_pool_hands_out_dns():
    lab, _ = configured()
    assert lab.device("R1").dhcp_pools["LAN"].dns_server == "8.8.8.8", (
        "the DNS server should be 8.8.8.8: add dns-server 8.8.8.8 to the pool"
    )


def test_the_gateway_answers():
    lab, _ = configured()
    assert lab.ping("PC1", "R1").ok, "PC1 should reach R1: check the address of Gi0/0 and no shutdown"
