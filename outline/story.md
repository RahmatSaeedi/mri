# The story file: facts that every chapter shares

Only the coordinator edits this file; a writer who needs a new fact proposes it in the chapter's plan.

## The running project: one team, two machines

A small fictional laboratory («آزمایشگاه») at an unnamed university hospital. It really builds the first machine; it
designs the second on paper to learn what a clinical machine demands.

| | «دستگاه رومیزی» (bench scanner) | «دستگاه بالینی» (clinical scanner) |
|---|---|---|
| State | built step by step through the book; first signal in Ch 55 | design study only; never said to be built or approved |
| Field | 50 mT, permanent Halbach array | 3 T, superconducting NbTi, actively shielded |
| Proton frequency | 2.129 MHz | 127.7 MHz |
| Subject | phantoms, fruit; no person is scanned with it in this book | the adult human body, in the design calculations |
| Bore | clear bore 0.30 m, length 0.54 m; 25 double rings, 3126 N45H cubes of 12 mm, 40.5 kg; peak to peak in 20 cm: 287 ppm on paper with pockets turned back by up to 0.63 degrees, about 3300 ppm built and before shimming (2470 to 4210), 18,300 ppm with loose pockets; warmest 80 °C; largest force between two parts 614 N, a REPULSION; two of the 24 rings are pulled in at the end of building, up to 87 N (owner Ch 26, `bench_magnet_*`; final). B0 is across the bore | patient bore 70 cm; warm bore of the cryostat 90 cm (gradient and RF coils stand between the two; owner Ch 22) |
| Current, inductance, energy | none | 500 A assumed; COMPUTED by the owner, Ch 22: 11.1 MJ, 88 H (table below) |
| Gradients | owner Ch 29 (bench case) | 45 mT/m, 200 T/m/s (owner Ch 29) |
| Console | open-source, owner Ch 40 | commercial class, Ch 38 |

The first draft used 30, 40 and 50 H for "the" magnet and 4 to 12 MJ in different chapters. From now on Ch 22 publishes
`clinical_inductance`, `clinical_energy`, and Ch 24, 25, 59, 65 read them by name. A chapter may use another magnet as
an example, but then says so («یک آهنربای دیگر»).

Many lessons need no project. The project never replaces the physics.

## People (four; fictional)

| Name | Profession | Asks or decides about |
|---|---|---|
| مریم | فیزیک‌دان | spins, sequences, reconstruction, what a measurement proves |
| هادی | مهندس الکترونیک | RF, gradients, console, software, noise |
| زهره | مهندس مکانیک | magnet, cryogenics, workshop, structure, maintenance |
| نیلوفر | کارشناس تصویربرداری | the person in the scanner, protocols, safety, daily use |

Other experts of one chapter are named by their job («مدیر کیفیت»، «بازرس»), without a name. No gendered words, no
biographies. Everyone is right at least as often as wrong. One or two lines of natural speech, only where a person would
really ask or decide. Many lessons need nobody.

## Conventions of physics for the whole book

- $\gamma/2\pi=42.577$ MHz/T for the proton in prose and tables ($\gamma$ in rad/s/T, $\bar\gamma=\gamma/2\pi$ in Hz/T).
- $d\mathbf M/dt=\gamma\,\mathbf M\times\mathbf B$: for $\gamma>0$ the precession about $+z$ is **clockwise** seen from
  $+z$, $M_{xy}=M_x+iM_y\propto e^{-i\omega_0t}$, $\omega_0=\gamma B_0>0$.
- $k(t)=\bar\gamma\int_0^tG\,dt'$; signal $s(k)=\int\rho(r)\,e^{-i2\pi k\cdot r}\,dr$.
- $B_1$ means the amplitude of the rotating component $B_1^+$; say so where a linear field appears.
- SNR of a whole sample: say which noise dominates (coil or body) before writing a power of $B_0$.
- Temperature of the body 310 K; room 293 K unless said.

## Shared values settled 2026-12-24 (sources in `outline/facts/`)

| Quantity | Use in all chapters |
|---|---|
| Helium in a conventional clinical magnet | about 1500 L (range 1000 to 2000) |
| Helium in a sealed 1.5 T magnet | 0.7 to 7 L, NbTi conductor; no adult 3 T of this kind is cleared (Dec 2026) |
| Latent heat of helium | 20.56 kJ/kg at the boiling point (4.224 K), 20.70 kJ/kg at 4.2 K: name the temperature; 1 W boils 1.40 L/h |
| Expansion, liquid to gas | about 750 at 20 °C (name the temperature) |
| Conductor of human magnets | NbTi up to 11.7 T; HTS first at 14 T (under construction) |
| Remanence of NdFeB | −0.12 % per °C, that is −1200 ppm/°C; at 50 mT about −2.6 kHz per °C |
| Stored energy | of the clinical machine: Ch 22, by name. Typical commercial (Cosmus and Parizh 2011, table I): 1.5 T 2 to 4 MJ, 3 T 10 to 15 MJ, 7 T 50 to 90 MJ |
| Portable 64 mT product | magnet 323 kg, system 635 kg; the maker says permanent magnet, not Halbach |
| Boundary of the magnet's hazard zone | 0.9 mT (9 G), IEC 60601-2-33 edition 4 (2022), as given by MHRA 2026. 0.5 mT is the older line, still an EU worker action level |
| Limits of IEC 60601-2-33 | only the table in `facts/standards-safety.md`, "as given by MHRA 2026"; no clause numbers |
| US quality rule | QMSR (since 2 Feb 2026), refers to ISO 13485; not "21 CFR 820.30" |
| T1, T2, T2*, proton density | ONLY the table in `facts/physics-clinical.md`, section 1, with «حدود»; an empty cell stays empty |
| Fat-water shift | 3.4 ppm: 217 / 434 / 1013 Hz at 1.5 / 3 / 7 T |
| Diffusion of free water | 3.0e-3 mm²/s at 37 °C |
| Which facts file | magnets-systems: 10, 20-28, 50, 65, 72, 76, 77. hardware-software: 14-19, 28-49, 51, 52, 55, 57. standards-safety: 27, 37, 54, 56-72, 75, 76. physics-clinical: 1-19, 32-37, 44-49, 60, 73, 74, 77 |

## Sign of a frequency offset (whole book)

$\Delta f=f_0-f_{\text{ref}}$: positive when the Larmor frequency is ABOVE the reference. The signal is then
$e^{-i2\pi\Delta f\,t}$, it turns clockwise, and with the kernel $e^{-i\omega t}$ its line stands at $-\Delta f$ of a spectrum. A
chapter that uses both meanings says so in one sentence. Chapters 2, 4, 11, 13, 16, 17, 27, 36, 45.

## The clinical magnet as Ch 22 publishes it (read by name from `companion/ch22/expected/handover.json`)

Confirmed 2026-12-24 by the expert review of Ch 22 with an independent program; read by name all the same.

| Key | Value |
|---|---|
| `clinical_energy`, `clinical_inductance`, `clinical_current` | 11.06 MJ, 88.45 H, 500 A |
| `clinical_peak_field`, `_shield` | 5.12 T (end coils), 2.75 T (shielding coils) |
| `clinical_load_line`, `clinical_sharing_temperature` | 0.672 at 4.2 K, 6.04 K (assumed Jc 3000 A/mm² at 5 T, 4.2 K) |
| `clinical_conductor_length`, `_mass`, `_metal_area`, `clinical_copper_ratio` | 76.0 km, 3143 kg, 4.785 mm², 8 |
| `clinical_cold_mass_estimate` | 4714 kg: conductor plus 50 %, a rough estimate; say so |
| `clinical_winding_*` | radii 0.50 to 0.95 m, length 1.60 m, 95.2 A/mm² |
| `clinical_warm_bore`, `clinical_cryostat_length` | 0.90 m, 1.80 m |
| `clinical_homogeneity_45cm` | 9.3 ppm peak to peak on paper, before building errors and shimming (needs dimensions to 0.001 mm) |
| `clinical_stray_*` | 0.5 mT at 4.71 m (axis) and 2.74 m (middle plane); 0.9 mT at 4.16 and 2.56 m |
| `clinical_hoop_stress_metal`, `clinical_end_coil_force` | 79.8 MPa, 3.9 MN |
| bench transmitter protection (Ch 62, invented for the story, not measured) | 50 W amplifier with two stop channels; log of 500 mornings; afterwards two supplies, two permission loops, 2 W amplifier for daily work |
| bench cabinet (Ch 64, invented for the story, not measured) | class I, 230 V, breaker C16, residual current device 30 mA, filter 4.7 nF per side, bought ready with certified supplies; optical fibre to the computer; its protective conductor was found loose and was repaired by the authorised service |
