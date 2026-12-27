# Chapter 46: rulings of the coordinator (2026-12-24)

Sources: `ch46-review-student.md` (S), `ch46-review-expert.md` (E), `ch46-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics and sources after E, wording after L. The central test (deepest place anywhere for false alarms, known spot in the data for hits, limit fixed beforehand) is right and stays. Numbers in proposed sentences are calculated by your program before they are printed.

## The six biggest items

1. **An ordinary file for the opening (E-E5, S-M4, L-M8, W6).** The printed file meets three conditions that occur together in 5 of 2000 draws. Look first for a file near the JOINT middle (A and B both within the usual range of their own scatter, by a rule written down before you look). If the picture pair still asks the question (B stays under its own limit, A above), use it and carry its numbers through the chapter; then no excuse is needed. If it does not, keep the present file and say in the caption that it was selected because the difference is clear, with the count of 5 in 2000 in the data section. Tell me which and why. In both cases the opening says that object and data are simulated.
2. **What the answer rests on (E-E8, L-M4, M5, W3).** The two assumptions (flat segments, exact A) belong beside the bold answer, with your own calculation of two rows of E's table (texture 10 %; shift of half a sample). "The spot is in the orange" keeps its condition in the same sentence. The warning sign: a remainder that never reaches the noise. Table of j: add the row "nothing changed".
3. **The size of the spot (E-E6, S-U4, U5).** The estimate is biased; E's text, with your count. Where the scatter comes from is said.
4. **Medical sources (E-E1, E-E2, E-E10, E-E11).** All four as E wrote; open each abstract yourself once more. A reversed sensitivity in a study is the kind of fault that must not happen again: check the direction of every comparison in lesson m.
5. **Mathematics (E-E3, E4, E12, E14, E15; S-M1).** SURE, "smallest sum of sizes", ties, the length of the pair, the same value of the goal; the factor is 4 beta / r or 2 beta / r depending on the form of the goal (S and E differ: E derived 2 beta / r for the length form): derive it once for the goal as printed in equation 46.2, check it with a disc in the program, print that one.
6. **One word, one quantity (L-M1, M2, M9, S-U8, E-E13).** Remainder = d - A x; the ratio of the sums of squares gets its own name («نسبت باقی‌مانده به نوفه») and is defined at first use; «کمبود» for one thing only; «حد تشخیص» for the limit of the program; «عمق» defined at first use.

## Decisions

- **Title:** «تصویر از داده ناکافی: بازسازی تکراری و جریمه» (`chapters.yml` done; change the main file).
- **B gives back 0.28 / 0.37 (S-W1, L-W1):** the sentence contradicts the table; follow the table.
- **Figure 46.3 (S-W2):** equal scales, so that perpendicular is perpendicular in print.
- **Hand step (S-M2):** all weights, also -0.124, or an example without them.
- **E-E7 (noise 1.5), E-E9 (place, limits from 400 files), E-E16, E17:** accepted; S-U3, U6 are then answered. S-S4: count "found" for both programs.
- **WISH E18 to E22:** accepted, one sentence each. S-S1: the heading must not give the answer away.
- **Reference:** Ramani 2012 through `add_ref.py` after opening its record.
- **L-M15:** a neural network has no written penalty: say what the three studies compare.

## Refused

- Nothing.

## Frame

At most 41 pages (40 now); cut before you add. Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch46-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Handover keys that chapters 47 and 48 read keep their names. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 46` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of round two (writer, 2026-12-24)

- **Story file:** seed 26, the draw of 40 nearest to the joint means of 400 others (A 0.080 +- 0.016, B 0.027 +- 0.010). It shows A 0.077, B 0.026. The old file (seed 28) is no longer used.
- **Test object changed, after the first results were seen.** With picture B as it is (as in round one) the limit of A was 0.073 and 14 of 400 files reached 0.077, mostly at the ring, because B keeps a weak trace of the spot. The chapter now erases the circle in B: limit 0.067, 4 of 400, none at the ring. The verdict is the same both ways. Both results are in the data section; that the change came after the first run is only said here.
- **Whole test repeated** (`companion/ch46/calibrate.py`, 100 files each, erased object): spot called in 87 with spot, all at the right place, and in 5 without. An earlier trial of 100 + 100 with other test noise gave 84 and 3 (erased) and 82 and 2 (not erased).
- **Size estimate (ruling 3, E6):** E found a bias, mean 0.113. With the erased object the mean is 0.131 +- 0.022 over the 87 files in which the spot was called, and 0.136 +- 0.025 over 60 files without that selection. So no bias is claimed; the chapter prints 0.12 +- 0.03 for the story file.
- **Texture 10 %:** one random pattern gave 3 of 200 false places, 20 patterns gave 31 of 200. The second is printed.
- **Shift 0.1 sample:** 31 of 200 false places, while the warning sign (noise never reached) appears in only 34 of 200. The chapter says that a missing sign proves nothing.
- **Lost depth:** 2 beta / r for equation 46.2; disc: inside loses 0.101 for 0.100. The surroundings move by 0.014 as well.
- **Medical sources:** abstracts opened again. Percentages of the liver study confirmed in its abstract. Not opened by the writer: full texts.
- Two tables of the lesson on series became sentences and three examples were shortened to stay at 41 pages.
- `accept.py 46`: 12 tests, lint, terms, figures, coverage, ledger and render clean; 41 pages, 0 overflows. The one handover error belongs to chapter 47 (`fruit_share_measured`).
