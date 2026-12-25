---
title: VLANs and access ports
summary: Splitting one switch into separate broadcast domains, and why two PCs on the same switch may stop being able to talk.
order: 1
files: [sw1.ios]
run: python lab.py
hints:
  - "Make the VLANs first, with `vlan 10` and then `vlan 20`, and put each port in one. IOS also creates a missing VLAN when you assign a port to it, but the exam wants you to create it yourself."
  - "Each port needs two commands. `switchport mode access` makes it an access port, and `switchport access vlan 10` says which VLAN it is in."
  - "Put Fa0/1 and Fa0/3 in VLAN 10, and Fa0/2 and Fa0/4 in VLAN 20."
  - "`show vlan brief` lists the ports in each VLAN. It is the quickest way to find a port that you forgot."
---

## What you'll learn

One switch often has to serve groups that must not see each other, such as
guests and finance staff. A VLAN does this with configuration and no extra
cable. VLANs are a large part of the CCNA exam.

After this lesson you can:

- explain what a VLAN separates;
- create VLANs and put switch ports in them as access ports;
- find a port in the wrong VLAN with `show vlan brief`.

Builds on: section 1, lesson 2, *Routing between two subnets*.

This lesson covers VLANs on one switch. It does not cover VLANs across two
switches (lesson 2, *Trunks between switches*). It does not cover traffic between
VLANs (lesson 3, *Router on a stick*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **switch** | joins the devices of one network and passes frames between its ports |
| **port** | a socket on the switch that a cable plugs into |
| **frame** | one unit of Ethernet traffic |
| **broadcast** | a frame sent to every device in the broadcast domain |
| **broadcast domain** | the set of ports that a broadcast reaches |
| **VLAN** | virtual LAN: splits one switch into separate broadcast domains |
| **router** | passes traffic between networks. It is the only way between VLANs |
| **access port** | a port that carries exactly one VLAN. Its frames arrive untagged |
| **untagged** | an ordinary Ethernet frame with no VLAN label |
| **trunk** | a link that carries several VLANs (next lesson) |
| **negotiate** | a port decides by itself to become a trunk. `switchport mode access` stops this |
| **VLAN 1** | the default VLAN. Every port starts in it |
| **IOS** | the operating system of Cisco devices, and its command language |
| **`!`** | a comment line in an IOS configuration |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `vlan 10` | creates VLAN 10 and enters its configuration |
| `name STAFF` | names the VLAN |
| `interface FastEthernet0/1` | selects a port (short form `Fa0/1`) |
| `switchport mode access` | makes the port an access port |
| `switchport access vlan 10` | puts the port in VLAN 10 |
| `show vlan brief` | lists each VLAN and its ports |

---

A **switch** joins the devices of one network. A new switch is one flat
**broadcast domain**: every port can talk to every other port. A **broadcast** is
a frame that goes to all of them.

A **VLAN** (virtual LAN) divides one switch into several broadcast domains. The
division is complete. Traffic cannot go from one VLAN to another without a
router, even when the cable between them is very short.

## Why use VLANs

There are three reasons, in the usual order of importance:

- **Broadcasts stay contained.** A broadcast reaches every port in its VLAN and
  no further. One noisy device no longer disturbs everybody.
- **Separation.** The guest wifi and the finance PCs can share a switch and still
  not reach each other.
- **Fewer switches.** One physical switch serves several separate networks.

## Access ports

An **access port** carries exactly one VLAN. The device plugged into it does not
know that the VLAN exists, because its frames are **untagged**: ordinary Ethernet
with no VLAN label.

First create the VLAN and give it a name. Then select the port and put it in the
VLAN:

```
vlan 10
 name STAFF
vlan 20
 name GUEST
!
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
```

`switchport mode access` is worth typing, even though a port usually works as an
access port without it. With it, the port can never **negotiate**
itself into a **trunk**, a link that carries several VLANs. That would be a
security problem, and it causes very confusing faults.

## VLAN 1: the default

Every port starts in **VLAN 1**. So a port that you forget to configure is not
off. It is in VLAN 1 with every other port that you forgot, and they can all talk
to each other. That is why you should not leave management traffic in VLAN 1: it
is the VLAN where everything lands by accident.

## Checking

The command `show vlan brief` lists each VLAN with its ports:

```
SW1# show vlan brief
VLAN  Name                  Status    Ports
1     default               active    FastEthernet0/4
10    STAFF                 active    FastEthernet0/1, FastEthernet0/3
20    GUEST                 active    FastEthernet0/2
```

A port in the wrong row is the whole fault, and you can see it at once.

## Your turn

The `switched` topology has four PCs on one switch. All are in `10.0.0.0/24` and
can reach each other now.

In `sw1.ios`, create VLAN 10 and VLAN 20, and put the ports in them:

| Port | PC | VLAN |
|---|---|---|
| FastEthernet0/1 | PC1 | 10 |
| FastEthernet0/2 | PC2 | 20 |
| FastEthernet0/3 | PC3 | 10 |
| FastEthernet0/4 | PC4 | 20 |

After your change, PC1 must still reach PC3. PC1 must **not** reach PC2, although
no IP address changed.

Press **Run** to apply your file and run the pings. The check of PC1 to PC2 then
shows `UNREACHABLE`, and that is correct here. Press **Check**. You pass when
every test passes.

## Key points

- A VLAN is its own broadcast domain, and only a router joins two VLANs.
- An access port carries one VLAN: use `switchport mode access` and
  `switchport access vlan`.
- `show vlan brief` shows which ports are in which VLAN, and unconfigured ports
  stay in VLAN 1.

Next: lesson 2, *Trunks between switches*, carries several VLANs over one cable.
