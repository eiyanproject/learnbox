---
title: "Breakers, motors and lighting"
summary: "What each breaker reacts to and how fast, how motors start and turn, and how lamps differ."
order: 3
kind: quiz
---

**What you'll learn.** One breaker reacts to too much current, another to a leak. Motors and lamps each have a few facts the exam repeats.

After this lesson you can:

- choose between the kinds of breaker, and say when they must trip
- find a motor's speed and reverse it
- compare lamps

## Chapter 0: the words in this lesson

| Term | Japanese | Meaning |
|---|---|---|
| **earth leakage breaker** | 漏電遮断器 (ろうでんしゃだんき) | cuts the circuit when current leaks to the ground |
| **zero-phase current transformer** | 零相変流器 (れいそうへんりゅうき) | the part of a leakage breaker that senses the leak |
| **magnetic switch** | 電磁開閉器 (でんじかいへいき) | an electromagnetic contactor plus a thermal relay |
| **thermal relay** | 熱動継電器 (ねつどうけいでんき) | stops a motor that is overloaded |
| **induction motor** | 誘導電動機 (ゆうどうでんどうき) | the common AC motor |
| **synchronous speed** | 同期速度 (どうきそくど) | the speed of the turning magnetic field |
| **star-delta starting** | スターデルタ始動 | starts a motor in star, then runs it in delta |
| **ballast** | 安定器 (あんていき) | steadies the current in a fluorescent lamp |
| **illuminance** | 照度 (しょうど) | how much light falls on a surface, in lux (lx) |

## How fast a breaker must trip

For a molded-case breaker rated 30 A or less:

| Current | Must trip within |
|---|---|
| 1 × rated | does not trip |
| 1.25 × rated | 60 minutes |
| 2 × rated | 2 minutes |

A cartridge fuse of 30 A or less stands 1.1 times its rating. It must blow within 60 minutes at 1.6 times, and within 2 minutes at 2 times.

## Poles and elements

**2P1E** has two poles and one overcurrent element. It suits 100 V branches, with the plain pole (N) on the earthed wire. A 200 V branch of a three-wire supply needs **2P2E**.

## Three-phase induction motors

- Synchronous speed = 120 × f ÷ p, where p is the number of poles. The rotor turns slightly slower.
- Swap any **two** of the three wires to reverse it.
- Starting directly on the line takes 4 to 8 times the rated current.
- Star-delta starting cuts the starting current to **one third**, and the starting torque as well.

A capacitor for power factor goes in parallel with the motor, on the load side of its switch.

## Lamps

| Lamp | Points |
|---|---|
| Incandescent (白熱電球) | power factor near 100%, short life, low efficiency |
| Fluorescent (蛍光灯) | needs a ballast; more efficient than incandescent |
| LED | long life, high efficiency; its power factor is lower than an incandescent lamp's |
| Sodium (ナトリウムランプ) | yellow light that carries through fog; used in tunnels |

## Key points

- 1.25 times in 60 minutes, 2 times in 2 minutes.
- N = 120f ÷ p; swap two wires to reverse.
- Star-delta: one third of the starting current.
