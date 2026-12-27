# Chapter 62: plan

## The chapter in four lines
- Opening: the bench amplifier has two stop channels of different design. 500 morning tests: A dead 5 times, B 6, both 4. The product says 1 in 8300 mornings.
  **Why did the product mislead, and what must change so that both are dead on fewer than 1 in 10,000 mornings?**
- Clues: button on the same line works, lamps dark, test pulse seen, no part replaced, power cycle cured both. Rivals: chance (3e-8), stop line, clock or program, two parts at once.
- Turn: separating the supplies alone is not enough (3.1e-4 with a common share of 0.1).
- Answer: one 24 V supply for both, and silence read as health. Separate supply, loop and cut; current = permission; comparisons that reveal failures at once; less available power.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess |
|---|---|---|---|
| a-words | How does a failure become harm? | hazard, sequence, situation, harm; P1 P2 | hazard = failure |
| b-parts | What does each part do when it fails? | hidden failures; FMEA | never acted = good |
| c-tree | Which combinations suffice? | and, or, cut set | product always |
| d-common | Why both together? | common share limits both (hardest picture) | better channels help |
| e-interval | How long was it hidden? | rate times half the interval | the test found it, so no harm |
| f-time | How fast, which way? | detect + act + decay < harm; safe state per part | everything off |
| g-loop | How does the request travel? | current = permission; what the loop cannot see | wire break is the only fault |
| h-judge | What is a risk number worth? | interval, criteria first | one number against a limit |
| i-order | Which measure first? | design, protection, information; people | a sign is equal |
| j-answer | Does it work, how do we know? | common share for the unknown; fault injection | 500 clean days prove it |
| k-votes (suppl.) | One of two or two of three? | votes do not lower the common part | |

## Inventory
See `ch62-coverage.yml`. Moved: SAR limits and standards map to 63; cyber security, development process of software to 41 and 56; oxygen and vent to 65; restart procedures to 66. Case numbers of the old "integrated study" not kept (invented probabilities).

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| average for two channels = (rate T / 2)^2 | product of averages | rate^2 T^2 / 3, derived and simulated |
| layers multiplied as if unrelated | common causes | d-common |
| magnet 50 H, 6.3 MJ; helium 1700 L | not the story's magnet | 11 MJ (ch22) |
| tables of IEC 61508, clause numbers of ISO 14971, ALARP/AFAP wording | texts never opened | left out, said so |
| invented probabilities in the RF tree shown as results | no source | labelled assumptions, with interval |
| quench unit as reflex safe state | a quench is itself a hazard | magnet stays |
| «حالت ایمن» | settled term is «حالت امن» | changed, also in the title |
| fda_mri_industry as source | does not carry the claim | not cited |

## Numbers of chapters 37, 39, 41 used (provisional)
Only 37: wrong weight 0.93 and 1.40 W/kg; "zero watts during a pulse is a fault". None of 39 or 41.

## Proposed story facts
Bench machine: 50 W amplifier with two stop channels, common 24 V supply until this chapter; afterwards two supplies, two loops and a 2 W amplifier for daily work. Log of 500 mornings.

## Not opened
ISO 14971 after definition 3.15, ISO/TR 24971, IEC 61508, IEC 60601-1, MDR Annex I, NUREG-1480, text of Cox 2008.
