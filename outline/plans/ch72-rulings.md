# Chapter 72: rulings for round two

Sources: ch72-review-expert.md (E), ch72-review-student.md (S), ch72-review-language.md (L). Everything not named here: do as the reviewer writes. If two texts for one place compete, the wording of L wins unless the fact in it is contradicted by E.

## Ten biggest items
1. **Safety at the end of life (E M1, M7; S M5, M6; L M12, M13, M14, M15, W8, U14).** Certificate with FIVE statements (field, vessel warm or cold with gas path, mains and water off and capacitors measured, gas under pressure, ready for transport); self-test and exercises follow. New paragraph on substances (beryllium oxide, nickel phantoms, PCB, batteries, refrigerant). Permanent magnet: "do not open it at the end of its life; it goes whole, declared" (S M5), then why. Every sentence of duty forbids or names who must act.
2. **Which revision ends (E W2).** The thirteen-year-old scanner is the oldest revision of the model; its computer and gradient coil differ. The condition "same revision" in lesson j then has a real meaning.
3. **The bold answer (E M3, L M3, L M4).** Four parts are firm: 19 units, 899 h. With the counted rates the next 25 units go to the RF module: 44 units, on average 1077 h less, about 1040 with the way to the store. Fifth part sensitive. The same in answer, key idea, summary. First sentence of the lesson: S section 1 (many readers have the five parts from the first page; the lessons tell which are firm and why).
4. **The "highest price" rule (E M4)** goes on with what still fits: 45 units, 440 h. Text, table, figure, handover, test.
5. **Robustness (E M9, M10, U1; S V3).** New rows: one failure event in five takes two parts; price of the RF module 27; range of the 66 percent with other starting assumptions. "More than 35 percent".
6. **Last order (E W6, M5; L W3, W4, W5, M7; S W2, M3).** A separate supposition ("suppose a letter comes"): it is NOT in the 45-unit purchase, where the board is still made and takes 672 h; if the order is given, 8 units are free and the other four parts stay. Six adapters, 90 units (E U5 is thereby settled). Failures on the shelf counted: 77 percent for six, 11 for 95 percent. Eight machines, with one clause on what changes when one goes.
7. **«اغلب» beside 37 and 35 percent (S W1, W2; L W2, W3)**; key idea a: "if", not "only if" (L W1).
8. **Shortage (S U1, U2; L M1).** The state is «کمبود»; hours are «ساعت‌های انتظار باقی‌مانده» with H0 minus G1 at the first use. The approximation mu squared over 2 stands in lesson b.
9. **Air and law (E W1, W3, W4, W5, M2, M6, U3; L M15).** 4.5 m for the American rule, 4.6 m for the international one, "more than twenty times" (chapter 26 is corrected by me). The array: below the ban, above the second line, so it is declared; a number is not a permission. Iran: regulation of 1 Dey 1397, articles 47 and 48, key `iran1397regulation`. No sentence on a helium shortage in 2026 unless you open a source for it.
10. **Poisson.** Chapter 6 does NOT teach it. Lesson b introduces it in bold with two sentences on where it comes from (many short intervals, small chance in each), the derivation of exp(-mu) goes to the derivations; the reference to chapter 6 disappears. Chapter 75 now refers to you.

## Decisions
- Title stays. Headings as in L's table. «عمر انبار» becomes «عمر قطعه در انبار» everywhere (glossary changed). The studio proposals get numbers 1 to 8 (L U15), S U9 and S section 4: a defended different assumption that is worked out correctly gets full marks.
- Fan: L M8 (why not beside each machine) and S M2 (the 45th unit buys a second fan kept in one centre, about 4 h a year); L M10 fits that wording.
- Table controller in figure `answer`: hatched bar as S M4. Lesson d: L M6.
- Whose machines: L M5. The group only checks the calculation.
- Figure `visit`: two time bars from one start (S section 7) with both branches and their percentages (L W10). Figure `air`: S section 7 with E's distances. Figure `area`: S V5, labels as L print.
- E M8, M11, U2, U4, U6, wishes 1, 2, 4: in. S V2 (another number for the cold head), V4, section 3 point 1 (how to choose w): in, one sentence each.
- S exercise 72.4: target 90 percent. L M17: in.
- Cut for length, in this order: example 72.2 (filters), code listing, IEC 63077 paragraph to one clause.
- References: `iran1397regulation` exists. New ones as .bib in `_render/`.

## Refused
- S's remark that the pump of 72.3 gives the answer away: a worked first case is needed.
- E's title-like additions to law beyond one row each. No legal advice.

## Frame
At most 37 pages. At most 4 processes, `MRI_JOBS=3`. Order: program, tests, handover; figures; text; log. Do not touch glossary, shared files, other chapters, git; no agents; no private data in web requests. If the calculation contradicts a ruling, follow the calculation and report both numbers. Read all key ideas, headings and captions alone at the end. `accept.py 72` in the background, view every page, log at the end of this file. Final message under 250 words: old and new values of the handover, what was not done, what was not checked.

## Log of round two (writer, 2026-12-24)

**Handover, old -> new.** `shelf_saving`: chosen five 1077 (same), most failures 609 (same), highest price **107 -> 440**, no stock 1301 (same). `last_order_boards`: 6 and 10 (same), new entry "rate from two failures, stored boards fail" **11**. New key `firm_parts` (fan, supply, pump, control board; price 19; 899 h). `shelf_choice`, `repair_pays_from_years` 1.7, `scanner_copper_mass` 2900 unchanged.

**Calculation against a ruling.** Range of the 66 per cent with other starting assumptions: ruling 49 to 77, my program 49 (one failure added) to 79 (0.02 added). Printed: "from half to nearly four fifths". With one event in five that takes two parts, the best purchase is second fan, supply and pump with the coil (932 h); the five parts give 900 h. All other numbers of the reviews were reproduced (77 and 11 boards, 91, 7, 9; 1004 h at price 27; 0.18 a year; 333 against 449 h; 192 and 193 at 10 per cent; 24 and 23 limits, 13 m; array 0.52 microtesla at 2.1 m).

**Done.** All ten biggest items, the decisions, headings, numbered studio proposals, figures visit (two time bars), air, answer, area, pool, map, end; five statements of the certificate; substances. Twelve tests (two new: pairs, last order by events). Three references added (`dti_msn646beryllia`, `iata2008pi953`, `ep2025_0385crma`), each opened today.

**Cut for length, beyond the ruled order (39 -> 37 pages).** After example 72.2, the listing and IEC 63077: exercises 1 and 7 of round one (they repeated lesson a and self-test e), the 25.3 psi figure for helium vessels, one check line and one repeated line in the derivations, the bash block. Six exercises remain. Seven figures (air, answer, area, copies, few, last, repair), `end` and `map` were made lower, with the same content.

**Not done.** Student V6 (table for the filter example): the example is gone. Tables 72.6 and 72.9 break over a page, with repeated heads. Exercise with 90 per cent: four boards, and two to buy after one machine leaves.

**Not checked.** Current IATA and ICAO texts (sold; 2008 reprint read); whether the EU act on the magnet label exists; articles 47 and 48 of the Iranian regulation were taken from the expert review and the note of the reference, not reopened; the MHRA lines on PCB and nickel, and 49 CFR 173.21 and 173.320, only from the text copies of the reviews; web edition not viewed.
