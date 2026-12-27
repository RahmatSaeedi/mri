# Chapter 44: rulings of the coordinator (2026-12-24)

Sources: `ch44-review-student.md` (S1 to S16), `ch44-review-expert.md` (X1 to X19), `ch44-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is X's and the wording L's.

## The three biggest items

1. **The centre weight (S1, X6, L).** The number pi h^2/6 stands; its cause and its limits are rewritten. S is right about the cause: s falls by only about 2 per cent inside the central disc; the correction collects the small errors of all rings. X gives the limits: it is the first term of a series, good when 1/h is much larger than the object and one sample lies exactly at k = 0. Say both; check the table of X with your program for 1/h = 256 and 128 mm. No general rule.
2. **The answer and its uncertainty (X1, X5, X7, S4).** File 2 has 0.003, found from repeated noisy reconstructions in the companion, held by a test. The choice of the region adds about 0.01: the answer is written 1.50, not 1.509. "A pixel is noisier, a region is more exact" goes into lesson h. The opening no longer gives the ratio away: the two files say 1.5 and 1.04, and the question is which ratio is right (S4's text).
3. **The two tubes (S2, X2).** The case becomes X's third row: the same 64 lines with a readout of twice the area; no extra excitation. Text, labels, caption, key idea.

## Decisions

- **Title** «بازسازی تصویر: از نمونه‌های فضای k تا پیکسل». **Gridding** «نگاشت به شبکه». Glossary, new rows (pixel, voxel, golden angle and others) are done.
- **Partial Fourier (X4)** comes here, as a passage in lesson d after zero filling: X's three steps, one own calculation with a slowly changing phase, its condition. Chapter 13 keeps its promise. The factor rule of the old text is wrong.
- **Spiral weight (X3), iterated weights (X8, L-W3), kernel loss (S5, L-W1), Maryam's two missing shifts (S3, L-W2):** accepted. Show a sample on the grid point as well.
- **Raw files (X12):** the companion writes both files with k_x, k_y, the data and a short text; a table under «داده‌ها و منشأ عددها» with order, first sample, angles, noise, seed, tubes. Small files (some hundred kB).
- **BART (X13, S11, L):** print 1.0.00, February 2026, with the tag 1.0.01 of July; the reference stays.
- **Handover:** X's table completely.
- **S6, S7, S8, S9, S10, S12, S14, S15, S16; X9 to X11, X14 to X16, X18, X19:** accepted.
- **S13 / S's stopping point:** windows get one paragraph and one table of three rows (none, Hann, Hamming); Kaiser's function comes in g, where it is needed; Blackman only in the glossary.

## Refused

- X17 except as half a sentence in lesson j.

## Frame

At most 41 pages with references. Order: program, files and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 44` (the figure check is repaired), view every page, write the log below.

## Log of the writer, round two (2026-12-24)

**Recalculated with the companion (`recon.py`, 14 tests).**
- S1/X6: s falls 2.3 % inside the central disc; all rings together give 0.36 of the disc's area rule too much (theory 1/3). Best centre / (pi h^2) for 1/h = 512, 256, 160, 128, 112 mm: 0.169, 0.174, 0.190, 0.211, 0.242; X's table confirmed. The text gives the condition in lesson f and three values in derivation 2.
- X1: noise of the ratio from the weight of every sample 0.0083 (lines), 0.0034 (spokes); 150 new noisy files 0.0083 and 0.0031; "independent pixels" would give 0.0060 for the spokes. Equal time: 0.0042 against 0.0083.
- X2: 3.60/3.25, 4.90/4.36 (128 lines), 1.66/4.88 (kx to 500), 2.34/6.49. Confirmed.
- X4, own case: 40 of 64 lines, phase rising to 90 degrees at the rim: zeros 7.2 %, homodyne 4.6 %; without the phase step 47 %. Phase +-90 degrees with a period of 20 mm: zeros 21 %, homodyne 30 %, worse than zeros.
- X3 literal spiral rule 63 %; S5/L-W1 kernel 1, 0.936, 0.924 at 0, 0.3, 0.5 step. X5, X10, X11 confirmed.

**Done differently.**
- Blackman and Kaiser windows are named in one sentence each (lessons d, g): `check_terms.py` counts an unused glossary row of the chapter as an error, and chapter 4 sends the reader here for a window with a free parameter.
- To keep 41 pages: homodyne result, table of k steps (c), table of stages (j) and the table for 1/h became sentences; of the code only `exact_sum` is printed, `picture_from_lines` and `gridding` are named with their file.
- S6: 2.3 % by the formula; the program gives 2.5 % on the discrete samples. Text: about 2 %.

**New files.** `companion/ch44/data/file1_lines.csv` (251 kB), `file2_spokes.csv` (393 kB), `readme.txt`; written by the program, read back by a test. Handover: 5 old names kept, 31 new ones (X's table).

**For other chapters.** 15 (`_15-h-paths.qmd:47`): the factor 1.15 is "per pixel". 43, 45, 46, 48, 55, 57, 70 still have «گریدینگ»: «نگاشت به شبکه».

**Close.** `accept.py 44`: every check exit 0, 14 tests, 41 pages with references, 0 overflows; all pages viewed.
