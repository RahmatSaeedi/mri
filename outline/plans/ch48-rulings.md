# Chapter 48: rulings of the coordinator (2026-12-24)

Sources: `ch48-review-student.md` (S), `ch48-review-expert.md` (E), `ch48-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, measurements and sources after E, wording after L. The chain (1177, 861, 233, 183 ms) was rebuilt independently and stays. Numbers in proposed sentences come from your own program before they are printed.

## The seven biggest items

1. **The slow column sum (E-W1, W4; S-W1, M1; L-W1).** The cause is the row length, a power of two (conflicts in the cache), not the size of the table. E's table and text; «حدود ده» and «حدود سه» with their limits; the row of the small table goes, also from the handover; the case 4096 x 4112 enters `measure.py`. The remaining factor of three is left open, as E says. Keep it short: one figure, one table, the reader must not need more than "a bundle may sit only in a few places". This is a gain: first the obvious cause, then the test that refutes it.
2. **"Always" (E-M1, S-M4, L-M3).** The question drops «همیشه» and asks for the largest distance in the experiment. The answer: met in all 70 images, not proved; one delay of 44 ms as in chapters 38 and 41 would miss it; the direction of motion is a condition and stands in the opening. The heading names the tube (E-M9, L-W11). `_48-e`: "real-time" by the largest time (L-M10).
3. **One name for each instant (L-M1, M2, M12).** Name the ages (at display, largest before the next image, with the shift seen in the picture) and use the same names in every table; the columns 207 and 55 must not share a title.
4. **The sliding window (E-W2, M2).** It does help: 126 instead of 254 ms; text, self-test and answer after E. Radial lines after E-M2.
5. **Protections the program lacks (L-W10).** «باید», and say that ours has none of the four.
6. **Card, circuit, processor on equal terms (E-M4 to M8, S-M2, L-W3, W4, M4 to M7).** Whole way against whole way; one thread is called one thread; the longest bar (collecting) is in the key idea; the weights need 2.1 MB; never on a chip, said in the lesson.
7. **The picture at the end (S-H1, E-U1).** Show the last chain beside the first figure: 32 lines, the middle one last, shorter distance and its price in noise. Exactly from the program.

## Decisions

- **Title:** «بازسازی سریع برای جسم متحرک: سن تصویر، حافظه و پردازنده» (`chapters.yml` done; change the main file). Not «بی‌درنگ»: in this book it means a guaranteed time.
- **Fragile times:** E's table, all rows. Print rounded ratios.
- **S-M3 (bar from −20):** the bar and the limit get one zero. **S-U2 (104 ms):** find the missing part and say it; if you cannot find it, say so.
- **S-U7 (the slowest case):** one worked line, half a page at most.
- **S-U8 (circuit listing):** print only the ten to fifteen lines that carry the idea; the rest is in the companion.
- **E-W3 (Borman 2019), S1, S3 to S5:** accepted; E-S2 one sentence.
- **`pyopencl`:** the test is skipped without it; the tools section says so and says on which computer the times were taken. Do not install it into the project.
- **Glossary:** done (image age, throughput, roofline model; new: processor core, «مرحله‌های هم‌زمان», graphics card).

## Refused

- Nothing.

## Frame

At most 38 pages (35 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, and for a time measurement mix the order of the cases, repeat, and print ratios. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch48-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 48` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of the writer, round two (2026-12-24)

**Done, the seven items**
1. Column sum: explained by the row length 4096. New command `orders` in `measure.py` (mixed order, 21 rounds, run twice). My ratios 10.4 and 10.1 (row 4096), 2.7 and 2.6 (row 4112). The small table is gone from text, program and handover (`memory_order_ratio` now 10, new `memory_order_ratio_longer_row` 3, `memory_order_ratio_in_cache` removed). The remaining factor of three is left open.
2. Question and answer without «همیشه»: met in 70 images, not proved; the limits are listed (193 ms if the longest calculation meets the longest wait for the screen; one delay of 44 ms gives about 11 mm; direction of motion; 60 mm/s).
3. «سن هنگام نمایش» and «سن پایانی» defined in lesson a and used in all tables.
4. Sliding window corrected: 126 instead of 254 ms, largest final age 655 instead of 783 ms.
5. Four protections with «باید»; the text says that our chain has none.
6. Card, circuit and processor: whole way against whole way, one thread named, collecting included, weights 2.1 MB, never on a chip.
7. New @fig-ch48-final: first and last chain side by side, from the program, with the noise.

**Decisions:** title, bar and limit from one zero, slowest case as one worked line, circuit listing 13 lines, E-W3, S1 to S5, fragile times rounded, note on `pyopencl`.

**S-U2 (104 against 37 ms):** partly found. Own test (`parts`): the transform over samples far apart in memory takes 24 instead of 12 ms. The rest is not separated, and the text says so.

**Two numbers (no contradiction with a ruling)**

| | review | my program |
|---|---|---|
| sum by columns, row 4096 / 4112 | 9 to 13 / 2 to 4 | 10.4, 10.1 / 2.7, 2.6 |
| noise at R = 8 | about 31 | 31.0 |
| tube seen older, phase direction | 31 ms | 32 ms |
| sliding window, middle line to end of scan | 126 ms | 126 by the clock, 125 by the place |

**Not done:** times of the card were not measured again; the circuit was not placed on a chip; the cause of the speed dependence of the extra 20 ms is open.

**Check:** `accept.py 48`: 38 pages, 0 overflows, 0 lost characters, 21 tests passed and 1 skipped (22 passed with `pyopencl` in a separate environment). One error is not from this chapter: `companion/ch47/test_ch47.py:100` asks for `fruit_share_measured`, which ch47 does not publish. The terms tool says that «مرحله‌های هم‌زمان» is not introduced: it is, in lesson e, as «([pipeline])»; the glossary row reads «pipeline (processing)».
