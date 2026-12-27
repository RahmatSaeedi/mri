# Chapter 6: rulings of the coordinator for round two (2026-12-24)

S = `ch06-review-student.md`, E = `ch06-review-expert.md`, L = `ch06-review-language.md`. Every finding not named here is
accepted as its reviewer wrote it. Where two texts compete, the ruling decides. Paste-ready texts are proposals: the chapter must
read as one voice.

## Biggest changes

1. **The first image (E-M1, S-M1).** The chapter obeys its own rule. Keep the counting picture with "32 or more" as the case
   "if this test had been fixed beforehand" (5 to 5.9 %), then say that 32 was chosen after seeing the image, and that the density at
   exactly 32 gives ratio 0.97 and 4.9 % (checked by the coordinator). Conclusion: the first image said practically nothing about
   water; Zohreh was right not to cut that day. Same in the summary, exercises, ledger, figures.
2. **The second echo at 40 ms, not 110 (E-M2, S-M2, S-U1).** The question of the scene is "water or resin", so the design serves
   that question. Coordinator's numbers for amplitude 20 and sigma 2: at 40 ms the signals are 13.4 and 2.7, separation 5.3 sigma; at
   110 ms 6.7 and 0.1, separation 3.3 sigma. In the main path: signals of the two liquids against the spacing, the largest difference at
   $\Delta t=\ln 5/(1/20-1/100)=40$ ms, derived in two lines. Second echo therefore at 50 ms after the pulse. In the decision lesson show both
   densities at the measured value and their ratio as numbers the reader can recompute. The final probability is what your new
   program gives. Say plainly: (a) with prior odds 10:1, 3:1 and 1:1 (strong data make the prior matter little); (b) which
   assumptions remain (the two $T_2$ values, no third liquid, the noise model), and that this doubt is not in the number. Do not print
   more digits or certainty than the model deserves («بیش از ۹۹ درصد، اگر …»).
3. **New data (E-W1, W2).** 17 images at the first echo: number 1 is only the first picture, the mean is over the other 16. New seed; ALL
   conditions of the search are told to the reader (E's text, adapted; give the share of random runs that meets the conditions of the second
   measurement). Do not look for a nice second echo beyond "within one sigma of its expected value". Update every
   dependent number, figure and ledger row; A-129 corrected. S-U4: the measured volume is compared with 4 microlitres.
4. **Length: 40 pages or fewer.**
   - Lesson k (window) goes; its three-line variance and correlation calculation stays as an exercise. Window and image noise belong to Ch 44.
   - Fisher information and the Cramér–Rao bound become a supplementary lesson after the decision, opened by S-U9 (one reading first), with the
     best spacing for MEASURING $T_2$ (110 ms) as its use: the best design depends on the question.
   - The general matrix case of channel combination (Cholesky, eq. 6.15) becomes a supplementary lesson or a key derivation, with S-U8 and
     E-M4; the main path keeps the two-channel case with $w=0.6$ and one sentence that points on.
   - Lesson l (prior): one page; keep eq. 6.21, the 26/12 example, the rare case, the link to $\beta$.
   - Drop the rows exponential, Poisson, chi of table 6.11 (3.94 sigma goes into exercise 6.9), derivation 4 shrinks to three lines but stays
     (S-U5 points to it), exercises 3 and 12 go, the code listing is at most ten lines, example 6.3 goes, example 6.2 to one page.
   - Noise figure box: two sentences; Friis and −174 dBm/Hz go to Ch 34. Exercise 6 goes with them.
   - The rounding of a converter: one sentence.

## Other rulings

5. E-W3 to W6 accepted (0.27 checked by the coordinator). L-W12, W13 are the same findings.
6. S-M3 with L-U3: say "standard deviation between the pixels of the mean image" before the figure. S-U6 accepted.
7. S-U2: the table of spreads goes to the end of the magnitude lesson. It is the one table that must exist.
8. S-U3 and L-M19, M21: 54 % shown, the denominator shown, and the sentence that $P(D\mid W)$ is the likelihood.
9. S-U7, E-U6, E-M5, L-W4, L-U10: table 6.6 names the SNR, states the true SNR, and loses the eight-channel row; one sentence
   on eight channels stands where channels are known.
10. E-U1, U2, U3, U5, U7, H1, H2, H3, H4 accepted. H1: add Nyquist 1928 through `tools/add_ref.py` after opening the source and checking the DOI.
11. Words. thermal noise is now **«نوفه گرمایی»** in the whole book (glossary changed); replace «نوفه حرارتی» everywhere, figures included.
    «تخمین» leaves the chapter (L-W7). Signed differences from the mean: «انحراف» (L-M5). One sentence fixes "noise of 10 units" as the
    standard deviation; wherever squares are added write «واریانس». Whitening: «ناهمبسته» (L-M23). Modes: «مد» (L-M13). «کوآی» for Koay.
12. The glossary rows G1 to G18 are already in `glossary/terms-fa-en.csv`; use the same definitions.
13. L-S1: no Persian inside `\text{}`.

## Not to do

No new lessons beyond the two that move. Do not touch chapters 3, 4, 10, 13 or shared files other than through the two tools.

## Log of round two (writer)


| Item | Done | Remark |
|---|---|---|
| 1 first image | yes | 5.9 % only as a test fixed beforehand; exactly 32: ratio 0.969, 4.9 %. Simulation, largest pixel 31 to 33: 5.06 +- 0.11 % |
| 2 second echo | yes | 40 ms spacing derived in the text; densities 0.14 and 1.5e-9. The ratio is about 1e8, so the text argues with the cautious 3000 (echo one sigma lower than expected): with 10:1, 3:1, 1:1 water against resin stays above 99.9 %. The remaining doubt is a third liquid: T2 = 60 ms is only 13 times less likely. This is printed |
| 3 new data | yes | seed 129; all conditions told; shares of random runs 0.9 % and 46 %. Volume 4.0 +- 0.4 against 4 microlitres |
| 4 length | **not reached** | 46 pages before, 42 now (41 of text, one of references). All moves and cuts of ruling 4 done, and further: whitening is key derivation 6 instead of a lesson; figures of the 1000 blocks and of the prior cut (their numbers are in the text); tables of the noise budget, of the two orders of averaging, of the estimates and of the distributions cut or put in sentences; exercises on rho = 0.1, 75 ohm and A = 2 sigma cut; code listing cut; paragraph on the factor 4 (two-sided bandwidth) cut. Next candidates, for the coordinator to decide: example 6.2 (0.8 page), derivations 1 and 5 (0.5), lesson l (1.2) |
| 5 E-W3 to W6 | yes | |
| 6 pixels of the mean image | yes | |
| 7 table of spreads | yes | end of lesson e |
| 8 54 %, denominator, likelihood | yes | |
| 9 table of the SNR methods | yes | eight channels: one paragraph in lesson g |
| 10 expert rows | yes | nyquist1928 added; the source was read and the DOI checked |
| 11 words | yes | |
| 12 glossary definitions | yes | «کف نوفه» stays in one sentence of lesson d, because the glossary gives it to this chapter |
| 13 no Persian in \text | yes | |
| S-M2 | changed | the 95 and 86 % of the reviewer belong to the old echo; replaced by the numbers of row 2 |
| S-S3 | changed | «حدود ۳۸ درصد» of the announcements are false (31 of 81) |
| S-S4, S-S6, L-U18 | not needed | the window lesson, the prior figure and the rows they correct are gone |
| L rows in cut passages | not needed | |
| Not checked | | page references to other chapters show as `?@sec-chNN` in a one-chapter render; figure and table numbers in the whole book |
