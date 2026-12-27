# Chapter 19: rulings of the coordinator (2026-12-24)

Sources: `ch19-review-student.md` (S), `ch19-review-expert.md` (E), `ch19-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **The number 0.48 is not a prediction for the machine (E-W1, W2, M4, U2).** It holds in a uniform field without diffusion. In the chapter's own permitted field (1600 ppm) E gets 0.28 for the first file and about 0.18 for the second, by two methods. Calculate this yourself in the companion (random walk or phase graph with diffusion, the file's timing, one test), for both files and at least three fields (uniform, 800, 1600 ppm), and publish both sets. The sign of a console that does not change the phase is then the COMPARISON of the two files, not one number; say for which field the two can no longer be told apart. This belongs in the last main lesson as part of the answer, in a small table, not in a footnote. The ±10 % of B1 goes with it. Exercise 8 as E writes it.
2. **Why the sum of zero does not give the formula (S-M1, U1, U10; L-R9).** The chapter's central step has no reason. Say it with arrows: the spoiler makes the sum over a pixel zero at one instant, but each spin keeps its own magnetization; the next pulse turns part of it back, and with the same spoiler in every repetition part of it is in phase again. The formula assumes that each single spin has lost it. Then why the changing phase breaks this. Two spins below the formula get their own sentence.
3. **The rule for the number of spins (S-W1, L-R7, R8, E-U2).** One rule, and the examples obey it (5, 7, 11; field image with a prime above the turns that field and spoiler make together). Recalculate the field image with it.

## Decisions

- **Title** «آزمایشگاه شبیه‌سازی: از معادلات بلاخ تا پیش‌بینی تصویر یک توالی» and the glossary are done.
- **L-R1** (listing shows no recording in blocks 1 to 7), **L-R2, R3** (safety: forbid, permit nothing), **R4, R14, R17, R18**: accepted.
- **E-W3, W4:** open the two sources yourself before you write them; the versions as of the end of 2026.
- **Studio:** 46 averages as E-M1; the water content of the lesion as E-M2; the command does not reveal the plan (S-M3); pass mark for another valid plan (S-H5).
- **S-U2:** two lines on installing, and the program says in plain words what is missing instead of a traceback.
- **S-W2** 518 Hz; **S-M2** ratio and signal are named; **S-U3 to U9, U11**, **H1 to H4:** accepted. H4: the paragraph moves to the supplementary lesson with one number.
- **E-S1, S2, S3:** accepted. S2: read the ringing of chapter 35 (`dead_time_bench`, closed) by name.
- **Handover:** E's keys completely. The note of the ratio without phase says: uniform field, no diffusion, not an acceptance number.
- **Chapters 16 and 20** are changed by me.

## Refused

- Nothing. Do not simulate concomitant fields or convection: one list item is enough.

## Frame

At most 36 pages with references. Order: program and handover, figures, then text. Programs of about a minute. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 19`, view every page, write the log below.

## Log of the writer, round two (2026-12-24)

- **Own calculation** (`lab.py`, `k_machine.txt`; random walk, finite pulses, timing of the file; ratio liquid/white, file 1 | file 2): uniform without diffusion 0.476 | 0.178 (closed form 0.48 | 0.18); uniform with diffusion 0.45 | 0.17; 800 ppm 0.35 | 0.16; 1600 ppm 0.28 | 0.18; 2400 ppm 0.27 | 0.22; 3300 ppm 0.30 | 0.29. Difference of the liquid over the noise of a pixel: 7.9, 7.6, 5.0, 2.3, 1.0, 0.3. So: up to about 2400 ppm the mean of the tube (26 pixels) separates the files, at 3300 ppm no longer clearly. Test: phase graph with diffusion within 3 % (uniform) and 12 % (1600 ppm, ideal pulses).
- **B1 ±10 %** (uniform field): file 2 0.16 | 0.22 when averaged over 64 repetitions, as E. A single repetition gives 0.14 to 0.24, because the echo of the quadratic phase then changes from repetition to repetition.
- **Rule for the number of spins:** no common divisor with the turns, repeat with two larger ones (5, 7, 11); field image with 23 spins.
- **Studio:** 46 averages, 592 s; formula 6.4 sigma, holds down to kappa 0.45; water 0.90 gives 5.1. T1 limit of the lesion 465 ms.
- **Sources opened:** JEMRIS 2.9.2 `src/jemris.cpp` (`-x` writes .seq); MRzero-Core CHANGELOG (1.6.0, `samples_*`, default 1); Pulseq specification (1.5.2, 28 Apr 2026).
- **Cut for the page limit:** listing of `voxel` (now one sentence), table of the chain of causes, the field image as an own figure (now the third panel of @fig-ch19-answer; `ch19-field` deleted), one row of the table of four spins, last pointers to chapters 39 and 41, citation of Zur (chapter 16 has it).
- **Not done:** concomitant fields, motion, change of the field along the tube (list only). Table 19.6, 19.11, 19.13 and 19.14 break over a page with a repeated head. `lab.py` needs 1.5 minutes with 4 processes, more than the minute asked for.
- **Proposal, shared:** reference notes of E-S3.
