# Chapter 30: rulings of the coordinator (2026-12-24)

Sources: `ch30-review-student.md` (S), `ch30-review-expert.md` (E), `ch30-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The four biggest items

1. **The order of the layers stays x, y, z (E-Q2).** 2 mm of insulation and copper of 4 and 3.5 mm are right. The order x, z, y costs the y axis 20 % more volt-amperes; the chapter shows this in one sentence as the price of the tempting solution. Chapter 29 keeps its patterns, efficiency, inductance, stray field and forces; it now names the thinner copper and publishes `clinical_{x,y,z}_resistance_built` (0.138, 0.150, 0.150 ohm) and `_built_hot` (0.170, 0.185, 0.185): read them by name. The cooling path is worked out for this order: filled resin (value from an opened source, or the text says what it must reach), z as a hollow bar that is high enough for its bore or a separate row of pipes; one consistent design whose numbers fit into the space (W1, W2: the y shield too).
2. **The opening and its honesty (E-Q1, M1, M2, M7, M8, H4; S; L).** The puzzle stays. The question says that the stiffness is assumed; it asks about the train that reverses less often PER SECOND, with equal lines, and «بلندتر» is said of the sound. The answer: with 15 GPa about 9 dB more vibration of the wall; in about a quarter of 10 to 30 GPa this sign holds, in the rest the opposite; what does not depend on the assumption: the number of reversals per second does not decide, the distance from the modes does, therefore measure. The table 30.8 becomes a curve against stiffness. The measured case of the 7 T machine comes early. The difference is one of wall vibration, not of sound at the ear.
3. **Heat (E-W3, W7; S; L).** The time-varying field heats the copper of the neighbours too: factor 2.3 (1.8 to 3) as an estimate of E's; recalculate it with an own simple model before you print it. Then load, flow, pressure. The heating time is no permission: starting temperature, layer (the shield decides), limit, and the time from the working temperature.
4. **Insulation (E-W4, M3, M4, M5; S; L).** Table 30.1 in one unit; key idea with the range 0.95 to 2.25 kV/mm; the insulation sees the full bank of the amplifier. Chapter 31 (round two) takes a bank of about 2600 V because of the thinner copper: calculate with 2600 V. Test of three complete coils (3.5 kV) as evidence.

## Decisions

- **Title** «ساخت سیم‌پیچ گرادیان: عایق، خنک‌سازی، لرزش و صدا». Glossary done («آزمون چکش» is new).
- **Wang 2005:** the sentence «دلیل آن را پیدا نکردیم» is replaced by E-M6.
- **Bench lesson (L, E-U3, S):** no promise about the coil, current limit and automatic switch-off, spark when the current is interrupted; the list describes the order of the work, it is not an instruction to build.
- **Lesson h:** leave out the numbers that S and L name.
- **Sentence on the uniform field, `_30-e-cold.qmd:45`:** as in `ch31-review-expert.md` (the amplifier of the same axis does not compensate it).
- **E-H1 to H4:** accepted, one sentence each. Surface temperature: owner is @sec-ch63 and the standard, not 37.
- **Handover:** E's table; `clinical_sound_difference` gets the note "wall vibration, 15 GPa assumed; sign changes with the stiffness"; `clinical_middle_layer` goes.
- **Chapters 27, 29:** changed by me.

## Refused

- The hoop stress as an exercise only if a page is free.

## Frame

At most 37 pages with references. Order: program and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 30`, view every page, write the log below.

## Log of the writer, round two (2026-12-24)

**Program.** New `companion/ch30/losses.py`: heat of an alternating current in all six copper layers. `making.py`: bank read from chapter 31 (2600 V), insulation designed for 3000 V, order x, y, z, 38 kW, 40 circuits, both layers in the heating time, curve of the difference from 10 to 30 GPa, one real train of 64 lines.

**Numbers against a ruling or a review**
- Loss factor: own model 1.79 (strips of one width) and 2.43 (copper left between the y and z turns); 2.3 is printed, range 1.8 to 3.
- Share of 10 to 30 GPa in which the slower train is louder: own model 46 % (12.0 to 16.6 and above 25.6 GPa), more than 3 dB louder in 26 %. The "quarter" is the expert's model. Both are printed.
- ISMRM 2008, 1161 opened: the typical distance of the layers there is about 3 mm, not 2. A start slightly below 3.5 kV is then about 1.2 kV/mm. The page does not support our 2 mm at 1.3 kV/mm; the text says so.
- With 0.3 W/m/K the heat of the neighbours gives 173 K (not 136), with the growing resistance no usable design; a hollow z bar with 0.3 is not enough either (91 K, 169 C). The design demands 1.3 W/m/K. No opened source gives this value for a gradient coil resin: it is printed as a demand.
- Shield 8.3 s (not 8.4). Five excited modes below 1300 Hz (1275 Hz was missing).

**Design:** order x, y, z; two rows of 8 mm pipe; 8.7 mm stay for the shim trays (6 mm iron, 2.7 mm for walls and play). The y axis +20 % for x, z, y and the +6 % of a z bar 7 mm high come from the expert, not from this program.

**Left out for the 37 pages:** tables of modes against modulus, of one mode and of the hot resistance (now sentences); two exercises (sum of levels, warm iron); the citation of Zapp; hoop stress.

**For the coordinator:** reference for ISMRM 2008, 1161 (Seeber, Linz, Collick, Mantone, "Frequency Spectrum of Partial Discharge Events") and ISMRM 2015, 1020 (Winkler and others, "Lorentz Damping and the Field Dependence of Gradient Coil Vibroacoustics"): both are plain links in the text now.
