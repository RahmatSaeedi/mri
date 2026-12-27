# Chapter 49: rulings for round two

Sources: ch49-review-expert.md (E), ch49-review-student.md (S), ch49-review-language.md (L). Everything not named here: do as the reviewer writes. For the same place: the fact follows E, the wording L.

## Ten biggest items
1. **Opening (S M1, L W1, M4).** In the METHOD only one thing changed. Nobody says that the gel did not change.
2. **Cause of the effect (E M2, W2; L W12; S M2).** 7.2 slices, 0.76 mL, 3.4 percent. The formula holds for a threshold halfway. For the trained program it gives direction and rough size only; the larger part comes from the partly filled slices at the ends. Take the shares from your own program (E: about 60 percent) and correct summary and key idea d.
3. **Limits (S W1, W2, W4; E W1, U2; L W3, M2).** Keep the 20 same-day pairs: a real group does not make 200. Print the interval of BOTH limits (raw 1.8 to 3.3), E's text under the table of 200 pairs, and the definition by pairs without change. One name after the first use: «حد تکرار».
4. **One year (E M1).** A same-day limit is the lowest possible limit after a year. E's two paragraphs, with your own number for 1 percent drift of brightness.
5. **Second network (E M5, S M4, L W10).** Train it again with the SAME number of scans and steps as the first (60 and 3000) and print that table; one sentence that a more varied set wants more training, with the numbers of the present network, and E's sentence on repeated training. The first network does not change.
6. **How many scans (all three).** 11 for about 80 percent; 6 finds it in about half.
7. **Overlap and edge distance (E M3; L W5, M9 to M11; S M6).** Both directions, larger number; a small false spot can be missed; largest distance or counting separate pieces.
8. **Finer pixels (E M4; L W8, M15, M16).** Shifted slices bring new data only for slices selected by a pulse, not in 3D imaging. The diffusion model gives several outputs, but nothing in the input tells the two objects apart.
9. **Published evidence (E W4, M8, M9, M10, wishes 1 to 5).** Limits 3.2 to 5.2 percent, marked as our approximation; the contrary result; the 2026 state of the packages. New sources only if you opened them: give a .bib in `_render/`.
10. **Give-aways (S M7, L W2, M6).** Headings as in L's table; map figure «مقایسه دو نوبت»; the guess box of e stands before the figure.

## Decisions
- Title: «پس از بازسازی: کاهش نوفه، پیکسل ریزتر و اندازه‌گیری حجم از تصویر» (outline/chapters.yml is set). Rows are in the glossary.
- Studio: E M6 (two stages), M7 (two more accepted answers), S U7, U8, L M22: exchange the two values of the scatter, so that the studio does not contradict the lesson; if the recommended chain then changes, recalculate the whole studio and say so in the log. If this breaks the studio, use L's sentence instead.
- S U1 to U9, H1 to H5: in. S U2: volume ratio $q$.
- Cuts: S section 8, except half of table 49.12: keep the table, cut the paragraph.
- E U3, U4: in. L M1 (names of the programs), M3, M24, M25: throughout.
- L U1: the gel is in water only during the scan.
- «پیش‌چاپ» for papers not reviewed.

## Refused
- Taking the limits from 200 pairs. Statements about single patients.

## Frame
At most 42 pages. At most 4 processes, `MRI_JOBS=4`. Order: program, tests and handover; figures; text; log. Do not touch glossary, shared files, other chapters, git; no agents; no private data in web requests. If the calculation contradicts a ruling, follow the calculation and report both numbers. Read all key ideas, headings and captions alone at the end. `accept.py 49` in the background, view every page, log at the end of this file. Final message under 250 words: old and new values of the handover, what was not done, what was not checked.

---

## Log of the writer, round two (2026-12-24)

**Done:** the ten biggest items, all decisions, S U1 to U9, H1 to H5, E U1 to U4, L M1 to M25, U1 to U16, S1, S2, S4, the cuts of S section 8.

**Handover:** no value changed (12 keys; only the note of `repeatability_old` now carries the interval).

**Studio:** scatter of chains الف and ب exchanged (1.2 and 1.5). Limits 2.35 and 2.94 instead of 2.94 and 2.35; number of scans, times, storage and the recommended chain ج with 4 scans are unchanged. الف still fails conditions 2 and 5.

**Two numbers where the calculation and a ruling or review differ**

| | ruling or review | my program |
|---|---|---|
| share of the loss near the ends of the large gel | about 60 percent, "partly filled slices" | 59 percent from the FOUR slices nearest the ends; the two slices that really hold an end give 30 percent, their neighbours 29 |
| loss of a central slice (pixels) | 2 to 3 | 2.9 (threshold halfway: 5.5) |
| second network, equal effort: change after a new training | up to about 3 percent | gel 0.70: -11.7, -14.3, -7.1, so up to 7 points; the other rows up to 3 |
| longer training of the varied network | wants more training | 10 percent darker: +4.8 to +1.5. For gel 0.70 the longer training (-7.0) is no better than one of the restarts (-7.1), so the text claims only the first |
| largest distance of a small false spot (mm) | 51 | 34 (another place of the spot) |
| 1 percent darker | 1.4 | 1.4 |
| 6 / 11 scans find 1 percent | 55 / 80 percent | 55 / 81 percent |
| interval of the limits | 1.8 to 3.3 | 1.8 to 3.3 and 2.6 to 5.0 |

**New result, printed in lesson f:** with equal effort the varied network does not remove the effect of the smoothing step: first to last row 3.9 percent (2.7 in the first network; 3.3 and 2.7 in the two restarts).

**Not done:** why the scatter rises with smoothing is not tested (the text says so). The cause of the failure of the trained noise reduction on the small gel is not tested separately (the text says so).

**Sources:** four new ones in `_render/ch49-round2.bib` (opened: one article page, three abstracts). They are cited in the lesson on published tests and are not yet in `refs.bib`; until `python tools/add_ref.py _render/ch49-round2.bib` has run, lint reports four errors. `magg2026prompts` is no longer cited.

**To reach 42 pages:** several figures printed narrower, the small table of the training loss turned into one sentence, the program excerpt of the edge function no longer printed (it stays in `outline.py`).

**Not checked:** three of the four new sources were read as abstracts only; whether "5 to 15 percent" in the MedSAM review is relative or absolute (the abstract does not say). No data of a real scanner. `outline.py` was not run in full after its last edit (one excerpt marker moved, no code changed; tests pass).

**Check (last `accept.py 49`):** 12 tests pass; lint 4 errors, all of them the four new citation keys; terms, readability, figures, coverage 9/9, ledger, handover without error; 42 pages, 0 glyphs lost, 0 overflow; every page viewed. The four new references will lengthen the list on the last page, which is half empty.
