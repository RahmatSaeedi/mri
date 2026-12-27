# Chapter 26: rulings on the three reviews (24 Dec 2026)

S = student, E = expert, L = language (row number). Everything not named here is accepted as written by the reviewer.

## Three biggest items

1. **Transverse recoil permeability and the answer (E-W1, M1, M2, M3, M5).** Use 1.05 along and 1.15 across (range 1.12 to 1.17) in the program. Design step: each pocket is turned back by the calculated tilt
   (up to about 0.6 degree); publish the angles. New run of everything: design value, table of errors (add the ring off centre), sorting example, harmonics, map, handover, tests.
   Verify with your OWN reasoning before you adopt it: reproduce the tilt of one cube by hand from H across and the susceptibility across, and print that small calculation, for it is the lesson.
   The answer gives the median with corrected pockets, without them, and the shift by the assumptions; scatter and uncertainty are two things.
   In the story this is a second surprise that the simple check (1.02 to 1.08 in both directions) could not see: keep it as such.
   Sources: arXiv 1103.1573 (1.17 across), 2103.13691 (spread of commercial cubes), 2509.11762 (own statements of Zanovello, E-W4). Katter 2005 only as far as its abstract is opened.
2. **Safety (E-W2, W3, M6; L12 to L20).** Not all rings repel: two are pulled in over the last millimetres. Largest force between two parts 615 N (recalculate after the new run). Limit 80 C. Air transport.
   List of hazards, not a procedure: it says that it is not sufficient. L16: persons with metal implants or splinters ask before entering: accepted, as a rule of caution.
   The list stays together on the page (S-H1).
3. **The pattern of the systematic turn, and three missing explanations (S-W1, U1, U2, U3, U4; L1, L9, L27).** «چرخش منظم»: sign sin 2phi, every cube loses, a ring figure with arrows; root N against N;
   why exactly twice (S-U1 text; angle language of L1); field of one ring with the number 3.5 mT; one figure with the demagnetization curves, knee, operating line.

## Decisions where reviewers differ or a choice was open

- Answers to "is 2800 optimistic": L32 with E-M3: yes, against built magnets; every published one is worse.
- Shims: E-M4: they can stand outside the magnet; the bore budget of E-U2 goes into the chapter in one short table or paragraph (radial budget: gradient coil without active shield, RF shield, RF coil, 20 cm sphere).
- Order 7 in the table: L5. «نفوذپذیری بازگشتی» everywhere (glossary changed).
- «پسماند» stays, with the sentence of L37. Title: «آهنربای دائمی، آرایه هالباخ و آهنرباهای میدان‌پایین» (`outline/chapters.yml` changed).
- Low field (L21 to L26): accepted; Yuen: all 50 patients had a stroke, 5 not seen.
- Product row MGNTQv0 (E-H1): add it if you open the summary yourself. H2 (yoked 0.2 to 0.4 T): only with a source.
- S-U9 / table of orders: stays, shorter, with "peak-to-peak values of orders do not add".

## Refused

- L41: the sentence of Zohreh may stay speech («شش برابر بهتر از مقدار لازم»), without «خواسته‌ایم».

## Frame

- At most 44 pages (three more than now, for the new step and two figures). Cut first: comparison of the other magnets, second table of spheres, numbers that stand both in text and table.
- Handover: keep the names; add E-H4 (ring table by name, least corner radius, recoil along and across, pocket angles, largest force between two parts, tolerance of the centre field 48.9 to 51.1 mT). `field_map.csv` keeps its columns
  (design_mT, example_mT) with the new values; add `example_uncorrected_mT` for a magnet without corrected pockets.
- `magnet.py` within about one minute (cache or fewer samples with the statistical error stated).
- Chapters 27 and 29 are being written with your values: write the new handover FIRST, then the text.

## Log of round two (writer, 24 Dec 2026)

**Own check of ruling 1.** (a) A cube in a transverse field H turns its moment by about H over the anisotropy field; with 1.35 T and about 8 T (from memory) this gives a susceptibility near 0.17: the published size.
(b) By hand for the cube with the largest tilt (ring 110 mm, outer layer): mu0 H across 0.147 T, (0.15 - 0.05) x 0.147 / 1.35 = 0.0109 rad = 0.63 degree; the program gives 0.63. One neighbour at 19 mm alone gives 54 mT, so 0.147 T is plausible.
(c) New run: 269 ppm (1.05 everywhere), 4402 (1.12 across), 6136 (1.15), 7324 (1.17), as the expert found. Tilt, torque and sin 2phi have one sign in all 3126 cubes. Only the excess 0.10 is turned back, because equal softness in all directions leaves the shape of the field unchanged.

| Published value | Round one | Round two |
|---|---|---|
| field at the centre | 50.00 mT | 49.98 mT; 48.9 to 51.1 mT for Br 1.32 to 1.38 T |
| design, 20 cm sphere | 270 ppm | 287 ppm (pockets turned back); 6140 without |
| built, median (5 to 95 %) | 2790 (2180 to 3650) | 3290 (2470 to 4210) |
| built, pockets not turned back | - | 8970 |
| built, material 1.12 / 1.17 across | - | 2530 / 4320 |
| loose pockets | 17 900 | 18 300 |
| example magnet; without corrected pockets | 2790; - | 3310; 8897 |
| example, orders 1 / 2 / 3 / 4 | 1260 / 1820 / 596 / 491 | 941 / 2170 / 572 / 786; 1415 left without orders 1 and 2 |
| warmest | 110 C | 80 C |
| largest force between two parts | - (halves 503 N) | 614 N; halves 503 N; attracting pair 91 N; last ring 2 mm off centre 82 N |
| recoil | 1.05 | 1.05 along, 1.15 across |

The built value is higher than the expert's 2820, because the sum now also holds the ring off centre (0.2 mm, two directions) and the angle error in two directions.
Unchanged: mass, bore, length, ring radii, stray field, end-ring force, cube forces, temperature coefficient, time constant.

**Ruling 1.** Done: lesson f (check that cannot see it, hand calculation, pockets), i (answer, table of other assumptions), summary, sheet, program, 5 new tests (20 pass). New file `companion/ch26/pocket_angles.csv`. `field_map.csv` has the new column.
**Ruling 2.** Done: attraction, pull-in over the last millimetres, sideways instability, worst cut, 80 C from the field inside the worst cube, air transport, children, implants and splinters; the list begins with "not a procedure, not sufficient"; stray figure stands before the list.
**Ruling 3.** Done: «چرخش منظم», ring figure `ch26-pattern`, root N, why exactly twice, equation of one ring with 3.5 mT and an exercise, figure `ch26-demag`.
**Open choices.** Bore budget: one paragraph. MGNTQv0: summary opened (0.048 T, 29 cm, 140 kg, 258 kg), row added. H2 (yoked 0.2 to 0.4 T): left out, no source. H3, H4, M1 to M7, U1 to U3: done. Student and language rows: done as written, except L41 (refused by the ruling).
**Cut for the page limit:** table of spheres, table of segments, comparison with Leiden (now two sentences), bar figure of the errors (its numbers stand in the table).
**Ledger.** Chapter 24 uses A-520 to A-527 too; the rows of this chapter now have A-529 to A-537.
**References added:** bahrdt2011permanent, klein2021influence, cfr49_173_21, multiwave2026mgntqsummary.

**Not checked.** Katter 2005 itself (known only through Bahrdt). Bahrdt gives 1.17 for a coercivity of 18 kOe and 1.12 for 32 kOe; N45H has at least 17 kOe, so 1.17 may be nearer the truth than 1.15 (printed in the data section). The knee in the figure is a model shape.
Temperature coefficient of ordinary SmCo, thicknesses of the bore budget, plastic screw and glue over years: assumptions, named as such. IATA text not read. Forces between rings use dipoles (503 N against 494 N by the field on a plane for one cut).
The advice for persons with metal implants or splinters is a rule of caution, not quoted from a source. `magnet.py` took 80 to 110 s on the loaded machine.

**Last state.** `accept.py 26`: 44 pages, 20 tests, 0 overflow, 0 lost glyphs. Several figures printed smaller for the page limit; the stray figure is fixed in place (`fig-pos="H"`) so that it does not part the warning from the hazard list.
Two notes of `check_terms` stay: it looks for the glossary's full English entries "grade (of a magnet)" and "knee (of the demagnetization curve)"; the text introduces both words in bold with the plain English word.
Programs of chapter 27 import `companion/ch26/magnet.py`; the interface is kept, but they were not run again here.
