# Chapter 16: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: three images of one head contradict each other; which sequences, with which times, separate four pairs of tissue in ten minutes?
- The fact that decides it, and the lesson: water, T1 and T2 of a lesion act against each other (a); inversion removes CSF (c); on the negative side of the inversion water and T1 act together (j).
- The answer on the last page: 3 T: FLAIR alone separates all four, MPRAGE meets the 1 mm3 condition for white and grey (6.7 min together), T2 train and gradient echo answer other questions, 9.9 min in all. 50 mT: one inversion with TI 90 ms, TR 1200 ms, 16 echoes, 6 averages, voxel 2.5 x 2.5 x 7.5 mm, readout 10 mT/m, 9.6 min; none of the 3 T times carries over.
- Published by name (`companion/ch16/expected/handover.json`): `clinic_{mprage,flair,t2,gre}_*`, `bench_stir_*`: times, scan time, expected signal of five tissues; `clinic_snr_unit`, `bench_snr_unit`. For 17, 18, 19, 42, 45.

## Items of the book plan

| Item (`outline/coverage.yml`) | Lesson that covers it |
|---|---|
| Standard sequence family and contrast behavior | a, c, d, e, g, i, k |
| Contrast agents and weighting choices | a, b, j, l |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a weight | Why is the lesion invisible in one image? | three factors, two directions | short TR makes it bright | plane of TR and TE | contrast weighting |
| b time | One long or two short measurements? | divide by root TR | the largest difference wins | difference against TR | CNR |
| c invert | Can the fluid be switched off? | every T1 has its zero | T1 ln 2 always | four recoveries | FLAIR |
| d angle | Is the Ernst angle best for contrast? | larger angle, water works against | the Ernst angle | signals against angle | dummy pulses |
| e prepare | Which moment does the image show? | the centre line decides | average of the train | train after inversion | MPRAGE |
| f spoil | Where did the contrast go? | constant gradient keeps memory | a larger gradient helps | signal against increment | RF spoiling |
| g train | What does a train cost? | blur, energy, stored paths | second echo smaller | phase graph | TSE, ETL, EPG, stimulated echo |
| h fat | Why four methods? | frequency or T1 | one method is enough | spectrum | saturation, water excitation, STIR, Dixon |
| i star | Which image shows the true size? | dephasing grows with TE and field | the black spot is the object | sphere | – |
| j answer | The programme for both fields | method carries over, numbers do not | copy the times | six images | – |
| k (extra) balanced | Where do the bands come from? | keep everything; T2/T1; 1/TR | – | profile | bSSFP, banding |
| l (extra) agent | How can one drug brighten and darken? | two rates, linear in C | more is brighter | signal against C | relaxivity |

## Knowledge inventory

| Item in the old chapter | Kind | New home, or note |
|---|---|---|
| Timing diagram, TR, TE, TI, family tree | definition | ch 12, 13, 15; table of weights in a |
| Spin echo signal, full and simple | derivation | a, derivations |
| Best TR, best TE | result | b |
| CNR, efficiency per root time, Rician bias | result | b; bias stays in ch 6 |
| Turbo spin echo, ETL, blurring, CPMG, variable angles | result | g |
| Spoiled echo, Ernst, approach, dummy pulses | derivation | d (Ernst derived in ch 12) |
| Two-angle T1 mapping, MP2RAGE | method | ch 17 (not lost: to be taken up there) |
| Spoiling 117 and 50 | result | f |
| FISP, PSIF | names | f shows the unspoiled steady state; names dropped |
| Inversion, null, incomplete inversion, STIR, FLAIR | derivation | c, h |
| MPRAGE | model | e |
| EPI timing, ghost, distortion, multishot | result | ch 15; contrast in i |
| Balanced sequence | derivation | k |
| Relaxation table, master table, decision steps | data | j |
| Contrast agents, SBM, correlation time, iron oxide | theory, data | l; correlation time in ch 12; iron oxide dropped |
| Fat suppression | result | h |

## Corrected

- T1 and T2 tables: values of ch 12 (white 840 not 600, white T2 70 ms (80 at 1.5 T), grey 1330 not 950, CSF 4300 not 3500 ms at 3 T; at 50 mT measured values).
- Fat shift 3.4 ppm (217, 434 Hz), not 3.5; Dixon times follow.
- "T2 nearly constant with field": false between 50 mT and 3 T for white and grey matter and above 3 T.
- MPRAGE "6 % of the steady value" was the remaining distance from the steady state, not the magnetization.
- Blurring formula of the train replaced by a computed table.
- 117 degrees is not "exact": 3 to 6 % below the ideal, sharp peaks beside it; assignment of increments to makers dropped (no source).
- Best TE for a lesion ignored water; with water 59 ms instead of 97.
- General relaxivity "3.5 to 5" replaced by the measured value of one agent.

- Old program (run): runs, but its "best TR for white/grey T1 contrast, 4000 ms" is the edge of its search range, where the difference comes from water and T2; the T1 optimum is 620 ms (360 ms per root time).

## Programs, and the second route that could disagree with them
`companion/ch16/contrast.py`; tests: Bloch ODE cycle by cycle, 2000 isochromats, closed form and 3000 pulses for the balanced sequence, anchor recomputed.

## Symbols (one meaning each; checked against the earlier chapters)
rho water content; q quality of inversion; kappa noise unit; phi_0 phase increment; r1, r2 relaxivity; p number of periods in derivation 3.

## Not done, and why
No published T1, T2 of brain lesions and no relaxivity at 50 to 64 mT found. ACR manual 2026 not opened (page gives no text).
