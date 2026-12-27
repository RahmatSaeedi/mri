# Chapter 29: plan

## The chapter in four lines
- Opening puzzle: which pattern of wires round the bore makes a field that grows along x; what do 45 mT/m and 200 T/m/s cost in amperes and volts; why does
  the best pattern on paper have wires no one can wind and a patient who feels a twitch?
- Deciding facts: the field stays along B0 (b); volt-amperes do not depend on turns (d); wires are spread to save energy, not because the Golay field is bad (c); the shield costs 2.5 times (g); wire pitch (h); E-field of the body (j).
- Answer: four groups of spread saddles per layer; about 1200 A and 2.1 to 2.2 kV per axis; pitch 2.3 mm; up to 2.2 times the threshold at full swing.
- Published by name: `clinical_{x,y,z}_*`, `bench_{bore,b0,up}_*` in `companion/ch29/expected/handover.json`.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture |
|---|---|---|---|---|
| a-pair | gradient along the bore? | Maxwell pair, third order vanishes at 2d = 1.73 a | closer than the radius | loops and field |
| b-fields | what does the field look like? | field along B0, companion component forced | field points along x | arrows |
| c-arcs | gradient across the bore? | cos(phi) current, 120 degrees, 0.39 a and 2.57 a | - | unrolled saddles |
| d-volts | which coil needs the smaller amplifier? | VI = (L/eta2) G S; fifth power | more turns help | pulse of I and V |
| e-stream | how to describe spread current? | stream function; contours are wires | two numbers per point | steps, contours |
| f-target | which current for a wanted field? | least squares with a penalty on energy | the smallest error is best | ring currents, trade curve |
| g-shield | what of the metal behind? | shield layer; residual; price | the bore wall is the problem | room, decay |
| h-wires | can it be wound? | no limit helps: the least density for the hard wishes is 460 kA/m; the wishes are reduced | - | density, bars |
| i-forces | what hammers? | radial force, bending, torque zero by symmetry | - | arrows on the tube |
| j-nerve | what does the patient feel? | E-field outside the sphere | largest at the edge of the sphere | E along the body, threshold |
| k-head (suppl.) | where do the shoulders go? | asymmetric coil, torque | - | two tubes |
| l-bench (suppl.) | B0 across the bore? | m = 2 patterns; mean heat is the limit | shrink the clinical coil | quadrupole, patterns |

## Knowledge inventory (old chapter)
Every method of the old chapter and its new home: rows ch29-x1 to x12 of `ch29-coverage.yml`. Acoustic noise and manufacture go to chapter 30, amplifier to 31.

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| shield leaves 1-(a/b)^2 of the field, used as a general rule | true only for waves much longer than the radius | table by wavelength, exact ratio of Bessel functions | derivation 2 |
| body coil 0.07 mT/m/A, 600 uH, 0.2 ohm, 2000 V gives 233 T/m/s | not a published coil and no shield | 37.5 uT/m/A, 369 uH, 0.104 ohm; 1200 A, 2.09 kV; compared with two published coils | companion, blasche2017gradient, wade2014folded |
| Golay arrangement "about 120 degrees, places in an exercise" | places were never given; the coil is 2 m long | 0.389 a and 2.57 a, and why it does not fit | derivation 1 |
| r_DSV called the radius of a "diameter" | one symbol for two things | radius R of the sphere | - |
| nerve limit only as dB/dt | says nothing about a new coil | electric field on an elliptic body | roemer2020pns |
| concomitant field of low-field machines as for a cylinder | B0 across the bore: four times larger for the gradient along B0 | lesson l | derivation in b, l |
| Connectome and MAGNUS without case and year | research design and product mixed | table with type and source | facts, section 1 |

## Disagreements with finished chapters
- Ch 8 assumed a shield to 1/20; this coil reaches about 1/9 as a sheet and 1/6 as wires.
- Ch 25 assumed 1 mT at the cold shield: here 2.4 to 3.2 mT at 45 mT/m.
