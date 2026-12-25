---
title: How a router chooses
summary: Longest prefix first, then administrative distance, then metric. This order decides every forwarding decision.
order: 2
files: [routing.py]
run: python -i routing.py
hints:
  - "In `best_route`, compare the prefix length FIRST. A /32 beats a /24, and a /24 beats a /0, whatever protocol or metric is behind it."
  - "Administrative distance decides only when two routes have the same prefix length: connected 0, static 1, OSPF 110, RIP 120."
  - "Metric is the last tiebreak, and only between routes from the same protocol. Comparing an OSPF cost with a RIP hop count means nothing."
  - "`ipaddress.ip_network(cidr)` gives `.prefixlen`, and `ipaddress.ip_address(ip) in network` tests whether the address is inside."
---

## What you'll learn

A router often knows several routes that lead to the same place. It picks one by
fixed rules. Knowing these rules answers many routing questions on the exam
without any configuration.

After this lesson you can:

- pick the route with the longest prefix that matches a destination;
- break a tie with administrative distance, then with metric;
- recognise the default route and say when it is used.

Builds on: lesson 1, *OSPF in one area*, and section 1, lesson 3,
*Subnetting without a calculator*. You also need to write short Python functions.

This lesson covers how one router chooses a route. It does not cover two routers
that share one gateway address (lesson 3, *First hop redundancy with HSRP*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **longest prefix match** | the most specific matching route wins |
| **prefix** | the network part of a route, such as `/26` |
| **default route** | `0.0.0.0/0`: the shortest prefix, used as the last resort |
| **administrative distance** | breaks ties between sources: connected 0, static 1, eBGP 20, OSPF 110, RIP 120, 255 unusable |
| **metric** | breaks ties inside one protocol: OSPF cost, RIP hop count |
| **eBGP** | external Border Gateway Protocol, used between organisations |
| **RIP** | an old routing protocol that uses hop count |
| **hop count** | how many routers a path crosses |
| **CIDR string** | `"192.168.1.0/26"`: a network written with its prefix |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python -i routing.py` | runs the file and leaves you at a Python prompt |

### Python names

| Name | What it does |
|---|---|
| `ipaddress.ip_network("192.168.1.0/26")` | a network object |
| `ipaddress.ip_address(ip) in network` | tests whether an address is inside |
| `network.prefixlen` | the prefix length |
| `min(routes, key=...)` | the best one by a rule |
| `None` | "no route matches" |

---

A router makes the same decision for every packet that it forwards, in a fixed
order. There are three rules, and the router uses them in this order.

## 1. Longest prefix wins

The router finds every route whose network contains the destination address. Then
it picks the **most specific** one, which is the one with the longest prefix. This
rule is called **longest prefix match**:

```
192.168.1.0/24    via A
192.168.1.0/26    via B
0.0.0.0/0         via C
```

A packet for `192.168.1.10` goes through **B**. B is not better, faster or newer.
It wins only because /26 is longer than /24. The **default route**, `0.0.0.0/0`,
has the shortest prefix that can exist. That is why it is the last resort.

This rule comes before every other rule. A /26 learned by RIP, an old routing
protocol, beats a /24 that is directly connected.

## 2. Administrative distance breaks ties between sources

If two routes have the same prefix length, the router trusts the source with the
lowest **administrative distance**:

| Source | Distance |
|---|---|
| Connected | 0 |
| Static | 1 |
| eBGP | 20 |
| OSPF | 110 |
| RIP | 120 |
| Unusable | 255 |

The distance says how far the router believes a source, not how good the path is.
So a static route silently overrides OSPF for that prefix. A distance of 255 means
that the route is never used.

## 3. Metric breaks ties within a protocol

When the prefix and the protocol are the same, the lower **metric** wins. OSPF
uses cost, which comes from bandwidth. RIP uses **hop count**, the number of
routers on the path. Comparing metrics from two different protocols means nothing.
That is why the router checks distance first.

## Your turn

In `routing.py`, model the decision. A route is a `dict` with the keys `network`
(a CIDR string such as `"192.168.1.0/26"`), `distance` and `metric`.

- `matching(routes, ip)`: returns a list of every route whose network contains
  `ip`.
- `best_route(routes, ip)`: returns the route that the router would use, by the
  three rules in order. It returns `None` if nothing matches.
- `is_default(route)`: returns `True` if the route is the default route.
- `beats(a, b)`: returns `True` if route `a` would be chosen over route `b` for a
  destination that both of them match.

Press **Run** to load your file and get a Python prompt where you can call your
functions. Then press **Check**. You pass when every test passes.

## Key points

- The longest matching prefix wins before anything else.
- At equal length, the lower administrative distance wins, and then the lower
  metric within one protocol.
- The default route `0.0.0.0/0` matches everything and is used only when nothing
  else does.

Next: lesson 3, *First hop redundancy with HSRP*, keeps a gateway working when a
router fails.
