# Chapter 50: rulings of the coordinator (2026-12-24)

Sources: `ch50-review-student.md` (S), `ch50-review-expert.md` (E), `ch50-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics after E, wording after L. Numbers in proposed sentences are recalculated by your program before they are printed.

## The five biggest items

1. **The wide conducting sheet (E-W1, E-W4 = S-M3).** Skin depth alone does not decide; omega tau of the sheet does, and chapter 8 already says so. Lesson e is rebuilt around the two questions of E. The value of Chen is for a unidirectional laminate; what you say of a fabric is an estimate and is called one.
2. **What the balance can and cannot prove (E-M1, S-M1, L-M14).** S's worked paragraph from the reading to chi times V. The third reading, bolt lying, with its limit from the program; the 25 mg hold for a uniform thread only. The balance measures the magnetic moment, not "the same material": question, lesson and summary say the same thing (L-M1, M2).
3. **The nut (S-M2, E-M2).** Its own number and its own limit from the program: four nuts, position at the tip, brass at 0.001 and 0.2. The answer table then adds bolts and nuts and compares with 20 ppm.
4. **863 is a calculated worst case (E-M3, E-M4, L-W1 to W3).** Neither measured nor real. "Up to 1.8" belongs in the row.
5. **Annealing works (E-W3).** It meets both demands; it is refused for margin and effort. Take the row into the decision table; this makes the choice honest.

## Decisions

- **PLA in the figure (E-W2):** one frequency band for all bars; the lesson "a number for one frequency and one colour ..." stays in E's form.
- **0.8 W (S-W1), 50 °C water (E-M6), loss and frequency (E-M7), Sunderland (E-M5):** accepted.
- **Words:** «سختی» for stiffness, «سختی سطح» for hardness, «خیز», «برگه داده», «پیش‌بار», «آلومینیوم/تیتانیوم», «مدول یانگ», «معیار انتخاب» / «حد پذیرش». The table in L is binding; the glossary is done. L-W10 with E's knowledge: no ceramic named without a source.
- **PLA 1860 MPa (L-M3):** E found it is the maker's flexural value for printed parts, quoted in the paper; print it so everywhere.
- **Symbols (S-U8 = L-M16):** new sign for the moment of the magnet, one warning each for sigma, epsilon, delta.
- **Cold steel turns magnetic (E-WISH 3), glass dust (E-WISH 1):** accepted; the dust sentence needs an opened source (OSHA or NIOSH page) or goes out. **Carbide tools (E-WISH 2):** only with an opened source.
- **S-S1 (five steps in the map), S-S2 (RoHS to two sentences), S-U1 to U9, S-S4, E-U0 to U3, E-WISH 5, 6; L all:** accepted. S-S3: drop the names of the arrangements.
- **ISO 10993-1 (E-U0):** add the FDA transcript as a reference after opening it yourself; note that the exact day is on the other page only.
- **References:** I have corrected the entries in `refs.bib` (nist2012foam, dorsey1995strip, wapler2014materials, fischbach2023creep, davis1995susceptometer, eu2026rohs8681, index2026stainless). Adapt the text for `index2026stainless`.
- Points marked "from memory" by a reviewer: a source or out.

## Refused

- S, last of the ten changes (a paragraph on moving parts outside the bore): that belongs to 53; one link is enough.

## Frame

At most 40 pages (38 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch50-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 50` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of the writer, round two (2026-12-24)

40 pages. `accept.py 50`: every part exit 0, 25 tests passed, 0 lost characters, 0 overflows. Every page of that final render was viewed. Nothing in this chapter was measured on a real part.

**The five big items**

1. *Sheet:* carbon 200 × 1 mm at 2.13 MHz: tau 0.94 µs, omega tau 12.6 (750 at 3 T). The normal field in its middle falls to 4 %; to 8 % with half the conductivity, our estimate for a fabric.
2. *Balance:* worked reading, third reading (bolt lying), and moment instead of "same material" in question, lesson and summary. Limit per bolt: two standing readings together 25 mg AND lying 15 mg.
3. *Nut:* own limit, both faces together 40 mg. The answer table adds bolts and nuts: at most 14.1 of 20 ppm.
4. *863 ppm:* called the calculated worst case everywhere; "up to 1.8" stands in the row.
5. *Annealing:* in the decision table with 9 ppm, possible, refused for margin and effort.

**Both numbers where the calculation differs from a reviewer**

| Quantity | Reviewer | Program |
|---|---|---|
| magnetism hidden in mid-thread, only the 25 mg limit, four bolts | 55 ppm | 56 ppm |
| four nuts, susceptibility 0.001 | 1.6 ppm | 1.7 ppm |
| four nuts, susceptibility 0.2 | about 300 ppm | 320 ppm |
| worked reading 30 mg, field at 50 mm | 1.6 ppm | 1.5 ppm |

**Consequence not in the rulings:** the 20 ppm now cover bolts and nuts together. 25/15 mg alone allows 17.4 ppm for the bolts, which leaves no room for nuts at their limit. Titanium bolts therefore have a stricter limit, 5 mg standing and 2 mg lying (2.7 ppm); nuts at their limit give 11.4 ppm.

**New handover values:** `bench_screw_two_readings_limit` 25, `bench_screw_lying_limit` 15, `bench_nut_two_faces_limit` 40, `bench_screws_and_nuts_ppm_max` 14.

**References:** added through `add_ref.py`, both pages opened: `fda2026biocomp_townhall`, `niosh2026glassdust`. The chapter no longer cites `eu2026rohs8681` (RoHS is two sentences now).

**Left out:** carbide tools (no opened source); named cleaners and plastics (reviewer's memory); names of ceramics and of atom arrangements.

**Cut to stay within 40 pages:** the listing of the balance force (the code stays in the companion), the listings of beam and former, the general derivation of a material index (the lesson derives it for the beam), the table of stray capacitance (its PETG numbers are now one sentence).

**Limits of the evidence:** full texts of ISO 10993-1:2025 and ISO 3506-1 were not opened. Jafar was checked in the abstract only. The conductivity of the carbon fabric and the densities of the two composites are estimates. The limits were searched for magnetism that varies along the bolt, not for a chip on one side of the thread. The advice on cleaners rests on general knowledge; the chapter says so.
