# Chapter 20: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: Hadi wants every line of the page 10 % stricter "to be safe". By how
  much does the stored energy of the 3 T magnet grow, and which lines cause it?
- The fact that decides it: a linear program over the whole winding space (lesson h).
- The answer on the last page: bore +42 %, length +30 %, field +24 %; sphere +7.5 %, stray field +1.7 %, deviation +0.7 %;
  all six together: no magnet exists. The dear lines are those that cannot be corrected after building, so they are taken
  from the task and not from caution: 3 T, 70 cm, 1.60 m.
- Published by name: `clinical_required_field`, `clinical_required_deviation`, `clinical_required_drift`,
  `clinical_patient_bore`, `clinical_lift_distance`, `bench_required_deviation`, `bench_required_temperature_drift`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Quantify field strength, homogeneity (ppm/DSV), temporal stability, fringe field | a to g |
| Translate imaging needs into magnet specs | b, d, h, summary |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-snr | How does SNR grow with the field? | two noise sources: exponent 7/4 at very low field, 1 at clinical field | four times for twice the field | SNR with both limits | – |
| b-field | Which field is enough? | smallest field that gives voxel and time; SAR grows with the square | more is better | time and SAR | SAR |
| c-ppm | Three numbers for one magnet: why? | sphere, measure and shim state belong to the number | 11 % larger sphere, little change | deviation against diameter | homogeneity, ppm, DSV, peak to peak, RMS |
| d-image | How many ppm does the image allow? | displacement = error / readout gradient | one limit serves all uses | error and gradient lines | – |
| e-drift | How fast may the field fall? | half a pixel in 30 min gives 0.1 ppm/h and 2.5 nohm | yearly fall matters | drift against limit | field drift |
| f-disturb | Lift at 6 m or room at 18 m? | same tesla, different pixel; periodic phase gives ghosts | a lift is only iron | field of the lift | ghost |
| g-fringe | Who stands inside the line? | cube root; three dimensions; 0.9 mT since 2022 | only the corridor counts | side view of the building | fringe field, hazard area |
| h-price | What does 10 % cost? | bore, length and field are dear and final | homogeneity is the dear one | bars | patient bore |

The ways in, in order: a guess; the wish of a user; a wrong choice that looks right; a bent grid; an image that moved; a
choice between two rooms; a floor plan; a proposal tested on paper.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Signal and noise against field, two regimes | derivation | a, derivation 2 |
| Loss in the body from Maxwell | derivation | derivation 1 |
| Full SNR equation and budget | result | a (ratio of the two machines); voxel and time in b; full budget stays with Ch 13 and 32 |
| Trade of field against resolution and time | example | b, exercise 8 |
| Crossover field | result | a |
| T1, SAR, wavelength, susceptibility, chemical shift | result | b (table of fields) |
| SAR limit of a TSE sequence | example | example 2 |
| ppm, DSV, peak to peak and RMS trap | definition | c |
| Bridge from ppm to image: distortion, fat, T2* | result | d |
| MRS line width | example | exercise 5 |
| T2* in GRE | example | d (sinc) |
| Multipole expansion, solution of Laplace | derivation | owner Ch 22 (b, derivation 3); growth with r^n in c |
| Scaling with the DSV; number of shim terms | result | c |
| ppm of a single Z2 term | example | exercise 4 |
| Numerical lab: ppm from a field map | code | program `deviation_numbers`; fit of shim terms belongs to Ch 27 |
| Drift, L/R, joint resistance | derivation | e, exercise 6 |
| Phase by drift | result | e (as displacement) |
| Vibration, cold head, cars, lifts | result | f, exercise 7 |
| 5 gauss line, dipole model | derivation | g, exercise 1 |
| Active and passive shielding, decay after cancellation | result | g; derivation in Ch 22 |
| Energy, link to quench | result | h; Ch 22, 24 |
| Flow-down, specification page | method | whole chapter; sheet in the summary |
| Short bore, tension matrix | result | h (measured by the program) |
| News 2023 to 2026: low field, 5 T, 7 T, 11.7 T | data | b (table); helium-free magnets Ch 25; gradient inserts Ch 29; open designs Ch 26 |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| 5 G line is the limit of the standard | edition 4 (2022) uses 0.9 mT; 0.5 mT remains an EU action level | table of three lines | mhra2026mri, iec60601_2_33_preview |
| Field falls as 1/r^4 after cancelling the dipole | the 1/r^4 term vanishes by mirror symmetry | 1/r^5 | derivation in Ch 22 |
| 0.55 T resistive or HTS, 7 T Nb3Sn, 9.4 to 11.7 T HTS | human magnets to 11.7 T are NbTi | superconducting from 0.55 T; conductor left to Ch 21 | facts, magnets |
| Fat shift 3.5 ppm, 224/448 Hz | shared value | 3.4 ppm, 217/434/1013 Hz | facts |
| Wavelength 28 cm at 3 T | lossless value | 24.5 cm in muscle | itis2025v5 |
| Energy 3 to 5 and 8 to 12 MJ | measured range differs | 2 to 4 MJ at 1.5 T; our magnet 11.06 MJ | cosmus2011advances, Ch 22 |
| Peak to peak is 3 to 6 times RMS | true only for one low-order term | about 8 times the volume RMS here | program, siemens_terra_datasheet |
| RMS in the lab code 1.42 ppm | grid points crowd at the poles, no weight | 1.18 ppm with area weight | old code run again |
| T2* loss from gamma times deltaB over the sphere | the loss follows the difference inside one voxel | sinc formula with the local slope | derivation |
| Drift gives a phase of 138 degrees | total offset, corrected before each scan | drift inside one series counts | hui2021drift |
| Moment of a car = chi V B / mu0 | for iron the shape limits it | m = 3 V B / mu0 (sphere) | Ch 8 |
| SNR gain 1.7 to 1.9 from 1.5 to 3 T without source | no source | 1.9 to 2.1 in carotid plaque, 2.4 in a phantom, matched coils | young2012carotid (abstract) |
| Helium 1700 L | shared value | about 1500 L | facts |
| Citations for low field, helium-free, 7 T and open designs | did not support the sentences | removed | – |
| Own round one: passer-by on the lower floor is below the zone | figure had a storey of 3.9 m, ledger 2.9 m | zone ends 1.64 m above the lower and 0.36 m above the upper floor; both need control | program, review |
| Own round one: 3.2 Hz after 30 min | it is the median over scanners of the MEAN offset in 30 min | mark over 0 to 30 min | hui2021drift |
| Own round one: real rise is not smaller | a limit that raises the base too gives no lower bound | peak fields 5.1, 5.6, 5.8, 6.3 T; rises at 76 A/mm2 | program |
| Own round one: bench has no limit for a lift | the rule gives 3.2 m | at least 5 m | program |

## Programs, and the second route that could disagree with them
- `requirements.py`: head resistance against direct integration of the loss; volume RMS against random points; screening
  against flux counted turn by turn; ghosts by Fourier transform.
- Storey numbers: the field itself computed at the two heights. Loss with capacitors: against `ch32/coil.py`.
- `price.py`: linear program on the full winding space. "No solution" is a proof for these cells. 1.5 T against the
  published range.

## Symbols
$R_c$, $R_b$ resistances; $a$ radius of the head; $\delta$ deviation in ppm; $\delta B$ disturbance (lesson f only);
$\Delta f$ difference across a voxel (d) or amplitude of a disturbance (f); $S$ signal (d), screened fraction (f box);
$m$ dipole moment; $W$ energy; $\varphi$ phase error.

## Not done, and why
- Thickness of iron in the wall: needs a saturable model (Ch 65).
- Stress in the price study: Ch 22 checks it for its design. Peak field is reported, not limited.
- Least energy instead of least conductor: only the reviewer ran it (39, 24, 24 % and below 7 %).
