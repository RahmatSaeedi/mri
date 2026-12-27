# Chapter 9: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: three samples in the 50 mT magnet. (1) the water ball right after a 90 degree
  pulse, (2) the same ball just put into the magnet, not yet polarized, (3) a vessel of parahydrogen gas. In all three, a measurement of
  mu_z of the protons gives half up, half down. **What does "half and half" hide: what fraction of the largest possible signal does each
  sample give, and which measurement tells the two silent samples apart?** A table with question marks on page 1.
- The facts that decide it: coherence, the off-diagonal element of the density matrix (f-density, g-ensemble) and the joint results of two
  protons (h-pair, the LAST main lesson).
- The answer on the last page: 1.74e-7, 0, 0 of the maximum; opposite results of the two protons of a molecule: 1/2, 1/2, 1. Choice: one
  vector is enough for the first two samples, not for the third; table of criteria for the later chapters.
- What later chapters need: vocabulary (state, coherence, density matrix, Zeeman splitting, polarization vector); no published numbers.
  The chapter READS `polarization_bench_room`, `larmor_frequency_bench` from Ch 11 by name.

## Promises of closed chapters that this chapter keeps

| Promise | Where | Kept in |
|---|---|---|
| "The Zeeman splitting that we saw in Ch 9", difference gamma hbar B0 between the two results | Ch 11, polarization | d-field |
| A measurement of mu_z gives one of two results only, whatever the direction before it; nearer to the field, more probable | Ch 11, moment, polarization | a-results (experiment, cos^2(theta/2)) |
| The density matrix of "all directions" equals that of "up and down"; no measurement separates them | Ch 11, box | f-density, g-ensemble |
| The classical equation is exact for the mean because the energy is linear in the spin | Ch 11, box and derivation 4 | g-ensemble; derivations 1, 2 (the rule d<A>/dt is proved here) |
| Interacting spins need the density matrix | Ch 11, box and scope | h-pair, i-coupling |
| "Absorbing a photon" gives the frequency, not the rest; Rabi probability 0.5 with the largest transverse magnetization | Ch 11, resonance, derivation 3 | d-field, e-pulse |
| \|S\| = 0.87 hbar is larger than its largest component | Ch 11, moment | c-mean, derivations 4 |
| Measured quantities are Hermitian matrices, eigenvalues are the results | Ch 3, eigenvalues | c-mean |

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Introduce spin, magnetic moment, populations, and the density operator | a-results, b-state, c-mean, f-density, g-ensemble |
| Bridge classical and quantum pictures used in later sequence design | d-field, e-pulse, g-ensemble, h-pair |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-results | What does a measurement of one component of the moment give? | Along any axis only two results; the direction changes the probabilities. | a continuous range; the second magnet confirms what was there | beam through three magnets | spin, Stern–Gerlach experiment |
| b-state | Why are probabilities not enough to describe a spin? | The state is two complex numbers; the relative phase decides the results along other axes. | half and half = lying across | bars for z, x, y for four preparations | state vector, superposition, relative and global phase |
| c-mean | How does one read a direction from two complex numbers? | Every state has one direction with a certain result; the mean of the moment is the vector in that direction. | the state is up or down, or the vector is what one measurement shows | sphere with angles | Pauli matrices, expectation value, Bloch sphere |
| d-field | What does a steady field do to the state? | The two amplitudes turn at different rates; only the difference is seen, and it is the Larmor frequency. | two million jumps a second | two dials and the direction | Zeeman splitting, Hamiltonian, Schrödinger equation |
| e-pulse | What does a 90 degree pulse do to one spin? | The pulse makes one state with a fixed phase; signal and share of upper results are different curves. | absorbs photons; half of the protons jump | two curves against the flip angle | (transition probability) |
| f-density | How to describe many spins in different states? | Average aā, bb̄ and ab̄; that matrix contains everything that can be measured. | one must know what each spin does | same point, three mixtures | density matrix, population, coherence, pure and mixed state, polarization vector |
| g-ensemble | What is the matrix of the water, and does it move like a classical vector? | Pulse turns the polarization vector; population difference becomes coherence; the equation of motion is the classical one, exactly. | classical equation is an approximation | three matrices as tiles | thermal state, |
| h-pair | When is one vector not enough? | Two protons can have a joint state in which each alone has no direction, yet their results are always opposite. | no signal = disorder | results of pairs along z and x, three samples | singlet, entanglement |
| i-coupling (supplementary) | Why does an echo turn the lactate line over? | Interaction with a partner that is turned as well is not undone by the echo. | the echo undoes everything | signal against echo time | J coupling |
| j-higher (supplementary) | What changes for a spin above one half? | In a magnetic field alone nothing; an electric field gradient makes the level distances unequal. | more levels, so no vector | levels and lines of sodium | quadrupole moment |

The ways in, in order: a history (1922); b a colleague's wrong rule; c something to do at the desk; d a sentence from a web page (two
million jumps); e a decision on the panel; f a missing label on a vessel; g the three samples again; h Hadi's objection;
i a spectrum of a patient; j a change of nucleus.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| spin is not a turning ball (surface speed) | concept | a (stated without the speed claim: the classical radius argument is for the electron and was not checked) |
| Stern–Gerlach, force, two spots, silver's electron | history, relation | a, with the numbers of 1922 |
| spin quantum number, table of nuclei, g factor, magneton | data | Ch 11 owns it; one sentence in a |
| \|S\|^2 = I(I+1) hbar^2, m values, cone picture | result | c, derivations 4; cone picture corrected |
| quadrupole moment of 23Na | concept | j |
| state space, kets, norm, bra, inner product | formalism | b |
| two angles of a state, half angle, 4 pi | result | c, e (360 degrees), exercise |
| global against relative phase | concept | b |
| Pauli matrices, products, basis of 2x2 matrices | formalism | c, derivations 1 |
| commutators | derivation | derivations 2 |
| ladder operators | formalism | derivations 4 |
| spin along any axis, probabilities | derivation | a, c, derivations 1 |
| uncertainty relation | result | derivations 4 (reading corrected) |
| Zeeman Hamiltonian, levels, splitting, numbers at 1.5 T | derivation | d |
| Schrödinger equation, propagator, rotation operator | derivation | d, e, derivations 1 |
| Larmor precession of <S> | derivation | d |
| rotating frame | link | e (recalled from Ch 2; owned by Ch 11) |
| Ehrenfest theorem | derivation | g (by a direct argument), derivations 2 |
| why linear, where it fails, J criterion | concept | g, h, i |
| need for statistics, pure and mixed | concept | f |
| density operator: definition, three properties, purity | derivation | f, derivations 3 |
| two mixtures, one matrix | example | f |
| von Neumann entropy | link | derivations 3 |
| Tr(rho A) | derivation | f |
| Bloch vector, sphere, populations, coherences | concept | c, f |
| M from P, coherence and signal | relation | g |
| Liouville–von Neumann equation | derivation | derivations 2 (named in g) |
| Lindblad preview, 1/T2 = 1/2T1 + ... | preview | Ch 12 owns relaxation; scope sentence |
| Gibbs state, partition function | formalism | g (Boltzmann factor as given), Ch 10 |
| polarization, M0, Curie, numbers for water | derivation | Ch 11 owns them; P read by name |
| SNR laws with field | scaling | Ch 32 |
| code: Euler integration, 90 degree pulse | code | companion/ch09/spin.py (exact steps), tools section, exercise 10 |
| table quantum or classical | guide | h |
| news 2023–2026: simulators, consoles, DNP, low field, 7 T | news | removed (Ch 17, 40, 42, 47, 77); parahydrogen used in h |
| 31 exercises | exercises | 12 exercises with answers; those on Larmor, P, M0, SNR belong to Ch 11 and 32 |

## Corrected statements

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| "Only five spins in a million contribute to the signal, the rest cancel"; "excess spins" counted in a voxel | There is no separate group; the pulse turns the state of every proton. | P is a mean; the matrix does not say what a single proton does. | derivation f, g; williamson2019spins |
| "A photon of energy hbar w0 lifts the spin from the lower to the upper level" as the heart of resonance | Gives the frequency only. The signal is largest at 90 degrees, the share of upper results at 180; precession changes no level probability. | d and e; signal is induction by the near field, not radio emission. | hoult2009radio; own calculation |
| "We can never have the full phase of a single spin because S_x and S_y do not commute" and "uncertainty requires that the spin can never lie along z" | The state is known exactly for a prepared spin; what is limited is the set of results. | Every pure state has one direction with a certain result; components across it are uncertain. | c, derivations 4 |
| "Cone of precession" with half angle arccos(m/sqrt(I(I+1))) as picture of a spin in thermal equilibrium | It turns \|S\|^2 into an arrow with a fixed tilt; the mean vector of that state points along z. | c: length of the mean and root of the mean square are two different quantities. | c, derivations 4 |
| Pulse U = exp(+i alpha/2 n.sigma), result "-y or +y axis" left open in the code | Sign not settled. | +y' for B1 along x', as in Ch 11; tested. | test_pulse_turns_to_plus_y |
| "T1 relaxation is the return of the entropy to its equilibrium value" | False as a statement for T1 alone. | dropped; entropy only as a measure of the matrix. | |
| Coupling: "an infinite chain of mean values must be followed" | For two spins there are 15 numbers, a closed finite set. | 15 numbers for a pair. | h |
| J coupling makes the classical picture fail "because the Hamiltonian is bilinear", threshold given as TE of 10 ms | Threshold is J TE, not TE; two vectors still describe a weakly coupled pair until a second pulse. | h table, i. | own calculation, edden2006lactate |
| "J of protons 1 to 15 Hz" | not sourced | one value: lactate about 7 Hz. | edden2006lactate |
| "The echo inverts the lactate line at TE = 1/J", without a condition | Holds only for J much smaller than the difference of frequencies (3 T: 360 Hz; 50 mT: 6 Hz), and only if the 180 degree pulse reaches both groups. | Condition beside the Hamiltonian; a missing inversion proves nothing. | i; edden2006lactate; four-proton calculation |
| "No experiment separates the two mixtures", with fixed shares | False for fixed shares: the scatter of the count differs. | Each spin drawn independently. | f; test_spin.py |
| Hyperpolarized states "cannot be described by any classical picture" | A hyperpolarized single spin species is an ordinary long polarization vector. | Only correlated states such as parahydrogen need more. | h |
| Euler integration of the density matrix as the laboratory | Euler lengthens the vector (purity above 1). | exact step with the rotation matrix; exercise 10 shows the fault of Euler. | test_euler_gains_length |
| "Stern–Gerlach first measured the nuclear moment" | The experiment of 1922 measured the moment of the silver atom, which is that of an electron. | a | friedrich2003cigar |
| gamma table (40.078 for 19F and so on), gamma ratio 660 | see Ch 11 | 658, not repeated here | Ch 11 |
| Citations pulseq, marcos2023, ocra, mri4all2023, osii_one, opensourcemri2024, hyperfine_swoop, lowfield2024review, dlrecon2025review, clinical7t2024 | not needed, not opened | removed | |

## Programs, and the second route that could disagree with them

`companion/ch09/spin.py`, tests in `test_spin.py`. Second routes: (1) amplitudes against the classical vector equation, stepped in the
laboratory frame with an RF field, 625 turns: fails if a sign or the half angle is wrong; (2) mixture of all directions by numerical
integration against the two-level mixture; (3) pairs: probabilities from the 4x4 matrix against the average over opposite classical
vectors; (4) J evolution with the full 4x4 matrices against cos(pi J TE). (5) lactate with all four protons and the full coupling, without the condition J << difference of
frequencies: +0.70 at 50 mT, -0.95 at 0.55 T, -0.99 at 1.5 T, -0.998 at 3 T; (6) the count of plus results for fixed shares and
for independent spins (scatter 0 and 14 of 1000). Shared and not tested: H = -mu.B itself, no relaxation.

## Symbols

$a,b$ amplitudes of up and down; $\lvert\psi\rangle$ state; $\theta,\phi$ direction of the state (Ch 11 uses $\theta$ for the tilt of
the effective field); $\alpha$ flip angle; $\sigma_x,\sigma_y,\sigma_z$; $\hat H$ energy matrix; $\boldsymbol\rho$ density matrix (NOT
the proton density of k-space chapters: said in f); $\mathbf P$ polarization vector, $P$ its thermal length; $p_+,p_-$ as in Ch 11;
$J$ coupling constant (current density elsewhere); $\omega_Q$ quadrupole shift.

## Assumptions: `ch09-ledger.yml`, A-180 to A-182

## Not done, and why

Relaxation (Ch 12), Boltzmann factor (Ch 10), size of P and M0 (Ch 11), selective pulses (Ch 14), spectroscopy (Ch 17).
