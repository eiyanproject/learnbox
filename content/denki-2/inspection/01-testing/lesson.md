---
title: "Testing finished work"
summary: "The order of checks, insulation and earth resistance, and which instrument does what."
order: 1
kind: quiz
---

**What you'll learn.** New wiring is checked before the power goes on. Each check has its own instrument and its own number.

After this lesson you can:

- put the checks in order
- recall the lowest insulation resistance for each circuit
- choose the right instrument and connect it

## Chapter 0: the words in this lesson

| Term | Japanese | Meaning |
|---|---|---|
| **completion inspection** | 竣工検査 (しゅんこうけんさ) | the checks on finished work |
| **insulation resistance** | 絶縁抵抗 (ぜつえんていこう) | how well the covering stops leaks; higher is better |
| **insulation tester** | 絶縁抵抗計 (メガー) | measures insulation resistance with DC voltage |
| **earth tester** | 接地抵抗計 (アーステスタ) | measures the resistance of an earth electrode |
| **continuity test** | 導通試験 (どうつうしけん) | checks that wires are unbroken and rightly connected |
| **voltage detector** | 検電器 (けんでんき) | shows whether a wire is live |
| **phase-sequence meter** | 検相器 (けんそうき) | shows the order of the three phases |
| **clamp meter** | クランプ形電流計 | measures current without cutting the wire |

## The order

1. 目視点検: look it over
2. 絶縁抵抗測定: insulation resistance
3. 接地抵抗測定: earth resistance
4. 導通試験: continuity

Steps 2 and 3 may change places. A withstand-voltage test is not part of this for home wiring.

## Lowest insulation resistance

| Working voltage | Voltage to ground | At least | Example |
|---|---|---|---|
| 300 V or less | 150 V or less | 0.1 MΩ | 単相3線式100/200V |
| 300 V or less | over 150 V | 0.2 MΩ | 三相3線式200V |
| over 300 V | - | 0.4 MΩ | 三相4線式400V |

If the power cannot be cut for the test, the leakage current must be **1 mA or less**.

## How to connect the insulation tester

| Measurement | Loads | Switches |
|---|---|---|
| Between the wires (電線相互間) | removed | on |
| Between wire and ground (電路と大地間) | left connected | on |

## Earth tester

The electrode under test goes to **E**. The two helper electrodes, **P** and then **C**, go in a straight line, about 10 m apart. The meter uses AC so that the soil does not polarise.

## Meters

- Voltmeter in parallel, ammeter in series.
- Wattmeter: its current coil goes in series and its voltage coil in parallel.
- Power factor needs a voltmeter, an ammeter and a wattmeter.
- For leakage current, clamp **all** the wires of the circuit together.
- Before you remove an ammeter from a current transformer (変流器), short the transformer's secondary side. Never leave it open.

## Key points

- 0.1, 0.2 and 0.4 MΩ.
- Look, insulation, earth, continuity.
- Clamp all the wires to find a leak.
