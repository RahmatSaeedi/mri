# Chapter 51: plan

## The chapter in four lines
- Opening puzzle: two sets of 25 holders, 22.00 mm on the drawing, both with r.m.s. deviation 0.10 mm and all inside +-0.25 mm. In A the errors scatter and the stack is 549.99 mm long; in B every holder is about 0.1 mm too thick and the stack is 2.47 mm too long. ONE quantity: peak-to-peak deviation of B0 on the 20 cm sphere, all else perfect.
- The fact that decides it: the field error is the sum of (signed sensitivity x error); left and right holders have opposite signs (i-answer), while for the length all signs are + (c-chain).
- Answer: B, 570 ppm against 1690 ppm (design 280). B needs one number (first layer 0.20 instead of 0.30 mm) or a longer frame. With all other errors of chapter 26 the gain is only 12 % (2950 against 3320). Counter-pattern: 12 thicker on one side, 12 thinner on the other: 5160 ppm.
- Published: bench_holder_thickness, bench_holder_scatter_ppm, bench_holder_common_ppm, bench_holder_half_ppm.

Contradiction to the coordinator's candidate (b), with reason: "an error with a pattern is worse" is not true in general. Same r.m.s. 0.10 mm: all alike 375, scatter 1680, half and half 5160 ppm. The rule that holds: compare the signs of the errors with the signs of the sensitivities.

Clues that exclude the rivals: same r.m.s., both inside the limits, same plastic, cubes and radii, all else perfect; total length speaks against B.

## Items of the book plan
| Item | Lesson |
|---|---|
| b1 tolerancing, GD&T, surface finish | a, b, c, d, e, h, j, l |
| b2 3D printing for formers and fixtures | f, g, i |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-cube | What does 0.1 mm do? | mm has no price without a sensitivity | 0.1 mm is 0.1 mm | bars, same 0.1 mm | tolerance, nominal size |
| b-budget | Which dimension deserves money? | halve one error and look | the tightest pocket | bars | – |
| c-chain | How long is the stack? | common part with n, random part with root n | plus and minus cancel | 8 cases | stack-up, worst case |
| d-drawing | What must the drawing say? | from where, in which zone, how flat | plus-minus says all | square and circle, chain and face | datum, position tolerance, flatness, independency |
| e-fit | How large is the pocket? | the pocket admits, the walls place | tight is good | limits of cube and pocket | fit |
| f-machine | Why does the cube not sit in the corner? | a round tool leaves a round corner | sharp corner of the file | corner | milling, turning |
| g-print | Why is the part not the file? | factor and offset, two sizes | one scale | two lines | FDM, layer height, warping |
| h-measure | May we believe the caliper? | error of the instrument against the tolerance | last digit is true | wrong decisions | caliper, micrometer |
| i-answer | Which set? | signs of errors against signs of sensitivities | errors cancel; patterns are bad | places and field | – |
| j-rough (suppl.) | Which surface must be smooth? | roughness against a length of the task | smooth is better | table | roughness |
| k-clinical (suppl.) | Is it so at 3 T? | same sum, other signs | – | table | – |
| l-batch (suppl.) | How is a batch accepted? | spread and centre apart; go gauge | – | table | Cpk, go gauge, MMC |

Ways in: comparison, decision, counting, a drawing that is obeyed and fails, two boxes from a maker, a cube that does not go in, a measurement, a reading, the answer.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| accuracy and precision, bias and spread | c, h (mean square in chapter 6) |
| cost grows with tightness (power law without source) | b, as a statement in words |
| table of process tolerances without source | g and f with opened source (IT grades of Gebre) |
| square and round zone, 57 % | d |
| independence principle, rule 1 | d |
| datum, 3-2-1 | d |
| feature control frame, 14 symbols | d (three used ones; 12 in the edition of 2018) |
| profile | not taught; named in d |
| MMC bonus, virtual condition, go gauge | l |
| worst case, r.s.s., 0.27 %, root n | c, l |
| correlation | c, i (common part) |
| five-link chain of the gradient axis | exercise 3 |
| lever of two bearings | exercise 4 |
| aluminium plate 400 mm | h (300 mm ring), exercise 6 |
| Cp, Cpk, table | l |
| Ra, Rq, standards | j |
| Hammerstad | j |
| O-ring surface | j |
| rules for corners, depth, thin tools | f |
| embedded iron, chips, cold-worked steel | f, link to chapter 50 |
| slots against eddy currents | chapter 50 |
| AM technologies table | g (one technology, others named) |
| moisture, anisotropy, orientation | g |
| shrink compensation | g |
| cusp, stair step | exercise 5 (layers) |
| wire groove former | example 2 |
| fixtures | f, i |
| inspection plan, magnetic test, 10:1 | h, l; magnet test in chapter 50 |
| news section | dropped, no source |

## Corrected
| Old statement | What is wrong | New | Source |
|---|---|---|---|
| 14 symbols of Y14.5-2018 | concentricity and symmetry were removed in 2018 | 12, named by need | salsbury2019y145 |
| Y14.5-2018 current | missing: reaffirmed 2024, stabilized | said in data section | asme2018y145 |
| ISO 4287 for Ra | replaced December 2021 | ISO 21920-2:2021 | iso21920_2_2021 |
| ISO 5459 of 2011 | replaced October 2024 | ISO 5459:2024 | iso5459_2024 |
| r.s.s. is the realistic value | only without a common part | separate the two | c, test |
| one shrink factor for prints | holes and outside differ in sign | k and c from two sizes | gebre2026fdm, printer() |
| 10:1 rule as a law | rule of thumb from military standards, often 4:1 | table of wrong decisions | schuetz2010gages, phillips1993cmm |
| FDM +-0.2 mm | no source | mean -0.02 to -0.03, sigma 0.04 to 0.05 mm for one printer and PLA steps to 36 mm | gebre2026fdm |

## Programs, and the second route
holders.py (field), shop.py (workshop arithmetic); test_shop.py: counting for the chain, cubes really moved for the ring response, simulation for the measuring table, closed ring formula.

## Symbols
$t$ limit (half tolerance), $\sigma$ standard deviation, $m$ common part, $n$ number, $s_i$ sensitivity, $e_i$ error, $k$ factor and $c$ offset of the printer, $r$ cutter radius, $\delta$ skin depth.

## Not done, and why
No part was printed or measured: the magnet is not built. ISO texts are sold; only catalogue pages were read. iso.org refused automated reading and was not used.
