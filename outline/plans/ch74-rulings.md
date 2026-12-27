# Chapter 74: rulings of the coordinator (2026-12-24)

Sources: `ch74-review-student.md` (S), `ch74-review-expert.md` (E), `ch74-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, medicine and sources after E, wording after L. The times, the margin 1.24 and the pairs were confirmed by an independent program; the puzzle stays. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **What is robust (E-M1, S7, S8, S16).** The firm result is "in this model the T2 series adds no separated pair", not "three series show every ischemia". Healthy tissue is a point; with an ordinary scatter H and F are lost with three AND with four series: one row in table `robust`, one paragraph, and the same condition in answer, summary and key idea. Add the row for the range of P. State at base SNR 30 that there T2 does save W and P. The table names pair, picture and limit of each margin.
2. **Real protocols keep T2 (E-M2, M3, S3).** First paragraph of «این پاسخ چقدر محکم است؟», with the ACR document. The list of reasons is marked as general practice, not as the ACR's words. The optimised 3D FLAIR is told as the sources say.
3. **No sentence helps a patient to skip or replace something (L-W1, W2, W6, M1, M2, M3, M5, M6, M9; E-M9; S6, S15).** All. Also print S15's sentence to the patient.
4. **The small spot (E-F2, F5; S1).** Exact shares (0.18, 0.29, 0.39, 0.80), a test that would have caught the error (compare with the chord integral to 0.005), position in the plane, figure and all copies.
5. **Contrast agent of iron (E-F1).** The FDA label of October 2025; heading after L-W2. Open the label yourself.
6. **Clues (L-W5; S4, S3, S12).** The third bar, the full order table and question 3 leave lesson e. If table `signs` lets a reader drop FLAIR by the rule, the reason why it cannot go is said there.
7. **Persons (L-W3, W8, W9; E-F4).** No fifth name: «رادیولوژیست» for the one who reads, «پزشک» for the one who asks. هادی «مهندس الکترونیک», زهره «مهندس مکانیک». L's texts.
8. **Studies (E-M4, M5, M8, M10; L-W7, W11).** 11 to 16 per cent; specificities 86, 84, 62; blood with its field, sequence and oxygen state.
9. **What the 372 s cover (E-M6, M7).** 10 cm of head; three directions of diffusion.
10. **The table of organs (E-F3 and the row table).** Liver with T2; the caption names what comes from a source and what is general practice.

## Decisions

- **Title:** «پروتکل‌های بالینی، مبانی تفسیر تصویر و خواسته‌های رادیولوژیست از دستگاه» (`chapters.yml` done; change the main file). Lesson headings after L.
- **Terms:** L's additions are binding for 74 to 77.
- **E-U1** (T2 blackout), **S1** (FLAIR mismatch, no recommendation class, "decision of the physician"), **S2** (gadolinium), **S4**: accepted, at most three sentences each. The check list for reading an image (E, "Other checked points"): accepted, five lines in lesson b.
- **E-S5:** one dated sentence if you open the source.
- **Glossary:** done (all rows L proposed). «اثر $T_2$ در تصویر دیفیوژن» stays the term.
- «برش‌ها فاصله ندارند» (TG-284): drop.

## Refused

- Nothing.

## Frame

At most 39 pages (36 now); if it gets longer, shorten lessons f and h. Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch74-*'`), its ledger; new references only through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 74` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

**Ten items.** 1 done: table `robust` has two result columns (three series, four series) and seven rows; answer, key idea and summary carry the condition; 1.24 named (H-F, b = 1000, 12.4 % / 10 %, 9 sd). 2 done, ACR brain 2024 opened (typical protocol: T1, T2, FLAIR, diffusion). 3 done, S15's sentence printed. 4 exact chords along the slice axis; test against a radial integral to 0.005; worst corner printed. 5 label opened through openFDA (effective 2025-10-14). 6 done; third bar and full order table in lesson i. 7 done. 8 done from abstracts and Alkhiri full text. 9 done. 10 LI-RADS ch. 12 and ACR knee 2025 opened; caption names the sources.

**Contradictions, calculation against review.**
- T2* of blood up to 25 ms: review "none lost (1.12)"; here F-B is lost with 0.72, with three and with four series. The value belongs to a drawn member, so the true minimum is not higher. Printed as lost.
- D of F up to 0.62: here 0.68, review 0.73; same verdict. At 0.58 0.99 here, 1.09 in the review; not printed.
- Without FLAIR: smallest margin of W-P 0.09 (was 0.16) after a finer search.
- 2 mm spot: difference 18 % (E 18, S 17).
- T2 beside the other series: saves a pair only at base SNR 30 (W-P 0.94, review 0.92).

**Handover.** No value changed (372.4; 316.4; 1.24; 25.8).

**Removed for the page limit.** Figure `shift` (numbers stay in the text; files in `_render/scratch-ch74/old/`), the six-minute protocol, the MS recommendations, two rows of the source table. Their references (nael2014six, magnims2025, duering2023strive2, schaefer2000dwi) are now cited in no chapter.

**New references.** fda2025ferabright, acr2024brain, acr2025knee, wang2018infratentorial, lirads2018technique.

**Checks.** `accept.py 74`: all checks exit 0, 13 tests, 39 pages, 0 overflow; pages 6-11 and 30-44 looked at in the final build, 12-29 in the build two runs earlier (their text did not change after it). Table 74.17 breaks across pages 39 and 40 with its head repeated. One callout (frontier) breaks across pages 33 and 34 of the draft.

**Not checked.** Full text of Wang, Kidwell, Sheng, Burdette, Alemany (abstracts only); wording of the 2026 stroke guideline and its correction (taken from `facts/physics-clinical.md`); rows spine, bile ducts, vessels have no source; web edition.
