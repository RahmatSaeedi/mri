# Chapter 27: rulings of the coordinator (2026-12-24)

Sources: `ch27-review-student.md` (S), `ch27-review-expert.md` (E), `ch27-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **What decides, and how sure it is (E-W1, E-M1, E-M3 to M5, S-M1, S-M4, S-M5, S-U6, L-2, L-17 to L-22).** Table 27.8 is calculated again with your own program: every noise row with beta chosen by held-out points as lesson e teaches; the drift row with the reading order named, and beside it "first point read again, straight line subtracted"; a new row "one main cube reversed" (E-H3); and at the top the row "no error at all" (about 580). From it follows the message: at the planned values neither error decides, most of the 660 comes from the available pieces and the high orders; which error does most harm **if it grows** is the second question, answered by the table. One small table of final results (S-U6) replaces the numbers scattered over three pages. Shares are counts («۱۷ از ۲۰»). «مطمئن» goes everywhere; about 6500 to 7000 is a result of this simulation, and one reversed cube breaks it. Built magnets: both published cases of Galve and of Wenzel, the worse one too; summary and key idea say "in simulation, not yet tested on a built magnet".
2. **Iron at 3 T (E-W2, E-M9, E-M6, E-M7, E-U6, L-9, L-15, L-28).** The lesson asks about displaced coils, so it answers with displaced coils: calculate the fields from the coils of chapter 22 with your own program and print E's kind of table (one end coil 0.5, 1, 2 mm; all coils 0.2 mm; pockets of 100, 200, 300 g). The random fields stay at most as one sentence. Superconducting shim coils come in with E's text: about five sentences.
3. **The magnet does not exist yet, and safety (L-1, L-13, L-14, L-16, E-U2, E-H4).** L's sentences for the opening and the lessons. Both warning boxes forbid; each stays in one piece on its page. Forces with neighbour and stack of three. Small magnets and children: one sentence with the source of chapter 26.

## Decisions

- **Title** «شیم‌بندی: اندازه‌گیری، اصلاح و پایش میدان». Glossary changed after L; new row «سینی شیم». Hall probe: definition of the glossary stays unless you confirm L's sentence from a source.
- **10,700 ppm (S-W1):** nobody but S recalculated it. Calculate it with enough points on the sphere, for the position you name, and say which axis; S gets about 14,000 on the axis of the moment. The published value of 200 for the outside tray stays if your check agrees.
- **Exercise 27.5 (S-W2):** right; the question must say "in ppm of the field", answer about 66.
- **Hadi's proposal (S-M2, L-7):** say why the test map is worse than the plan's, what is really lost, and that the result is still better than the unshimmed magnet.
- **Hall instrument (E-M2):** E's text; 1000 ppm is the reading step of one instrument. Treat it in the simulation as you like, but say how.
- **Kulikov's four numbers (S-M3, L-26):** name volume and state from the source, or leave 2881 and 2213 out. Thermometer, not probe (E-U5).
- **Field map** defined at first use (S-U1, L-32); **order** gets S's sentence and one more pattern (S-U2); derivations linked (S-U3); example 27.1 pointed to from lesson b (S-U4).
- **Probe noise and time (E-U3), direction of shim cubes (E-U1), loops (E-M8):** accepted.
- **S-U7** (why Z3 is left out): only if a source or E's reading supports the reason; otherwise say that the table does not give it.
- **S-H4** (product paragraph): shorten to two sentences without names, or move it to the frontier part.
- **Handover (E-H1):** mean field after shimming, both RMS values, the three gradients, outer diameter with trays (at least 0.54 m), `field_map_shimmed.csv` "B0 only".
- **`outline/story.md`** is already corrected.

## Refused

- L's row 57 only as "suppose": the axis is changed to z if that is less work.
- E-H5: one sentence at most.
- No new market survey.

## Frame

At most 41 pages with references. Order: programs and numbers, then figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 27`, view every page, write the log below.

# Log of round two (writer, 2026-12-24)

Result: `accept.py 27` all steps exit 0, 11 tests, 41 pages with references, 0 lost glyphs, 0 overflows. Every page viewed.

## Done

- **Item 1.** Every row of the table of single errors runs 40 magnets; beta by held-out points in the rows with other noise or point numbers. New rows: no error, reading step, first point read again, one reversed main cube. Shares are counts. Table of final results added; opening, key idea and summary say "in simulation". Both cases of Galve and the sphere of Wenzel are in.
- **Item 2.** Iron: fields of displaced coils of chapter 22, pockets of 100, 200, 300 g, and a column without order 1. Superconducting shim coils in the text, conditional on a closed superconducting circuit (US 6181137 does not name the persistent mode).
- **Item 3.** Wording of L; both warning boxes forbid and each stands on one page; forces with neighbour and stack of three; swallowed magnets.
- **Decisions.** Title, exercise 27.5, Hadi's proposal, Hall instrument, field map, order, derivations, handover: done. Kulikov's 2881 and 2213 left out (state of the magnet not given). Z3: the source gives no reason, and the text says so; Z4 added. Product paragraph shortened.
- **Shortened from 44 to 41 pages.** Figure `cost` removed (its numbers stay in the text and in the program output), code listing replaced by function names, four rows of the data table removed, figures smaller, some displayed arithmetic moved into the text.

## Numbers, old to new

| Quantity | Old | New |
|---|---|---|
| no error at all | 580 (reviewer) | 560, 40/40 |
| noise 1000 ppm, beta 30 | 2240, 5 % | 2320, 1/40 |
| noise 1000 ppm, beta held out | 1460, 69 % (E) | 1620, 20/40 |
| the same, 1000 points | - | 1040, 37/40 |
| Hall reading step 1000 ppm | - | 1090, 35/40 |
| drift 1 K uncorrected | 1510 | 1470, 38/40; first point again and line: 630, 40/40 |
| one main cube reversed | - | 800, 35/40, worst 4900 |
| loose main cubes (18,000 ppm) | 940, 20 magnets | 1000, 40/40 |
| errors doubled (start 6700) | 95 % (E) | 1120, 39/40 |
| 6 mm cube inside the bore | 10,700 | 14,000 at 14 cm (11,600 at 14.3 cm) |
| exercise 27.5 | 11 | 66 |
| 10 g of iron at the centre | -0.91 ppm, radius 0.43 m | -1.0 ppm, radius 0.415 m |

Iron, one end coil moved, peak to peak in ppm:

| Shift | before | 0.43 m: 100 / 200 / 300 g | 0.415 m: 100 / 200 / 300 g |
|---|---|---|---|
| 0.5 mm | 408 | 10 / 9 / 9 | 8 / 8 / 7 |
| 1 mm | 809 | 34 / 9 / 9 | 18 / 8 / 7 |
| 2 mm | 1612 | 630 / 63 / 9 | 530 / 27 / 8 |

Radius 0.415 m: copper of chapter 29 ends at 0.402 m and begins again at 0.4295 m, about 23 mm free after insulation. 300 g in a pocket of 70 x 90 mm is a pack of 6 mm. It fits.

Published handover values are unchanged; new names: `bench_shimmed_mean_field`, `bench_shimmed_rms_surface`, `bench_shimmed_rms_inside`, `bench_shimmed_gradient_x/y/z`, `bench_outer_diameter_with_trays`.

## Open

- Slope of the moment of iron: -95 per million per K from the T^3/2 law stays in the handover; the usual function up to the Curie point gives about 115. Its constants were from memory, not from an opened source.
- Self-test boxes and lists may break across pages; only the warning boxes were kept whole.

## Proposals (shared files not touched)

- Reference for US 6181137, now plain text.
- Glossary: widen «ماتریس حساسیت»; the Hall probe sentence of L was not confirmed from a source.
- Chapter 26: 18,000 ppm of loose cubes can be shimmed only in simulation, and only if all cubes turn regularly.
- Chapter 23: 1600 ppm (2 mm) exceeds the trays only for pockets of 100 g; 300 g reach 8 ppm.
