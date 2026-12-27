# Chapter 22: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: Hadi must choose the power supply and the protection of the 3 T
  magnet and needs one number: **how much energy does the magnetic field store?** Three old notes say 30, 40 and 50 H at
  500 A; Hadi's own estimate from the volume of the bore gives 3.7 MJ (29 H).
- The facts that decide it: the shape of the windings (lessons a to d), the shield (e: main coils alone would store
  7.7 MJ) and the field outside the bore (h: only 35 % of the energy is in the bore).
- The answer on the last page: 11.1 MJ, 88 H at 500 A. Choice: a 10 V supply charges it in 1.2 h; the 40 H note fits a
  published 1.5 T magnet at 468 A.
- Published by name: `clinical_current`, `clinical_inductance`, `clinical_energy`, `clinical_peak_field`,
  `clinical_peak_field_shield`, `clinical_load_line`, `clinical_sharing_temperature`, `clinical_conductor_length`,
  `clinical_conductor_mass`, `clinical_cold_mass_estimate`, `clinical_conductor_metal_area`, `clinical_copper_ratio`,
  `clinical_winding_*`, `clinical_warm_bore`, `clinical_cryostat_length`, `clinical_homogeneity_45cm`, `clinical_stray_*`,
  `clinical_hoop_stress_metal`, `clinical_end_coil_force`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Design solenoid and actively-shielded coil sets; optimize homogeneity | a, b, c, d, e |
| Simulate the field with an FEM/Biot–Savart solver | c, d (Biot–Savart), j (FEM), tools |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-solenoid | How long must a single solenoid be for 10 ppm? | The ends weaken the field with the square of the distance; length cures it far too slowly (15 m) | twice as long is enough | field along the axis | peak-to-peak deviation, uniform sphere |
| b-zonal | How to describe the field in the whole sphere with a few numbers? | The field on the axis fixes the field in the sphere; each term has its own shape | the axis says nothing about points off it | shapes of the terms 2, 4, 6 | zonal harmonic |
| c-pairs | Can wrong fields cancel one another? | Loops near the centre and far from it give second-order terms of opposite sign | more current near the centre | contribution of a loop against its place | ampere-turn |
| d-optimize | Where should the conductor go? | A computer finds the least conductor under linear limits; it proposes four pairs of coils itself | conductor spread evenly | map of the cells and the final windings | main coil, linear programming |
| e-shield | How does the stray field shrink from 12.6 m to 4.7 m? | An opposite dipole moment at a larger radius cancels the far field and costs only part of the centre field | equal and opposite ampere-turns | 0.5 mT contours | shielding coil |
| f-peak | Is 500 A safe for the wire? | The conductor sees 5.1 T, not 3 T; margin is measured along the load line | the wire sees 3 T | winding coloured by field; load line | peak field, load line, current-sharing temperature |
| g-forces | Which way and how hard does the field push? | Radial force becomes tension; axial force pulls the end coils towards the centre with 400 t | coils pushed apart | arrows on the half section | hoop stress, axial force |
| h-energy | How much energy? | The field outside the bore stores two thirds; three routes agree | volume of the bore × energy density | shares of energy by region | stored energy |
| i-tolerance (supplementary) | What does 1 mm do? | 1 mm gives hundreds of ppm: the calculated 9 ppm needs shimming | mm on 1 m does not matter | bars ppm per mm | sensitivity matrix |
| j-fem (supplementary) | How to test the calculation with another method? | Finite elements know the field by its energy on a mesh; the error falls as the mesh gets finer | two programs that agree must be right | mesh and convergence | - |

The ways in, in order: a a wrong answer that looks right; b a measuring task; c something to try with a sketch; d a decision;
e the room next door; f a doubt of Zohreh; g a picture; h Hadi's estimate; i a workshop drawing; j a doubt about programs.

## Knowledge inventory (old chapter)

| Item | Kind | New home |
|---|---|---|
| loop on and off the axis (elliptic integrals) | derivation | c, tools (code) ; on-axis from Ch 7 |
| Gegenbauer series of a loop, zero at 63.4 degrees | derivation | c (sign change), derivations 2, exercise 6 |
| finite solenoid, c2, why length does not help | derivation | a, derivations 1 |
| spherical harmonics, axial and mirror symmetry | result | b |
| the axis determines the volume | theorem | b, derivations 3 |
| convergence radius | limit | b (corrected) |
| ppm, p-p of P2, P4, P6, error budget | data | b, exercise 4 |
| ppm to Hz | result | b |
| Helmholtz pair; Maxwell pair | derivation | c; Maxwell pair belongs to Ch 29 (named) |
| counting unknowns; 6/8/10 coils | argument | c (corrected), d |
| least squares, sensitivity matrix, conditioning, SVD, Tikhonov | method | d (deeper box), i |
| worked example: Z2 cancelled by a pair | example | m, example 1 |
| fringe field, 5 G line | concept | e (limit values: Ch 20) |
| dipole cancellation, next odd terms, 1/r^5 | derivation | e, derivations 4 |
| price of the shield; choice of its radius | example | e, m example 2 |
| coupling shield -> main turns -> peak field | argument | e, f |
| passive (iron) shield | comparison | e, exercise 3 |
| stored energy, inductance, charging voltage | result | h |
| magnetic pressure, hoop stress, axial force, torque outside | derivation | g; torque: exercise 11 |
| load line | concept | f |
| laboratory: Biot–Savart solver, harmonics, 5 G, forces, currents | program | companion program, tools, simulation exercises |
| FEM check, iron, mesh pitfalls | method | j |
| 7 T, 9.4 to 11.7 T magnets | data | h (table of published magnets) |
| helium-free, HTS, inserts, low field, open source | news | Ch 25, 21, 29, 26, 40; not repeated here |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| 40 or 50 H and 5 MJ at 1.5 T; 8 to 15 MJ, 30 to 50 H at 3 T | inconsistent with one another and with 500 A | one computed magnet: 11.1 MJ, 88 H at 500 A; three routes | companion program |
| 40 H for "the" magnet | it is a value of a 1.5 T magnet at 468 A | 4.47 MJ, 40.8 H | Johnstone 2017 poster |
| 7 T whole body 30 to 50 MJ | too low for a published magnet | 78.9 MJ | CMRR page |
| peak field 2.3 to 2.5 T at 1.5 T | too low | above 3 T in commercial magnets | Parizh 2017 |
| N pairs cancel N terms | each pair has a place and a current: 2N unknowns, one is the scale | 2N − 1 terms | derivation, program |
| the series converges inside the smallest sphere that contains the sources | reversed | inside the largest sphere without current | theory |
| hoop: axial current in a radial field | the current runs around the axis | azimuthal current in the axial field | derivation |
| hoop example: conductor near yield at 135 MPa against steel 300 MPa | no such conclusion follows | mean 73 MPa on the winding, 80 MPa on the metal; typical 50 to 100 | program; Parizh 2017 |
| shield force "tens to hundreds of tonnes", repulsion | not computed | shield coil 110 t outwards, end coil 398 t towards the centre | program |
| pressure 60 times larger "explains almost all the cost" | unsupported | deleted | - |
| classic magnet holds tens to hundreds of litres of helium | wrong | belongs to Ch 25 (about 1500 L) | facts file |
| shield radius 1.6 to 2 times the main radius as a rule | no source | our ratio 1.72, set by the cryostat | program |
| solenoid must be "tens of metres" | exaggerated for 10 ppm | 15 m (mean radius 0.55 m, 45 cm sphere) | program |
| nine citations never opened | unread | removed | - |

## Programs, and the second route that could disagree with them
- `field.py` (rings with Gauss points, exact sheets inside the winding), `design.py` (linear program, repeated linear
  programs, whole turns), `magnet.py` (all numbers, 30 s).
- Energy: (1) mutual inductance of rings, (2) finite elements for the flux function, (3) forces through the virial theorem.
- Topology: the linear program on 1 cm cells knows nothing of "coils" and finds four pairs.
- Field: elliptic integrals against a direct Biot–Savart sum and against the zonal series.
- Scale: the 1.5 T case of the review 2017 (windings 1.5 m), 2.6 MJ, 3.3 T peak and 16.7 kA km against 2 to 3 MJ and 15 to 20 kA km.

## Symbols (one meaning each)
a radius of a loop; b half length of a solenoid; z place on the axis; h place of a loop on the axis (z0 in the program);
r, theta spherical coordinates about the centre; R radius of the uniform sphere (0.225 m); c_n field terms on the axis,
relative, in (z/a)^n; Z_n the same in ppm at R; J current density of the winding; sigma stress; W energy; L inductance; I current; V
voltage; m dipole moment; N turns.

## Not done, and why
- No stress analysis of the whole cold mass (Ch 23 owns the structure); only the forces and the mean hoop stress.
- Cold mass is an estimate: conductor plus an assumed 50 %.
- The iron of the room and passive shims are not modelled (Ch 27).
- Story file says "70 cm warm bore": here 70 cm is the patient bore and 90 cm the warm bore of the cryostat.
