# Chapter 8: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the wall of the warm bore of the clinical magnet is a metal tube around
  the gradient coil. Zohreh proposes aluminium, because a magnet does not stick to it. **One millisecond after the current of a
  gradient pulse has reached its final value, what fraction of the commanded gradient exists at the centre?**
- The facts that decide it: Zohreh is right for the static field (a to e: −0.04 ppm); a changing field drives eddy currents
  (g); crossing the wall takes 0.08 ms, which looks harmless; the decay of the current around the tube takes 36 ms (h).
- The answer at the end of the last main lesson (i), for the wall alone: 0.50 with 5 mm aluminium, 0.91 with 3 mm steel. With an
  assumed cold aluminium shield behind the steel wall: 0.59. So thin steel alone is not enough. Choice: thin steel and an
  actively shielded coil (flux 1/20: shortfall 0.4 % from the wall, 2.1 % with the cold shield); the small rest is compensated in the current (j).
- Published by name: `copper_skin_depth_bench`, `copper_skin_depth_clinical`, `tube_time_aluminium`, `tube_time_steel`,
  `gradient_fraction_after_ramp_aluminium`, `gradient_fraction_after_ramp_steel`, `air_ball_shift_pole_clinical`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Treat magnetization, boundary conditions, skin effect, and eddy currents | a, c, g, h |
| Connect to gradient eddy currents and RF penetration | i, j (gradient); l, k (RF) |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-magnetization | What does a rod add to the field inside it? | Magnetization acts like a current on the surface; B = µ0(H + M). | H is "the real field" | cells of current in a cross section; rod like a solenoid | magnetization, bound surface current, H |
| b-susceptibility | How strongly does a material respond? | One number χ is enough only for a linear material. | "not attracted" = no response | M against H for three classes | susceptibility, relative permeability, dia-, para-, ferromagnetic |
| c-boundary | What happens to B at the surface? | Normal B and tangential H are continuous. | all of B is continuous | pillbox and rectangle; line at iron | electromagnetic boundary conditions |
| d-shape | Does the frequency of water depend on the shape of the tube? | Shape decides through N; the proton sees (1/3 − N)Δχ. | frequency depends on material only | Lorentz sphere; ball, two cylinders with shifts | demagnetizing factor, Lorentz sphere |
| e-cavity | How far does the error of an air cavity reach? | A dipole field: positive along B0, half as large and negative beside, 1/r³. | shift only in the cavity; the wall disturbs the bore | map of contours | (none) |
| f-electric | When is matter a conductor, when an insulator? | The ratio σ/(ωε) decides. | tissue is an insulator, or a conductor, always | ratio against frequency | electric polarization, D, relative permittivity, conductivity |
| g-skin | How deep does a changing field enter a metal? | It diffuses: depth √(2/ωµσ), time ∝ thickness². | after 0.08 ms the wall is transparent, so all is well | profile with two moments | skin effect, skin depth |
| h-tube | How long does the current around the tube last? | L/R: µ0σad/2, radius × thickness, not thickness². | the thickness alone | tube with directions; B against time | eddy current |
| i-gradient | Answer of the chapter | Shortfall = sum of decaying exponentials; ramp time matters. | half the field = half the tube time | response of the two walls | active shielding |
| j-preemphasis (suppl.) | Can the current be changed instead? | Overshoot α/(1−α) with τ(1−α) cancels one exponential. | use α and τ themselves | command, response before and after | pre-emphasis |
| k-wire (suppl.) | Why is a thick wire no better at 128 MHz? | Current flows in a skin of δ; R grows with √f. | R falls with the area | cross section; ratio against a/δ | surface resistance, proximity effect, Litz wire |
| l-tissue (suppl.) | Why is the image of the trunk dark in places at 3 T? | Wave number is complex: wavelength and depth together. | depth from the metal formula | profile in a 30 cm layer at three frequencies | (none) |

The ways in, in order: a a demonstration at the bench; b a magnet on two metals; c a drawing that cannot be right; d a guess
with two tubes; e a dark spot in an image; f two answers to one question; g a sum of Hadi that looks reassuring; h the sum is
right and the conclusion wrong; i the decision; j an idea of Hadi; k a data sheet of wire; l an image.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| dipoles, P, bound charge, D, proof with the divergence theorem | derivation | f; derivations 1 |
| M, bound current, H, proof | derivation | a; derivations 1 |
| Maxwell's equations in matter | table | f (table of four conditions), derivations 1 |
| linear relations, χ, µr, εr | law | b, f |
| tensor susceptibility, dispersion | note | ch49 (round two: removed from b) |
| CGS against SI | trap | b |
| Curie law, Langevin | law | b (statement; derivation is chapter 11) |
| why nuclear magnetization is small | number | ch11 (round two: removed from b) |
| table of susceptibilities | data | b, corrected |
| hysteresis, permanent magnets | outlook | b; chapter 26 |
| field of a sphere, N | derivation | d, derivations 2 |
| tissue/air jump of frequency | example | e, corrected |
| shift in EPI and GRE pixels | example | chapters 16 and 45 |
| four boundary conditions | derivation | c (magnetic), l (electric) |
| perfect conductor | limit | c (K_f in the condition for H), k |
| surface charge at tissue borders | consequence | l |
| scaling, criterion of quasistatics, table | criterion | f, l |
| MQS and EQS | names | f (as "which current is larger") |
| potentials in quasistatics | tool | chapter 28 |
| charge relaxation | derivation | l, derivations 5 |
| diffusion equation | derivation | g |
| harmonic solution, δ, phase | derivation | g |
| surface resistance, power per area | derivation | k, derivations 4 |
| skin depth in copper and tissue | number | g, l |
| R_ac/R_dc and Q | example | k |
| proximity, Litz | rule | k |
| slab with a step, series, time constants | derivation | g (series in one sentence; round two); numerical solution: chapter 28 |
| slab of aluminium as "the cryostat" | model | replaced by the tube (h) |
| gradient eddy currents: origin, shielding, pre-emphasis | method | i, j |
| exact pre-emphasis pair | derivation | j |
| B0 and cross terms | list | j (one sentence); chapters 29, 45 |
| GSTF | method | chapter 31 |
| acoustic noise, heating of the cryostat | consequence | chapters 29, 25 |
| k = β − iα, dielectric effect, B1 | derivation | l |
| SAR scaling | rule | chapters 7, 37 |
| news 2023–2026 | news | chapters 29, 33, 37 |
| Labs A, B, C | code | see "What chapter 28 inherits" |
| 28 exercises | exercises | 10 exercises with answers (round two) |

## What chapter 28 inherits

- Lab A: Crank–Nicolson for a step on a slab (ran today: 0.4456 ms, equal to 4µσd²/π² with half thickness d); extension to two layers.
- Lab B: boundary-value problem of the skin depth (ran today; error 2.5e-3), mesh against δ.
- The ring model of this chapter (`wall_modes`) as an independent check of an axisymmetric finite element model of the wall.
- Potentials A and φ in quasistatics, gauge.
- This chapter keeps only one short function: the wall as 360 rings.

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| cortical bone −11 ppm | near the measurement; our round one (−8.86, an input of a simulator) was wrong | −11.3 ppm; about 2.3 ppm from tissue | hopkins1997bone |
| fat −5.55 ppm (our round one) | chemical shift mixed into a susceptibility | about −8.4 ppm; +0.6 ppm from soft tissue | ong2015fat |
| shift inside a sphere from (1 − N)χ | macroscopic field, not the field at the nucleus | (1/3 − N)Δχ: sphere 0, along +χ/3, across −χ/6 | derivation; zulf2025review |
| 27 µT, 1.1 kHz jump at a tissue–air boundary | difference of susceptibility taken as the field step | at most +801 Hz (along B0) and −401 Hz (beside) for a ball at 3 T | own derivation, second route in tests |
| time constant of the cryostat 0.45 ms, ∝ d² | slab with free access from both sides | tube: µ0σad/2 = 36 ms, ∝ radius × thickness; the slab time is 0.08 ms | own derivation; rings against Bessel functions |
| to halve the time constant divide the thickness by √2 | same | halve the thickness | same |
| Lab C: "largest residual 6.96 %" | low-pass filter with weight α: the shortfall grows and stays for ever at 7 % | shortfall appears with the ramp and decays to zero | code run today |
| copper 59.6 MS/m | not the standard value | 58.0 MS/m | nbs1966copper |
| "aluminium" 35 MS/m for a structural wall | pure metal, not the alloy of a structure | 6061-T6 about 25 MS/m | usto33b1 |
| charge relaxation in copper 1.5e-19 s | below the collision time of electrons, so Ohm's law does not hold | formula used only for tissue | reasoning |
| tissue σ and εr from memory | values | IT'IS 5.0 | itis2025v5 |
| skin formula used for tissue (about 5 cm) | σ/ωε = 1.6, not a good conductor | 7.1 cm at 127.7 MHz | computed |
| product and literature news with unread citations | unread | removed | – |

## Tests of the program

Round two: wall and cold shield together, rings (1.8 and 1.7 m) against endless tubes; alternating field in a tube.

Sphere by bound currents; wall as two solenoids; lattice sum for the Lorentz sphere; skin profile and crossing time on a grid;
tube time as L/R; ring model against a sum over Bessel functions (0.4965 and 0.4976, 0.8987 and 0.8981 for a step); ramp
formula by steps; wire formula in both limits.
