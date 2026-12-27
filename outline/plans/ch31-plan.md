# Chapter 31: plan

## The chapter in four lines
- Opening puzzle: simulation of the y axis of the 3 T paper design, phantom in the bore. Two equal pulses of 45 mT/m, 20 ms flat, 10 ms apart. Plate of the amplifier: 1200 A, 2250 V; need of one rise 1201 A and 2181 V. The first rise is right, everything after the first flat top is late; more loop gain does not help; the second pulse alone is right.
  **Why does an amplifier that makes the first rise right make the second one late, and what must the order sheet hold besides 1200 A and 2250 V so that both are right?**
- Facts that decide it: the current is stored energy that comes from a capacitor; the coil turns 163 kW (cold) into heat during a flat top; 20 kW come from the mains; the loop hides the falling voltage until none is left.
- Answer (j-sheet): the bank fell from 2250 to about 1830 V before the second rise, which needs 2181 V. Sheet (round two, copper of chapter 30): 2600 V full, 2390 V with margin left at the end of the LAST rise, 1300 A, bank 12 mF (40.6 kJ) with 20 kW, or 3.5 mF with 115 kW; or a slower rise with the old plate (up to 140 T/m/s).
- For later chapters (handover): voltage, current, bank, supply, loss, ripple, delay, error area allowed, bench heat.

## Points of the launch brief, decided
- "Amplifier sets the voltage and current follows, or 2 MVA come from the mains": lesson a, own balance in numbers.
- Switch that knows only full voltage: b (one coil, one period, hand numbers), c (out of step).
- Ripple from the picture: d, area error of the row; slow errors decide, not ripple.
- Loop by hand table before transfer function: e. Feed-forward: f. What the loop cannot see: g.
- Switches: h with two data sheets; heat path points to 35.
- 3 T choice: j. Bench: k (supplementary). Safety: i, warning at the start.
- "50 measures the field": chapters.yml gives materials there; field measurement points to 57.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-energy | Do 2.6 MW come from the mains? | current is stored energy; it goes back and forth | yes | current and power of a pulse |
| b-switch | How does an on/off switch make 60 V? | mean voltage; the coil smooths | current jumps with the voltage | bridge states |
| c-steps | How does ripple shrink without faster switches? | smaller steps, more often | twice the bridges, half the ripple | three waves |
| d-tolerance | How much ripple does the image bear? | area of the error decides | 0.1 A everywhere | table |
| e-loop | Why not more gain? | correction acts on old news | more gain, less error | error step by step |
| f-forward | Who makes the ramp then? | model first, loop for the rest | the loop makes everything | block diagram |
| g-field | Current right: field right? | the loop does not see the cryostat | yes | gradient and current |
| h-heat | Which switch? | conduction and switching loss | better switch, only smaller | loss against frequency |
| i-fault | How is the energy led away? | off means the coil drives the capacitor | off means zero | table |
| j-sheet | Answer | voltage at the last rise, energy | 2600 V | bank voltage |
| k-bench (suppl.) | Linear or switched on the bench? | heat of the transistor and noise at the Larmor frequency | clinic made small | table |

Ways in: false belief, hand calculation, picture, question of the image, table, block diagram, measured field, data sheet, fault, decision.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| V = L dI/dt + RI, peak VA | a, j (values of chapter 29) |
| energy recovery, capacitor size, droop | a, j |
| linear and switching stages | a (one sentence), h, k |
| H-bridge, PWM, duty, ripple | b |
| cascaded and interleaved bridges, filter | c; derivation 1 |
| dead time | b, i («وقفه کلیدزنی») |
| IGBT, SiC, GaN, loss formula, junction temperature | h; heat path chapter 35 |
| PI loop, bandwidth, phase margin, delay | e; derivation 2 |
| feed-forward, digital control, wind-up | f |
| current sensor | d, f |
| pre-emphasis, eddy currents, GIRF | g; theory chapters 8 and 29 |
| cross terms and B0 terms | g, one sentence; chapter 29 |
| protection, interlocks, faults | i |
| nerve stimulation | i, j; chapters 15, 29 |
| bench amplifiers, open source | k |
| state of the art | c, h, j |
| coupled coils, sign conventions | chapter 29; dropped |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| Connectome 2.0 more than 1500 A | – | 1200 A, 2250 V, two amplifiers for each axis | huang2025connectome2, facts |
| research systems rely on multi-kV SiC multilevel stages | no source | published prototypes 2100 and 2700 V, two bridges, 1700 V SiC | wang2016sic, wang2018sic |
| SiC gradient amplifiers switch at 50 to 100 kHz | – | 31.25 kHz for each switch, 125 kHz at the output | same |
| coil 700 uH, 0.2 ohm, 600 A | not our coil | values of chapter 29 | handover |
| ripple must be below 0.1 A | habit; costs MHz | 6.5 A at 125 kHz makes 6 % of the allowed area error; 0.3 A for 0.2 ms makes all of it | lesson d |
| N bridges make the ripple N times smaller | worst case is N squared for bridges in series | steps N times smaller and N times more often | derivation 1 |
| 10 to 20 % voltage headroom by rule | with an actively shielded coil the pre-emphasis needs about 1 %; the bank decides | budget line by line | g, j |
| capacitor sized for the energy of one ramp | the flat top takes 14 times more | energy of the train until the last rise | j |
| microampere precision of linear stages | no source | dropped | – |

Old code: ideas used, not the values.

## Programs, and the second route
`amplifier.py`; `test_ch31.py`: ripple by summing the switched wave; loop by roots and by exact phase; energy balance of the simulation; bank by hand; pre-emphasis applied to a second model of the eddy terms; all-off time by stepping.

## Symbols
$V_b$ bank; $C$; $D$ share of the time on; $f_s$ switching frequency of one switch; $g$ share of the error corrected per step; $K$ V/A; $T$ step 8 us; $T_d$ delay.

## Not done, and why
- No circuit values of gate drive, snubber, filter: hazard; must not be built from the chapter.
- Measured amplifier data for the paper design: none exist.
