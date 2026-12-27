# Chapter 57: plan

New title: «اندازه‌گیری دستگاه: ابزارها، عدم قطعیت و تصمیم». The old title was a list of instruments; the chapter answers how far a result may be believed.

## The chapter in four lines
- Opening puzzle: one uniform bottle, 100 simulated images of the bench machine. The difference of two images in 400 pixels gives SNR 99 (+-3.5 %); one pixel followed through 100 images gives 51 (+-7 %). Both methods are sound in chapter 6 and agree within 2.7 % on average in a published comparison. The demand is at least 80. ONE quantity: the signal-to-noise ratio, and whether the demand is met.
- The fact that decides it: a factor shared by all pixels of one image has a standard deviation of zero inside a difference of two images (i-region); the mean of n independent pixels fluctuates with 1/sqrt(n), a shared factor does not (b-budget: common part).
- Answer: both are right, for two measurands. Third measurement, from the same images: the mean of 400 pixels fluctuates 1.70 %, not 0.10 %. Inside one image 99 (accepted: at least 86); from image to image 51 (not accepted). Division by the reference tube of the same image gives 99.6 (+-7 %, two doubts 86 to 114: accepted).
- Published: snr_two_images, snr_pixel_series, region_fluctuation, snr_with_reference_tube, snr_limit, snr_acceptance_limit, plan_order.

Contradiction to the coordinator's candidates: probe loading and current sensor against coil were considered. Loading is a lesson (e-probe); the current sensor is answered in chapter 31. The image puzzle needs no new hardware, its third measurement costs nothing, and it destroys a method the reader trusts from chapter 6.

Rivals, each excluded by a number: chance (51 is 48 below 99, together about 5 uncertainty units of 3.5 and 3.6: more than 9); trend (removed: 51.1); bad pixel (nine others: 42 to 55); forgotten 0.655 (background method, corrected: 98); lucky pair (50 pairs: mean 100); temperature (1.73 % needs 5 K, back and forth between images); position shift (a uniform interior does not change with a shift of a fraction of a pixel).

## Newcomer's wrong beliefs and where each fails
last digit = accuracy (a); averaging removes every error (a, j); expensive instrument answers every question (d, j); an instrument only looks (e); a calibrated instrument gives a right result (b, f).

## Items of the book plan
| Item | Lesson |
|---|---|
| b1 oscilloscopes, analysers, field cameras, phantoms | d, e, f, g, h, i, k |
| b2 measurement strategy with uncertainty | a, b, c, j, l |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-word | How many ohms is the coil? | a wrong measurand is not cured by repetition | 100 readings are enough | running mean settles beside the value | measurand |
| b-budget | How well is 0.66 W known? | convert each doubt to the result, then add with signs | doubts add plainly | bars | measurement uncertainty, coverage factor |
| c-limit | Is 82 at least 80? | the guard band moves risk to the maker | yes, 82 > 80 | acceptance curves | guard band |
| d-scope | Is the height on the screen the voltage? | bandwidth, rate and memory each hide something | 100 MHz is enough for 128 MHz, almost | response | rise time |
| e-probe | Who moved the resonance? | the instrument is a part of the circuit; add a second one | a 10 Mohm probe changes nothing | line of 1/f^2 | – |
| f-plane | Where is the reflection measured? | a reading holds at one plane | a small reflection is a good coil | cable and planes | reference plane |
| g-spectrum | Why does the noise change with a knob? | line stays, noise follows the width | noise has one height | two spectra | spectrum analyzer, RBW |
| h-phantom | Is water always the same water? | the phantom is half of the measurement | a bottle is a bottle | drawing | – |
| i-region | What does a difference of images not see? | what is shared cancels | difference shows all noise | two pairs of pixels | – |
| j-answer | Which of the two? | two measurands, one curve | the longer series is right | trace and curve | region-size test |
| k-field (suppl.) | Current or field? | the probe adds what comes after the current | – | table | – |
| l-plan (suppl.) | In which order? | the question first, the instrument fourth | start with the instrument | table | metrological traceability |

Ways in, in order: a reading, a calculation of a power, a decision, a wave on a screen, a frequency that moves, a good report of a bad coil, a knob, a bottle, four pixels, the answer.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| bandwidth, rise time 0.35/B | d, derivations |
| sampling, aliasing, memory | d (aliasing itself: chapter 4) |
| probe loading, ground lead | e |
| differential and high-voltage probes | e (safety box) |
| S-parameters, matching, Q | chapter 32; exercise 5 |
| one-port calibration, reference plane | f, derivations |
| spectrum analyser, RBW, noise reading | g |
| noise figure, Y factor | chapter 34; example 2 |
| field camera, GIRF | k; chapters 27 and 31 |
| phantoms, relaxation, temperature | h |
| SNR methods, magnitude noise | i; chapter 6 |
| uncertainty budget, types A and B | b |
| guard band, test uncertainty ratio | c |
| calibration, traceability | l |
| test plan | l; parts chapter 58, machine 59, periodic 60 |
| state of the art, product names | dropped, no opened source |

## Corrected
| Old statement | What is wrong | New | Source |
|---|---|---|---|
| difference of two images has sqrt2 times the variance | variance doubles, s.d. grows by sqrt2 | i | test |
| two-image method is free of assumptions | blind to a factor shared by an image | i, j | weisskoff1996stability, test |
| more averaging, more accuracy | only for the independent part | a, b | test |
| ratio 4:1 as a law | rule of thumb; meaning differs between texts | c | jcgm106_2012 |
| temperature 1 to 2 % per degree for every phantom | sign and size depend on the salt | h | martin2023phantom |
| list of uncertainty documents | JCGM 100 has Amendment 1:2026 | data section | jcgm100_2008 |

## Programs, and the second route
series.py (story), measure.py (lessons). test_ch57.py: simulated chi distribution against the normal limit curve, simulated filter against the one-pole formula, transmission-line formula against the reflection route, summed sphere against the droplet formula, Monte Carlo against the budget, subtraction of the common part against the difference method.

## Symbols
$u$ standard uncertainty, $k$ coverage factor (local; k-space is not used here), $c_i$ sensitivity, $\sigma$ scatter, $b$ common part, $\lambda$ common relative factor of an image, $n$ number of pixels or readings, $B$ bandwidth in d and g only, $\Gamma$ reflection, $D,T,S$ errors of the analyser.

## Not done, and why
Nothing was measured: the machine is not built. NEMA MS 1 was not opened (the shop refused automated reading), so no edition is quoted. IEC 62464-1 is sold; only its catalogue record was known to the book.

## After round one (2026-12-24)
Title and lesson headings changed after the rulings. The common factor now multiplies signal and noise, so the first method gives 100 (100.2), not 99. Names: image SNR and temporal SNR (signal to fluctuation in time). The tube is accepted on the next series (102.3), not on the one where it was found (99.6). Numbers above this section are those of the first version.
