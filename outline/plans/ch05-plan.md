# Chapter 5: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity: a gradient coil jumps by 20 degrees; a sensor sits on the other side of 10 mm of plastic.
  **After how many seconds does the sensor show a rise of 1 degree?** Zohre's program with 10 slices and a step of 10 s gives −782
  degrees, impossible; with 5 slices a believable number. Which calculation can be trusted?
- The facts that decide it: a step method multiplies every mode by 1 + h·lambda (f); the fastest mode sets the step (g); the plate obeys the
  diffusion equation (h); n slices have a fastest rate 4D/dx² (i).
- The answer on the last page: 90 s. Limit of the step 4.5 s for 1 mm, 18 s for 2 mm; 88.4, 90.0, 90.3, 90.4 s on finer grids; 77 to 105 s for the measured
  range of D. Choice: the sensor goes 3 mm from the coil: 11 s with plastic around it, near 8 s in an open wide groove.
- Later chapters need: time constant, damping, Q, step methods and their limits, the exact step, constant input to a linear system,
  diffusion time L²/D, grid limit. No number is published by name.

## Items of the book plan

| Item | Lesson |
|---|---|
| Solve ODEs/PDEs relevant to fields and dynamics; numerical integration | a to i |
| Prepare for the Bloch equations and field solvers | f, g, k, derivations 5, 7 |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-statement | How does a sentence about heat become an equation? | Rate of change = in minus out; the equation fixes a slope at every point | the equation gives the temperature | slope field with three courses | differential equation, initial condition, linear, order |
| b-first-order | What is the solution, and is it the only one? | The distance from the end value decays exponentially | after one time constant it is over | rise with tangent | uniqueness; rate |
| c-damping | Which damper stops a platform soonest, and is that the damper it needs? | Two roots decide: real, decay; complex, oscillation | the stronger the better | four courses, roots in the plane | damping ratio, characteristic equation, critical damping, overshoot |
| d-resonance | How can 5 N move it by half a millimetre? | At the natural frequency only damping limits the amplitude | a large motion needs a large force | amplitude curve, build-up | natural frequency, (Q recalled) |
| e-steps | What if there is no formula? | Follow the slope in small steps, halve the step and compare | smaller is all that counts | polygons, error against step | Euler, midpoint, Runge-Kutta, order of accuracy |
| f-stability | Why does a small step blow up a precession? | Each step multiplies by 1 + h·lambda; its length must not exceed 1 | 40 steps a turn are enough | spiral, stability region | stability, growth factor |
| g-stiff | Why must a slow process be computed in tiny steps? | The fastest mode sets the explicit step even after it died | only what is visible matters | sensor and coil | stiff, explicit, implicit, system |
| h-diffusion | How does heat cross a plate? | Rate = D times curvature; time ~ L² | twice the thickness, twice the time | profiles | diffusion equation, boundary condition |
| i-grid | Which program is right, and how long? | A slice is a first-order equation; dt ≤ dx²/2D | finer is always better | zigzag; far face | finite differences |
| j-implicit (suppl.) | Can the step be larger? | implicit factors stay below 1; not proof of accuracy | stable = right | growth factors | Crank-Nicolson |
| k-laplace (suppl.) | What if nothing changes any more? | every point is the mean of its neighbours | | grid with numbers | (Laplace), finite elements |

Ways in: a a sentence of Hadi; b a promise of chapter 2; c a guess about a damper; d a shaker; e an equation without formula; f a
magnetization that grows; g a sensor glued on; h a comparison of thicknesses; i back to the two programs; j a cost; k a photograph after an hour.

## Knowledge inventory

| Old item | Kind | New home |
|---|---|---|
| ODE, PDE, order, linear, initial and boundary conditions (Dirichlet, Neumann, Robin) | definitions | a, h; Robin: h in words |
| y' = λy, real and complex | derivation | b, f |
| separation of variables; radiative cooling, linearized | method | derivation 1; exercise 3 |
| integrating factor, memory of the input, step input | derivation | b (constant), derivation 2 |
| T1 recovery 500/800, null of inversion | example | Ch 12 (owner); exercise 1 |
| M_perp complex, 64 MHz against T2 | example | f, exercise 8 |
| second order: roots, table of regimes, overshoot, settling | derivation, data | c, derivation 3 |
| forced response, peak at ω0√(1−2ζ²), Q, bandwidth | derivation | d, derivation 4 |
| receive loop 200 nH, 31 pF; drift of 1 % | example | exercise 5, corrected |
| state form; e^{At}; eigenvalues; variation of parameters; non-commuting | derivation | g, derivation 5 |
| Bloch as linear system | example | derivation 5; Ch 12 owns the matrix |
| Euler, local and global error | derivation | e, derivation 6 |
| absolute stability; precession unstable | derivation | f |
| implicit Euler, A-stability proof, artificial damping | derivation | g, j |
| midpoint, RK4, Simpson weights, cost | method | e, derivation 6 |
| table of methods | data | e, f, g |
| exact rotation times relaxation step | method | f (idea), derivation 5; Ch 19 inherits the program |
| stiffness, ratio of rates, coil example | concept | g |
| step limits 2, 0, 2.785, 2.828; 7 ns; rotating frame | data | f, exercise 8 |
| code of solvers, order test, Bloch, solve_ivp | code | e, tools; Bloch code: Ch 12, 19 |
| three types of PDE, CFL | table | k |
| Laplace, Poisson, maximum principle | concept | k; Ch 1 j has the equation |
| multipole expansion, shims | result | Ch 27 |
| Bloch-Torrey, b-value, Stejskal-Tanner | derivation | Ch 12 (written there) |
| eddy currents: field diffusion, skin depth, L²μσ | result | h (same equation); Ch 8 owns the skin depth |
| finite differences, second order | derivation | i |
| series solution | derivation | h, derivation 7 |
| explicit grid, von Neumann, link to eigenvalues, copper example | derivation | i, j, exercise 11 |
| Crank-Nicolson, proof, ringing, theta method, Thomas | derivation | j |
| weak form, elements, stiffness matrix | concept | k, derivation 8; Ch 28 inherits |
| adaptive step, embedded pairs | method | e (box) |
| operator splitting (Strang) | method | Ch 19 inherits; idea in derivation 5 |
| differentiable solvers, adjoint | method | Ch 14 (pulse design) and 47 inherit |
| PINN, neural operators, unrolled, JAX, GPU, MaRCoS, OCRA | news | Ch 47, 48, 40; not opened, removed |
| 33 exercises | exercises | 14 with answers; Bloch and diffusion ones are in Ch 12, 19 |

Main path a to i; j, k supplementary. Long proofs are key derivations.

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| "Expected output: Euler about 1.00" | the program prints 0.84: the largest steps are not small against the time constant | order read from halving the step at small steps: 0.98 and rising | old code run 2026-12-24 (NumPy 2.5.4) |
| ζ = 1 settles a little later than ζ ≈ 0.7 | false for the 2 % band: 5.83/ω0 at ζ = 1, 5.98/ω0 at 0.7; the least is 3.6/ω0 near 0.78 | the numbers, with the band named | own calculation, two routes |
| settling time 4/(ζω0) | an estimate by the envelope; at ζ = 0.1 40 against 38.4, at 0.78 5.1 against 3.6 | called an estimate | same |
| 1 % drift of C moves the peak by "several bandwidths" | f0 moves by 0.5 %, 320 kHz; the bandwidth is 397 kHz: 0.8 bandwidth | exercise 5 | derivation |
| a system is stiff if the ratio of the rates is large | the ratio alone does not decide: the time of interest and the wanted accuracy count | stiff: stability, not accuracy, sets the explicit step | program of g; caveat read in Wikipedia, 2026-12-24 |
| "highly oscillatory" problems need implicit methods or tiny steps | implicit Euler damps the precession falsely, the trapezoid keeps the length but turns by the wrong angle | exact rotation step | program of f |
| critical damping "fastest return without overshoot", then ζ = 0.7 the optimum, without the band | depends on the allowed error | stated with the band | c |
| heat diffusivity of copper 1.1e-4 m²/s | 396/(8890·389) = 1.15e-4 | 1.15e-4 in exercise 11, inputs given | NIST fit at 300 K (nist_ofhc_copper), density NBS Handbook 100 |
| Crank-Nicolson "gives the same result with a step five times larger" | stable, but at a jump it makes false values: 28.6 degrees beside a wall at 20 | j shows it | own program |
| wall shape of the plate as "Dirichlet = potential on the magnet surface" | a permanent magnet's surface is not a surface of known potential in general | removed | |

## Programs, and the second route that could disagree

`companion/ch05/steps.py`, `test_steps.py`. Closed forms against RK4; weighted integral against RK4; phasor amplitude against the motion in time;
plate grid against the series and against the error function; limits found by scanning |R| and by running just inside and outside; Laplace
square against symmetry (centre 25). Shared by both routes, so not tested: the model of the plate (sudden jump, no loss, sensor without
heat capacity) and the value of D.

Round two added: floor transmissibility against a motion in time; plate with heat loss against its steady state; plate behind a slowly
heated coil (one route only); Euler step count against 20/(e·error).

Lesson d: a shaker with constant force, not an unbalanced fan: the force of an unbalance grows with the square of the speed.

## Symbols

u temperature rise; P, a, C power, loss per kelvin, heat capacity; τ; λ rate (complex); y displacement; ω0, ζ; p root; h step in time (Δt on the
grid); g growth factor; D, L plate; q heat flux; κ conductivity; r = DΔt/Δx²; n step, j slice; m mode (mass only in c).

## Not done, and why

Bloch equations, their matrix and simulation: Ch 12, 19. Skin depth: Ch 8. Field solvers in practice: Ch 28. Source for D: baccoli2022diffusivity (round two).
