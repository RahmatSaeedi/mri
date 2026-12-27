# Chapter 2: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the receiver shows Hadi pairs of numbers, (3, 4) at first and
  (4.95, 0.71) half a millisecond later. **By how many hertz, and to which side, does the Larmor frequency of the water
  differ from the reference frequency?**
- The facts that decide it: the quotient of the two complex numbers is a rotation by −45° (b-product), a negative angle is a
  clockwise turn (d-turning), in the frame of the reference only the difference is left (e-frame), whole turns are not seen,
  so the reading after 0.1 ms has to choose (e-frame).
- The answer on the last page: 250 Hz above. Choice: raise the reference by 250 Hz. With the wrong sign the error would become
  500 Hz.
- What later chapters need: the convention `M_xy ~ e^{-i w0 t}`, `M' = M e^{+i w t}`, `I + iQ`, phase difference of two
  images, phasors with e^{+iwt}, analytic functions, residues. No number is published by name.

## Items of the book plan

| Item (`outline/chapters.yml`) | Lesson that covers it |
|---|---|
| Master complex arithmetic, phasors, and rotation as the language of MR signals | a-plane, b-product, c-exponential, d-turning, f-sum, g-image, h-phasor |
| Introduce the rotating frame geometrically | e-frame |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-plane | What do two numbers of the receiver say together? | A pair is one arrow in a plane: length and angle. | the first number grew, so the signal grew | the three readings as arrows | complex number, real and imaginary part, complex plane, magnitude, phase |
| b-product | How to turn an arrow by calculation? | A product multiplies lengths and adds angles; a quotient gives the turn between two arrows. | i is a mystery | zw as a·w + b·(iw) | complex conjugate |
| c-exponential | How is a turn by any angle written? | e^{iφ} is what many tiny turns add up to: length 1, angle φ. | the exponential grows | polygons of 2, 4, 16 steps | Euler's formula |
| d-turning | How does an arrow that keeps turning look in a formula, and what is a negative frequency? | The sign in the exponent is the sense of turning; a single real trace does not contain it. | negative frequency is only a trick | two senses with the same I and opposite Q | negative frequency |
| e-frame | What does a turning observer read? | Multiplying by e^{+iωt} subtracts ω from the clockwise frequency. | e^{+iωt} means that the frame turns the other way | three moments, laboratory and frame | rotating frame, laboratory frame, reference frequency |
| f-sum | What remains when arrows of different speeds add? | The sum depends on the phase difference; arrows spread over a whole turn give zero. | signals only add up | water and fat at 3 T | beat, roots of unity |
| g-image | What does a complex picture contain that the usual picture hides? | Every pixel has a phase; the phase DIFFERENCE of two pictures measures the field, up to whole turns. | jumps in the picture are edges in the body | profile of magnitude, phase, field map | magnitude image, phase image, phase wrapping |
| h-phasor (suppl.) | How to calculate a circuit without a differential equation? | At one frequency, d/dt is a multiplication by iω. | the two impedances cancel, so nothing is left | impedance of the tuned coil around f0 | phasor, impedance |
| i-analytic (suppl.) | When does a function of z have ONE slope? | when its small-scale effect is a multiplication: turn and stretch. | every smooth formula in x and y | a small letter under z² and under the conjugate | analytic function, Cauchy–Riemann, harmonic function |
| j-residue (suppl.) | What is left of an integral round a closed path? | Only the 1/z part of each enclosed pole counts, 2πi each. | zero, or the area | path with poles; two lines of equal area | pole, residue, Lorentzian line, full width at half maximum |

The ways in, in order: a the display of the receiver; b something to do on paper; c a question with a wrong guess; d a
disagreement between two people; e a clock on a turning table; f a tuner listening to two strings; g a stripe in a picture;
h a data sheet; i a small letter; j a walk round a pole.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| i² = −1, cartesian form, Argand plane | definition | a, b |
| modulus, argument, atan2 against arctan | method, trap | a |
| field axioms, inverse | result | b (inverse); axioms: exercise 3 uses them |
| fundamental theorem of algebra | result | f (roots), j (poles always exist) |
| no order among complex numbers | trap | exercise 3 |
| Euler by power series, by differential equation | derivation | c (small steps, slope); key derivation 1 (series) |
| cos and sin as sums of exponentials | relation | d |
| product in polar form | derivation | b |
| De Moivre, triple angles | method | c, exercise 5 |
| roots of unity, n of them, group, W_8, FFT symmetry | result | f, exercise 6 |
| conjugate, z z̄, Re and Im | relation | b, d |
| division; phase difference cancels coil phase; 69 Hz example | method | b, g |
| 3+4i, 1−2i worked example, code | example | b, a; companion program |
| phasor, d/dt → iω, impedance, series RLC, Q, 1.5 T coil | derivation, example | h, exercise 9 |
| linear field = two circular ones; half the amplitude; quadrature transmit coil, SAR | result | d (two senses); field: Ch 11; coil and SAR: Ch 33, 37 |
| M_xy with T2 decay as one exponential; 40 ms and 50 Hz example | relation | d, exercise 4 |
| why data are complex; mixing products; low-pass | derivation | d, e (one line with exponentials); circuit: Ch 11, 36 |
| analytic signal, Hilbert transform, −i sgn | definition, derivation | key derivation 2 |
| I/Q imbalance, mirror ratio, 40 dB | derivation, number | example 2, key derivation 3 |
| complex derivative, Cauchy–Riemann, harmonic | derivation | i |
| no maximum inside; multipoles as powers of z; shims | consequence | i |
| e^z example | example | i |
| Cauchy theorem, residue theorem, Laurent, order m, g/h' | theorem, method | j; order m in key derivation 4 |
| FID → Lorentzian, FWHM, area, 3.18 Hz | derivation | j |
| π/a by contour | example | j |
| inverse Laplace, poles, damping, stability | consequence | j |
| rotating frame: transformation, offset | derivation | e |
| effective field, vector rule, B1, flip angle, tilted field, M_z off resonance, adiabatic passage, simulation | physics | Ch 11, lessons d to g and j (not repeated); e points there |
| phase from a gradient, k | bridge | f (row of arrows for two k), exercise 10; Fourier integral, Δk 4.26, FOV 235 mm go to Ch 13 |
| "advances": deep learning, pTx, low field, unwrapping, open source | news | Ch 47, 33, 26, 17, 40; unwrapping idea in g |
| 33 exercises | exercises | 14 exercises with answers; effective-field ones are in Ch 11, the rest are self-tests or duplicates |

New, because Ch 47 refers to it and the old chapter did not have it: slope of a real function of z (Wirtinger), in i.

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| The frame "turns with Ω (counter-clockwise)", and M' = M e^{+iΩt} | The two contradict each other. Multiplying by e^{+iΩt} describes an observer who turns CLOCKWISE. | Frame turns clockwise, like the magnetization; its axes stand at −ωt; M' = M e^{+iωt}. | derivation in e; test by projection on the turning axes |
| Receiver: multiply by cos and −sin, s = (A/2) e^{+iΔωt}; "a slower spin turns the other way" | Opposite sign to M_xy ~ e^{−iω0t} three sections earlier, and to Ch 11. | Multiply by e^{+iω_ref t}: s ~ e^{−iΔωt}; a frequency ABOVE the reference turns clockwise. | derivation in e; test against Ch 11's receiver |
| "The area under the Lorentzian line" shown with the integral of |S|² = 1/(1/T2² + ω²): "independent of T2" | That integral is π T2: it grows with T2. | The area of the REAL PART of S does not depend on T2; the area of |S|² does. | derivation in j; test |
| |S|² called "magnitude of the power" and used as the line shape | Width of |S|² and of Re S are equal, that of |S| is √3 larger; only Re S is the usual absorption line. | line = Re S; the other two are named. | derivation in j |
| Echo spacing short "so that offsets do not reach a full turn" | The limit is HALF a turn. | |Δf| < 1/(2ΔTE). | derivation in g; test |
| "High Q (narrow band) can be useful (less noise)" | The narrow band is not the cause. Less loss resistance gives both high Q and less noise. | stated so. | Ch 11, h; Ch 32 |
| Coil model called "series–parallel", then a series circuit | two different circuits | series circuit; matching is Ch 32 | |
| "Intensity" is z z̄, and the pixel intensity is |z| | one word for two quantities | the magnitude picture shows |z|; |z|² = z z̄ is its square | |
| Simulation comment: Mz ≈ 0.000 on resonance | The program prints 0.006 (11.7 µT for 500 µs is 89.7°). It also turned M in the wrong sense. | the simulation belongs to Ch 11, where the sense is right | old code, run 2026-12-24 |
| "40 dB is the usual acceptance value of a good receiver"; 35 dB in the answer key | no source | 40 dB is the RESULT of 1 % and 1°; no acceptance value is claimed | own calculation |
| Analytic functions "the fundamental reason why B0 can be made uniform only from the boundary" | too strong | a component of a static field has no maximum inside a region without sources; it says nothing about where shims must stand | derivation in i |
| Complex number "exactly n roots" without the condition | false for a constant polynomial | degree n ≥ 1, counted with multiplicity | |
| Citations of the "advances" section | news not needed for this chapter, not opened | removed here | |

## Programs, and the second route that could disagree with them

`companion/ch02/turning.py`, tests in `test_turning.py`. Second routes: projection on turning axes without complex numbers;
the receiver of Ch 11; the rotation of Ch 11 from dM/dt = γ M × B; the circuit equation stepped in time against the impedance;
simulated I/Q readings against the mirror formula; the Fourier integral summed directly against the line formula.
Shared by both routes, so not tested: the sign convention itself, one frequency per tube, no noise.

## Symbols

$z=a+ib$; $r=|z|$; $\varphi$ phase; $w$ a second complex number; $\omega_0,f_0$ Larmor; $\omega,f$ of the frame;
$\omega_{ref}$ reference; $\Delta f=f_0-f_{ref}$; $\Delta t$ time between two readings; $M_{xy}$, $M'_{xy}$; $k$ position in
k-space (counter of roots: $m$); $L,R,C$ circuit; $Z$ impedance; $u,v$ parts of $f(z)$; $T_2$; $S$ spectrum.

## Not done, and why

Effective field, pulses: Ch 11. Fourier transform: Ch 4. Phase unwrapping methods: Ch 17, 27. Receiver circuit: Ch 36.

**As written:** worked example 3 is z^4 = -16 (roots), not the two tubes. The T2 of the line width is that of brain tissue (102 ms measured at 50 mT), not of white matter.
