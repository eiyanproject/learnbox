---
title: OSPF in one area
summary: Routers tell each other what they know, so you do not have to tell each one. The network statement decides what gets shared.
order: 1
files: [r1.ios, r2.ios]
run: python lab.py
hints:
  - "First give the interfaces their addresses, as in the static routes lesson: R1 g0/0 192.168.1.1/24 and g0/1 10.0.0.1/30, then R2 g0/0 192.168.3.1/24 and g0/1 10.0.0.2/30."
  - "`router ospf 1` enters OSPF configuration. The 1 is a process id that is local to the device. It does NOT have to match between routers."
  - "`network 192.168.1.0 0.0.0.255 area 0` uses a WILDCARD mask, which is the inverse of a subnet mask. A /24 is 0.0.0.255, and the /30 link is 0.0.0.3."
  - "Each router needs a network statement for its LAN and for the link. If you advertise only the link, the other router never learns the far LAN."
---

## What you'll learn

With static routes, you have to type every distant network into every router.
OSPF lets routers tell each other instead. It is the routing protocol that the
CCNA exam asks you to configure.

After this lesson you can:

- configure OSPF in one area on two routers;
- write a wildcard mask for a `network` statement;
- find an OSPF route and read its administrative distance.

Builds on: section 1, lesson 4, *Static routes, and the return path*.

This lesson covers OSPF in a single area. It does not cover how a router chooses
between two routes to the same place (lesson 2, *How a router chooses*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **OSPF** | Open Shortest Path First: routers tell each other what they are connected to |
| **dynamic routing** | routes learned from other routers, not typed in |
| **process id** | the `1` in `router ospf 1`. It is local, and it does not need to match |
| **area** | a group of OSPF routers. It must match between neighbours |
| **area 0** | the backbone. In a single-area design, everything is in it |
| **network statement** | chooses the interfaces that take part: advertise their subnet and look for neighbours |
| **advertise** | tell neighbours about a subnet |
| **neighbour** / **adjacency** | another OSPF router / the working relationship with it |
| **wildcard mask** | an inverted mask: 0 means "must match", 1 means "any" |
| **octet** | one of the four numbers in an address |
| **`O`** | marks a route that OSPF learned |
| **administrative distance** | how far a router trusts the source of a route. OSPF has 110, static 1 |
| **cost** | OSPF's metric, worked out from bandwidth: the `2` in `[110/2]` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `router ospf 1` | starts OSPF process 1 |
| `network 192.168.1.0 0.0.0.255 area 0` | interfaces in 192.168.1.0/24 join area 0 |
| `network 10.0.0.0 0.0.0.3 area 0` | the /30 link between the routers |
| `show ip route` | the routing table, where real devices mark OSPF routes `O` |
| `show ip ospf neighbor` | the neighbours that OSPF found (real devices) |
| `show ip ospf` | in this simulator, shows the OSPF networks and the learned routes |

---

Static routes work well for two or three routers. With more, they become hard to
keep. Each new subnet means editing every other router. If you forget one, nobody
notices until traffic fails in one direction.

**OSPF** (Open Shortest Path First) replaces this work. The routers tell each
other which subnets they are connected to. Learning routes from other routers is
called **dynamic routing**.

## Two commands

First you start OSPF, then you say which interfaces take part:

```
router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
 network 10.0.0.0 0.0.0.3 area 0
```

The `1` is a **process id**. It is local to the router, so it does not need to
match anywhere else. Two routers with process 1 and process 5 will still become
**neighbours**, routers that exchange information. The exam asks about this.

The `area 0` does have to match. An **area** is a group of OSPF routers. Area 0 is
the backbone, and in a single-area design everything is in it.

## The network statement does two jobs

Read this part slowly. `network 192.168.1.0 0.0.0.255 area 0` means: *every
interface of mine with an address inside 192.168.1.0/24 takes part in OSPF*.
Taking part means two separate things:

1. **Advertise that subnet**, which means telling the neighbours about it.
2. **Look for neighbours** out of that interface.

So a link with no network statement forms no **adjacency**, the working
relationship between neighbours. The routers are cabled together and never talk.
And a LAN with no network statement is never advertised. The other routers then
miss exactly that one subnet in their routing tables.

## Wildcard masks

A **wildcard mask** is a subnet mask turned round. Where the subnet mask has 255,
the wildcard has 0:

| Subnet mask | Wildcard | Prefix |
|---|---|---|
| 255.255.255.0 | 0.0.0.255 | /24 |
| 255.255.255.252 | 0.0.0.3 | /30 |
| 255.255.0.0 | 0.0.255.255 | /16 |
| 255.255.255.255 | 0.0.0.0 | a single host |

A 0 bit means "this bit must match". A 1 bit means "any value". To convert
between the two masks, subtract each **octet** (each of the four numbers) from 255.

## Reading the result

On a real router, `show ip route` marks a learned route with `O`:

```
O        192.168.3.0/24 [110/2] via 10.0.0.2
```

`110` is the **administrative distance** of OSPF, and `2` is the **cost**, which
is OSPF's metric. A static route has a distance of 1. So a static route for the
same prefix always wins. That is how you override OSPF, and also how you break it
by accident.

This simulator differs here. Its `show ip route` marks learned routes with `S`,
and only `show ip ospf` marks them with `O`. A console session configures one
router only, so it has no neighbour to learn from.

## Your turn

The topology is `two-routers` again, as in the static routes lesson. This time,
neither router gets any `ip route` command. Configure the addresses and OSPF on
both routers so that PC1 and PC2 can reach each other.

Press **Run** to apply both files and ping in both directions. Then press
**Check**. You pass when every test passes.

## Key points

- OSPF needs `router ospf`, then `network` statements for each LAN and link, all
  in area 0. The process id is local.
- A wildcard mask is 255 minus each octet of the subnet mask.
- An OSPF route has administrative distance 110, so a static route for the same
  prefix beats it.

Next: lesson 2, *How a router chooses*, decides between routes to the same place.
