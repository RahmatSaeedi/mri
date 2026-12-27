# Chapter 3: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: two receive coils beside each other see a mixture of two tubes of water. Two
  runs, readings 0.1 mV apart, volumes 1 ml apart. **Why, and which change brings the error of each volume below 0.2 ml?**
- The facts that decide it: the coils see the DIFFERENCE of the volumes with the factor 0.1 only (e-eigen), the largest factor of the
  error is 1/σ_min (h-condition), a penalty cannot replace a missing measurement (i-regular).
- The answer on the last page: 10 = 1/0.1. Coils on the two outer sides: 0.125 ml. Figure-of-eight coil: 0.15 ml. 25 repeats: usual error
  0.07 ml, rarely above 0.2 ml. Regularization: 0.22 ml for volumes 5/5, 1 ml for 6/4, so it depends on what is to be measured.
  The matrix is calibrated with the mean of 100 readings per entry. Three coils predict 5.6 and 4.4 ml; only the scale confirms it.
- What later chapters need: R_x, R_y, R_z with the sign (γ > 0 turns by a negative angle), x^H y (first vector conjugated), Hermitian theorem,
  normal equations, SVD, κ, Tikhonov with β. No number is published by name.

## Items of the book plan

| Item (`outline/chapters.yml`) | Lesson that covers it |
|---|---|
| Matrices as transforms; bases, eigenvalues/vectors, SVD | a, c, d, e, g |
| Imaging: sensitivity matrices, least squares, conditioning | a, b, f, h, i, j |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-columns | Why are four numbers enough to describe the coils? | Column k is the answer to one unit of input k. | a matrix is a table to memorise | b as a sum of two columns, two arrangements | linear combination, matrix, linear map |
| b-solve | How do we go back, and what happens to the error? | The inverse acts on the errors with the same factors. | small determinant = trouble | two strips that overlap in a long or a small region | inverse, determinant, singular matrix, Gaussian elimination |
| c-rotation | What do several turns in a row give? | The right matrix acts first, order matters; a rotation keeps lengths. | order does not matter | two pulses in two orders | rotation matrix, product, identity, transpose, orthogonal matrix |
| d-basis | Are there better axes than x1, x2? | In an orthonormal basis a coordinate is an inner product. | new axes need new equations | both answers on the axes sum and difference | orthogonal projection, basis, orthonormal, conjugate transpose, unitary |
| e-eigen | Which directions are not turned, and by what factor? | Along an eigenvector the matrix is a number; the inverse divides by it. | outputs spread evenly | circle to thin ellipse | eigenvector, eigenvalue, diagonal, eigendecomposition, Hermitian |
| f-squares | Three readings, two unknowns, no exact answer: what now? | The nearest output; the residual is perpendicular to the columns. | throw one reading away | plane, foot of the perpendicular | column space, residual, least squares, linearly independent, normal equations |
| g-svd | What replaces the eigenvalue if the matrix is not square? | Two sets of perpendicular axes, one factor each. | eigenvalues tell the stretch | circle, ellipse, v and u | singular values, SVD, null space, rank, dimension, pseudoinverse |
| h-condition | Which arrangement should be built? | Absolute error 1/σ_min, relative error κ. | a good κ is enough | three arrangements, three regions of errors | condition number, ill-conditioned |
| i-regular | Can the program repair it? | A penalty removes weak components, true or false. | two equal answers are right answers | largest error against β for 5/5 and 6/4 ml | regularization, Tikhonov |
| j-lowrank (suppl.) | Do sixteen coils give sixteen numbers? | The first p terms of the SVD are the best matrix of rank p. | per cent of energy is the criterion | singular values down to the noise | low-rank approximation, coil compression |

The ways in, in order: a calibration; b two pencil lines; c a book on the desk; d a second look at the table; e a guess; f a quarrel about a third
reading; g an error message; h a choice of three designs; i a proud wrong success; j a question of data size.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| vector space, axioms; vectorised image | definition | a (rows and columns of real problems); axioms left out: not used later |
| inner product, norm; convention | definition | d (first vector conjugated) |
| Cauchy–Schwarz, triangle inequality | theorem | derivation 2 has the bound that is used; as named theorems: Ch 4 |
| matrix = linear map, columns | theorem | a |
| four subspaces, rank–nullity, orthogonality | theorem | f (column space), g (null space), derivation 4 (perpendicular) |
| stretch, shear, rotation, projection, reflection | examples | e, c, exercises 1 and 8 |
| determinant, area, sign | relation | b, c |
| order of operations | trap | c, exercises 1 and 3 |
| change of basis, similarity, trace and determinant invariant | derivation | d, derivation 1 |
| unitary keeps lengths; white noise stays white | result | d; noise: Ch 6 |
| DFT unitary, N = 2, FFT cost | derivation | d, exercise 12; FFT: Ch 4 |
| Gram–Schmidt, QR, instability, Householder | method | derivation 6 |
| eigenvalues, characteristic polynomial, defective matrix | method | e |
| spectral theorem, degenerate case, normal matrices | proof | e, derivation 1 |
| Rayleigh quotient | result | derivation 2 (largest factor of length) |
| positive definite, Cholesky, prewhitening | method | positive (semi)definite: derivation 2; f (box, dividing by the error); Cholesky: Ch 6; correlated noise: Ch 6, 18 |
| worked symmetric 2x2 | example | e (with the coil matrix) |
| matrix exponential, Bloch matrix, λ± on resonance, T1ρ | derivation | derivation 8, exercise 14; free relaxation, T1ρ: Ch 12, 5 |
| SVD theorem, geometry, link to eigenvalues, proof | derivation | g, derivation 2 |
| norms, worked 3x2 | example | derivation 5, exercise 5 |
| Eckart–Young with proof | theorem | j, derivation 5 |
| randomised SVD | method | Ch 46, 48 (large problems); not needed here |
| least squares, pseudoinverse, minimum norm | derivation | f, g, derivations 3 and 4 |
| condition number, bound, rule of digits, effective condition | derivation | h, exercise 9 |
| Tikhonov, filter, L-curve, GCV, Morozov | derivation | i (Morozov and leaving one reading out, two sentences; L-curve left out) |
| SENSE, g-factor formula, ESPIRiT | application | Ch 18 (only the mathematics here) |
| coil compression, energy | application | j; details Ch 34 |
| S(ε) example, κ = 82 | example | exercise 6 |
| code laboratory | program | companion/ch03 |
| "advances 2023–2026" | news | Ch 47, 18, 26, 29, 40: nothing there is linear algebra |
| 24 exercises | exercises | 14 with answers |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| "turning in the laboratory frame is multiplication by e^{iωt}" | sign against the book's convention | M_xy ~ e^{−iω0t}; precession is R_z(−ω0t), an x' pulse is R_x(−α) | Ch 2, 11; test against dM/dt = γ M × B |
| κ = 82 "means that the noise of the data is amplified up to 82 times" | κ bounds the RELATIVE error; the absolute factor is 1/σ_min = 40.5 | both factors, kept apart | derivation in h; exercise 6 |
| Tikhonov with λ = 0.05 lowers "the noise amplification from 82 to 36" | compares two condition numbers; the factor of the error is σ/(σ²+λ²): from 40.5 to 7.9 for the weak component (never above 1/(2λ) = 10) | the factor itself; exercise 10 | own calculation |
| The Fourier matrix is normal "and therefore diagonalised by a basis of complex exponentials; this underlies convolution" | the eigenvectors of the Fourier matrix are not exponentials; exponentials diagonalise circular shifts and convolutions | left to Ch 4 | test `fourier` |
| A matrix with orthonormal columns is unitary | only if it is square | "square" in every definition | |
| A^H A "is positive definite, so the minimum is unique" | only for full column rank | condition stated in f | |
| Coil compression: retained SNR ≈ √η; p = 12 to 16 of 64 keeps η > 0.999; loss < 0.1 dB; 8 to 12 channels suffice | no source; energy contains the noise; energy says neither how exact the data are nor how the image is | dropped singular value against the noise (data); noise of the image with equally compressed sensitivities, 8 and 4 channels, speed 4; one published case, 32 to 6 | j; test `virtual_channels`; Zhang 2013 (abstract opened) |
| Inner product with the SECOND vector conjugated, "usual in engineering" | allowed, but against Ch 9 and against x^H y itself | first vector conjugated, x^H y everywhere | |
| "Randomised SVD: industrial standard since 2011"; "LAPACK never forms A^H A" | no source | removed; the reason (κ²) stays | |
| Blood at 3 T: T1 1500, T2 200 ms; white matter 830 and 80 ms | not from the book's table | invented values, called so, in exercise 14 | |

## Programs, and the second route that could disagree with them

`companion/ch03/mixing.py`, tests in `test_mixing.py`. Second routes: normal equations by hand, QR and SVD; all signs of the errors tried against the row sums;
the regularised error over β against a formula by hand; calibration errors with all signs; image noise after compression; rotations against dM/dt = γ M × B stepped in time; exponential against Runge–Kutta;
random matrices of rank 6 against the Eckart–Young error. Old code run with NumPy 2.5.4: it runs; its numbers are κ 82.0 and g 41.0.
Shared by all routes, so not tested: the sensitivities, linearity, no coupling between the coils.

## Symbols

$\mathbf A$ any matrix, $\mathbf S$, $\mathbf S'$ sensitivities; $\mathbf x$ unknowns, $\mathbf b$ readings, $\mathbf e$ their errors, $\mathbf r$ residual; $\mathbf a_k$ columns; $\lambda$
eigenvalue only; $\sigma_k$ singular value only; $\kappa$; $\beta$ penalty (λ in the reconstruction chapters, said in i); $\mathbf R$ rotation, once the triangular factor of QR
(said there); $\theta>0$ counter-clockwise; $\alpha$ flip angle; $\lvert\mathbf x\rvert$ length.

## Not done, and why

SENSE, g-factor, ESPIRiT: Ch 18. Shim currents: Ch 27. Iterative solvers, randomised SVD: Ch 46, 48. Noise statistics: Ch 6. FFT: Ch 4.
