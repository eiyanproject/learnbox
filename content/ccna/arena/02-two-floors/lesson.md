---
title: "Round 2: Two floors"
summary: Two switches, two VLANs and one link between them. Half of it is wrong.
order: 2
files: [sw1.ios, sw2.ios]
run: python lab.py
challenge:
  minutes: 15
  xp: 200
  requires:
    xp: 500
---

## Chapter 0: the words in this lesson

Here are the words and commands that this challenge uses. Read them first, or
come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **VLAN** | a separate broadcast domain on a switch: the devices that one broadcast reaches |
| **access port** | carries one VLAN, untagged |
| **trunk** | carries several VLANs, with a tag on each frame; must be a trunk at both ends |
| **allowed VLANs** | the VLANs a trunk carries |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | runs the two pings that should work |

### IOS commands

| Command | What it does |
|---|---|
| `vlan`, `name` | creates and names a VLAN |
| `switchport mode access`, `switchport access vlan` | access ports |
| `switchport mode trunk`, `switchport trunk allowed vlan` | the trunk |
| `show vlan brief`, `show interfaces trunk` | shows the VLANs and the trunks (this simulator answers the second with the interface list) |

---

Sales and Engineering each have people on both floors. Each team should reach
its own people and nobody else. Right now, nothing crosses between the floors.

## The network

```text
PC1 -- Fa0/1 [SW1] Fa0/2 -- PC2
               | Gi0/1
               | Gi0/1
PC3 -- Fa0/1 [SW2] Fa0/2 -- PC4
```

| VLAN | Team | Members |
|---|---|---|
| 10 | Sales | PC1, PC3 |
| 20 | Engineering | PC2, PC4 |

## The task

Finish `sw1.ios` and `sw2.ios`. Someone started SW1 and made mistakes. SW2 has
hardly been touched. When you are done:

- both VLANs exist on both switches
- each PC's port is an access port in its team's VLAN
- the link between the switches is a trunk at both ends, carrying VLANs 10
  and 20
- PC1 reaches PC3, PC2 reaches PC4, and Sales cannot reach Engineering

`python lab.py` runs the two pings that should work.
