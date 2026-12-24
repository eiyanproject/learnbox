---
title: "From single-line to full wiring diagrams"
summary: "Turning a 単線図 into a 複線図 in three steps, with three-way switches and pilot lamps."
order: 2
kind: quiz
---

**What you'll learn.** A plan draws one line however many wires there are. To count wires you redraw it with every wire. The practical test needs the same skill.

After this lesson you can:

- redraw a lamp, switch and outlet circuit in three steps
- wire three-way and four-way switches
- place a pilot lamp for each of its three behaviours

## Chapter 0: the words in this lesson

| Term | Japanese | Meaning |
|---|---|---|
| **single-line diagram** | 単線図 (たんせんず) | one line per cable, whatever the number of wires |
| **full wiring diagram** | 複線図 (ふくせんず) | every wire drawn |
| **earthed-side wire** | 接地側電線 (せっちがわでんせん) | the white wire, N |
| **live-side wire** | 非接地側電線 (ひせっちがわでんせん) | the black wire, L |
| **switch return** | スイッチの戻り線 | the wire from a switch to its lamp |
| **three-way switch** | 3路スイッチ | works one lamp from two places |
| **four-way switch** | 4路スイッチ | sits between two three-way switches to add a place |
| **pilot lamp** | パイロットランプ | a small lamp that shows a state |

## Three steps

1. Take the **earthed side (white, N)** from the supply to every lamp and outlet.
2. Take the **live side (black, L)** from the supply to every switch and outlet.
3. Join each **switch to its own lamp**.

```
N (white) ───────┬───────────┬──────
                 │           │
               lamp ア     outlet
                 │           │
          ┌──────┘           │
       switch ア             │
          │                  │
L (black)─┴──────────────────┴──────
```

The switch is always on the live side. The lamp is then dead when the switch is off.

The letters イ, ロ, ハ or ア beside a lamp and a switch show which belong together.

## Three-way switches

A three-way switch has a common terminal **0** and two others, **1** and **3**.

- Live wire to terminal 0 of the first switch.
- Terminals 1 and 3 of the first to terminals 1 and 3 of the second.
- Terminal 0 of the second switch to the lamp.

Add a third place by putting a four-way switch in the middle of the two crossing wires.

## Pilot lamps

| Behaviour | Japanese | Pilot lamp goes |
|---|---|---|
| Always lit | 常時点灯 | across the supply, L and N |
| Lit together with the lamp | 同時点滅 | in parallel with the lamp |
| Lit when the lamp is off | 異時点滅 | in parallel with the switch |

## Key points

- N to loads, L to switches and outlets, then switch to lamp.
- Three-way switches are used in pairs.
- 異時 across the switch, 同時 across the lamp, 常時 across the supply.
