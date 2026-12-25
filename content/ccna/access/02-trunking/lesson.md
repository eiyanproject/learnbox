---
title: Trunks between switches
summary: Carrying several VLANs over one cable with 802.1Q tags, and what happens to the VLAN that is not tagged.
order: 2
files: [sw1.ios, sw2.ios]
run: python lab.py
hints:
  - "Do the access ports first. On both switches, put Fa0/1 in VLAN 10 and Fa0/2 in VLAN 20, as in the lesson before."
  - "The link between the switches is GigabitEthernet0/1 on each. It needs `switchport mode trunk` at BOTH ends, because a trunk facing an access port does not work."
  - "`switchport trunk allowed vlan 10,20` limits which VLANs cross. Without it, all VLANs may cross. That works here, but it is not what you want on a live network."
  - "If PC1 reaches PC3 but PC2 cannot reach PC4, check that both switches have both VLANs. A VLAN that exists on one switch only has nowhere to go."
---

## What you'll learn

Real networks have more than one switch, and a VLAN often spans several of them.
One cable between the switches must then carry many VLANs. The exam tests how
this works and how it can be attacked.

After this lesson you can:

- configure a trunk on both ends of a link;
- explain what the 802.1Q tag and the native VLAN do;
- limit the VLANs that a trunk carries.

Builds on: lesson 1, *VLANs and access ports*.

This lesson covers trunks between switches. It does not cover traffic between
VLANs (lesson 3, *Router on a stick*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **trunk** | a link that carries many VLANs and tags each frame |
| **tag** | a small header that names the VLAN of a frame |
| **802.1Q** (dot1Q) | the standard for VLAN tags |
| **native VLAN** | the one VLAN that a trunk carries untagged. VLAN 1 by default, and it must match at both ends |
| **native VLAN mismatch** | untagged frames cross silently between two VLANs: a security hole |
| **VLAN hopping** | an attacker sends frames with a false or second tag to reach another VLAN |
| **pruning** | allowing only some VLANs on a trunk |
| **GigabitEthernet** | a 1 Gbps port (short form `Gi0/1`) |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `interface GigabitEthernet0/1` | selects the link between the switches |
| `switchport mode trunk` | makes it a trunk |
| `switchport trunk allowed vlan 10,20` | only VLANs 10 and 20 may cross |
| `switchport trunk native vlan 99` | changes the native VLAN (on real devices; this simulator does not accept it) |
| `vlan 10`, `switchport mode access`, `switchport access vlan 10` | access ports, as in the last lesson |
| `show interfaces trunk` | shows trunks and their VLANs (on real devices; this simulator does not show this) |

---

One cable between two switches has to carry every VLAN that is on both of them.
An access port cannot do that. It carries one VLAN and sends frames untagged, so
the far switch cannot tell which VLAN a frame came from.

A **trunk** solves this with tags. Each frame that leaves a trunk carries a small
**802.1Q** header, the **tag**, which names its VLAN. The switch at the other end
reads the tag, removes it, and puts the frame into the matching VLAN.

## Configuring a trunk

Select the link and set it to trunk mode. The second command limits the VLANs:

```
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
```

**Both ends must be trunks.** A trunk facing an access port is one of the most
common lab faults. The access side drops tagged frames that it does not
understand. One VLAN then works, the untagged one, and the others do not.

## The native VLAN

One VLAN on every trunk travels **untagged**. It is the **native VLAN**, which is
VLAN 1 by default. It exists for devices that do not understand tags.

Remember two results of this:

- **The native VLAN must match at both ends.** Say one switch has VLAN 1 as
  native and the other has VLAN 99. Untagged frames then cross silently between
  those two VLANs. This is a **native VLAN mismatch**: a security hole, not only
  a configuration mistake.
- **The native VLAN can help an attacker.** An attacker on an access
  port in the native VLAN can send frames with two tags. The first switch removes
  the outer tag, and the inner tag can take the frame into another VLAN. This is
  called **VLAN hopping**. So the advice is to make the
  native VLAN one that nothing uses.

## Pruning

`switchport trunk allowed vlan 10,20` means that only those VLANs may cross. The
trunk drops all others. This limit is called **pruning**, and it is worth doing.
It limits broadcast traffic. It also means that a new VLAN on one switch does not
spread everywhere by itself.

## Your turn

In the `two-switches` topology, PC1 and PC3 belong in VLAN 10, and PC2 and PC4 in
VLAN 20. GigabitEthernet0/1 joins the two switches.

| Switch | Port | VLAN |
|---|---|---|
| SW1 | Fa0/1 (PC1) | 10 |
| SW1 | Fa0/2 (PC2) | 20 |
| SW2 | Fa0/1 (PC3) | 10 |
| SW2 | Fa0/2 (PC4) | 20 |

Configure both switches so that PC1 reaches PC3 and PC2 reaches PC4. VLAN 10 and
VLAN 20 must stay separate.

Press **Run** to apply both files and run the pings. The check of PC1 to PC2
shows `UNREACHABLE`, and that is correct here. Press **Check**. You pass when
every test passes.

## Key points

- A trunk link needs `switchport mode trunk` at both ends.
- 802.1Q tags name the VLAN of each frame, and the native VLAN travels untagged
  and must match at both ends.
- `switchport trunk allowed vlan` prunes the trunk to the VLANs that you list.

Next: lesson 3, *Router on a stick*, passes traffic from one VLAN to another.
