# Chapter 11: plan (pilot)

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a ball of water (radius 1 cm) stands in the 50 mT magnet, with one
  turn of wire around it. A transmitter whose field is 2500 times weaker than the magnet's is switched on for a moment
  and off again. **What voltage does the turn of wire show afterwards?**
- The facts that decide it: how much magnetization there is (c-polarization), why a weak turning field can turn it
  (d-resonance), what to set for a full turn (e-frame, f-flip), what a wrong frequency costs (g-offres), the voltage (h-signal).
- The answer on the last page: 0.58 µV after 294 µs at 2.129 MHz; 0.35 µV if the frequency is 0.1 % wrong; practically
  nothing (below 0.001 µV) with a steady field. Choice: 20 µT, 294 µs, and the frequency is measured first, to within 700 Hz.
- What later chapters need (published by name): `larmor_frequency_bench`, `larmor_frequency_clinical`,
  `polarization_bench_room`, `polarization_clinical_body`, `proton_density_water_room/_body`,
  `magnetization_water_bench_room`, `magnetization_water_clinical_body`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Derive net magnetization, Larmor precession, and resonance | c-polarization, b-precession, d-resonance |
| Establish the rotating-frame description used everywhere after | e-frame, f-flip, g-offres, h-signal |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-moment | Which particles of water are magnetic for MRI, and how strongly? | The magnetic moment of a nucleus is gamma times its angular momentum. | the oxygen nucleus, the largest | one water molecule: which moments cancel | gyromagnetic ratio, receptivity |
| b-precession | Why does the proton not turn towards the field like a compass needle? | The torque is always perpendicular to the moment, so the moment goes round the field at gamma B0. | it lines up | cone with the torque as a tangent | precession, Larmor frequency |
| c-polarization | How strongly is water magnetized? | Moments point in all directions; only the average is not zero, and it is proportional to B0/T. | half up, half down; or nearly all aligned | two balls of directions, without and with field | polarization, magnetization, Curie's law |
| d-resonance | How can a field 2500 times weaker turn the magnetization? | A field that turns with the magnetization adds small rotations in one sense. | the weak field can do nothing, or the energy quantum does it | angle against time: tuned, 0.1 % off, steady | magnetic resonance, rotating-wave approximation, Bloch–Siegert shift, laboratory frame |
| e-frame | What does somebody who turns with the field see? | In the rotating frame the static field is reduced by omega/gamma; at resonance only B1 is left. | the strong field really vanishes | the same motion in both frames | rotating frame, effective field |
| f-flip | How long must the transmitter stay on? | The flip angle is gamma times the area under the B1 envelope. | longer gives more | Mz and Mxy against time | flip angle, hard pulse, Rabi frequency, longitudinal and transverse magnetization |
| g-offres | What does a wrong frequency cost? | M turns about the tilted effective field; the loss depends on offset divided by Rabi frequency. | a tiny error destroys everything, or nothing | tilted field with two cones; Mxy against offset | off-resonance, Rabi formula |
| h-signal | What does the coil show, and what does the receiver make of it? | The coil sees the change of the transverse magnetization in time; the receiver builds the rotating frame electrically. | a larger, steady M gives more voltage | ball, turn of wire, voltage | quadrature detection, reference frequency |
| i-shift (supplementary) | Do all protons have the same frequency? | Electrons weaken the field at the nucleus by a fraction that depends on the molecule. | yes | water and fat lines at three fields, against the width of a pulse | magnetic shielding, chemical shift |
| j-adiabatic (supplementary) | How to turn M over when B1 is not known? | A slowly tilting effective field takes M with it. | a stronger pulse | Mz against B1 for two pulses | adiabatic pulse, adiabatic condition |

The ways in, in order: a a count of particles; b a wrong answer that looks right; c a picture found in many books; d the
doubt of a colleague; e a merry-go-round; f a decision on the control panel; g a fault overnight; h history (1946);
i a person in the scanner; j a coil that is not uniform.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| mu = gamma S, magnitude of the angular momentum | relation | a |
| gamma from g factor and nuclear magneton; 658 times smaller than the electron | derivation, data | a |
| gamma against gamma-bar, trap of 2 pi | method | b |
| which nuclei have spin (even/odd rule); table of nuclei | rule, data | a (table corrected) |
| torque, equation of motion, component solution, clockwise sense | derivation | b |
| two constants of the motion; why precession and not alignment | result | b |
| Larmor frequencies at usual fields | data | b, table |
| need of a shielded room (127.7 MHz) | consequence | b (one sentence), Ch 54 |
| chemical shift, water–fat in hertz | result | i |
| number of protons in a voxel, magnetization as a vector sum | definition | c |
| Zeeman levels, Boltzmann ratio, tanh, high-temperature limit | derivation | c; full level sum in the key derivations |
| surplus of spins counted in 1 mm^3 | number | c (the ball of water), reading corrected |
| Curie's law for any I | derivation | key derivations, 1 |
| nuclear susceptibility against electronic susceptibility | result | exercise 9 with its reading |
| M0 at 1.5 T in numbers, proton density of water | data | c |
| hyperpolarization | outlook | c, last section (with source) |
| voltage goes with B0^2; SNR laws | scaling | h (both regimes, with their condition; new measurement) |
| resonance: swing picture, quantum condition | concept | d |
| linear field into two rotating fields; rotating-wave approximation; Bloch–Siegert | method | d, exercise 13 |
| derivative rule in a rotating frame; effective field | derivation | e, key derivations 2 |
| three regimes of the effective field; it is not a "real" field | reading | g, e |
| flip angle, also for a shaped pulse; 90 and 180 degree pulses | method | f |
| pulse of 500 us at 11.7 uT | example | exercise 5 (same class), example 1 |
| Rabi formula, probability against transverse magnetization | derivation, trap | g, key derivations 3 |
| width of excitation against pulse length | result | g |
| case offset = omega1 | example | table in g |
| adiabatic condition, inversion sweep, window with T2 | method | j, exercise 12 |
| receiver as rotating frame, I and Q, centre frequency | concept | h |
| Ehrenfest theorem, commutators, where it stops | derivation | key derivations 4, box in b |
| list "from this chapter to the rest of the book" | links | bridges of the lessons, scope |
| "advances 2023–2026": 7 T, 11.7 T, 64 mT, open source | news | 11.7 T in h; the rest belongs to Ch 17, 26, 33, 40, 47, 77 |
| code: constants and M0; rotating-frame simulation | code | companion/ch11/nmr.py; one short function in the tools section |
| 33 exercises | exercises | 14 exercises, each with its answer; the rest are self-tests or were duplicates of the text |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| "of every million protons about ten more point along the field than against it"; the others "cancel in pairs" and only the surplus "takes part in the signal" | Spins are not sorted into along and against, and there is no separate group that makes the signal. | All directions occur; the distribution is very slightly denser towards the field. All protons turn together under a pulse. P is a mean, not a share of aligned protons. | williamson2019spins; own calculation (`mean_cosine`) |
| Resonance: a photon is absorbed "only if its energy is exactly the gap"; classical and photon pictures are presented as equal proofs | It gives the frequency but not the 90 degree turn, the phase or the finite width. A finite pulse also acts beside the exact frequency (the chapter's own Rabi formula). | Resonance is the adding up of small rotations in one sense; the level gap explains why the frequency is the same. | own calculation in the laboratory frame |
| "If the pulse is not exactly on resonance, M cannot be turned completely into the transverse plane" | False for offsets up to omega1: the cone about the tilted axis still crosses the plane. | Up to offset = omega1 the plane can be reached, with a longer pulse; beyond, the largest Mxy is 2r/(1+r^2), r = offset/omega1. | derivation in g; test `test_transverse_plane_is_reached_up_to_offset_f1` |
| Simulation turns M from +z to −y (right-handed rotation about B_eff) | Contradicts the chapter's own dM/dt = gamma M x B, which gives +y. | +y'. Some books count the other way and write −y'; the difference is a convention. | equation in f; test |
| Residual phase "e^{+i dw t}" beside e^{−i(w0−wref)t} three lines above | Two signs for one quantity. | e^{−i dw t} everywhere, dw = w0 − wref. | derivation in h; test |
| Shielding constant "a few ppm" | The constant for protons in water is 25.7 ppm; only the DIFFERENCES between tissues' molecules are a few ppm. | 25.7 ppm for water at 25 °C; water–fat difference 3.3 to 3.5 ppm. | nist_codata2022; mriq_fatwater |
| Water–fat "3.5 ppm", 224 Hz at 1.5 T, as one fixed number | Fat has several peaks, so no single exact value exists. | main fat peak: about 3.4 ppm, 217 Hz at 1.5 T; the stated range is 3.3 to 3.5 ppm. | mriq_fatwater |
| The proton has "the highest gamma" | Tritium is higher (IUPAC Table 1: 106.66 % of 1H). | highest of all stable nuclei. | harris2001nmr |
| Table of nuclei: 40.078 MHz/T for 19F beside 11.262 for 23Na and 17.235 for 31P | Values of two kinds in one column (from moments, and from measured frequencies). | one kind: measured frequency ratio times 42.577; 19F 40.063, 13C 10.706. Abundance of 1H 99.99 %. | harris2001nmr |
| "nuclei with an odd number of nucleons have half-integer spin" as the only other case | Odd–odd nuclei (2H, 14N) have spin 1 and are missing. | full rule with three cases. | harris2001nmr |
| Hyperpolarization "is based on" M0 proportional to 1/T | Hyperpolarized spins are not in equilibrium; two methods: laser light with rubidium vapour for 129Xe; very low temperature with electrons, then dissolution, for 13C. | stated so, with 37 % for 13C after dissolution at 3.35 T; both methods named. | ardenkjaer2003dnp, ball2022xenon |
| SNR "rises even faster than B0" and, later, "almost linearly when the body dominates" | Contradiction; the linear law holds only while the wavelength in tissue is long. | voltage ~ B0^2; SNR grows more slowly, by an amount that depends on the noise source. The exponents and the measurement (lester2022snr) belong to ch32. | (own derivation) |
| The adiabatic condition sets a "floor" for the speed | It sets a ceiling for the speed, that is a floor for the duration. | duration between a lower limit (adiabatic condition) and an upper limit (T2). | derivation in j |
| Adiabatic inversion "independent of the exact B1" | Only above a minimum B1, and a short sweep leaves an error of some per cent. | Mz between −0.88 and −1.00 for ±30 % in the case computed. | companion/ch11 |
| gamma = 2.6752218744e8 (CODATA 2018) | superseded | 2.6752218708e8, CODATA 2022, free proton; the shielded value is listed separately. | nist_codata2022 |
| Citations clinical7t2024, hyperfine_swoop, lowfield2024review, pulseq, ocra, marcos2023, osii_one, mri4all2023, opensourcemri2024 | News that this chapter does not need; not opened. | removed from this chapter. | |

## Programs, and the second route that could disagree with them

`companion/ch11/nmr.py`, tests in `test_nmr.py`. Second routes:
1. the pulse is followed in the laboratory frame, step by step, through 625 turns, without effective field: it fails if the
   effective field, its sign or the sense of rotation were wrong;
2. Curie's law against the sum over levels (and a test at 5 mK where the law must fail);
3. gamma against g factor and nuclear magneton;
4. the mean over a sphere of directions against tanh.
Shared by both routes and therefore not tested: dM/dt = gamma M x B itself, no relaxation, uniform fields.

## Symbols

$\mu$ magnetic moment; $S$ angular momentum; $\gamma$ in rad/s/T, $\bar\gamma$ in Hz/T; $B_0$ static field; $B_1$ amplitude of
the rotating component; $\omega_0,f_0$ Larmor; $\omega,f$ of the transmitter; $\Delta\omega=\omega_0-\omega$; $\omega_1,f_1$ Rabi;
$P$ polarization; $n$ protons per volume; $M_0$, $M_z$, $M_{xy}$; $\alpha$ flip angle; $\theta$ angle of the effective field
with $z'$; $\sigma$ shielding; $\delta$ chemical shift; $T$ temperature only; pulse length $t_p$; $R$ radius of the ball.

## Assumptions (rows ready for outline/ledger.yml)

```yaml
  - {id: A-220, chapter: 11, date: "2026-12-24", text: "Bench transmitter: rotating amplitude B1 = 20 uT. Chosen for teaching."}
  - {id: A-221, chapter: 11, date: "2026-12-24", text: "Ball of water, radius 1 cm, one turn of wire around it. Chosen for teaching."}
  - {id: A-222, chapter: 11, date: "2026-12-24", text: "Bench field 0.1 % above the planned value (magnet 0.8 degrees colder). Chosen for teaching."}
  - {id: A-223, chapter: 11, date: "2026-12-24", text: "B1 = 5 uT in the 3 T example. Chosen for teaching."}
  - {id: A-224, chapter: 11, date: "2026-12-24", text: "Adiabatic sweep: 10 kHz in 10 ms, Rabi frequency 1000 Hz. Chosen for teaching."}
```

## Not done, and why

Measured SNR in tissue and coil design: Ch 32. Selective pulses: Ch 14. Relaxation during the pulse: Ch 12.
