# Chapter 32: rulings of the coordinator for round two (2026-12-24)

S = `ch32-review-student.md`, E = `ch32-review-expert.md`, L = `ch32-review-language.md` (row numbers). Every finding not named here is accepted as
its reviewer wrote it. Paste-ready texts are proposals: the chapter must read as one voice.

## Biggest changes

1. **Best radius (E-M1, S-U11, L-28, L-29, L-42 of the table).** d/√5 holds for a loop ON the surface. With the 1 cm gap body noise alone gives no useful best radius; the loop's own
   resistance stops the shrinking. Use E's small table (recomputed by your program, at most three rows) as the bridge to 2.2 and 1.8 cm. Lesson, key idea, summary table, exercise and the glossary-free wording must all carry the condition.
2. **Reception with the other component, and the lopsided picture (S-W1, S-U3, L-20, L-21, L-22, E-H2, S-S2, S-S4).** The heart of lesson e. S's two-loop argument (90 + 90 = 180: the arrangement that transmits best receives nothing) comes BEFORE the phasor steps, with a small figure.
   The image: at a small flip angle the product is symmetric; with 90° on the axis the angles are 97° and 58° (checked by the coordinator). The scene states the 90° pulse.
3. **Turns and the final answer (S-M2, S-M3, S-U2, E-M2, E-M5, L-5, L-50).** What happens without the fixed copper area; why several turns at 50 mT although N cancels; 1.97 belongs to one turn of tube; proximity named with E's example. Conductor at 3 T: 1 % at 5 cm, about 8 % at 2 cm. After the
   answer S's rule for a third machine, with one worked line for 0.3 T (S's test: recompute).
4. **What the model rests on (E-M3, E-M4, S-U12).** The share of the capacitor carries "with Q 1000"; the headline numbers 1.88 and 1.01 are robust: say so with E's range. Comparison with Kumar at 1 T and 3 T: the real loop loses 1.4 to 2 times what the model has.
5. **People and the machine.** مریم is the physicist, نیلوفر the imaging specialist, no بهنام. The 3 T machine of the group exists on paper only: the loop and the image are made on the 3 T scanner of a hospital («دستگاه ۳ تسلای یک بیمارستان»), said in one clause in the opening and used in lesson e.
   That the numbers come from a model stays in the scope.

## Other rulings

6. E-W1 (8.7 %, checked), S-W2 = L-7, L-3, L-4, L-6, L-8 to L-10 accepted.
7. S-M1: the real part of the INVERSE of the impedance; correct lesson, key idea and L-42.
8. S-U1: the secret of the added resistance is not told before lesson f. S-U4 with the source of the 0.3 to 0.5 nV, otherwise "more than 20 times" goes.
9. Chapter 20 (E-U1): one sentence that the two crossings describe two arrangements. Chapter 20 is being revised at the same time and will count the capacitors with your Q of 1000: if you change `coil.py`'s loss model, report it.
10. E-U3 with L-45: 3600 with equal β, about 4000 with the field; one wording.
11. «نما» for the exponent (L-12, L-13); no «سود» for a ratio (L-15); «حلقه سیمی» and «حلقه لوله‌ای» announced (L-26); unloaded state never «روی میز» (L-16).
12. Loaded and unloaded Q: «ضریب کیفیت با بار» and «ضریب کیفیت بی‌بار», with one sentence that the «بار» of a coil is the body or phantom beside it (L, glossary). The glossary is already changed by the coordinator, also impedance matching, network analyzer, quadrature coil, surface coil and the new row coupling coefficient.
13. E-U4, U5, H1, H3, H4 accepted (each one or two sentences). S-S1 gives lesson k its reason.
14. Units inside the math, all 42 places (L, print faults 1); L-35; citations; stretched lines. No notes on how a source was read.

## Limits

At most 40 pages. No new lesson. Not to do: balun, detuning, birdcage (33), preamplifier decoupling, arrays (34), SAR (37).

## Log of round two (writer, 2026-12-24)

| Item | Done | Remark |
|---|---|---|
| 1 radius | yes | New part "when the loop has a gap" and @tbl-ch32-gap (3 rows, 5 radii, own program); condition in lesson, key idea, self-test 1, summary table, exercise 9. Real loop with twice the resistance: 2.5 and 2.0 cm |
| 2 reception, image | yes | Two-loop argument with new figure `ch32-twoway` before the phasor steps; table of angles 97, 90, 58 degrees and signal 1.58, 2.48, 2.26; scene states 90 degrees on the axis; the same circuit returns in lesson l |
| 3 turns, answer | yes | R_c ∝ N without fixed copper; reason for several turns; 1.97 "at most, one turn of tube", 1.75 with 1.5 times copper resistance; 8 % at 2 cm; rule of four points. 0.3 T: R_c 0.03, R_b 0.16 ohm, best radius 2.8 cm, one segment, up to six turns |
| 4 basis of the model | yes | Share of the capacitor with Q 1000 (39 % with Q 2000); 1.72 to 1.94 and 1.01 to 1.02; Kumar at 1 T and 3 T, real resistance 1.4 to 2 times |
| 5 people, machine | yes | Opening and lesson e: 3 T scanner of a hospital; scope: what Hadi and Nilufar see are numbers of the model |
| 6, 7 | yes | 8.7 % with its formula; inverse of the impedance in lesson, key idea and figure text |
| 8 secret, 15 pV | yes, differs | Lesson c no longer explains the resistance. Preamplifier noise: 0.3 nV computed from the 0.5 dB of the review, "20 times" instead of 0.3 to 0.5 nV and "more than 20". Lesson b still uses the totals 13.8 mohm and 13.2 ohm, without the cause |
| 9 Ch 20 | yes | One passage in lesson h. The loss model of `coil.py` is unchanged (capacitor Q 1000) |
| 10 to 12 | yes | 3600 "with β constant", about 4000 with the field; نما, no سود for a ratio, loop names, با بار |
| 13 | yes | Shield also lowers β, Hoult, cable, water without salt, ultimate intrinsic SNR, 1.8 kV; reason for lesson k |
| 14 print | yes | Units inside the math; slashes; citation and stretched lines; notes on reading removed |
| S-M3 | yes, limited | The abstract of Shen says only that the number of turns changes the resistance; whether the wire was the same is unknown, so the √N rule is not attributed to that experiment |
| E, 20 mm | yes | Not in the ISMRM page 4728; found in the text stored under PMC2869245. That record belongs to the journal article, but the stored text has the form of a conference abstract; the data table names it so |
| E-M5 | yes, differs | Factor 2 gives 1.58 with my program (E: 1.59); not printed |
| S-U14 | yes | 124.3 MHz as proposed (127.7/√1.055); with the unrounded 127.73 MHz the program gives 124.35 |
| Page limit | yes | 40 pages; figures printed smaller, code of the loop resistance taken out of the closing (the match code stays) |
| Program | yes | `limits`, `flip_image`, `curves` (the two hand-made CSV files now come from `coil.py`); 3 new tests, 15 in all; `expected/h_limits.txt` |
