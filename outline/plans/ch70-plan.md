# Chapter 70: plan

Proposed title: «عیب‌یابی: از نشانه خرابی تا بخش خراب» (old title names fault trees, which chapter 62 teaches).

## The chapter in four lines
- Opening: the bench machine's daily check says only: the ratio of signal to noise is half of last week's. Ten suspects. **Which test first?**
- The fact that decides it: half the ratio is half the signal or twice the noise; the check scales every picture, so it hides which. The raw files of both days are already there.
- Answer: read signal and noise separately from the two files at hand, 3 minutes, splits the log's twenty faults 6 : 11 : 2 : 1. Not the exchange of the most frequent culprit (preamplifier, 60 min), not the exact instrument (network analyser, 40 min). A third repeat (8 min) tells nothing: all ten predict the same. Then label 1 min, known signal 15 min: the plug before the preamplifier. Mean over the log 15 min; preamplifier first 66 min; the order flips above 3.6 min of reading.
- For later chapters: `cause_story_ch70`, `way_to_connector`, `mean_minutes`, `preamp_after_helpful_exchange`.

## Items of the book plan
| Item | Lesson |
|---|---|
| Fault trees and failure-mode catalogs per subsystem | a, c (a table of predictions is the tree read from below), k; trees themselves in 62 |
| Map symptoms to diagnoses | a to j |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-sign | What do we know from the complaint? | a sign is not a cause; a message names the part that noticed | the named part is broken | |
| b-safe | When must we not search at all? | signs of danger end the search | fault finding permits opening | |
| c-table | What is a test worth? | only what its answers separate; write predictions first | every test teaches something | dark (areas) |
| d-minutes | Which test first when times differ? | pieces small per minute | most probable cause first | |
| e-middle | How is a chain cut in half without opening it? | known signal; stored raw data | new program made the picture good, so the program was the fault | chain |
| f-prior | What does an uncertain answer change? | weight times chance of the answer | normal answer clears | bayes |
| g-swap | It works after the exchange: found? | an exchange changes five things; put the old part back | yes | swap |
| h-rare | Fault that hides, two faults | catch it at work; compare numbers, not good/bad | good test = healthy | |
| j-answer | the opening question | | | ten, plane, minutes |
| k-catalogue (suppl.) | Other subsystems | sign, suspects, separating test, chapter | | tables |
| l-published (suppl.) | What is really known | few counts, no tested learned diagnosis on MRI | | |

## Inventory of the old chapter
| Item | New home |
|---|---|
| Boolean algebra, cut sets, structure function, MOCUS, BDD, inclusion-exclusion, importance measures | 62; importance measures dropped (no use here) |
| FMEA columns, S/O/D, RPN, action priority, beta factor | 62 |
| Hazard rate, bathtub, Weibull | 68 |
| Availability, series system, block diagram | 67 |
| Trees and catalogues per subsystem | k, one table per family, each row checked against its chapter |
| Cold head stop, joint drift, water flow, gradient gain error, Friis, clock | 25/68, 23, 30/31, 31/58, 34/36, 38; as rows of k |
| Bayesian symptom engine | f and companion program |
| Entropy, choice of the test | c, d (bit formula from 55) |
| Reconstruction or acquisition? | e |
| Repair-entry template | 71 |
| Integrated example, ghost | example 1 |
| State of the art | l |

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| If the artefact goes away with other reconstruction settings, the cause is certainly the reconstruction | phase correction removes a ghost made by the gradient chain; leaving out a bad channel hides it | e: crossing old and new data with old and new program |
| N/2 ghost is not removed by reconstructing again | chapter 15 and 45 remove it so | e, example 1 |
| A constant delay of 1 ns gives a ghost; 46 degrees is about half a radian | 0.80 rad; a constant phase gives no ghost, a change from line to line does (38) | k |
| Cold head stop: hours to two days; sealed: minutes | 25: about ten days, 6 to 18 on paper; sealed 3.5 h on paper | k, pointer |
| S, O, D and probabilities without source | invented | deleted; story counts named as invented |
| Low SNR in all channels: power amplifier | ten suspects | whole chapter |
| Shake the cable as a test | disturbs the evidence, may be energised | g, b |
| «قطعاً» in diagnoses | one unknown cause is always possible | f |
| Uncited references | not opened | only opened sources |

## Programs and second route
`companion/ch70/suspects.py`: chain model, value of a test, best plan by dynamic programming. Second routes: brute-force recursion without memory on small sets, a simulation of answers for Bayes, circuit sums by hand.

## Symbols
$p$ share of the weight in one group; $H$ mean number of halvings (as in 55); $w$ weight; $q$ share of pictures with the fault; $R$ contact resistance.

## Sources opened 2026-12-24
Chu 2022 (PDF), Gach 2019 (full text), Iadanza 2019 (full text), Atabonfack 2026 (preprint), Pfaff 2025 (abstract). Searched without result: MRI failures by subsystem over many sites; learned diagnosis tested on MRI scanners with confirmed causes; share of «no fault found» for MRI.
