# Chapter 27: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: Zohreh wants to place small magnets round the bench magnet by
  Maryam's map. **How far does the 3300 ppm (peak to peak, 20 cm sphere) really come down, and does it reach 1600?**
- The facts that decide it: the noise and drift of the map (lessons c, e) and the reach of outside trays in high orders (e).
- The answer on the last page of the main route: about 660 ppm (490 to 900) in simulation; safe up to a start of about
  7000 ppm; published magnets are worse than their predictions.
- Published by name: `bench_shimmed_homogeneity_20cm` (+ `_p5`, `_p95`), `bench_shimmed_example_20cm`,
  `bench_shim_warm_top_20cm`, `bench_map_points`, `bench_map_noise`, `bench_shim_tray_radius`, `bench_shim_mass`,
  `bench_example_gradient_x/y/z`, `bench_drift_rate`, `bench_frequency_update_interval`, `clinical_shim_z2_strength`,
  `clinical_iron_temperature`; map `companion/ch27/field_map_shimmed.csv`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Design passive (steel) and active shim coils; map B0 | a, c, d, e, f, g, h |
| Introduce integrated field monitoring and real-time correction | i, k |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-sphere | Which points, and how many? | The surface decides the inside; (N+1)^2 unknowns | the worst point may be deep inside | sphere with points; error against points | spherical harmonics |
| b-list | What does the list of terms say? | The order survives a turn of the axes, the name does not | Z2 means the same in every magnet | signs of four shapes; list | - |
| c-probe | What is in a reading besides the field? | noise, slope times misplacement, drift | more raw points show the true peak to peak | moving and fixed probe | Hall probe, reference probe |
| d-hand | What do one and two cubes do? | effects are linear, every cube acts everywhere | two zeroed points mean a good sphere | six values before and after | - |
| e-program | How to choose 240 pockets? | an exact fit to a noisy map makes the magnet worse | more unknowns than equations solve it | weight; cost; trays | - |
| f-iron | Can iron repair 1600 ppm at 3 T? | saturated iron points along B0; place gives the sign; capacity is limited | add more iron | iron along the bore | passive shimming, magnetic saturation |
| g-coils | What do the shim currents do? | low orders by current, renewed for every person | more coils cure the sinus | two pairs of loops | active shimming, shim coil |
| h-body | How to map inside a head? | phase difference over echo spacing; noise against range | longer spacing is always better | line with wraps | field map |
| i-monitor | How often, and with how many probes? | one probe for uniform drift, one per term otherwise | once an hour | probes; drift | field probe, monitoring, camera |
| j-answer | The opening question | simulation with all errors: 660 ppm | 300 ppm | histogram; start against end | - |
| k-slices (supplementary) | Why not shim slice by slice? | smaller volume, nearer loops | coils cure every voxel | bars | dynamic, multi-coil shimming |

The ways in, in order: a dispute about points; b a question of the radiographer; c two contradicting maps; d something to
hold; e a wrong claim that sounds right; f an error of an earlier chapter; g a button; h an image; i a heater; j the answer; k a wish.

## Knowledge inventory (old chapter)

| Item | Kind | New home |
|---|---|---|
| magnitude against component of B | proof | Ch 7/22 (component used throughout) |
| solid harmonics, table, (N+1)^2 | result | a, b |
| extraction by least squares, sampling | method | a, c, m example 1 |
| RMS by powers of radius | result | a (powers), exercise 2 |
| dipole of a steel piece, saturation, magic angle | derivation | f |
| sensitivity matrix, non-negative fit, rounding | method | e, f |
| iterations | procedure | e, f, j |
| target field, efficiency, inductance of coils | derivation | Ch 29; only the Z2 example here (g) |
| cross-term matrix | method | g (moved head) |
| two-echo map, noise, wrapping, fat, dephasing | derivation | h, derivations 3 |
| Tikhonov, SVD | method | e; theory in Ch 3 |
| field probes, navigators | method | i |
| dynamic, multi-coil, 7 T | news | k |
| concomitant fields | derivation | Ch 13/15; not repeated |
| temperature of magnet and iron | result | c, f, i |
| acceptance test table | data | Ch 59 (unsourced numbers dropped) |
| deep learning shimming, helium-free magnets | news | dropped (no opened source) |

## Programs, and the second route that could disagree with them
`companion/ch27/`: dipole against exact cube; surface map continued inwards against direct sum; mean over the sphere against the
centre; Z2 coil by differences; air sphere against Ch 8; unwrapping of a known surface; answer of the main cubes (0.2 %).

## Symbols
delta relative deviation; n, m order and index; N highest order; R radius of the sphere; d distance of a source; A sensitivity
matrix; d (bold) deviation of the map; w strength of a pocket; beta weight; m magnetic moment; Delta T_E echo spacing.

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| bench Halbach needs tens to hundreds of ppm | far from built magnets | 4700 to 34 000 before, 900 to 2400 after shimming | Kulikov 2026, O'Reilly 2021 |
| steel cannot make a linear term | a one-sided or asymmetric set can | the sign is set by the place | dipole formula, linear program |
| Z2 coil of 30 mA | invented efficiency | 486 uT/m2 for 95 % of heads; 0.6 A in the coil of the chapter | Clare 2005, companion |
| fat 3.5 ppm, in phase at 2.24 or 2.46 ms | mixed values | 3.4 ppm, 434 Hz, 2.30 ms at 3 T | Ch 16 |
| the harmonic name Z2 used for the Halbach magnet | B0 is across the bore | translation with both axes named | derivation |
| steel of the shim compensated by a "cooler vibration loop" | no source | removed | - |
| 24 to 32 probes in the clip-on camera | product page says 16 | 16 fluorine probes | Skope page, opened 2026-12-24 |
| table of homogeneity needs by application | no source | removed; Ch 20 owns the needs | - |

## Not done, and why
- No measurement: the bench magnet is simulated. No thermal model of the shims.
- Error fields of the 3 T magnet are random harmonics, not the building errors of Ch 22 (those are axial only).
- Eddy currents of switched shims: named, not calculated (Ch 29).
