# Chapter 45: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a simulated belly slice at 3 T shows three equal bright spots A, B, C in the liver. Which of them is in the body at the place where the picture shows it, and which experiments show this?
- The fact that decides it, and the lesson where the reader meets it: an error that changes periodically from row to row makes copies at a distance fixed by the repetition time (b, c); an error that grows along the readout moves the signal by a distance fixed by the bandwidth (e). Both follow the axes of the scan, the body does not.
- The answer on the last page: A is real and in its place; B is a ghost of the beating vessel, 30.7 mm above it; C is real fat, but 8.7 mm to the right of the place in the picture. Swapping the axes moves B by (+42.2, -30.7) mm and C by (+8.7, -8.7) mm and leaves A.
- What later chapters need: `head_epi_phase_bandwidth`, `head_epi_shift_150hz`, `vessel_ghost_shift`, `fat_shift_100hz_per_pixel`, `spiral_base_frequencies`.
- Newness: 36, 38, 43, 44 open with a machine, clock, file or raw data; none with a correct-looking image and three competing causes.

What a newcomer believes: an artifact is a picture to memorise, or a defect of the machine. Opposite: it is a wrong phase or amplitude at a known place of k-space, and the machine can be faultless.

## Points of the task decided differently
- The scene is one image with THREE spots, not one pattern with three causes: each cause is then tested against the other two in the same experiment.
- "Three tests that separate the most causes" were computed: swapping the axes alone separates 9 of 10 pairs of causes (five causes that can make a round spot, one cause per spot); the pair fat/field stays; swap + fat-selective pulse separates all 10. TR and bandwidth add no pair, they check the size. This is printed as found.

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-rows | What does an error in the rows do? | constant: nothing; linear: shift; changing: copies | every phase error spoils the picture | rows |
| b-ghost | Where do the copies stand, how strong? | cycles per row x field of view; half the swing | stronger error, larger distance | eight, nyquist |
| c-breath | What do pulse and breathing copy? | brightness copies the body, movement copies the edges | ghosts along the movement | breath |
| d-move | What can be repaired afterwards? | shift = phase, turn = place in k-space, out of the slice = other data | every movement with one phase | head |
| e-readout | Error along the readout? | shift = df / bandwidth per pixel | fat is a fault of the magnet | readout |
| f-epi | Same field, other axis? | slow axis: bandwidth per pixel 30 Hz | more bandwidth per sample cures it | epi |
| g-added | Error not multiplied but added; errors between slices | place in the data gives shape in the image | | added |
| h-bench | The bench magnet with a field map | moved signal can be put back, pressed signal cannot be separated | correct always | bench |
| i-invent | How is an invention seen? | calculate the data back from the corrected image | sharp = right | table |
| j-answer | The answer | plan of experiments | more tests = more certain | tests, answer |
| k-spiral (supplementary) | Error in all directions | blur; conjugate phase; few base frequencies | | spiral |

## Promises of other chapters and where they are kept

| Chapter | Promise | Kept in |
|---|---|---|
| 04-c | moved object: magnitude of the data the same, only phases change | a, d |
| 08-e, 08-j | field near air; uniform eddy field, corrected in reconstruction | f |
| 11-i, 13-i, 16 | fat shown displaced | e |
| 13-c | violated assumptions: movement, df, decay, nonlinear gradient, concomitant | table in j; e, h |
| 13-j, 15-g, 39-f | odd and even rows; phase that alternates between two values | b |
| 39-h | movement and the trigger, trigger at the wrong time | c |
| 16-z, 17-z, 27-z, 30-z | correction in the image, distortion | d, f, h, i |
| 19-i, 19-z, 29-l | the bench machine: field error, concomitant field | h |
| 29-b, 29-z, 30-e | concomitant 575 Hz; coil 1 mm off centre | h |
| 44 | decay in the readout, field error, gradient delay, movement | e, f, h, b, d |

## Corrected

| Old text | Wrong | New | Source |
|---|---|---|---|
| fat 3.5 ppm, 440 to 447 Hz at 3 T | book value 3.4 ppm | 434 Hz | `facts/physics-clinical.md` |
| lab program, movement | the phase is applied to COLUMNS while the other parts take axis 0 as phase direction: the ghosts come out along the readout | rows; test of the place | old program run and read |
| lab program, N/2 ghost | phase only on every second line, i.e. +-phi/2, printed beside the formula for +-phi | +-a: cos a, sin a | derivation, `a_rows` |
| "first-order phase moves the ghost along the readout" | a delay weights the two copies with cos and sin of the place; nothing is moved | text of b, chapter 15 | derivation |
| ghost distance kappa FOV | without folding for more than half a cycle per row | wrapped formula and table | `b_eight` |
| 0.8 ms line time, 15.4 pixels | other sequence than the book's | 0.52 ms, 30.05 Hz/pixel, 5.0 pixels | chapter 15 |
| decay in the readout "blurs" | 10 ms readout: width 1.21 to 1.41 pixel at T2* = 5 ms; 1.22 at 20 ms | numbers printed | `e_readout` |
| conjugate phase "corrects" the field | the simple sum lacks the density factor: EPI, front of the head 40 % none, 76 % simple sum, 15 % times 1 + du/dy; spiral near the sinus 25 % becomes 71 % | both cases | `g_epi`, `k_spiral` |
| IDEAL sqrt 3, PDFF against biopsy, camera accuracy, "gold standard", product and clearance list | no source opened | removed | |
| navigator 1 s is enough for 0.5 Hz | exactly at the limit | removed; example 1 instead | chapter 4 |

## Knowledge inventory

| Item in the old chapter | New home, or duplicate of |
|---|---|
| framework: error in k-space to image | a, table j |
| language of artifacts, budget table | table of a, filled in b to g |
| periodic movement, Jacobi-Anger | b, c, derivation 2 |
| hierarchy of movement correction | c, d |
| rotation theorem | d, derivation 3 |
| navigator rate | duplicate of 17; named in d |
| aliasing | duplicate of 4, 13; trap in j |
| EPI N/2 ghost, reference rows | b |
| shift, EPI distortion, T2* loss | e, f |
| metal, VAT, SEMAC, MAVRIC | 73; one paragraph in f |
| field map, opposite traversal | f, h |
| conjugate phase, multifrequency | k |
| bSSFP bands | duplicate of 16; row in j |
| chemical shift, first and second order | e |
| Dixon, IDEAL | 16; named in e |
| Gibbs, sub-voxel shifts | 44; row in j |
| spike, zipper, quadrature | g; quadrature 36 |
| gradient calibration, GIRF | 15, 29, 47 |
| cross-talk | g |
| budget table | table in i |
| state of the art | i |
| troubleshooting table | table j |
| lab code | tools |
| exercises | 10 kept or rewritten |

## Symbols
$n$ row, $N$ rows, $T_R$, $f_m$ rate of the movement or pulse, $a$ half swing, $\Delta f$, $B_p$ bandwidth per pixel, $T_L$ time between rows of an echo-planar readout, $u$ displacement in pixels, $R$ acceleration.

## Not done
No measurement: no image of a real person or of the bench machine. Metal (73), parallel imaging artifacts (46), learned and model-based correction (47, 48), acceptance (57).
