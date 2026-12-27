# Chapter 14: rulings on the three reviews (coordinator)

Reviews: `ch14-review-student.md` (S), `ch14-review-expert.md` (E), `ch14-review-language.md` (L). Everything not named here is accepted, unless your own check says it is
wrong; then write why in the log. Pasted texts are proposals: keep the idea, fit the words. Where S and L or E give two texts for one place, the physics of E and the words of L win.

## A. The opening puzzle (E-M1, E-M2, S-M1, S-W1, L-W3)

1. The scene names the falling ramp (0.33 ms). The solution shows S's arithmetic, 1.77 - 0.94 = 0.83 in opposite directions, with a small figure of the two opposite arrows, and then says E's general
   point: both signals are small remainders, their order depends on the switching-off time and says nothing about the amount of water. One line may give the case without a ramp (2.97 and 0.59).
2. E-M2: the honest measure (54 % of the arrows outside the plug, 2.6 % at the end) goes beside the 12 %.
3. S-W1: 50 mm, 0.047 ms; with the complete copy 0.031 ms.

## B. Physics

4. E-W1 with E-U3: rotations about different axes; the row z = 1.66 mm (143 degrees, 90 % against 50 %) in the text. E-W2 = L-W2.
5. S-W2: factor two, 360 degrees.
6. **Heat (E-M3, M4; S-M2, U6; L-W1, M1 to M4, M20).** The 2 microtesla is OUR design criterion, named so in the opening, answer and summary; two body models, no implant, no local burn; MHRA table
   with IEC named (0.7 and 1.3 degrees) and ICNIRP (0.5 and 1); the ten-second rule holds for SAR in general. The 0.21 K gets E's wish 5. Nothing here may read as permission.
7. E-M5 (crosstalk needs a pause), E-M6 (1 % ripple printed, range 35 to 47), E-U1, U2 (= S-M3), U4, U5: accepted.
8. SLR lesson: S-U1 and S-U2 (two unequal pulses, 60 then 30 degrees, tan 15) are the gentler first step. S-U3 (pairs around the middle), U4, U5, U11: accepted, short.
9. Wishes of E: 1 (two sentences on saturation pulses, named home chapter 16), 2 (share of transmit time 33 %, hand-over), 3 and 4 one sentence each. The final answer is a table for both machines (S-S1).

## C. Language

10. All L rows accepted. L-M13: the key idea on the time-bandwidth product is true for one pulse shape only. L-V1 headings accepted.
11. The glossary is changed by the coordinator (done; «پالس نرم» and «پالس وارونگی» are new rows).

## D. Handover

Peaks, durations and energy of the 90 degree and VERSE pulses, transmit share 33 %, criterion with its limits, by name, for 16, 17, 18, 33, 35, 37, 42.

At most 41 pages.

## Log of round two (writer)

State: `accept.py 14` all checks exit 0, 19 tests, 41 pages, 0 overflows, 0 lost glyphs. Every page image viewed; after the last small cuts the changed pages were viewed again.

- **1, 2.** Scene names the 0.33 ms ramp. Lesson c: 1.77 - 0.94 = 0.83, new figure `ch14-remainder`, both signals are small remainders, case without ramp (2.97, 0.59), 54 % beside the 12 %; 2.6 % in j.
  Recomputed in `a_selection`. With 50 T/m/s the two parts even point the same way (0.62 + 0.54): the order is an accident of the timing.
- **3.** 0.047 ms (centre of the copy) and 0.031 ms (whole copy).
- **4.** Different axes in text, key idea and answer; row 1.66 mm (143 degrees, 90 % against 50 %); 4.96 mm if the angles added, against 3.32. Crusher sentence corrected (the pulse reverses the phase).
- **5.** Factor two, 360 degrees. Threshold not sharp (-0.97 at 8 uT).
- **6.** 2 uT is "our design criterion" in opening, box, answer, summary, scope and data table; two body models, no implant, no local burn. IEC 0.7/1.3, ICNIRP 0.5/1, ten-second rule for SAR in general
  (MHRA 3.3.3). My round-one remark that this rule is for local coils only was WRONG and is withdrawn (plan corrected). 0.21 K: about 20 min to 0.7 without cooling, "no sign of safety".
- **7.** Crosstalk answer needs a pause (0.994 / 0.963 with a pause, 0.985 both when evenly spread). Ripple 1 % printed; 35 to 47 uT. E-U1, U2, U4, U5 done.
- **8.** Gentle first step, 60 then 30 degrees (0.268 = tan 15), pairs around the middle, eta = 1/TBW, signal left 68 / 52 %, check of the refocusing equation.
- **9.** Saturation pulses named (home chapter 16), transmit share 33 % (to 35), table of VERSE off resonance, reason for 7 mT/m, final table for both machines.
- **10.** L rows done, in places with shorter words than proposed. L-M23 (0.6 mm of fat) is replaced by the off-resonance table (fat signal 0.34 against 0.88), so its sentence is gone.
- **D.** Published: `bench_slice_pulse_duration`, `bench_slice_pulse_peak`, `clinic_excitation_duration`, `_peak`, `_energy`, `clinic_refocusing_duration`, `clinic_refocusing_peak_verse`,
  `clinic_refocusing_energy_verse`, `clinic_transmit_share`, `clinic_b1rms_criterion` (new name for `clinic_b1rms_normal_mode`; no chapter read the old name).

Refused: nothing on physics. To stay at 41 pages, three listings (windowed sinc, energy, polynomials forward with its partner) are no longer printed; they remain in `pulses.py` and tested.

Not checked: the 60 to 83 % of Hennig 2003 rests on the abstract only (factor 2.5 to 6, no loss of signal); the abstract does not name the reference train, so the text does not either.
SAR in a body is not computed here. The 1 % ripple is a design choice in the data table, without a ledger id.
Line 70 of `outline/facts/standards-safety.md` needs no change on my account.
