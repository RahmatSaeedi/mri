# Chapter 34: plan

## The chapter in four lines
- Opening puzzle: on a ball of salt water of the size of a head at 3 T, 64 loops give 1.27 times the SNR of 32 loops at 2 cm depth and nothing at the centre. Hadi wants eight loops round an apple on the bench machine too; Maryam says two crossed windings are better.
  **How many channels are worth while for a head-sized object at 3 T, and why do two channels beat eight on the bench machine?** ("Worth while" is defined: doubling the number gives at least 20 % at 2 cm depth.)
- The facts that decide it: noise of the body is shared and is not made larger by cutting a loop into small ones; noise of the wire is.
- The answer (i-count, j-bench): 3 T: 64 (32 to 64: +27 %, 64 to 128: +12 %, centre 0 %); bench: loops that see a point alike are no better than the same loops in series; second winding at right angles 1.41, eight loops 1.18 to 1.36, half the wire resistance 1.38.
- Robustness: with the model resistance instead of twice that, 32 % and 16 %: same answer. At 1 cm depth 128 are still 25 % better: said on the page.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-tiles | Do small loops lose the deep point? | sum of four small = one large; inner currents cancel | small loops are worse in depth | tiles |
| b-combine | Which weight for each channel? | weight proportional to its own sensitivity | add all, or drop the weak one | table |
| c-shared | Why is the noise of two uncoupled loops alike? | same tissue currents: 4kT R12; measure, whiten | circuit fault | two loops over water |
| d-rss | What does the simple method cost? | near optimum only for strong signal and independent noise; bias | background is just grey | curve |
| e-overlap | Why does moving loops together remove coupling? | two fluxes of opposite sign | farther is always better | M and rho against distance |
| f-block | How to stop the current without losing the signal? | 1 + Z0/R_in; signal and noise fall together | mismatch loses signal | circuit, curves |
| g-chain | Where does the preamplifier belong? | loss in front counts fully; noise match is not power match | cabinet | two chains |
| h-protect | What happens to the loop during transmit? | amperes, watts; active and passive trap, cable trap | receive coil is passive, so harmless | circuit |
| i-count | How many at 3 T? | ultimate SNR reached at the centre, not at the edge; wire noise ends it | more is always better | share of ultimate |
| j-bench | Why one or two on the bench? | N channels = N turns in series if the wire makes the noise | eight better than two | two plots |
| k-range (suppl.) | Why not 50 dB? | gain only until later stages vanish; GaAs in the field | more gain is better | levels |
| l-accept (suppl.) | What is measured on delivery? | each test shows one thing; products of 2026 | – | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| scaling of small loops, diminishing returns | a, i |
| optimum combination and derivation; RSS | b, c, d; derivation 1 |
| Z matrix, resonance splitting | chapter 32; e |
| S21 of coupled loops | l; derivation 5 |
| noise covariance, fluctuation-dissipation, correlation example | c; derivation 2 |
| overlap | e |
| shared capacitor | exercise 5 |
| comparison of the three decoupling methods | e (what overlap does not do), f |
| preamplifier decoupling derivation | f; derivation 3 |
| PIN trap, switching, crossed diodes | h; exercise 6; switching time to chapter 35 |
| noise parameters, noise circles, mismatch | g (table of the source); circles dropped |
| source degeneration, Rollett factor | k (stability in words); circuit design of a transistor stage dropped: no lesson uses it |
| Friis, position of the preamplifier | g; example 3; derivation 4 |
| Q ratio, SNR efficiency | chapter 32; i, l |
| ultimate SNR | i |
| cable traps, bazooka, bias tee | h (trap); bias tee dropped |
| heat, build workflow, acceptance | l |
| g-factor | outlook in i; chapter 18 |
| reconstruction by learning | chapter 46 |
| high-impedance, flexible, digital coils | l |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| best radius equals the depth | only with coil noise; with body noise and the loop on the surface d/sqrt 5 | not repeated; chapter 32 cited | chapter 32 |
| preamplifier decoupling of 64 dB from 1.5 ohm | X = 50 ohm with R = 1 ohm offers 2500 ohm, not 50, to the preamplifier | X = sqrt(R Z0); factor 1 + Z0/R_in: 30.7 dB, 24.7 dB against a 50 ohm load; reported 18 and about 30 dB | derivation 3; keil2013head64, gruber2023array128 |
| arrays reach 90 % of the ultimate SNR at the surface, 60 to 70 % at the centre | reversed | centre near the limit, edge far from it | keil2013parallel; own calculation |
| overlap removes the noise correlation / makes channels independent | only the inductive part | 0.28 remains at the critical distance | c-shared; keil2013parallel |
| noise of the preamplifier added to the loop resistance only | it scales with the total source resistance | noise factor on R_c + R_b | derivation; chapter 6 |
| all noise circles pass through the best admittance | they enclose it | dropped | – |
| critical distance proven by the intermediate value theorem to be unique | no such proof | calculated; 0.76 in air, 0.73 beside the tank | program |
| 128 channels are the research standard | not supported | 3 T products of 32, 48 and 64 channels opened | fda2026airhna, fda2017head48, siemens2026head64 |
| ATF transistor for new designs | obsolete family | no part number | facts/hardware-software.md |
| impedance of the trap compared with the reactance of the loop | the current is set by the resistance | compared with R: 40 dB | h-protect |

## Symbols
b sensitivity of a channel; Psi noise covariance; R12 shared resistance; x = w|M|/R; X = sqrt(R Z0); r resistance of the trap; F, G noise factor, power gain.

## Programs
companion/ch34/sphere.py (loops on a ball, ultimate SNR), array.py (everything else); 13 tests by other routes.

## Not done
No transistor-level design of the preamplifier; no calculation of the g-factor; coupling between the loops of the ball is taken as removed.
