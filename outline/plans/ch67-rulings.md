# Chapter 67: rulings of the coordinator (2026-12-24)

Sources: `ch67-review-student.md` (S), `ch67-review-expert.md` (E), `ch67-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, model and sources after E, wording after L. E's own program reproduces all numbers of the model. A number in a proposed sentence comes from your own program before it is printed.

## The nine biggest items

1. **Safety (S-M1, U8; E-H1; L-W6, M6, M7, M8).** All. The trial replacement: L-W6, with S's last sentence (the responsible person is present and stops the work). Each energy input, each bank separately; the measuring points of the front plate prove nothing about the power circuit.
2. **What the "one change" contains (S-M4, E-M3, L-M2, M3, M4).** One decision with what belongs to it: one kind, one spare, the settings in the module. Its three parts are counted. The label of the figure names the spare. Beside the winner stand the rivals without a new drawing: one spare for one of three kinds (250), three spares (725), a contract of 30 h (570). What the drawing gains: one purchase instead of three.
3. **MRI data exists (E-W1).** Chu 2022, with E's two cautions; add the reference through `tools/add_ref.py`; median from the printed parameters by your own calculation, called ours. «نیافتیم» is limited to the gradient module.
4. **The message that is sometimes wrong (S-M3, E-M1).** Three days hold for an always right message; at 90 % about 2.3 days and 261 h. In the table, the sentence, the summary and the ledger. Your program first.
5. **Work in shifts (E-M2).** Add the case "8 to 17, working days" to the companion as a second model, with a test; one paragraph after the sensitivity table, one clause in lesson f. First place stays; access becomes worth much more. If your numbers differ from E's, yours are printed and you tell me both.
6. **Equal axes (E-W2).** The price of one kind is small in our machine: 2300, 2390, 2250 V.
7. **After the exchange (E-M4, M5; S-M5; L-W4, W5).** The 0.2 % is an assumed LARGEST error stated by the factory; hence the expectation; the measurement is still needed and decides; the distance says nothing on polarity, zero, delay, pre-emphasis. The two rows and the list of tests after E.
8. **Figure `reach` against the table (S-W1, M6).** The arrow goes from the tray to the gradient, not to the RF module, unless your plan says otherwise; then the table changes. Both figures name the same obstacles.
9. **The riddle (S-U1).** The third difference of the opening list after S's shorter text; the guess box without its answer on the same page if the page break allows, otherwise the bars first without names.

## Decisions

- **Title:** «قابلیت نگه‌داری: زمان ازکارافتادگی، مرز ماژول و قطعه یدکی» (`chapters.yml` done; change the main file). Lesson headings after L's table.
- **Terms:** L's table is binding for 67 to 72. «رویه» for procedure in the whole book (I change «دستورکار» in 31, 35, 64 at the end). «نگه‌داری پس از خرابی» for corrective maintenance. S-U3: the part of the repair is «دسترسی و بازگرداندن», the arrival is «آمدن قطعه»; use it in all figures and in the table of terms of your plan (this replaces «رسیدن و بازگرداندن» in L's table).
- **Definition of maintainability:** after E-M8; the glossary has it.
- **E-M7 and S-U4, U9:** accepted. Lesson g is what S would stop at: make it shorter, keep the two trends, the flat minimum and the caution that the model is separate; the inequality may go to the derivations.
- **S-U5:** A is the drawing only; c the message only.
- **S-W2, U2, U6, U7; E-M6, U1 to U4, H2 to H4; L-U1 to U16, S1 to S4:** accepted, short.
- **L-Print:** table of the eight parts on one page; the summary rows after L.
- **S-H1 (empty table for a second device):** as an exercise in place of 67.8 if it fits.
- **Glossary:** done (eleven definitions).
- **Ledger ids A-940 to A-944:** not yours; I settle it.

## Refused

- L's «ازکارافتادگی» alone as a definition: the long form stands at first use in each lesson.

## Frame

At most 39 pages (37 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch67-*'`), its ledger; no shared files except `tools/add_ref.py`, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 67` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer)

**Done.** All nine rulings, the decisions and the rows not named by them. New title, lesson headings and terms; the eight parts with «دسترسی و بازگرداندن»; safety texts in opening, e, f, h and k; two rows of settings and the list of tests after an exchange; lesson g shorter, its inequality is derivation 2 with the constant $-b$; availability is $V$, contact hours $b$; exercise 8 is the empty table for a second device (chiller, 315 and 179.5 h).

**Program.** `naming_all`, `equal_wait`, second model `shift_total`, `weibull`; four new tests (13 in all). The shift model gives the first model again when the shift is round the clock.

| Quantity | Round one | Now |
|---|---|---|
| naming, message right in 90 % | not given | 261 h |
| equal factory wait | about 3 days | 3.1 days (always right), 2.3 days (90 %) |
| no new drawing | not given | three spares 725 h, factory part in 30 h 570 h, one spare 242 h |
| shift 8 to 17, Monday to Friday | not given | same 866, naming 308 (90 %: 101), reach 307, fans 262, settings 228 h |

**Follows the program, not the ruling.** One spare for one of three kinds: 242 h, not 250. The 250 contained stored settings, which three different kinds do not have. Shift model: total 3676 h (review 3679), reach 307 (309), naming 308 (310), 90 %: 101 (100); order the same.

**Sources.** Opened: Chu 2022 (PDF and the PubMed record), Philips 2025 (whole exhibit). For the RF coils the printed parameters give 57 h, the printed mean is 50 h; said in the data section. The hose warning is cited through @sec-ch64-f-stored.

**Handover.** New: `recovered_hours_message_90_percent`, `equal_factory_wait_days`, `recovered_hours_without_new_drawing`, `recovered_hours_day_shift`. No old value changed.

**Open.** Ledger entries A-1344 (rewritten), A-1346 to A-1349 (new). Tables sensitivity and summary break over a page with repeated header. The handover check reports `companion/ch47/test_ch47.py:100`, not from this chapter. For 71: human factors at the exchange. Not taken up: a worked down-time budget line (wish of the expert).

**Not checked.** Web edition; links to other chapters inside the whole book; IEC 60050-192 itself; whether the assumed hours fit a real centre.
