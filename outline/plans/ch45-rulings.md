# Chapter 45: rulings of the coordinator (2026-12-24)

Sources: `ch45-review-student.md` (S), `ch45-review-expert.md` (E), `ch45-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The five biggest items

1. **The answer must be earned and complete (S-M2, L-M2, L-M3, E-M2, S-U2, S-U4, L-M22).** No sentence and no table names A, B or C before the experiment; use the table of rival predictions of S. «واقعی» is defined once: a part of the body drawn at its own place. The answer has a sentence for "which experiments". Every visible thing in the figure is named: the second ghost of the vessel, the arms, the synchronised image. The limit of the tests is printed (only the two directions of the plane; the fat slice may lie a few millimetres off).
2. **The table of power is honest (E-M1).** Five causes that can make a round spot, ten pairs, one cause per spot: swap 9, field of view 7, bandwidth 6, reversed gradient 6, repetition time 4, fat pulse 4, repeat 0; swap and fat pulse 10. Your program recounts it and a test holds it. If you find other counts, print yours and tell me both.
3. **Ghosts (E-W3, E-W4, S-M1, S-M3, S-U1, E-M3, E-U2, E-S3).** Three reference lines and why; the wrap depends on the place of the vessel too, with the rule and S's example; exercise 7 new; why breathing gives many ghosts (the change is not a sine: harmonics) in two sentences and one number; the three-dimensional case in E's short form.
4. **Conjugate phase and field maps (E-W1, E-W2, E-M5, E-M6).** The bad result belongs to the simple sum. Print both routes for the echo-planar run (76 and 15 per cent, or your own values) and correct the plan. The errors of the published map come from a simulation. Smooth the map first. The price of one row in three is noise.
5. **The bench begins with radio interference (E-M4), then the field.** The magnet's drift in one sentence (E-S2).

## Decisions

- **Title:** stays. **Term:** «کدگذاری فازی» everywhere (book-wide, I have changed 17, 30 and 36); headings and figures too. «تاخوردگی» or «آلیاسینگ»: the glossary's form, the other once in brackets (S-U9).
- **Directions (L-M4 to M6, S-U7):** one sentence after the scene says that right, left, up and down mean the picture; rows of k-space only by the sign of $k_y$.
- **Per cent of what (L-M13, S-U5):** defined at the first number, area named.
- **Names of slice and vessel (L-M1):** «برش تمرین».
- **Lesson g and the second half of 45.9 (S-lists):** each pattern in the same three steps: what is seen, where the bad sample is, what to change; E's three rows (S1) enter the table, not the text.
- **Metal (E-U3):** E's sentence, link to chapter 63. **Citations (E-M7), navigator (E-U1):** as written.
- **Student W1, U3, U6, U8; language U1 to U16, M7 to M24, H1 to H5:** accepted. For L-U13 take the names of the two signals from chapter 19.
- **Chapter 44** is corrected: the stripes of a bad sample appear only on the object, the air turns uniform grey. Agree with it.
- **Chapter 37** is settled: local SAR values 23 and 116 W/kg if you quote any.

## Refused

- Nothing. If the limit forces a cut, shorten the supplementary lesson (missed least by S) and one worked example first.

## Frame

At most 42 pages (40 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch45-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 45` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of round two (writer, 2026-12-24)

- **Numbers that the program confirmed:** power table (five causes, 10 pairs): swap 9, field of view 7, bandwidth 6, reversed gradient 6, T_R 4, fat pulse 4, repeat 0, swap and fat pulse 10; a test holds the seven single counts. Echo-planar, front of the head: none 40 %, simple sum 76 %, times (1 + du/dy) 15 %. Two reference lines at 100 Hz: 19 degrees, false ghost 16 %; three lines 0. T_R 450 ms: +81.2 and +106.8 mm. No count or number contradicts a ruling.
- **Own values:** within 30 mm of the sinus, echo-planar: 58, 110 and 22 % (expert 57, 110, 22; not printed in the book). Spiral 25 to 71 % (expert 72). Smoothed map (sigma 2 pixels), 78 Hz per pixel after shimming: 6 % none, 16 % raw map, 4 % smoothed (expert, with another field: 4, 15, 3).
- **Program:** new `epi_conjugate`; smoothed map in `h_bench`; `i_invent` fills the vertebra (1.293 and 11.1) instead of removing spot A; five causes in `j_tests`; places of ghosts, second harmonic, reference lines and 3D in `b_eight`. Two new tests, 19 in all. No handover key changed.
- **Lesson j:** rival predictions before the experiment, the two ghosts of the vessel named, fourth picture used, limits of the tests, answer sentence.
- **Lesson h:** radio interference first, then the field; five other effects as a table; the two signals are the liquid and the white tube of chapter 19 (0.48 to 0.28 in the first file).
- **L-M19:** instead of L's text the receiver frequency is named as a poor test, because it shifts object and line together; the test in the book is now no excitation, or twice the bandwidth.
- **Figures:** all 12 rebuilt; `ch45-epi`, `ch45-tests` and `ch45-bench` are printed smaller so that none stands alone on a page. Long table cells shortened.
- **Plan:** statement on the power of the tests and the row on conjugate phase corrected.
- **Not applied, not mine:** the three glossary definitions that L proposes (artifact, geometric distortion, ghost) and L's rows for `picture-words.yml`.
- **Not checked:** sources again (texts follow the expert's reading of Koolstra; `srinivas2022editer` rests on the abstract named in `refs.bib`); web edition; no measured image.
- **Checks:** `accept.py 45`: every step exit 0, 19 tests, 40 pages, 0 overflows, 0 lost glyphs. All pages viewed; after the last edits to table cells, the changed pages at reading size and the rest as an overview.
- **Known blemish:** table 45.9 splits over printed pages 31 and 32 (header repeated).
