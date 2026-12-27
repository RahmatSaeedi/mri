# Chapter 58: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: one fault was put on purpose into a simulated machine; four subsystem tests pass, yet after four scans two tubes 160 mm apart are drawn 154.1 mm apart. Which test should have refused the part, and what in it must change: limit, repeats, condition or instrument?
- The fact that decides it: the amplifier regulates and reports with the same resistor, whose value changes with temperature (lessons g and h); the budget (b) says how much is allowed.
- The answer on the last page: the gradient test. Warm AND with an outside resistor it reads -3.4 % against an acceptance limit of 0.6 %; each change alone reads "good". A tighter limit and more repeats change nothing.
- What later chapters need: `ch58` handover (demand_length, limit_magnet_pair, limit_gradient_change, acceptance_gradient_change, fault_warm_*).

## Items of the book plan

| Item | Lesson |
|---|---|
| Define magnet/gradient/RF/console subsystem tests and acceptance criteria | b, c, d, e, f, i, j |
| Write repeatable test procedures | d, g, i, k (sheet) |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a demand | What does "the length must be right" ask of each part? | Each part is asked only for the error that remains in this one quantity | a limit is copied from a data sheet | ruler of the image with three errors | sensitivity (reminder) |
| b budget | How is 4 mm divided? | signed sum guarantees, root of squares allows wider limits only for independent errors | all parts pass, so the whole passes | bars against 4 mm | error budget |
| c two groups | Where does the limit go between good and faulty? | a limit cannot separate what the quantity does not separate | tighter is safer | two histograms, twice | false acceptance, false rejection |
| d magnet | Which condition hides the fault? | order A-B-A and end temperatures | more precise probe | three readings on a drifting line | - |
| e transmitter | Why does a 1 mW test see nothing? | test at the working level; ratio of two levels | gain is one number | two output curves | - |
| f timing | How many rows? | rare faults: count events, record the largest | the mean is the best summary | probability against rows | - |
| g waiting | When is it steady? | last change times a factor of the time constant | three equal readings | rising curve | - |
| h instrument | Can the instrument have the fault too? | an instrument inside the part repeats its error | the monitor is the most direct | circuit of loop and monitor | temperature coefficient |
| i answer | | | halve the limit; repeat | warm-up curves with four readings | - |
| j supplementary: other tests | | | | table | |
| k supplementary: the sheet | Can a second person repeat it? | | | sheet | |

Ways in, in order: picture; counting money of errors; two heaps; a procedure that gives a wrong sign; a safe low-level test; probability; everyday waiting; history (Hubble); people.

## Knowledge inventory

| Old item | Kind | New home |
|---|---|---|
| parts of a test (quantity, condition, limit, procedure) | method | a, k |
| acceptance limit and guard band | result | chapter 57; used in d, e, i |
| budget by root of squares; equal and cost-optimal shares | derivation | b; the cost optimum is dropped (cost numbers were invented) |
| field map from phase, homogeneity | method | j; method belongs to 27 |
| drift, persistent mode, stray field | limits | j (numbers from 20, 22, 23) |
| gradient linearity, calibration, eddy currents, slew | method | c, i, j (methods: 29, 31, 45) |
| S11, Q ratio, B1 by double angle, noise figure, amplifier compression | method | e, j (32 to 35) |
| clock, jitter, receiver range | method | f, j (36, 38, 39) |
| steady state by three readings | procedure | g, corrected |
| record, versions, repair record | procedure | k; the rest belongs to 56 and 61 |
| state of the art (7 T, portable, gradient inserts) | news | dropped: other chapters own it |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| three readings 60 s apart within 0.2 C prove a steady state | with a time constant of 4470 s up to 7.4 K may still come | remaining change = last change / (e^(interval/tau) - 1) | derivation, ch26 |
| guard band is the zone L-U < x <= L+U | it is the distance of the demand limit and the acceptance limit | as in chapter 57 | JCGM 106, ILAC-G8 |
| limits 0.5, 0.6 mm ... "from the budget" | invented; not equal to the shares that the program prints | limits follow from 4 mm and the readout gradient | program |
| root of squares for all errors | assumes independent random errors | signed sum; probability with a common cause printed | program |
| the clock is the common cause of gradient calibration and drift | not a cause of gradient amplitude | common causes: warming, one instrument | ch57 |
| 0.5 dB compression gives 95.3 degrees | compression lowers the angle | 163 instead of 180 degrees in the worked fault | program |
| 5 ppm on 40 cm, 0.1 ppm/h ... | no origin | from chapters 20, 22 by name | handover |
| 5 gauss line as safety line | 0.9 mT line is the present one | both named with place | ch22 |
| linearity error divided by local radius in code, by largest place in the formula | two definitions | one definition: error of a stated length | - |
| a fitted eddy amplitude is judged | the residue during imaging matters | condition in table j | ch31, ch45 |

The old programs were run once: all six run and print PASS; none contains a faulty part.

## Programs, and the second route
`machine.py` (story: image reconstruction against two points; heat by hand), `limits.py` (budget: sampling against exact values; coil from the wires of chapter 29; magnet, transmitter, rows, waiting: hand values).

## Symbols
$a_i$ limit of one part (mm); $D$ demand; $G$ gradient; $\Delta B$; $R_s$ current-sense resistor; $\alpha$ temperature coefficient; $\tau$ time constant; $\Delta t$ interval; $r$ ratio of two levels; $p$, $n$ probability and count; $u$ standard uncertainty.

## Not done, and why
- No measurement on hardware. Tests of the 3 T magnet only on paper (table j).
- No full acceptance values for 3 T: they belong to the owner chapters or the manufacturer.
- Cost-optimal division of a budget: no real costs known.
- Title: the words «معیار قبول/رد» are not settled; proposed title in the report.
