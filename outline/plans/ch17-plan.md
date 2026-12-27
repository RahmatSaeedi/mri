# Chapter 17: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: one healthy volunteer, two hospitals, alike images; three numbers (T1 of white matter 840/709 ms, diffusion coefficient 0.70/0.59, blood flow 60/48) differ by 16 to 20 %. Which difference is the body, which the machine, what must a report contain?
- The fact that decides it, and the lesson: each number is a model solved for one unknown. T1: the angle was 0.90 of the nominal (c). Diffusion: another b (d). Flow: coffee before B (g; the body).
- The answer (j): T1 is angle and model (709, 877, 840 with map and table, partly circular: 790 to 900 for a map error of 0.03; independent test: inversion in B gives 840), D is the definition (both follow from D 0.81, K 1.0; noise excluded by the SNR), flow is the body (A before and after coffee 60/48, control day without coffee 60/60; limit for one hour 10.8 %). Report: signal equation, settings, assumed constants, state of the person, repeatability.
- Published by name (`companion/ch17/expected/handover.json`): `vfa_*`, `adc_white_b*`, `kurtosis_model_d`, `asl_label_share_60`, `bold_rate_change_3t`, `motion_phase_per_mm_s`, `venc_moment_150`, `naa_over_water`. For 19, 45, 47, 74.

## Items of the book plan

| Item (`outline/coverage.yml`) | Lesson that covers it |
|---|---|
| Diffusion/DTI, perfusion, fMRI/BOLD, spectroscopy, MR fingerprinting, flow | d, e, f, g, h, i, k |
| Connect physics to quantitative biomarkers | a, b, c, j |

## Order (round two)

Part one: a, b, c, d, e, g, j. Part two (same rule, other quantities): f, h, i, then k and l (supplementary). The 50 mT table stands at the end of i. File names and labels unchanged.

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a ratio | How does an image give a number? | two measurements, one unknown; the model decides | a later second echo is always better | decay with noise floor | quantitative MRI, multi-exponential |
| b invert | Must the inversion be perfect? | fit the imperfection as an unknown | 5 % error of the pulse gives 5 % | recoveries | – |
| c angles | Why does the fast method read 709? | T1 found goes with the square of the angle | 10 % angle, 10 % T1 | one pair of signals, two curves | VFA, B1 map |
| d diffusion | Which b? | the coefficient depends on b in tissue | larger b only means less noise | ln S against b | kurtosis |
| e tensor | Why six directions? | six numbers do not depend on head position | one direction suffices | fibre and turned head; profile of one fibre and of a crossing | tensor, MD, FA, tractography |
| f motion | How do the same gradients show motion? | first moment turns velocity into phase | – | one and four excitations | navigator, VENC |
| g perfusion | How can water of the blood measure flow? | label, wait, subtract | the difference is large | time of label | ASL, CBF, LD, PLD, AIF |
| h bold | What does a spot of activity show? | a small change against correlated noise, many tests | nerve activity | maps with two thresholds | BOLD, HRF, GLM, false positive |
| i spectrum | How do we count molecules? | ratio to water, corrected for relaxation | – | spectrum at 144 ms | water suppression, metabolite |
| j answer | Which number belongs to the body? | change one cause alone | average the two | decision path | repeatability, reproducibility, RC |
| k (extra) print | What if we fit everything at once? | matching always returns an entry | high agreement means right | signals | MRF, dictionary |
| l (extra) dipole | From phase to susceptibility? | some spatial frequencies are missing | – | four images | QSM |

## Knowledge inventory

| Item in the old chapter | Kind | New home, or note |
|---|---|---|
| Diffusion signal, b, ADC, units | derivation | ch 12 k, l; use in d |
| Best b, two or more b values | result | d |
| Tensor, six directions, MD, FA, eigenvalues, colour | derivation | e; colour map in one sentence |
| Noise floor in diffusion | result | a, d (corrected) |
| Kurtosis, IVIM | model | d; IVIM exercise |
| HARDI, ODF, NODDI, tractography | names | e, one honest sentence each |
| OGSE, restricted diffusion | model | dropped for length; to be named by a later volume |
| Eddy currents, distortion of diffusion images | result | f, with a number |
| DSC: signal to concentration, AIF, deconvolution, CBV, MTT, Tmax | derivation | g, in principle |
| DCE, Tofts | model | one sentence in the box of g |
| ASL kinetic model and formula, PASL, CASL, pCASL, velocity-selective | derivation | g; other labelings named |
| BOLD mechanism, HRF, GLM, statistics, multiple comparisons | derivation | h |
| Spectroscopy, PRESS, STEAM, semi-LASER, water suppression, quantification | method | i; STEAM dropped |
| Lactate, editing | method | i (ch 9 for the coupling) |
| Phase contrast, VENC, 4D flow | derivation | f |
| Fingerprinting, dictionary, SVD | method | k |
| QSM | method | l |
| CEST, MT | names | exercise 6; ch 12 for MT |
| Two-angle T1 (from 16) | method | c; MP2RAGE left out (ruling: at most five lines, or out) |
| Low field, Connectome, multiplexed; DIANA | state | low field: table in i; the others dropped for length (DIANA is disputed, Phi Van 2024) |
| Codes DTI, GLM, MRF | program | replaced by `companion/ch17/quantify.py` |
| Diagnostic ratios NAA/Cr, "normal" MTT | clinical | removed |

## Corrected

- Mean diffusion coefficient of white matter 0.8 to 0.93 becomes 0.70 at b about 1000 (Pierpaoli 1996; ch 12), and the value is tied to b.
- ASL label 1500 ms becomes 1800 ms with a delay of 1800 (healthy under 70) or 2000 ms (Alsop 2015).
- T2* of grey matter at 3 T 47 ms, not 30 to 40; best echo time follows.
- "Crossing fibres in a third of the voxels" becomes 63 % and about 90 % by two algorithms (Jeurissen 2013).
- Noise floor: the largest loss is ALONG the fibre, so the largest eigenvalue is underestimated; at low signal the FA of an isotropic medium is too high.
- "Pulseq guarantees reproducibility" removed: a file fixes the pulses, not B1, gradients, reconstruction or fit.
- QIBA is continued by QMIC since 2025.
- "Lactate without ambiguity" removed; the inversion holds only if J is much smaller than the shift difference and the pulse covers both groups.
- Connectome scanner removed.
- MTT example called normal, metabolite ratios as diagnosis, product names: removed.
- Wrong wording about type I error in fMRI replaced by the finding of Eklund 2016.
