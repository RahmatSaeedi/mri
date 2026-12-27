# Appendix E: log of the rewrite (24 December 2026)

Files: `appendices/E-reference-designs-bom.qmd`, `companion/appE/` (check program and test). The old text is unchanged in `_first_draft/appendices/`.

## Sources of the values

Handover files of chapters 11, 14, 20, 22 to 27, 29 to 31, 33 to 36, 38, 52 to 55, 64, 65; other values from the text of the
lesson named in the same row. No number comes from chapter 76: it is only linked. No page of the web was opened.
Kind: محاسبه = computed (simulation too), فرض = choice, requirement or teaching assumption, منتشرشده = published.
Values are printed with the digits the lesson itself prints; the handover files have more (88 H for 88.45).

## Removed or corrected from the old text

- Bore 15 to 20 cm, 50 to 100 kg of NdFeB, planar gradient coils, RF "tens to hundreds of W": replaced by the design.
- Extremity imaging as a purpose: removed. The machine is never used on a person.
- Prices ($6 000 to 25 000, no source) and the cost formula: removed. No finished chapter prices a bench part. The one
  price kept is the NbTi wire of chapter 21, with year and source.
- OCRA1/MaRCoS as a recommendation: removed. References to labels that no longer exist: removed.
- Old labels `sec-e-*`, `tbl-e-*`, `eq-e-cost`: nothing outside the file linked to them. New labels: `sec-app-e-*`, `tbl-app-e-*`.

## Disagreements between chapters (for the coordinator)

| Quantity | Values | Used here |
|---|---|---|
| Console output for a bench pulse | 115 mV (ch 40, 20 µT), 113 mV (ch 55, 19.57 µT) | 113, both explained: different pulse, no contradiction |
| Bench deviation on paper | 270 at the opening of ch 26 (before the permeability correction), 290 (287) at its end, 280 in ch 51 | 290 |
| Bench deviation as built, median | 3290 (ch 26, 200 magnets), 3400 (ch 27, 40 magnets), 3390 (ch 51) | 3290 |
| Largest force between parts of the magnet | 610 in the text of ch 26, 614 in its handover and ch 66 | 614 |
| Bench frequency update | 0.3 K without update (ch 20), 1.2 s (ch 27) | both, with their different demands |
| Bench transmitter | 50 W then 2 W (ch 62), 5 W (ch 40), "a few watts" (ch 35); need 0.66 W | 2 W |
| Bench coil resistance | 94 Ω (ch 33), 96 Ω (ch 52) | 94 (chapter 33 derives it) |
| 3 T gradient voltage | 2.05 to 2.17 kV (ch 29), 2.25 to 2.39 kV (ch 31, hot copper and cable) | ch 31 |
| 3 T gradient resistance | 0.104 to 0.113 Ω (ch 29), 0.138 to 0.150 Ω (ch 30, thinner copper) | ch 30 |
| 3 T helium loss and 4 K load | 45 L/day, 0.49 W (ch 10); 98 L/day, 0.96 W (ch 25) | ch 25 |
| 3 T peak RF power | 11.9 kW needed (ch 33), up to 23.4 kW needed and 24 kW ordered (ch 35) | both |
| 3 T hottest gradient spot | 77 °C in the table of ch 30, 80 °C in the handover | not printed |

## Values that need care

- Cube remanence 1.32 to 1.38 T stands only in the handover file of chapter 26 (and its program), not in the printed lesson.
- Holder thickness limit 0.25 mm is an example of chapter 51, not a requirement derived for the field.
- Our own suggestions, not from a lesson: two thermometers on the magnet, comparing them in water, spare cubes and wire,
  the kinds of supplier, and most of the simple arrival checks (batch number, diameter, resistance of a known length).
- The order of steps 1 to 8 and 14 is ours, put together from the lessons; steps 9 to 13, 15 and 16 follow chapter 55.

## Checks

- `python companion/appE/check_appendix.py`: 679 checks, 0 wrong (handover values, kind, number present in the named lesson,
  labels, no price in a table). `pytest companion/appE`: 3 passed, including six planted errors.
- `draft_iso.py E`: 20 pages of appendix, 0 lost characters, 0 overflows. Every page of the appendix seen as an image.

## Not checked

- The numbers in the four parts tables are not compared by the program. Distinctive ones were searched for once in the
  text of the owner chapters; all were there except 1.38 T (see above).
- "Present in the named lesson" shows only that the number occurs there, not that it means the same thing.
- `check_terms`, `check_readability` and `lint_chapter` accept chapter numbers only, so they did not run on this file.
- References print as unresolved in a draft; their final look needs the whole book. No independent review was done.
- Bench magnet frame, gradient amplifier circuit, mean-square monitor and cable filter are not designed in the book.

## Wishes

- Chapter 26: one number for the largest force (610 or 614) and for the deviation on paper.
- Tools: let the three text checkers accept an appendix letter.
- Read this file again when chapter 76 is closed: its parts must not differ from the parts tables here.
