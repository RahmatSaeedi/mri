# Chapter 32: plan

## The chapter in four lines
- Opening puzzle: two receive loops of one radius, wire (1 mm) and tube (6 mm). On the table the tube has the higher Q at both frequencies. Beside salt water it gives 1.88 times the SNR at 50 mT and 1.01 times at 3 T.
  **Where does the noise come from, and which radius, number of turns and number of segments should the receive coil of each machine have for a point 4 cm deep?**
- The facts that decide it: the signal of both loops is the same, so only the total resistance matters; the water adds 5 mohm at 2.129 MHz and 13 ohm at 127.7 MHz to 9 to 44 mohm and 0.26 to 0.6 ohm.
- The answer (j-choice): 50 mT: coil noise, radius about 4 cm, low-resistance copper, about ten turns, one or two segments (1.97 times the first loop). 3 T: noise of the object, one turn, radius about 2 cm, two segments (1.4 to 1.5 times); the conductor matters 1 % at 5 cm and 8 % at 2 cm.
- Same tank, same sequence, same amplifier, each loop tuned for its machine: excludes other explanations.

## Items of the book plan
| Item | Lesson |
|---|---|
| resonance, B1, reciprocity, noise and SNR | a, c, d, e, f, h |
| design framework for transmit and receive coils | b, g, i, j |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-resonance | What does the capacitor do? | cancels wL; multiplies signal and noise by Q | Q improves SNR | (table) |
| b-match | Why two capacitors? | C_t sets the real part of the INVERSE of the impedance, C_m removes its imaginary part | C_t tunes, C_m matches, independently | circuit and impedance path |
| c-field | How much field for one ampere, one watt? | beta by geometry, efficiency by geometry and R | small loop always stronger | two curves |
| d-signal | How large is the signal of a voxel? | w beta M V over sqrt R | – | – |
| e-rotating | Why is the 3 T image lopsided? | with the spins to transmit, against them to receive | tilted loop | ellipses; four maps |
| f-noise | Where does the added resistance come from? | induced currents heat the water, and what heats makes noise | no wire, no resistance | loop over water, circuit |
| g-measure | How to see R_c and R_b on the bench? | two Q values | high unloaded Q = good coil | set-up; widths |
| h-frequency | How does SNR grow with the field? | 7/4 or 1, real loops between | 3600, or 60 | two log plots |
| i-radius | Which radius? | d with coil noise; 0.45 d with body noise only ON the surface; with a gap the resistance of the loop stops the shrinking | radius of most signal | two curves |
| j-choice | Turns, segments, answer | turns change impedance; segments lower voltage | ten turns, ten times better | voltage along the loop |
| k-pair (suppl.) | Two loops side by side | f0/sqrt(1 ± k), seen when kQ > 1 | no split = no coupling | split curve |
| l-quadrature (suppl.) | Second loop at right angles | sqrt 2 and half the power | factor 2 | block diagram |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| series RLC, Q, bandwidth | a (chapter 2 has the derivation) |
| ring-down | exercise 3; chapter 5 |
| parallel resonance | dropped: the matching network is solved directly (b) |
| loop field on and off axis | c; e (numbers); program |
| rotating components | e |
| linear against quadrature | l |
| saddle, birdcage | chapter 33 |
| reciprocity | d; derivation 3 |
| Johnson noise | chapter 6; f |
| skin effect R | chapter 8; a |
| sample resistance | f; derivation 2 |
| crossover frequency | h |
| loaded and unloaded Q | g |
| intrinsic SNR, exponents | h |
| noise figure, Friis | chapters 34, 36 |
| matching, distributed capacitors | b, j |
| detuning, T/R switch | chapters 33, 35; one safety sentence in the scope |
| overlap decoupling | chapter 34; k shows the split |
| news with unread citations | dropped |
| Python lab | companion program |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| ring-down to 1 % amplitude 1.84 us (code run today) | used the energy time constant Q/w for the amplitude | amplitude constant is 2Q/w: twice as long | derivation; chapter 5 |
| body resistance grows as the fifth power of the radius, for surface loops too | that is a ball inside the coil | loop on a half-space: third power | derivation 2, two numerical routes |
| best radius of a surface coil equals the depth | true only for coil noise | d for coil noise, d/sqrt 5 for body noise | derivation, test |
| C_m in series in the text, C_t in parallel in the figure | two circuits mixed, never solved | one circuit, solved and checked | b, test |
| Q ratio of 3 to 5: 80 to 90 % of the noise comes from the patient | ratio 3 gives 67 % of the noise variance, ratio 5 gives 80 % (82 % and 89 % are the relative SNR) | 1 - Q_l/Q_u is the share; its root is the relative SNR | g |
| high Q lowers noise by its narrow band | noise per hertz and signal rise together | resistance decides | a |
| SNR formula with receiver bandwidth and time together | counts the bandwidth twice | time only | d |
| practical exponent 1.7 to 1.8 from 1.5 to 3 T | no source; body noise gives about 1 | measured values quoted with conditions | h |
| Litz wire recommended in general | strands do not help at clinical frequencies | low field only | j |

## Symbols
a loop radius; r_w wire radius; d distance from the plane of the loop; beta field per ampere; R_c, R_b; Q_u, Q_l; X reactance left after C_t; k coupling (in derivation 2, k is the radial wave number).

## Programs
companion/ch32/coil.py, 12 tests; values handed on in expected/handover.json.

## Not done
No loop was built. Hoult and Richards 1976 and Hoult 2000 could not be opened. No measured Q ratio of a named 3 T coil with its full text was found; the abstract of Kumar 2009 is used.

## Round two (2026-12-24)
- People: مریم asks in lesson h, نیلوفر (imaging specialist) makes the image in lesson e on the 3 T scanner of a hospital; pulse 90 degrees on the axis (97 and 58 degrees at the sides, signal 1.58 and 2.26).
- Lesson e: two crossed loops with one phase shifter (new figure `ch32-twoway`) before the phasor steps; new table of the lopsided image.
- Lesson i: bridge table (5 radii, 3 rows) from 0.45 d to 2.2 and 1.8 cm. Lesson j: turns without a fixed copper area, rule for another machine, line for 0.3 T.
- Program: `limits()`, `flip_image()`, `curves()`; output `expected/h_limits.txt`. The loss model (capacitor Q 1000) is unchanged.
