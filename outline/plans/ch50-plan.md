# Chapter 50: plan

## The chapter in four lines
- Opening puzzle: four "non-magnetic" 304 screws stick to a magnet. From which material must the four screws be made so that together they change the field in the 20 cm sphere by less than 20 ppm and still hold after a year, and how do we know that the delivered screw is that material?
- Facts that decide it: cold-formed head 1.8 and thread 1.2 (measured) give 863 ppm, the data sheet 9; plastics creep; titanium 0.4 ppm at 18 of 275 MPa.
- Answer (j-choice): titanium grade 2 with a nut of another, tested material; magnet on a balance, sum of two readings at most 25 mg at 20 mm; density; certificate.
- Published: bench_steel_screws_ppm, bench_titanium_screws_ppm, bench_screw_share, bench_screw_susceptibility_limit, bench_screw_clamp_force.

Clues that exclude the rivals: washing changes nothing (loose iron), analysis is right (wrong alloy), head stronger than thread and annealing removes the pull (martensite).

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-field | How can 0.4 cm3 spoil the sphere? | chi V / r^3, sign change | 1e-3 is nothing | lines of equal change |
| b-steel | Why does 304 stick? | cold work makes martensite | stainless is non-magnetic | three stages of a screw |
| c-balance | How is the piece tested? | magnet on a balance, 1/z^7 | hand magnet is enough | balance |
| d-stiff | Which column of the table? | index from the task | strength decides | cross-sections |
| e-conduct | When is conduction wanted? | skin depth and time, shape separates | carbon conducts badly | plate and strips |
| f-loss | Is an insulator free of loss? | tan for a capacitor, eps tan for a former | plastic takes no power | bars |
| g-cold | What changes at 4 K? | three separate questions | room-temperature table | contraction |
| h-creep | What does time do? | creep is not on the sheet | sheet modulus | creep curve |
| i-touch | Body, fire, dust, law? | finished device in its use | "biocompatible" material | table |
| j-choice | Answer | five steps and a test | brass | field against susceptibility |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| definition of chi, dia/para/ferro, sphere, N table, air bubble | chapter 8 |
| susceptibility budget, screw | a, b |
| cold work | b |
| susceptibility matching, mixing law | dropped; idea stays in chapter 8 |
| conductors table, skin depth, R_s, proximity | chapter 8 and 32; silver in e |
| gradient losses, eddy time | chapter 29; plate and strips in e |
| dielectric table, ESR, C0G and X7R, nickel terminations | f; capacitors in chapter 33 |
| breakdown strength, high-voltage insulation | chapter 33 |
| structural table, former must not conduct | d, e |
| strap, contraction, ring stress, brittleness | g; numbers in chapters 10 and 25 |
| ISO 10993, ASTM classes | i; classes in chapters 37 and 63 |
| Ashby indices M1 to M4 | d, g, example 2, derivation 2 |
| Pareto front, value function, ranking code | five steps in j; code replaced |
| state of the art of 2026 | dropped where no source; law of 2026 in i |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| 316L 3 to 9e-3 as the property of a part | holds for annealed metal only | 304 fasteners up to 1.8 relative permeability | weber1998stainless |
| brass is diamagnetic, about -10 ppm | commercial yellow brass measured at 0.2 | every lot is tested | sunderland2009machining |
| RRR defined with 300 K | book uses 273 K | left to chapter 10 | |
| G10 and steel integrals 153 and 3060 W/m | other values in chapter 10 | 156.6 and 2924, not repeated | ch10 |
| dielectric loss with and without the factor 1/2 | peak and rms mixed | amplitude, factor 1/2 | derivation |
| list of tests "usually enough" for ISO 10993 | outdated by the edition of 2025 | finished device in its contact | see references |
| creep, beryllium, lead, epoxy, RoHS missing | | h, i | |

## Provisional numbers of other chapters
- Chapter 28: bench_top_bottom_difference 1.82 K and bench_top_bottom_difference_aluminium 0.44 K (lesson e). Tested by name.
- Chapters 30 and 37: none used.

## Programs, and the second route
pieces.py: two dipoles with shape factors against about 900 cubes that magnetize one another (field and force). choice.py: beam and loss by hand, plate constant from a matrix of strips.

## Not done, and why
Machining tolerances and printing (51), joints of the shielded room (54), magnet grades (26).
