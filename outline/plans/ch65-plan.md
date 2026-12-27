# Chapter 65: plan

Title: «ایمنی آهنربا و هلیوم سرد: لوله تخلیه گاز، اکسیژن اتاق و دکمه خاموش کردن میدان»

## The chapter in four lines
- Opening puzzle: eight good yearly reports, and in the quench fog enters the room. What had nobody measured? How much gas entered, and where and after how many seconds was the oxygen below 18 %?
- The deciding fact: in normal service the vent pipe carries no gas, so no reading of the magnet tests it (lesson a); the pressure in the pipe pushes gas through a small opening (d).
- Answer: the open cross-section and the tightness of the pipe. 6.5 kg (3.5 % of the helium) = 39 m3; below 18 % in the jet at once, under the ceiling after 5 s, at 1.5 m after 13 s; the monitor sounds after 17 s. Decision: leave at the sound, fog or any suspicion, never wait for the monitor.
- Later chapters: handover keys story_*, vent_peak_*, sensor_reading_error_level (66: training, plan).

## New against 24, 25, 54
Those have: mean oxygen of the room, constant-density pressure loss, door force, outlet rules, when to press the button. New here: gas that warms in the pipe and the time of the pressure peak; two hidden faults that strengthen each other; weight of cold mixtures; jet and layers; lag and helium error of the monitor; what the button cannot tell about itself; small magnets.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a silent | What did eight good reports test? | A pipe without flow is not tested by service | the magnet is inspected, so the pipe is | table | quench pipe |
| b short | What does a short pipe cost in pressure? | loss = factor x dynamic pressure | long pipe = friction | pipe with parts | isolating joint |
| c warm | When is the pressure highest? | cold gas meets a warm pipe; peak before the largest flow | at the largest flow | pressure and flow in time | |
| d leak | How much through a slot? | pressure in the pipe sets the leak; covered outlet raises it | 96 % out = success | leak in time | |
| e mix | Does cold helium rise or fall? | the mixture is almost as heavy as air | helium always rises | density against oxygen | |
| f room | Where and when? | jet first, then layers | the ceiling only | SECTION OF ROOM (hardest) | gas jet, oxygen-deficient |
| g monitor | What does the number on the wall mean? | place, lag, gas | it protects because it is there | curves with lag | oxygen monitor |
| h cold | What does the cold itself do? | skin, liquid air, steel, contraction | only the liquid is dangerous | contraction and joint | enrichment, transition |
| i button | What may the button not do? | it makes a quench; needs the same pipe; own hidden failure | it makes everything off | tree | |
| j answer | the opening question | | | tables | |
| k small (suppl.) | What changes with a few litres, in transport, at the end? | | sealed = harmless | table | |
| l bench (suppl.) | What if nothing can be switched off? | | small = harmless | | |

Wrong beliefs of a newcomer: explosion (c), monitor protects (g), helium not poisonous (f), pipe always works (a), magnet off with the machine (i), small permanent magnet harmless (l).

## Knowledge inventory of the old chapter

| Item | Kind | New home |
|---|---|---|
| ½LI², B² volume estimate, time constant, bridge detection, dump resistor | derivation | duplicate of 24 |
| expansion ratio 700 to 757, 750 L gas per litre | derivation | duplicate of 10; used in k |
| vent rate from energy | estimate | replaced by the flow of 24 |
| Darcy-Weisbach, choked flow, minimum area | derivation | b, c, derivations |
| full-mixing model, transient | derivation | duplicate of 54; f goes on from it |
| physiology table | data | f (two sentences from EIGA) |
| ODH class with fatality factor | method | g, one paragraph with SLAC as source |
| ventilation balance | derivation | g |
| sensor kinds, lag, levels, fail safe, voting | method | g; voting is 62 |
| cold burns, first aid, clothing | data | h; first aid temperature removed: not confirmed |
| brittleness, contraction, air ice, liquid air | result | h |
| emergency unit, loop, battery, test, three buttons | method | i |
| failure table, fault tree | method | a, i, examples |
| projectile estimate, zones, 5 G line | result | 63, 20; 0.9 mT in j |
| repair entries KB-65-01 to 04 | data | examples (find the fault) |
| helium price, developments 2023 to 2026 | data | duplicate of 25 (facts); k |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| 1.5 T, 50 H, 6.25 MJ, half of 1500 L boils | not the machine of the book | 11.06 MJ, 88.45 H, all 1500 L in 21 s, 11.8 kg/s | ch22, ch24 |
| gas in the pipe has the density of 0 degrees C, 1143 m/s | gas is cold; no pipe carries that | 10 K at the inlet, warming by the wall | program, maker's table |
| pressure loss goes with 1/D^4 for a long pipe | friction part goes with 1/D^5 | both terms | derivation |
| fatality factor: 1 below 18 % ... CERN | wrong numbers and wrong source | 1e-7 at 18 %, 1 at 8.8 % | SLAC 2020 |
| broken wire of the button loop starts a quench | contradicts 24 and 62 | fault report, no automatic quench | ch62 |
| 5 gauss line as limit | edition of 2022 | 0.9 mT; 0.5 mT as cautious choice | ch20 |
| fault tree with OR at the top | text says that several must fail | AND between gas in the room and person still there | ch62 |
| helium collects at the ceiling, crouching is safe | cold mixture is almost as heavy as air; spills filled the whole section | no height is safe | CERN 2015, Fermilab 2005 |
| oxygen monitor reads the oxygen | lag; capillary cells read too high in helium | true 18.5 % shown as 19.5 % | RAE TN-152 |
| first aid with water of 40 to 42 degrees C | not confirmed by an opened source | left to the medical procedure (66) | |

## Programs and second routes
`vent.py`: constant-density formula of 24; closed formula at constant temperature; heat balance. `air.py`: full mixing of 54, conservation; maker's 78 %. Maker's pressure table (GE): same rise of the loss per metre.

## Not done
No three-dimensional flow calculation; no two-phase flow; no water vapour or liquid air; no measurement of a real quench in a room.
