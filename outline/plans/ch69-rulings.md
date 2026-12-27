# Chapter 69: rulings of the coordinator (2026-12-24)

Sources: `ch69-review-student.md` (S), `ch69-review-expert.md` (E), `ch69-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, statistics, sources after E, wording after L. The arithmetic is right and the puzzle stays. A number in a proposed sentence comes from your own program before it is printed.

## Three facts are added to the story

1. The maker's report has two sentences from the first page on (L-M11): burnt transistor; paste between case and heat sink not uniform. The group looked only at the first.
2. The maker of the module has agreed to the change of version and setting, and the machine takes pictures of phantoms only (L-M16, E-S5).
3. The oven runs every day, as before, in the last 2 + 4 weeks (E-M5, L-U10, S-U4).

## The ten biggest items

1. **Count of the modules (S-W1, L-W1).** The module of the 62 weeks is the first that failed, at 71 weeks; two new ones failed after 12 weeks; the fourth is running.
2. **What is proved (E-M4, S-M2, L-W6, W7, M4).** Setting → faster rise: shown. Swing → layer → transistor: likely; the switch-on at every scan came with the same setting and was not tested apart. Answer, summary, self-tests and figures keep the grades of table `links`.
3. **Physics of the burnt transistor (E-M1, M2, M3; S-U9).** The sensor is on the case, the layer fails first under the transistor; the rise is a sign, not the burning temperature. Higher loss is a named rival. Time constant 2 minutes; 20 K needs long pauses; one row with short pauses. Speed of the wear is an assumption, said in the data section.
4. **The oven (E-M5, L-W5).** 0.7 is 60 per cent of the slope; the four weeks with the oven on bring the limit to about 0.3, and what that does not cover is said.
5. **Date of the limit, not of the failure (S-M1, L-W2, W3, W4, M7; S-W4, E-W2).** 6.4 weeks. «حد اقدام» with the rule of the glossary.
6. **Clues (L-W8, M2, M3; S-U1).** The mechanism leaves lesson e; the axis counts from the week of version AND oven; the heading of c does not answer its box.
7. **Statistics (E-M6, L-W10, W12, U1; S-W3, U3, U5, M8).** Unit of the slope; where ±0.29 comes from; correlation 0.5 gives 0.42.
8. **Studies (E-W1, M7, M8, M9, U1, S1; L-W9, M17).** Keaveney's rule of repeated low signals; Kuhnert: both numbers in one paragraph, no accusation; the reviewed sequel of 2021 in place of or beside the preprint; the ISMRM abstract with 99 against 55 per cent, called an abstract. Open what you cite.
9. **Safety (L-M15, U13; E-S5, U3).** All; remote access points to `@sec-ch75` (being written now; it treats security).
10. **Roles (L-M1, M6, M12, W14; S-M3, U11).** Four classes in the question; «عامل زمینه‌ساز»، «عامل آغازگر»; root cause is answer 4 only.

## Decisions

- **Title:** «پایش وضعیت و علت ریشه‌ای: از روند یک کمیت تا جلوگیری از خرابی بعدی» (`chapters.yml` done; change the main file). Lesson headings after L.
- **Terms:** L's additions are binding for 69 to 72. «مرز اقدام» in 68 becomes «حد اقدام»: the writer of 68 has been told.
- **Kelvin and degrees, `(°C)` in the figures:** after L.
- **E-S2:** the sentence on the power law without a new number of a maker unless you open the source. **E-S3:** module 1 and the unfinished life, accepted. **E-S4:** (a) dead sensor and (b) persistence, one sentence each; (d) at most three rows more in table `early`; (c) dropped.
- **L-S2** («سکوت»): accepted.
- **Glossary:** done (four definitions, four new rows).

## Refused

- Nothing.

## Frame

At most 39 pages (37 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch69-*'`), its ledger; new references only through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 69` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Program and handover:** time constant 2 min, short pauses (`swing`), correlated mornings (`linked`, `linked_study`), oven on in the last 2 + 4 weeks. 11 tests pass. New keys `module_time_constant` (2 min) and `oven_upper_limit` (0.7 from the experiment, 0.3 from the four later weeks, K/week); `cause_story` now says shown / likely. No older value changed.
- **Figures:** scene, record, readings, map, limit, chain, quiet corrected; readings, line, band, quiet made lower and count, line, band, quiet narrower, to save pages.
- **Text:** the ten rulings, the added facts and the accepted points of E, S, L in all lessons, examples, closing part, answers, data section; plan and ledger (A-1386, A-1387) updated. References added: `ruecker2021hardware`, `nelson2024coilfailure`; link of `devoto2017grease` replaced.
- **Numbers against a review:** the swing table of E is for 3 min; with the ruled 2 min: scan 5 / pause 2 gives 12.0 and 3.6 K, scan 3 / pause 1 gives 7.1 and 2.1 K. The ratio 3.3 is the same. The table prints 20/6 and 7/2.
- **Correlation 0.5:** error of an effect 0.42; the band holds the date in 78 per cent (independent: 95).
- **Differs from the reviews:** the added slope of the four periods (0, 0.1, 0.2, 0.3) is a sentence, not a table, and the listing of the program was taken out of the tools section (command and equations stay), both to keep 39 pages. «عامل آغازگر» carries the glossary's English, failure trigger.
- **Accept:** all steps exit 0, 39 pages, 0 overflow, no lost character, no term reported. All pages viewed. After that run only two marker comments were deleted from `signs.py`; its tests were run again.
- **Not checked:** the Nelson abstract was read only in the copy the expert downloaded; Card 2017 only as the summary on PSNet; the web edition was not opened; references to other chapters print as «?@sec-chNN» in the single-chapter render.
