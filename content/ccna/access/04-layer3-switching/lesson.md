---
title: Layer 3 switching with SVIs
summary: Giving a switch its own interface in each VLAN, turning on ip routing, and replacing the router on a stick.
order: 4
files: [sw1.ios]
run: python lab.py
hints:
  - "The switch does not route until you type `ip routing`. Without it, the SVIs have addresses and answer pings, but the switch passes nothing between VLANs."
  - "You create an SVI with `interface Vlan10`, and the number is the VLAN. There is no encapsulation command, because the switch already knows which ports are in which VLAN."
  - "Put the ports in their VLANs as before: Fa0/1 and Fa0/3 in VLAN 10, and Fa0/2 in VLAN 20."
  - "Each SVI address is the gateway that the PCs use: 10.0.10.1 for Vlan10 and 10.0.20.1 for Vlan20."
---

## What you'll learn

With router on a stick, every packet between two VLANs crosses the same cable
twice. A switch that can route removes that cable. This is how most real campus
networks, the networks of a building or site, pass traffic between VLANs.

After this lesson you can:

- create an SVI for each VLAN and give it the gateway address;
- turn on routing with `ip routing`;
- choose between router on a stick and a layer 3 switch.

Builds on: lesson 3, *Router on a stick*.

This lesson covers routing between VLANs inside one switch. It does not cover
routes between several routers (section 3, lesson 1, *OSPF in one area*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **layer 3 switch** | a switch that also routes between VLANs, in hardware |
| **layer 2 switch** | a switch that only switches frames |
| **SVI** | switched virtual interface: the switch's own interface inside a VLAN |
| **inter-VLAN routing** | passing packets from one VLAN to another |
| **`ip routing`** | turns routing on. It is off by default on a switch |
| **packet** | one unit of IP traffic |
| **ping** | a test message that asks a device to reply |
| **campus network** | the network of a building or site |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `interface Vlan10` | creates the SVI for VLAN 10 |
| `ip address 10.0.10.1 255.255.255.0` | its address: the gateway of the VLAN |
| `ip routing` | lets the switch pass packets between VLANs |
| `show ip interface brief` | lists interfaces, addresses and state |
| `vlan`, `switchport mode access`, `switchport access vlan` | the access ports |

---

Router on a stick works, but it has one clear flaw: each packet between two VLANs
goes over the same cable twice. A **layer 3 switch** does the routing itself, so
that cable is not needed. This work is called **inter-VLAN routing**.

## The SVI

To route between VLANs, the switch needs an address in each one. A **switched
virtual interface** (SVI) is the switch's own interface inside a VLAN:

```
interface Vlan10
 ip address 10.0.10.1 255.255.255.0
```

There is no `encapsulation` command and no physical port. The switch already knows
which ports are in VLAN 10, and the SVI is its own presence in that broadcast
domain. Give it an address, and it becomes the default gateway of everything in
the VLAN.

An SVI is up when the VLAN exists and at least one port in it is up. It does not
need a cable of its own. `show ip interface brief` lists it by
name, such as `Vlan10`. A working SVI shows `up` in both columns, Status and
Protocol. This simulator does not check the ports: an SVI is up here unless you
shut it down.

## The command that people forget

Next, turn routing on:

```
ip routing
```

A **layer 2 switch** only switches frames. With SVIs, it will answer pings to their addresses. It still
refuses to pass a packet from one VLAN to another. Everything looks configured,
and nothing works. A router routes by default, but on a switch `ip routing` is
**off** by default.

Remember this symptom, because it misleads. The gateway answers, so you think the
gateway is fine and you start to check the PCs.

## Which one to use

The table compares the two designs:

| | Router on a stick | Layer 3 switch |
|---|---|---|
| Inter-VLAN traffic | Crosses the trunk twice | Stays inside the switch |
| Speed | Router CPU / one link | Switching hardware |
| Cost | Cheaper hardware | More expensive switch |
| Typical use | Small sites, labs, exams | Any real campus network |

The exam asks about both. In a real network, you would use the second one.

## Your turn

The `l3-switch` topology has PC1 and PC3 in VLAN 10 and PC2 in VLAN 20. All are on
one switch, and there is no router.

In `sw1.ios`:

- create VLANs 10 and 20, and put Fa0/1 and Fa0/3 in 10 and Fa0/2 in 20;
- create `Vlan10` with `10.0.10.1/24` and `Vlan20` with `10.0.20.1/24`;
- turn on `ip routing`.

PC1 must reach PC2, which is in the other VLAN, through the switch. PC1 must also
reach PC3, which is in the same VLAN, by normal switching.

Press **Run** to apply your file and run the pings. Then press **Check**. You
pass when every test passes.

## Key points

- An SVI is the switch's own interface in a VLAN, and it is the gateway there.
- Without `ip routing`, SVIs answer pings but nothing passes between VLANs.
- Router on a stick suits small sites and labs. Campus networks use a layer 3
  switch.

Next: section 3, lesson 1, *OSPF in one area*, lets routers learn routes from
each other.
