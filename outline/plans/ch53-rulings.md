# Chapter 53: rulings of the coordinator (2026-12-24)

Sources: `ch53-review-student.md` (S), `ch53-review-expert.md` (E), `ch53-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics after E, wording after L. Numbers in proposed sentences are recalculated by your program before they are printed. "Strength is not stiffness" is the right heart of this chapter and stays; the answer lesson is rebuilt.

## The six biggest items

1. **Direction (E-W1, E-W2, S).** The model bends up and down, the reports speak of left and right. Choose: (a) the opening tells a case of the GROUP's paper table (assumed support motion, direction stated: up and down), and the published reports come later as what others have seen, with the direction said and not claimed as explained; or (b) you calculate sideways bending, roll and swing and answer the left-right case. My preference is (a) for the puzzle PLUS a small roll and sideways calculation in the program for the final design, because the design must hold in every direction. No sentence "agrees with all clues" unless each clue was calculated.
2. **The limit depends on the frequency (E-W3, S).** 36 micrometres at 22 Hz, falling as 1/f; the amplitude of a free vibration and the difference between the two pulses are two quantities. One table with allowed amplitude against frequency; all gains are recalculated with the limit at the board's own frequency.
3. **What the limit limits (E-M2, L-M5, M6).** Not the place of the head: a common shift costs nothing in one excitation. Three cases as E wrote. The opening question and the answer are reworded accordingly; "position of the head" disappears from the answer.
4. **The final design is checked against EVERYTHING demanded before (E-W2, E-W5, E-M1, S).** Swing left-right with the shear of the rubber; 0.47 micrometres; pulling out by hand without power. If the strips fail, say so and change the design (harder strip with side strips; or a board that is carried on rollers for moving and lowered for imaging; or E-M4, supports on the floor, compared by calculation). A design that is honest about one unmet demand is better than one that hides it.
5. **The pad under the head (E-M5).** It belongs into the answer: a stiff board alone is not enough.
6. **Promises (L-W1).** No "does not break". Name the calculated stress and the factor; the choice of 4 is ours, situation 1 of the annex exists (E-M8). Tensile strength 241 MPa for the skins: "one twenty-sixth" everywhere.

## Decisions

- **Title:** «تخت بیمار و پایه آهنربا: نیرو، خمش و لرزش» (`chapters.yml` done; change the main file).
- **Words:** «تکیه‌گاه» for what carries the board or a beam, «پایه» for a stand or foot (L-M1); «تخت» / «تخته» (M2); «انتها» (M3); L-table binding; glossary done. «ضریب اطمینان».
- **Bolts (E-W4 = S, E-M9):** E's question and answer; the modulus through the thickness.
- **Published measurements (E-U2):** the table 32, 40, 57 Hz; the gel; 90 micrometres in the brain. Open the three abstracts, add them as references, and compare the model with them: E is right that this is the best check the chapter can have.
- **E-M3, M6, M7, U1, U3 to U5, WISH 1 to 4, reference table; S and L all others:** accepted. `jafar2016carbonbed`: article number 20160108 (correct with `add_ref.py --replace`); 89 per cent could not be confirmed: quote only what you can open. `diab2020h`: "nominal". Buckling and holes: one sentence each on what is not treated.
- **Page 23 of the print (S: too dense):** split or shorten. **Matrix code of 53.9:** out of the print, stays in the program. **Ruler lesson:** ends with a vibration the reader can try (free end of a ruler, count, half the length).
- 9.7 x 1.13 = 11.0.

## Refused

- Nothing.

## Frame

At most 41 pages (40 now); cut before you add. Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch53-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 53` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of round two (writer, 2026-12-24)

- **Ruling 1.** Opening is the group's own calculation: supports rise 10 um with each pulse, 75 kg, up and down. Reports follow with their direction; the left-right clue is stated as not explained. New `companion/ch53/hold.py`: cross-section with three motions, lengthwise rod with lock.
- **Ruling 2.** Table of the limit against frequency in lesson f. Allowed motion of the supports with the limit at the board's own frequency: 7 um (first board, 135 kg), 18 um (strips, careful value). The expert had 7 and 20.
- **Ruling 3.** Three cases in lesson f; the answer speaks of deformation (7.3 um between neighbours), not of the place of the head.
- **Ruling 4.** Soft strip 10 mm thick: 32 Hz sideways at 250 kg. Changed to hard strip 50 x 25 mm (shear modulus 1.94 MPa, assumed), same 35 MN/m2 upward: 49 Hz. Not met, and said so: sideways 50 Hz at 250 kg; sound path sideways at 15 kg (0.17 against 0.1); 0.47 um between excitations if the supports move 1 um; pulling out by hand without rollers and a lift that works without power (not designed). Side strips calculated: 57 Hz, but sound path 0.27. Lengthwise 54 Hz only with a lock of 20 MN/m. Floor supports: described from the patent, only the board's 7.5 to 19 Hz given, floor motion unknown.
- **Ruling 5.** Pad that sinks 3 mm: 9 Hz, 8.9 um per um at damping 0.04, 1.6 at 0.2; in the answer.
- **Ruling 6.** 241 MPa, one twenty-sixth, allowed 60 MPa; factor 4 named as our choice; no "does not break".
- **Against a ruling or review, by calculation.** Swing of the thin strip at 250 kg: expert 44 to 73 Hz, companion 32 (0.23 MPa, incompressible, person's mass 0.73 per metre at the trunk). Careful allowed motion 18, not 20 um. `jafar2016carbonbed`: the 89 per cent IS in the abstract (Europe PMC), so it stays.
- **Published measurements.** Suga 2012 and 2013, Gallichan 2009 (716), Ogura 2006 (abstract), US 7,924,008 opened and added. They support the size of the vibration, not the model's frequencies: 60 kg of water, first peak 26 Hz, our board 13 Hz.
- **Bolt.** Through-thickness modulus 10 GPa is an assumption from the review (A-968), not a source.
- **Cut for length.** Figure ch53-materials (the table has the numbers; source kept in `_render/scratch-ch53/`), the fan example, matrix code, the laser value of 500 um, the list "from other chapters".
- **Not calculated.** Real motion of the supports, lifting mechanism, local bending of the liner, torsion, buckling, stress at bolt holes.
