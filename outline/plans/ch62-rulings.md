# Chapter 62: rulings of the coordinator (2026-12-24)

Sources: `ch62-review-student.md` (S), `ch62-review-expert.md` (E), `ch62-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics and the logic are E's and the wording L's.

## The five biggest items

1. **The answer in the right order (E-W1).** A second supply alone gives back Hadi's 1 in 8300: that is the best turn of the story, use it. The permission loop turns loss of supply into a stop; only then 3.1e-4. The program calculates all six rows of E's table and tests them. S wants no row that repeats the digits of the opening by chance: the row of two supplies with the old line repeats them for a REASON, say so; choose another share than 60 per cent for the later row.
2. **What reveals itself (E-W2, E-M1, S-M2).** Comparison cannot see a shorted loop or a welded contact while everything is closed. E's short opening test in turn between pulses enters lesson and figure. The 90 per cent is split: own failures and common failures get separate shares, and the text prints what happens if common failures do not reveal themselves (goal missed below two thirds). The final claim is a condition, not a success: "in this model, if at least two thirds of the common failures ...". Table, summary and question agree.
3. **Each channel is tested alone (E-M3), without a bypass (L on g:52).** Opening, table of the log and lesson g change together.
4. **What is still shared (E-M4, E-M5, S-M1, E-M2).** The stop line and the gain switch belong to the tree of today's machine, with the sentence that the log cannot give their probability; chapter 38's one line is named as such, politely, with a link; the time channel sees the command and not the output.
5. **Invented numbers are marked where they appear (S-M3, S-6, L-M7).** Log, stuck pulses, common share, 90 per cent: at first use and in the table of the answer.

## Decisions

- **Title:** «ایمنی در طراحی: تحلیل خطر، مدیریت ریسک، اینترلاک و حالت امن» (done). «تحلیل خطر» must then be introduced in the text; glossary row exists.
- **Terms (L-table):** binding for volume 9; glossary done: «وضعیت تک‌خرابی», «سهم مشترک», «مستقل», «حلقه اجازه», «توقف بی‌دلیل».
- **EU duty (E-M7) and security (E-M8):** E's sentences; add the regulation as a reference yourself from a page you open.
- **Safe states (E-M9), draw on a logarithmic scale (E-M6 = S-M4), Ariane (E-W3), names of the standard (E-W4), exact 30-day row (E-U1 = S-U2), E-U2 to U4:** accepted. Print the ventilation remark as engineering judgement.
- **S-W1, W2, M5, U1 to U8, S1, S2, S4, S5; E-WISH 1 to 5; L all:** accepted. For S-U5 give all factors of 152 and 4.6 W/kg from the handover values of 35 and 37 (chapter 37 is final now).
- **Story facts** of your plan (50 W bench amplifier, 500 mornings, 2 W amplifier for daily work): accepted; I enter them in `outline/story.md`.
- **Chapter 63** is being written now and may refer to your cut sets: keep the labels.

## Refused

- Nothing. If the limit forces a cut, shorten the voting lesson (missed least by S), then the windowed watchdog.

## Frame

At most 39 pages (37 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch62-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 62` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of round two (writer)

- **Heart of the chapter:** second supply with the old line = 1 in 8300 again (nothing shared), target missed; the permission loop turns a supply trip into a stop. Lessons d, f, g, j rewritten; a, b, c, e, h, i, k, examples and closing edited after the L table.
- **Loop:** comparison cannot see a shorted loop or a welded contact while the contact is closed; short opening test in turn, new figure `fig-ch62-opening`; second cut path (output-stage supply), separate cables; if both loops fail the command board must not send the next pulse. Each channel and loop is tested alone, never through a bypass.
- **90 per cent split** into own and common failures (program, handover, `tbl-ch62-answer`, summary).
- **Calculation against ruling:** ruling "at least two thirds of the common failures"; calculation: at exactly two thirds 1.0007e-4 (just missed), the target needs more than 66.7 %. Text: «بیش از دو سوم».
- Answer rows: 1 in 125; 8300; 125,000 (misleading); 3300; 6700 (own 90 %, common 50 %); 33,000 (both 90 %). Three times the failures: 0.00009, only just below the target. Largest share without self-revealing: 0.03.
- **Cut sets:** small table `tbl-ch62-cuts` (new label): pulse + supply 1.6e-5; pulse + own + own 8e-9; pulse + stop line or gain switch unknown. The 99.95 % holds only for the events with a number. All earlier labels kept.
- **Safe states, time figure, Ariane, standard names, EU duty and security, 30-day row:** done. The ventilation row is marked as engineering judgement. The EU regulation (`eu2017_745`) was read in a copy at advisera.com, not on EUR-Lex.
- **Cut for the page limit:** voting lesson shortened; windowed watchdog reduced to one sentence; derivation of the staggered test and the listing of the random simulation removed from print (both stay in the program); the row "own 90 %, common 0 %" given as a sentence instead of a table row.
- Figures enlarged so that labels print larger; several are still slightly under 8 pt nominal (see hand-back).
- Not done: the NRC bulletin page could not be opened again in round two (403); its content rests on the reading of round one and on NUREG-1272.
