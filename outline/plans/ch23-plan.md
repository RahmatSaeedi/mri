# Chapter 23: plan

## The chapter in four lines
- Opening puzzle and its ONE question: Zohreh has two reports on the paper magnet of chapter 22. One end coil sits 0.5 mm
  too far along the axis. A piece of wire is not held and can jump 40 um. **Which one can keep the magnet from 500 A in the FIRST charge?** (Round two: loose pieces of 10 cm.)
- Deciding facts: 0.5 mm costs 403 ppm, 85 after the first order is removed (a); 40 um at 500 A gives 102 mJ/m, the wire
  needs 20 to end its margin (b; the minimum quench energy, 0.6 mJ, is another number); whether it happens depends on tension, former, resin (c-e); whether it happens AGAIN decides (j).
- Answer on the last page: the slip. A fixed error is measured and corrected; a sudden motion under current quenches. With
  a few loose places the magnet still reaches 500 A on the third charge; with loose windings it does not. With a quarter of the
  heat, or short pieces, the first charge may succeed. Report 1 breaks the limit of 0.2 mm and is corrected all the same.
- Published by name: `clinical_joint_count` (13), `clinical_joint_count_upper` (31), `loose_wire_length`, `loose_wire_slip`,
  `first_quench_current`, `second_quench_current`, `switch_voltage_without_path`, `helium_per_charge`, `helium_per_training`, `clinical_winding_tension`, `clinical_end_coil_shift(_ppm)`,
  `switch_open_resistance`, `clinical_charge_voltage`, `clinical_warm_resistance`.

## Items of the book plan
| Item | Lesson |
|---|---|
| Coil winding, formers, joints, switch, training | c, d, e, f, g, j |
| Tolerances and acceptance | a, c, h, i |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-position | What does 0.5 mm cost? | hundreds of ppm, mostly first order, fixed in time: correctable | it ruins the magnet | bars before and after correction | - |
| b-slip | What does 40 um under current do? | work of the force becomes heat; the wire has no reserve near 500 A | too small to matter | slip limit against current | - |
| c-winding | How do 4560 turns get into their places? | systematic errors add, random ones average; pockets, transitions, pieces | 10 um on a wire is nothing | section of the pocket | layer transition |
| d-tension | Why wind under tension? | tension is a reserve of grip; cooling and current spend it | tighter is always better | layers; grip and losses | winding tension, overwrap band |
| e-resin | Glue everything? | resin stops motion but shrinks more than metal; cracks release heat | more resin is stronger | impregnation; pocket with a crack | wet winding, vacuum impregnation, epoxy resin, react-and-wind, wind-and-react |
| f-joint | How to join and how to measure 1e-13 ohm? | filament to filament; decay of a small loop | a good voltmeter | four stages; decay curves | superconducting solder, decay measurement |
| g-switch | How to put current into a closed ring? | a wire that can be made resistive; leakage V/R | mechanical switch | two circuits | persistent-current switch |
| h-tests | Which test finds one shorted turn? | direct current cannot; a fast pulse can | resistance | inductance against frequency | impulse test, voltage tap, hold point |
| i-assembly | Which force acts on a displaced shield? | it pushes further along the axis; map with 0.5 A | it returns | displaced shield | - |
| j-training | Does the magnet reach 500 A? | loose places slip once; the current climbs | a quenched magnet is broken | charges | magnet training |

Ways in: a report, b estimate by hand, c counting, d a decision, e a real failure, f a doubt about the voltmeter, g a riddle,
h a workshop dispute, i a guess, j the day of the first charge.

## Knowledge inventory of the old chapter
| Old section | New home |
|---|---|
| overview of the production line | map; table of stages in h |
| wire requirements, RRR | c, h (273 K) |
| sensitivity, harmonics, random errors | a, c |
| tension control, graded tension | d |
| winding patterns (layer, pancake, grooves) | c |
| settling, voids, impregnation | e |
| role of the former, contraction, interference stress | d, key derivations |
| zero-stress temperature | d (limits), scope |
| Lorentz forces, bands, stress of the structure | d, i |
| tolerance table, control of the former | a, c, h |
| joints: need, budget, physics, making, decay | c, f |
| switch: principle, R, heater, time constant, dry magnets | g |
| training: physics, zone, energy, strategy | b, e, j |
| code: drift budget; code: friction energy | b, c and the companion program |
| dry magnets, heat budget | chapter 25; one sentence in g |
| joints of high-temperature conductors | f (limit of knowledge) |
| acceptance plan | h, i |
| exercises | rewritten with the numbers of chapter 22 |

## Corrected
| Old statement | What is wrong | New | Source |
|---|---|---|---|
| L = 30 H, 3.8 MJ, 1 nOhm for all joints | not the magnet of the book | 88 H, 11.1 MJ, 2.5 nOhm | ch. 20, 22 |
| RRR at 293 K | the book and the standards use 273 K; 8 % | 273 K | ch. 10 |
| axial force 230 t | value of another design | 398 t | ch. 22 |
| switch: 500 A in 300 s, 2.5 kW | 147 V on 88 H; no such charge | 10 V, 1.2 h, 5 W at 20 ohm | US 5394130; computed |
| glass-epoxy band shrinks 0.7 % round the coil | that is the value across the layers; along the fibres 0.25 % | such a band does not tighten on cooling | NIST; ch. 10 |
| drift of tens of ppm a month is corrected by the shim | a uniform change is followed by the frequency | removed; ch. 20 | ch. 20 |
| aluminium or steel former, whichever is cheaper | aluminium shrinks 0.12 % more than the winding | winding separates at 60 MPa | computed |
| minimum quench energy larger in dry NbTi magnets | smaller: no helium takes the heat | removed; ch. 24 | facts file |
| joint limits 50 and 100 pOhm, tolerance table | no source | 0.08 nOhm from the budget; below 0.01 in industry | cosmus2011advances, parizh2017conductors |
| axial shift gives order 2, tilt gives order 1 | an axial shift of ONE coil gives mostly order 1 | table of orders | computed |

## Programs and second route
`build.py`, `place.py`, `coil.py`. Second routes: table of chapter 22; equilibrium of layers; lateral force by direct
integration against Laplace; Brooks coil; hand calculations.

## Symbols
$\sigma_w$ tension stress; $\varepsilon$ strain; $\delta$ slip; $s$ stiffness ratio of former and one layer; $R_\text{off}$.

## Not done
Finite-element stress of the winding; radial softness; creep; fatigue; friction measured on this wire.
