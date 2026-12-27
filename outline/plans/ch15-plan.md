# Chapter 15: plan

## The chapter in four lines
- Opening puzzle: the 64 lines of a head image (224 mm, 3.5 mm pixel) after ONE excitation on the clinical machine. What is the shortest time in which real gradient pulses can travel them in the standard's normal mode, and is the image usable? Usable = a 25 Hz field error moves no point by more than one pixel, ghost below 5 %.
- Deciding facts: shortest pulse (a), sampling on the ramps (e), nerve limit and direction of the readout (f), delay (g), the field itself (i).
- Answer (last main lesson, i): 31.7 ms at least with an effective radius of 0.34 m and the readout left-right (23.5 / 25.6 / 29.1 ms for 0.20 / 0.25 / 0.30 m; front-back 36.8 ms). The machine alone could do 23.9 ms (lesson e), the patient forbids it (lesson f). The group takes ramp 0.16, flat 0.20 ms: 18.6 mT/m, 117 T/m/s, 33.3 ms, 93 % of the limit. 25 Hz moves a point 0.83 pixel. Usable only after the delay is measured (to 110 ns), fat is removed and the shift of far slices is corrected; noise 2.2 times that of 64 readouts of 2 ms.
- Published: `head_epi_line_time`, `head_epi_readout_time`, `head_epi_shortest_readout`, `head_epi_peak_gradient`, `head_epi_slew`, `effective_radius`, `head_epi_rms_gradient`, `head_epi_nerve_load`, `clinical_spiral_time`.

## Items of the book plan
See `ch15-coverage.yml`.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a pulse | shortest pulse of a given area? | triangle until the amplitude limit, then trapezoid | a stronger gradient is always faster | limits as a roof, time against area | trapezoid |
| b timing | when is k = 0 reached? | ramps count in the area; pulses on different axes overlap | the rectangle of ch 13 | timing diagram, bench | gradient raster time |
| c spoil | what if signal is left over? | several turns inside a voxel; equal pair about 180 | one spoiler kills everything | phase of wanted and unwanted signal | spoiler, crusher, rewinder |
| d bandwidth | how long should a readout be? | longest time that fat shift and T2* allow; best SNR at T = T2* | slower is always better | SNR against T/T2* | - |
| e zigzag | how fast can one line be? | sample on the ramps | use the largest gradient | one line, samples | ramp sampling, echo spacing |
| f nerve (turn of the chapter) | may a patient lie in it? | limit on dB/dt depends on duration and axis; the answer depends on the effective radius | only the slew rate matters | swing against duration | PNS, effective duration |
| g delay | why a second head? | opposite lines shift oppositely | 2 us is nothing | k lines and image; slope | gradient delay |
| h paths | would another path be better? | each path turns the same fault into another | spiral always wins | 3 x 4 images | spiral arm |
| i field | path right, place right? | nonlinearity, concomitant field, sound; the answer | - | warped grid | gradient nonlinearity |
| j moment (supplementary) | blood moves | first moment | zero area = zero phase | two phases | gradient moment, flow compensation |

Ways in: a wrong area; a timetable; a trace of the last excitation; a request of the imaging technologist; Hadi's proposal; the technologist's question; a picture with two heads; a competitor; a ruler that is wrong; blood.

## Knowledge inventory of the old chapter

| Item | Kind | New home |
|---|---|---|
| gradient vector, Bz only, k as integral, phase, signal equation | derivation | duplicate of ch 13 |
| concomitant field, 1.5 T example | derivation, number | ch 7, 13; use in i |
| gradient moments, flow compensation, velocity phase | derivation | j, exercise |
| gradient-echo timing diagram | figure | b |
| frequency encoding, BW, FOV, pixel | derivation | duplicate of ch 13; use in d |
| SNR against bandwidth, voxel volume, averages | derivation | ch 6, 13; design rule in d |
| bandwidth example (fat shift) | example | d (new numbers) |
| readout budget with ramps; prephasing includes the ramp | example | b |
| phase encoding, scan time, DFT along y, motion ghosts | derivation | duplicate of ch 13; ghosts ch 45 |
| partial Fourier | method | ch 13, 46 |
| 3D encoding, sqrt(Nz) | result | exercise 8 |
| order of lines (linear, centric, keyhole) | method | h (one paragraph), ch 16 |
| Gmax, Smax; voltage and inductance | limit | a, exercise 9, ch 31 |
| trapezoid, triangle, critical area, bang-bang | derivation | a (new proof) |
| nerve stimulation | limit | f (corrected) |
| eddy currents, pre-emphasis, trajectory measurement | method | ch 8; g |
| duty cycle, rms, sound | limit | i |
| Cartesian, radial, golden angle | method | ch 13; density in h |
| spiral equation, two regimes, arms, example | derivation | h, key derivations (corrected) |
| EPI, blips, half-field ghost, phase bandwidth, distortion | derivation | e, g |
| table of families | table | h |
| Nyquist for paths, radial number of lines | derivation | ch 13 |
| density compensation | method | h, ch 44 |
| point spread sinc, jinc, windows, zero filling | derivation | ch 4; disc in h |
| lab: trapezoid, four paths, images | code | companion program (redone) |
| head gradients, MAGNUS, Connectome 2.0 | data | box in f |
| portable low field | data | ch 26 |
| open sequence tools, learned paths | survey | ch 40, 42, 47 |
| 29 exercises | exercises | 11 exercises, the rest duplicated ch 13, 18, 44 |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| PNS limit: "20 T/m/s (1 + 0.36/t)" as a limit of the slew rate; a 60 mT/m reversal at 150 T/m/s is "3.9 times over" and needs 2.6 ms | 20 is in T/s and limits dB/dt, so a radius (m) is needed | f: with 0.34 m the reversal is over the normal-mode limit, but by a factor below 2; duration, axis weight and the 80 % decide | MHRA 2026, appendix 2 |
| "effective" duration = ramp time, chronaxie 0.2 to 0.6 ms | definition is swing / largest rate; the constant is 0.36 ms | f | MHRA 2026 |
| far from the centre the spiral is "almost radial, little curvature" and k grows with t | for many turns it is almost a circle, radius of curvature = k; at constant speed k grows with sqrt(t) | h, derivations | own derivation, numerical spiral |
| near the centre the angular "acceleration" is the reason of the slew limit | the speed is limited by sqrt(k S): the limit is the centripetal term everywhere until Gmax is reached | derivations | own derivation |
| spiral example: 28 ms "limited by amplitude, slew neglected" | the slew limit decides: with S = 200 the head spiral never reaches Gmax | h | program |
| lab weights the spiral with the radius although the samples are already spread evenly | result shows edges only (code run) | program: weight = area belonging to each sample | program |
| EPI needs "the highest gradient" | the best peak is 36.6 mT/m for the machine alone and 19.9 mT/m with a patient, not 45 | e, f | program |
| fat shift 3.5 ppm, 224 / 448 Hz | book value 3.4 ppm, 434 Hz at 3 T | d | facts file |
| MAGNUS 200 mT/m, 500 T/m/s; clinical 30 to 80 | product 300 and 750; strongest cleared whole-body 200 | f | facts file |
| sound 110 to 130 dB(A) | no source | measured 82.5 to 118.4 dB(A) | Price 2001 |
| Hamming width "1.5 times" etc. | belongs to ch 4 | - | - |
| patient: "the slew limit can never fall below 20 T/m/s" | same unit error | deleted | - |

## Programs, and the second route
`companion/ch15/gradients.py`. Second routes: linear programming for the shortest pulse; brute force over peak and slew for the nerve limit; arrows (ch 13) for the sign of a delay; time average of the exact field length for the concomitant term; cumulative sum for the spiral.

## Symbols
S slew rate (ch 13 has s for the signal), A area, T duration, t_r ramp, tau delay, T_L time of one line, M_0, M_1 moments (M is magnetization: warned in j), a radial growth of the spiral, r distance.

## Not done, and why
- Encoding with fields that are nonlinear on purpose, learned trajectories: no source opened; chapter 47.
- Clause numbers and full text of IEC 60601-2-33: not available; quoted as given by MHRA 2026. How the standard combines axes in time is therefore open.
- Fat suppression: chapter 16 or 14 must teach it (needed here).

## Changes proposed for shared files
- Glossary: trapezoidal gradient is «شیب ذوزنقه‌ای»; the chapter writes «گرادیان ذوزنقه‌ای» («شیب» is a slope). Row "spoiled" («اشباع‌شده/خراب‌شده») should follow «واهم‌فازساز».
