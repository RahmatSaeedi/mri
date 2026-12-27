# Chapter 4: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch04-review-expert.md` (E), `ch04-review-student.md` (S),
`ch04-review-language.md` (L). After pasting, read the paragraph as a whole. Where E and L touch one place: E's facts in L's words.

## Science

1. **E-W1** (filter after discarding), **E-W2** (narrow line is not enough; the distance decides; also the summary), **E-W4**, **E-W5**:
   accepted. W2: take the 94 ppm from the program, with a test. The guessed ranges (15 ppm of proton shifts, 20 ppm of the magnet) need
   an origin: `outline/story.md` or a source for the first; otherwise word them as an assumption.
2. **E-W3 with S-M2 and S-M3** (starting phase): one place explains it, lesson e: in phase, opposite phase, 1.5/δf for every phase,
   and that the peaks stand at ±5 Hz, not ±3.6 Hz, in the middle panel. Lesson f then points back with one sentence (S-M2's text).
   Check example 4.1 with it (S: peaks 5.2 Hz apart, not 4): longer record or an honest sentence. Add tests.
3. **E-M1 to M8, U1, U2, H4, H5**: accepted. M3: the clean band ±400 Hz also goes into the summary table.
4. **E-M5 with S-M1** (why not plot all 5000?): E's (a) in the opening, with the length 0.2 s (S-U1); E's (b) as the final proof in
   lesson j: Hadi predicts 2180 Hz, then keeps all numbers in the next run, and the line stands there. If a figure shows this, let it
   replace one, not add one.
5. **E-H1** (decay and Lorentzian), **E-H2** (two dimensions), **E-H3** (shift of the input): accepted, each as short as E wrote it;
   H1 in the key derivations. The half width of |S| (S-U6) follows from it in one line.

## Teaching

6. **S-W1, U1 to U10, U12**: accepted. U3: formula and meaning stay, derivation to the key derivations. U4: 11 % is right for five
   separate values (I recalculated it); say that and leave 8 % out unless it is needed.
7. **S-U11, E-M1**: noise: two sentences in Ch 4 (uniform noise stays uniform; a window correlates neighbours), without variance; the
   numbers of E-M1 go to Ch 6 (carry list, done).
8. **S-S1, S2, S3**: accepted. S2: figure 4.12 or its two frequencies come before the general sum. **S-S4**: table of windows: none and
   Hann in the lesson; the others go to Ch 44.
9. **Shorter**: S section 8, items 1, 2, 4, 6. Circular convolution: only "append zeros" with one reason. FFT: two sentences, with
   E-M2's split of the factor. Figures alone on a page (4.3, 4.4, 4.9): smaller or side by side, if the text allows it. Target: at
   most 46 pages, as now.

## Language

10. **L**: every row, read in its context, except rows on text that leaves by the rulings above; and the print faults P1 to P4.
11. Settled for the whole book (glossary already changed): aliasing «آلیاسینگ» («تاخوردگی تصویر» only for what is seen in an image);
    harmonic «هارمونیک» (not in «نوسانگر هماهنگ»); overshoot «فراجهش»; decimation «کاهش نرخ»; sinc «سینک»; shift-invariant
    «جابه‌جایی‌ناوردا»; sampling rate «نرخ نمونه‌برداری»; anti-aliasing filter «فیلتر ضدآلیاسینگ».

## At the end

`python tools/accept.py 04`, view every page, a log at the end of this file: item, done / not done, why.

## Log of round two (chapter writer, 2026-12-24)

| Item | State | Note |
|---|---|---|
| E-W1, E-W4, E-W5 (with L-M13) | done | |
| E-W2 | done | narrow and at least 94 ppm away (tested). The 15 ppm range of protons is written as an assumption, without a source (A-083) |
| E-W3, S-M2, S-M3 | done | 1.5/gap tested for 72 starting phases; example 4.1 now N = 512, T = 0.512 s; the text says the peak distance may be up to about 1 Hz off |
| E-M1 to M8, U1, U2, H4, H5 | done | M3 also names the negative side (+400 to +500 Hz). M8: Hamming left the text, so Smith is cited for Hann only |
| H4, addition | differs | the plot of all 5000 values cannot exclude -2820 and 7180 Hz (both fold onto 2180 at 5000/s); the measured supply frequency excludes them |
| E-M5, S-M1 | done | prediction first, then all 5000 values; new upper panel of the figure `clean` |
| E-H1, H2, H3 | done | derivation 3, two dimensions, ifftshift |
| S-W1, U1 to U10, U12 | done | U3 is proved in key derivation 6 |
| S1 to S4 | done | window table: none and Hann, side lobe in percent |
| Noise after a window | done | two sentences, no variance; numbers belong to Ch 6 |
| Shorter passages | done | circular convolution one advice and its reason; Hamming and Blackman out (Ch 44) |
| Language rows, terms, P1, P2 | done | |
| P3 | partly | cells shortened; row spacing comes from the shared theme and was not changed |
| Figures alone on a page | done | none left; `pair` and `blur` made smaller as well |
| Length (at most 46 pages) | not reached | 47 pages: starting phase, all 5000 values and the new derivation took the space |

`accept.py 04`: 14 tests passed, all checks exit 0, 0 overflows, 0 lost glyphs. All 47 pages viewed.
Not checked: HTML, links to other chapters (unresolved in a single-chapter render), a source for the 15 ppm range,
a second language reading of the new text.
