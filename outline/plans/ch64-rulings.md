# Chapter 64: rulings of the coordinator (2026-12-24)

Sources: `ch64-review-student.md` (S), `ch64-review-expert.md` (E), `ch64-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics, standards and safety after E, wording after L. The puzzle was recalculated independently and stays. In this chapter a wrong sentence can kill: when in doubt, the more careful one.

## The seven biggest items

1. **The capacitor bank (E-W1, S-M1).** Each bank has its own supply: say so (chapter 31 now says it too). Then the other circuit as the warning: one supply across the two ends, the open half climbs to about 2600 V and stays. Your program calculates both cases, a test holds both. Figure, table, example 3, self-test, ledger as E wrote.
2. **Sentences that read as an order or an accepted practice (L-W2, W3; S-M5, U8).** "In the calculation we assume"; shorting a capacitor with a wire is not described as something one does.
3. **Verdicts of harmlessness (S-M2, L-M3, M4, M5, M22, W11; E-M1).** 115 V "not a great danger", "usually harmless", "direct current is better": out or rewritten as the reviewers propose. The label in the zones figure: «معمولاً بدون آسیب ماندگار؛ نه بی‌خطر», with the note on the heart.
4. **First aid (E-M2, L-M6).** E's box, after opening both named guides yourself; what no opened guide says does not go in. Do not touch the person first of all.
5. **Making dead (E-W3, S 7, L-M16).** Earthing and short-circuiting for capacitors, neighbouring live parts; a second person and the maker's instruction as in chapter 31. An explanation, never an instruction to the reader.
6. **Both switches at 343 A (E-M3, S-M3).** Both must act within 40 ms or less; no order of the two printed. L-W8, M12, M13 with it.
7. **Where is the break (L-W1, W4, W6, M10, M11; E-U1 to U3).** «قطع», not «پاره»; first "between the socket and the enclosure", "inside" only after the clue; E's three additions to the opening (no other cable, no test after the repair, tester that does not trip the switch); which network.

## Decisions

- **Title:** «ایمنی برقی دستگاه: برق‌گرفتگی، اتصال زمین و انرژی ذخیره‌شده» (`chapters.yml` done; change the main file).
- **Words:** «رسانای حفاظتی», once with «که در @sec-ch52 سیم اتصال زمین حفاظتی نامیده شد» and «برق‌کارها: سیم ارت»; «عایق پایه»; «جریان مستقیم» (once: «که برق‌کارها جریان یکسو می‌نامند»); «هسته» for the iron ring; «انرژی ذخیره‌شده». L-table binding; glossary done.
- **Dielectric absorption (E-W2, S-M4):** E's text, no number for this bank.
- **k = 115 (E-W4); 0.2 s in TT (E-M4); 92 to 138 V (E-M5); shielded room (E-M6); equipotential bonding (E-M7); 15 mA (E-M8); H1 to H4; U4:** accepted. The practice of bonding: an opened source, or marked as what we have not read.
- **S-U1, U2:** half C U squared and the discharge law before the table; why 0.34 mA twice, explained in the lesson.
- **Leakage limits:** you were right; the facts file is corrected.
- **References:** Chemi-Con and the two first aid guides through `add_ref.py`, each opened by you.
- **L-P1 (343 A printed at the neutral):** correct the figure.
- **Dense paragraph (your own remark):** split it.

## Refused

- Nothing.

## Frame

At most 37 pages (33 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch64-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 64` in the background, look at every page, write a log below this line, final message under 250 words.

## Log, round two (writer, 2026-12-24)

- **Program.** `bank_one_supply` (closed form) and `one_supply_steps` (step by step) agree: 2122/478 V after 2 min, 2493/107 after 5, 2591/9 after 10; 81 kJ stay. Own supplies: 1300 V and 20 kJ, 25 V at 237 s. k 115: 1.89 and 0.94 mm2, 0.25 s. Tolerance 20 %: 92 to 138 V. 15 tests. New handover key `bank_half_voltage_one_supply_resistor_failure` (a warning case, not the design). No calculation contradicted a ruling.
- **Figures.** Loop without currents and voltages; answer with four states (1 healthy, 2 insulation, 3 our cabinet, 4 both), so the numbers of the states in text and exercises moved by one; scale: "1 of 100 feel it" at 0.5 mA, let-go as a bar 6 to 22 mA; zones, bank, residual, direct, scene, map relabelled.
- **First aid box.** Opened: St John Ambulance, Electrical Safety First. "Everyone should be examined" is in neither: it stands on the DOE handbook (2.12.5 and delayed effects). Defibrillator not into the magnet room: MHRA 4.4.2.
- **Bonding (E-M7).** Only the terminal and conductor are in the opened IEC 60601-1 copy (definition, 8.6.7); the rationale says most countries have no such facilities, so the text says "in some places of treatment"; the installation standard is marked as not read.
- **Thermal part of the breaker (L-U7).** No opened source gave times: the text says "with delay", without numbers.
- **Added beyond the rulings.** The table of switches against six dangers has two columns (the two switches); protective conductor, insulation and isolation are named in its caption.
- **To stay at 37 pages.** Two code listings (leakage, bank) are no longer printed; figures a little smaller. IEC 60601-1 edition 4: forecast 6 April 2029 from the IEC page, instead of the Intertek reference.
- **For the coordinator.** Notes of two shared references should name the sections used here: `mhra2026mri` 4.4.2 and 4.4.3; `iec60601_1_2005` 8.1, 8.6.7, 8.7.3, table 3 and the leakage rationale. IEC as short author for `iec60601_1_2005`, `iec60601_1_2020`, `iec60601_1_2_2020`, `iec61010_1_2017` (not my entries).
- **Not checked.** Full text of the standards; the web edition; other chapters that may cite "state 2" or the old title.
