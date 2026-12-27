# Chapter 35: plan

## The chapter in four lines
- Opening puzzle: chapter 33 asks 11.9 kW for 15 uT; the preamplifier on the same path dies above 79 mW and must hear the signal microseconds later. Hadi wants to order 12 kW. **How many kilowatts must the amplifier of the 3 T design have (peak, both ports, at its output, for 15 uT), and what keeps the preamplifier alive in the pulse and lets it hear a few microseconds after it?**
- The facts that decide it: a quarter-wave line turns a short into an open and gives only 35 dB with one real diode (a); diodes and coil need microseconds (b, d); an amplifier that is merely "not driven" is far louder than the coil (e); the field per watt of the coil is not measured (i, j).
- The answer (j-size): 24 kW, two ports of six 2 kW modules: a middle value of the range 16 to 30 kW; 15 uT for the muscle cylinder of 17 cm radius of chapter 33 (23.4 kW), not for the largest body. Two stages: 1.7 W after the first, 0.5 mW after the second. About 11 us of dead time if the gate is fast, up to 35 us with the slowest gate of the patent (first clean sample 27 to 51 us). Round two: see ch35-rulings.md, log.
- For later chapters (handover): switch isolation, diode times, ring-down, amplifier noise and needed isolation, peak power, gate time, trip time.

## Points of the launch brief, decided
- Hardest picture first with volts and watts: yes, lesson a. Bench: lumped line and crossed diodes, lesson c.
- Pulse through a real curve: lesson g, data-sheet gain curve of a 2 kW transistor; phase is not in that sheet, so the 0.6 dB and 6 degrees of a product stand for the corrected amplifier.
- Classes: only the conduction angle (f); D and E in the supplementary lesson.
- Low-power region of the curve (below 100 W) is not drawn in the sheet: both extrapolations are calculated; the statement holds for both.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-quarter | How does a short protect the preamplifier without shorting the amplifier? | quarter wave: V and I change places | a short-circuit at the preamplifier would short the coil too | switch in two states |
| b-bias | Is 0.1 A enough for 15 A? How fast? | stored charge; it must be removed before receiving | bias must exceed the RF current | table |
| c-bench | 23 m of cable? | L and C make the quarter wave; crossed diodes switch themselves | the simple switch costs nothing | knee pulse and slice |
| d-wait | When may the receiver listen? | clinic: diodes decide; bench: ringing coil | bigger power means longer wait | time line |
| e-silence | Why cut an amplifier that gets no input? | its own noise is 93 dB above the coil | no input, no output | levels |
| f-transistor | Where do the watts come from and go? | swing and conduction angle; efficiency follows the voltage | 75 % always | gain and efficiency |
| g-shape | What does the curve do to the slice? | small values of the pulse get less gain: signal outside the slice | only the peak matters | slices |
| h-heat | Does the pulse melt the transistor? | heat needs milliseconds; mean decides | mean power tells all | junction temperature |
| i-reflect | How does the amplifier know the coil is broken? | coupler reads both waves, with an error set by directivity; hardware trips | forward power is what the coil takes | ranges |
| j-size | How many kilowatts? | size for the poorest calculated body | order what the calculation gives | curve of need |
| k-oncoil (suppl.) | Why not put the transistor on the coil? | current source, switching classes, control loop | – | – |

Ways in: circuit walk, question, wrong part, time line, false belief, data sheet, simulation, power meter, fault, decision.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| B1 to kilowatts, efficiency, Q | chapters 32, 33; j |
| mean power, duty | h; SAR chapter 37 |
| field dependence of power | chapter 33; dropped |
| tubes and solid state, classes, conduction angle | f; derivation 2; tubes dropped |
| transmit chain blocks | map figure, a, f |
| choice of transistor | f (data sheet as dated example) |
| bias point, load line | f; load-line design of the stage dropped: a kW stage must not be built from the chapter |
| L-network, transformer Q | chapter 32 |
| pulsed thermal model | h |
| Saleh gain curve and program | g with a measured curve |
| linearity measures, IM3, back-off | g (slice instead); intermodulation in one sentence |
| predistortion, Cartesian feedback | g |
| droop | h |
| Wilkinson, 90 degree hybrid, combiner loss | f (one dead module); derivation 3; hybrid of ports in chapter 33 |
| coupler, directivity, VSWR, program | i; derivation 4 |
| T/R switch, quarter wave, isolation, insertion loss | a; derivation 1 |
| PIN bias | b |
| T/R time budget | d |
| blanking, timing, logic | e, j; the unfinished Verilog dropped (chapter 39) |
| protection layers, fault tree | i |
| standards | chapter 37 |
| transmit calibration | chapter 33; g (one sentence) |
| specification table | j |
| 2023 to 2026: GaN, near-coil, pTx, open source | k |
| deep learning lowers the power budget | dropped: no source and no use here |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| PIN bias at least 1.5 times the peak RF current, 15 to 20 A | the stored charge decides | 0.1 A stores 1000 nC, a half period moves 38 nC | skyworks2012pin, macom_ma4p7435nm |
| duty mostly below 1 % | the protocol of chapter 14 has the transmitter on for 33 % of the time; the MEAN POWER is 0.7 to 1.5 % of the peak | both numbers kept apart | chapter 14, 33 |
| Saleh model as the curve of the LDMOS amplifier | made for travelling-wave tubes; no rise of gain at small power | curve of a data sheet | ampleon2022art2k0fe |
| line voltage of 2.6 kV compared with a breakdown voltage of 150 V | two planes with different impedance | thermal and voltage limits of the module at its own terminals | data sheet |
| NXP, STMicro, BLF188 recommended | withdrawn or moved | no recommendation; dated example | nxp2026pcn, ampleon_blf188xr |
| 65 V begins with GaN | 65 V LDMOS exists | – | ampleon2022art2k0fe |
| in the fault state the logic releases the preamplifier | dangerous | in every fault the amplifier is off; diodes stay in the protecting state | i |
| efficiency of AB proportional to the square of the amplitude | proportional to the amplitude | 74 % at 2 kW, 38 % at a quarter | data sheet curve |
| invented efficiencies 2 and 7 uT per root kW | – | 0.154 and 0.110 uT per root watt | chapter 33 |

Old programs were run once: Saleh curve: 1 dB point at input 0.349, gain 6.02 dB; coupler: 50 kW forward, 0.5 kW back, VSWR 1.22. The numbers are consistent with their formulas; the model is unsuitable (above), and the coupler program ignores directivity.

## Programs, and the second route
`switch.py`, `amplifier.py`; `test_ch35.py`: two-port matrices, travelling waves, stepping of the stored charge, integration of the clipped sine, energy per cycle, current wave of class B, table against curve of the data sheet, Fourier slice, step responses, power balance of the combiner, turning phases of the coupler.

## Symbols
$Z_0$ 50 ohm; $Z_d$ diode when on; $\tau$ carrier lifetime (b) and $\tau_c$ coil (d); $\Gamma$ reflection; $\delta$ coupler leak; $\theta$ conduction angle; $P$ power; $\eta$ efficiency of the amplifier (chapter 33's field per root watt is written in words).

## Not done, and why
- No design of a kilowatt stage, no bias network values: hazard; must not be built from a book.
- SAR and its supervision: 37. Pulse-by-pulse logic: 38, 39, 41.
