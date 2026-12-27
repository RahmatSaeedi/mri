# Chapter 33: rulings of the coordinator (2026-12-24)

Sources: `ch33-review-student.md` (S), `ch33-review-expert.md` (E), `ch33-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it.
Where two reviewers correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **The coil exists on paper, and this must be visible in every lesson (E-W3, L-3, E-M5, L-19).** Nobody of the group builds, tunes or tests a 3 T body coil. Lesson h becomes "what a manufacturer's test must show, and with which number": «فرض کنید …»، «باید …». The power test begins with E-M5's sentence, then L-19's prohibitions. The same in d, g, h:75. The bench coil may be built and measured (phantom and fruit only).
2. **The numbers that hold for a shell phantom are not numbers for a patient (E-M1, E-M2).** «با فانتوم» instead of «با بیمار» beside 0.60, 58, 119 ohm, 2.2 MHz. After the voltage equation: the field per ampere falls in the body to 0.7 to 1 times, so 860 to about 1250 V for the same mean B1+; say what is taken for the choice of capacitors. Calculate this range yourself once, with your own solver, before printing it. Then the measured volunteers beside the model (27 to 16 per cent against 33 to 22), and the second tissue (16 to 22 degrees). The final answer of the chapter names the model, the tissue and the criterion.
3. **f is not proportional to 1/sqrt(C) for this coil (E-W1, E-W2).** Correct every sentence, table and exercise that uses it: 23 pF gives +25 per cent; splits about 15 per cent smaller; the wrong capacitor of the example 17 to 18 per cent; answers of the self-test. Recalculate the table of tolerances with the full calculation, or with the sensitivity 0.42 and one sentence that says so. The check of the ladder matrix gets an independent route: a test that can fail.

## Decisions

- **Title** «سیم‌پیچ فرستنده: بردکیج و ارسال موازی» (already in `outline/chapters.yml`). Glossary rows are changed: TEM coil is «سیم‌پیچ خط انتقال»; new rows RF shield, port, quadrature drive, transmit efficiency, coefficient of variation, spokes, AFI. The double-angle method has the row «روش زاویه دوبرابر» (chapter 17): use this name.
- **S-W1, example 33.2:** four candidates; a small capacitor does not separate them; one end of each is opened and it is measured alone. Also say what else gives two peaks (loss of round shape, a wrong inductance, coupling to a neighbour): two peaks do not prove a wrong capacitor.
- **S-W2:** the amplifier gives 7.7 kW, 6.1 kW reaches the coil. **S-M1:** 145 against 157 MHz explained; confirm the meaning of the two end-ring modes first. **S-M2, S-M3:** accepted.
- **Pregnancy (E-M3, L-12):** E's text (average SAR of the fetus, seven models, without heat constraint; the guide discourages shimming and prefers quadrature), then L's last sentence: a statement about choosing weights, not advice about an examination.
- **E-W4 (24 µT), E-W5 (K232322):** accepted as written. "Prototype" for the clinical paper.
- **Dark places front and back (S-U2):** say that the simple picture explains only why there are dark places away from the centre; the direction comes from the numerical solution for the ellipse. If your model can show it in one line (a circle of the same area gives a ring), add that line.
- **S-U1:** a small drawing of the two shifted cylinders in the lesson of the cosine: yes. It replaces words.
- **S-U4 / E:** charge on the strips as a current path to the shield; check the direction of the statement with your solver.
- **«ضریب کانال»** for weight, everywhere (L-11). **«مدار تله»** for the circuit in the ring, **«تله کابل»** for the one on the cable (L-15). **«ضریب تغییرات»** (L-16), **«بازده فرستادن»** (L-13).
- **L-24, E-M6:** the text says that the flip map cannot tell whether the power is permitted.
- **L-1, L-2, L-8** are physics: L-1 and L-2 are right, use them (the two ends of a capacitor always differ; the ring current is the same in all capacitors of the ring, the voltage is divided). L-8: say truthfully where 107 and 28.6 nH come from.
- **E-M7:** 19 A and 47 nC for the diode in the rung, or the ring with 29 A; say which.
- **Letters (L-46, S-U9):** at least the turns, the regularisation, the signal ratio and the length get their own letters.
- **Tuned loop of chapter 34:** chapter 34 is finished with 15 µT: 95 V, 7.0 A, about 319 W in the body, 67 mA with the trap. Publish `transmit_peak_limit` = 15 µT, read from chapter 14; compare your numbers.
- **Handover:** the names of E's table for 35, 37 and 42. Existing names stay; notes say "shell phantom" where it is one.
- **New reference** for the ten volunteers (ISMRM 2014, 4337) with `tools/add_ref.py`; the data table marks which sources were read only as abstracts (E-U3).

## Refused

- E-S4 only as three words («در این مدل دوبعدی»).
- L-55 to L-58: where the sentence is touched anyway.
- No Smith chart and no local-heat matrices: chapters 32 and 37.
- S-S2 (a second coil from B to V): only as an exercise of four lines with the two program numbers given.

## Frame

At most 43 pages with references. Cut first: 1618 ohm (S-S1), what repeats chapter 34, the details of p. 33 to 35. No box broken over two pages where a move avoids it; the print faults of L (labels, captions with «راست:», full stops, colour bars or "same scale").
Order: numbers of item 3 and item 2 first (program, handover, figures), then the text. End with `accept.py 33`, view every page, write the log below.

## Log of the writer, round two (2026-12-24)

**Done**

- The coil is on paper only: scene, bench tests, answers and scope say so. The hospital's own approved scanner makes the story's maps, and the text says that they come from the model.
- Shell phantom against body: table and handover notes say "shell phantom"; field per ampere in the model abdomen is 0.69 (muscle), 0.80 (0.5 S/m), 1.02 (0.3 S/m) of the empty coil. Capacitor voltage at 12.07 µT 860 V with the phantom, 836 to 1233 V in the model body, up to 1532 V at 15 µT. The ten volunteers (26.6 to 16.4 %) stand beside the model.
- f against C: 83 % of the electric energy is in the capacitors, by two routes (integral of the field energy, slope of C(f)); +5 % C gives -2.0 %. New test. Ladder inductances are now 28.4 and 110 nH, derived from modes 1 and 2; mode 3 is the check (79 against 81 MHz), mode 0 is explained (145 against 157).
- One wrong capacitor: 157 kHz from the full calculation; tolerance table 90/190, 180/360, 450/940 kHz.
- Example 33.2 with four candidates; other causes of two peaks; 7.7 and 6.1 kW; pregnancy text; 24 µT; K232322; own letters; words of L-11, L-13, L-15, L-16; diode in the rung with 19 A and 47 nC.
- A circle of the same area gives a ring at 0.70 of the mean; the ellipse 0.43 in front and behind, 0.83 at the sides.
- New drawing of the two cylinders; labels and scales of the other figures; the reference sprinkart2014shimming; the data section names the sources read only as abstracts.
- Handover names for 35, 37 and 42; all existing names kept. `average_power_amplifier` was 0 during this round by a reused variable; now 176 W.
- The numbers of chapter 34 for the tuned loop (95 V, 7.0 A, 319 W) agree with a hand check of voltage and current.
- 43 pages. Cut: 1618 ohm, the code listing, the saddle derivation, the 20 µT row of the power table, detail in 33.8, 33.12 and 33.13; several figures are smaller.

**Done differently, and why**

- Example 33.2: the wrong capacitor stays 15 %, not 17 to 18 %. The full calculation for a *smaller* capacitor gives 15 %: the energy share of 83 % and the finite size of the error nearly cancel. The matrix leaves out currents of equal sense in the two rings.
- A 5 % capacitor gives 2.0 %, not 2.1 %.
- The formula for the split stays that of the bare ladder, called an upper bound for a small error, with the share of 83 % beside it.
- Largest lowest angle in muscle 21 degrees (grid search); the expert had 22.
- `transmit_peak_limit` is a constant with a note: the handover of chapter 14 does not publish the limit.
- The origin of the "T" in kT is not explained; the text only says that it is not the thermal energy.

**Not done**

- A few boxes and lists still go over a page end or stand apart from their lesson (the self-tests of 33.9, 33.10 and 33.14 are at the top of the next page).
- Lint warnings stay: Latin RF, B1 and kT in glossary terms, and one long citation key (twice).

**Not checked**

- Nothing was built or measured. No measured abdomen map was compared, only a published coefficient of variation. The field per ampere, and so all currents and voltages, has no measurement behind it.
- Read only as abstracts: Collins, Van de Moortele, Yarnykh, Setsompop, Vaughan, Middlebrooks, Cloos, Brink. (Sprinkart is a conference abstract, read whole.)
- The web edition.
