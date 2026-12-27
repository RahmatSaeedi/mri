# Chapter 44: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: two raw files of one phantom (64 lines, 101 spokes), no explanation; the ratio big tube / water comes out as about 1.5 and 1.04. What must be done with each so that both give one picture, and what is the ratio?
- The fact that decides it, and the lesson where the reader meets that fact: every number is a wave with its own k and its own area of k-space (lessons e, f).
- The answer on the last page (number and choice): 1.496 +- 0.008 and 1.509 +- 0.003 (noise), about 0.01 from the choice of the region; written 1.50; drawn 1.5.
- What later chapters need from this one: `bench_spokes_object`, `bench_ratio_lines`, `bench_ratio_spokes`, `gridding_difference_w4_a2`, `radial_noise_factor`.
- Newness: chapter 4 opens with a second spectral line, 13 with two tube arrangements, 18 with skipped lines. None opens with raw files that give a wrong picture.

## Items of the book plan

| Item (`outline/coverage.yml`) | Lesson that covers it |
|---|---|
| 2D/3D Cartesian, gridding, Python lab | a, b, c, e, f, g, j, k, tools |
| Sampling, resolution, FOV | c, d, h |

## Lessons

| Lesson | The one question | The one idea (one sentence) | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a | What does one number do? | It sets one wave across the whole picture | one number = one pixel | build, spike | |
| b | Why four pieces or a chequer? | The FFT wants zero first on both axes | magnitude looks right, so all is right | order | |
| c | Size, direction, place? | step of k = field of view, sign = direction | ellipse = gradient fault | turned | |
| d | Does zero filling separate two tubes? | finer pixels, no finer detail | yes | pair | Kaiser window |
| e | Why not round the positions? | phase error grows with the distance from the centre | half a step does not matter | round | radial spoke |
| f | What weight has a sample? | the area of k-space it stands for | equal | density | Voronoi cell |
| g | How to use the FFT all the same? | spread, transform, divide by the kernel's transform | | kernel | gridding, kernel, deapodization, Kaiser-Bessel, NUFFT |
| h | How many spokes? | free of streaks to Ns/(pi kmax) | copies, as with lines | spokes | streaks |
| i | Is gridding the inverse? | no, the weighted adjoint | yes | adjoint | |
| j | The answer | one picture, 1.50 | | final | |
| k (supplementary) | Memory and time in 3D | order of the steps sets the memory | | tables | |

The ways in, in order: wrong intuition, sum on paper, a dispute, a request, a trace of one sample, a survey, a count, a proposal, a sceptical question, the work order, a machine to buy.

## Corrected

| Old text | Wrong | New | Source |
|---|---|---|---|
| "relative error 0.15 to 0.2 is normal for gridding, iterate the weights" | the 0.190 of the old program is not a gridding error: gridding differs by 0.006 from its own exact sum; the exact sum is 0.189 away from the pixel phantom, 0.12 of it from the missing corners of k-space | error against the exact sum: 0.024 % (W 4, alpha 2) | old program run; `h_kernel` |
| old program: angle pi(3 - sqrt 5) = 137.5 deg called the golden angle of spokes | for lines through the centre it is 111.25 deg (chapter 13) | equal angles; golden angle with gap weights | chapter 13, own run |
| old program: round kernel, division by a product | mismatch | product kernel; round one costs 0.45 % instead of 0.024 % | scratch run |
| centre weight from the area (or 1/(4 n)) | adds a constant background of 3 % | pi h^2/6 for all spokes together | Euler-Maclaurin, test, Joseph 1998 (abstract) |
| error table alpha, W | orders of magnitude only | computed table | `h_kernel` |
| adjoint test "guarantees" the operators | a common error in both passes | stated: necessary, not sufficient | reasoning, `j_adjoint` |
| iterated weights as the cure | better for the spiral, not for spokes | both numbers printed | `f_density` |
| latency numbers, "over 90 %", spiral arm estimate | no source | removed | |
| commercial and open-hardware list | belongs to 40, 47, 48 | removed | |

## Knowledge inventory

| Item in the old chapter | Kind | New home, or "duplicate of ..." |
|---|---|---|
| signal equation, Poisson sum | derivation | duplicate of 4 and 13 |
| FOV, resolution, Gibbs, design example | result | 4, 13; used in c, d |
| readout oversampling and noise | result | 13, 36; used in c |
| 2D DFT separability | result | 4; used in k |
| fftshift, (-1)^m | derivation | b, derivation 1 |
| scaling and noise | result | d |
| phase, magnitude | result | b; statistics in 6 |
| partial Fourier, homodyne | method | 13, 18; named in k |
| 3D FFT, memory | result | k |
| 3D SNR against multislice, elliptical sampling | result | 16, 18; not repeated |
| spokes >= pi N/2 | result | 13; h, derivation 4 |
| spiral | method | 15; weights in f |
| direct sum, FBP, gridding | method | e, f, g |
| ramp, Voronoi, Pipe-Menon | method | f |
| kernels, Kaiser-Bessel, beta, roll-off, error table | derivation | g, derivation 3 |
| min-max, exponential kernel | result | g |
| forward operator, adjoint, test | derivation | i |
| Toeplitz | derivation | derivation 6 |
| libraries | data | k |
| lab program | program | companion/ch44 |
| state of the art 2023-26 | history | 46, 47, 48 |

## Programs, and the second route that could disagree with them
`companion/ch44/recon.py`; `test_ch44.py`: plain sums, quadrature of the kernel and of a disc, random points for the ring area, Gaussian integral for the centre, Bessel series for the streaks, Monte Carlo noise. In scratch only: FINUFFT 2.6.0 (1.5e-10 from the exact sum), SigPy 0.1.27 (0.073 % and 0.024 %).

## Symbols
$h$ step along a spoke; $N_s$ spokes; $w_j$ weight (area); $W$ kernel width, $\mathbf W$ matrix of weights; $\alpha$ grid factor; $\beta$ kernel shape; $C$, $c$ kernel and its transform; $a$ Kaiser window; $R$ streak-free radius; $\mathbf A$ sampling matrix.

## Not done, and why
Decay, field error, delays: chapter 45. Iterative solution: 46. Real data: the bench machine has none yet.
