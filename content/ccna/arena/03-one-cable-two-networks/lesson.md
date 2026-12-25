---
title: "Round 3: One cable, two networks"
summary: Two VLANs, one switch and a router on a single cable. The routing between the VLANs is broken in four places.
order: 3
files: [sw1.ios, r1.ios]
run: python lab.py
challenge:
  minutes: 20
  xp: 250
  requires:
    xp: 700
---

## Chapter 0: the words in this lesson

Here are the words and commands that this challenge uses. Read them first, or
come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **router on a stick** | one router link that carries both VLANs, split into subinterfaces |
| **physical interface** | the real port; it must be up for its subinterfaces to work |
| **subinterface** | a logical port such as `Gi0/0.10`: it tags one VLAN and holds the gateway address of that VLAN |
| **trunk** | the switch side of the router link |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | runs the pings and says where each one fails |

### IOS commands

| Command | What it does |
|---|---|
| `switchport mode access`, `switchport access vlan` | the PC ports |
| `switchport mode trunk` | the link to the router |
| `no shutdown` | switches the physical interface on |
| `encapsulation dot1Q VLAN` | sets the VLAN that a subinterface tags |
| `ip address ADDRESS MASK` | sets the gateway address of the subinterface |

---

Accounts and the warehouse share one switch but are in separate VLANs. The only
way between them is a router on a single cable. Since the weekend, nothing
crosses it.

## The network

```text
PC1 -- Fa0/1 [SW1] Gi0/1 ======= Gi0/0 [R1]
PC2 -- Fa0/2
```

| VLAN | Subnet | Host | Gateway on R1 |
|---|---|---|---|
| 10 | 10.0.10.0/24 | PC1, 10.0.10.11 | Gi0/0.10, 10.0.10.1 |
| 20 | 10.0.20.0/24 | PC2, 10.0.20.11 | Gi0/0.20, 10.0.20.1 |

## The task

`sw1.ios` and `r1.ios` hold the configuration as it was left. There are
**four faults** in the two files together. Fix them so that:

- PC1's port is an access port in VLAN 10 and PC2's in VLAN 20
- the link to the router is a trunk
- the physical interface of the router is up
- each subinterface tags the right VLAN and holds the gateway address of that
  VLAN
- PC1 and PC2 can ping each other, through the router

The PCs are configured correctly. `python lab.py` runs the pings and says
where each one fails.
