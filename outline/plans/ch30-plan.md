# Chapter 30: plan

## The chapter in four lines
- Opening puzzle: two head EPI trains on the x axis, same peak, same slew, same 64 lines; the one with the LONGER echo spacing (0.60 against 0.52 ms) is louder in the model. All forces on the coil sum to zero and every bolt is tight. How many dB louder, why, and does a stiffer tube cure it?
- Deciding facts: zero sum still bends the tube (a); the bending has its own frequencies (g); same force, other distance from the resonance (h).
- Answer: about 9 dB(A) (model: 15 GPa, damping 0.02), because 833 Hz lies beside a bending mode at 822 Hz and 962 Hz does not. One third more stiffness turns the order round: then 0.52 ms is 13 dB louder. The group measures the response before it chooses the echo spacing.
- Published by name: `companion/ch30/expected/handover.json`.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-balance | what moves, if all forces cancel? | the middle goes one way, the ends the other | balanced means still | push along the tube | - |
| b-gap | does 1 mm of insulation hold 2.1 kV? | a void in the insulation discharges first; more gap, thinner copper | thick copper is always better | layers before and after; void | partial discharge |
| c-path | where is the hottest point? | heat has to cross the resin; the innermost coil is worst | water next to the coil keeps it cool | layers with temperature | hot spot |
| d-water | how much water? | flow from power, pressure from the pipe | faster water cools the copper better | - (table) | flow rate |
| e-cold | how long may full gradient last? | copper stores the heat for seconds | the water saves it | - (hand calculation) | glass transition |
| f-making | how is it built and what does each test find? | every test finds a different fault; order matters | a coil with the right resistance is good | - (table) | - |
| g-shapes | how does a tube ring? | shape and frequency of bending; sqrt(E/rho) | heavy = slow only | shapes | mode, bending mode |
| h-two | why is the slower train louder? | same force, other distance from the resonance | fewer reversals = quieter | two response curves | - |
| i-sound | how loud is that? | speed of the wall sets the pressure; dB(A); what the estimate is worth | dB values add | - (table, chain) | sound pressure level, A-weighting |
| j-quiet | what makes it quieter? | each measure works at one place of the chain; answer | stiffer = quieter | - (table) | - |
| k-bench (suppl.) | the same for the bench coil | small force, heat in the magnet is the limit | - | - | - |

Ways in, in order: hand on the tube; a number that fails; a cut through the layers; a hand calculation; a clock; a workshop order; a struck glass; the opening puzzle; a measured table; decision; project.

## Knowledge inventory (old chapter)

| Item | Kind | New home |
|---|---|---|
| discretization of psi, turns scaling, energy invariance | method | duplicate of 29 (e, h, d) |
| layer stack, strip against wire against hollow tube | data | b, c, f |
| current density 3 to 6 A/mm2 as a rule | limit | replaced by temperature (c, e): a density alone decides nothing |
| R(T), thermal runaway | derivation | e, derivations |
| joints and leads | practice | f |
| m c dT, wall film | derivation | d |
| Dittus-Boelter example | method | d (table), derivations |
| three cooling arrangements, resin as bottleneck | method | c |
| transient model, time constant, duty | derivation | e |
| skin loss R ~ sqrt(f/f0) | result | c, corrected (foil, both faces or one) |
| Lorentz force, zero axial force, hoop stress, cycles, torque imbalance | derivation | a; torque and hoop stress: 29; exercise |
| noise chain, one oscillator, Q | method | g, h; oscillator itself: 5 |
| sound pressure, radiated power, 6 dB for 2 x B0 | derivation | i |
| source, path, receiver; transmissibility | method | j; formula of the platform: 5 |
| vacuum impregnation, resin table, cure stress | data | 23; here only what differs (f) |
| acceptance table | practice | f |
| Python laboratory | program | tools |
| head coils, additive manufacture, low field, open source | state 2026 | j, k; 29-k |
| 34 exercises | - | 10 new ones |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| transverse coils make the bore oval | a push ~ cos(phi) drives only the bending pattern of a round tube (one wave round it) | a, g | own derivation, mechefske2004vibration |
| resistance grows as sqrt(f/f0) from direct current | wrong form for a strip about as thick as two skin depths | foil limits 1.07 and 1.76 at 4 mm | derivation |
| vacuum enclosure gives "tens of dB" | no source | about 20 dB(A), together with two other changes | edelstein2002quiet |
| free-field radiation gives the level in the bore | sound in a tube, near field, no such accuracy | factor of three both ways; compared with measurements | hutter2018quiet, price2001acoustic |
| 5 to 15 kW and 3 to 8 kW without case | no case | own load, 24 kW with all assumptions listed | companion |

## Programs, and the second route
`companion/ch30/tube.py` (Ritz, Love shell) against: (1) the closed solution for ends held round (cubic of Love), (2) slender beam limit, (3) printed frequencies of a test tube (wang2005cylinder): all of ours 5.5 to 7 % below their formula, by nearly the same factor, unexplained; within 8 % of their measurements for one half wave. `companion/ch30/making.py` against hand calculations in the tests.

## Symbols
$q$ heat flux; $k$ thermal conductivity (not stiffness); $d$ gap; $E$ Young's modulus, written $E$ only in g and h (electric field in words); $\rho$ density, $\rho_{\mathrm{Cu}}$ resistivity; $\zeta$ damping ratio; $v$ speed; $p$ pressure; $L_p$ level.

## Coordinator's points, decided
- Gaps of 29 cannot be kept: 2 mm each, copper 4 and 3.5 mm, middle radii unchanged. Round two: order x, y, z kept, two rows of pipes, resin must reach 1.3 W/m/K (see rulings). Crossings of the leads stay open.
- Mine of the field shift: water and iron temperature, coil off centre. Compensation: 31. Image: 45.
- Shim trays of 27: 6 mm of iron does not fit into the free ring together with two pipe layers; reported.

## Not done, and why
No sound field in the bore (needs the liner, the RF coil and the patient); no measurement of our own; no fatigue life of the joints (no source opened).
