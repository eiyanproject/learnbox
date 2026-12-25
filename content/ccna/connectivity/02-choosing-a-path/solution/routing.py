import ipaddress


def _net(route):
    return ipaddress.ip_network(route["network"])


def matching(routes, ip):
    addr = ipaddress.ip_address(ip)
    return [r for r in routes if addr in _net(r)]


def _rank(route):
    # The smallest tuple wins. A longer prefix must count as smaller, so the
    # length is negated. Then distance, then metric, in the order of the rules.
    return (-_net(route).prefixlen, route["distance"], route["metric"])


def best_route(routes, ip):
    candidates = matching(routes, ip)
    if not candidates:
        return None
    return min(candidates, key=_rank)


def is_default(route):
    return _net(route).prefixlen == 0


def beats(a, b):
    return _rank(a) < _rank(b)
