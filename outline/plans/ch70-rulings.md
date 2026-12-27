# Chapter 70: rulings of the coordinator (2026-12-24)

Sources: `ch70-review-student.md` (S), `ch70-review-expert.md` (E), `ch70-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, safety and sources after E, wording and terms after L. The answer (read signal and noise from the two stored files first) stands. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **Safety (L-W2, W3, W4, M12, M13, M14, M20, M21; S-M1, M2, M3; E-U3, U4, S1).** The person in the machine is helped out first; nobody goes in to look for the cause. No repeat with a suspected spark. A probability permits nothing. The conditions stand before the old module is put back, in heading, text, key idea and summary. The five missing stop signs come in. The new module can be destroyed too (E-M6).
2. **Suspect 10 (E-W1).** Raw file unchanged: 1 and 1. Program, figures, table, self-tests, summary, derivation again.
3. **The time of the first test.** Go back to your original 3 minutes if, with item 2, the two files still win; tell the reader the value at which the order flips and what does not depend on it (E-M3). If they do not win, keep 2, and say in the text that the time decides. Tell me both means.
4. **The plan can be followed (S-W1, S-U7, S section 5).** All 14 tests in the figure, as ten columns of fixed order with one row for each test, coloured by the predicted answer.
5. **Noise of the preamplifier (E-M1, M2).** Print the values with it (coil 0.33/0.65; contact 0.44/0.88, from your own calculation), today's numbers to match, limits written before the reading. A suspect is a failure mode, not a part.
6. **The dark picture of lesson c (E-W2).** The noise was not recorded.
7. **The example of the exchange (L-M7, M10; E-M7).** 7 and 3 instead of 6 and 4, with its three conditions.
8. **Intermittent failures (L-W5, W6, M8; E-M5).** Two pictures exclude nothing; 14 good pictures are not a proof; the calculation with weights.
9. **The share at the end (S-M5, L-M9).** Follow the rule of the chapter: the unknown cause is multiplied after every answer. Print that value and the one without the unknown cause, both with their condition.
10. **What the answer says (L-M6, M22; E-M4).** Mean time until one suspect is left; the confirmation is extra; with the repair counted, the distance is smaller.

## Decisions

- **Title** stays. Lesson headings after the table of L, with j «پاسخ: کدام آزمون نخست؟» and e «آزمودن نیمی از زنجیره با ورودی معلوم».
- **S-M4:** delete the paragraph on 200 entries.
- **Opening:** the test had not been run since last week (S-U1); the phantom was taken out once in this week (L-M19); the software proposal gets a time (S-H3).
- **S-H1, H2:** both accepted: where tests come from (three questions), and a card of seven lines, safety first.
- **Published counts:** E-W3, M8, S3, S4 and S-W3. The two new papers only through `tools/add_ref.py`; open at least their abstracts yourself.
- **Catalogue (E-W4, M9, S2; S-M6):** a test that does not separate all its suspects says so.
- **Glossary:** done, with the six new rows and «عیبی پیدا نشد».

## Refused

- S-H6: the first assistant and table 70.10 stay.

## Frame

At most 39 pages (36 now). Order: program and handover, figures, text. At most 4 processes, `MRI_JOBS=4`; the computer is shared. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch70-*'`), its ledger; references only through `tools/add_ref.py`; no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Chapters 71 and 72 build on your handover: list every value that changed. Run `tools/accept.py 70` in the background, view every page, write a log at the end of this file. Final message under 250 words.

## Log of round two (writer, 2026-12-24)

- **Program and handover:** suspect 10 is 1 and 1 in the raw file; preamplifier noise 1.3 dB in contact and coil; two files 3 min; search for the flip (3.6 min); times with the exchange; unknown cause multiplied three times; example 7 : 3; 14 good pictures by weights. 9 tests pass.
- **Time of the first test:** back to 3 minutes, and the two files still win: 14.95 against 15.30 min (noise with both amplifiers off). At 2 minutes it would be 13.95 against 14.85. Round one (2 min, suspect 10 wrong) also had 14.95.
- **Against a review:** noise of the contact is 0.87 (0.874), not 0.88. With 3 minutes the two files are the best start in 47 per cent of the 400 draws (57 before), within 10 per cent in 82, worst loss 32 per cent; a test that reads noise by itself is first in 83. Preamplifier first 65.5 (E: 64.5 with 2 min). The one-step rule needs 15.15, the best order 14.95, so S-H4 is not "equal" any more.
- **Figures:** `ten` redrawn as the prediction table (14 rows, 10 columns, arrows beside colours); `plane`, `minutes` (dashed: time of the exchange), `map` corrected.
- **Text:** the ten rulings and the accepted points of E, S, L in all lessons; card of seven lines; three questions for finding tests; software proposal 30 minutes (assumed). «دفتر خرابی» is now «دفتر تعمیر» everywhere. No digit stands directly after a cross-reference.
- **References:** Delfino 2019 and Small 2026 were already in `refs.bib` (`delfino2019`, `small2026cage`); I opened both abstracts. `iadanza2019ebm` now has volume and pages (public Crossref record).
- **Ledger:** A-1410 to A-1418.
- **Accept:** all steps exit 0, 39 pages; the overflows are unresolved «?@sec-chNN» of the single-chapter render. `check_terms` still notes «مظنون», because its glossary row reads "suspect (fault finding)" and the text says "suspect".
- **Not checked:** full texts of the two papers; the web edition; catalogue rows against chapters 25, 35, 43 and 46.
