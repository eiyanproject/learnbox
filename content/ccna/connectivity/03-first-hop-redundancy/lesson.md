---
title: First hop redundancy with HSRP
summary: Two routers share one gateway address, so the PCs keep their gateway when one router fails.
order: 3
files: [r1.ios, r2.ios]
run: python lab.py
hints:
  - "Both routers share one virtual address, 192.168.1.254, which PC1 already uses as its gateway. Their real g0/0 addresses are 192.168.1.1 for R1 and 192.168.1.2 for R2."
  - "Type `standby 1 ip 192.168.1.254` on both routers, with the same group number. Different group numbers give two separate groups and no redundancy."
  - "Give R1 `standby 1 priority 110` so that it wins, because the default is 100. Add `standby 1 preempt`, or R1 will not take the role back after it recovers."
  - "Both routers also need an address on their uplink g0/1 and a route to 10.10.10.0/24 through CORE. Without them, the active router has nowhere to send traffic."
---

## What you'll learn

Every host is configured with one gateway address. If the router that holds it
fails, the hosts are cut off, even with a second router next to them. A first hop
redundancy protocol fixes this, and the exam asks about it.

After this lesson you can:

- explain what a virtual gateway address is for;
- configure an HSRP group with a priority and preempt;
- tell HSRP, VRRP and GLBP apart.

Builds on: section 1, lesson 4, *Static routes, and the return path*, and lesson
1, *OSPF in one area*.

This lesson covers HSRP between two routers. It does not cover address
translation at the edge of a network (section 4, lesson 1, *NAT and the address
you actually leave with*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **first hop redundancy protocol (FHRP)** | puts a virtual gateway address in front of two real routers |
| **HSRP** | Hot Standby Router Protocol, Cisco's FHRP |
| **virtual IP** | the gateway address that hosts use. Neither router owns it |
| **group number** | identifies the HSRP group. It must match |
| **priority** | the higher number wins the active role. The default is 100 |
| **preempt** | a recovered router with a higher priority takes the role back |
| **active** / **standby** | the router that forwards / the router that waits to take over |
| **hello** | the message that HSRP routers exchange |
| **virtual MAC** | the hardware address of the group, so that the hosts' ARP entries stay valid |
| **ARP** | finds the hardware address for an IP address |
| **failover** | the standby takes over |
| **re-converge** | the routing further up adapts to the failure |
| **VRRP** | the open-standard equivalent of HSRP |
| **GLBP** | Cisco's FHRP that shares the load |
| **uplink** | the link from a router towards the core |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `standby 1 ip 192.168.1.254` | joins HSRP group 1 with that virtual IP |
| `standby 1 priority 110` | sets the priority |
| `standby 1 preempt` | takes the active role back after recovering |
| `ip route NETWORK MASK NEXT-HOP` | the route to the server's subnet |
| `show standby brief` | the active and standby router of each group |

---

A host sends all traffic for other subnets to its **default gateway**, which is
one address configured on the host. If the router with that address fails, every
host on the subnet is stranded. They cannot learn about the good second router
next to it.

A **first hop redundancy protocol** (FHRP) fixes this. The "first hop" is the first
router on the way. The protocol puts a **virtual IP** address in front of two real
routers. The hosts point at the virtual address and never need to know which
router answers.

## HSRP

**HSRP** (Hot Standby Router Protocol) is Cisco's FHRP. You configure it on the
interface that faces the hosts:

```
interface GigabitEthernet0/0
 ip address 192.168.1.1 255.255.255.0
 standby 1 ip 192.168.1.254
 standby 1 priority 110
 standby 1 preempt
```

Each part has a job:

- **The group number** (`1`) must match on both routers. It identifies the group.
  Two routers in different groups are not redundant: they are two unrelated
  gateways.
- **The virtual IP** must match, and it must not be the real address of either
  router.
- **Priority** decides which router is active. The higher number wins, and the
  default is 100.
- **Preempt** decides whether a recovered router takes the role back. Without it,
  a router that restarts stays standby, even with the higher priority. This
  surprises people every time.

The group also has a **virtual MAC** address, a hardware address of its own. This
makes the failover invisible. The hosts find the hardware address for the gateway
with **ARP**. That entry stays valid, so the hosts do not need to notice anything.

## Active and standby

One router is **active** and forwards traffic. The other is **standby** and waits.
They send each other **hello** messages. If the standby stops hearing from the
active router, it takes over the virtual address. This is **failover**.

Note what does *not* happen: the two routers do not share the load. The standby
router's link is idle. You can share the load with two groups, with opposite
priorities, and point half of the hosts at each one. The exam likes this point.

The simulator picks the active router by priority. It does not send hellos.
`show standby brief` is a command for the console. A console session configures
one router only, so it shows the other one as `unknown`.

## What HSRP does not do

Failover moves the *gateway*. It moves nothing further up the network. In this
lab, CORE has a static route that points at R1. That route does not notice when
R1's LAN side fails.

So the hosts still reach their gateway, but the replies from the server still go
to R1 and are lost. This is not a flaw in HSRP. It is the reason that real designs
run a routing protocol with it, so that the upstream path **re-converges** too. Be
ready for this when a failover works but the lab "still does not work".

## The other FHRPs

There are three protocols to know:

| | |
|---|---|
| HSRP | Cisco proprietary, active/standby |
| VRRP | Open standard, otherwise very similar |
| GLBP | Cisco, and really shares the load across gateways |

The exam expects you to know which is which, and that VRRP is the standard one.

## Your turn

In the `redundant` topology, PC1 is on a switch with two routers. Both routers
reach CORE, with the server behind it. PC1's gateway is already set to
`192.168.1.254`, an address that neither router has yet.

Configure `r1.ios` and `r2.ios` so that:

- both routers are in HSRP group 1 for `192.168.1.254`;
- R1 is the active router, with priority 110 and preempt;
- both routers have an address on the **uplink** (the link to CORE) and a route
  to the server's subnet.

| Device | Interface | Address |
|---|---|---|
| R1 | g0/0 | 192.168.1.1/24 |
| R1 | g0/1 | 172.16.0.1/30 |
| R2 | g0/0 | 192.168.1.2/24 |
| R2 | g0/1 | 172.16.0.5/30 |

CORE is already configured. It answers on `172.16.0.2` and `172.16.0.6`, and it
has `10.10.10.0/24` behind it.

Press **Run** to apply the files and ping the gateway and the server from PC1.
Then press **Check**. You pass when every test passes.

## Key points

- A virtual IP lets hosts keep one gateway address while two routers stand behind
  it.
- HSRP needs a matching group and virtual IP, and priority plus preempt choose the
  active router.
- HSRP is Cisco's, VRRP is the open standard, and GLBP shares the load.

Next: section 4, lesson 1, *NAT and the address you actually leave with*, changes
addresses as traffic leaves a network.
