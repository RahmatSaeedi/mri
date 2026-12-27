# Chapter 47: rulings of the coordinator (2026-12-24)

Sources: `ch47-review-student.md` (S), `ch47-review-expert.md` (E), `ch47-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, programs and sources after E, wording after L. The answer "no pip" and the counts were reproduced by an independent program; the puzzle stays. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **The answer lesson is rebuilt (E-W5, M2, M3; L-W1, W2, W9, M7, M20; S-M1, M2, M4, W2).** Order of the evidence:
   a. The pictures C and D decide nothing. Counts with the object that Maryam has (picture D, and the same with a pip added), in a table of two rows, with the side of each count.
   b. **New: the residual of D compared with the signal of a pip at that place.** The mean square residual is blind, this comparison is not (E: 381 of 400 pips at 5 per cent false alarms). Explain it in words, then one line of calculation (one sum over the samples, in units of noise), one figure or table. For the story file it is −0.16: it speaks against a pip and is not yet certain; print both counts.
   c. 48 lines settle it: table with picture D as the object, not the map. Then Niloofar uncovers the map.
   d. As the check with the true orange: ALL counts, also 86 → 18 for C.
   e. C and D are extremes, M is the honest neighbour (E-M2). Why 30 per cent became 83: the ring was put on the deepest spot of C.
   Key idea and summary follow b: keep the raw data, look at the residual, measure again if the detail matters.
2. **Disclosure in the opening (E-M3, L-M8, S-W2).** Two sentences: the training sets are chosen as extremes, the ring sits on the darkest spot of C. "Trained once" under table `test`.
3. **Network S (E-W1, W2, M8; L-W3, M14; S-M3).** Delete R. Train S again with weighted samples, and a supervised network with the same 8 spokes at the input; print those with your numbers. If the two trainings together need more than about 90 minutes on this busy computer, use E's replacement text instead and say in the log that you did. Heading after the result. Never "the method failed".
4. **"The recorded part comes from the machine" (E-M1).** Key ideas of a and c, map, lesson b: weak directions; explains the false pips at 96 spokes before the reader meets them.
5. **Layers (L-W4, M1, U3; S-U2, U4, U5).** Last layer without zeroing; "round" and "layer"; five values of m.
6. **The forty pictures (E-M5; L-W6, W7, M15, M16; S-U6, U7).** Two possible causes, not separated; none of the 40 shows a pip in the ring and why that proves nothing.
7. **Error defined (S-U1, U3, M6).** Before its first number; the step from 1.6 to 12.7 per cent.
8. **One word, one meaning (L-M2 to M5, M11 to M13; question 3).** «نمونه» only for a recorded value; «تصویر مرجع»; the network is no person.
9. **Evidence and market (E-W3, M6, M7, M9, U2, H1 to H6; L-M19).** Patient, not volunteer; the row AIR Recon DL is the test of an addition. Open what you cite.
10. **Clues (L-M6; S-W1, W4).** Headings; the map does not state the results; the pip of figure `split` belongs to another orange.

## Decisions

- **Title** stays. Lesson headings after L, except h (after your result).
- **Terms:** L's table is binding for 47, 48, 49, 72, 75, 77. Glossary: done (all rows).
- **E-M4:** new seeds for table `self`; if any number of another table saw its oranges during design, say so.
- **S-U8** (8000 against 6000 steps): say whether it was tested.
- **S-W3** (enlarged ring): accepted, in the uncovered figure.
- **E-H1, H2, H3, H5:** accepted, one to three sentences each.
- Drawing in a figure «برش بزرگ‌شده»: same grey scale as the whole picture.

## Refused

- Nothing.

## Frame

At most 41 pages (39 now); lessons f and l may be shortened. Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`; training in the background with at most 4 threads. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch47-*'`), its ledger; new references only through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 47` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

Rulings 1, 2 and 4 to 10 carried out; 41 pages; accept 47 with exit 0 everywhere, 11 tests.

**Ruling 3: the calculation contradicts the expected result.** S with samples weighted by |k| and 8000 steps did not get better but worse: total error 15.1 %, unrecorded part 13.0 % (expert, 1189 steps: 11.8 and 11.0; unweighted, 10,000 steps: 13.4 and 12.6). Cause, tested: the 4 hidden spokes of S always stand at the same places between the 8 others, and only these places are judged. With 8 spokes in, the error of S is 8.4 % on the hidden spokes and 14.3 % half-way between spokes; H (supervised, same 8 spokes): 9.7 and 8.3. Therefore one more network V, as S but with the 4 hidden spokes of every file at random angles: 8.3 % and 7.8 %, near H (7.6 and 7.1). Printed: A, S, V, H, D. The unweighted run U stays in the companion (`h_hidden.txt`), not in the text. Trainings of S, H and V took about 25 minutes each.

**Answer lesson.** Object picture D: C 332 / 400 of 400, depth at most 0.124 in 314 / 4, D at most -0.016 in 282 / 9; residual q at least -0.16 in 93, with a pip at most -0.16 in 3; 377 of 400 pips detected at 5 % false alarms (true orange 382; expert 381). True orange: 220, 382 / 24, 261 / 14, 343 / 6; "at least as deep as 0.124" without a pip 86 -> 18.
48 spokes, picture D: A -0.020 / 0.112, false pips of C 83, 27, 13, 8 of 100 for 12, 24, 48, 96 spokes; with the true orange 64, 60, 50, 51. Both are printed: the assumed object makes C look safer than it is.

**E-M4.** Table `self` has new oranges (seeds 4850, 4851). Other tables were calculated during design; lesson e says so.
**S-U8.** 6000 against 8000 steps was not tested; lesson d says so.
**Shortened for the frame:** fastMRI table and residual table of lesson f are now text; listing `backward` removed; paragraph on the second product row removed.
**References:** new darestani2021robust, vanlohuizen2024prostate (abstracts opened); antun2019cost and chung2022score now point to the journal articles (public record opened).
**Handover:** new `error_no_reference` 8.3 (network V), `pips_in_residual` 377. No published value changed.
**Ledger:** A-988 new; A-982 to A-984 reworded.

**Not checked:** a second training of any network; whether random hidden angles or the wider coverage they bring does more; the full texts of the two new references; no real data.
