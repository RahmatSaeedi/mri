# Chapter 15: rulings on the three reviews (coordinator)

Reviews: `ch15-review-student.md` (S), `ch15-review-expert.md` (E), `ch15-review-language.md` (L). Everything not named here: accept, unless it
is wrong by your own check; then say so in the log. Pasted texts are proposals: keep the idea, fit the words.

## A. Decisions that change numbers

1. **Radius (E M1): option B.** The effective radius is **0.34 m**, not 0.20. Reasons for the reader: MHRA 2026 puts the largest dB/dt along the bore
   typically about 30 to 50 cm from the isocentre; a measured whole-body coil has a threshold swing of 20.9 mT/m + 59.5 T/m/s x ts, and
   20/59.5 = 0.34 m, 20.9/59.5 = 0.35 ms (close to the 0.36 of the formula). Say that this is an older coil read as quoted by Lee 2016, that it is one
   example, and that the maker declares the real value. Say "effective radius", not a place in the body.
   My own search: left-right, Normal mode: about 31.5 ms, peak about 20 mT/m, rate about 125 to 128 T/m/s; front-back about 36.5 to 36.8 ms.
   Recalculate with your own finer search and take your values. Give a small table of the answer for r = 0.20, 0.25, 0.30, 0.34 m
   (23.5, 25.6, 29.1, 31.5 ms): the answer depends on the machine, and that is a lesson, not a footnote.
   The group chooses a readout with a sensible margin, rounded to the raster; you choose it and give the reason.
   Everything after it follows: lessons e, f, g, h, i, opening, summary, answers, exercises, examples, figures, tests, ledger, published values
   (25 Hz shift, fat shift, blur, noise factor, sound frequency, concomitant shift, ghost, comparison of the paths).
   Lesson e may keep +-30 at 200 as the machine's own limit (23.9 ms); lesson f then shows that a person in the coil forbids it. That is the turn of the chapter.
2. **Combination of axes (E M2, S U1).** One rule everywhere: for each axis output divided by its own limit, combined at each instant by the root of the sum of
   squares. The blip changes the total by about 0.01: say it. The spiral is calculated the same way at each instant; name the cautious estimate
   (separate maxima added) in one sentence only. Say once that the text of the standard was not open to us and that a scanner may compute it differently.
3. **Raster (E M5).** The final readout of lesson i is on the 10 us raster.
4. **Guess box d:44 (E W1, S W1, L 1).** 0.90 against 0.88. The answer: not doubled, practically unchanged; the displacement is four times larger. Add a test for exactly 4 x 3.2 ms.
5. **Eddy delay (E M4).** Accept; recalculate for the final train.

## B. Physics and content

- Accept E W2 (delay slides samples along the spoke), W3 (new numbers with r = 0.34), W4 (front-back only), M3 = S M1 (0.17 of the longitudinal magnetization present), M6 (three
  usual ways to shorten: partial Fourier, several excitations, several receivers), M7 = S M2 = L 2 (one slice), M8 = S M3 (blip while recording), U1 to U5.
  U2: add the reference with `tools/add_ref.py` after you opened it.
- E wishes: 1a one paragraph on the order of the lines; 1b box with the two strongest machines; 3 (early centre of the spiral); 4. Wish 2 is from memory: leave it to chapter 16.
- S M4: "usable" in the opening = the two conditions plus "no other error above one pixel without correction".
- S U2 is the heart of the chapter: say why a longer reversal at the same rate is worse (charging of the membrane). S U3, U4, U5, U6, U8, U9, U10, U11, U12, U13, S2, S3, S4: accept.
- Scanners in the noise study (S S5, L): the abstract decides between 14 and 15; if title and abstract differ, write the number measured for the printed range and add nothing.

## C. Language

- All L rows accepted, with these decisions: «حالت کاری عادی»؛ «تحریک عصب محیطی»؛ «جبران جریان خون»؛ «صدای گرادیان»؛ «پالس گرادیان ذوزنقه‌ای»؛
  «واهم‌فازسازی مغناطش باقی‌مانده»؛ «القاوری»؛ «حلقه» for a turn of the spiral. Glossary rows are changed by the coordinator (done).
- L 31: base of 0.17 is the longitudinal magnetization at that moment (B above), not "the signal of the 90 degree pulse".
- «مجاز» always with the assumed effective radius.

## D. Page limit

At most 40 pages. Shorten the sound paragraph and page 27 (S section 5). No page may be more than half empty.

## Log (writer)

### Rulings A

- **A1 radius:** done, `RADIUS = 0.34`. My finer search: left-right 31.7 ms (19.9 mT/m, 126 T/m/s), front-back 36.8 ms (17.8 mT/m, 90 T/m/s).
  This differs from the 31.5 ms of the ruling: 20 mT/m at 128 T/m/s is 1 % above the limit. Table for r = 0.20/0.25/0.30/0.34 m:
  23.5/25.6/29.1/31.7 ms (left-right), 25.6/29.9/33.9/36.8 ms (front-back). Lesson e keeps the machine-only train (23.9 ms); lesson f shows it
  at 155 % (left-right) and 193 % (front-back) of the limit. All files searched for old numbers; those left are intended (the r table, the
  machine-only train of lesson e, and the 20 cm of the nonlinearity model).
- **A2 axes:** one rule (output over own limit, root of the sum of squares at each instant) for the blip and the spiral. Blip: 93 % becomes 95 %.
  Spiral 25.8 ms; the cautious estimate (30.3 ms) in one sentence. The closed text of the standard is named.
- **A3 raster:** ramp 0.16, flat 0.20, line 0.52 ms; 33.3 ms, 18.6 mT/m, 117 T/m/s. The shortest raster line (0.50 ms) stands at 99 %, hence the margin.
- **A4 guess box:** 90 % against 88 %; test for exactly 4 x 3.2 ms added.
- **A5 eddy delay:** 1.6 us in the train, 2 us after a long pulse.

### Rulings B, C, D

- **B:** done, except the points below. `speier2006delay` added through `tools/add_ref.py` (abstract opened). New figure `fig-ch15-shapes`. The old derivation 3 is
  now inside lesson f. Wish 2 of E left to chapter 16.
- **C:** all rows applied, with your decisions on the words.
- **D:** 39 pages. The sound paragraph is shortened (the 99 dB(A) sentence is gone). No page is more than half empty.

### Different from the proposal, on purpose

- MHRA's "should always be worn" is printed as «باید همیشه», not as a legal duty.
- 14 scanners: the abstract says 14, the title 15.
- The zigzag figure still shows the machine-only train of lesson e.
- `terms` prints a note that "gradient ramp" is not introduced in bold: the chapter introduces ramp-up and ramp-down, as L 40 asks.

### Not checked

- The full text of the IEC standard, with its rule for combining axes.
- The measured coil (Zhang et al.) only as quoted by Lee 2016. The note of `lee2016pns` in `refs.bib` still says "abstract only", though the full
  text was read for this sentence (coordinator to change).
- Price, Zhou, Brodsky, Addy, Glover, Nejad-Davarani, Speier: abstracts only.
- The order-of-lines paragraph and the membrane explanation are general knowledge, without a source of their own.

### Last check

`python tools/accept.py 15`: every step exit 0, 25 tests passed, 39 pages, no overflow. Every page image viewed.
