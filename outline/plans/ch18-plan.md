# Chapter 18: plan

## The chapter in four lines
- Opening puzzle: Nilufar's programme of chapter 16 takes almost ten minutes; the patient moves after three. Hadi wants to take one line of four with 64 loops. One of two looks fine, one of four breaks in the middle of the head.
  **How many lines can be left out so that MPRAGE and FLAIR end before three minutes and can still be trusted, and why does the middle break first?** (Trust: white-grey at least 5 sigma everywhere, no signal in the wrong place.)
- Two enemies: sqrt(R) (reading time, no array gives it back) and g (distance FOV/R of the folded points; fields of the loops vary slowly in depth).
- Answer (j, round two): MPRAGE R 2, voxel 1 x 1 x 2 mm, field of view 168 mm (84 values of k), FLAIR R 3 front-back, calibration 4 s: 146 s, 157 s with one idle repetition each; all four 211 s instead of 592 s. White-grey 6.8 at the centre, needs kappa 48 (honest range 55 to 100). The 1.5 mm plan is the refused first attempt (kappa 59, width, time). 32 loops do the same.
- Refused with reasons: R 4 (one direction: g and sqrt R; 2 x 2: sqrt R), calibration inside, slices together, partial Fourier and corners, compressed sensing.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-fold | How do two coils separate two points? | two equations | skipping any line saves time | two points, two coils |
| b-sense | And three, and N coils? | weighted least squares; middle worst | middle is seen best, so it is best | – |
| c-geometry | What does it cost? | sqrt R and 1/sin(theta) | less data, less noise | two vectors |
| d-head | Why the middle? | distance FOV/R | more loops solve it | maps, curve, patterns |
| e-maps | Where do the maps come from? | vector that stays unchanged, eigenvalue 1 | measure once in the factory | eigenvalue map |
| f-kernel | Can the missing lines be made? | neighbours hold them; weights from the centre | GRAPPA is robust to motion by itself | kernel, moved array |
| g-slices | Can one accelerate without sqrt R? | all lines kept; shift the slices | three slices, a third of the signal | shifted slices |
| h-sparse | With one receiver? | sparse, incoherent, non-linear | regular samples are best | 15 pixels |
| i-trust | Is the clean image right? | threshold takes small things; total error is blind | small error = right image | spot |
| j-answer | The programme | two limits; bench has the noise limit | 2 x 2 has g = 1, so take it | time line |
| k-market (suppl.) | What is sold? | clearance is no proof | – | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| multi-channel model, aliasing, R <= N_c | a, b |
| SENSE derivation, whitening, regularization | b, derivation 1 |
| g-factor, worked two-channel case | c, derivations 2 and 3, exercise 2 |
| Monte Carlo g map | i (pseudo replica), exercise 8 |
| non-Cartesian SENSE | chapter 44 (named) |
| GRAPPA kernel, ACS, effective factor, equivalence with SENSE | f, exercise 3 |
| ESPIRiT: calibration matrix, eigenvalue problem, several maps | e, derivation 4 |
| SMS, multiband power, CAIPIRINHA, slice-GRAPPA, in-plane combination | g, exercise 4, example 2 |
| CS pillars, optimization, ISTA/FISTA, step 1/L | h, derivation 5, exercises 6 and 7 |
| restricted isometry | dropped: no guarantee for the sampling of MRI |
| SAKE, low rank | chapter 46 (named) |
| CS with SENSE | h |
| code lab | companion program |
| state of 2023-2026 | k |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| table of typical g of a body array; slices 1.6 to 1.1 by shifting | no source | own maps; published loss 32 % to below 1 % | program; setsompop2012blipped |
| GRAPPA is more robust than SENSE | true only for calibration inside the scan | tested: old calibration fails for both | tbl-ch18-moved |
| slices together have no loss | TR shorter: less recovery | 20 % better per root time, not sqrt 3 | f_slices.txt |
| V V^H is the operator per pixel | it acts on a window; the average over windows gives the matrix per pixel | derivation 4 | uecker2014espirit |
| factors of compressed sensing and SENSE multiply or add to 6-8 | both use the same samples | said so | – |
| guarantees of recovery | not for MRI sampling | dropped; test with known spots | lustig2007sparse |
| 24-32 calibration lines necessary; leakage below 1 % | no source | tested sizes; test of leakage | program |
| lambda for the weight | lambda is an eigenvalue in chapter 3 | beta | chapter 3 |
| name of the author of ESPIRiT | wrong transliteration | cited only | – |

## Old code
Run 2026-12-24: runs; R 3: mean g 2.11, largest 5.43; compressed sensing NRMSE 0.010 on a noise-poor combined image, which hides the loss of small parts.

## Symbols
C whitened sensitivities; Psi = E[n n^H] (2 sigma^2 for complex noise); g; R; beta weight; t threshold; kappa unit of chapter 16.

## Programs
companion/ch18/coils.py (arrays, g maps), accel.py (all numbers, images); 10 tests.

## Not done
No measured sensitivities; no coupling; compressed sensing with one wavelet only; full texts of several papers not opened (abstracts).
