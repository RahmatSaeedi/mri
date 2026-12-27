# Chapter 35: rulings of the coordinator (2026-12-24)

Sources: `ch35-review-student.md` (S), `ch35-review-expert.md` (E), `ch35-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's. All replies to L's open questions (M5, W6) are below.

## The three biggest items

1. **The switch for the amplifier that is ordered (E-W1, S-W1, S-M1, E-W5, E-M2, E-S1, E-W2).** All values of the switch are calculated again for 12 kW per port. State what isolation is NEEDED (52 dB; with total reflection 58 dB; aim: at least 60 dB, measured, while sending) before the reached one. The preamplifier has 2.7 ohm, not 50. The passive limiter at the preamplifier comes back from the old text, with its symbol in the figure of the switch: it is the only part that protects without a supply. The opening question then gets the honest answer: two stages, supervision of the diode current, and a limiter behind them. Check E's faults (first diode open 6.8 W, last 1.7 W) with your program, also at 12 kW.
2. **24 kW as a middle value (E-M1, E-W3, E-W6, S-U6, S-U4).** Not "the largest body", not the worst case. State the defensible range 16 to 30 kW with its reasons on both sides (the model overstated the phantom's power by 45 %; cable, reflection, compression) and what the reserve does not cover. No 24 kW or twelve modules before lesson j. Chapter 33 and the facts file are corrected.
3. **After the pulse (E-M3, E-M4, E-W4, S-M3, L-W2, L-W3).** One order everywhere: gain off, then diodes. Sum of what follows one another, not "the slowest decides". "Dead time" is that of the analogue circuit; then the first clean sample with the filters of chapter 36: 27 to 52 us, about 290 us at the bench. The bench amplifier needs blanking too. The figure as linear strips (S-H1).

## Decisions

- **Title** «فرستنده رادیوفرکانس: تقویت‌کننده توان، کلید فرستنده/گیرنده و حفاظت». **Blanking** «قطع بهره», explained as L says. Glossary, new rows and the two places in 33 are done; the patent has its inventors as authors.
- **2090 W per transistor in lesson g (L-M5, S-M2):** the case is an amplifier chosen too small, whose full power the slice pulse needs. S's sentence with L's words.
- **Faults (L-W6, E-W2):** E's text, L's wording: gain off first and also when the signal is absent; the diodes stay on as long as their supply lives.
- **Trip (E-M6, L-W1, L-M8, L-M9):** all. 100 us is one test, an upper bound; second limit on the absolute reflected power.
- **Noise (E-M5):** own calculation first, patent (5 to 25 MHz) as comparison; the needed isolation becomes about 100 dB.
- **Opening box:** L-M6, plus one half sentence of E-S4 on the current of the 65 V supply. L-M7 too.
- **L-M1** defines «توان قله» at the start; then every power says where and for how many ports.
- **E-M7, E-M8** (also the trap diode of 33: tell me the values, I change 33), **E-S3**, **S-U2, U3, U5, U7, U8, S-H2, S-H3**: accepted. **E-S2:** one curve only if it replaces text; lesson g becomes shorter (S), not longer.
- **Handover:** E's table completely.
- **`ledger` ids A-600 to A-612:** free, keep them.

## Refused

- E-W4's exact SNR loss for 5 pF: give the calculation with its assumption, no single "divided by 1.6" in the summary.
- Citation of the search extract about a 35 kW product.

## Frame

At most 40 pages with references; cut in lesson g and k first. Order: program and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 35`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

Done: all rulings, in program, handover, figures and text. `accept.py 35`: every check exit 0, 32 tests, 40 pages, 0 overflows; all pages viewed.

Calculated, and where it differs from a ruling or a review:
- Dead time 10.5 to 34.7 us: "11 to 35" (S), not 36. First clean sample 27 to 51 us, not 52; bench 287.
- Noise with the gain on, for ONE port: -96 dBm/Hz (6 kW), -93 (12 kW). Needed isolation 94 and 97 dB. E's -90 and 100 dB take 24 kW through one port.
- Limiter directly at the 2.7 ohm input: 0.7 V drive 260 mA, limit 107 mA. It stands one quarter wave before the input (14 mA); the figure has a third line. Its own power rating and turn-on time are not calculated.
- E's faults confirmed at 5970 W (6.8 and 1.7 W; reflected 97 %, not 98); at 12 kW 13.5 and 3.5 W.
- Bench with diodes off: 43.5 dB at 5 pF, 51.5 dB at 2 pF (both assumed).
- Lesson h now uses the six modules of the 12 kW amplifier: 1350 W peak, 128 W mean heat, 25 K, 955 W from the supply, 850 J.

Assumptions A-613 to A-615 are new; A-605, A-611, A-612 reworded. All old handover names kept.
Not done: no curve added for E-S2 (it would not have replaced text).
