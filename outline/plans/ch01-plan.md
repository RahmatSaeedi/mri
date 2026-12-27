# Chapter 1: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a test coil (radius 10 cm, 100 turns, 5 A) was measured only on its
  axis: 1.11 mT at 10 cm. A vessel of water stands at the same 10 cm, but 3 cm beside the axis. **How large is the field
  there, and what angle does it make with the axis?**
- The facts that decide it: slope and curvature of the axial field (derivative, Taylor), zero total flux through a closed
  surface (gives the radial part), zero circulation in air (gives the axial part).
- The answer on the last page: 1.08 mT, 13 degrees. Hadi's size was 3 % wrong, his direction 13 degrees. Choice: Zohreh
  moves the vessel to the middle plane, where the slope of the field on the axis is zero, and writes 3.37 mT there.
- What later chapters need: Taylor (2, 10), total differential (57), equality of mixed partials (7, 10), Gaussian integral
  (6), divergence and Stokes theorems and the two identities curl curl and div(E x B) (7), Laplace (27), vector potential (29).

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Fluency with derivatives, integrals, partial derivatives | a-derivative, b-rules, d-integral, e-gradient |
| grad/div/curl, line and surface integrals, geometry of fields | e-gradient, f-flux, g-divergence, h-circulation, i-curl |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-derivative | Does 1 mm of error in the sensor's place matter? | The derivative is the limit of the average rate; the slope of the tangent. | any step gives the rate | secants turning into the tangent | limit, derivative, central difference, continuous |
| b-rules | Can the slope be found at every place at once? | Chain rule and five basic derivatives are enough. | derivative of 1/z^3 is 1/(3z^2) | field and slope one above the other | chain rule, time constant |
| c-taylor | How far may one predict from one point? | Value, slope, curvature predict nearby; the error is about the first term left out. | the straight line goes on | line and parabola against the field | second derivative, Taylor expansion, upper bound |
| d-integral | How to go back from a rate to the quantity? | The integral of a rate is the total change. | a faster pull gives a larger area | two voltages, equal areas | integral, FTC, antiderivative, substitution, parts, trapezoid, Simpson, search coil |
| e-gradient | Which way to move the sensor from the cable? | The gradient points to the steepest increase, perpendicular to level surfaces. | the gradient is the field's direction | level lines with arrows | partial derivative, total differential, dot product, gradient, scalar and vector field, directional derivative, level surface |
| f-flux | How much field passes a frame? | Flux is the integral of the normal component. | field in the middle times area | loop at three angles | flux, cross product, surface integral |
| g-divergence | Where does the missing flux of the box go? | Total flux out of a closed surface is zero, so the field has a radial part. | it is lost inside | box with three fluxes | divergence, divergence theorem |
| h-circulation | Can turns be counted without seeing them? | Circulation depends only on the enclosed current. | it depends on the path | loop around and beside a wire; axis closed by a half circle | line integral, gradient theorem, circulation, Ampère's law |
| i-curl | How large is the axial part at the vessel? | Zero circulation on a rectangle ties the off-axis field to the curvature. | round field lines mean curl | rectangle; answer; two flows with a wheel | curl, Stokes' theorem |
| j-potential (supplementary) | Can any field one likes be ordered? | A field in air is the gradient of a solution of Laplace's equation. | Bz = Gz and nothing else | linear field with level lines | scalar and vector potential, Laplacian, Laplace's equation, Helmholtz theorem |
| k-coordinates (supplementary) | Which average over a disc is right? | An angle becomes a length by a factor of distance. | average over the radius | ring and piece | cylindrical, spherical coordinates, volume element |

The ways in, in order: a an error of the ruler; b a student's wrong answer; c a guess; d a check with another instrument;
e a mountain map; f the shadow of a ring; g a cardboard box in thought; h an old coil in the store; i the missing number;
j an order that cannot be built; k two disagreeing averages.

## Knowledge inventory of the old chapter

| Old content | Fate |
|---|---|
| limits, continuity, epsilon-delta | kept: a-derivative (the exact definition in a "deeper" box) |
| sin x / x, derivatives of sin, cos, exp, ln, powers | kept: b-rules, derivations 1 and 2 |
| l'Hopital | kept as exercise 6, with its condition |
| Taylor, Lagrange remainder, small angles | kept: c-taylor |
| fundamental theorem, substitution, parts, table of integrals | kept: d-integral, derivation 3; table replaced by use |
| Gaussian integral | kept: derivation 4 |
| trapezoid, Simpson and their orders | kept: d-integral, exercise 17 |
| automatic differentiation | moved out: Chapter 47 (ruling 12) |
| partial derivatives, total differential, error budget | kept: e-gradient, exercise 7 |
| moving spin, phase | kept and corrected: exercise 9 |
| trapezoidal gradient pulse, area | kept: example 1, exercise 15 |
| gradient, directional derivative, imaging gradient, oblique | kept: e-gradient |
| divergence, curl, line and surface integrals, three theorems | kept: g, h, i |
| identities, potentials, Laplacian | kept: j-potential, derivation 5 (identities for Ch 7) |
| Helmholtz | splitting form in one sentence, j-potential; uniqueness left out (ruling 12) |
| cylindrical and spherical coordinates | kept: k-coordinates; spherical Laplacian in derivation 5 |
| signal voltage against field strength | kept: exercise 12 |
| exponents of signal-to-noise with field, RF design, pulse libraries, AI news | moved out: Chapters 14, 32, 42, 47 |
| k-space area | moved out: Chapter 13 |

## Corrected statements

| Old | Wrong because | New | Checked by |
|---|---|---|---|
| phase of a moving spin = gamma G x(t) t | doubles the motion term | gamma G (x0 t + v t^2/2) | own derivation, program |
| that phase, and k, called a line integral | it is an integral over time | time integral | definition |
| sin x/x and (e^h-1)/h "proved" by l'Hopital | circular | areas; definition of e | own derivation |
| "energy" of the decaying signal is 1-e^(-T/T2) | that is the area; energy goes with the square | area | own derivation |
| Gaussian called the shape of a homogeneous line | homogeneous broadening gives a Lorentzian | removed; line shapes belong to Ch 12 | not checked against an opened source |
| curl = speed of the paddle wheel | the wheel turns at half the curl | half | F = (-y,x,0), curl 2 |
| figure of the wheel turned the wrong way | sign | new figure | right-hand rule |
| magnetic field lines are always closed loops | div B = 0 only says that no flux begins or ends; a line can end only where B = 0 | warning in g-divergence | axis of the coil is a counterexample |
| curl zero means a potential exists | only in a region without holes | warning in j-potential | field of a wire |
| error of sin x = x at 0.1 rad "below 2 in 10,000" | that is the absolute error; the relative one is 1.7e-3 | relative errors given | program |
| corners of a pulse "need an infinite derivative" | the derivative only jumps | jumps | definition |
| Simpson's rule given per step | the formula covers two steps | three samples, two steps | program |
| gamma/2pi = 42.58 | rounded | 42.577 | CODATA 2022 |

## Programs and second routes
`companion/ch01/fields.py`, tests in `test_fields.py`. The vessel's field: near-axis expansion against a direct sum over
pieces of the winding (0.4 % apart; 0.05 % with the next two terms). Number of turns: axis formula by substitution against
Ampère. Search coil: numerical area against the difference of field.

## Symbols
z along the axis, rho distance from the axis, phi angle, a coil radius, N, I; h step; V(t) voltage; d^3r volume element,
script V a volume; tau time constant; r distance from the cable or origin; psi scalar potential; A vector potential (area is
italic A).

## Assumptions
A-020 to A-023 (all chosen for teaching). "Measurements" are computed values; the chapter says so in its data section.

## Not done, and why
- No table of integrals: a reader learns nothing from it and the program computes them.
- Tensors and curvilinear coordinates in general: no chapter uses them.
