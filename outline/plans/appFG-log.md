# Log of appendices F and G (24 December 2026)

Files: `appendices/G-safety-qa-forms.qmd` (20 tables), `appendices/F-maintenance-repair-templates.qmd` (18 tables).
Nothing else was changed (no glossary, reference, chapter, theme or shared outline file).
The first drafts had 47 labels; no other file linked to them, so all labels are new (`sec-app-f-…`, `tbl-app-g-…`).

**How the blank rows are made.** Raw LaTeX macros at the top of each file (`\formfill` 9 mm, `\formtall` 15 mm,
`\formline` and `\formbreak` thin rules, defined with `\providecommand`); HTML gets `<br/>`. The files are generated from
`_render/scratch-appFG/src/{F,G}.src` with `expand.py`; editing the qmd by hand is also possible.

## Sources, appendix G

| Table or statement | Source |
|---|---|
| Not for people, 530 V at 20 µT | 37-k |
| Before each scan: covers, hands out of the bore, everyone reported; label «به کار نبرید»; temporary measure | 71-b, 71-f |
| Stop chain: every morning, each channel separately; both silent = stop | 62-e, 62-g, 62-j |
| Electrical test after the cabinet was opened | 64-h |
| Frequency retuned before each image | 60-g |
| Who may be near; two trained people; broken cube | 65-l, 63-l, 66-j |
| 0.60 m, 0.66 m, 1.32 m | 26-g |
| Rod pulled with 11 times its weight at 2 cm | 63-l |
| Baseline 20 and 40 days; m ± 3s; k = 0.5s; h = 5s; example 100, 2, 86 | 60-a, 60-b, 60-e, 60-h |
| Alarm day | 60-i |
| Acceptance sheet, eight parts; 300, 251, 20, 94, 413 ppm; 4.2 h | 58-k; three decisions beforehand 59-h; 57-c |
| Five questions, example rows, change form, invalid test | 61-b, 61-c, 61-e, 61-h |
| Risk scales and example numbers | 62-b, 62-h, 62-i, 62-e |
| Zones, screening subjects, MR Conditional conditions, 0.9 mT | 63-h, 63-i, 63-k |
| First action, three buttons, workshop sheet | 66-b, 66-f, 66-j, 65-i; MHRA 2026, ACR 2026 as cited there |

## Sources, appendix F

| Table or statement | Source |
|---|---|
| Questions for a schedule; interval below 11 days (14 − 3) | 68-i, 68-f |
| Bench: stop chain every morning | 62-e |
| Bench: seven quantities daily, map and resolution monthly and after each repair | 60-h |
| Bench: second bottle monthly | 60-k |
| Bench: supply module 10 min, 40 W, 20 K, 20.67 K, 30 K | 69-a, 69-b, 69-e |
| Bench: trend weekly | 69-i |
| Bench: protective conductor | 64-h; no interval in the chapter, so the qualified person decides |
| Bench: magnet and labels; spare part on the shelf | 65-l, 67-i; no interval in the chapters, so the cell says who decides |
| Clinical centre: parts and who works | 68-i (`tbl-ch68-calendar`), 65-j |
| Vent outlet yearly and after strong wind or snow, oxygen monitor yearly | 65 (`tbl-ch65-new`), 68, MHRA 2026 |
| Weekly image test as condition of ACR accreditation | 60-k (`tbl-ch60-programmes`) |
| Six numbers | 68 (`tbl-ch68-daily`) |
| Slope 1.17 ± 0.07 K per week; week 8.7 (8.0 to 9.6); 0.7; 0.9; 6.4 | 69-d, 69-e |
| Stop signs, safe state, prediction table, confirmation | 70-a to 70-d, 70-g, 70-h |
| Touched parts, order of tests, before each pulse | 71-b |
| Old and new part | 71-g |
| Eight fields | 71-h |
| Temporary measure and list where none is allowed | 71-f |
| Three questions, three decisions, no return after unexplained heat, shock, burn, smell or tripped protection | 71-a |
| Handover of a clinical machine, eight rows | 71-b (`tbl-ch71-clinic`) |

The reading 47 − 22 = 25 K in the reading log is invented by me and marked «ساختگی».

**Comparison with chapter 71** as it stood on 24 December 2026, 17:43 (last change `_71-f-temporary.qmd`): the eight
fields agree in number, order and content with 71-h and with `entry_fields` in `companion/ch71/expected/handover.json`;
the clinical table, the temporary measure, the decisions and the order of tests agree with 71-b, 71-f and 71-a.
`handover.json` puts "release by whom" in field 8, 71-h does not name it there; the form has it. If 71 changes again,
compare these places.

## Disagreements between chapters

1. 71 (and in part 64) uses «دستورکار» and «لوله خروج گاز»; the glossary, 65 and 68 use «رویه» and «لوله تخلیه گاز».
   The appendices use the second pair.
2. Frequency against temperature: 2555 Hz per °C in 60, about 2.6 kHz in 68. This is rounding. Not used in the forms.
3. Failure of the supply module: "35 K" in 69-a, "35 to 37 K" in 69-e (three modules). Not used in the forms.
4. Alarm limit (60, 69-b) and action limit (69-e) are different things. Both forms say so.
5. 0.9 and 0.5 mT: 63 explains the two. G gives both distances for the bench magnet.
6. 62 has only an example risk scale and no acceptance criterion. The form says that the maker writes it.

## Checks

- Isolated render of each file, `check_overflow.py`: see the last line of this section.
- Every page viewed as an image; repaired: page breaks before forms, a split fill-in line, a one-row table start.
- All `@sec`, `@tbl` and `@fig` labels exist in `chapters/` or `appendices/`.
- No ezafe marks, no Arabic ي or ك, no per cent sign beside Latin digits.
- pandoc to HTML: 20 and 18 tables, no left-over LaTeX macro.

Last render: G 19 pages, F 15 pages (without the 6 preface pages); 0 overflows, 0 lost characters in both.

## Not checked

- The whole book (numbers of links show as `?@…` in the isolated render), and the page breaks there.
- The HTML site in a browser: only the pandoc conversion.
- `lint_chapter.py` and `check_terms.py` accept chapter numbers only; terms were compared by hand.
- No reader has filled the forms by hand; row height is 9 or 15 mm by construction.
- The forms were not compared with the form of a real centre or with a maker's schedule.
- MHRA and ACR texts were not read again; the appendices repeat what 60, 63, 65 and 66 say.

## Wishes for the coordinator

- Chapter 71: «لوله خروج گاز» to «لوله تخلیه گاز»; name «اجازه استفاده» in field 8 of 71-h, as in `handover.json`.
- Let `lint_chapter.py` and `check_terms.py` accept appendices.
