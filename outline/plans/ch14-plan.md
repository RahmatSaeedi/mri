# Chapter 14: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: which pulse and gradient make a 5 mm slice (width at half height of Mxy) in which the plugged tube is dark; how long and strong on each machine; which pulses of the clinical design meet OUR criterion for heat (2 uT, no limit of the body)?
- The fact that decides it, and the lesson where the reader meets that fact: band and rephasing (a, c), peak B1 of a real refocusing slice (g), energy budget (i, j).
- The answer on the last main page (number and choice): bench 90 degrees, 1.88 ms, 12.8 uT, 10 mT/m, rephaser 11.1 mT ms/m, plugged tube below 0.1 %, magnet within 0.3 degree. Clinic 90 degrees 2 ms 12.1 uT and 120 degrees 4 ms VERSE 4 uT: B1rms 1.82 uT; 180 degrees gives 3.58 uT.
- What later chapters need from this one: `bench_slice_pulse_duration`, `bench_slice_pulse_peak`, `clinic_excitation_duration`, `_peak`, `_energy`, `clinic_refocusing_duration`, `clinic_refocusing_peak_verse`, `clinic_refocusing_energy_verse`, `clinic_transmit_share`, `clinic_b1rms_criterion`.

## Items of the book plan

| Item (`outline/coverage.yml`) | Lesson that covers it |
|---|---|
| Slice-selective, small and large tip pulses, SLR, optimal control | a to g |
| SAR and its constraints | i, j |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-selection | What limits the pulse to one layer? | band / (gamma-bar G) | the transmitter is aimed at the slice | select | slice selection, gradient, bandwidth, carrier, profile |
| b-smalltip | How is the shape of the pulse related to that of the slice? | sum of small arrows = Fourier transform | the pulse did not reach the dark places | arrows | excitation k-space |
| c-rephase | Where is the signal? | half the area reversed | no phase, 100 % signal | rephase | rephasing gradient |
| d-sinc | How long, how strong? | TBW is the sharpness | cutting is free | sinc | time-bandwidth product |
| e-large | Does twice the B1 give 180 degrees over the same slice? | Mz changes and the axes of rotation differ | same thickness | large | |
| f-slr | From profile to pulse at any angle? | two polynomials, reversible | | slr | SLR, optimal control |
| g-refocus | What does a 180 need? | square of b; peak B1 | a 180 is two times a 90 | refocus | refocusing pulse |
| h-neighbours | What moves or weakens a slice? | the pulse knows frequency only | order alternate always helps | fat | crosstalk, multiband |
| i-sar | How much heat? | f0^2 and energy per time | alpha^2 always | energy | B1+rms |
| j-final | Which pulses in the end? | three ways to pay less, each with its price | 0.75^16 | verse | VERSE |
| k-adiabatic (supplementary) | A pulse that does not need the exact B1? | sweep, threshold | | hs | hyperbolic secant |

Ways in, in order: plain sentence against a wrong idea (a), small experiment (b), guess (c), two people both right (d), Hadi's shortcut (e), earlier result (f), Nilufar's question on words (g), general sentence (h), her question of the scene (i), protocol and budget (j), instrument (k).

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| slice thickness, offset | result | a |
| rephasing | derivation | c |
| small tip, k-space | derivation | b |
| spiral and spatial-spectral pulses | method | b (deeper) |
| sinc, window, TBW | method | d |
| failure at large angles | result | e |
| SLR, Cayley-Klein, inverse, ripples | method | f, derivations 1 and 2 |
| optimal control | method | f |
| 180 pulses, crushers | method | g |
| chemical shift, gaps, SMS | result | h |
| SAR scaling and limits, B1+rms | data | i |
| VERSE, low angles | method | j |
| adiabatic pulses | method | k |
| parallel transmission, VOP | method | ch 33, 37 |

## Corrected

| Old | New | How it was checked |
|---|---|---|
| minimum phase pulse needs 20 to 40 % less energy for the same profile | energy depends only on the size of b (with the best A) | derivation 3; test with the two pulses |
| ripple outside of B for a 90 is half the ripple of Mxy | divided by root 2 (filter with gain 1); a complete table derived | derivation 2, test |
| SAR proportional to the square of the flip angle, without condition | only for a fixed shape; a good 180 slice needs 14.5 against 9.9 | SLR pulses, lower bound |
| SAR proportional to B0 squared, without condition | estimate; 3.1 against 4 in published models between 1.5 and 3 T | Yao 2021 |
| SAR is no question at low field | 1.1 W/kg in the head at 47 mT with 10 us pulses | Parsa and Webb 2023, full text |
| core temperature 0.5 degree as IEC limit | 0.7 (IEC); 0.5 is ICNIRP | MHRA 2026, table A2.6 opened |
| a sinc scaled to 180 degrees keeps its slice | 3.3 mm; 5 mm if the angles added | Bloch |
| fat 3.5 ppm | 3.4 ppm, 434 Hz at 3 T | book value |
| three references without support | removed | |

## Programs, and the second route
`companion/ch14/pulses.py`: Bloch rotations against an ODE solver; polynomials against rotations; hyperbolic secant against its exact solution; SLR against SigPy 0.1.27 (outside the project).

## Symbols
delta carrier offset; BW band of the pulse (not of the readout); a, b of chapter 9 (literature: alpha, beta); alpha flip angle; E integral of B1 squared; w = exp(-i phi).

## Not done, and why
SAR in a body (37), parallel transmission (33), echo trains (16), trapezoids (15), slice separation (18), use of saturation pulses (16). The 10 s rule of MHRA (section 3.3.3) holds for SAR in general; the round-one remark "local transmit coils only" was wrong and is withdrawn.
