# Chapter 53: plan

## The chapter in four lines
- Opening puzzle (round two): in the group's own calculation the supports of the first board rise 10 um with each diffusion pulse and parts of the brain image can lose signal, although the stress is 1/26 of the tensile strength. What may differ inside the head, and what must change how many times?
- Facts that decide it: gamma G delta = 0.214 rad/um (f-phase); natural frequency from sag (e-sag); 1/delta = 50 Hz (f-phase); no material gives a factor 15 to 45 (g-material).
- Answer (j-answer): deformation, not place: 7.3 um between neighbouring voxels, an amplitude of 36 um at 22 Hz falling as 1/f; common shift 0.47 um only between excitations. Stiffness times 15 (75 kg) to 45 (250 kg) from thick strips; the design is tested in every direction and fails: 49 Hz sideways with 250 kg, sound path 0.17 sideways at 15 kg, not pulled out by hand without rollers. The pad under the head counts too.
- Published: clinical_table_design_load, clinical_board_*, clinical_strip_*, clinical_shared_shift_limit, clinical_wave_limit, clinical_iron_weight_distance, bench_stand_*.

Clues that exclude the rivals: gel cannot move by itself; longer repetition time helps, so not a constant sag; the tables carried their load.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-load | Where does the force go? | every force has a path; factor is about breaking only | factor = safe | force path |
| b-pull | Where does iron get pulled? | slope of the field, not field | grows slowly | force over weight |
| c-bolt | Why tighten? | bolt sees only a part of the changing load | tightening adds load | bolt diagram |
| d-bend | What resists bending? | E I, distance squared | strong = stiff | section; moment and sag |
| e-sag | How does Zohreh know 10 Hz? | f from sag | heavier is quieter | rule with boards |
| f-phase | How many micrometres? | 12 degrees per um, difference between pulses | 1 mm | wave and two voxels |
| g-material | Better fibre? | root of E, 1/L^2 | carbon | bars |
| h-elements | Can the program be trusted? | mesh check is not a model check | coloured picture is checked | modes, convergence |
| i-isolate | Soft or stiff? | root two | softer is better | transmissibility |
| j-answer | Answer | window of stiffness | stiffest strip | head motion against frequency (hardest) |
| k-bench (extra) | How is a stand tested? | expected value first | | stand |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| shell stack, load path, floor load | a; floor in chapter 54 |
| shim iron ppm per micrometre, thermal expansion | chapters 27 and 51; not repeated |
| bore liner as shell, buckling | estimate as beam in j; buckling in chapter 25 |
| material table, conductivity | g, data; chapter 50 |
| force on objects, torque, Lenz braking, MR Safe labels, 45 degree test | b; labels and rules in chapter 63 |
| cantilever, 5 Hz rule, docking | d, example 1, e |
| vibration phase, sideband, VC curves | f, i, data; ghosts in chapter 20 |
| transmissibility, damping, two-stage, active, tuned damper | i; two-stage, active and tuned damper dropped (no use in the design) |
| cryocooler vibration | chapter 25 |
| Python lab | companion/ch53, h |
| state of the art, 37 exercises | dropped where unread; 7 exercises |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| f depends only on sag, not on geometry | exact only for a mass on a spring | even beam 1.13 times higher | derivation 2 |
| numerator 1 of the transmissibility comes from the damper | it is the spring; damper gives 2 i zeta r | derivation 4 | derivation |
| aim of 5 Hz for the table | no source; lies in the worst region | at least 1/delta, 50 Hz | f, j |
| limit "nanometres" from a constant gradient | not the measured quantity | difference of mean place in two pulses | gallichan2010vibration |
| VC-B for clinical MRI | table names 12.5 um/s for MRI | that value, and one maker's -80 dB(g) | wesolowsky2012human, siemens2019sola |
| deflection of 45 degrees means safe | only says force is below weight | not used; chapter 63 | |
| component masses and SOTA without source | | dropped | |

## Material values, for comparison with chapter 50
Woven glass-epoxy sheet 18.6 GPa, 1.85, 310 MPa (acculam2016g10; chapter 50 has 45 GPa for unidirectional glass); carbon fabric 67.6, 1.57, 827 (hexcel8552); aluminium 68.9, 2.70, 276 (asm6061datasheet); birch plywood 10.05, 0.716, 40 (upm2015wisaform); titanium grade 2 bolt 103 GPa.

## Programs, and the second route
beam.py: beam elements with shear, strip, person. hold.py: strips in every direction (cross-section, lengthwise). design.py: all numbers. Second routes: exact beam answers; sine series without elements; time stepping of the oscillator; energy of 800 small springs; hand calculations.

## Symbols
u is the sag everywhere; delta is only the pulse length (chapter 17). D difference of place; S shear stiffness; k', m' per metre; T transmissibility (c-bolt: torque T, named there).

## Not done, and why
Clause 9.8 of IEC 60601-1 and its amendments could not be opened. No lifting mechanism, no shell model of the liner, no torsion of the board, no buckling, no floor-carried rival. Left-right motion of real tables and the weight dependence of Berl 2015 are not explained.
