# Chapter 6: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a printed plastic block was under water; a hidden crack may hold water; sawing destroys
  the block. In the magnitude image one pixel reads 32, the others 12 on average. **With what probability is there water in the block, and
  which measurement lets the group decide about the saw?**
- The facts that decide it: 100 pixels, so a rare value is not rare (b, e); repeats help only against independent errors (c); magnitude noise
  has no mean zero, so average the complex values first (e); a coil without signal takes interference away (g); threshold written before the
  data, and the prior of 10 in 200 (j); second echo tells water from liquid resin (i, j).
- The answer on the last page of lesson j: water, more than 99 %, IF T2 of the two liquids is as assumed, there is no third liquid and the noise
  model holds. First image: 5.9 % only if the test had been fixed beforehand; exactly 32 gives ratio 0.97 and 4.9 %. 16 NEW complex averages,
  sigma 2, threshold 10: another pixel has 19.9 = 4.0 +- 0.4 microlitre; second echo (50 ms) 15.2. Limit: 2 microlitre is found in 54 % only.
- What later chapters need: sigma is the standard deviation of ONE component; SNR = A/sigma (amplitudes); 4kTRB with positive frequencies and
  r.m.s.; threshold formula; C = L L^T; bound 1/I.

## Items of the book plan

| Item | Lesson |
|---|---|
| Random variables, distributions, noise models (thermal) | a, b, c, d, e |
| SNR, estimation, statistics used throughout imaging | f, g, h, i, j, k |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-readings | What to write down of ten different readings? | mean and root mean squared distance | average distance | histogram and density | random variable, density, variance |
| b-gauss | Can noise alone give 132 where 100 is right? | sums are Gaussian; among many readings large errors are normal | below 1 % for 100 readings | 1, 2, 12 errors | Gaussian, central limit theorem |
| c-average | Why does the error stop falling after 64 images? | variances add; a shared error does not average away | 20; or more noise at night | error against N | covariance, correlation, standard error |
| d-thermal | How much of the noise is the amplifier's? | 4kTRB; small sources hardly count | most of it | source and shares | thermal, white noise |
| e-magnitude | Why is the mean of empty pixels 12 and not 0? | magnitude of noise is positive: Rayleigh, Rice, bias | water everywhere | clouds; densities | Rayleigh, Rice, bias |
| f-snr | Did the new cable raise the SNR from 20 to 30? | difference of two images measures noise where the signal is | yes | regions | SNR |
| g-channels | What use is a coil that sees no water? | known covariance lets us subtract noise; whitening | weight 1; none | cloud before and after | (matrix, Cholesky: key derivation 6) |
| h-likelihood | How much water, from four magnitude images only? | take the value for which the data are most probable | mean 17 | two likelihoods | estimator, likelihood |
| i-echo | Where to put the second echo to tell water from resin? | largest difference of the two predicted signals: 40 ms | as late as possible | two decays | echo |
| j-decision | From which number on do we say "water"? | sensitivity, specificity AND prior | 54 % | the two images | Bayes, test words |
| k-bound (suppl.) | Best spacing to MEASURE T2? | derivative and noise bound the variance; 110 ms, not 40 | 40 ms again | error against spacing | Fisher information, bound |
| l-prior (suppl.) | Report 26 or less? | prior counts as one more reading | 26 | - | MAP |

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Kolmogorov axioms, sigma-algebra | definition | dropped; probability as share, a |
| density, distribution function, moments | definition | a |
| root N rule | derivation | c |
| moment generating function, CLT | derivation | b, key derivation 1 |
| change of variables | method | used in e (rings), not named |
| Gaussian, circular complex Gaussian | definition | b, e |
| uniform, quantization | derivation | b, exercise 2; converters: Ch 36 |
| exponential, Poisson | table | dropped in round two |
| Rayleigh, Rice, bias, E[M^2] | derivation | e, key derivation 3 |
| noncentral chi, arrays | result | g (one sentence), exercise 5; rest Ch 34 |
| thermal noise, transmission line | derivation | d, key derivation 2 |
| body noise, coil against body | result | Ch 32 |
| noise figure, Friis | relation | noise figure: d, two sentences; Friis: Ch 34 |
| noise from k-space to image | bridge | e; scaling of the FFT: Ch 13, 44 |
| SNR equation, voxel, time | relation | f |
| Ernst angle | result | Ch 12, 16 |
| exponents of B0 | result | Ch 32 |
| measuring SNR | method | f |
| MLE, criteria of estimators | method | h, k |
| CRLB, T2 mapping | derivation | k, key derivation 5 |
| MAP, regularization | derivation | l; Ch 46 |
| Rician correction of maps | method | h, example 2 |
| code laboratory | code | companion program; old code run 2026-12-24 |
| news 2023-2026 | news | EDITER in g; denoisers Ch 47; rest dropped |
| (new) covariance of channels, Cholesky | derivation | g (two channels), key derivation 6 |
| (new) sensitivity, specificity, predictive value | method | j, example 1 |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| SNR about 1.91 is a "limit" of A/sigma | 1.913 is the smallest ratio mean/std of the MAGNITUDE, at A = 0 | used only as a test of the background | program |
| Koay corrects "a single measurement" | needs mean and standard deviation | so said | abstract |
| precision of T2 improves with the square of SNR | variance falls as 1/SNR^2, the error as 1/SNR | eq. t2 | key derivation 5 |
| second-moment correction gives the true T2 | mean 57.7 for a true 60: over-corrects | table of example 2 | 3000 trials; old code itself gives 57.9 |
| background "always underestimates" with sum of squares | true of the mean method (0.32); std method 0.95 | table methods | 400 trials |
| Nyquist: energy leaves in 2L/v | half the energy each way, transit L/v | key derivation 2 | derivation |
| MLE is the best estimator | only asymptotically | k | simulation at low SNR |
| dither needs noise of at least one step | half a step is enough in practice | b | simulation |
| background std gives SNR 30.55, "naive" | right, kept: factor 1.526 | f | old code run |
| citations of the news section | not opened or not supporting | removed | |

## Programs, and the second route that could disagree with them

`companion/ch06/noise.py`, tests in `test_noise.py`. Second routes: counts in simulations against formulas (false alarms, predictive value, floor,
Rice moments, bound); scipy.stats.rice against own density; numerical minimum against 1.109. Shared by both routes, so not tested: Gaussian,
stationary noise, independent pixels, all the water in one pixel.

## Symbols

sigma: std of one component; s: std from readings; A signal without noise; M, m magnitude; N repeats; B in this chapter bandwidth (said in d);
T temperature, T_2 by name; C covariance; L Cholesky factor; **s** pattern of signal, s_k signals in the bound; rho correlation; R resistance.

## Not done, and why

Friis for real chains, converters: Ch 34, 36. Field dependence, body noise: Ch 32. g-factor: Ch 18. Hypothesis tests with p-values: not needed.
