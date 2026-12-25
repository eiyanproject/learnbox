---
title: Extended access lists
summary: Matching on destination and protocol as well as source, and why that changes where you put the list.
order: 2
files: [edge.ios]
run: python lab.py
hints:
  - "`ip access-list extended NAME` opens a named list. Each rule is then `permit` or `deny`, followed by `<protocol>` `<source>` `<destination>`."
  - "`deny ip any host 8.8.8.8` blocks everyone from that one destination. `permit ip any any` after it lets everything else through."
  - "Order matters, so put the deny first. A `permit ip any any` before it would match everything, and the router would never reach the deny."
  - "Apply the list inbound on Gi0/0 with `ip access-group BLOCK_WEB in`."
---

## What you'll learn

Often you must block one destination, not one sender. A standard list cannot do
that, but an extended list can. The exam asks how to write one and where to
put it.

After this lesson you can:

- write a named extended list with protocol, source and destination;
- use `any` and `host` in place of long wildcard masks;
- say why an extended list goes near the source;
- put the rules in an order that works.

Builds on: lesson 1, *Standard access lists*.

This lesson covers extended lists on a router. It does not cover limits on switch
ports (lesson 3, *Port security and hardening the access layer*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **extended ACL** | matches protocol, source and destination; numbered 100-199, or named |
| **named ACL** | a list with a name; you can edit its lines one by one |
| **rule shape** | the order of the parts in a rule: `action protocol source destination` |
| **`any`** | every address: `0.0.0.0 255.255.255.255` |
| **`host X`** | one address: `X 0.0.0.0` |
| **near the source** | where an extended list goes, so that unwanted traffic is dropped early |
| **unreachable rule** | a rule after a broader rule that already matches everything |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `ip access-list extended BLOCK_WEB` | creates a named extended list |
| `deny ip any host 8.8.8.8` | denies all IP traffic to 8.8.8.8 |
| `permit ip any any` | permits everything else |
| `access-list 100 deny ip any host 8.8.8.8` | the numbered form |
| `ip access-group BLOCK_WEB in` | applies it to arriving traffic |

---

A standard list can only ask who sent the packet. An **extended ACL** can also
ask where the packet is going and what protocol it uses. That is usually what
you want.

## The shape of a rule

```
ip access-list extended BLOCK_WEB
 deny ip any host 8.8.8.8
 permit ip any any
```

Each rule has the shape `action protocol source destination`. The protocol `ip`
means all IP traffic. Numbered extended lists (100-199) work the same way:

```
access-list 100 deny ip any host 8.8.8.8
```

Named lists are better than numbered ones. The name says what the list is for.
You can also edit single lines, without deleting and typing the whole list
again.

This simulator does not support the numbered extended form, and it stops with a
`ValueError` if you use it. Use a named list here.

## Address shorthand

| Written | Means |
|---|---|
| `any` | 0.0.0.0 255.255.255.255, which is every address |
| `host 8.8.8.8` | that single address |
| `192.168.10.0 0.0.0.255` | that /24 |

`host X` and `X 0.0.0.0` are the same thing. `any` and `0.0.0.0 255.255.255.255`
are the same thing. The exam uses all four spellings.

## Where the list goes is different

Standard lists go near the destination. They match only the source, so near the
source they would block that source from everything.

Extended lists go **near the source**. They can match the exact destination, so
you can drop unwanted traffic at the first router that it meets. Otherwise the
network carries it all the way and drops it at the far end. Every link in between
would do useless work.

Learn the pair: standard near the destination, extended near the source. It is a
reliable exam question.

## Order, again

The first match still wins, and the implicit deny is still at the end. Two rules
in the wrong order are the most common reason that an extended list "does
nothing":

```
permit ip any any        <- everything matches here
deny ip any host 8.8.8.8 <- unreachable
```

The second line is an **unreachable rule**: no packet can ever get to it.

The pings in this simulator are not TCP or UDP traffic. A rule for `tcp` or
`udp` is accepted, but it has no effect on them.

## Your turn

The `edge` topology has NAT already configured in the starter file. In
`edge.ios`:

1. Add a named extended list called `BLOCK_WEB`. It must stop **any** host from
   reaching 8.8.8.8 and permit everything else.
2. Apply it inbound on Gi0/0.

Press **Run** to apply the files and run three pings. The two pings to the server
show `UNREACHABLE`, and that is correct here. The ping to 203.0.113.1 must work.
Then press **Check**. You pass when every test passes.

## Key points

- An extended list matches protocol, source and destination, and can have a name.
- `any` is every address, and `host X` is one address.
- Extended lists go near the source, and standard lists near the destination.
- Put the specific `deny` before `permit ip any any`, or it is unreachable.

Next: lesson 3, *Port security and hardening the access layer*, limits which
devices may use a switch port.
