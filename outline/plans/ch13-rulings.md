# Chapter 13: rulings of the coordinator for round two (2026-12-24)

S = `ch13-review-student.md`, E = `ch13-review-expert.md`, L = `ch13-review-language.md`. Every finding not named here is accepted as its
reviewer wrote it. Paste-ready texts are proposals: the chapter must read as one voice.

## Biggest changes

1. **The data are not an image (S-U1).** The missing heart of the chapter. After the second direction is known: say it in plain words, write the inverse
   transform as a sum over the measured points, and show a figure: magnitude of the 64 x 64 data of the phantom beside its image, with the
   transform between them. The figure of centre and edges gets the used part of k-space above each image. Say what ONE point of k-space
   contributes to the image (a stripe pattern): the stripes figure of the puzzle is that same picture seen from the other side; use this.
2. **What the 7 ms means (E-M1).** The spread over the whole box and the spread inside one pixel are different things; state the assumption
   where the deciding argument begins, with E's reason (no slice: a pixel adds the whole tube). The signal falls WITH a time constant, it does not "last"
   (L-M16), from the opening question on.
3. **The answer (E-W2, E-M3, S-M4, S-W2, L-M10).** Conditional sentence in bold: with these gradients and without 180 degree pulses one excitation is not enough.
   Times: all points in rows 75 ms, with reversals 117 ms, both gradients at full strength 53 ms, without corners 42 ms, half the plane 21 ms: put these in ONE small
   table instead of sentences; none is called "at least" except where it is one. Then the way of the real 50 mT machines, echo trains, with
   O'Reilly's 3 to 40 echoes. The clinical example names both reasons, stronger gradients AND larger pixels, with the time for 2 mm pixels (S: 44 ms; recalculate).
4. **The puzzle is solved by a measured value (S-M1, L-M5).** Hadi reads the point; the value is printed; Zohreh opens the box.
5. **Phase encoding and the one-shot numbers get their steps (S-U3, U4, U5, U6, E-U1, U2).** This chapter may grow: up to 40 pages.
6. **Noise after filling by symmetry (E-W1).** 0.76, not 0.79; mirrored rows repeat noise. Checked by the coordinator's own simulation (0.764 with row −32 left empty).
   Correct the program too, with a test. S-M6: why 33 rows and not 32.

## Other rulings

7. Signs: S-M5, E-U3 and L's note (a) are one finding: one passage, at the readout lesson. E-M4 (axis of the 180 degree pulse) accepted; it removes the conflict with Ch 12.
8. Concomitant field: E-M2 (distance along B0, z in the formula). S finds that it interrupts the line from the signal equation to its meaning: move it
   behind the readout lesson or into the derivations with two sentences in the table of assumptions.
9. E-M5 ($T_R$ is a choice) and E-H1 (SNR and pixel volume) accepted. E-U4, U5, H3 accepted. H4: say "about half of the signal is left at the end".
10. E-H2: cite Ljunggren beside Twieg only with what the opened record supports: the year and the title; «یونگرن» is uncertain, so print the Latin name.
    Do not print who was "first".
11. L-W4, W5 and S-W1: pictures in a row carry labels and are named by them.
12. Words (glossary and `decisions.md` already changed): EPI «تصویربرداری اکوپلنار»; reversal «برگشت»; «خوانش» defined at its first use; ghost «شبح»; area of a gradient with the
    unit $\mathrm{mT\,ms/m}$; no exponents that "become 1".
13. Print: the data table may not break with two rows on the next page; the overbar in the summary table; self-test box of lesson b.
14. E-H6: example 2 before «گام شما» and exercise 2 go. S-S1 to S-S4 accepted.

## Not to do

Do not write what belongs to 15 (waveform design), 16 (echo trains, contrast), 44 (reconstruction algorithms) or 45 (corrections): one sentence and the reference. Do not touch other
chapters or shared files other than through the two tools.

## Log of round two (writer)


## Log of round two (writer)

| Item | Done | Remark |
|---|---|---|
| 1 Data are not an image | yes | Lesson f: plain words, `eq-ch13-inverse`, new figure `ch13-data` (data on a log scale, one pair of points as stripes, image); regions figure has the used part of k-space above each image |
| 2 Meaning of 7 ms | yes | Assumption at the start of lesson j, in the data table, the scope and the ledger (A-262). The expert's 2 % / 58 % simulation was not repeated; the text says it without numbers |
| 3 Answer with its condition | yes, one difference | Table 117, 75, 53, 42, 21 ms. 44 ms at 2 mm pixels is right only for 64 lines = 128 mm; the head of 224 mm needs 112 lines = 77 ms, so 77 is printed |
| 4 Puzzle by a measured value | yes | +1.95 |
| 5 Steps of phase encoding and one shot | yes | also 97 ms with ramp sampling |
| 6 Noise 0.76 | yes | Text, program, derivation 6, Monte Carlo test of 300 arrays; 33 rows explained and tested |
| 7 Signs | yes | Passage in lesson e; axis of the 180 degree pulse in d, with a test |
| 8 Concomitant field | yes | Moved to derivation 3, with z along B0 |
| 9 T_R, SNR, full width, ramp area, ghost | yes | |
| 10 Ljunggren | yes, small difference | `ljunggren1983`; the names stand only in the citations: written twice, the brackets broke over the line |
| 11, 12 Captions and words | yes | |
| 13 Print | yes | Data and summary tables are whole; no figure alone on a page |
| 14 Example 2, exercise 2, S1 to S4 | yes | 11 exercises now, answers renumbered |
| Language rows W, M, U, S | yes | M5, M16, U12 partly in other words because the passage changed |
| Glossary definitions (language review) | no | Existing rows cannot be changed with the tool: coordinator |
