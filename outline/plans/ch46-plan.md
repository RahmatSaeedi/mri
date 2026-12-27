# Chapter 46: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: 24 of 101 spokes of one (simulated) orange, one file, no reference. Two programs, both agree with the data within the noise. Picture A is grainy and shows a dark spot of 5 mm, picture B is clean and has none. Quantity: the depth of the spot below the pulp. Is there a spot, and what decides it?
- The fact that decides it, and the lesson where the reader meets that fact: how much of a KNOWN spot, put into the samples, each program returns, and how deep the deepest false spot of a spotless orange is (lesson i).
- The answer on the last page (number and choice): in `j_answer`; A is right about the spot, B is nearer to the truth on the whole; the clean picture was no evidence.
- What later chapters need from this one: `orange_*` keys of the handover (47: returned share and limit to beat).
- Newness: 18 opens with skipped lines and has a KNOWN spot with the full picture as reference; 44 opens with raw files read wrongly; 45 with artifacts. Here both pictures are "right" for the data and nobody has the reference.

## Decisions on the coordinator's points
- Agreed: infinitely many pictures; data plus choice; error falls, then rises; five numbers by hand; inserted object.
- Contradicted: a head with a lesion as the object. Chapter 18 did exactly that. An orange (the bench machine measures fruit) has thin membranes that the penalty also erases, and needs no diagnosis. The step to the lesion is said in the answer and in the scope.
- Contradicted: wavelets as the main penalty. 18 did them; here the penalty on differences (total variation), because its loss for small objects can be derived (2 beta / r).
- Bench machine and low rank are supplementary lessons behind the answer; the story does not need them.
- Penalty written as beta P(x) (chapter 18). For P = |x|^2/2 the weight is the beta^2 of chapter 3; said once in lesson b.

## Items of the book plan

| Item | Lesson |
|---|---|
| inverse problems, regularization, compressed sensing | a, b, e, f, g, h |
| implement an iterative reconstructor | c, d, f, tools, companion/ch46 |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a | One measurement, two unknowns: which picture? | the penalty chooses | the calculation finds what was not measured | hand | penalty |
| b | What does one round do? | it carries the misfit back; it never leaves the directions that were measured | each round adds data | step | |
| c | Are more rounds better? | error falls, then rises; stop at the noise | yes | turn | semiconvergence |
| d | How to need few rounds? | directions that do not spoil each other | step downhill is best | path | conjugate gradient, preconditioning |
| e | How does a sum of sizes enter a round? | data step, then threshold | | soft | proximal operator |
| f | What does a penalty on edges cost? | cheap edges, dear small things; splitting | | split | total variation |
| g | When is the choice the truth? | few values, spread samples; no guarantee for a real picture | theory guarantees it | count | |
| h | How much weight? | noise rule; total error and spot disagree | the smallest error is the best weight | weight | |
| i | How to test without a reference? | insert, repeat noise, count false spots | | insert | |
| j | The answer | | | answer | |
| k (supplementary) | more averages or fewer samples | | | table | |
| l (supplementary) | series in time | few singular vectors | | rank | low-rank reconstruction |
| m (supplementary) | the market | | | table | |

Ways in: sum on paper, a trace of one round, a bet, a count, five numbers, an edge, a promise of theory, a request, an objection, the order to decide.

## Corrected

| Old text | Wrong | New | Source |
|---|---|---|---|
| explicit A for 256 x 256, 32 channels, R 4 "275 TB" | factor 1000: 3.44e10 numbers x 8 byte = 275 GB; still too much | 275 GB against 4.2 MB of data | arithmetic, `d_cg` |
| "stopping early, k0 = 1/L ... semiconvergence" only named | not shown | calculated | `c_turn` |
| "RIP holds with high probability, M = 3.3e4, R = 2; R = 6 to 8 in angiography" | constant C = 3 has no source; numbers follow from it | counted experiment, and what the theorem does not cover | Candes 2006, Adcock 2017, `g_count` |
| "the data step is never learned; this prevents hallucination" | false: a data step does not remove what lies in the null space | said in a, j; 47 | lesson a |
| commercial products "combine learned denoising with this inverse framework" | not for all (facts file) | removed, owner 47 | facts/hardware-software 12 |
| "human perception agrees better with SSIM; strong regularization improves NRMSE" | general claim | two reader studies | O'Neill 2023, Herman 2022 |
| lambda | two symbols in the book | beta | chapters 3, 18 |
| lab: phantom from pixels, data from the same pixels | reconstruction grid = data grid flatters the result | data from exact transform of polygons | `iterate.py` |
| FFT times on a graphics processor | no source | owner 48 | |

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| y = A x + n, operators, matrix-free | derivation | b, d; 44 |
| units of the discrete transform, orthonormal scaling | result | data section; 44 |
| adjoint test | method | 44; test file |
| null space, rank, condition | result | a, b; 3 |
| noise through small singular values | derivation | c, derivation 1; 3 |
| g-factor link | result | 18; one sentence in d |
| MAP, table of priors | derivation | b; 6 |
| complex Gaussian factor | derivation | derivation 2 |
| prewhitening | method | 6, 18, 34; one sentence in b |
| Tikhonov, filter factors | derivation | 3; b |
| bias and variance | derivation | c, derivation 1 |
| total variation, edge against ramp, staircase | derivation | f |
| subgradient, isotropic or by axis | derivation | f, derivation 5 |
| wavelet l1, l0 against l1 | result | 18; g |
| CG algorithm, Krylov, rate, preconditioning | derivation | d, derivation 3 |
| early stopping | result | c |
| proximal operator, soft threshold | derivation | e, 18 |
| ISTA by majorization, step 1/L | derivation | e, derivation 4 |
| FISTA, restart | method | e |
| ADMM, residuals, rho | derivation | f, derivation 5 |
| three pillars, geometry of l1 | result | a, 18 |
| RIP, coherence, sample count | result | g |
| Fourier against delta or wave | example | g |
| variable density, point spread | result | 18; g |
| off-resonance in A, time segments | method | 48 (outline: field map in the operator); named in d |
| nuclear norm, SVT, L+S | method | l |
| motion in A | method | 45, 48; not repeated |
| lab program | program | companion/ch46 |
| time and memory | result | d; 48 |
| L-curve, SURE, cross-validation, Morozov | method | h |
| NRMSE, SSIM, pitfalls | result | h, i |
| unrolling, plug and play, diffusion | history | 47 |
| products, low field, open source | data | m; 47 |

## Programs, and the second route that could disagree with them
`companion/ch46/iterate.py`; `test_ch46.py`: polygons against the disc of chapter 13, H against the plain sums, conjugate gradients against a direct solution in double precision, the edge penalty against scipy on a small case and against the law 2 beta / r, the hand examples with fractions, the count against linear programming.

## Symbols
$\mathbf A$ from picture to samples; $\mathbf d$ samples; $\mathbf x$ picture; $\beta$ weight; $P$ penalty; $\rho$ splitting constant; $\mathbf z,\mathbf u$ copy and memory; $r$ radius of a spot.

## Not done, and why
No measured data: the bench machine has none yet. One receiver; several channels enter $\mathbf A$ as in 18. No reader study.
