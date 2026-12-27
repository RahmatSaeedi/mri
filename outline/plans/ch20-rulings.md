# Chapter 20: rulings of the coordinator for round two (2026-12-24)

S = `ch20-review-student.md`, E = `ch20-review-expert.md`, L = `ch20-review-language.md` (row numbers). Every finding not named here is accepted as
its reviewer wrote it. Paste-ready texts are proposals: the chapter must read as one voice and must not become denser.

## Biggest changes

1. **Hazard zone above and below (S-M1, E-W2, L-1, L-26, L-45).** The storey is 2.9 m high everywhere (A-404 is right, the FIGURE is wrong: redraw).
   Coordinator's numbers, isocentre 1.0 m above the floor, slab 0.3 m, line at 2.56 m: below, the zone ends 4.2 − 2.56 = 1.64 m above the lower floor (head
   and upper chest of a standing adult are inside; with a lower ceiling still more); above, the ceiling is 1.9 m and the next floor 2.2 m above the centre, so the
   zone reaches 0.36 m above the UPPER floor. Print both, state the height in the text and in the data table, and conclude: both floors need a controlled part, or another
   place or more shielding is chosen. No sentence says that a passer-by is safe. The corridor: a strip at the wall, not "the corridor". Table of the three
   numbers in the figure or beside it. Test the numbers.
2. **The paper experiment is explained (S-U1, U2, U3, L-31, E-M5, M6, H2, H3).** What is fixed, what the program chooses, why each line of the sheet is a linear inequality, that conductor
   is minimised and energy then calculated. Then why the deviation costs so little (S-U2: 0.8 % of diameter; check it with the program), why costs do not add, why there is no solution (E-M5: bore, length and sphere alone are enough;
   the condition 95 A/mm² is named in the text, in the closing answer and in the key idea). E-M6 replaces the false sentence «افزایش واقعی از این کمتر نیست» (S-M5, L-2 agree): peak fields 5.1, 5.6, 5.7, 6.3 T from your own calculation.
   One or two sentences on sturdiness from E-H2, recomputed by your program, one sentence from E-H3. No large table of cases.
3. **The sheet is complete and is the sum of the lessons (S-M6, S-W1, E-W3, E-H1, L-5, L-6, L-55).** Rows for the 0.9 mT line, deviation over 40 cm for fat suppression, shim for each patient, continuous
   frequency correction. Lift, bench: «حداقل ۵» with the reason: the rule gives 3.2 m, but nothing was measured nearer than 5 m. Both bench rows name the 10 mT/m gradient. After it the short table of E-H1, «آنچه سازنده هم باید اعلام کند»
   (three columns), and S-S4 as a list of at most six lines. The scene with Hadi's numbers comes after bore and length have values.
4. **Dear and cheap (S-M2, L-24, L-43, L-57).** The rule of the chapter becomes: the three lines that cost most energy cannot be repaired later, so they are chosen from need and not from caution; the sphere cannot be repaired either but costs little, so a margin
   belongs there first. «گران/ارزان» may stay ONCE defined as energy (the scene speaks so); afterwards say energy.
5. **Drift (E-W1, S-M4, L-35).** E opened the source: use E's text, and draw the measurement as a mean over 30 min, not a point.
6. **Factor 2 (S-M3, L-3, L-4).** In key idea, definition and self-test. RMS: S-M7 with one short example.

## Other rulings

7. Price of the strong readout gradient (E-W5, E-M1): accepted; the time statement at lesson b with its condition, the price at lesson d. 1600 ppm and 0.33 K carry the gradient.
8. Lift (E-M2, E-M3, E-U3): accepted, shortened: worst case, no extra circuit, the 6 m document gives 18 m, measure on site. The room of 18 m stays.
9. SNR model (E-M7): accepted. Count the capacitors with Q 1000 in your own program with the same formulas as `companion/ch32/coil.py` (do not import it; do not edit it). Chapter 32 is under review: if its model changes, the coordinator tells you.
10. E-W4, M4, M8, U1, U2 (with 10.5 T; open its source first, otherwise leave the row out and keep "not complete"), U4, U5 accepted. E-H4 (b) one clause; the others are carried by the coordinator.
11. Signal loss (S-U4, S-S1): idea first, equation with its step, two cases in a table of two rows. L-13 with it. S-U5, U6, U7, U8, U9 accepted.
12. «سخت‌گیرانه‌تر» gets its direction at the opening (L-19). «سطر» for a line of the sheet, «خط» for the line of equal field (defined, L-27).
13. ppm is «قسمت در میلیون» as in the finished chapters. «الزامات» stays in the title; say once that each line is «یک خواسته». The glossary rows are already changed by the coordinator: part per million, RMS, mid-plane (20), contour line of the field, specific absorption rate (37 defines; here one explaining clause without bold).
    «کره یکنواختی» in bold with «homogeneity volume» (L-20).
14. L-60 accepted: no notes on how a source was read. The elevator reference gets the address E names: report it, the coordinator changes `refs.bib`.
15. Figures: every figure is named in the text before it stands; figure 20.4 does not show the 10 ppm before it is derived; table 20.6 does not stand directly under its guess (S-S2). Print faults of L.

## Limits

At most 38 pages. Space comes from sentences that carry three numbers where one is needed. No new lesson. Not to do: ramp, quench, helium (24, 25), construction of joints (23), interference circuits beyond two sentences.

## Log of round two (writer, 2026-12-24)

| Item | Done | Remark |
|---|---|---|
| 1 hazard zone | yes | Figure redrawn with storeys of 2.9 m; 1.64 m, 0.36 m and 0.46 m (corridor strip) stand in the figure, so no separate table. Tests: arithmetic and the field at both heights. Text says "head of everybody taller than 1.64 m", not "upper chest": the chest is lower than 1.64 m; the 0.5 mT line at 1.5 m is given beside it |
| 2 paper experiment | yes | Own values: peak field 5.1, 5.6, 5.8 (bore; expert 5.7), 6.3 T; 76 A/mm2 gives 48, 40, 26 %; 0.8 % of diameter costs 0.6 %; bore + length + sphere has no solution; none at 120 and 140 A/mm2, 55.2 MJ at 150. Sturdiness: 5 other basic designs, 22 to 48 % against below 9 %. "Least energy" case not recomputed, therefore not printed |
| 3 sheet | yes | New rows; the two rows of the 0.5 mT line joined; table for the maker; list of six questions; Hadi's scene after bore and length. 1.6 m now rests on the total length of commercial 3 T magnets (Cosmus, table I) |
| 4 dear and cheap | yes | «گران» defined once in the lesson |
| 5 drift | yes | Mark over 0 to 30 min |
| 6 factor 2, RMS | yes | Key idea, definition, summary table |
| 7 readout gradient | yes | Price in lesson d: 8 times the time |
| 8 lift | yes | 173 uT at 6 m and 6 uT at 15 m from own program |
| 9 SNR with capacitors | yes | One paragraph: 0.24 T, 175. Text and table keep the wire-only model (154, 90). Free-space radiation of `ch32/coil.py` left out (loop inside the RF screen); with it the coil has 4.7 ohm at 3 T and the ratio is 158. Test compares both programs |
| 10 E-W4, M4, M8, U1, U2, U4, U5, H4b | yes | Page of the 10.5 T magnet opened: 880 mm, first human studies 2017. 20 t of iron for 1.5 T checked in the source |
| 11 signal loss, S-U5 to U9 | yes | U6: reason given in the text (value inside is the mean of the values around), because Ch 22 does not show it |
| 12, 13 words | yes | |
| 14 L-60, address | yes | `refs.bib` already has the new address |
| 15 figures, print faults | yes | Seven figures made lower to save space |
| Language rows 1 to 60 | yes | Row 7 follows ruling 3 (5 m); row 2 follows ruling 2 |
| Limit | 38 pages | |

Not checked: stress in the price-study magnets; the text of IEC 60601-2-33 itself.
