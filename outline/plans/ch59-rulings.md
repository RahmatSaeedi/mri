# Chapter 59: rulings of the coordinator (2026-12-24)

Sources: `ch59-review-student.md` (S), `ch59-review-expert.md` (E), `ch59-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, statistics and sources after E, wording after L. The puzzle works and stays. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **The decision (L-W1, S-M3).** By the group's written rule B IS accepted. This is a «پذیرش نادرست» (58): the rule is not changed for these data, the group writes that its sheet does not answer its demand, and buys nothing on the strength of it. Add S's reason why postponing is allowed and Zohreh's proposal is not. L's sentences in i and z.
2. **What B is a model of (E-M1, E-1).** Its step is more than six times the noise, chosen so by Maryam. With 0.10 the same program finds 96 per cent at a ratio of 89, and other filters keep the discs at a ratio near 200 to 290. **The ratio proves nothing in either direction.** Put total variation (mild and strong) into the companion, so that the statement rests on your program too; one small table.
3. **The unread warning (E-M2, S-U3).** Ratio above about 25 and an edge below about 1.7 mm are better than these data allow in a linear reconstruction. With S's sentence on why the edge gets sharper, if your program confirms the mechanism. This replaces the statement that the edge row only "tested the wrong contrast".
4. **Half is not half (S-W1, L-W2).** One third seen; the short calculation is printed.
5. **Fresh data for both (S-M1).** The five rows of B are measured afresh. The new row uses all three places in random order (E-U5), and gets its false rejection too (E-U4).
6. **87.5 (E-M5, S-M2, L-M3).** The limit was copied without its condition; the source lets the correction be on; the group now takes the number for a reason of its own (0.78). The four limits are the group's choice and have no guard band: said at the first table.
7. **Sources (E-W1, W2, M4, X1; L-M24, M25, U10, U11).** After E. The ban concerns the two ACR series; the pairs of comparison in the 2026 preprint are named correctly; Herman 2024 comes in with its human observers (open the journal record yourself; quote only what you have read).
8. **Magnet (E-M3, M6, U6; L-W6, M26; S-U8, S5, special question 7).** Two limits for drift: 0.1 ppm in one hour, 1 ppm in a day; the row of the 0.5 mT line; the rate at the end of the two days; 200 litres a day as a number. The lesson begins with the two silent days, the table follows. Ch 20 has the second drift row since today: point to `@tbl-ch20-sheet`.
9. **The opening (L-M2, W9).** L's three-part question, the same in main and z; the 98 against 13 stays, because it is the puzzle.
10. **What a number in the chapter needs to be followed (S-U6, U2, U4, U7, 50 mT; E-U1, U2, U3; L-W8).** Detection limit and scatter for both packages; point width against edge width; depth ratio 0.71 called so, with its two factors; where and how the ratio is read; edge in two directions; the limits for ghosts belong to another formula.

## Decisions

- **Title:** «آزمون پذیرش کل دستگاه: نوفه، تفکیک، اعوجاج هندسی، شبح و یکنواختی تصویر» (`chapters.yml` done; change the main file). The old question opens the map. Lesson headings after L.
- **Terms:** L's additions are binding for 59, 60, 61 and 74 («اصلاح روشنایی»، «دانه‌بندی نوفه»، «نسبت عمق»، «پیدا کردن» for detection).
- **Overlap with 46 (E-U7):** cuts as proposed.
- **S-S2:** table 59.14 is cut to what the reader needs to decide (at most six rows), L-M28 on its column; the rest stays out. The table of documents stays, with L's cells.
- **S-S3, S-S4, E-X2, E-X3:** accepted, short.
- **L-M21:** print all nine rows.
- **Columns:** order «کمیت | رابطه | شرط», more dashes for the formula; look at the page.
- **Glossary:** done (six definitions, two new rows). Ch 14's edge of the slice stays «پهنای لبه برش».

## Refused

- Nothing. If S-U3's mechanism does not hold in your program, write what does.

## Frame

At most 37 pages (35 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch59-*'`), its ledger; new references only through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 59` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.


## Log of round two (writer, 2026-12-24)

- **Program.** Added: total variation (0.04 and 0.12), five rows measured afresh for both packages, new row with three places by lot, detection limit and scatter of the depth, scatter at the rim, edge without noise; three new tests. New sheet: A with map 24.3 / 1.7 / 0.0 / 1.3 / 96.9 / 97 of 100; B 247 / 1.2 / 0.6 / 1.6 / 98.1 / 8 of 100 (was 99 and 16 at two places). B is now better in three of the first five rows, not four. Two known places: B 86 (was 82).
- **Filters** (180 discs each): B with 0.10: 87, 92 %; B 224, 8 %; total variation mild 290, 99 %; strong 1038, 34 % (expert: 795, 45 %; other settings of the iteration and other pictures; same conclusion). Edge of total variation 1.8 and 1.7 mm.
- **S-U3 confirmed.** Without noise the half-bright pixel goes from 0.32 to 0.18 and the edge from 1.8 to 1.2 mm.
- **0.71 has two factors.** Spreading 0.75, coil 0.91, product 0.69; 0.71 is the simulated value with noise. The limit stays 20.
- **Linear ceiling.** Printed with its condition: ratio 25 holds for a linear reconstruction of the same pixel AND the same edge (a Hann window gives a larger ratio with a wider edge). B beats both at once, which is the sign.
- **M22, E-U4, E-W1, W2, M3 to M6, X1 to X3, L and S rows:** done as ruled. Herman 2024 added through `add_ref.py`; the numbers are from the preprint, the journal record and abstract were opened.
- **ACR rule on deep learning:** page opened again; it says "for the ACR series".
- **Handover:** two values added (`package_map_new_found`, `package_b_new_found`); the eight old ones unchanged.
- To stay inside 37 pages: second code block, sentence on the control chart, two scene figures smaller.
- **Own fault found while viewing pages:** lesson e said that B's smoothing makes the ghost read 1.3 instead of 1.5. The new sheet reads 1.6 for B and 1.3 for A: it is scatter. The sentence is deleted, and lesson i says so.
- Also for the page limit: table 59.8 (found against contrast) became a sentence, two rows of the table of other tests and the quench row of the magnet table were dropped, eight figures are printed smaller.
- **Close:** `accept.py 59`: 15 tests passed, 0 errors in all checks, 37 pages, 0 overflow; every page viewed. Not checked: NEMA MS 12 and IEC 62464-1 texts, journal full text of Herman 2024, ACR limits (after the expert).
