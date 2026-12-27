# Chapter 47: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: 12 spokes of one simulated orange, one file. Two unrolled networks of the same structure, trained on different oranges. Both pictures agree with every sample within the noise, both are sharp, both have a smaller total error than programs A and B of chapter 46. In one segment one network draws a pip and the other does not. Quantity: is there a pip in that segment?
- The fact that decides it, and the lesson where the reader meets that fact: the pip lies mostly in directions that 12 spokes do not measure (lesson b); a data step never touches them (c); there each network repeats its training pictures (g).
- The answer on the last page (number and choice): counts of pips drawn with and without a pip in the data, for each network, in `j_answer`; then more spokes.
- What later chapters need from this one: `fruit_*` keys of the handover (56: total error against detection; 75: test of a network).

## Decisions on the coordinator's points
- Agreed: wrong belief, one opening idea, tiny example first, NumPy with own gradients, conditions, SSDU, several pictures, no promise of safety.
- Changed: the detail that differs is a pip, not a membrane. A membrane has 19 to 35 noise units in 8 to 24 spokes and is always decided by the data; a pip has 4.9 and only 43 % of its energy is measured. Calculated before the story was written.
- Changed: in chapter 46 the visible detail was real. Here the visible detail is false, so a reader cannot copy the old answer.
- Selected and said in the opening: simulated orange, a seedless one, first noise draw taken (no choice of noise), ring placed on the deepest dot of C. C was trained with a pip in every segment, D with seedless oranges; pip depth 0.20 after a first version (0.35, pips in 80 % of the segments) in which both behaved alike.
- Networks: 4 rounds, shared weights, about 5000 trained numbers, stored in `companion/ch47/weights`; command in `net.py`.

## Items of the book plan

| Item | Lesson |
|---|---|
| Unrolled / variational networks | a, c, d |
| Diffusion models | i, derivation 4 |
| Self-supervised (SSDU) | h, derivation 3 |
| fastMRI dataset | l |
| AIR Recon DL / Deep Resolve | l |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a | How is one number trained? | training moves a guess towards training pictures; agreement tests only the recorded part | a picture that agrees is right | parabola | آموزش، هدف آموزش |
| b | Which part of an orange is recorded? | 29 % of the directions carry 98 % of the orange but 43 % of a pip | few samples lose a little of everything | orange = recorded + missing | بخش ثبت‌شده / ثبت‌نشده |
| c | What do network and data do in one round? | the data step never touches the missing part | repeating the data step repairs everything | round | شبکه بازشده |
| d | What is inside the network? | weighted sums of neighbours, zero below zero, thousands of trained numbers | it stores pictures | layer by hand, training curve | لایه، کانولوشن |
| e | How is it tested? | new oranges; few training pictures; same kind of orange says little about another kind | small training error is enough | table | داده تنظیم، داده آزمون |
| f | What if noise, spokes, contrast change? | every change is a new test | the data step adapts it | table | |
| g | What does each network put in the missing part? | the hardest picture | both take it from the data | three pictures of missing parts | جزء کاذب |
| h | Training without a complete picture? | hide recorded samples; two conditions; S fails because its hidden spokes always stand at the same places, V with random hidden spokes comes near to supervised H | impossible | table | خودنظارتی |
| i | Several pictures for one file? | spread shows what the prior leaves open, not the error | small spread = right | row of pictures | مدل انتشار |
| j | Pip or no pip? | the pictures decide nothing; the residual of D compared with the signal of a pip; 48 spokes | the picture that shows no pip is the proof | two histograms, uncovered ring | |
| k, l | supplementary: evidence and checks; data and products | | | tables | |

## Corrected

| Old text | Now |
|---|---|
| data consistency strongly reduces hallucination, output always faithful | only for the recorded part; proved in derivation 1 |
| all products are unrolled networks on raw data | AIR Recon DL: the network receives the image (K253808); Deep Resolve Boost: raw data |
| 30–50 % shorter, up to 60 %; SNR regained 2–4 times | removed: no source |
| 10 examples per 1000 parameters, K about 4 to 6 | removed: no source |
| one diffusion prior for every organ | removed; a prior is tested like a network |
| fastMRI: knee and brain only | prostate 312, breast 300; licence; repository archived 18 August 2025 |
| deeper = more unstable from a bound | said as an upper bound only |
| λ for the penalty, Persian words in formulas, listings never run | β, m; every listing from the tested program |
| GPU times | chapter 48 |

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| inverse problem, null space, bias and variance | derivation | duplicate of 3, 6, 46; null space in b, c |
| proximal gradient, step bound, soft threshold | derivation | duplicate of 46 |
| proximal operator as denoiser, plug-and-play | method | i, derivation 4 |
| unrolling, MoDL, data step, conjugate gradient rate | method | c, derivations 1 and 2; rate in 46 |
| VarNet, E2E-VarNet, sensitivity maps | method | c (table) |
| feasibility, parameter budget, SNR of parallel imaging | data | d (count); SNR in 18; hardware in 48 |
| loss functions, SSIM, metrics | method | a, d; measures in 56 |
| fastMRI | data | l |
| SSDU, Noise2Noise | derivation | h, derivation 3 |
| Bayes, score, forward diffusion, Tweedie, posterior sampling | derivation | i, derivation 4 |
| products, validation, regulation | data | l; regulation 75 |
| hallucination, instability, Lipschitz, domain | limit | g, f, k, derivation 5 |
| laboratory VarNet | code | tools section, NumPy instead of PyTorch |
| state of the art 2023 to 2026 | data | k, l |

## Programs, and the second route that could disagree with them
`net.py`: gradients against finite differences; layers against a plain loop; data step against a direct solution. `learned.py`: hand examples against closed forms; share of the measured part against the singular values; sampler against a Gaussian problem whose mean and spread are known in closed form.

## Symbols
A, d, H, b, x as in 46; z proposal of the network; m trust number of the data step (not β); w one trained number; 𝒩 network; s noise level of a denoiser (step size s of 46 does not occur); σ singular value.

## Not done, and why
No complex pictures, one receiver: the object is real and small. No training with an adversary. No PyTorch listing: nothing here needs it and it could not be tested.
