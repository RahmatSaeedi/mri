# Chapter 23: rulings on the three reviews (coordinator)

Reviews: `ch23-review-student.md` (S), `ch23-review-expert.md` (E), `ch23-review-language.md` (L). Everything not named here is accepted, unless your own check says it is
wrong; then write why in the log. Pasted texts are proposals: keep the idea, fit the words. Where two reviews give two texts for one place, the physics of E and the words of L win.

## A. The opening question and its answer (E-W1, M1, M2, M8; S-M1 to M3, S1, S4; L-1, 14 to 16)

1. The question is about the FIRST charge; the loose places are pieces of about 10 cm. Hadi asks instead of arguing (S-S4). Say that the lesson continues chapter 21; the guess asks for the smallest harmful slip at 200 A (S-S1) in the words of L-1.
2. Two different heats, two names, everywhere: heat that ends the temperature margin (0.0205 J/m) and minimum quench energy (0.6 mJ, about 2 cm, chapter 21). Table 23-slip shows the first and says so; the story uses pieces of 10 cm, where
   both views agree. Recalculate the story with your own heat equation or with E's table; the sensitivity (all, half, a quarter of the heat) is printed honestly: with a quarter the first charge may reach 500 A.
3. E-M1: 0.102 J/m is the largest possible work; the force at the strongest point presses the wire onto its neighbours; at the edges of the layers 3 to 5 T.
4. E-M2 and L-16: the assumed currents are named as assumed in caption, summary and key idea; real training is less tidy.
5. S-M2: report 1 breaks the group's own limit of 0.2 mm and must be corrected before the cryostat is closed. Say it after the table of answers and in the summary.
6. S-U1 = L-3: 403 ppm is not the sum of the four printed orders. Print E's orders; one sentence why.

## B. Physics

7. E-W2: the coil's own resonance; the pulse test compares frequency AND damping; 5 to 15 %, not 19 and 39 (these stay as the limit without capacitance). Exercise 11 with 104. S-U7 in one sentence.
8. E-W3: glass-epoxy compared with its own best tension; steel is chosen for stiffness; the alternative is named as possible. S-W1 = L-6 (aluminium lets go by cooling alone) with E-M9 (this model, 20 mm, 60 MPa).
9. **Joints (E-M3):** pieces of about 8 km for the long coils, at most two pieces per coil, 13 joints with the switch; 31 is the upper estimate for 3 km. Recalculate; publish both by name. Chapter 21 says that 26 is the count from length alone.
10. E-M4 (resin cured at low temperature or braided insulation: the group chooses one and says why), M5 (20 ohm is an assumption), M6 (helium of one charge), M7 (background field), U1 to U3, S2 accepted. S-U2 (two shares before equation 23.3), U3, U4, U5, U6, U8 to U11 accepted.
11. **Safety (E-S1; L-17 to 20):** accepted without exception; the warnings on lead, molten metal, hydrofluoric acid and vacuum need an opened source each (safety data sheet, occupational safety authority), because E wrote them from memory.

## C. Language

12. All L rows accepted. Title: «ساخت آهنربا: سیم‌پیچی، قالب، اتصال ابررسانا و کلید جریان پایا» (`chapters.yml` is done, you change the main file). End coils: «سیم‌پیچ‌های انتهایی» in the whole book.
    L-2: the figure of the switch with one direction of current. L-21: the mode is named.
13. The glossary is changed by the coordinator (done; «فشردگی» is a new row).

## D. Handover

For 24: 10 V stands on every protection path while charging; the switch resistance times 500 A without a parallel path; both joint counts; loose place (length, slip, currents, all assumed). For 59: the hold points. For 65: helium of one charge and of one training quench (US 9324486).

At most 41 pages: E's additions are short; shorten tables of formers and the second half of lesson c if you need space.

## Log of round two (writer)

Result: 41 pages. Own heat equation (`companion/ch23/zone.py`) agrees with E's: 10 cm, all of the work: 16 um at 430 A, 10 at 480 A.

**Published values that changed (`companion/ch23/expected/handover.json`)**
| Name | Before | Now |
|---|---|---|
| `clinical_joint_count` | 31 | **13** (pieces of at most 8 km) |
| `clinical_joint_count_upper` | - | 31 (pieces of 3 km) |
| `switch_open_resistance` | 20 ohm, "document" | 20 ohm, "assumed"; Nb3Sn tape switch in the patent |
| `switch_voltage_without_path` | - | 10 000 V |
| `clinical_charge_voltage` | 10 V | 10 V; the note says: also on every protection path |
| `loose_wire_length`, `loose_wire_slip` | - | 0.10 m, 40e-6 m, assumed |
| `first_quench_current`, `second_quench_current` | - | 430 and 480 A, assumed |
| `helium_per_charge` | - | 19 L, without the heater |
| `helium_per_training` | - | 2000 L for a whole training sequence |
Unchanged: tension 60 MPa, 0.5 mm, 403 ppm, 307 ohm. Hold points for 59: table `tbl-ch23-stages`.

**A.** 1 done; the guess gives 8 um at 500 A and asks for 200 A (answer 165 um). 2 done; names «گرمای لازم تا پایان حاشیه دمایی» and «کمترین انرژی کوئنچ». The table of sensitivity changes one
assumption per row. New finding, printed: the story also depends on the length. With 5 cm the slip at 430 A is on the edge; with 2 cm no quench up to 500 A (half of the work). 3, 4, 5 done. 6 done; the reason:
the orders have other values and signs away from the axis.
**B.** 7 done: 5 to 15 %, 300 to 400 Hz; my own addition: with the shorted turn the swing falls to 1/e in about 2 to 4 cycles. 8 done. 9 done; exercises 8 (now 14 km) and 9 (now 13 joints) changed, because the text gives the old answers.
10 done; the group chooses the low-temperature resin (thin insulation, dimensions stay). S-U8: the coil filled in 7.5 h needed six quenches, the other two none (table 2 of the report, read from a poor scan).
11 done with opened sources: Oregon OSHA A-204 (hydrofluoric acid), HSE INDG305 (lead), HSE molten metals, BNL-81715 (vacuum). NIOSH refuses automated access and is not cited.
**C.** 12 all rows done, except as listed below. 13 glossary not touched.
**D.** done, see the table.

**Not done as written, with the reason**
- "Helium of one training QUENCH": US 9324486 gives 2000 L for a training SEQUENCE of one to six quenches. Published and printed so.
- E-M8, "drop the grain of rice": done; E-S1 "about 400 degrees" for the metal bath is not repeated in the warning box.
- E-W3: «سفت‌تر» became "at least eight times stiffer at the same thickness" (200 against 25 GPa).
- L-29: the header of the old table 23.10 is gone with the table. For the limit of 41 pages three tables (tension, switch, five loose places) became text and the figure of the formers was removed; all their conclusions are in the text.
- S-S2: a new simple figure of the winding machine.
- L-52: the tolerance of the tension is 60 +- 5 MPa, assumed (A-468).
- L-57: «زخمی» stays in Zohreh's speech, as the row allows.

**Not checked**
- Relative permittivity of the insulation (from memory); the coil capacitance is an estimate, eddy losses of a healthy coil are not in the damping.
- The heat equation has one wire, no helium, no neighbours.
- "Hot resin sprays from a leak" and the rule about standing beside the vessel: general practice, without a source. The vacuum source speaks of accelerator laboratories, not of resin moulds.
- E's field of 3 to 5 T at the edges of the layers was taken over, not recalculated.
- Whether chapters 21 and 25 will take E's texts; chapter 21 still counts 26.
- The web edition was not looked at.
