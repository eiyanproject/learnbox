---
title: Port security and hardening the access layer
summary: Limiting which devices may use a switch port, and three habits that make every switch harder to attack.
order: 3
files: [sw1.ios]
run: python lab.py
hints:
  - "Port security works on an access port, so put `switchport mode access` first. IOS refuses the command on a port that could still become a trunk."
  - "`switchport port-security` turns it on. `switchport port-security maximum 1` sets how many MAC addresses may use the port."
  - "`switchport port-security violation restrict` drops the frames that break the rule and logs them. The default, `shutdown`, disables the whole port."
  - "Fa0/1 and Fa0/2 get port security. Leave Fa0/3 and Fa0/4 alone, so that the tests can tell the two kinds of port apart."
---

## What you'll learn

Anyone who finds a network socket can plug a device into it. You can limit what
a switch port accepts, and close the ports that nobody uses. The exam asks about
both.

After this lesson you can:

- configure port security on an access port;
- compare the three violation modes;
- say what sticky addresses do;
- name three habits that harden a switch.

Builds on: section 2, lesson 1, *VLANs and access ports*, and section 2,
lesson 2, *Trunks between switches* (native VLAN).

This lesson covers port security and switch hardening. It does not cover
filtering by IP address (lesson 1, *Standard access lists*, and lesson 2,
*Extended access lists*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **access layer** | the switches where end devices plug in |
| **port security** | limits which MAC addresses a port serves |
| **MAC address** | the hardware address of a device |
| **maximum** | how many MAC addresses a port may learn |
| **violation** | a frame from a MAC address that is not allowed |
| **`protect`**, **`restrict`**, **`shutdown`** | drop without a log / drop and log / disable the port (the default) |
| **err-disabled** | the state of a port that a violation has shut down, until it is cleared |
| **errdisable recovery** | a timer that brings such a port back |
| **sticky** | learn the current MAC address and write it into the configuration |
| **running configuration** | the configuration in use now |
| **VLAN hopping** | reaching another VLAN through the native VLAN |
| **native VLAN** | the untagged VLAN on a trunk; set it to an unused one |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `switchport mode access` | needed before port security |
| `switchport port-security` | turns it on |
| `switchport port-security maximum 1` | allows one device |
| `switchport port-security violation restrict` | drop and log |
| `switchport port-security mac-address sticky` | learns and saves the MAC address |
| `shutdown` | switches off an unused port |
| `show port-security interface Fa0/1` | shows the state of the port and its violations |

---

The **access layer** is the switches where end devices plug in, including devices
that you cannot trust. **Port security** is the switch's answer to "someone
unplugged the printer and connected a laptop".

## What it does

```
interface FastEthernet0/1
 switchport mode access
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
```

The switch learns the **MAC address** (the hardware address) of the connected
device and refuses to serve any other. `maximum 1` means one device. Raise it
where a PC connects through an IP phone, which is the usual real exception.

**`switchport mode access` is required first.** IOS will not enable port security
on a port that could still turn itself into a trunk. The error message that you
get does not explain much.

This simulator accepts port security without that line, and its ports start as
access ports. It sends no frames from unknown MAC addresses, so it never shows a
violation. It does not accept `show port-security` either.

## The three violation modes

A **violation** is a frame from a MAC address that is not allowed. The mode says
what the switch does then:

| Mode | Traffic | Port | Logged |
|---|---|---|---|
| `protect` | dropped | stays up | no |
| `restrict` | dropped | stays up | yes, counter increments |
| `shutdown` (default) | dropped | **err-disabled** | yes |

`shutdown` is the default, and it is severe. The port goes **err-disabled** and
stays down until an administrator clears it. A configured `errdisable recovery`
timer can also bring it back. Without one, a violation on a port far away means a
visit to the site. This simulator does not accept `errdisable recovery`.

`restrict` is usually the practical choice. The unknown device is blocked, the
allowed one keeps working, and you find out.

## Sticky addresses

```
switchport port-security mac-address sticky
```

**Sticky** means that the switch learns the device that is connected now. It
writes its MAC address into the running configuration, so you do not type it by
hand. This is convenient. But the switch learns whatever is plugged in at that
moment, even the wrong device. This simulator does not accept this command, so
leave it out of your file.

## The rest of hardening the access layer

Hardening means making a device harder to attack. Here are three habits, and
each one answers a specific attack:

- **Shut unused ports.** A port with no configuration is in VLAN 1. It serves
  anyone who finds a live socket in a meeting room.
- **Do not use VLAN 1 for anything.** Every port starts in it, so it is the VLAN
  that an attacker can reach most easily.
- **Set the native VLAN to something unused.** Untagged frames on a trunk go into
  the native VLAN. **VLAN hopping**, reaching another VLAN, is based on this.

## Your turn

In the `switched` topology, do these steps in `sw1.ios`:

1. Make Fa0/1 and Fa0/2 access ports with port security enabled.
2. Allow a maximum of 1 MAC address on each.
3. Set the violation mode to `restrict` on both.

Leave Fa0/3 and Fa0/4 unconfigured.

Press **Run** to apply the file and ping PC2 from PC1. Then press **Check**. You
pass when every test passes.

## Key points

- Port security goes on an access port and limits the MAC addresses, with
  `maximum`.
- `protect` drops, `restrict` drops and logs, and `shutdown` (the default) leaves
  the port err-disabled.
- Sticky learns the connected address and writes it into the running
  configuration.
- Shut unused ports, do not use VLAN 1, and set an unused native VLAN.

Next: section 6, lesson 1, *JSON, REST and talking to a controller*, configures
a network from a program.
