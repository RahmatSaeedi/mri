# Chapter 24: rulings of the coordinator (2026-12-24)

Sources: `ch24-review-student.md` (S), `ch24-review-expert.md` (E), `ch24-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it.
Where two reviewers correct the same sentence, the physics and the source are E's and the wording L's.

## The three biggest items

1. **Safety of people (E-S1 to S4, L-1 to L-21, S-M2, S-U6).** One rule through the whole chapter: every quench, every suspected quench and every oxygen alarm means that all, the patient included, leave the room and the area around it, also when the pipe seems in order. The button has two cases (person in
   immediate danger; rescuers who must enter at once with steel equipment), in the lesson, the key idea and exercise 11 with the same words. Pressing it starts a quench with all its dangers. Who tests it, and that nobody presses it as a test. No height of the room is safe; 18 per cent is no limit.
   The chapter says that it is no emergency procedure (@sec-ch65). Open the guide (MHRA, local copy) for every sentence that L marks (check) and for S-U6 (what people do in the 20 to 40 seconds after pressing); what the guide does not say is not printed as its advice.
2. **The design that is chosen must be the design that is calculated (E-W2, S-M1).** Two separate circuits, 200 ohm per section each, each covering the full circumference of all eight coils. Run one dead circuit for all four starting places, publish it, print it in the table and the answer (about 820 V, 99 to 114 K, 108 V between layers).
   Say why one circuit was refused (2.2 kV, 178 V) and that half of the circumference is not enough. The choice of 100 ohm against 300 ohm gets its true reason with a number (worst starting place, one dead circuit, delay); if none exists, change the choice. «هیچ حالتی بیشتر از ۱۵۰» only for the cases calculated.
3. **Five wrong physics statements (E-W1, W3, W4, W5; M1, M2, M5, M8).** Diodes: 13 kJ only when the coils quench too, otherwise about four hours; the diode buys time. Shield: of the order of 100 kPa for a long uncut tube, not 14; calculate it once yourself. Refill: 51 K, about 2500 litres. Least voltage of helium: gap depends on density.
   Starting energy of all heaters about 170 J. Temperatures with «حدود», because two sound programs differ by up to 10 per cent.

## Decisions

- **Title** «فیزیک کوئنچ و حفاظت آهنربا» (in `outline/chapters.yml`). Glossary changed: «بخش‌بندی مدار آهنربا», «حفاظت غیرفعال آهنربا», «ولتاژ درونی آهنربا» (new), notes of several rows. Name of the button: «دکمه خاموش کردن اضطراری میدان».
- **Which case governs the vent (E section 6):** your text for chapter 24 as written; I put E's text into chapter 25 after your numbers are final.
- **Zone length against chapter 21 (E section 7):** one sentence, shorter than E's: both values, the reason, «حدود ۲ سانتی‌متر».
- **S-U1** (closed circuit ignores the outside resistor), **S-U3** (2 cm: which side of the limit; factor 2; k), **S-U4** (active 0.5 s and passive 100 ohm named everywhere), **S-U5** (1160 + 2700 V), **S-U8** (1.5 and 0.3; pressure of the gas; 200 mm at 20 K): accepted.
- **S-U2:** the small table of properties (20 to 300 K) and one slice by hand: yes; the exercise with another copper fraction: yes, four lines.
- **«آهنربا با مدار بسته»** (L-30); **«عادی»** explained once (L-33); **«تخلیه»**, **«بخش»**, **«کلید»**, **«نقطه آغاز»**, **«افتادن»** with one meaning each (L-42 to L-45).
- **Forces with half of the heaters dead (E-U2), stray field 0.9 mT (E-M6):** accepted; calculate the 0.9 mT line yourself.
- **Insulation test:** E's sentence with the voltage of the failed case of the final design; the size is set by the standard and the manufacturer.
- **Handover:** the names of E section 8; the wrong note of `gas_flow`; the file `ch24-run-passive.csv`.
- **E-H1** (enthalpy as variable): only if it is a small change; otherwise a sentence in the tools section.

## Refused

- L-2 as written stays, but «در مدل ما» once in the sentence.
- L-56 to L-58: where the sentence is touched anyway.
- S-W1 to W4 only for the figures that are redrawn anyway; S-W3 (diode symbol) is required (E-U1).
- No new market survey for REBCO; the paragraph becomes shorter (S, pace).

## Frame

At most 37 pages with references. Section 24.8 is split (S-5): heaters, then resistance and stray field, then switch and failures; CLIQ and REBCO shorter. Order: program, cases, handover, figures, then text.
End with `accept.py 24`, view every page, write the log below.

---

## Writer's log, round two (2026-12-24)

**Done**
- Safety: one rule for every quench, suspected quench and oxygen alarm; two cases for the button in the same words in the lesson, the key idea and exercise 24.6 (label `exr-ch24-11`); pressing starts a quench; who tests it; the seconds after pressing, with the note that the guide gives no detailed instruction for a trapped person; no height and no 18 % limit called safe.
- Chosen design = two circuits of 200 ohm per section, each on all eight coils. Calculated with one dead: 99 to 115 K, about 820 V, 108 V between layers; also combined with 1 s delay and with half speed. 300 ohm refused by number (one dead: 140 V; one dead and 1 s late: 163 K, 189 V). The old single circuit is printed as a refused row.
- Five physics corrections: diodes (13 kJ against four hours), shield (about 120 kPa outwards), refill (51 K, about 2500 L), least voltage in helium, starting energy (about 170 J).
- Lesson 24.8 split in three; CLIQ and REBCO shorter; property table, slice by hand, 4:1 wire exercise; figures circuit, voltage, spread redrawn; new handover names, all old ones kept.

**Done differently, and why**
- "Half of the circumference is not enough" (expert) is not printed. In my model a circuit on half of every turn gives nearly the same as full cover (100 to 116 K, 820 V), because the normal zone completes the turn along the wire; with twice the threshold power 108 to 132 K, up to 944 V. The expert's 126 to 166 K has no spread along the turn from the heated half. The text says this and still asks for full cover, so that the design does not depend on it.
- To reach 37 pages: exercises 24.3, 5, 7, 8 and 10 of round one, the worked example of the room with a cracked pipe and the code excerpt were removed; the lesson of the room example is in the answer to self-test 3 of the helium lesson. The derivation of the smallest zone is one paragraph.

**Not done**
- The two denied downloads (STEAM package, Iseult full text) were not tried again.
- For the coordinator: `tenkate2013nzp` prints as "Kate 2013" (the surname "ten Kate" needs double braces in `refs.bib`); `facts/magnets-systems.md` calls the 9.4 T Berkeley magnet NMR, it was for mass spectrometry.

**Not checked**
- Measured quench speed of this winding, the boiling model against an experiment, liquid carried out with the gas (not in the vent rates), heater power needed in reality (at 2 kW the design fails: 153 K, 162 V), half cover in any model but mine, the shield as a real cut tube.
