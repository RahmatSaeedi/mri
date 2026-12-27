# Chapter 13: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: in which order must the gradients be switched for a 64 x 64 image of a closed box, and is one excitation enough? (Two readings, along x and along y, fit two arrangements of two tubes.)
- The fact that decides it, and the lesson where the reader meets that fact: length of the path in k / speed allowed by the gradient, against T2* (lesson j, the last).
- The answer on the last page (number and choice): with these gradients and without 180 degree pulses, no; 64 lines take 117 ms with reversals (75 without them; 53, 42 and 21 ms with ever more optimistic paths), the signal of each pixel falls with 7 ms. 64 excitations, one line each, 64 s. On the clinical machine 33 ms against 46 ms: one is enough.
- What later chapters need from this one: `bench_readout_gradient`, `bench_k_step`, `bench_k_max`, `bench_path_time`, `head_epi_spacing`.

## Items of the book plan

| Item (`outline/coverage.yml`) | Lesson that covers it |
|---|---|
| Derive the signal equation and the k-space formalism rigorously | a, b, c, key derivations 1 to 3 |
| Show how gradients move through k-space | d, f, j |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-sum | What does one coil receive from many frequencies? | one complex number: weighted sum | the coil knows where | chain | signal, receive sensitivity |
| b-gradient | What does a gradient leave in the signal? | phase = -2 pi k x, k = area | arrows at opposite ends cancel for good | turns, area | k, slew rate |
| c-equation | What is assumed? | signal = Fourier transform at k(t), with a time stamp | it is an exact transform | (table) | signal equation, k-space |
| d-journey | How do we move? | gradient = speed; 180 deg: k to -k | prephasing stays negative with a 180 | path | prephasing, gradient echo |
| e-readout | From wanted image to settings | step and range; G dt = step | (none) | readout | readout bandwidth, frequency encoding, oversampling |
| f-second | Why not both gradients at once? | one readout is one line; the data are not an image, the inverse transform makes it | x from one gradient, y from the other | stripes, grid, data | phase encoding |
| g-regions | Can we leave lines out? | centre: large regions; outer part: edges, small objects | centre = contrast of everything | regions | |
| h-hermitian | Can lines be calculated? | conjugate pairs if real | half is always enough | hermit | Hermitian symmetry, partial Fourier |
| i-bandwidth | Does faster reading help? | noise up, displacement down, scan time the same | faster reading, faster image | band | |
| j-coverage | Is one excitation enough? | path length / speed against T2* | a better path would do it | times, coverage | EPI, radial, spiral |

The ways in, in order: earlier result (a), instrument (b), example to general (c), analogy with its limit (d), wanted design (e), tempting proposal (f), experiment (g), earlier rule put to the test (h), Hadi's change (i), Maryam's question (j).

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Faraday, reciprocity, mutual inductance | derivation | ch 7; used in a |
| w0 factor, B0 squared, SNR | result | ch 11, 32 |
| slowly varying envelope | derivation | a, derivation 2 (corrected) |
| quadrature detection, lost sign, receiver ghost | result | ch 11 (h), ch 36, 45 |
| signal equation, 2D from 3D | derivation | a, c, map |
| decay and off-resonance | result | c |
| k, units, period | definition | b, exercise 1 |
| speed, acceleration, corners | result | d |
| moments M0, M1, flow compensation | result | exercise 4; ch 15, 17 |
| field of view, pixel, anisotropic field of view | result | e, f |
| replicas, point spread, Gibbs, Hamming | result | ch 4 |
| readout oversampling | result | e, exercise 9 |
| partial Fourier, homodyne, POCS | result | h; algorithms ch 44 |
| bandwidth trade | result | i |
| DFT, fftshift, density compensation, Ram-Lak | method | ch 4, 44 |
| examples 1 to 3 | data | example 1, f, j and example 3 |
| Cartesian, EPI, radial, spiral, golden angle | result | j, derivation 5 |
| Archimedean spiral formula | design | ch 15 |
| projection-slice theorem | derivation | derivation 4 |
| numerical lab | code | companion/ch13 (new) |
| state of the art, unopened references | data | dropped here; ch 15, 18, 44 |
| 40 exercises | | 11 new ones |

## Corrected

| Old | New | How it was checked |
|---|---|---|
| neglected gradient of the slow parts is below 1e-6 | with a gradient it is 1 % (bench) and 0.4 % (clinical) | gamma-bar G r / f0 |
| demodulation with cos(w0 t + phi) and -2 sin gives the opposite sign to exp(-i w0 t) | receiver 2 exp(+i w t), C = i w0 (bx - i by) | real voltage put through a receiver in a test |
| kx.max() used for the pixel: 4.13 mm | N dk: 4 mm | old code run |
| laboratory: FFT followed by its inverse, error 1e-16 as "check" | direct sum of arrows against the formula | test |
| fat 3.5 ppm, 440 Hz | 3.4 ppm, 434 Hz at 3 T | book value |
| diffusion uses a large zeroth moment | left to ch 12 and 17; area is zero | |
| quadrature ghost at the mirrored point of k-space centre | not here (ch 36, 45) | |
| transverse gradient components always negligible | 106 Hz at 50 mT, 10 mT/m, 5 cm | length of the field vector |
| centre = contrast, edge = detail | contrast of regions larger than 1/(2k) | phantom |
| stronger gradient, faster EPI | not without ramp sampling: 45 mT/m is slower than 30 | search over G |

## Programs, and the second route
`companion/ch13/kspace.py`: arrows turned step by step (no k) against the formula; Runge-Kutta for the sign; real voltage through a receiver; images from the analytic transform of discs.

## Symbols
C receive sensitivity; m slow part of Mxy; rho everything multiplied; Delta f above the reference; T_R; N samples per line. Beta only in derivation 1.

## Not done, and why
Slice selection (14), ramp sampling and nerve limits (15), trains of 180 deg pulses (16), several coils (18), gridding (44), artefacts in detail (45).
