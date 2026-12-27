# Chapter 7: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the magnet of the bench scanner does not exist yet, but Hadi wants to
  test the receiver. Two loops of radius 10 cm, 10 cm apart, carry 10 mA at 2.129 MHz; the small receive loop (radius
  1 cm) stands in the middle and touches nothing. **What is the amplitude of the voltage between its ends?**
- The facts that decide it: field of a loop (d-loop), sum of two loops (e-pair), flux and its rate of change (g-faraday);
  k-wave shows that the finite speed of light changes nothing here (1 part in 100 000).
- The answer on the last page: 0.38 mV. Choice: 15 µA instead of 10 mA imitates the water signal of chapter 11 (0.58 µV);
  the generator must supply 0.19 V at 10 mA.
- Why two loops: the field at the receiver hardly changes when it is moved along the axis (12 % for one loop, 114 ppm for
  the pair, 1 cm). Over the disc of the receiver one loop is exactly as uniform as the pair (−43.6 ppm at the edge).
- After the answer (end of g) three questions lead the rest: voltage of the generator (h), exchanged cables (i), delay (j, k).
- Published by name: `helmholtz_factor`, `test_pair_voltage`, `test_pair_current_for_water`, `receive_loop_field_per_ampere`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Build E&M from Coulomb/Biot–Savart to the full Maxwell equations | a to k |
| Develop the field intuition underpinning magnets, gradients, and RF | e-pair, f-ampere (magnet), c-force, h-inductance (gradient), g, i, k, m (RF) |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-charge | What does "a voltage between two points" mean? | Voltage is the work of the electric field per unit charge. | voltage is a kind of force or current | charge with field arrows and two distances | electric field, superposition, potential, permittivity |
| b-gauss | How much field passes through a surface around a charge? | The flux through any closed surface depends only on the charge inside. | the larger sphere has more, or less | two spheres; two plates | electric flux, Gauss's law |
| c-force | What does a magnetic field do to a current? | The force is perpendicular to current and field, and proportional to both. | the wire is pulled along the field | wire, B, F; turned loop | Lorentz force, magnetic dipole moment |
| d-loop | What field does a turn of wire make? | Every piece of wire contributes a field perpendicular to the piece and to the line of sight; the sum on the axis is simple. | field along the wire | side view of a loop; field against distance | Biot–Savart law, permeability |
| e-pair | How to make the field equal over the small loop? | At a gap equal to the radius the curvatures of the two fields cancel. | as close together as possible | sum of two curves for three gaps | Helmholtz pair |
| f-ampere | Can a field be found without adding pieces? | Circulation counts current; no line of B begins or ends. | B needs always Biot–Savart; a gradient of Bz alone is possible | solenoid with rectangle; finite solenoid | circulation, Ampère's law, solenoid |
| g-faraday | What voltage does a changing flux make, and in which direction? | The induced EMF is minus the rate of change of the flux. | a stronger field gives more voltage | loop with rising field; B and voltage against time | magnetic flux, EMF, Faraday's law, Lenz's law |
| h-inductance | What must the source give to change the current? | A coil opposes the change of its own current with L dI/dt, and stores LI²/2. | only the resistance counts | current and voltage of a gradient ramp | inductance, energy density |
| i-reciprocity | What if we feed the small loop and read the pair? | M is the same both ways; a coil receives best where it would transmit best. | the large coils give more (or less) | two exchanged experiments | mutual inductance, reciprocity |
| j-displacement | Does a current that ends at a capacitor plate make a field? | A changing electric flux makes a magnetic field like a current. | no current, no field | two surfaces on one ring | displacement current, Maxwell's equations |
| k-wave | How soon does the small loop learn about the current? | Changes travel at c; static laws suffice while the distance is far below a wavelength. | at once | plane wave with the two paths | wavelength, quasistatics |
| l-potential (supplementary) | Voltage in a loop where B = 0? | The curl of A is B; A gives the electric field outside the solenoid. | zero | circles around a solenoid | vector potential |
| m-power (supplementary) | How does power get into the tissue? | E × B / µ0 carries power; σE² turns it into heat. | through the wire or evenly | cylinder with circular E | Poynting vector |

The ways in, in order: a the words of the question; b a guess with two spheres; c a noise in the scanner room; d a hand rule
at the desk; e a decision about the gap; f a doubt of Zohreh about magnets; g a spike on the ECG monitor (after the answer);
h a data sheet; i exchanged cables; j a contradiction; k a number of 1865; l a wrong answer that looks right; m tissue.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| SI units of E, B; 3 T against the field of the earth | data | c, d |
| Coulomb's law, field, superposition, integral over a charge distribution | law | a |
| why the exponent is 2 (geometry of space) | argument | b |
| measured limit of the exponent (1e-16) | data | removed: no source could be opened that prints the number |
| curl of the Coulomb field is zero; gradient of 1/r | derivation | a (path), l (gradient of 1/r) |
| scalar potential, sign, integral form | derivation | a |
| integrals stay finite inside a charge | note | removed in round two (no lesson used it) |
| Gauss's law for any surface; differential form | derivation | b (argument by a narrow cone, two sentences) |
| normal component of D at a boundary, SAR at air/skin | result | chapter 8 (boundary conditions); chapter 37 |
| Biot–Savart, thin wire and volume current | law | d, l |
| loop on the axis, far limit and its first correction | derivation | d |
| 100 A in a loop of 0.5 m | number | d |
| Helmholtz pair, second derivative, 144/125 | derivation | e, derivations 3 |
| dipole field | result | d, derivations 2 (now derived) |
| no magnetic monopole; stray field | law | f |
| Ampère, integral and differential | law | f |
| long solenoid; finite solenoid; edges | derivation | f, derivations 1 |
| vector potential, proof of Biot–Savart | derivation | l; proof in derivations 6 |
| gauge freedom, Poisson equation for A | derivation | chapter 28 (round two) |
| Faraday, Lenz, differential form | law | g |
| transformer and motional EMF; vibration of a receive coil | distinction | g, exercise 8 |
| sign trap of surface and contour | trap | g |
| origin of the MR signal, voltage against B0 | consequence | i |
| reciprocity, sketch of a derivation | derivation | i (full, by energy; Neumann in l) |
| self and mutual inductance, energy, solenoid | derivation | h, i |
| gradient coil 0.6 mH, 450 V + 60 V | example | h |
| eddy currents in Faraday's words, diffusion time, skin depth | outlook | g (one sentence), chapter 8 |
| contradiction of Ampère, continuity equation, displacement current, capacitor | derivation | j |
| capacitor 5 pF, 8 A | example | j |
| four equations | table | j |
| Lorentz force on a gradient conductor, noise | example | c |
| energy density, quench energy estimate | derivation, estimate | h (density only; energy of the magnet: chapter 22) |
| Poynting vector and theorem, SAR formula and example | derivation | m; derivation of the theorem in derivations 7 |
| wave equation, c, light | derivation | k |
| plane wave, E = cB, 377 ohm | result | k |
| wavelength at the MRI frequencies; tissue | data | k (tissue in one sentence, chapter 8) |
| quasistatic criteria, table of regimes | criterion | k; the criterion for conducting matter: chapter 8 |
| spherical harmonics | outlook | chapter 27 (round two) |
| code: Biot–Savart, pair, ppm | code | companion/ch07/fields.py; one function in the tools section |
| state of the art 2023–2026 | news | belongs to chapters 25, 26, 29, 33, 37, 40 |
| 28 exercises | exercises | 14 exercises with answers; skin depth and eddy currents to chapter 8 |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| 25 cm from the centre of a solenoid (1.2 m, R 0.45 m) the field is "about 25 % below the centre" | compared with the endless solenoid, not with the centre (0.80 µ0nI) | 6.4 % below the centre | `solenoid_axis`, test with a stack of loops |
| at 3 kHz the wavelength is 10^5 km and size/wavelength 10^-8 | c/f = 10^5 metres | 100 km, ratio 10^-5 | c/f |
| "the angle between dB and the axis is the same θ, so the axial part is the size times sin θ" | dB is perpendicular to the line of sight; its angle with the axis is 90° − θ | as in lesson d and its figure | geometry, test of the sum |
| µ0 = 4π×10^-7 exactly | since 2019 µ0 is measured | 1.25663706×10^-6 | CODATA 2022 |
| "c follows from µ0 and ε0" shown as a check with today's numbers | circular: in today's SI ε0 is calculated from c and µ0 | the comparison of 1865 with numbers measured separately | maxwell1865 |
| EMF of the sample with "B1−, the counter-rotating part" inside a dot product with M in the laboratory frame | mixes two descriptions; the law in the laboratory frame has the whole field vector per ampere | full vector; which rotating part counts is said in chapter 32 | derivation in i |
| "signal voltage is proportional to B0" (text and exercise 2) | M0 grows with B0 too | proportional to B0² | chapter 11 |
| L/R "sets" how fast the gradient current may change | the amplifier's voltage does: dI/dt = (V − RI)/L | stated so, with the example | derivation in h |
| field lines of B "are always closed" | not true in general; true is that none begins or ends | "no line begins or ends" | div B = 0 |
| mean 1.5 T in 1.5 m³ gives 1.3 MJ, "agrees with real 3 T magnets of several MJ" | invented volume, and it does not agree | removed; density only | story.md, chapter 22 |
| local SAR 1.5 W/kg "of the order of the limit 2 W/kg" | compares a value at one point with a whole-body average | limits belong to an averaging mass and time | mhra2026mri |
| muscle 0.5 S/m, 1050 kg/m³ | not the values of a database | 0.719 S/m at 127.7 MHz, 1090 kg/m³ | itis2025v5 |
| 5 gauss line | the hazard zone is now drawn at 0.9 mT | not needed here, left to chapters 20 and 65 | story.md |
| any change of the field makes the RF coil need all four equations; "a wave regime" for every RF coil from 64 MHz; bench RF not mentioned | the test is distance against wavelength | table in k: bench scanner is quasistatic at 2.1 MHz | retarded factor |
| Citations clinical7t2024, ptxpulseq2025, pulseq, huang2025connectome2, ge2024magnus, hyperfine_swoop, lowfield2024review, heliumfree2024review, marcos2023, ocra, osii_one, mri4all2023, opensourcemri2024 | news this chapter does not need | removed from this chapter | |

## Programs, and the second route that could disagree with them

`companion/ch07/fields.py`, tests in `test_fields.py`.
1. Closed formulas on the axis against a Biot–Savart sum of 720 pieces.
2. M from the pair to the loop (flux through 1 cm) against M from the loop to the pair (flux through 10 cm), and both
   against Maxwell's closed formula and Neumann's integral.
3. Circulation around one wire by Biot–Savart against µ0 I: Ampère's law is not used in the program.
4. Finite solenoid against a stack of 3000 loops.
5. The flux of the ball of water through reciprocity against the formula of chapter 11.
Shared by all routes and not tested: thin wires, equal current along the wire, no matter nearby, no stray capacitance.

## Symbols

$R$ radius of a loop or solenoid; $r$ distance; $z$ along the axis; $S$ area (plain), $\mathbf S$ Poynting vector (bold, warned);
$\mathbf A$ vector potential only; $N$ turns, $n$ turns per metre; $\ell$ length; $d$ gap; $\mathbf m$ dipole moment; $\mathbf M$
magnetization, $M_{21}$ mutual inductance; $\Phi$ magnetic flux, $\Phi_E$ electric flux; $\mathcal E$ EMF, $E$ electric field;
$V$ voltage; $\phi$ potential; $u$ energy density; $k=2\pi/\lambda$; $\sigma$ conductivity (only m), surface charge written $Q/S$.

## Assumptions
`outline/plans/ch07-ledger.yml`, A-140 to A-146.
Muscle, 0.719 S/m at 127.7 MHz and 1090 kg/m³: taken from the table "Dielectric properties" of
`outline/facts/physics-clinical.md`, which was made from the IT'IS database v5.0 (opened 24 Dec 2026 for that file). The IT'IS
density page itself gave no muscle value when it was requested for this chapter.

## Not done, and why
Matter, boundary conditions, eddy currents, skin effect: chapter 8. Stream functions: chapter 29. Noise of the sample and
the two rotating parts of the coil field: chapter 32. Loop inductance formula: computed by the program, derived in chapter 32.

## Proposed to the coordinator
Words settled in the glossary by this chapter, to be followed elsewhere: inductance «القاوری» (first draft: اندوکتانس 112,
القاوری 72, خودالقایی 11, القاپذیری 3); solenoid «سیملوله» (school word; first draft سولنوئید 35); permeability
«نفوذپذیری» (first draft also تراوایی 20); circulation «گردش».
