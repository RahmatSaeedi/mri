# Chapter 10: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the cold mass of the clinical magnet (4.7 t, room temperature) must
  reach 4.2 K. Zohreh divides heat by latent heat and gets 221,000 litres. **How many litres of liquid helium does it take?**
- The facts that decide it: heat capacity collapses (c-capacity), the cold gas takes 73 times the latent heat (d-helium),
  the first 216 K can be done with something cheaper (e-second-law), the leak is small beside it (f, g). Joined in h-cooldown.
- The answer on the last page: about 1400 L after pre-cooling with nitrogen, if half of the heat capacity of the gas is
  used (lower limit 510 L, all gas leaves at 77 K; upper limit 10,200 L, evaporation only; 740 L is only the case of metal at one temperature with share 1); order 3600 L with the fill of 1500 L and 80 % transfer. Without pre-cooling 7500 L.
- Published by name: `cold_mass_heat_293_to_4K`, `cold_mass_heat_below_77K`, `cooldown_helium_from_77K_half_gas`,
  `cryostat_load_4K`, `cryostat_load_shield`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Cover thermodynamics, Boltzmann statistics, and heat transfer. | a, b, e, f, g, i |
| Lay groundwork for superconductivity and cryogenics. | c, d, f, g, h, k |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-first-law | Where does the heat of the metal go? | Energy is balanced over a boundary; at constant pressure heat is the change of enthalpy. | a body "contains" heat | boundary with liquid in, gas out | internal energy, enthalpy, specific heat |
| b-boltzmann | How probable is it that a particle has an energy E? | Probability falls by e for each k_BT. | proportional to 1/E, or zero above k_BT | levels at three temperatures | Boltzmann factor |
| c-capacity | How much heat is in the metal? | Vibrations whose hf exceeds k_BT take no heat, so c falls as T^3. | c is a constant of the metal | c(T); heat against T | Debye temperature |
| d-helium | How much heat does one litre take? | The cold gas takes up to 73 times the latent heat. | latent heat is all | heat per kg against exit temperature; two ways of filling | latent heat |
| e-second-law | Why is a joule at 4 K dearer than at 77 K? | Entropy must be carried away at room temperature: work (T0-T)/T. | a better cooler needs no work | least work against T | entropy, coefficient of performance |
| f-conduction | What flows through the supports? | Heat flow is A/L times the integral of k. | k at room temperature times 289 K | k(T) of five materials | conductivity integral, RRR, contraction |
| g-radiation | What crosses the vacuum? | T^4: a shield at 50 K cuts radiation by 1000. | vacuum insulates completely | nested shells with watts | emissivity, shield, MLI |
| h-cooldown | How many litres? | Cheap cold for the upper range, slow helium for the lower. | the leak decides | litres against share of gas heat used | none |
| i-statistics (suppl.) | Where does the Boltzmann factor come from? | It counts the states of the bath. | a law of its own | two-level peak | microstate, partition function, regenerator |
| j-noise (suppl.) | Why does a resistor make noise? | Equipartition on a capacitor. | noise is a fault of the part | resistor and capacitor | equipartition, noise temperature |
| k-below (suppl.) | What is there below 4.2 K? | Two kinds of particles; superfluid helium; magnetic cooling in five lines. | nothing new | no figure | superfluid, magnetic cooling |

Ways in: a a calculation that looks right; b a rule of the workshop; c a table opened at the wrong page; d what leaves the
vent; e a price; f a drawing of a support; g a thermos flask; h the order form; i a toss of coins; j a silent input; k a warning on a pump.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| four laws, state and path quantities, enthalpy | concept | a, e; third law in k |
| Legendre potentials, Maxwell relations | derivation | k and key derivations (only F and the magnetic relation, which are used) |
| Carnot COP from entropy balance | derivation | e |
| Boltzmann entropy, canonical distribution, Lagrange proof | derivation | b (short argument), i and key derivation 1 (bath) |
| partition function | derivation | derivation of the oscillator; fluctuation cut in round two (length) |
| two-level spin, polarization, Curie law, 1.5 T example, saturation trap | derivation | duplicate of Ch 11 |
| Schottky heat capacity, peak | derivation | cut in round two (length); regenerator in two sentences in e |
| equipartition, 3R | theorem | c, j |
| black body, Stefan-Boltzmann | result | g |
| Fermi-Dirac, Bose-Einstein | concept | k, c (electron term) |
| Johnson noise, Nyquist line | derivation | j by a capacitor; the line argument is not repeated |
| noise in MRI, body against coil | result | j, studio; scaling with field in Ch 32 |
| noise temperature (noise figure cut, it is in Ch 6 and 36), budget | method | j, studio; chain in Ch 36 |
| Fourier law, integral of k, G10 support | method, example | f |
| convection, residual gas | concept | g |
| radiation, shields 1/(N+1), MLI | derivation | g, exercise |
| heat budget of a cryostat; current leads 1 mW/A | example | g, exercise |
| Einstein, Debye, electron term | derivation | c, key derivation 2 |
| 1 mJ disturbance; energy of cooling a magnet | example | c, h |
| helium, lambda point, boil-off, ride-through | data, example | d, k, example 1 |
| GM and pulse tube, regenerator | concept | e, i; machines in Ch 25 |
| news 2023-2026, low-helium magnets | news | Ch 25, 76, 77 |
| ADR | concept | k |
| code: Johnson noise (455 nV at 300 K), heat loads (41.3 W, 8.7 mW) | code | run again, same output; companion/ch10/cold.py |
| 34 exercises | exercises | 11 exercises, the rest are self-tests, belong to Ch 11, or were duplicates |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| Integral of k for G10, 4 to 40 K: 18 W/m | 2.5 times too large | 7.1 W/m (4.2 to 40 K), 10.0 to 50 K | nist2010cryomaterials |
| Steel, 4 to 40 K: 30 W/m | nearly 3 times too small | 88 W/m | same |
| 1 mJ in 1 g of copper raises 4.2 K by about 11 K | c grows on the way | to 8.1 K, that is by 3.9 K | integral; furukawa1968copper gives the same |
| Expansion 1:700 | no temperature | 749 at 20 °C, 101.325 kPa | nist2026helium |
| Magnet of 30 H and 3.75 MJ | another magnet than the book's | 11.06 MJ by name | Ch 22 |
| Energy compared with an explosion of 1 kg | says nothing about the magnet | heat needed for the cold mass | |
| Low-helium magnets use HTS (ReBCO) | the products use NbTi | removed; Ch 25 | facts/magnets-systems |
| Radiating surfaces of 2 to 3 m² | a clinical cryostat has about 20 m² | 21 and 19 m² | geometry of Ch 22 |
| 4 K load 8.7 mW and 460 days | follows from the small surfaces | 0.5 W by calculation; measured blankets are worse | parma2015cryostat |
| Real coolers need "hundreds of times" the Carnot work; elsewhere "a few per cent" | contradiction | about 4 % of Carnot, both stages counted: 25 times | shi2026rdk415, shi2026fa50 |
| Cooling the coil divides noise by 9 | resistance falls also, and the cold coil stands farther | studio | |
| Cooling with latent heat only | ignores the gas | both limits | nist2026helium |
| "tens of billions of dollars", heliumfree2024review, hyperfine_swoop, connectome | not opened, not needed | removed | |

## Programs, and the second route that could disagree with them
`companion/ch10/cold.py`, `test_cold.py` (12 tests). Second routes: copper from NSRDS-NBS 18 (1968) against the NIST fits;
cooling by small portions of helium against the integral; oscillator by direct sum; floating shields by relaxation;
Wiedemann-Franz from two independent fits; sample resistance by numerical integration.
Shared and not tested: conductor taken as copper, the other half as steel; uniform temperature.

## Symbols
Q heat (J), dot Q heat flow (W), W work, U, H, h (J/kg), L_v latent heat (L is length), c, M mass of metal, m mass of
helium, eta share of the gas heat, epsilon emissivity, k conductivity, k_B Boltzmann, S entropy, Omega number of
microstates, Theta_D, T_0 room temperature. The electron coefficient is written gamma_e (gamma is the gyromagnetic ratio).

## Not done, and why
- The Nyquist line argument: the capacitor gives the same law with less.
- Critical temperature, margin: Ch 21, 22, 24. Cooler machines and vessel: Ch 25. Safety of helium: Ch 65.
