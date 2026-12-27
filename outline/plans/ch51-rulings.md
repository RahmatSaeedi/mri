# Chapter 51: rulings of the coordinator (2026-12-24)

Sources: `ch51-review-student.md` (S), `ch51-review-expert.md` (E), `ch51-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics after E, wording after L. The puzzle is safe (E recalculated it with exact cubes) and stays. Numbers in proposed sentences are calculated by your program before they are printed.

## The five biggest items

1. **The rods place the ring (E-W1, W2, M1; S-W1; L-W3).** One tolerance for the holes: 0.10. The hole lets the rod pass AND its play is the place of the ring across the bore, about 1000 ppm if every holder rests on another side, about the design if all rest on the same side. Add the case to the program and the handover, and tell it as the lesson "pocket admits, wall places" used a second time. Two rows in the decision table (along, across the bore), each with its own gain. L-W10 follows.
2. **What was forced and selected (L-W1, M1; S-M5).** The opening says in plain words that the two sets are simulated, that both have the total length you gave them, and that each was chosen near the middle of its kind. The free scatter (0.5 mm) and the forced one (0) are never called by the same name in two tables.
3. **How good is B (E-M3, L-W5; S-U9)?** Medians, and how often: count in the program in how many of ten random pairs A is better. "Only 11 (12) per cent of the median is left", never «می‌رسد به». Give the consequence as S proposes: which error Zohreh should pay for next. Half-and-half after a linear shim (E-M2): one sentence.
4. **The answer survives the other lessons (S-M1, S-M2, S-U1, S-U6).** Say why the shrink factor of the plane is not applied to the height (or apply it and change the case); say what the correction of the first layer repairs (the length) and what it does not (the field); explain in three sentences why the sensitivity changes sign; say early that a ring sits in the middle of its holder.
5. **People and strong magnets (L-M13 to M16, E-M6).** No steel caliper on a magnetised cube, no trial fit of a strong cube into a pocket as a casual step: use a non-magnetised dummy of the largest size, or measure the pocket. The box on machining: rotating tool, eyes, chips, dust, fluid, fire; nobody works alone or untrained; it is not a permission. Implants: refer to the box of chapter 26. Statements marked "from memory" need an opened source, otherwise they are said as general workshop practice without a number.

## Decisions

- **Title:** «ساخت دقیق قطعه: رواداری، ماشین‌کاری، چاپ سه‌بعدی و اندازه‌گیری» (`chapters.yml` done; change the main file).
- **«چاپ سه‌بعدی», «چاپگر», «چاپ‌شده»** in the whole book, not «پرینت»; glossary done. «ریشه میانگین مجذور», «توزیع گاوسی», «نیوتن», «سیم‌پیچ پوششی». L-table binding.
- **Peak-to-peak deviation:** the glossary now allows centre or mean, because the difference is negligible; say once which one you use.
- **A drawing (S-U4, L-U3):** one figure with ONE real frame for the holes, its cells named. This is worth half a page; take the space from the lesson on roughness or from the clinical lesson.
- **Acceptance steps (S-S3):** into the main path; capability indices stay supplementary. E-M8 one sentence.
- **Rule of ten (E-M4, S-M3, L-M4):** E's text and row 0.20.
- **Printing study (E-M5, M7):** E's text. I have corrected the note in `refs.bib`.
- **Self-consistency of example 51.1 (S-W2):** same multiple of sigma for the limit and the check; if it fails with ten parts, say how many are needed.
- **k (S-U7):** print 0.99633 where it is used. **12.12 (S-U8, L-U7).**
- **Standards:** use E's table. ISO 2768:2026 rests on one catalogue page: open a second one (BSI, DIN Media, EVS) or leave general tolerances out. «عارضه» for feature is accepted.
- **E-WISH 1 (order of making):** yes, one sentence and a number from your program. WISH 2, 3, 4: yes. WISH 5: only if room.
- **Chapter 23:** the sentence is corrected by me; you may link to it.

## Refused

- L-U14 for headings that are already plain; choose yourself.

## Frame

At most 41 pages (40 now); cut before you add. Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch51-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 51` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of round two (writer, 2026-12-24)

**Done**

- Rod holes: two tolerances (size and position) and their effect across the bore, with a table and a link from the decision table. New marker `rods` in `holders.py`, `expected/i_rods.txt`, ledger A-1028.
- Opening: the sets are simulated, forced to a length, and chosen near the median of 2000 sets of each type. The advantage of B is stated as a median, with the share of pairs in which A wins.
- Height: the shrink factor of the plane is not applied; the text says why, what would happen if it were (22.02 mm), and that the height must be measured (ledger A-1029). The first layer repairs the length, not the field. The change of sign of the sensitivity is explained.
- Safety: no steel instrument on a magnetised cube, a non-magnetic test piece of 12.05 mm, a box on machining, a reference to the box of chapter 26. No statement permits use on a person.
- One real tolerance frame (`ch51-frame`); acceptance steps are in the main path; row 0.20 in the table of the instrument; order of making; title and words of the rulings.
- Example 51.1: ten parts are not enough (0.0126 > 0.012 mm), twelve leave no room for the instrument (0.0115), so all 25 are measured in three columns (0.0036 mm).

**Numbers of my program against those of the reviews (ppm)**

| Quantity | Program | Expert |
|---|---|---|
| Play of the holes, random side | 1021 | 1030 |
| All holders hanging down | 287 | 285 |
| The same with position zone 0.10 mm | 430 | 430 |
| Thickness error halved | -9.5 % | -7 % |
| Error across the bore halved | -11 % | -10 % |
| A better than B, all other errors random | 32 % of pairs | 32 % |
| A better than B, same other errors | 28 % | 23 % |
| Half thick, half thin, after the linear shim | 1256 | 1250 |
| Drift in the order of making | 4014 | 4010 |
| B with a scatter of 0.05 mm | 971 | 980 |

The text follows the program. If the holders are pressed along the field and not downwards, the median is about 450.

**Cut to stay within 41 pages:** figure of the fit (`ch51-fit`; its sources are now in `_render/scratch-ch51/`), the table of length against D (now three list items), the paragraph on voltage and one row in the lesson on roughness, a guess box in the clinical lesson, the second derivation (place of the rings), the program listing of the printer. Several figures are smaller.

**Not done:** ISO 2768 is left out (one catalogue page only). Magnesium is not mentioned (no source). L-U14 adopted in part. WISH 5 not done.

**Not checked:** the texts of the standards (abstracts and catalogue pages only). Sentences on fluid, chips, clothing and working alone are general workshop practice, without a source of their own. A moved cube is a point magnet. No holder was made or measured.

**Checks:** `accept.py 51`: tests, lint, terms, readability, figures, coverage, ledger, render exit 0; 41 pages, 0 overflows, 0 lost glyphs; every page viewed. Handover exit 1 in the last run because of chapter 63 only: `companion/ch63/test_ch63.py:96` reads `cylinder_front_at_mouth_2m0`, which ch63 does not publish. It was exit 0 in the runs before.

**For the glossary:** corner relief «سوراخ گوشه», feature control frame «کادر رواداری».
