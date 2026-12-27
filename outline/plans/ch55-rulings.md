# Chapter 55: rulings of the coordinator (2026-12-24)

Sources: `ch55-review-student.md` (S), `ch55-review-expert.md` (E), `ch55-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, measurements and sources after E, wording after L. The puzzle and its numbers were reproduced and stay. A number in a proposed sentence comes from your own program before it is printed.

## The seven biggest items

1. **Safety (E-W2, M9; S-M1, S3; L-W1, M2, M4).** The loop sits in an insulating holder; its direction is changed only with the pulses stopped and the transmitter's gain off; also in the answer of exercise 2 and in question 3 of lesson d. The voltage of the calibration has an upper limit set beforehand. The last safety sentence forbids: no person, no hand, in this machine. The safety box becomes a list.
2. **The simplest proof comes first (E-M2).** Cut the same record in two; repeat the record without a pulse with everything in place. Then the phase test, with what it adds: it runs during averaging and separates two peaks in one record. The first evening already holds the proof; say so without blaming.
3. **The hole in the phase test (E-M1, M3; S-M2; L-W5, M9).** A steady wave can advance by about 90 degrees per record: irregular order of phases, or zero voltage. The program gets the steady wave as a source and the share that passes (E: 9 %). Key idea: the pattern is not followed. The phase test proves "made by the pulse", not "water".
4. **The culprit is tested too (E-M4, L-W2).** The match 5 x 425.28 is only a match. Hadi changes the switching frequency by 0.1 kHz; the peak moves by 0.5 kHz. Simulated, and called so. This also excludes the radio station.
5. **The lost number (E-M5, M6; L-W3, W4, M14).** The group had measured the mean field; it was subtracted by the map program and never reached the console. The range 48.9 to 51.1 mT stands in the printed sheet `@tbl-ch26-sheet` (50.0 ± 1.1 mT; 2.08 to 2.18 MHz): cite that table, not a range of remanence. I have added to `_27-j-answer.qmd` the paragraph with the five numbers that go with a magnet; refer to `@sec-ch27`. In the data section: 50.02 of the example map against 49.30 here, after E-M6.
6. **Order of the tests (E-W1, S-W1).** Preamplifier before pulse: 3.9 minutes, because the last suspect needs no test. Rule, example, derivation and test together.
7. **Order of events with the cable (E-W3).** One line of events: cable out, table; cable back in for the search; out for the picture. The noise of the first evening with the cable is about 1.0 step. Every table says whether the cable is in.

## Decisions

- **Title:** «اولین سیگنال: از بخش‌های آزموده تا تصویر فانتوم» (`chapters.yml` done; change the main file).
- **L-M1:** the sentence that the night is a teaching story and everything is calculated stands on the first page, in the running text.
- **L-M13:** the table of faults uses another value of the range than 1.4 per cent.
- **L-M8:** «عیب ممکن» for a fault, «منشأ ممکن» for a peak; «مشکوک» not as a noun.
- **L-M12, W6, M16:** accepted; "half an hour ago by one degree, constant since".
- **Record that starts too late (L-M3):** excluded by the output-to-input test of the console; under the condition of one fault.
- **E-M8 (profile against the receiver):** 10 µs per sample for the readout, delay 71 µs; check with `@sec-ch42`.
- **E-M7:** product of two signs; exercise 6 gets its condition.
- **S-U4:** keep the formula, with the sentence on bits. E-U3 in two sentences.
- **S-U2 (aliased line):** say where a line at +25 kHz appears and how weak it is, from your filter.
- **Off-axis field of the coil:** E's Biot-Savart route goes into `test_ch55.py`, written by you, not copied from the review folder.
- **Reference `mri4all2023`:** corrected in `refs.bib` (Slabiak, 2024). Send me the entry for the journal paper of MaRGE (E-H1) as a `.bib` file in `outline/plans/`; I add it.
- **Print:** table 55.7 with records in rows; one line per answer; lessons do not start at the foot of a page where a small change avoids it.
- **Glossary:** done.

## Refused

- Nothing.

## Frame

At most 38 pages (35 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch55-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 55` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Result:** 38 pages; 24 tests; lint, terms, figures, coverage and ledger clean; 0 overflow, 0 lost glyphs. `accept.py` exits with one handover error that is not from this chapter (`ch47` does not publish `fruit_share_measured`).
- **Seven items:** done. (1) loop on a holder, turned only with pulses stopped and gain off (lesson d, exercise 2); limit of the calibration voltage; "no person, not even a hand" in the box, the answer and the scope; box is a list. (2) halves of the record and a record without a pulse come before the phase test. (3) steady wave in the program, order 0, 270, 0, 90, 270, 180, 90, 180. (4) converter raised by 0.1 kHz, peak moves 0.5 kHz (simulated). (5) mean field measured, subtracted by the map program; `@tbl-ch26-sheet`, `@sec-ch27`. (6) 3.9 minutes, all 24 orders in the test. (7) each table of the answer says whether the cable is in.
- **Numbers from the own program:** halves: wave 17/17, water 34/0.6 without noise (E 35/2.4 with noise; mine with noise 35/2.2). Steady wave passes the regular order in 9 %, the irregular one in 0 % (highest 0.50); random phases 0.3 %. Fault table: field 2 % lower, height 1e-4 of the noise. Evening: 48 000 records, 20 hours. Line at +25 kHz: seen at -15 kHz with 13 % of its amplitude. Drift in 64 records: 36 Hz (E 37).
- **Contradiction:** noise of the first evening with the cable. The ruling has about 1.0 step (0.60 x 1.72), but 0.60 belongs to 20 kHz and 1.72 to 40 kHz. In 20 kHz the ratio is 2.22, so 1.3 steps. The text prints 1.3.
- **Handover:** new `steady_wave_share` 0.09, `pulse_phase_order`, `bench_first_evening_noise` 1.3; changed `bringup_order` (receiver noise with 50 ohm before the magnet; coil with tuning, noise and loop; a record without a pulse before the search). The other values did not change.
- **Coil field off the axis:** Biot-Savart sum in `test_ch55.py`, four points, below 5e-4.
- **MaRGE journal paper:** `algarin2024marge` is already in `refs.bib` with the data of E-H1, so no `.bib` file was written; cited beside the preprint.
- **Left out for the page limit:** the three printed program excerpts (the two functions are named instead) and the table of example 2 (now a list). Exercise 8 (two halves) is new. 19F and 23Na are not in the text.
- **Print, still open:** lessons 55.2, 55.5, 55.7 and 55.8 begin with two or three lines at the foot of a page; the table of interfaces and the data table break across pages; «وارسی با راهی دیگر» stands at the foot of its page.
- **Not checked:** nothing on hardware; the journal text of MaRGE; the web edition; the other chapters that read chapter 55; the three reports were not opened again in this round (New York and Valencia follow the expert's reading).
