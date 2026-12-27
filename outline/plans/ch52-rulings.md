# Chapter 52: rulings of the coordinator (2026-12-24)

Sources: `ch52-review-student.md` (S), `ch52-review-expert.md` (E), `ch52-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics after E, wording after L. Numbers in proposed sentences are recalculated by your program before they are printed.

## The five biggest items

1. **The line sits in one column (E-W1).** Converter 425.28 kHz everywhere: program, figures, scene, answer. Recalculate; "eight times" must then be true for one column.
2. **The end of the slot (E-W2 = S = L-W2).** 5.5 mm beyond the input trace. Text, caption and drawing agree.
3. **What supports the 54 milliohm (E-M3).** The published board tests parallel tracks, not a slot. Say it, give about 15 per cent and "about 50 times". You may say "a second calculation with another method", since one exists.
4. **Safety (L-W1, M12 to M17, E-W4, E-M1).** The lesson never opens with a body near the coil. The groove counts only from a stated width. Burning, smoke, hot parts and the prohibition of a hand in the coil as L wrote them. Protective earth is never cut to lower noise.
5. **The answer lists only the evidence of the scene (L-W3), and the rival stays visible (S, special question 1):** the copper of the command strip itself. Say which test separates the two (the bridge), at the place where the strip is left out of the calculation.

## Decisions

- **Title:** «برد مدار چاپی: طراحی، ساخت و راه جریان» (`chapters.yml` done; change the main file).
- **Words:** L-M2 to M5, M19, M20 accepted: «خط ناخواسته», «جعبه پوششی», «پوشش کابل», «روکش سطح», «لاک محافظ», «پایه» defined, «مبدل تغذیه», «بالاروی گرادیان», «بسامد گذار». **«راکتانس»** instead of «واکنش القایی» (as in 33); defined at first use with ohms. New glossary rows exist.
- **Cases (E-M2):** the four new rows; the conclusion becomes: the ratio is a property of the boards, the size of the line belongs to the converter and must be measured.
- **Ground loop (E-M1):** draw the output connector and use the right path.
- **Capacitor (E-M4):** one part size for value and inductance; S's list of numbers that nobody misses goes out.
- **Shell (E-W3), nickel (E-M5), checks of KiCad (E-W5; run the check once on a small board if KiCad is installed, otherwise say it is from the manual), E-U1 to U3:** accepted.
- **Checklist (S, special question 4):** your lesson on judging a layout ends with this list as one table, and a new small layout «پ» for the reader to judge, in place of S's "missed least" text on files and oven. This is the chapter's best chance to teach a skill.
- **Clinical magnet (E-S2):** two sentences, your own numbers with the conditions. **Change of layer (E-S1), flux (E-S3):** accepted; flux only with an opened source.
- **S-U1 (why the current takes that way):** one paragraph: the current outside pushes back through the voltage it induces; no appeal to a will of the current. **S-M3:** ratios reproducible where they stand.
- **References:** corrected in `refs.bib` for ipc4552_amend, kicad10cli, compuphase_reflow, giordano2023ferrite, brooks2018internal. You open and correct kicad2026 (release post of 10.0.9), adi_dcbias (note on EDN 2012) and hubing_paths (no date on the page) with `add_ref.py --replace`.
- All other rows of S, E, L: accepted.

## Refused

- Nothing.

## Frame

At most 37 pages (35 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch52-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 52` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of the writer, round two (2026-12-24)

- **1 Line:** 425.28 kHz everywhere; harmonic 2126.4 kHz, column -7.9, 0.989 of the amplitude in one column (test added); with 425.3 it was 0.75. A 0.16, B 8.0.
- **2 Slot:** ends 5.5 mm beyond the input trace; text, caption, figure agree.
- **3 Support:** Iida tests parallel traces only, 5 dB = factor 1.8; second calculation 57 to 62 mohm (expert's, not repeated by me); about 15 %, "about 50 times".
- **4 Safety:** L-W1, M12 to M17, E-W4 done; least width 1 and 1.5 mm read again in SLUP421 p. 22.
- **5 Answer:** only clues of the scene; the copper of the command trace named as a rival in 52.4, separated by the bridge test in 52.11.
- **Cases:** all four rows reproduced (0.22/11, 0/0, 0.47/24, 0.45/23).
- **Ground loop:** connector 5 drawn; own numbers 0.43 and 1.94 mohm, 0.26 and 1.17 mV (expert 0.42 to 0.55 and 1.94 to 2.02). Upper left corner: -0.25 and -0.16 (expert -0.49 and -0.41); not printed.
- **Clinical plane:** own numbers 1.4 W and 0.07 N m, bench 3.4 mW (expert about 1 W, 0.05 N m, 2 mW). The program is printed; a test compares its heat with the closed form of an ellipse of equal area, within 12 %.
- **Shell:** 79 dB with the full formula, note under the table.
- **Capacitor:** 0805 and 0603 values read in table 1 of the source; 5 nH gives 58 mohm; missed numbers removed or moved to the data table.
- **Checklist and layout C:** ten questions (tbl-ch52-judge), fig-ch52-judge, verdict in the answers: 34.5 mohm as drawn, 10.5 with a whole plane only, 3.5 with the supply moved only, 1.0 with both. Files, commands and oven table removed.
- **KiCad:** not installed; the three checks are described from the manual 10.0 (opened).
- **Flux:** one passage with TI SLAA322B (opened, section 5.1).
- **References:** kicad2026, adi_dcbias, hubing_paths, archambeault2009decap (note) replaced; kicad10pcb, ti_slaa322b new. hubing_paths now has LearnEMC as author, because the page names no person. No longer cited: kicad10cli, compuphase_reflow, brooks2018internal.
- **Cut to reach 37 pages:** table of ferrite shapes and table of 50 ohm widths became prose; sentence on inner traces; heading on the slot and digital edges.
- **Not done:** no board built, no KiCad run, line breaks inside long citations (theme).
