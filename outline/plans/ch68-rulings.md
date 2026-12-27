# Chapter 68: rulings of the coordinator (2026-12-24)

Sources: `ch68-review-student.md` (S), `ch68-review-expert.md` (E), `ch68-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: reliability, cryogenics, sources after E, wording after L. The model and the puzzle are right and stay. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **The tank of the story (E-W1, S-M1, L-M5).** At 70 per cent 550 L are usable: 5.6 days, and the part from the factory comes too late. Row for the full tank and row for 70 per cent; the consequence with it (the maker brings the current down in time; level = time left, not health of the cooler). Summary, figure `wait`, self-test 2 and L-W11 follow.
2. **What nobody checks (E-W2, W3, M7, S5, 10; L-M1).** Vent line and oxygen monitor belong to the centre, with a named person and a date; the emergency magnet-off unit is tested by the maker without pressing the button; rows for power-off, door switches, backup supply of alarms, cooling water, electrical safety (pointer to 64); a column «چه کسی». The first question of the decision figure is harm or a fixed interval. **So the figure has four questions again**: L-W6 falls away, wherever a number stands it must agree with the figure.
3. **Order of the signs (E-M1, S-M4, L-M12, U7).** Heater, pressure, level. The row on pressure names ice in the way out and says that nobody waits for a second reading; pointer to 65.
4. **Published warning time (E-W4, M2).** The patent of 2009 comes in as an example of a model (open it, `add_ref.py`). The reason for 0.2 W is the 16 days, not the 34.
5. **Scattered warning times (E-M3; L-W8, M8).** Table and key idea: from the shortest plausible warning time.
6. **Log and count (L-W1, S-M2, S-M3, L-W12).** The follow-on failure is written under the name of the same board; what is missing in the log is the installation day or the number of the machine: with it, successive dates give lives; "equal" is said of the board's own failures.
7. **Rate (L-W4, W5; E-U2).** Failures in an interval over the time worked in that interval; the gain is zero or negative.
8. **Age or fixed date (E-M4).** «در یک‌سالگی»; the 36.3 against 34.4 in two sentences; hours of running as the unit of age.
9. **Warnings (L-W2, W3, M2, M3, M4).** All, with L's sentences.
10. **Published counts (E-M5, M6, M8, S1, S4; S2).** 52 h without the shared unit; the reason of the two alarm times is ours; helium after AP, without USGS; Nowlan's second sentence; interval of the larger cold head.

## Decisions

- **Title:** «نگه‌داری پیشگیرانه: سن تعویض، فاصله بازدید و نگه‌داری سردساز» (`chapters.yml` done; change the main file). Lesson headings after L; that of i becomes «چهار پرسش برای هر قطعه».
- **Terms:** L's additions are binding for 68 to 72. L's wish to say "maintenance after failure" and "reliability" once: accepted.
- **Wang 2010:** cite it only if you can open the abstract at the publisher, PubMed or another record; otherwise leave it out and say so in the log. No quotation by way of a search engine. The two studies E read only as abstracts stay out.
- **Life of cold heads, "4 to 5 years":** E's sentence with its warning on the source.
- **S-U1, U2, U3; E-U1, U3:** the mean stay of 9.4 months and the model are named where the numbers first stand; E's table on 5 to 30 failures as two sentences, not as a table.
- **E-S3:** one clause.
- **Glossary:** done (seven definitions, two new rows).

## Refused

- L-W6 ("three questions"), because of item 2.

## Frame

At most 37 pages (35 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch68-*'`), its ledger; new references only through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 68` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Program:** new functions for exchange at a fixed date, scattered warning times and recognising a rising rate; two new tests (11 pass). New handover keys `hold_days_level_70` = 5.6 days, `yearly_date_hours` = pump 10.5, board 36.2. No earlier value changed; notes of `yearly_exchange_*` now say "at the age of 12 months", note and source of `cold_head_maker_interval` name two coolers.
- **Figures:** new `ch68-dates`; changed `record`, `scene`, `map`, `best`, `split`, `plans`, `heater`, `wait`, `choice`.
- **Text:** all lessons, examples and closing changed after the three reviews and the rulings. «مرز اقدام» became «حد اقدام» (coordinator's addition), with "not a safety limit" in the sentence.
- **References added:** `chan2009cooler`, `shi2026rde418` (both opened), `wang2010ebm` (abstract only, read in the OpenAlex record; the text says so).
- **Calculation against review:** board exchanged at a fixed date 36.2 h, not 36.3; best age for a real mean life of 12 months 6.4 months, not 6.5. The text has our values.
- **Length:** the first version had 39 pages. Six displayed formulas went into the line (28.1 h among them) and twelve figures were made narrower; now 37.
- **Not checked:** the whole-book build (in the single-chapter render, links to other chapters stay unresolved), the HTML page, full text of Wang 2010.
