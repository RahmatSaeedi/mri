# Chapter 73: rulings of the coordinator (2026-12-24)

Sources: `ch73-review-student.md` (S), `ch73-review-expert.md` (E), `ch73-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, medicine, measurements and sources after E, wording after L. A number in a proposed sentence comes from your own program before it is printed. The puzzle and its answer (the angle) stay.

## The ten biggest items

1. **The magnet is never off (E-W1, L-W2).** E's text, with L's «در بخش تصویربرداری بیمارستان».
2. **Values with the wrong column (E-W2, W3, W4, W6).** Muscle at 3 T has 29 ms (Ch 12); liver T2* at 3 T from Storey 2007; compact bone 0.45 ms is T2 at 1.5 T. Correct `body.py` first and let the numbers run through all places of E's table. Compare EVERY tissue value of the chapter with `companion/ch12/expected` once more, with its field, and write in the log that you did.
3. **The pair of lesson a (E-W2).** Spleen and liver at 3 T from one study. Open the water content of the spleen in IT'IS V5.0 yourself; "the same amount of water" is said only if the two values agree within about 3 per cent, otherwise the sentence names both values and the calculation uses them. If the reversal does not hold with your numbers, choose another pair of Ch 12 for which it does, and tell me.
4. **What the 26 is worth (E-M1, U2; S-M1; L-W1).** Opening: "the signal in the calculation is 26 times", L's text. The reader gets the 18 degrees before the answer (S). In the answer: the picture shows about 19 because of noise; our model has one exponential; with the slow part that was measured in living people the ratio is about 4 to 6. This paragraph is not hidden in the data section.
5. **How far the rule is tested (E-W5, M2, M3; L-M3, M12, W5, W6).** Two angles per group; the shape is tested for T1rho only; Fullerton's numbers miss the rule by a factor of two, and why. Specimens of donors are named at the first number (open the abstracts: post-mortem only where the source says it).
6. **Missing rivals (E-M4, M5).** Damage of the fibres without new water; only measurement 2 excludes it. The three measurements exclude sole causes of the CHANGE, they do not show a healthy tendon.
7. **The opening does not solve itself (L-M1; S-P1, P2).** L's text for main:13 and main:15; the knee anecdote loses its bending or moves behind the figure; the grey lower part of the tendon is mentioned and explained (L-M21, your number).
8. **A picture for 55 degrees (S-U1).** One new figure: a fibre, two protons, the leftover field at 0, 55 and 90 degrees (+2, 0, -1). It replaces a weaker figure or shares the place of one.
9. **Implants (E-M11; L-M13; S-M2, M5, W2, P3).** The limit of the label ranks before the picture; a weaker field does not make the implant safe; the susceptibility of the tissue is printed; both sides of the bands; the caption explains the cobalt ball after you have looked in your simulation where that signal comes from.
10. **Sentences that a patient or a parent could take home (L-M4, M6, M17, M18, M23, M24, M28; E-M7 to M9).** All, with E's sources. The person who breathes with difficulty gets help first. The programme for the child is a paper exercise; physician and centre decide.

## Decisions

- **Title:** stays; `chapters.yml` done. Eight headings after L.
- **Terms:** L's table is binding for 73 to 77. «معاینه»: L's proposal, «نوبت تصویربرداری» for the visit and «تصویربرداری» for the act. In Ch 43 «معاینه» stays as the name of the DICOM study.
- **E-M6 against S-U3, L-M7:** the argument with the field dependence after E, with S's sentence on what T1 and T2 feel, and L's key idea.
- **E-M10, S-M3, L-M30 (answer on the 11 per cent):** L's text with E's "fibres or vessels".
- **E-U3, S-M4, L-M19 (window of the heart):** E's sentence after your own count; the coronary rest period and the wall film are separated.
- **L-W11 (phase of 6.4 rad):** accepted; velocities differ from place to place.
- **R wave of 1 mV:** dropped; E-S1 with Oster 2015. Breath-hold and children after E-S1.
- **E-S2, S3, S4, S5, S7:** accepted, short; cerebrospinal fluid gets its bullet (L-U14 the same). E-S6: one box of at most four lines, or left for 74.
- **L-U14:** ligament in half a sentence.
- **Haemorrhage:** no table of stages here (L); the order of the chemical forms in one sentence. 74 decides on its own table.
- **S-U2 (inputs of table 73.4):** print them.
- **L on lists:** iron, fibres, air as three short paragraphs; the table of causes at the end of lesson h.
- **Glossary:** done (ten definitions, three new rows).

## Refused

- S-W1 needs no refusal: correct the caption of figure 73.8 after your own look at the figure; the length of the shift may start at the bone.

## Frame

At most 38 pages (36 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch73-*'`), its ledger; new references through `tools/add_ref.py`, no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 73` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of the writer, round two (2026-12-24)

**State.** 38 pages (printed 7 to 44), 11 figures, 0 overflows. `tools/accept.py 73`: every step exits 0, 14 tests pass, coverage 11/11; one lint warning (MRI in the title). Every page was viewed.

**Ten items.** 1 done. 2 `body.py` corrected first: muscle 29 ms, liver T2* 14.5 ms at 3 T and 25.5 ms at 1.5 T (Storey 2007), bone 0.45 ms is T2 at 1.5 T. 3 see contradictions. 4 opening, answer and summary say what the 26 is worth: 18 in the picture, 3.9 to 5.6 with the slow part (Kijowski 2017). 5 two angles per group, shape tested for T1rho only, Fullerton's 4 ms against about 2 ms from the rule. 6 damage of the fibres is a rival; only measurement 2 excludes it as sole cause of the change. 7 opening rewritten; grey lower part: 25 to 75 degrees, signal 0.047 to 0.25. 8 new upper row in the fibre figure (+2, 0, -1). 9 label limit first, both sides of the bands, tissue susceptibility printed, caption of the cobalt ball after a look in the simulation. 10 done with E's sources.

**Tissue values.** EVERY tissue value of the chapter was compared with `companion/ch12/expected`, with its field. White/grey matter T1 840/1330 (3 T), white 650 (1.5 T); fat 380 (3 T); muscle 1250/29 (3 T), T1 980 (1.5 T); CSF 4300/2000; cartilage 1200/39 (3 T); white matter T2* 50/46 (1.5/3 T); bone T2 0.45 (1.5 T): all agree. Spleen, liver and tendon come from their own sources, named in the text.

**Contradictions, both numbers.**
- Ratio in the picture: 18 by calculation, 19 in the ruling. Printed: 18.
- Water of spleen and liver (IT'IS V5.0): 79.3 and 76.3 per cent, about 4 per cent apart, over the limit of 3. Both are named and used. The reversal holds: liver 1.32 times spleen (T1w), spleen 2.2 times liver (T2w).

**Removed for the page limit or as replaced.** Threshold figure (replaced by the fibre row; old files in `_render/scratch-ch73/old/`), the table of air errors, the derivations of the vein field (cites Ch 8) and of the voltage, two exercises (the remaining six are renumbered), rows of the data table. E-S6 is left for 74.

**Handover.** The six old keys are unchanged. New: `liver_t2star_1p5t` 25.5 ms, `liver_t2star_3t` 14.5 ms.

**References.** Added: storey2007liver, kijowski2017tendon, alemany2004hematoma, oster2015mhd, fleming2011vitals, hedderich2018liver, earls1999stir, horn2015foot. `hedderich2018liver` is no longer cited in 73 after the last cut (breath-hold now 16 to 20 s, from Earls 1999 alone); remove it if no other chapter wants it.

**Not checked.** Of the studies in the data table only Wu 2020 was read in full; the others through their abstracts (Kijowski: abstract and parts). The HTML version was not viewed. No simulation was compared with a real scan. The cuts of the last trimming were not seen by a reviewer.
