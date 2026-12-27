# Chapter 77: rulings for round two

Sources: ch77-review-expert.md (E), ch77-review-student.md (S), ch77-review-language.md (L). Everything not named here: do as the reviewer writes. If two texts for one place compete, the wording of L wins unless the fact in it is contradicted by E.

## Ten biggest items
1. **What the group buys (L W1, W4, M7; S U4, U5).** The phantom test is NOT the missing evidence of sheet 4. It answers a smaller question that the group can answer itself: does denoising of the bench machine's raw data show the place of a small spot in the phantom more often than the neighbour mean? Answer box as L W1. The answer table keeps the opening's definition of «درست» (published measurement); our calculation and the maker's word are named as such; below it stands which words of each sheet have no evidence.
2. **The rule written before the test (E W4, M11, U1, U2; S M5, WISH 4; L W9, U15).** One definition: the answer of a scan is the majority of the four viewers; a tie counts as wrong for both methods. «می‌بینم / فقط حدس زدم» is asked after the choice; a false spot is «می‌بینم» from at least two viewers in a scan without a spot. Contrast set in pilot scans that are not counted. Both conditions of the rule together: print 72 and 54 percent; a useless network passes in about 3 percent; what happens if only one condition is met. Recalculate with the majority rule and follow the calculation.
3. **Evidence newer than the text (E W1, M5).** Repeatability of the axon index (June 2026) and the three-centre 64 mT stroke study. Before keeping "same tissue under the microscope is missing" look for the 2025 paper that E names; write only what you opened. Bib: `ma2026axon`, `sorbyadams2026stroke`, in a .bib in `_render/` with a `note`; corrected notes for the two old keys in a second .bib for `--replace`.
4. **Safety (E M2, M3; L M13, M14, M15, M16, M17, U4).** Dizziness, metallic taste and who was excluded; low field is no permission for implants; no road to people for the bench machine; duties forbid.
5. **Early answers (L M5, M6; S section 1).** Box, aims, map, captions and headings as L. Map: «آهنربای «بدون هلیوم»».
6. **Facts (E W2, W3, M4, M6 to M10; L W3, W6, W7, W12, M9, M12, M20; S M1, M2, M4, U3).** Limit: L W10 with the four ways. 3 T: "from one hour to a few hours" with both routes. 45 percent and tailored pulses as E W3. For 510(k) L W3.
7. **Agreement by chance (S M3).** Third caution. Print the share of abnormal visitors only if the paper gives it.
8. **Studio (E W5, M1; S W1, M6, section 4; L W2, W5).** Row for 28/30. 75 sick on average: enrol until 75, budget covers 800 visitors. «هنوز هیچ‌کدام» is accepted as an answer, 75 to 80 patients too. Never «بیمار از دست رفت». The heading is «استودیوی طراحی جلد یازدهم: …» (changed by me); «کارگاه» for the studio nowhere.
9. **Terms (L M1 to M4, M21 to M23, U1, U5).** حساسیت آزمون، ویژگی آزمون، شیوع، نوبت تصویربرداری، پژوهش / کار، فایده / سود، سطح زیر منحنی as a number between 0 and 1 with its meaning.
10. **The end of the book (S section 6, L M17, M18).** The section comes directly after the summary, before the exercises. All four people and both machines have their place in it; the 3 T design stays on paper, and why; the bench machine takes the first scan of the test, whose result nobody knows yet. Four professions as in `outline/story.md`. One first small task for the reader and where to look for training, in general words. No praise, no thanks. The last sentence is about the reader's next question, not a warning.

## Decisions
- Title: «سنجیدن ادعاهای تازه MRI: پنج نمونه از ۲۰۲۴ تا ۲۰۲۶ و انتخاب گام بعدی» (outline/chapters.yml is set). Headings as in L's table.
- BrainIAC (paragraph and table row) goes: Prima and the comparison of 18 models carry the lesson. Then `balanced accuracy` is not needed; `area under the ROC curve` is in the glossary (77).
- S wishes 2 (who paid) and "kind of claim, relation, chapter": as one short table in the first lesson or the summary. S U1: the cause of 10 days against 3.5 h from chapter 25; if 25 does not give it, say that the two heat loads differ and give both watts.
- E S1, S2, S3, S4, U3: in. 14 T stays one clause for the self-test.
- L M8: column «گوینده».
- Chapter 76's last paragraph now asks how one knows that a claim of "better" is right and for which work; it says that 77 weighs five claims in this way.
- Figure `ch77-spots`: names as L M22, S U8 for the caption. Figure echo: mark the two points at b = 10000.

## Refused
- S's idea of telling a result of the group's test. Any new claim about a product that you did not open.

## Frame
At most 39 pages. At most 4 processes, `MRI_JOBS=3`. Order: sources, program and tests, handover; figures; text; log. Do not touch glossary, shared files, other chapters, git; no agents; no private data in web requests. If the calculation contradicts a ruling, follow the calculation and report both numbers. Read all key ideas, headings and captions alone at the end. `accept.py 77` in the background, view every page, log at the end of this file. Final message under 250 words: old and new values of the handover, what was not done, what was not checked.

## Log of round two (writer, 2026-12-24)
- All ten items, decisions and the reviewers' unnamed points were worked in; BrainIAC removed (reference `tak2026brainiac` is no longer cited).
- Calculation: first condition 82 percent (E: 80), both conditions 72 and 54, no gain 2.6; majority of four viewers at 60 percent each: 71. The 20 and 10 of 100 are now defined for the majority answer, so 234 and 240 scans stay.
- Studio: 750 visitors give 75 sick in 52 percent of studies, 800 in 74; enrolment until 75 with at most 800 visitors succeeds in 93 percent.
- 3 T time: 2.8 h and 1.1 h; the exponent 1.94 of ch 32 gives 14 h and is printed as an extra line, not in the range.
- Against E M5: "only one mimic had the multi-direction sequence" is not what the paper says. One mimic was scanned on the NEW HARDWARE; the interval of the specificity (69.2 to 100) belongs to ten persons. The chapter prints 28 of 95 patients with that sequence and two authors employed by the maker.
- Opened in addition: Mordhorst 2025 (PMC13288500), full text: group pattern in vivo correlates with histology (R 0.41), tissue of the same donor ex vivo does not. "Same tissue" stays missing for this scanner.
- Share of abnormal visitors in the clinic study: not found in the text (its supplements not read); the chapter says so.
- References: `_render/ch77-new.bib` (three added), `_render/ch77-replace.bib` (two notes).
- Not done: a second row of pictures in figure spots (S 7); exercise 77.3 as a display.
