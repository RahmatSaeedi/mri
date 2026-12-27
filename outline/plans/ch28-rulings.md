# Chapter 28: rulings of the coordinator (2026-12-24)

Sources: `ch28-review-student.md` (S), `ch28-review-expert.md` (E), `ch28-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The four biggest items

1. **What the plate adds (L-W1).** The deviation rises from 9.3 to 11.7 ppm: 2.4. The plate's own field varies by 2.7 ppm in the sphere. The answer gives both, each with its name, and the opening question, the answer lesson, the key idea and the summary ask and answer the same one. E confirmed all four numbers by three own programs, and that the image decision does not depend on the steel (9.4 to 9.8 ppm once the gradient is removed): print this and the row "half the H" (E-X1) after your own calculation.
2. **What the second route proves (E-W2, L-W7, L-M8, S-H3).** Shared are the coils, the place of the wall and the steel curve. It can show an error in the statement of the problem, not in the shared data. One sentence on verification against validation enters the main route.
3. **The conditions of the plate (E-M3, E-gaps in the corridor).** Four conditions; the fourth is a new field map after a quench or ramp. A gap at the floor and an open door decide the corridor even with the good steel: E's 0.95 and 1.7 mT, if your program gives them.
4. **The studio (S-W2, E-M6 to M8, L-W8).** 51 kPa is above 50: rooms الف and ب both need the pipe checked by the maker, in the table and in the answer. E's estimate rejects ب for the elevator, so ب is chosen only on condition of the measurement; الف is an equally good answer and gets full marks. Add 21.6 kg/s to the data. Strip measured from the inner face of the wall.

## Decisions

- **Names (L-M1, M2):** «ورق فولادی», «شرط تقارن در صفحه میانی», «مدل نیمه» / «مدل کامل»; also in the figures. Title, glossary done.
- **Subtraction (S-M1):** 587.3 and 588.5 beside 2.67 go into the text; the best single improvement of the chapter.
- **Corridor and boundary (E-M4, S-M4, L-M6):** E's version with 1.70, 1.85, 1.86 from the SAME fine lines, if your program confirms it; then nothing is right by accident in the table, and one sentence warns of cancelling errors.
- **Aluminium layer (E-M1, E-M2, E-U2, S-M3, S-U3):** accepted. The layer is a sound choice, not a forced one: expected case, worst case and the way without metal (measure again when warm, small gradient current) stand side by side. Check in chapter 26 whether radiation is in the 8 W/(m² K) before you print it.
- **Square law (E-M5):** 0.4 mm and about 9 million nodes if the last ratio continues; one line on the observed order in the derivations.
- **−25 % (S-M2):** the shield coil. **Steel at 0.1 T (S-U2):** the flux argument; I find it right in order of magnitude, compare it with your field.
- **Bold rule (S-U1):** two lines of reason in the lesson.
- **FEMM (E-W1):** open the download page yourself and cite the release it shows; correct `femm2019` by telling me the fields, not by editing the file.
- **Rounding (L):** one sentence: double precision has about 16 digits, so it is not the cause of 823.
- **Companion (S-W1, S-U7, S-H1):** needs stated in full, two missing results added, exercise 28.11 with 3 mm and the function named, the five-line script printed.
- **E-X2** (sharp corner) and **E-X4** one sentence each. **S-H2, H4:** weak form marked as deeper; 28.6 shorter.
- **Handover:** E's four new keys and the plate's 2.7 and 2.4 under two names. Do not rename a key that is read.
- **Closed chapters:** I have changed 22 (cause of the 600 ppm), 29 (uneven heat) and 24 (250 mm pipe) myself. The labels `sec-ch28-c-axis` and `sec-ch28-h-heat` must stay.

## Refused

- E's coercive field "from memory": the condition on hysteresis stands without a number, or with an opened source.
- L's "three rooms" sentence only in the form of item 4.

## Frame

At most 42 pages with references. Order: program and handover, figures, then text. At most 8 processes, programs about a minute. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 28`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

- **Program:** new outputs: current of each coil on the even mesh (+15, −23, −6, +30 %), centroid radius (9.4 % and 1.1 % in the two cells next to the axis), observed order (1.35; 0.39 mm, 9 million nodes), corridor against boundary with the same lines (1.697, 1.849, 1.859, 1.863; loops 1.857 mT), steel with half the H, wall at 4.7 m (0.209 ppm), plate ending 0.2 m above the floor (0.951 mT), open door 1.0 × 2.1 m (1.76 mT), direct heat calculation with the temperature of every cube. Two new tests, 15 in all.
- **New handover keys:** `clinical_wall_plate_added_deviation_ppm` (2.36), `clinical_wall_plate_gradient` (17.6 µT/m), `clinical_wall_plate_force` (8.8 N), `bench_top_bottom_ppm` (1074), `bench_top_bottom_ppm_after_linear` (324). No key renamed; the note of `clinical_wall_plate_ppm` now says "its own field".
- **Answer:** 2.4 ppm added to the deviation, 2.7 ppm the plate's own field; the same in question, answer, summary and scope. Four conditions in lesson, studio and summary.
- **Text:** all rows of the three reviews carried out, except: E's "9.4 to 9.8" is printed as 9.4 to 9.6 (own values 9.42 to 9.57); L's fourth condition (40 cm sphere) stands as a sentence beside E's four; S's half-H caption "less than 3 ppm" became "less than 4", because the new row shows 3.5; exercise 28.11 now with 3 mm (2.67 → 2.09 ppm).
- **Not reproduced:** corridor with half the H: 0.77 mT here, 0.69 at E. The largest value sits at the lower side corner of the plate. For 20 mm my maximum is at the floor (0.775), E's at the upper edge (0.76).
- **Radiation in 8 W/(m² K):** chapter 26 does not say so, only 8 × 1.5 m² = 12 W/K in its program; the word is not printed.
- **FEMM:** download page opened: version 4.2, stable files dated 22Oct2023. The table prints it; `femm2019` in the references still has 21Apr2019 and must be corrected by the coordinator.
- **Length:** figures made smaller to stay within 42 pages.
- Cut for length: one hint in 28.19 (own coil list), the general remark on commercial software, two half-sentences in 28.6 and 28.11.
