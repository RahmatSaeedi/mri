# Chapter 12: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the ball of water of Ch 11 gives 0.58 µV right after the pulse; 40 ms later
  almost nothing is left. Hadi wants to repeat the 90 degree pulse 100 ms after the first one; Maryam wants a 180 degree pulse at
  50 ms. **How large is the amplitude of the loop voltage 100 ms after the first pulse, with each of the two?**
- The facts that decide it: Mz has recovered only 3 % (a), Mxy has lost only 3 % (b), the voltage vanished because of the field
  of the magnet (d), and that loss is reversible (e).
- **Second question (round two), asked at the end of e:** why is one lesion bright in one image and dark in another? T1 1300, T2 120 ms
  (assumed, A-245) against white matter 840, 70. g: 1.4 times white matter (null of CSF, echo 80 ms); h: 0.7 times (15 degrees every 10 ms);
  i: why T1 of tissue is shorter than of water; j: what changes at another field. Closed in the summary. Diffusion opens with the ink drop.
- The answer on the last page: 0.56 µV with the 180 degree pulse, 0.019 µV with a second 90 degree pulse, below 1 pV with neither.
  Choice: 180 degrees at 50 ms; before the next 90 degree pulse wait 9 s (95 %).
- Published by name: `water_t2star_bench`, `echo_voltage_bench_100ms`, `t1_minimum_omega_tau`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Derive and solve the Bloch equations; explain T1/T2/T2* mechanisms | a, b, c, d, i |
| Extend to Bloch–Torrey for diffusion | k, l |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-longitudinal | How long until the same pulse gives the same voltage? | The distance of Mz from M0 falls by the same factor in equal times. | when the voltage is gone, equilibrium is back | Mz against time, water | relaxation, T1, spin–lattice |
| b-transverse | Why does Mxy decay when no moment gets shorter? | Random local fields spread the phases; the vector sum shrinks. | Mxy goes back into Mz | twelve moments at three times | T2, spin–spin, dephasing |
| c-bloch | Can one equation hold precession, pulse and both relaxations? | dM/dt is the sum of a rotation and two return terms. | \|M\| stays M0 | Mxy, Mz and \|M\| in white matter | Bloch equations |
| d-t2star | Why is the voltage gone after 40 ms if T2 is 3 s? | Different places have different Larmor frequencies; the sum decays faster than any part. | T2 is short | FID with two envelopes | isochromat, FID, T2* |
| e-echo | Can the lost voltage be brought back? | A 180 degree pulse reverses the phase collected so far; constant differences cancel. | no, lost is lost | signal against time with four small phase pictures | spin echo |
| f-train (supplementary) | How to measure T2 with imperfect pulses? | A pulse axis along the magnetization makes the error cancel in pairs. | more pulses, more error | echo amplitudes, two trains | CPMG |
| g-inversion | When is Mz of a tissue zero? | From −M0, Mz crosses zero at T1 ln 2. | at T1/2, or T1 | Mz of white matter and CSF | inversion recovery, TI |
| h-steady | Which flip angle gives the most signal when the pulse is repeated every 10 ms? | In the steady state, what the pulse uses equals what T1 returns. | 90 degrees | signal against angle | TR, steady state, Ernst angle |
| i-motion | Why does water, whose molecules move so fast, relax so slowly? | Fast motion averages the local field; relaxation needs field components at the Larmor frequency (T1) or slow ones (T2). | faster motion, faster relaxation | T1 and T2 against correlation time | dipole–dipole, correlation time, spectral density |
| j-tissue | Can a T1 measured on one scanner be used on another? | T1 of tissue grows with the field; a value without its field is useless. | T1 is a constant of the tissue | T1 against field | magnetization transfer |
| k-diffusion | Can the echo lose signal although the magnet is constant? | A molecule that moves in a gradient collects phases that the pulse does not cancel. | the echo removes every effect of the gradient | three walkers and one that stands still | diffusion, D, Bloch–Torrey, b |
| l-pair | How to choose the diffusion weighting with a real gradient? | Two pulses: phase out, phase back; b depends on area squared and spacing. | — | timing and k | b-value of the pair |

Ways in: a plan of a colleague; b something to try at the desk; c a gap in Ch 11; d two numbers that do not fit; e runners;
f a test of 1958 with pulses made weak on purpose; g, h, i, j the two images of one lesion; h a decision on the control panel; i a surprise;
j a table brought from another hospital; k a drop of ink; l a doubt about hardware.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| T1 and T2 as two processes, phasor picture | concept | a, b |
| Bloch equations, vector and components | derivation | c |
| length of M, its rate of change | derivation | c, exercise 4 |
| T2 <= 2 T1, meaning with positivity of the density matrix | limit | b; key derivations 1 |
| free solutions, complex trick, eigenvalues −1/T2 ± i omega | derivation | a, b, c |
| effective field, rotating frame, flip angle, off-resonance example | derivation | Ch 11 (e, f, g); here only recalled in c |
| hard pulse against long pulse | limit | c |
| matrix form, M(t) = exp(At)(M0 − Mss) + Mss, eigenvalues with T1 = T2 | method | key derivations 2 |
| rotation then decay, exact step | method | c, tools |
| recovery after 90 degrees in numbers | example | a, b |
| inversion recovery, null, FLAIR and STIR times, sign of the magnitude | method | g (sequences: Ch 16) |
| steady state, recurrence, number of pulses | derivation | h |
| signal equation with exp(−TE/T2*) | formula | h |
| Ernst angle, small-angle form, efficiency per unit time | derivation | h, key derivations 3, exercise 8 |
| maximum signal is not maximum contrast | trap | h, exercise 9 (corrected) |
| dipolar field, size of the interaction | data | i |
| autocorrelation, Lorentzian spectral density, sum rule | derivation | key derivations 4 |
| rates with J(0), J(w), J(2w), meaning of each | formula | i (box) |
| fast and slow limit, minimum of T1 at w tau = 0.616 | result | i, key derivations 5 |
| Arrhenius law and temperature | relation | j, exercise 11 (new data) |
| T1 against field; T2 nearly independent | result | j (corrected) |
| table of tissue values | data | j (four tissues, three fields), full tables in the data section |
| two pools, Bloch–McConnell, MT and CEST | model | j, key derivations 6, exercise 12; imaging: Ch 17 |
| T2*, T2', sum of rates | relation | d |
| signal as Fourier transform of the offsets; Lorentz, Gauss; line width | derivation | d, exercise 6; line width: key derivations 9 |
| spin echo, runners, SE against GRE | concept | e |
| CP, CPMG, spacing and diffusion | method | f |
| 0.1 ppm example | example | example 1, exercise 5 |
| Bloch–Torrey, solution, b | derivation | k |
| Stejskal–Tanner integral | derivation | l |
| Gaussian phase | derivation | key derivations 7 |
| ADC, tensor, restricted diffusion, q-space, kurtosis | outlook | l (ADC, one sentence on the limit); tensor and methods: Ch 17 (**owed by Ch 17**) |
| code: exact step, FID, spin echo, random walk | code | companion/ch12/relax.py, tools |
| MRF, deep learning maps, KomaMRI, Pulseq | news | Ch 17, 19, 42, 47; field cycling as frontier box in j |
| 30 exercises | exercises | 16 exercises with answers; duplicates of the text removed; MRF dictionary: Ch 17 |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| T1 of white matter 560 / 830 ms, CSF 4000, blood 1200, muscle 1000 / 1400, T2 blood 150, muscle 50, one T2 for all fields | differs from chapter to chapter | table of facts file 1.1 and 1.2 with field and «حدود» | facts/physics-clinical.md |
| "free water at 37 °C: 1.0e-3 mm²/s" | wrong by a factor of 3 | 3.0e-3 mm²/s; the exercise now gives a factor of 0.22, not 0.60 | waterdiffusion_dtrx |
| At 64 mT T1 is "very short and very close" | grey and white still differ (330 against 290 ms) | difference shrinks from 58 % to 14 % of the white-matter value | oreilly2022invivo, lena2025t1 |
| "always T2 <= T1 (more exactly T2 <= 2 T1)" | two different limits as one | T2 <= 2 T1 is the general limit for exponential relaxation; T2 <= T1 holds for the dipolar mechanism of this chapter | own derivation, tests |
| T2 is the time in which "the signal dies"; T1 as "loss of energy" and the transverse as "loss of coherence" in one slogan | both read as end points | both are times after which 37 % of the starting difference is left | definition |
| "in solids or at low field T1 and T2 approach each other" | in solids T2 is far shorter than T1 | they are equal when motion is fast against the Larmor period | dipolar rates |
| soft tissue is "in the fast regime", so T1 gets longer with temperature | in the fast regime T1 would not depend on the field, but tissue T1 does | one correlation time does not describe tissue; the warming effect is given as a measurement for blood | table; lu2004blood |
| BPP predicts the field dependence of tissue | one correlation time gives 0 in fast and 2 in slow motion and changes quickly between them; measured is nearly constant, 0.3 to 0.4, over a factor of 13 in field | stated as the limit of the theory | rooney2007t1, own calculation |
| T1 minimum is "a real resonance" | nothing resonates; the spectral density at w0 is largest | written so | derivation |
| tau0 = 1 ps, Ea = 18 kJ/mol for water | gives 1 ns at 310 K, 500 times the value in water | exercise from measured T1 at 0 and 25 °C: 20 kJ/mol | simpsoncarr1958, own calculation |
| BPP "without any fitted parameter" gives the order of T1 | tau was put in; half of the rate comes from neighbour molecules | 0.138 1/s for the two protons of one molecule, about one half of the measured 0.280 1/s | paschek2024water |
| at the Ernst angle the T1 contrast is "about zero" | with equal M0 the difference white − grey is 23 % of the white signal there | it is 85 % of its largest value, at 14 instead of 8.8 degrees (3 T, TR 10 ms); with the water contents 0.70 and 0.82 it is 9 % and the largest value lies at 17 degrees | own calculation |
| loss in a 2 ms pulse with T2 = 80 ms: 2.5 % | M is transverse only at the end of the pulse | about half of that: 1.4 % for T2 = 70 ms | matrix solution, Runge–Kutta |
| 1/T2' = gamma dB_rms | an r.m.s. does not exist for the Lorentzian line that gives an exponential | half width at half maximum, exact for the Lorentzian line | derivation, isochromats |
| code turns M to −y, text to +y | two signs | +y' as in Ch 11 | test |
| CPMG corrects "the even echoes", CP is "destroyed quickly" by 178 degrees | no numbers; at 178 degrees 93 % is left after 10 echoes | 171 degrees: 0.33 against 0.97 after 10 echoes | meiboomgill1958, own calculation |
| fat null 180 ms (1.5 T), CSF null 2772 ms | follow the old T1 | 201 ms and 2981 ms (full recovery before the pulse) | table |
| citations dlrecon…, airrecondl, fastmri2018, hyperfine_swoop, lowfield2024review, clinical7t2024, opensourcemri2024, pulseq | news that this chapter does not need; not opened | removed from this chapter | |

## Second routes (companion/ch12)

Runge–Kutta on the differential equations against the exponentials and against the matrix form; sum over 20001 isochromats against
the sum of rates; repeated pulses against the steady-state formula; search over angles against Ernst; numeric double integral and random
walk of 100000 molecules against b. Not tested by any of them: the Bloch terms themselves, perfect pulses, one T1 and T2 per sample.

## Symbols

As in Ch 11. New: $T_1$, $T_2$, $T_2^{*}$, $T_2'$, $\tau$ time of the refocusing pulse, $T_E$ echo, $T_I$, $T_R$, $E_1$, $\alpha_E$, $\tau_c$,
$J(\omega)$, $D$, $G$, $k$ (turns per metre), $b$, $\delta$ and $\Delta$ of the pair ($\delta$ was the chemical shift in Ch 11: said in l).

## Not done, and why

Contrast, sequences: Ch 16. Mapping, tensor, MRF: Ch 17. Shimming: Ch 27. Pulse shape: Ch 14.
