# Chapter 34: rulings on the three reviews (24 Dec 2026)

S = student, E = expert, L = language (row number). Everything not named here is accepted as written by the reviewer.
Independent code of the expert reproduces the main numbers; the faults are in what the numbers are said to mean.

## Three biggest items

1. **What "64" depends on (E-M2, M3, M4, M10; L22, L25).** Depth, size of the head and distance of the wires change the answer: 1, 2, 3, 4 cm give 128, 64, 32, 16;
   a ball of 7.5 cm or wires 2.5 cm away give 32. Short table or bullets, calculated with your own program. The answer in text, key idea, summary and chapter 1 page names its conditions.
   Acceleration, comparison with built arrays and the ultimate limit get the honest sentences of E. «می‌ارزد» only in its defined sense.
2. **Safety (E-M1, M6; L1, L15 to L20, L28; S none).** The low input of the preamplifier does not protect the patient; an array that is not connected is taken off the patient and out of the bore;
   no home-made loop on a person; the recall page gives no cause; rule of 29 cm is a design rule and says nothing about shorter cables; the scene with loops in the hospital scanner is an exercise on paper (L14, first text).
3. **Why the low input costs nothing, and fair comparison on the bench (S-U1, S-U2, S-M2, E-M5).** The noise sources of the amplifier stand before the input resistance: say it where the claim is made.
   Table of the bench gets a column "length of wire"; add the row "one winding with the wire of the eight loops" from your program.
   Two crossed five-turn windings have about as much wire as the eight loops: state the real ratio.

## Decisions where reviewers differ or a choice was open

- The invented measurement (S-M1, L21, L14): one sentence in the opening that the numbers of the story come from the model of this chapter, and the sentence of L21 in lesson i.
- R11: L4 text (total resistance; body plus wire), equal to S-W1. Friis line: E-W1 (0.008).
- Factor 0.6 (S-U3): define what is divided by what, or drop the number.
- Decoupling is «کاهش کوپلاژ» (glossary, decisions). Chapter title is now «آرایه گیرنده و پیش‌تقویت‌کننده کم‌نوفه» (`outline/chapters.yml`); lesson titles as proposed by L.
- L52: use kappa for the coupling ratio, one sentence of definition, unless kappa collides with chapter 16 (noise unit): then keep x with the warning sentence.
- sigma (E-M7): accepted; the convention of chapter 6 (complex variance 2 sigma^2) is named.
- Negative correlation (S-U5): text to be checked by your program (sign of the shared resistance beyond 10.5 cm).
- Ratio of the ear: 5 % of L49 (share of the apple): state what it is a share of; check in the program that the preamplifier is excluded.
- Siemens (E-M8): new text; reference to the register added by the coordinator as `gudid2016headneck64`.
- S3 / L title of lesson l: market section short, begins with its conclusion.

## Refused

- S-S1 in the main text: how preamplifier decoupling is measured gets two sentences in the supplementary lesson only.

## Frame

- At most 38 pages. Cut first: market section, list of ten numbers in the comparison with built arrays, second reference value of decoupling (S-S2).
- `handover.json`: add the names in the last part of E (`tuned_loop_current`, `tuned_loop_body_power` as worst case, `trap_isolation`, `noise_power_200khz`, one array's covariance and sensitivities for 18), correct the note of `channels_head_3t`. Keep existing names: chapters 18 and 33 read them.
- Done by the coordinator: glossary, title, references of the FDA documents, two pointers in chapter 32.

---

# Log of round two (writer, 24 Dec 2026)

## Three biggest items

1. **What 64 depends on: done.** Calculated in `companion/ch34/array.py`, printed in `expected/i_depends.txt`. Depth 1, 2, 3, 4 cm: 128, 64, 32, 16.
   Ball of 7.5 cm (64/32 = 1.17) or wires 2.5 cm away (1.19): 32. Ball of 10 cm or wires 1 cm away: 64. Conditions stand in the opening, answer, key idea and summary.
   Acceleration at the centre, 64/32: 1.02, 1.04, 1.30 at 3, 4, 5 times. Built arrays and the ultimate limit: honest sentences of E, with the measured 62 and 70 % at 7 T.
2. **Safety: done.** Own heading "the low input does not protect the patient" (3.5 A and about 9 W in the 1.5 ohm input). An array without connection is taken off the patient and out of the bore.
   No loop of the chapter on a person. Recall: no technical cause given. 29 cm: design rule only. Loops of lesson c: exercise on paper.
3. **Low input and bench: done.** The noise sources stand before the input resistance: lessons f and g. Bench table has the length of wire and rows for 8 and 12 turns in series.
   Two crossed windings 2.53 m, eight loops 2.26 m: ratio 1.12.

## Added by the coordinator: pulse field

15 uT, read from `CLINIC["b1"]` of chapter 14 and named in the text. Induced voltage 85 to 95 V, current 6.3 to 7.0 A, power in the body 260 to 320 W (mean 13 to 16 W),
own field 40 to 44 uT, with trap 60 to 67 mA and 23 to 29 mW, heat in the trap 2.5 to 3.1 W, answer of the self-test 119 to 132 mA. New test holds the value to chapter 14.
13.5 ohm is introduced separately and carries its unit in the equations. References to `sec-ch33-g-cable` (balun, cable trap) and `sec-ch33-l-detune`.

## Decisions

- Story numbers come from the model: said in the opening and in lesson i. R11 as total resistance; Friis 0.008; 0.6 defined; sigma convention of chapter 6 named: done.
- L52: kappa is the noise unit of chapter 16, so x stays, with the warning sentence.
- **S-U5: the proposed cause was tested and not used.** At 3 T the shared resistance changes sign near 10.5 cm; at 50 mT it stays positive at all distances tested. The text names the wavelength in salt water (23 cm).
- 5 %: share of the apple in the noise power of coil and apple, preamplifier excluded.
- Siemens text with `gudid2016headneck64`; market section begins with its conclusion. S-S1: only in lesson l.
- Title and "کاهش کوپلاژ" changed throughout.

## Cut for the page limit (39 to 38)

Glove sentence (`zhang2018glove` is no longer cited in chapter 34), the printed code of the noise chain (it stays in the program), three figures narrower, some closing bullets shorter.

## Published values

No value of round one changed. Note of `channels_head_3t` corrected. New names: `tuned_loop_current` 7.0 A, `tuned_loop_body_power` 319 W, `trap_isolation` 40.4 dB,
`noise_power_200khz` -120.5 dBm, `array8_covariance`, `array8_sensitivity`.

## Checks

`accept.py 34`: every step exit 0, 18 tests, 38 pages, no lost glyph, no overflow. In the run before, one test failed; its name was not recorded, no program was changed afterwards, and the next runs passed. Cause unknown.
Pages: all looked at on the contact sheets of the last render; pp. 22 to 42 also at full size; the others at full size only in the render before.

## Not checked

- No array was built. Coupling between loops and uneven current along a loop are not in the model.
- Proximity effect between turns is neglected: the values for 8 and 12 turns are too good by an unknown amount.
- The comparison at equal length of wire for the crossed windings is a scaling with the root of the length, not a run of the program.
- Acceleration: only the centre, five directions, field of view 19 cm.
- Threshold of the passive trap not calculated. Induced voltage assumes that the loop does not change the transmit field.
- Roemer, Nordmeyer-Massner and Zhang: full texts not opened again. Nasonov and Yang are preprints; some market data are pages of makers.
