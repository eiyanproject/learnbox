---
title: Static routes, and the return path
summary: Telling a router about a subnet it is not connected to, and why the ping still fails when you configure only one end.
order: 4
files: [r1.ios, r2.ios]
run: python lab.py
hints:
  - "Start with the addresses. R1 g0/0 is 192.168.1.1/24. On the link, R1 g0/1 is 10.0.0.1 and R2 g0/1 is 10.0.0.2, with the /30 mask 255.255.255.252. R2 g0/0 is 192.168.3.1/24. All need `no shutdown`."
  - "The syntax is `ip route <network> <mask> <next-hop>`. On R1 it is `ip route 192.168.3.0 255.255.255.0 10.0.0.2`."
  - "The next hop must be an address that R1 can already reach directly: the far end of the link, not a router two hops away."
  - "Now do the other direction. R2 needs `ip route 192.168.1.0 255.255.255.0 10.0.0.1`. Without it, the echo request arrives but the reply has nowhere to go."
---

## What you'll learn

A router only knows the subnets that are connected to it. To reach any other
subnet, someone must tell it the way. The exam often shows a ping that fails
because only one router was told.

After this lesson you can:

- write a static route with `ip route`;
- read a static route in `show ip route`, including `[1/0]`;
- use a /30 mask for a link between two routers;
- add a route for each direction, and find which direction is broken.

Builds on: lesson 2, *Routing between two subnets* (connected routes), and
lesson 3, *Subnetting without a calculator* (the /30 mask).

This lesson covers static routes to one subnet. It does not cover routes that
routers learn from each other (section 3, lesson 1, *OSPF in one area*). It does
not cover how a router chooses between routes (section 3, lesson 2, *How a router
chooses*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **static route** | a route that you type in: network, mask and next hop |
| **next hop** | the neighbour router to send to. The router must reach it through a connected interface |
| **`S`** | marks a static route in `show ip route` |
| **`[1/0]`** | administrative distance / metric |
| **administrative distance** | how far a router trusts the source of a route. Lower wins, and a static route has 1 |
| **metric** | how a routing protocol compares its own paths. Lower wins |
| **/30 link** | four addresses, two of them usable: the usual link between routers |
| **echo request** / **echo reply** | the two halves of a ping. They travel in opposite directions |
| **return path** | the way back. Every route needs a matching route for the way back |
| **traceroute** | shows each hop that a packet takes |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `ip route 192.168.3.0 255.255.255.0 10.0.0.2` | to reach 192.168.3.0/24, send to 10.0.0.2 |
| `show ip route` | the routing table |
| `traceroute ADDRESS` | lists the hops |

---

A router knows the subnets that are connected to it. It has to learn all other
subnets in one of two ways: from a routing protocol, or from you.

## The `ip route` command

A **static route** is a route that you type in yourself. It tells the router that
a distant subnet is reached through a certain neighbour:

```
ip route 192.168.3.0 255.255.255.0 10.0.0.2
          |            |             |
          network      mask          next hop
```

Read it as a sentence: *to reach 192.168.3.0/24, send it to 10.0.0.2*. The
**next hop** is the neighbour router that you send to. It must be an address that
the router can already reach through a connected interface. In this lab, an
address two routers away does not work, because the router cannot deliver the
frame to it.

In `show ip route`, your static routes appear with an `S`:

```
C        10.0.0.0/30 is directly connected, GigabitEthernet0/1
C        192.168.1.0/24 is directly connected, GigabitEthernet0/0
S        192.168.3.0/24 [1/0] via 10.0.0.2
```

The `[1/0]` is the **administrative distance** and the **metric**. Administrative
distance says how far the router trusts the source of a route, and lower wins.
The metric compares paths from the same source. A static route has a distance of
1, which beats almost everything. So a static route that points to the wrong
place breaks a network very effectively.

## The /30 link between routers

The link between two routers needs only two usable addresses. So it is
traditionally a **/30**: mask `255.255.255.252`, four addresses, two usable. A /24
would work too, but it would leave 252 addresses unused. The exam expects you to say why
you would not use it.

## The return path: the half that people forget

This failure appears in every lab and in every exam:

> I added the route on R1 and the ping still fails.

A ping has two halves. The **echo request** now finds its way to PC2. The **echo
reply** is a separate packet that travels the other way. R2 has never heard of
`192.168.1.0/24`, so it drops the reply.

Each router decides for itself, for each packet, and only for one direction. So
every route that you add needs a matching route for the **return path**, the way
back. This simulator checks the return path for this reason. A one-way path is
reported as unreachable, as it would be on a real device.

When something half works, first ask *which direction is broken*. The command
`traceroute` lists each hop that a packet takes. Run it from both ends, and you
find the broken direction in seconds.

## Your turn

The topology is `two-routers`:

```
PC1 --- R1 =========== R2 --- PC2
     .1  g0/1     g0/1  .1
192.168.1.0/24  10.0.0.0/30  192.168.3.0/24
```

| Device | Interface | Address | Mask |
|---|---|---|---|
| R1 | GigabitEthernet0/0 | 192.168.1.1 | 255.255.255.0 |
| R1 | GigabitEthernet0/1 | 10.0.0.1 | 255.255.255.252 |
| R2 | GigabitEthernet0/1 | 10.0.0.2 | 255.255.255.252 |
| R2 | GigabitEthernet0/0 | 192.168.3.1 | 255.255.255.0 |

Configure R1 in `r1.ios` and R2 in `r2.ios`. Add the static route that each router
needs, so that PC1 and PC2 can reach each other in **both directions**.

Press **Run** to apply both files and run the pings. Each line says `reachable`
with the path, or `UNREACHABLE` with the reason. Then press **Check**. You pass
when every test passes.

## Key points

- `ip route <network> <mask> <next-hop>` adds a static route to a subnet that is
  not connected.
- A static route shows as `S` with `[1/0]`: distance 1, metric 0.
- A link between two routers traditionally uses a /30, which has two usable
  addresses.
- Each direction needs its own route, or the reply is dropped.

Next: section 2, lesson 1, *VLANs and access ports*, splits one switch into
separate networks.
