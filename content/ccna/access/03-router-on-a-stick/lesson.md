---
title: Router on a stick
summary: One physical link, one subinterface for each VLAN, and the encapsulation command that ties them together.
order: 3
files: [sw1.ios, r1.ios]
run: python lab.py
hints:
  - "Start on the switch. Put Fa0/1 in VLAN 10 and Fa0/2 in VLAN 20 as access ports. Then make Gi0/1, which faces the router, a trunk with `switchport mode trunk`."
  - "On the router, switch on the PHYSICAL interface first: `interface GigabitEthernet0/0`, then `no shutdown`. A subinterface whose parent is shut down is down too."
  - "By convention, a subinterface has the VLAN number in its name. Type `interface GigabitEthernet0/0.10`, then `encapsulation dot1Q 10`, then the address."
  - "The address on each subinterface is the gateway that the PCs already use: 10.0.10.1 for VLAN 10 and 10.0.20.1 for VLAN 20."
---

## What you'll learn

VLANs cannot talk to each other without a router. A router with one interface for
each VLAN would be expensive, and most ports would be idle. Router on a stick
uses one cable for all VLANs, and the exam asks you to configure it.

After this lesson you can:

- create a subinterface for each VLAN on one router port;
- bind each subinterface to its VLAN with `encapsulation dot1Q`;
- follow a packet from one VLAN to another.

Builds on: lesson 2, *Trunks between switches*, and section 1, lesson 2,
*Routing between two subnets* (connected routes).

This lesson covers routing between VLANs with a router. It does not cover a
switch that routes by itself (lesson 4, *Layer 3 switching with SVIs*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **router on a stick** | one router link that carries every VLAN, split into subinterfaces |
| **subinterface** | a logical interface on a physical one, such as `Gi0/0.10` |
| **encapsulation** | the VLAN tag that a subinterface answers to |
| **subnet** | a range of addresses on one network, such as `10.0.10.0/24` |
| **gateway** (default gateway) | the router address where a host sends traffic for other subnets |
| **connected route** | a route to a subnet where the router has an interface. No static route is needed |
| **bottleneck** | the part that limits how fast traffic goes. Here it is the single link, used twice |
| **layer 3 switch** | a switch that routes in hardware (next lesson) |
| **`shutdown`** | an interface that is switched off. Router interfaces start like this |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `interface GigabitEthernet0/0` then `no shutdown` | switches on the physical interface |
| `interface GigabitEthernet0/0.10` | creates subinterface 10 |
| `encapsulation dot1Q 10` | binds it to VLAN 10 |
| `ip address 10.0.10.1 255.255.255.0` | gives it the gateway address |
| `switchport mode trunk` | the switch end of the link |

---

A router passes traffic between networks, and each VLAN is its own network. In
**router on a stick**, one physical link carries tagged frames for every VLAN.
The router splits it into one **subinterface** for each VLAN. A subinterface is a
logical interface that lives on a physical one.

## The two halves

The switch side is only a trunk:

```
interface GigabitEthernet0/1
 switchport mode trunk
```

The router side creates a subinterface for each VLAN. Each one is told which tag
it answers to, with the **encapsulation** command:

```
interface GigabitEthernet0/0
 no shutdown
!
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 10.0.10.1 255.255.255.0
!
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 10.0.20.1 255.255.255.0
```

Notice three things:

- **The number after the dot is a label, not the VLAN.** `Gi0/0.10` could carry
  VLAN 99 if you typed `encapsulation dot1Q 99`. Using the same number is a habit
  that keeps the configuration readable, and every real network does it.
- **`encapsulation dot1Q <vlan>` is what binds the VLAN.** Without it, a
  subinterface has an address but receives nothing.
- **The physical interface needs `no shutdown`.** It usually has no address,
  because it is only the pipe. If it is down, every subinterface on it is down
  too.

## Where the traffic goes

Here is the path of a packet from PC1 to PC2:

1. PC1 sees that PC2's address is in another subnet, so it hands the frame to its
   gateway, `10.0.10.1`.
2. The switch tags the frame with VLAN 10 and sends it up the trunk.
3. The router receives it on `Gi0/0.10` and routes it. The router has a
   connected route to each subnet, so no static route is needed.
4. The router sends it back down the same trunk, tagged VLAN 20.

The frame crosses the same cable twice. That is why the link is the
**bottleneck**. In a real building, the usual answer is a **layer 3 switch**,
which routes in hardware.

## Your turn

The `router-on-a-stick` topology has PC1 in VLAN 10, PC2 in VLAN 20, one switch
and one router link.

Configure both files so that PC1 and PC2 can reach each other:

- `sw1.ios`: the access ports and the trunk;
- `r1.ios`: the physical interface and one subinterface for each VLAN.

Press **Run** to apply both files and ping from each PC. Then press **Check**.
You pass when every test passes.

## Key points

- One subinterface per VLAN on one router port gives each VLAN a gateway.
- `encapsulation dot1Q` binds a subinterface to its VLAN, and the physical port
  needs `no shutdown`.
- A packet between VLANs goes up the trunk, is routed, and comes back tagged with
  the other VLAN.

Next: lesson 4, *Layer 3 switching with SVIs*, does the routing inside the
switch.
