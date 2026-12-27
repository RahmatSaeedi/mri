# Chapter 71: rulings for round two

Sources: ch71-review-student.md (S), ch71-review-language.md (L), ch71-review-expert.md (E). Everything not named here: do as the reviewer writes. For the same place: the fact follows E, the wording L.

## Order of events in the story (decision; L W8, S M5)
1. Many months ago: noise in our bench machine. Preamplifier replaced, one good picture, line one.
2. Five weeks later the fault returns. Receiver cable replaced, loose spring in the plug. Line two, in other words, without a link. The maker's letter about the returned preamplifier: no fault found.
3. A few months ago, AFTER line two: the partner laboratory reads our log, finds line one only, orders the part, waits 144 hours, one good picture; three weeks later the fault is back and they search from the beginning.
4. Yesterday: the fault of chapter 70 in our machine; new cable, loose spring again.
5. Today: Hadi writes yesterday's entry, and the letter arrives.
This is the present text with the dates made clear (step 2 before step 3; line two is NOT yesterday's repair). The opening says what Hadi FOUND: searching "much noise" gives this one line only. In the answer lesson Hadi reads all lines after that date one by one. Count: twice in ours (line one and two are one fault, and yesterday), once in theirs. Check that chapter 70 (table of twenty faults, 4 of them the cable) does not contradict it.

## Ten biggest items
1. **Question and answer (L W3, M1; S U6).** L's wording of the bold question in opening and summary. «سطر» line of the log, «ردیف» row of a table, «خانه» field of an entry. The answer: four fields.
2. **What the good entry tells you to do (S M4, U2; L M14).** First look at the plug: transmitter and preamplifier supply off and disconnected first (as in chapter 70), then the spring under a lens. Not "cable first". Recalculate the time if the steps change.
3. **Safety sentences.** L W4, W5, M3, M8, M16, M18, S1; S U1, U2. All of them.
4. **Evidence.** «مدرک», never «شاهد»; state of a cause: فرض، تأییدشده، نامعلوم (L W1, W2).
5. **Table of tests against the figure of shares (S W2, L M12).** L's caption, S's additional sentence.
6. **0.2 percent (E W1, M3; S M1, U9; L M6).** E's text: new faults only; the original fault may still be hidden in up to 26 percent. Only for the set of 138 minutes and a complete list of touched parts; 0.6 percent for the short set. The original failure is not in this number.
7. **Hours (S M2, M3, M7; L W11).** Calendar and work are added with one sentence saying so. Spare cable in stock is an assumption and is printed. The check changes one time at a time.
8. **Model entries (S M6, L M20, W10).** Every field filled with invented but complete values, marked as invented. The strongest evidence: failure went and came with the cable. Counts before and after. L's «پس گرفته شد» instead of replaced. If the second entry needs chapter 69 to be understood, shorten it.
9. **Fields of the entry (S H1, H2).** Item 3 also says what was switched off first and who was allowed; item 8 also the hours of waiting, searching, working. Still eight items. Update `entry_fields` in the handover: appendix F uses it.
10. **Key ideas** as in L M5 to M11.

## From the expert (equal weight)
11. **"Worse than none" (E M1, M6).** True in this story, not a law: E's paragraph with the limits 97 and 18 percent, the reason for 5 hours (intermittent fault), and what an honest writer could have written on the day ("cause: assumed" gives 7.8 h). Summary and key idea follow. Recalculate with the new hours.
12. **Tests with a pulse (E W2, M2, M10).** The blanking cable gets its own test, the transmitter cable two dots, the safe state first, the stop chain is never a means of isolation. Expected 15 tests, 49 and 153 min, 183 min of repair, 153.2 / 8.1 / 3.1 h; follow your calculation. S's statements on what a picture shows are matched with the new table.
13. **Safety (E M4, M7, M11).** Table of questions for a clinical machine, list of protections, release never with an unexplained shock, burn, smell or tripped protection, and not by the repairer alone. For one place with two texts (E M7 and L W4, M8): list of E, prohibition in L's wording.
14. **Law (E W3, U5; L M19).** `copyrightoffice2026nprm` and `copyrightoffice2024rule` are in the bib. Date every sentence.
15. **Sample entries (E question 8, W4 with S M6, L M20).** Entry 2 must agree with chapter 69 as closed: read it there, not in the review.
16. **Language model study (E M9)**: 16, 7 and 2 of 25.
17. E M5 replaces L W9 and S's text there. E S1, S2 (paste in lesson b), S3, S4, S5, U1 to U4: in, each short.

## Contact model
Chapter 70 is now closed. Its model includes the noise of the preamplifier (handover `signal_noise_of_bad_contact`: about 129 ohm, signal 0.44, noise 0.87). Use it (E M8): 130 to 250 ohm, 36 and 72 percent, if your calculation agrees; 12 ohm concerns the signal alone and stays. Same confirmation test as in chapter 70, checked against its present text.

## Decisions
- Title stays. Headings as L's table; c: «خطر باقی‌مانده پس از آزمون‌های خوب».
- S H3 (guess before the figure of the three logs), S H4 (finished rows, person: هادی), S U5 (list of tests linked, with what each shows): in.
- S H6: the paragraph on washing machines goes.
- Glossary rows are entered; new «بخش دست‌خورده» gets its bold introduction.
- «دستورعمل» → «رویه» if a procedure is meant, «دستورالعمل» only for a maker's document.

## Frame
At most 37 pages; cut what S H6 names before you exceed it. At most 4 processes, `MRI_JOBS=4`. Order: program, tests and handover; figures; text; log. Do not touch glossary, shared files, other chapters, git; no agents; no private data in web requests. If the calculation contradicts a ruling, follow the calculation and report both numbers. Read all key ideas, headings and captions alone at the end. `accept.py 71` in the background, view every page, log at the end of this file. Final message under 250 words: old and new values of the handover, what was not done, what was not checked.

## Log of round two (writer, 2026-12-24)

**Carried out.** All ten biggest items, items 11 to 17, the contact model and the decisions.
- Order of events as ruled; the workaround of lesson f now belongs to event 1 (before, it read as a further episode in our machine and broke the count).
- 15 tests, 348 min. `shortest()` now takes several required needs per row. Sets 49 and 153 min; repair 183 min; 153.2, 8.1 and 3.1 h, as the expert expected.
- Remaining risk: new faults only; 1.8, 0.6 and 0.2 percent; one fault in ten outside the list gives 0.6; first fault hidden 26 percent (25.5).
- Limits of p: 0.18, 0.72, 0.86, 0.97 for 0, 12, 30, 144 h. "Cause: assumed" gives the time of the empty log only if the reader acts on it; the text says so.
- Contact 250 ohm: 0.36 and 0.72, agrees with chapter 70 (test against 0.44 and 0.87).
- Entry 2 read against chapter 69 as closed. Entry 1 read against chapter 70: ratio 12 before, 24 after, 24 baseline.
- 19 minutes for the steady fault is printed once in lesson j, from chapter 70 as closed.

**Calculation against a ruling:** none. One place differs from a review text: S answer to exercise 2, "the same effect" is "nearly the same effect" (0.0102 against 0.0051 for half the share).

**Cut or shortened to stay at 37 pages:** washing machines (one clause on consumer goods stays, with its source); entry 2 (ten-minute condition, 1.48 and 0.11 K per week); the paragraph on IEC 62353 to one sentence; the sums for the interval of k from n; short formulas moved into the line; four figures printed smaller.

**Not done.** Three answers of a self-test still run on in one block (same form in 58 to 70; a matter for the whole book). Row spacing in tables comes from the theme and was not touched.

**Not checked.** The two Copyright Office records of 2024 and 2026, the ACR-AAPM sentence, MDR Annex I 23.4(k) and the numbers of the ship study follow the expert's reading; I did not open them again in round two. No repair log of a real machine was used.

New ledger ids A-7107 and A-7108; A-7101 and A-7104 corrected.
