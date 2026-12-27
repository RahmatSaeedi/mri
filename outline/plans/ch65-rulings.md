# Chapter 65: rulings of the coordinator (2026-12-24)

Sources: `ch65-review-student.md` (S), `ch65-review-expert.md` (E), `ch65-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics after E, wording after L. The answer was reproduced with an independent program (6.46 kg, 3.5 per cent, 39 m3, 15.9 per cent) and stays. Numbers in proposed sentences are calculated by your program before they are printed.

## The seven biggest items

1. **People (S-U1, L-M2, M3, M4, M8, M10; E-M5, M6).** "Everybody" includes the patient in the bore, a child and those who cannot walk. The final decision lists the same signs as the box, with the oxygen alarm. The button: E-M5's text (helium is no reason to press it, and no reason to hold back when life or limb is in danger from the field), then one sentence of S-U1: who decides and rescues is written and practised by the centre beforehand. In agreement with chapter 24, lesson j, and the rulings of 63.
2. **The door (S-M4, E-M6).** E's paragraph, with the numbers from your program; recall chapter 24 (0.2 kPa, 400 N) and 54. New row in the report table.
3. **Bending down (S-M1, L-W1, E-U3).** The wrong half of Hadi's sentence is called wrong first; then: bend while leaving, as the guidance says; no height is safe, bending does not permit staying.
4. **The pressure peak (E-M1, W2, M9, U4).** 80 kPa belongs to one formula used outside its range: print the range 50 to 80 and "not after the largest flow" as the result; "3 s before" only as the value of that one calculation. Calculate the weaker heating in your own program and publish the range in the handover. Say that 129 kPa above the atmosphere lies at the critical pressure. Chapters 24, 25 and 28 already have their sentences from me and point to `sec-ch65-c-warm`: keep this label.
5. **The jet and the layers (S-M2, E-M2, M3, M4; L-M5).** Same geometry in both figures; the direction of the opening is an assumption and is said; the decay constant of an opening in a pipe wall (0.31) or both; the omitted third CERN test with the reason why it does not calm; the row of still air is a limit of the calculation. Recalculate the times and the reach. If the order ceiling, nose, floor depends on the direction, the answer says so.
6. **The oxygen monitor (E-W1, L-M23).** The wrong source goes; Mahoney 2001 in its place (open it yourself). Both rules with their numbers. Delete `oldham2004sensors` by naming it in your log; I remove the entry.
7. **Blocked outlet (S-W1, L-M15, W3, S-U7).** The tree stays; the text says that in reality a blocked pipe can open a sound joint; the Scottish cause only as far as the source goes. "30 per cent of the outlet covered" everywhere, never «نیمه‌گرفته».

## Decisions

- **Title:** «ایمنی آهنربا و هلیوم سرد: کوئنچ، لوله تخلیه گاز و کمبود اکسیژن» (L; `chapters.yml` done; change the main file).
- **20 mT is not zero (S-M5):** S's sentence. **Bench magnet (S-M3, E-M8, L-W8):** both magnets at the 0.5 mT line: 0.66 and 1.32 m. **Test of the unit (E-M7):** accepted, with the new source.
- **The caught finger (S-U3):** S's sentence, 66 gets the rest.
- **SLAC paragraph (S-V1, L-M22):** shorten to one sentence with E-V4 and L's warning, or remove it with its table row; not a box.
- **Comparison with the maker (S: densest page):** two or three sentences with E-W2; the details go to the data section.
- **S-V4, S-U2, U4, U5, U6, U8; E-U1, U2, V1, V2, V3, V5, V6; L all others:** accepted.
- **Glossary:** done («اتصال نارسانای لوله», «گذار از چقرمگی به شکنندگی», «فشار دینامیکی», quench pipe). «سیم قطع‌شده», not «سیم پاره».
- **FDA in the citation:** repaired in `refs.bib` by me.

## Refused

- L's alternative to leave «سیم پاره»: no. Nothing else.

## Frame

At most 41 pages (39 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch65-*'`), its ledger; new references through `tools/add_ref.py`; no glossary, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 65` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of the writer, round two (2026-12-24)

**Result:** 41 pages, 12 tests, 10 figures. `accept.py 65`: every chapter-65 check exit 0; the book-wide handover check exits 1 because of chapter 47 (`test_ch47.py:100` reads `fruit_share_measured`, which ch47 does not publish), not touched by me.

**Coordinator, please:** remove `oldham2004sensors` from `refs.bib` (no longer cited here). New: `mahoney2001helium`, `ge2015mru` (both opened). New handover keys: `vent_peak_pressure_low` 53, `story_leaked_mass_high` 7.4, `story_time_18_nose_down` 10, `jet_reach_18` 8.7, `sensor_reading_error_level_measured` 17.9.

**The seven items**
1. People: box, lesson f, button, decision, summary, key idea.
2. Door: paragraph in f, row in the report table, row in the summary, clause at the fault tree.
3. Bending: wrong half of the sentence first; then bend while leaving.
4. Peak: 50 to 80 kPa, not after the largest flow; the 3 s belong to one calculation. Label `sec-ch65-c-warm` kept.
5. Jet: horizontal in both figures, stated as an assumption; constant 0.31 (nozzle 0.24 named); third CERN test; still air only as a limit. The order depends on the direction: jet downwards gives nose height 10 s, ceiling 13 s, alarm 15 s. Printed in f, j and the summary.
6. Monitor: Mahoney 2001 with both rules.
7. Blocked outlet: a sound joint can open; "30 per cent covered" everywhere.

**Calculation against review (mine printed)**
- Door, gaps of 0.05 m2: 540 Pa and 1100 N (expert 600 and 1200); opening of 0.25 m2: 22 Pa and 43 N (24 and 50).
- Leak with the third variant of weaker heating: 7.1 kg (7.0).
- Reach of the jet below 18 per cent: 8.7 m (7 to 9); 11 m with the nozzle constant.

**Choices**
- SLAC paragraph and its table row removed.
- Exercise 5 (delay of the sensor) removed for the page limit: it repeated self-test 3 of lesson g. Exercises are now 1 to 10.
- Two tables follow their paragraph instead of preceding it (buttons, bench magnet), to avoid nearly empty pages.
- Data table: row "effect on the body" removed (source stands in the text). Note that no recent HSE document was found: removed from the text, still true.

**Not checked or weak**
- No comparison with a real quench; the heating formula is used outside its range, the weaker variants are assumptions.
- The gap of 10 to 32 mm in the maker's drawing comes from my round-one reading and the expert's review; I did not find it again by text search.
- The openings of 0.05 and 0.25 m2 and the leaf of 2 m2 are invented (ledger A-1507).
- That a bath magnet may quench by itself after a long failure of the cooler, and that cold nitrogen gas collects low, stand without a citation.
- Tables 65.3, 65.14 and 65.15 break across pages in print.
