---
title: "Allowable current and feeders"
summary: "How much current a wire may carry, the reduction inside a pipe, and sizing a feeder with motors."
order: 2
kind: quiz
---

**What you'll learn.** Every wire has a limit. Put several in one pipe and the limit falls, because they warm each other.

After this lesson you can:

- recall the allowable current of common wires
- apply the reduction factor for wires in a pipe
- size a feeder and its breaker when motors are connected

## Chapter 0: the words in this lesson

| Term | Japanese | Meaning |
|---|---|---|
| **allowable current** | 許容電流 (きょようでんりゅう) | the most current a wire may carry all the time |
| **reduction factor** | 電流減少係数 (でんりゅうげんしょうけいすう) | what you multiply by when wires share a pipe |
| **solid wire** | 単線 (たんせん) | one thick strand, sized by diameter in mm |
| **stranded wire** | より線 (よりせん) | many thin strands, sized by area in mm² |
| **feeder** | 幹線 (かんせん) | the main line that feeds several branch circuits |
| **rated current** | 定格電流 (ていかくでんりゅう) | the current a device is made for |
| **overcurrent breaker** | 過電流遮断器 (かでんりゅうしゃだんき) | cuts the circuit when the current is too large |

## Allowable current (600 V vinyl wire, 30 °C or less)

| Solid | Current | Stranded | Current |
|---|---|---|---|
| 1.6 mm | 27 A | 2 mm² | 27 A |
| 2.0 mm | 35 A | 3.5 mm² | 37 A |
| 2.6 mm | 48 A | 5.5 mm² | 49 A |
| 3.2 mm | 62 A | 8 mm² | 61 A |

## In one pipe

| Wires in the pipe | Factor |
|---|---|
| 3 or fewer | 0.70 |
| 4 | 0.63 |
| 5 or 6 | 0.56 |

Three 1.6 mm wires in a pipe: 27 × 0.70 = 18.9, so about 19 A. The exam treats a VVF cable of up to three cores the same way.

## Feeders with motors

Let I_M be the total motor current and I_H the total of the other loads.

| Case | The wire must allow at least |
|---|---|
| I_M is not larger than I_H | I_M + I_H |
| I_M is larger, and is 50 A or less | 1.25 × I_M + I_H |
| I_M is larger, and is over 50 A | 1.1 × I_M + I_H |

With motors, the feeder's breaker may be up to 3 × I_M + I_H. It may not be more than 2.5 times the wire's allowable current.

A **demand factor** (需要率) reduces the currents first, when the question gives one.

## Key points

- 1.6 mm is 27 A, 2.0 mm is 35 A, 5.5 mm² is 49 A.
- Up to three wires in a pipe: × 0.70.
- Motors: 1.25 up to 50 A, 1.1 over 50 A.
