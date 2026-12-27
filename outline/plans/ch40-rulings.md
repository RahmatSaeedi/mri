# Chapter 40: rulings of the coordinator (2026-12-24)

Sources: `ch40-review-student.md` (S), `ch40-review-expert.md` (E), `ch40-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The five biggest items

1. **The voltage doubles at the open end of the attenuator (E-W1, S-W1, S-M1, L-W1, L-U16).** This is the one story, everywhere: scene, lesson, `ch40-load`, key idea, summary, example, exercises, derivation 1, provenance A-840. The board of the group stays the 14-bit board of the first generation; its output resistance is a few to about 13 ohm near 2 MHz (maker's plots, which disagree with each other: say so). The lesson shows the direct measurement at 50 ohm first, then the end of the attenuator at 50 ohm and 1 megohm. The program solves the circuit for source resistances of 0, 13 and 50 ohm and publishes E's table; a test holds 1.98 to 2.00 behind the attenuator. The Nexus warning is a real case: use it, with its source opened by yourself.
2. **Eight tests, not seven (E-M2, S-M2, S-U4).** New test «خروجی‌های آهسته» as E wrote it: gradient axis, sign, volts per number, time against the pulse, gain signal 20 µs before and after the pulse; add the offset voltage at zero (S). Rows for these faults in `ch40-tests`. Every row of the needs table then points to its test, or the text says that it has none. The drift of the gradient output over an hour is named as not tested, unless one sentence covers it.
3. **What each test can really show (E-M3, E-M7, S-U1, S-M4, S-U3).** Strong then weak: a tenth of the range, so not overload. Sign: scope started by the gain signal, pulse from phase zero. Known generator: its own paragraph with the number (-20 dBm = 31.6 mV peak in 50 ohm). One limit for weak after strong, the same in text and program: the bench value with a stated margin, never 287 µs. Slope: below 0.1 rad over the longest scan.
4. **The terminator of the receiver (E-M1, S-M3, L-M11, S-U2).** It exists since chapter 36: say so where the gains are calculated, and in the answer why it was missing on the bench. The terminated input is a condition of every dBm number. Give 9.7 dB its reason and -129.7 dBm its name.
5. **No sentence that permits or proves (L-W3, W4, M1 to M5, M8, M9; E-S4).** The new question of L-M1 in both places. Hadi does ALL remaining tests before the amplifier is connected again, and the stop line of chapter 38 is tested first. A failed switch-on test is followed by "do not connect".

## Decisions

- **Title and goals** in `outline/chapters.yml` are done: the first signal belongs to chapter 55. Check that the chapter's own list of goals agrees.
- **The catalogue (S-4, S-5, S-U5, S-U6, S-H1, E-M4 to M6, E-S1, E-S2, E-U2, E-U3).** One place for the projects, shorter and more useful: clock and board, channels, licence, last change of the main branch with its date, border between computer and board (E-S1: chapter 41 promises it). Adelpha goes; the 4-receiver paper comes in one sentence as an abstract only. After it one short paragraph collects the three exclusions and says which console Hadi runs and why. One sentence says that the table cannot decide for another field unless the reader enters the highest frequency and the number of inputs; add these two rows. The open installation issue is told as what the page showed on its date, without names of persons.
- **Published numbers (E-M5, L-M17):** quantity, whole and condition of each percentage.
- **Battery (E-U1, L-S1):** E's version, 0.5 V with two resistors, measured by a multimeter.
- **Order inside the lesson on gain (S-density, S-H3):** figure first, then the numbers; -61.4 dBm in the question (S). «کمی بریده می‌شود», 0.6 dB (E-4); the rule with 3 dB of reserve excludes 60 dB.
- **Example 40.2 (S-H2):** new fault, amplitude that flattens near 0.8 of the range; the reader separates it from the wrap-around.
- **Programme lesson (S-M5):** says that it is for the 16-bit board.
- **Gradient board (E-S3, L-M14):** current AND voltage. A supply of 25 V leaves nothing for the drop in the output stage at 24 V: say it so, do not claim that 24 exceeds 25. The board's own temperature statement goes beside the 10 µV.
- **Clock (E-S5):** a counter with a known reference. A number for ordinary oscilloscopes only from a data sheet that you open; else without a number.
- **References:** entered by me: `ltc2185` 2011, `gpafhdo2023` with both licences, `margerepo2026` author, new `algarin2024marge` (record only) and `wang2025marcos4rx` (record only). Do not write "the paper shows" for the last two.
- **Terms (L-table, L-M12 to M16, U1 to U17):** accepted. «مصرف‌کننده» and «سطح خروجی» have glossary rows now (first chapter 40): introduce both. Chapters 34, 35 and 38 now say «مقاومت ۵۰ اهمی».
- **S-W and L-WISH:** accepted, S2 of L in one sentence.

## Refused

- E's alternative of a second-generation board; S-H4 (a caption that announces a later part gives the answer away: draw the attenuator with its two ends clearly, no more).

## Frame

At most 36 pages (33 now); eight main lessons plus the supplementary one are enough if the projects shrink into one. Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch40-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 40` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of the writer, round two (2026-12-24)

**Done.** All five items and all decisions. Program: circuit with source 0, 13, 13j and 50 ohm (`pad`, `open_ratio`), eight tests and 14 faults, limits, flattened output; 14 tests, second route by series and parallel resistors. New handover keys: `pad_open_ratio`, `direct_open_ratio`, `desk_first_sample_limit`; `desk_tests` has `slow`. Figures `load` and `tests` new, `map`, `loop`, `needs`, `gain` changed; the dots of `tests` were compared with the program. Lessons d and e merged (round-one file kept in `_render/scratch-ch40/`). Chapter 39: its prediction of the instants is named in the loop lesson, for its own circuit only, "simulated, on no chip".

**Calculation against rulings or reviews.**
- The factor behind the attenuator is 1.980 (0 ohm), 1.988 (13), 1.983 (13j), 2.000 (50). If Hadi adjusts until the number is exactly 115, the amplifier gets 57.4 to 58.0 mV; printed 57 with "a factor of two within 1 %" in the data section.
- GPA-FHDO: E says that 14 and 15 V fit under 25 V. The board's own recipe is coil + 10 V + 5 V margin: 29 and 30 V. Without the margin 24 and 25 V. Printed: "only without reserve".
- The 1 % of GPA-FHDO is for 2 A and a chip that warms from 20 to 160 C: printed with this condition.
- Weak after strong: 160 us + 50 us (one sample of the image) = 210 us, own choice. Offset after correction below 0.9 mV (0.1 rad in 6 ms), own choice.
- Ordinary oscilloscope clocks: no data sheet opened, so no number.

**Opened again by me:** maker's pages of the outputs of both generations (3 and 13 ohm read from the two plots), Nexus hardware page and loopback test, issues 19, 20, 23 of marcos_extras, branch `mimo`, GPA-FHDO documentation, OCRA server source (border computer/board).

**For the coordinator.**
- `redpitaya_stemlab`: note should also name the output page `ORIG_GEN/measurements/STEMlab-125-14/fast_analog_outputs.html` and the comparison on the Gen 2 page.
- The issues are in marcos_extras, cited here by `marcosclient2026`; its note should name issue 23 and the branch `mimo`.
- `gpafhdo2023`: note should name the documentation (maximum ratings, power supply, measured performance).
- Chapter 41 promises "computer against counter": now in `sec-ch40-d-open`, first table.

**Not checked.** No hardware, no foreign program run. Full texts of MaRGE and of the 4-receiver paper not opened. The OCRA border comes from one of its server programs (`relax_server.c`). Kept short or left out: E's quotation "Not intended for medical use".
