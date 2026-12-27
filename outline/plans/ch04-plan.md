# Chapter 4: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a tube of water, a spectrum with two lines. The second line stands at +180 Hz
  when the file holds 1000 values a second and at -320 Hz when it holds 1250. Nothing in the room has changed. **At what distance
  from the reference does the second oscillation really lie, and what must change in the recording so that the line does not appear?**
- The facts that decide it: a periodic current has harmonics far above its own frequency (a); a line that does not decay is narrow, so
  it is not water in this magnet (e); samples know only the folded spectrum, so each file leaves a row of candidates (g, j); two rows
  have one common member (j); after folding a filter comes too late (j).
- The answer on the last page: +2180 Hz on the axis, that is 2180 Hz BELOW the reference, the 21st harmonic of a supply at 101.265 kHz.
  Choice: low-pass filter on the 5000 values a second BEFORE four of five are discarded; then 1000 a second is enough.
- What later chapters need: one kernel, exp(-i 2 pi f t) and exp(-i 2 pi k x), no other factor; sinc(x) = sin(pi x)/(pi x); step in one
  variable = repetition at 1/step in the other; range = detail 1/range. No number is published by name.

## Items of the book plan

| Item | Lesson |
|---|---|
| Fourier series/transform intuition and the convolution theorem | a, b, c, d |
| Sampling, Nyquist, aliasing | g, i, j |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-series | How can a circuit at 101 kHz disturb a receiver at 2.1 MHz? | A periodic wave is a sum of oscillations at whole multiples of its frequency. | it cannot | square wave from 1, 3, 11 terms; its coefficients | Fourier series, harmonic |
| b-transform | How to find the frequencies in a record that does not repeat? | Turn back with a trial frequency and add; the sum is long only where they agree. | differentiate, count zeros | arrows for four trial frequencies | Fourier transform, spectrum |
| c-rules | What happens to the spectrum when the pulse becomes four times shorter? | Short in time is wide in frequency; delay changes only the phase. | the spectrum becomes narrower | two pulses, two spectra | (rules) |
| d-convolution | How to calculate a blur, and undo it? | A blur is a convolution; in the spectrum it is a product. | average of all points | three panels in space, three in k | convolution, impulse response, transfer function, PSF, low-pass filter |
| e-record | How long must we record to see two lines 7.2 Hz apart? | A record of length T gives every line a width of 1.2/T. | more values a second | three lengths | — |
| f-ringing | Are the stripes beside an edge in the object? | A cut spectrum gives an overshoot of 9 %, whatever the range; only the distance shrinks. | with more data they vanish | edge with two ranges; with a window | Gibbs ringing, window |
| g-sampling | What do samples know about the time between them? | Samples know only the folded spectrum; without overlap it is the whole signal. | nothing / everything | copies at two rates | sampling, theorem, Nyquist frequency |
| h-dft | Which frequencies belong to the 200 numbers that a program returns? | N values in, N points of the spectrum out: range 1/dt, step 1/T. | zero filling improves resolution | on and between two points | DFT, FFT, leakage, zero filling |
| i-space | Why does one side of the orange appear on the other side? | A step in k repeats the picture at 1/step. | motion | orange in two fields of view | field of view |
| j-alias | Where is the second line really? | Different oscillations with the same samples cannot be told apart; act before sampling. | a filter on the file | same samples; two rows of candidates; spectrum after the filter | aliasing |
| k-functional (suppl.) | What does "every signal is a sum of oscillations" mean exactly? | Orthogonal functions, equal energy, and which theorem needs which condition. | — | table of conditions | Dirac delta |

Ways in, in order: a a disbelief; b something done with a pencil; c a decision on the pulse; d a photograph; e a measurement plan; f a
question of the radiographer; g a dispute; h a list of numbers; i an orange; j a film wheel; k an objection of a mathematician.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Fourier series, orthogonality, coefficients, real form | derivation | a |
| exponentials as eigenfunctions of linear shift-invariant systems | concept | d |
| convergence in the mean, at a point, at a jump | theorem | a (jump), k (conditions) |
| square wave, 1/n, smoothness rule, energy, sum pi^2/8 | example | a, exercise 1 |
| Gibbs overshoot, Dirichlet kernel, Si(pi) | derivation | f, key derivation 3 |
| series to integral, convention | derivation | b |
| existence L1, L2, distributions | theorem | k |
| table of rules; proofs of shift, scaling, derivative | derivation | c |
| Hermitian symmetry, partial Fourier | result | c (one sentence, Ch 18), exercise 4 |
| rect and sinc; RF pulse to slice thickness | pair, example | b, c; slice: Ch 14 |
| Gauss pair, spreads, uncertainty | derivation | key derivation 2; k |
| delta and constant | pair | k |
| Hilbert space, unitarity, completeness, noise stays white | concept | k |
| Hermite functions, fractional transform | aside | k (half a sentence): used by no later chapter |
| convolution, proof, dual, filter, PSF | derivation | d |
| PSF width, criterion for two points, Hann | example | e, f (corrected) |
| circular convolution | trap | h |
| comb, its transform, Poisson | derivation | key derivation 4 |
| ideal sampling, copies, theorem, Shannon formula | derivation | g |
| alias formula, table 60/150/240 | method | j, exercise 9 |
| chemical shift near the edge of the band | bridge | Ch 15, 45 |
| wrap-around, analog filter in readout | bridge | i, j; Ch 36 |
| readout example 100 kHz, 256 | example | exercise 7; SNR against bandwidth: Ch 6, 13 |
| band-pass sampling, jitter | derivation | example 3, key derivation 6, exercise 11 |
| DTFT | concept | g (periodic spectrum, without the name) |
| DFT, matrix, unitarity | definition | h, k |
| FFT, butterfly, cost | derivation | h, key derivation 5 |
| leakage, scalloping, zero filling, fftshift | result | h |
| table of windows | data | f, recalculated |
| Kaiser window and its formula for beta | method | Ch 36, 44 (carry list); named in f |
| k-space: FOV, pixel, N; example 24 cm | relation | i (rule), Ch 13 (machines) |
| five code laboratories | code | companion program, exercises 12, 14 |
| "advances": CS, deep learning, open source, low field | news | Ch 18, 46, 47, 40, 26 |
| 32 exercises | exercises | 14 with answers |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| Aliasing "is irreversible: no processing can separate the frequencies" | Too strong. A second file at another rate, or knowledge of the band, decides; band-pass sampling, taught two pages later, lives from it. | One file alone cannot tell; what overlaps is lost; outside knowledge or a second rate can decide. | j; tests |
| Two equal points at the first zero of the PSF are "just resolved" (Rayleigh) | For in-phase points the image has 1.27 in the middle against 1.00 at the points: one patch, no gap. The Rayleigh rule is for intensities. | 1/(2 kmax) is the pixel; whether two points are separated also depends on their phase. | own calculation, test |
| Slope rule: k times differentiable gives 1/n^(k+1) | A k-times differentiable function guarantees only 1/n^k; the extra power needs a piecewise smooth next derivative. | jump 1/n, corner 1/n^2, with the condition. | derivation; triangle in the program |
| Lines stand at +frequency; the signal of a spin is exp(-i w0 t) | The two are not reconciled: with this kernel a frequency above the reference stands on the negative side. | line at -Df, said in b. | story.md; test with Ch 2 |
| Fat 220 and 440 Hz | Shared value is 217 and 434 Hz. | 3.4 ppm; here 7.2 Hz at 50 mT. | story.md |
| 2D FFT of 256 x 256: 1.05 million operations, 4000 times fewer | counted N per stage; a butterfly has ONE product for two outputs. | 524 288 products, 8192 times fewer. | count; key derivation 5 |
| N samples "from -kmax to +kmax" | With N steps one end is missing. | the interval is half open. | h |
| Lab 5: noise in the image "is proportional to the number of samples" | the program shown has equal variance in both, because its transform is unitary. | the scaling decides; unitary: equal. | old code, run 2026-12-24 |
| Exercise 21: "smallest n" of the band 120 to 124 MHz | the LARGEST n gives the lowest rate; and there (n = 31) both limits are 8 MHz: no margin at all. | condition with zones; example with margin. | key derivation 6 |
| Samples at twice the highest frequency suffice (">=" in places) | equality fails: cos at exactly half the rate can give only zeros. | strict inequality. | g |
| Windows "suppress" ringing; cost only stated | the numbers were recalled | recalculated by two routes: 1.21, 2.00, 1.82, 2.30; -13, -32, -43, -58 dB; overshoot 9.0, 0.6, 0.2, 0.02 % | program; Hann also in Smith 2011 |
| Citations of the "advances" section | news, not opened | removed | |

## Programs, and the second route that could disagree with them

`companion/ch04/fourier.py`, tests in `test_fourier.py`. Second routes: the two files built from the stream itself against the row of
candidates; the turning magnetization of Ch 2 for the sign; averages against the formula of the coefficients; direct sums against rules and
pairs; FFT of sampled windows against the sum of sincs; the series of the square wave against the sine integral; numpy's FFT against the own.
Shared by both routes, so not tested: the sign of the kernel, a perfectly constant disturbance, no noise in the opening files.

## Symbols

$s(t)$, $S(f)$; $f$ turns per second, position on the frequency axis; $\Delta f$ Larmor minus reference; $T$ length of the record ($T_p$
period, $T_2^*$ by its name); $\Delta t$, $f_s=1/\Delta t$; $N$; $n$ counts samples and harmonics, $m$ counts points of the DFT and copies;
$h$, $H$ impulse response and transfer function; $x$, $k$, $k_{max}$; $\rho$ object.

## Not done, and why

Signal equation, gradients, numbers of the machines: Ch 13. Slice profile: Ch 14. Mixer, analog filter, CIC: Ch 36. Gridding: Ch 44.

## As written (round two, 2026-12-24)

- Lesson e carries the starting phase: 1/gap in phase, 1.5/gap for every phase; lesson f points back to it. Example 4.1 records 512 values.
- The line is not from the tube because it is narrow AND at least 94 ppm from the water (assumption A-083: 15 ppm for protons).
- Lesson j: Hadi predicts 2180 Hz, then keeps all 5000 values (figure clean, upper panel). That plot cannot exclude -2820 and 7180 Hz, which
  fold onto 2180 at 5000/s as well; the frequency of the supply does.
- Two equal sets of samples (figure same) now open the general sum in lesson g; the Shannon series is proved in the key derivations.
- Windows: none and Hann only. Hamming, Blackman, circular convolution as a topic: Ch 44. Variance after a window: Ch 6.
- The orange is 90 mm in fields of 120 and 60 mm. 1/(pi T2*) is the real part of a line; the magnitude is sqrt 3 wider (74 Hz).
