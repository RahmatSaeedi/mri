# Chapter 16: rulings on the three reviews (24 Dec 2026)

S = student, E = expert, L = language. The coordinator checked W1 in chapter 12 (T2 white: 100 / 80 / 70) and W3 in chapter 20.
Everything not named here is accepted as the reviewer wrote it.

## Three biggest items

1. **Correct inputs, then recalculate everything (E-W1, W2, W3).** White matter T2 = 70 ms at 3 T, 80 at 1.5 T (chapter 12).
   Image «ب» becomes 800/23. Every number, table, figure, example, exercise, summary and test in the table of E-W1 follows the program, not the review.
   New statement at 3 T: FLAIR alone shows all four pairs; MPRAGE is needed for the border of white and grey with 1 mm3 voxels. Bench: kappa 0.58 as thermal limit
   with its reason, readout 10 mT/m, voxel 2.5 x 2.5 x 7.5 mm; calculate the margin yourself.
2. **What the results mean (E-M1, M2, M3, M5, M6, M11).** On the bench the same sequence without inversion also passes the four pairs, though barely: say what the inversion
   really buys. "How firm is this answer" gets the short sensitivity table of M2 (at most 6 rows: kappa, T2 white, T2 lesion, T1 white, criterion), including the cases that fail.
   Coverage of the slices, imperfect inversion and the uncertain fat cell are stated beside the result.
3. **The method of choice (S-U1), data early (S-U4), names and time (S-U3).** Four steps for a new pair at the end of the core and one exercise with a new pair;
   3 T values with a water column in lesson 16.2; one timing figure (spin echo, inversion, MPRAGE, echo train: pulses, TI, TE, TR, readout) and one table of names that also
   ties SE, GRE, IR, bSSFP and one sentence on makers' names (FISP, GRASS, FFE, PSIF).

## Decisions where reviewers differ or a choice was open

- q: L-R1 text (ratio of magnitudes). «زمان عبور از صفر» everywhere (L-M1). «مدت قطار اکو» for the duration (L-M9).
- Key idea on fat: E-M4 text, with L-M15 "uniform inversion"; one version.
- Drugs: E-M7 (contents, label opened) in the form of L-M20 (what the label says, no instructions of the book). E-W4 replaces L-M19:
  administrations, 0.07 % overall, 0.5 % stage 5 without dialysis; «گروه دو» instead of «کم‌خطر». E-M8 and L-M21 together: the label itself says it is not known.
  Barrier: E-M9 / L-M18 (one version). Relaxivity in blood 3.47: one sentence. "Bright shows where the agent is, not which disease."
- S-M2 (43 per cent, table 16.4): find the cause in the program; caption names the train of 120 degree pulses if it is included.
- S-U2 (growing phase): paste, but calculate the phases for paths of 1, 2, 3 periods and state them correctly for the definition of phi0 used in the chapter.
- TRAPS: one clause, with the shortened effective TE (E-wish 3). E-wish 2: one clause. E-wish 4: two causes.
- L-U1/U2: accepted («ماده سفید», «ماده خاکستری» in captions, key ideas, questions, summary). «اختلاف» for difference of values (L-U3).
- E-U1: protocol table with the missing settings, enough to repeat the calculation; it may stand in the supplementary part.
- E-U5: use the inversion pulse of chapter 14 by name.
- Iron-oxide agents: not here; carried to chapter 74.
- Percent signs in table cells: unit to the header (L-print 1). All print faults accepted.

## Refused

- Nothing is refused completely. S-S3 (figure for water excitation) only if a page is free.

## Frame

- At most 42 pages. Cut first: repeated numbers in the text that stand in a table, lesson l (drug regulation) to what a reader of images needs, TRAPS.
- `handover.json`: add the names in the last part of E ("What later chapters need by name"), and `clinic_snr_unit` with its place (cortex).
- Chapters 17 and 18 are being written with your values: keep existing names; list in the log every published value that changed.
- Glossary already corrected by the coordinator: inversion null, lesion, dummy pulses, contrast weighting, MPRAGE, FLAIR, STIR, gadolinium, relaxivity.

## Log of round two (writer, 24 Dec 2026)

**Result:** `accept.py 16` exits 0 in every check; 42 pages, 0 overflow, 16 tests. All page images were looked at.

**1. Inputs.** White T2 70 ms (3 T), 80 ms (1.5 T); image «ب» 800/23; kappa 0.58; readout 10 mT/m (0.94 ms per line); voxel 2.5 x 2.5 x 7.5 mm.
Every table, figure, example, exercise and test follows the program. The program agrees with the expected values of E-W1 except two last digits:
point width with 32 echoes 2.83 and the cavity in FLAIR 0.12 of white matter (review: 2.84; old print 0.11).
Bench, kappa 0.58: white-grey 5.7, lesion-white 11, lesion-CSF 17, lesion-fat 31, lesion-grey 5.5; without inversion 6.9, 5.6, 33, 8.3, 1.3.
At the edges of the field (inversion 0.78) white-grey is 4.3 and with kappa 0.50 it is 4.9: both fail and the text says so. Points at the edge move up to 4 mm; also said.

**2. Meaning.** FLAIR shows all four pairs, MPRAGE serves the 1 mm3 condition; table with and without inversion; sensitivity table of six rows, four of them with a failing cell besides
the criterion row; coverage of 10 cm, imperfect inversion and the uncertain fat cell are stated.

**3. Method.** Four steps at the end of the core, exercise 16.11 with the new pair (TE 59, TI 416, TR 730 once and about 360 per root time, 16.3 degrees; the student's estimate of TR was 340).
Tissue table in 16.2, timing figure `ch16-timing` in 16.4, table of names in 16.11, makers' names in 16.7.

**S-M2.** Two causes. Table 16.5 does contain the train of 120 degree pulses; the caption says so. The 43 per cent belongs to the single echo of image «الف»: Eq. 16.1 gives 43 with T2 = 70, and the text cites the equation. With the train it is 48.
**S-U2.** Relative to the receiver a path of p periods out and back has the phase -phi0 p^2: 243, 252, 27 degrees for 117 and 240, 240, 0 for 120.
**E-U5.** B1rms of FLAIR 1.40 uT with the SLR inversion of chapter 14 (energy taken from its program).

**Cut for the page limit:** two code listings, the sentence on the EMA decision of 2017 (`ema2017gbca` is now cited nowhere), exercise 16.10 (concentration of gadobutrol), three rows of the data table, the table of tube signals (now a sentence);
answers of the self-tests run on in one paragraph per lesson; several figures are printed smaller. The settings table stands in 16.19. S-S3 was not drawn.

**Published values that changed (`handover.json`)**

| name | old | new |
|---|---|---|
| clinic_flair_signal_white | 0.18111 | 0.15598 |
| clinic_t2_signal_white | 0.20243 | 0.17433 |
| bench_snr_unit | 0.7 | 0.58 |

No name was removed. New: `clinic_mprage_` first_pulse, readout, voxel, field_of_view; `clinic_flair_` and `clinic_t2_` slices, shots, train_time, readout, voxel, lines; `clinic_gre_` slices, readout, voxel, lines;
`bench_stir_` readout, gradient, voxel, lines; `clinic_inversion_quality`; `rf_spoil_increment`. Not a published value but changed: bench voxel 20 to 46.9 mm3, reading 3.2 to 0.94 ms.

**For other chapters.** 17: two-angle T1, MP2RAGE, DESS/FISP/PSIF, deviation of 117 degrees (3 to 6 % at 20 degrees). 45: fat shift, line time, blur, banding are not in `handover.json`. 74: iron-oxide agents.

**Not checked.** No source was opened in this round: the drug label, Weinreb, O'Reilly, Preibisch, TRAPS, Henkelman, relaxivity in blood and the liver-fat model follow the expert's reading. From memory: makers' names, regions without a barrier.
Triantafyllou was not read again. The web edition was not looked at. Page 34 ends with the line that introduces the list on page 35.
