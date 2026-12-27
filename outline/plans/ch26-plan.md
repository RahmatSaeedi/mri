# Chapter 26: plan

## The chapter in four lines
- Opening puzzle, ONE quantity: the program gives 270 ppm peak to peak in the 20 cm sphere for the group's 3126 cubes, the
  specification of Ch 20 asks 1600 ppm. Zohreh wants to leave out the shims. Maryam shows a published machine: 266 ppm
  calculated, 24 600 ppm measured. **What will the deviation of the group's magnet be before shimming?**
- The facts that decide it: the torque that each cube feels (g), the drift (h), the size of one error per cube (i).
- The answer (round two): about 3300 ppm (2500 to 4200) with corrected pockets and every cube fixed to 0.1 degree; 9000 without the correction; about 18 000 ppm in pockets 0.2 mm loose.
  Never 270, and in no simulated case 1600: shims belong to the machine.
- Published by name: `bench_magnet_*` in `companion/ch26/expected/handover.json`; field map `companion/ch26/field_map.csv`.

## Items of the book plan

| Item | Lesson |
|---|---|
| Halbach permanent-magnet arrays | c, d, e, f, i |
| resistive options | j, exercise with the Fabry factor |
| the low-field case as realistic stepping-stone | i, j, summary |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-current | Who pays for the field of a permanent magnet? | Aligned atomic moments keep B without power; inside, H points against M | energy must be supplied | cube with M, H, B arrows | permanent magnet, domain, polarization, remanence |
| b-grade | Which grade survives in the array and in the heat? | Choose by coercivity at the warmest temperature, not by remanence | the strongest grade | reverse field and HcJ against temperature | intrinsic coercivity, curve, operating line, irreversible loss |
| c-cube | Is a cube a dipole? | beyond two sides the error is about 1 %, from the ring to the centre nil | shape always matters | exact and dipole field | - |
| d-rotation | How must the cubes point? | magnetization turns twice as fast as position | all the same way: nothing in a long tube | ring with arrows, two fields | Halbach array |
| e-cylinder | How many millitesla? | Br ln(ro/ri), then the prices of gaps and length | infinite formula is the answer (248 mT) | ladder 248 to 50 mT | - |
| f-radii | How does one get from 46 000 to 270 ppm? | rings of different radius cancel each other's error, found by a program | equal rings are the best | profile on the bore axis, rings | - |
| g-forces | How to put it together without injury? | each cube is pulled and turned by the others; the magnet cannot be switched off | outside field small = harmless | force against gap; stray field lines | - |
| h-temperature | What does one degree do? | whole field −0.12 % per degree: follow the frequency, keep changes slow and even | only tune once | drift after a 2 K step | - |
| i-errors | Answer | random errors partly cancel, a common turn does not | tolerances average out | bars for each error, turn curve | - |
| j-options (supplementary) | When another magnet? | Halbach wins in mass and stray field, yoke in access, superconductor in signal | one magnet is best | table | yoke |

## Knowledge inventory (old chapter)

| Item | New home |
|---|---|
| B = mu0(H+M), magnetic charge, demagnetizing factor | a |
| curve, Br, HcB, HcJ, recoil line | b |
| BHmax = Br^2/4mu0, volume theorem | b (one sentence), derivation 4 |
| load line, leakage | b, derivation 4, example 3 |
| table of materials | b (two grades with present data), j (SmCo in the yoked machine) |
| C/H yoke example | example 3, j |
| pole shaping, Rose ring | j (one sentence) |
| spherical harmonics | i (table by order), from Ch 22 |
| thermal drift, stabilization, shunt compensation, monitoring | h; monitoring to Ch 27 |
| Halbach k = 2 derivation, zero outside | d, derivation 1 |
| finite length, segments, aliased orders | e, derivations 2, 3 |
| stack, optimization, shim magnets, built-in gradient | f, j; shims Ch 27 |
| tolerance | i |
| resistive magnet, Fabry factor, prepolarization | j, exercise |
| SNR against B0 | j, numbers of Ch 32 |
| advantages of low field, build case, decision table | j |
| Python dipole laboratory | f, tools |
| FEMM Lua laboratory | dropped as code: the exact cube formula and the closed ring formulas check the program; FEM as method: Ch 22 |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| 22 kg magnet "in the class of the Swoop" | Swoop V2 magnet has 323 kg | 40.5 kg of cubes, about 75 kg with frame; Swoop 323 kg | facts/magnets-systems |
| Swoop as example of a Halbach magnet | maker says permanent magnet only | not called Halbach | facts/magnets-systems |
| field outside a Halbach ring is exactly zero | only for the infinite ideal cylinder | 0.5 mT at 0.64 m on the axis | program |
| useful Halbach field limited to 0.3 T by saturation | no such limit; mass and coercivity limit it | ln(ro/ri) with coercivity | derivation, Blümler 2023 |
| N segments give orders N-1, N+1 | for k = 2 the first unwanted field term is order N | (r/R)^N | derivation 2, test |
| temperature must be stable to 1 mK | from an assumed 0.1 ppm/h | 0.3 K between two frequency measurements | Ch 20 |
| demagnetization called relaxation (واهلش) | another phenomenon | مغناطش‌زدایی | glossary |
| inhomogeneous field of the block magnet is "low risk" | cubes pinch and break, field cannot be switched off | lesson g | maker's safety page, program |
| tolerances of cubes need only be small random errors | a common turn by the torque dominates | lesson i | Zanovello 2025, program |
| SNR with B^(7/4) at 50 mT for the head coil | depends on the coil | ratio 130 to 241 of Ch 32 | Ch 32 |
| resistive 36 kW example at a self-chosen field | another machine, not comparable | 1.2 kW copper of Ch 7 at the same 50 mT | Ch 7 |

| recoil 1.05 in every direction (round one of this rewrite) | NdFeB is softer across: 1.12 to 1.17 | 1.05 and 1.15, pockets turned back up to 0.63 degree | Bahrdt 2011, hand calculation, program |
| all rings repel; limit 110 C (round one) | rings at 154 and 176 mm attract; field inside a cube larger than at its centre | largest cut 614 N, limit 80 C | program |

## Proposals to the coordinator
- `outline/story.md`: bore of the bench machine 0.30 m; design 50 mT, 3126 cubes, 40.5 kg.
- Ch 20: the 1 m demand for the 0.5 mT line is met (0.66 m in the worst direction).
