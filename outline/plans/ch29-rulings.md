# Chapter 29: rulings of the coordinator (2026-12-24)

Sources: `ch29-review-student.md` (S), `ch29-review-expert.md` (E), `ch29-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **Two reasons that are not true (E-W2, E-M1, S-M3, S-W1, L-29).** (a) The wires are not spread because the Golay coil has a bad field: by your own measure it is as good as the final coil. They are spread because of the concentrated current (energy), the shield and a smaller error; give the energy comparison with your own calculation and say on which bundle width it rests. (b) The limit of 150 kA/m never acts in the chosen design. The story of lesson h becomes: with Maryam's wishes the least possible density is about 460 kA/m, so no limit helps; the wishes must be reduced; after that 115 kA/m, and the limit stays only as a guard. The key ideas, the plan and the answer to the opening question follow.
2. **The nerve result and its safety (E-M2 to M4, S-U1, L-12 to L-19).** The step that leads to 99, 48, 126 stands on the page. The table gets a second body (50 x 30 cm: 1.85, 2.7, 1.5; slew rates 59, 38, 77): recalculate it. The threshold is a mean; the head coil error is 60 to 70 per cent for the asymmetric kind; the comparison with Roemer's measured coil (1.9 instead of 2.2) goes in with one sentence. No «مجاز», no «به سود بیمار», both warnings forbid, and the page says that 1200 A and 2 kV kill.
3. **The bench coil (E-W1, E-M5, L-1).** The limit of 0.1 W goes. E's text: 0.3 K of chapter 20 without frequency update gives 3.6 W; the readout of chapter 16 needs about 1 W; uneven heat is the real limit. Check the 1 W with your program for the sequence of chapter 16 and the numbers of chapters 26 and 27 by name. The Maxwell pair makes a gradient along B0 with half its efficiency off the axis: L is right (I derived it again: the companion field is -G/2 across the axis). Give the true reason for not using it (efficiency or space) with a number; if it turns out to be a good choice for that axis, tell me.

## Decisions

- **Title** «طراحی سیم‌پیچ گرادیان: از میدان خواسته‌شده تا آرایش سیم». Headings after L's table. Glossary is changed and has six new rows; introduce them once, bold, with the English name.
- **Amplifier (E-W3, L-7):** the coil needs about 1200 A and up to 2.2 kV; the amplifier needs a margin of about 10 per cent, or a smaller slew rate on y; chapter 31 decides. No «کافی». Publish `clinical_{x,y,z}_resistance_hot` and the note on y.
- **Handover:** E's list in section 4 completely, by the names proposed; `clinical_*_nonlinearity` from the wires; `clinical_y_stray_cold_shield` after a finer grid (E finds 3.2 mT); `bench_mean_power_limit` 3.6 W with its note.
- **E-M6** (local gradient 0.73 to 0.77 at the edge), **E-M8**, **E-U1 to U3**, **E-H1**, **E-H3**: accepted. **E-H2:** one line.
- **S-U2:** the figure of the final coil's pulse moves to lesson h, or gets S's caption. **S-U3, U4, U5, U7:** the reasons go in, short. **S-U6 with L-41, L-42.** **S-U8, S-U9, S-U10:** accepted.
- **S-H1:** inner layer only in the figure of lesson e. **S-H2:** find the cause of the corner with your program, or leave it out.
- **Derivation 2** may be skipped by the reader: say so at its start.
- **Neighbour chapters** (8, 15, 25, 26): I change them after your numbers are final. Chapter 27 uses trays at 0.415 m now.
- **`check_terms`** is repaired (program code no longer counts as bold).

## Refused

- L-53 to L-56: where the sentence is touched anyway.
- S's sketch of the current loop in the body for y: only if it replaces text.

## Frame

At most 42 pages with references; cut first the comparison of published coils and table 29.9. Order: program and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 29`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

- **Program:** whole-sphere errors, all-angle fine-grid stray, least possible density (linear program), Golay energies by strip width, hot copper, second body, Maxwell pair on the bench, power of the STIR readouts, wire and field files. 14 tests pass.
- **Changed values (old, new):** nonlinearity 0.050/0.060/0.050, now 0.052/0.060/0.057; stray at the cold shield 2.8/3.0/2.4, now 3.0/3.2/2.4 mT; `bench_mean_power_limit` 0.1, now 3.6 W. Old names kept, new keys added.
- **Different from the reviews or rulings:** x stray 3.0 mT (E: 2.8); z slew for the large body 78 (E: 77); Golay strip of 6 cm 1.63 MVA (E: 1.7), 15 cm 1.20 MVA, spread coil 0.96. Maxwell pair for the bench gradient along B0: 69 W against 24 W with the same wire, error 12 against 5 per cent: not a good choice.
- **S-H2:** the corner of the y curve is the change of the place of the maximum from the front of the body to its side; said in the caption.
- **S-U2:** caption, figure not moved.
- **Cut for the 42 pages:** table 29.9 of published coils (two are left in the text, the MAGNUS research version is gone with its reference), the figure of the bench quadrupole field, example "another amplifier", the derivation "difference of the stream function is current", two rows of the shield table, the sentence on stretched pixels in lesson a; seven figures printed smaller.
- **Refused as ruled:** S's sketch of the current loop; L-53 to L-56 only in sentences that were touched.
- **Shield heat for chapter 25 (own route, finite shells; not in the program or the handover):** echo planar readout of chapter 15 5.9/5.8/6.9 W (E: 4.7/4.7/6.8); 45 mT/m at 1 kHz 29/29/34 W (E: 23/23/34).
