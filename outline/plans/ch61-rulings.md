# Chapter 61: rulings for round two

Sources: ch61-review-student.md (S), ch61-review-language.md (L), ch61-review-expert.md (E). Everything not named here: do as the reviewer writes. For the same place: the fact follows E, the wording L.

## Ten biggest items
1. **One answer only (S M1, L W1).** Row 8 of the opening becomes a count: of 100 spots at least 95 are found. Lesson f: the larger claim is somebody else's wish. The answer lesson says why row 8 is NOT the answer, and why row 4 (20 of 20, S M2) is not either, with what it does not show.
2. **Bold question (L M2, M3)** in L's wording, in opening and summary; bold answer names rows and daily readings.
3. **«آزمون» and «آزمایش» (S M5, L W3).** L's sentence after the four ways; key idea c.
4. **The example before the answer (L M1).** Lesson h uses the uniformity, not the length, a phantom moved out of its place no longer fits the sensitivity map, so the uniformity falls: say this in one clause.
5. **Studio (S M3, M4, U6, U7; L M10).** Requirement met exactly sees the loss only half the time: say it and calculate the chance of seeing it. 3.2 against 1.7 percent: say it. Role of the 0.5 mm. Reason for leaving out the first work. L's title.
6. **Five questions in a filled table (S U2).** Short, two rows, as S proposes.
7. **After the change (S U3, L M4, M13, U11).** Numbers in text and figure agree; key idea names version and settings.
8. **Key ideas** as L M4 to M8, W3.
9. **Daily baseline after the cable of day 61 (L M19).** Decision: the log says that a new baseline was taken with the new cable. The silence of the daily reading then has one reason only.
10. **Exercise 61.7 (S W1): 23 minutes.** And S U4 (factor 2.365), S U8 with L M20 and E W2: row 3 must be looked at again (receiver time against the gradient current, both on the oscilloscope), row 7 has a line of reason.

## From the expert (these also belong to the ten)
11. **W1:** the 2.5 percent stands in the conversion of the command to current before calibration, not in a faulty coil; say why row 2 cannot see it. **W3:** 56 examinations, 50 patients.
12. **Studio (E M1, M2 with S M3, M4):** the requirement names the chance: a true loss of 5 percent is reported with at least 90 percent; so 1.5 percent for the change, 1.1 for one volume. All follow-ups: task 1, marks, exercise 61.7, table 61.14, limit of the comparison with water. S's sentence about 3.2 against the new limit. The test with the known loss of 5 percent of water goes in; shorten the comparison to six fruits if the hours demand it, and say what six fruits can show.
13. **Safety (E M3, M4, M9):** one injected cause does not close the calculation, the row stays open; 20 of 20 shows 86 percent; completeness of a file says nothing about people. Texts of E, words of L.
14. **Log of events (E M5): decided.** Cable day 61, interlock switch day **65**, version 4 day 70; row 4 of the opening table reads day 65. The four events of chapter 60 are named in one sentence with a link. Also in program and figures.
15. **E M6:** open 21 CFR 820.10(c) yourself, then E's sentence. **E M7:** the table of the published study gets E's cells and the row on the maker's part in it.
16. E M8, U1 to U7, H1 to H4: do. U7: only what you can open; otherwise leave the present sentence and add that it has been amended according to a second source.

## Decisions
- Title stays («از خواسته تا مدرک: …», outline/chapters.yml). Heading of the answer: «پاسخ: کدام خواسته برای دستگاه امروز مدرک ندارد؟»; S's wording is refused because "nobody saw it" gives a hint.
- «برنامه» only for software; the origin box in L W5's wording.
- S H1 to H4: in. L U12: «طرح» only for the test plan.
- Citations at the end of a paragraph, not in running lines that break (L print).
- Figure 61.6: right panel first, label at +8; caption by L.
- Glossary rows are entered.
- Tables: Persian digits throughout.

## Frame
At most 38 pages. At most 4 processes, `MRI_JOBS=4`. Order: program, tests and handover; figures; text; log. Do not touch glossary, shared files, other chapters, git; no agents; no private data in web requests. If the calculation contradicts a ruling, follow the calculation and report both numbers. Read all key ideas, headings and captions alone at the end. `accept.py 61` in the background, view every page, log at the end of this file. Final message under 250 words: old and new values of the handover, what was not done, what was not checked.

## Log of round two (2026-12-24)
- All 16 items carried out. Row 8 is a count; row 4 is judged (86 %) and the answer lesson says why neither is the answer.
- Handover: no old value changed. New: studio_change_u_needed 1.5 %. Note of bore_gradient_below_design now says: current per command before calibration.
- Studio demand: 5 % seen with at least 90 % needs u of the change <= 1.52 %, one volume 1.08 %. Alone 2.9 % (39 %), half limit 2.0 % (69 %, not met), bottle 1.2 % (98 %, met). Edge scatter at most 0.76 %.
- Once-only work 5.0 h: length, repeats, six fruits, known loss of water. Six fruits, limit 1.1 %: a method of 1.5 % still passes in about a quarter of the cases, one of 0.85 % fails in 14 %.
- Opened: 21 CFR 820.10(c); Regulation (EU) 2024/1183: Article 25(3) deleted, Article 26 gets a second paragraph; the two rules printed in lesson h unchanged. 2024/1183 is named in the table, without a reference entry (shared file).
- Uniformity 84 and 96 of lesson h are invented (A-6108), not simulated.
- Not checked: print inside the whole book (links to other chapters show as ?@ in the single render).
