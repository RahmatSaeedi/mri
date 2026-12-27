# Chapter 19: plan

## The chapter in four lines
- Opening puzzle: two simulators play the same .seq file (bench spin echo of five tubes); the liquid tube is 0.78 of the white one in Hadi's image, 0.11 in Maryam's, 0.19 by the formula of chapter 16.
  **Which number is right, and how can one know before the machine exists?**
- Answer: none. One spin per pixel never dephases (0.318); two spins with a spoiler of two turns are again in phase (0.042). Enough different phases: 0.193, ratio 0.48. The formula ignores the leftover transverse magnetization (T2 1600 ms, TR 300 ms), proved by wiping it in the simulation.
- Decision: the file is changed (phase step 117 degrees on 90, 180 and receiver): 0.071, ratio 0.18. 0.48 and 0.18 hold in a uniform field without diffusion. With diffusion and the permitted field (1600 ppm): 0.28 and 0.18. The sign of a console that does not change the phase is the comparison of the two files, for a field below about 2400 ppm.
- Test against other openings: chapter 5 (step size, one program unstable), 12 (T2 against T2*), 16 (which sequence, contrast lost after a spoiler in GRE). Here both programs are right about the equation and wrong about the voxel; no other chapter can answer it.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-step | What is one step? | turn, then relax; area is enough without a pulse | small steps everywhere | three circles |
| b-file | What does "the same sequence" mean? | list of blocks | the file describes the image | blocks of one TR |
| c-write | Can this machine play it? | timing check is no design check | the check finds a wrong path | table of checks |
| d-tests | Is the step right? | known answers, planted faults | it runs, so it is right | fault table |
| e-halving | Is the step short enough? | convergence to the model, not to the truth | halving finds every error | error curve |
| f-voxel | Why is Hadi's liquid bright? | one arrow cannot dephase | the spoiler lowers it anyway | voxel |
| g-number | Why is Maryam's dark? | number of different phases; 1/df | more spins is always enough; doubling proves it | z(phi), false echo |
| h-formula | Program or formula? | switch the assumption on in the simulator | the formula is the judge | table |
| i-answer | What will the machine show? | a prediction that can be refuted | verified = validated | images |
| j-public (suppl.) | Ready programs? | test them the same way | – | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| Bloch equation, matrix exponential, singular matrix without relaxation | chapters 5 and 12; used as a check in e |
| splitting, commutator, order | e |
| Euler growth, RK4 | chapter 5; d (planted Euler fault) |
| Rodrigues rotation | a, derivation 1 |
| simulator class | companion bloch.py, a |
| FID, Lorentz line, T2* , under-sampled distribution | chapter 12; g |
| spin echo, Ernst as validation | d |
| events, blocks, limits, slew, readout budget, units, dead time | b, c, example 1, exercise 2 |
| moment, half prephaser | b, c |
| GRE build, TE budget | replaced by the bench spin echo (c); GRE itself chapter 16 |
| 117 degrees | chapter 16; h |
| k-space plot, pipeline, reconstruction | c, companion, i |
| digital phantom, noise, CNR | main file, i, studio |
| T1-weighted contrast prediction | whole chapter, studio |
| EPI, N/2 ghost, distortion | chapter 15 (delay), 45 |
| bSSFP bands and profile | chapter 16 k |
| extended phase graph against isochromats | chapter 16 g; g, h, j |
| motion | chapter 45; exercise 9 for diffusion |
| state of the art, Koma, MRzero, GPU | j |
| pTx, AI training data | dropped: chapters 33 and 47 |
| SAR integral of a pulse | chapter 14 |
| capstone | studio |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| GRE code of the chapter "passes the timing check" | with pypulseq 1.5.0.post2: 256 raster errors, blocks of 3.795 and 8.795 ms | new sequence, 0 errors; the error is shown on purpose | run of 2026-12-24 |
| phantom with one spin per pixel | spoiler and crushers have no effect | the subject of f and g | program, closed form |
| unit of the gradient area Hz/m s | with Hz/m and s the area is 1/m | 1/m | Pulseq specification |
| MRzero by "Zaiss and Jakob" | second name not confirmed | project and paper cited | mrzerocore2026, endres2024pdg |
| SyMRI as an open library | commercial product | dropped | – |
| random Cauchy frequencies for T2* | noise floor 1/sqrt N | even spacing, false echo time | malik2016isochromat, program |
| RK as "industrial standard", N squared saving of EPG | no source | dropped | – |
| excitation without `use` | the 1.5 format stores the use of a pulse | given for both pulses | specification |
| validation (صحه‌گذاری) for comparison with formulas | that is verification | both words separated in d and i | glossary |

## Old code
Run 2026-12-24 in its own environment (pypulseq 1.5.0.post2): simulator class correct in the single-spin tests; the GRE file does not pass the timing check.

## Symbols
f, f_1 in Hz; E_1, E_2, R; phi turn between echo and next pulse; q turns in a voxel; N spins; delta f spacing.
