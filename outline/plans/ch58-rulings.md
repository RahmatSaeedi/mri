# Chapter 58: rulings of the coordinator (2026-12-24)

Sources: `ch58-review-student.md` (S), `ch58-review-expert.md` (E), `ch58-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, measurements and sources after E, wording after L. The expert's own calculation gives -3.38 % and 154.13 mm; the puzzle stays. A number in a proposed sentence comes from your own program before it is printed.

## The eight biggest items

1. **Safety (S-M2, M3; E-M3, M7; L-W4 to W7, M8, M9, M19).** All of them. The outside resistor AND the voltmeter leads: connected and removed only by service staff trained for that device, amplifier off, isolated, locked, discharged, voltage measured; four wires, at the earthed end, closed box, contact and heat at 14 A named. The sparking connection: a calculation on paper; a real test ends at the first sign. No touching between pulses either. The sheet is tried out by reading it. Deliberate faults only in simulation or on a circuit built for it.
2. **The answer names the reason (L-M5).** Opening, answer and summary: which test, WHY it did not show the fault (first minute; and the monitor shares the resistor), what changes. The map box names no test (S-U2, L-M1).
3. **Four errors of fact (E-W1 to W4).** 7680 rows per scan; 18 pulses, 67 periods, 80 s; the range "2500 to 4200 s" goes, chapter 26's assumption and the factor for twice the heat exchange stay (own calculation); the receiver is late against the gradient, not the whole row. Change program and test too.
4. **Which amplifier (E-M1, U3).** The simple sense resistor is that of a small bench amplifier; the clinical current sensor of Ch 31 drifts far less. Sign of the coefficient: plus or minus.
5. **What 0.6 % contains (E-M2, S-U3, U4).** The budget row becomes «تغییر بزرگی گرادیان پس از کالیبراسیون»; the current test measures the change only; the error of the calibration itself has its own share or is named as missing, and the key idea on the budget is brought into line. The 0.2 % is named as an assumption with its parts. One quantity in the sheet: deviation from the command, or change; not both.
6. **Two ways to a limit (S-M4, M5; L-M6, W2).** Join them: the image gives «حد بخش», the two groups show whether the quantity can separate at all. Three uses of "1 %" are kept apart. "A tighter limit and more repeats do not help" holds for the OLD test, and the sentence says so.
7. **False key ideas (L-W2, W3, W8, M10 to M13).** Each is tested against every table of its lesson before you print it.
8. **Simulation or bench (L-M4).** The sentence of L at the end of the opening; the lessons may then stay in the present tense.

## Decisions

- **Title:** «آزمون زیرسامانه‌ها: حد پذیرش، شرط و ابزار آزمون» (`chapters.yml` done; change the main file). Lesson headings after L's table.
- **Terms:** L's additions are binding, also for 59 to 61. «خواسته» for the demand; `glossary` done (four definitions, two new rows).
- **S-M1 (sheet of the magnet):** waiting time as a number, temperatures at both ends, interval of the readings.
- **S-U1 (magnet as a suspect in the opening):** the opening may leave the magnet open, but does not claim that it is excluded; the reversal in the answer excludes it, and says so.
- **S-W1:** use one consistent rounding; follow your program.
- **S-U6:** 50 mT stands at the first ppm.
- **E-M4, M5, M6, M8, U1, U2, U4, U5:** accepted, short. E-M8: the slow drift is ADNI's fact; its cause is not given there.
- **E-X1, X2, X3, X4:** accepted, one clause or one line each. X3 answers L's question on the guard band.
- **Lesson 58.11 (least missed by S):** it stays supplementary and becomes shorter, if you find what to cut.
- Chapter 59 is being written now and will read your handover: tell me every published value that changes.

## Refused

- Nothing.

## Frame

At most 38 pages. Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch58-*'`), its ledger; no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 58` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Program:** `share_outside` with three spreads (8.4, 1.1 and 37.5 %); 7680 rows and 225 s; 18 pulses, 67 periods, 80 s; doubled heat exchange: 2235 s, factor 3.2; coefficient -1400 ppm/K: 165.3 mm; the other axis, warm: mean 159.6 mm (a wrong clock would give 154.6); cable loss 9.1 V; gain low at half level: ratio 0.955; 0.2 % split into 0.15 and 0.13 % (assumed). Ten tests. No published value changed.
- **Figures:** map (no test named, terms), scene (tunnel axis), ruler (order, numbers), loop (sense resistor, closed box), groups (both limits as numbers).
- **Text:** title, headings after L's table, all safety texts, answer with the reason in opening, answer and summary; key ideas a, b, c, d, f, g, h, i, j; two exercises' wording and one new exercise (sheet for the preamplifier); every answer on its own line; table 58.5 split in two.
- **Lesson 58.11:** two rows cut (centre field: example 58.1; shape of the gradient: lesson 58.3), two notes moved out of the cells.
- **Own decisions:** S-W1: 0.535 ppm/s, 64 ppm. L-W2: key idea c kept as L wrote it; the last clause of key idea i now says "does not replace this", since a tighter limit does lower false acceptance in table 58.5. E-U5 and L-M19 joined: the turned phantom is in the simulation and the other axis is warmed first.
- **Not done:** more space between table rows (L, print 5) needs a shared style; cells were shortened instead. Sources were not opened again; the wording on ILAC-G8, ADNI and the signs of the data sheets follows E.
