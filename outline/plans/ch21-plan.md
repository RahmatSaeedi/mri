# Chapter 21: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: three offers of wire for the 3 T magnet (NbTi, Nb3Sn, REBCO tape); the tape
  carries ten times more current per area. **Which one is ordered, and what must change for the answer to change?**
- The facts that decide it: field, temperature and current form one surface (c); copper is there for the bad day (e); joints and the
  index n decide the closed circuit (g); currents per area compare only with equal copper and field direction (h).
- The answer on the last page: NbTi (load line 0.67, margin 1.8 K, joints below the drift limit, 1/5 and 1/47 of the price of the
  others on equal terms). It changes near 12 T at the wire, at 20 K, or when joints, lengths, quench detection and price of tape are solved.
- Published by name: `wire_filament_diameter`, `wire_twist_pitch`, `wire_index`, `wire_heat_to_sharing`, `wire_smallest_zone_energy`,
  `ramp_loss`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Cover the critical surface, NbTi/Nb3Sn/HTS conductors, and AC losses | b, c, f, h |
| Select conductors for a target magnet | i, examples |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-zero | What does a superconductor do and not do? | Zero resistance freezes the flux; expulsion is a second property | expulsion follows from zero resistance | cooling in a field, two rows | superconductor, critical temperature, perfect conductor, Meissner effect, persistent mode |
| b-vortex | How do defects help the current? | The current pushes vortices; pinned vortices mean no voltage | pure material carries most | vortices and force | type II, lower and upper critical field, vortex, flux quantum, pinning, Jc |
| c-surface | What is the critical current of a wire? | One surface; margin along the load line and in temperature | one number per wire | two cuts of the surface | critical surface, critical current |
| d-jump | Why not one solid core? | Released heat grows with the square of the thickness | both wires are equal | wire section; limit against field | filament, critical-state model, flux jump |
| e-copper | Is a slip of 10 um important? | Current moves to the copper; recovery needs cooling above heat | the slip is negligible | heat and cooling against temperature | stabilizer, cryostability, minimum quench energy |
| f-losses | How much heat while charging? | Hysteresis goes with diameter, coupling with pitch squared | zero | straight and twisted pair | hysteresis loss, coupling current, twist pitch |
| g-index | Can any superconductor hold the current for years? | n and the joints decide | below Ic the voltage is zero | E against I/Ic | index n, superconducting joint, driven mode |
| h-compare | Is "ten times" a fair comparison? | Equal field, temperature, direction and copper | the largest number wins | Je against field | engineering current density, HTS, coated conductor |
| i-choice | Which wire? | Start from the needs of the magnet | the best conductor is best | decision table | - |

The ways in, in order: a a failed alternative (copper); b a puzzle of the workshop; c a telephone call; d two drawings; e a doubt of
Zohreh; f a plan of Hadi; g a budget; h an objection; i a decision.

## Knowledge inventory (old chapter)

| Item | Kind | New home |
|---|---|---|
| zero resistance, persistent current, drift R/L | result | a, g |
| Meissner effect against perfect conductor | argument | a |
| type I and II, Bc1, Bc2, kappa, surface energy | concept | b (Bc1, Bc2, core size); kappa and surface energy left out, see below |
| flux quantum, density and spacing of vortices | calculation | b, exercise 3 |
| force on a vortex, flux flow | derivation | b |
| pinning force and its maximum | derivation | c, exercise 4 |
| index n, creep, drift from the wire | method | g, exercise 7 |
| critical surface, Bottura fit | data | c, tools |
| NbTi, Nb3Sn, MgB2, BSCCO, REBCO | data | h |
| strain of Nb3Sn, bending | data | h, exercise 10 |
| anisotropy, Jc of layer against Je | concept | h |
| adiabatic flux jump | derivation | d, derivations 1 |
| current sharing, Stekly | derivation | e |
| smallest propagating zone, MQE | derivation | e, derivations 2 |
| hysteresis, coupling, eddy losses, twist | derivation | f, derivations 3 and 4 |
| loss of a tape in a perpendicular field | concept | h (screening currents, in words) |
| load line and margin code | program | c, tools (`companion/ch21/wire.py`) |
| MIITs, hot spot | method | Ch 24 owns it; heat of the copper in i |
| hoop stress | method | Ch 22 owns it; its value used in i |
| selection workflow | method | i, example 3, exercise 13 |
| prices | data | i |
| news of HTS and MgB2 machines | data | h |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| 3 T magnet: 30 H, joints below 0.8 nohm | not the magnet of the book | 88 H, 2.5 nohm | Ch 20, Ch 22 |
| more than 95 % of magnets are NbTi; "few hundred dollars per kg"; relative cost column | no source | "almost all"; dollars per kA m at 6 T, 4.2 K, 2021 | Parizh 2017; Chislett-McDonald 2022 |
| Nb3Sn needed at 7 T, "beyond 3 T" | human magnets up to 11.7 T are NbTi | NbTi to about 12 T at 1.8 K | Boulant 2024 |
| MgB2 is the engine of helium-free MRI; MROpen has a few kg of helium | low-helium clinical magnets are NbTi; MROpen is cryogen-free | said so | facts file, FDA, Manso Jimeno 2022 |
| Nb3Sn strain parabola (0.8 % loss at 0.25 %) | far too weak | 13 % at 12 T | Godeke 2006 |
| hysteresis in one ramp with constant Jc | Jc changes tenfold during the ramp; factor for one ramp and for a full cycle confused | (2/3 pi) d times the integral of Jc | derived; Gomory 2014 |
| coupling loss lacked a factor 2 | power is 2 (dB/dt)^2 tau / mu0 | derived in derivations 4 | Gomory 2014 |
| copper at 3e-10 ohm m called RRR 100 without field | 1.55e-10 without field; 3.4e-10 in 5 T | both, each with its field | Ch 10; Bottura 2014 |
| MQE with Tc | field lowers Tc; sharing starts earlier | sharing temperature 6.04 K and Tc(5.1 T) = 7.1 K | computed |
| 95 % of Ic acceptable in persistent mode | at n = 40 the limit is about 70 % | calculation with the voltage budget | Parizh 2017 |
| margin 30 % without naming which | three quantities mixed | I/Ic 33 %, load line 67 %, 1.8 K | computed |
| old program: Bc2 = 10.5 T, C0 = 8.4e10 | no source | LHC fit; old result 732 A and 7.9 T against 744 A and 7.62 T | Bottura 2000 |
| HTS tape carries many times the current of NbTi | true only for a field parallel to the tape, higher field or temperature, or unequal copper | equal at 5 T, 4.2 K, perpendicular (tape published 2011, collection 2018); 303 against 330 A/mm2 with equal copper; newer tapes 1.4 to 2.9 times | MagLab 2018; Senatore 2025 |
| citations of clinical reviews for conductor data | did not say it | removed | - |

## Programs, and the second route that could disagree with them
`companion/ch21/wire.py`, fourteen tests. Second routes: chapter 22 (same fit), numerical flux entry, numerical mean of |x|, another
variable of integration for the ramp, the published bubble chamber (Stekly), the published fractions for n = 15, 30, 40.

## Symbols
T_c, B_c1, B_c2, J_c, J_e, I_c; Phi_0; d filament diameter; l_p twist pitch; rho copper, rho_t transverse; alpha Stekly number in e and
an exponent only in exercise 4 (said there); n index; p wetted perimeter in e, p_h and p_c power per volume in f.

## Not done, and why
- Cooper pairs, gap, kappa, surface energy: not needed for a task of the chapter; 2e is stated without proof.
- Penetration field of a round filament: only the fully penetrated state is used.
- Heat of the gradient system in the cold wire: Ch 24, Ch 29.
