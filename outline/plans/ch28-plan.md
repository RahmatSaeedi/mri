# Chapter 28: plan

## The chapter in four lines
- Opening puzzle, ONE quantity: how many ppm does a steel plate on the end wall add to the deviation in the 45 cm sphere of the 3 T paper magnet, when the program shows 823 ppm (limit 10, design 9.3)?
- The fact that decides it: the same mesh WITHOUT the plate shows 823.1 ppm (lesson d); the difference of the two fields on the same mesh is reliable, but a mirror plane made it 0.5 instead of 2.7 ppm; only the second route finds that (lesson g).
- Answer (round two): the deviation rises from 9.3 to 11.7 ppm, 2.4 more (above 10) before shimming, 9.5 after the linear part is removed; the plate's own field varies 2.7 ppm peak to peak. For the image the plate may stay on paper under four conditions: installed before shimming, not moved, gradient removed, new field map after every quench or ramp. The corridor (limit 0.9 mT) is NOT decided: 0.85 mT with the steel of TEAM 13, 1.16 mT with a steel twice as poor.
- Published: clinical_wall_plate_* , bench_top_bottom_difference(_aluminium).

## Items of the book plan
See `ch28-coverage.yml`.

## What 28 and its neighbours keep
- 28: finite elements at rest and slow (magnetostatics, heat, eddy currents in a wall), the order of checks. 37: FDTD/openEMS, Yee grid, CFL, PML, SAR, bioheat. 19: simulation of spins. 30: cooling of the gradient coil. 8: ring model of the wall. 22: the magnet. 27: shimming. 5: 1D elements and heat equation, only recalled.

## Lessons
| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-node | What does the program make small? | One unknown, four triangles, least energy gives a field | the program "solves Maxwell exactly" | onenode | mesh, node |
| b-many | How do four triangles become thousands? | the same 3x3 matrix added per triangle | finer mesh changes nothing in the method | threenodes, bar | |
| c-axis | Which formula for a round magnet? | psi = rA; check 1 sum of currents, check 2 known case | a good picture proves the input | grid | flux function |
| d-mesh | How fine is fine enough? | energy ready, ppm not; 823 without plate | one mesh is good for all | mesh | |
| e-far | Where does the world end? | the box pushes the field back; refinement does not see it | refinement finds every error | far | |
| f-steel | What is mu_r of steel? | depends on the field: iterate; the steel is poor in weak field | mu_r = 1000 always / saturated | steel | magnetization curve |
| g-answer | What does the plate really do? | same mesh, subtract; second route finds the mirror | difference 0.5 ppm is safe | sphere, mirror | |
| h-heat (suppl.) | Where does heat go? | same matrix; balance of heat; aluminium on the bore face | mean temperature is enough | heat | |
| i-tube (suppl.) | Is one current through the wall enough? | thin wall yes, thick no | | tube | |
| j-software (suppl.) | Which program? | tool by question; verification is not validation | | table | verification, validation |
Then examples, studio (site choice among three rooms), closing.

## Checks and the mistake that only each one finds
1 sum of currents: mesh lines not through the coil edges, 3.66 instead of 4.87 MA. 2 known coil: straight-wire formula, 2.90 instead of 4.12 T, currents right. 3 finer mesh: 823 -> 280 -> 95. 4 farther boundary: at 1.5 m the centre is 3100 ppm low, both meshes agree. 5 second route: mirror plane. 6 balance of heat: whole power in the half model, 7.2 W out instead of 3.6, stays under refinement.

## Corrected
| Old statement | Wrong | New | Source |
|---|---|---|---|
| Lua and pyFEMM scripts "for the reader" | never run; the far boundary property was never assigned | programs that ran, numpy/scipy | companion/ch28 |
| 1.5 T magnet with 4 MJ and 22 H | other magnet, wrong energy | design of chapter 22, 11.06 MJ | ch22 |
| Boundary at 5 R is enough | without a quantity | table: 5 m is 38 ppm in the mean, 0.02 ppm in the shape | program |
| Steel near 1.5 T saturated, m = (B0/mu0)V | the wall steel is at 0.02 to 0.1 T, far from saturation | mu_r 124 to 417 in weak field | TEAM 13 |
| FEMM reaches ppm | not with a direct field | ppm only by difference on the same mesh or sum of loops | program |
| GCI example | invented data | real sequence of meshes | program |
| Toy slab heated by 5 kW | no meaning in the book | cross-section of the bench magnet | program |
| News of 7 T/Connectome magnets with citations | not opened | dropped | |

## Not done, and why
No script for FEMM, Elmer, Gmsh, GetDP: none is installed and nothing may be installed. H-formulation of superconductors: one paragraph. The nonlinear 3D route is a thin-plate model, only for this plate.
