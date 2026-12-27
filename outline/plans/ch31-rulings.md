# Chapter 31: rulings of the coordinator (2026-12-24)

Sources: `ch31-review-student.md` (S), `ch31-review-expert.md` (E), `ch31-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **What decides the opening, and what the order sheet proves (E-M1, M2, M3, W4, M11; S-M1, M2).** The answer is confirmed by an own simulation (158 A). Say that two assumptions make it: the flat top of 20 ms and a supply that never gives more than 20 kW, a teaching choice; with 100 kW or a short flat top it nearly vanishes. The pair of pulses is a diffusion pair. Print the row 8 mF, which passes too; 2340 V is a limit WITH margin, not the limit of failure. Both ways stand side by side on the sheet: the small bank with a strong supply (the usual one) and the large bank with 20 kW. Compare the sheet with a published 70 cm machine (2.0 MVA). 320 A steady.
2. **The person and the amplifier never in one permission (L-W1, W8, W9, M1 to M5; E-U1, W2, W3; S).** 200 T/m/s is a figure of the hardware; 140 solves the voltage, not the nerve (print what the body model gives for both). E's sentence M4 on what the y coil "can" do between -9 and +9 is NOT printed: it reads as a permission. Soft stop and hard stop as E writes them, in that order, with the patent; the heart is named, the numbers of U2 are not printed; its owner is @sec-ch63, not 37. Protection layers act through the same switches. Accident report as the source has it.
3. **The numbers that do not hold (E-W1, W5, M5 to M10; L-W2, W3, W11; S-W1, W2, M3).** Harmonic outside the band and when it falls inside; dead time costs about 80 V; comparison of silicon and silicon carbide with their conditions; crossing points for the current of the figure; sums that close; self-test 31.6 no. 3 with g from 0.35 to 0.70.

## Decisions

- **Title** «تقویت‌کننده توان گرادیان: انرژی پالس، کلیدزنی و کنترل جریان». Glossary done; words of L's table all accepted («بالاروی», «بخش ثابت», «سطح», «کارایی گرادیان», «نیم‌پل»).
- **Resistances of chapter 30** (thinner copper, x × 1.33): not yet. Chapter 30 is in review; I tell you if the coil changes. Keep the coil values in ONE place of the program, read by name from chapter 29.
- **Hot stop texts for 38, 15, 29:** I change them. Chapter 30's sentence goes to its writer.
- **S:** a curve of the on-fraction under figure 31.10 (it shows why the loop hid the fault): accepted. The diode and "twice per period" need one drawn step.
- **E-W wishes 1 to 4:** accepted, one sentence each.
- **Handover:** E's table completely.
- New references (Micromachines 2025, US 11614507, US 10379182): `tools/add_ref.py`, open them yourself first.

## Refused

- E-M4, second half (see item 2).

## Frame

At most 36 pages with references. Order: program and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 31`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

Done: rulings in program, handover, figures and text; then the coil as built in chapter 30 (messages of the coordinator). `accept.py 31`: every check exit 0, 17 tests, 36 pages, 0 overflows. All pages viewed on the contact sheets, pages 13, 28 and 32 (printed) enlarged.

The scene keeps the first drawing of chapter 29 (158 A). Order sheet and fault lesson use `clinical_*_resistance_built(_hot)`:
- need x, y, z 2300, 2390, 2250 V; draw 5587 J (expert 5580); 2600 V, 12 mF, 20 kW ends at 2415 V, 8 A. Bank by the formula 10.7 mF. 2500 V would need 21 mF (expert 23) to keep every margin, but 2500 V with 12 mF also passes the 10 A test (2307 V).
- small bank 3.5 mF needs 145 kW (was 115); 20 kW feeds 280 A (was 320); pair heat 11.8 kJ.
- the old plate now manages only 100 T/m/s (2 A); 120 gives 16 A, 140 gives 119 A. The nerve table has 100 (1.1) instead of 140 (1.3).
- hard stop 264 T/m/s in 171 us (252, 179); soft stop 18.4 T/m/s, 2.45 ms (14.1, 3.2).

Differs from a ruling or a review:
- High-frequency resistance is NOT in 2390 V. Factor 1.5, 2.3, 3 at 960 Hz (chapter 30 and its expert) gives 49, 127, 195 V more, scaled with the square of dI/dt. Then 2600 V needs 14, 27, 159 mF. So 2600 V holds up to about 2.3, not at 3. Printed as an open number in lesson j.
- "Fell by 192 V" (E, wish 2): the abstract says "falls to 192V". Not printed.

Cut for the page limit: worked example 3 (gain from a delay), derivation 3 (all switches off), step 4 of derivation 1, one paragraph of the bench lesson. Plot heights reduced, lettering unchanged.
New handover names: `clinical_amplifier_pair_draw`, `_pair_heat`, `_bank_usable`. Assumption A-907 new; A-902, A-903, A-906 reworded.
Open: glossary English "blanking time (switching)" stands in the text because `check_terms` wants it; proposal "blanking time".
