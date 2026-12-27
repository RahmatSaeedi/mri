# Chapter 64: plan

## The chapter in four lines
- Opening: the cabinet of the bench machine works, the breaker never tripped, the residual-current device obeys its test button, the loop at the socket is good.
  A qualified electrician still reads 115 V between enclosure and building earth. A second meter that lets a little current flow reads 3.4 V.
  **What is broken, and why does no protection say so?**
- Clues: 115 V is half of 230; 3.4 V across 10 kilohm = 0.34 mA; both zero with the plug out; meters checked before and after; cabinet opened two weeks ago for a fan; rubber feet, optical fibre.
  Rivals: insulation fault (would be near 230 V and would stay), bad meter, pick-up from neighbour cables (stays with plug out), static charge, dead breaker or RCD.
- Answer: the protective conductor is interrupted inside the cabinet, after the point that was tested. The filter's two capacitors halve the mains. No protection sees it, because every one of them needs current.
  The weak voltage is the sign, not the danger: after the next insulation fault the enclosure stands at 230 V, silent.
- Hardest picture: three states of the same circuit in one drawing with the numbers (h-answer).

Why variant B and not "switched off, still charged": the finished chapters 31 and 62 have already told the bank; its answer needs one lesson. B needs the closed path, the RCD, the leakage and the isolation (nobody may open the cabinet before that).

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess |
|---|---|---|---|
| a-body | When does current harm? | current, path and duration together | voltage kills / current kills |
| b-loop | Where does the fault current go? | back to the transformer; earth wire makes the current LARGE | earth swallows electricity |
| c-residual | What does an RCD compare? | sum of the conductors; limits time, not current | it prevents the shock |
| d-direct | What if the fault is direct current? | core saturates; floating bus gives no current | any RCD sees any fault |
| e-leakage | Can current flow without a fault? | capacitors to the enclosure; same current, other path: patient limits | leakage = defect |
| f-stored | What is left after switching off? | capacitors, each half by itself; silent failure of the resistor | dark = dead |
| g-isolate | Why is a switch not enough? | every part of isolation answers one mistake; the proof is a checked meter | switch off = isolate |
| h-answer | What is broken? | hidden interruption; three states (hardest picture); weak connection is worst | low current = harmless |
| i-emc (suppl.) | Why not one earth wire for all? | one wire, two frequencies | earth is earth |
| j-fire (suppl.) | Why does no breaker see a bad joint? | heat grows without extra current | fuse prevents fire |

## Inventory
See `ch64-coverage.yml`. Moved: clearance, creepage (52); shielding (54); RF burns, SAR (37, 63); fault tree and common cause (62); helium and magnet (65); procedures (66).

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| arc energy formula 5 I t | invented | deleted, no arc calculation |
| p1 p2 gains "six orders" | 1e-3 to 1e-6 is three | left to 62 |
| magnet 30 H, 3.75 MJ | not the story's magnet | 11.06 MJ (ch22) |
| touch voltage 10 V in the fault example | neglects that the share of the protective conductor is large | 55 V, calculated |
| microshock factor "exactly 1000" from areas | invented constants | patients measured by Swerdlow; limits of the standard with its rationale |
| 4 mF, 1000 V, 50 kilohm | not the story's bank | 12 mF, 2600 V in two halves (ch31) |
| "safety monitor" program with thresholds | looks like a protection | removed; fault loop calculator instead |
| 41 C, 5 gauss, 2.5 mm / 4 mm, IEC 62353 limits, `fda_mri_industry` | no opened source, or not this chapter | deleted |
| PE sizing derivation changes resistivity model silently | constant and linear mixed | derived with linear resistivity |

## Standards read or not
Read: IEC 60601-1:2005 (partial copy: 8.1, 8.7.3, table 3, rationale), previews of IEC 60364-4-41 AMD1 (table 41.1) and IEC 60479-1:2018 (to clause 4.4); catalogue pages for editions.
Not read: IEC 60479-1 zones (only as redrawn by BEAMA), 60601-1 amendments, 60601-1-2, 61010-1, 60364-5-54 and 7-710, 60898-1, NFPA 70E (2024 and 2027), CISPR 11.

## Proposed story facts
Bench cabinet: class I, 230 V, breaker C16, 30 mA RCD, filter 4.7 nF per side, bought ready with certified supplies; optical fibre to the computer. In this chapter its protective conductor was found loose and repaired by the authorised service.
