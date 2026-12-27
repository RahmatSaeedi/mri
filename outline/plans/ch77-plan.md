# Chapter 77: plan

Title proposed: «مرزهای MRI تا پایان ۲۰۲۶: سنجیدن پنج ادعا و انتخاب گام بعدی»

## The chapter in four lines
- Opening: five dated sheets (11.7 T images, 500 mT/m head gradient, 3 T with 7 litres of helium, 64 mT "approaching 1.5 T", one model for 52 diagnoses). **For what, and under which condition, does each claim hold, which evidence is missing, and for which evidence should the group spend 30 000 EUR and six months?**
- Deciding facts: 36 of 79 lesions against 115 of 125 patients (d); noise removal does not raise the limit of the raw data (e); test on the same hospital or on sick persons only (f).
- Answer: each claim holds for a narrower sentence. The group can supply only one missing evidence: a blinded test with hidden spots in a phantom, 240 + 60 scans, 22 000 EUR, rule written before.
- For the coordinator: `spot_test_scans`, `spot_test_cost`, `hours_at_3T` in companion/ch77/expected/handover.json.

## Lessons
| label | one idea | natural wrong guess | picture |
|:--|:--|:--|:--|
| a-sheet | four questions for one claim (helium) | the name of the product is the result | table |
| b-field | equal picture at 3 T needs 39 times the time; fluctuation of the body is another limit | more field, always more | ratio in time against ratio of the image |
| c-gradient | short echo is the gain; diameter falls with the root of G | 500 mT/m resolves 1 micrometre | echo time against b |
| d-weak | counting patients and counting lesions answer different questions | 92 % is 92 % of what 1.5 T sees | one lesion on two grids |
| e-noise | the limit is in the raw data (hardest picture) | less noise, more found | three pictures of one acquisition |
| f-model | unseen place, healthy persons, simple competitor | bigger model, better on every task | table |
| g-stage | from the first picture to daily use | 20 persons without harm = safe | table |
| h-answer | sentence, missing evidence, who can supply it, money | | table |
| i-next | after the book | | table |

## Inventory of the old chapter
Kept (shorter): signal with field, time and voxel (b), portrait of 7 to 14 T (b, g), short echo with strong gradients (c), pulsed diffusion weight (c, derivations), nerve limit (c, reference), helium (a), weak field and its levers (d, e), foundation models and their tests (f), change after permission (f, reference to 75), roadmap (g, i), open projects (i, appendix D).
Elsewhere, not repeated: scaling of signal and absorbed power, wavelength (32, 33, 37), relaxation with field (12), b value (17), rheobase and PNS (15, 29, 63), parallel transmission (33), interference cancelling (53), Carnot (10, 25), low-field magnets (26, 50 to 55), self-supervised training (47, 49).
Out: "diminishing returns" model with invented constants; table of levers x80 (AI counted as signal); homogeneous coefficient "CV < 15 %"; scaling law of models; machines with years as facts.

## Corrected (old → now)
| old | now | source |
|:--|:--|:--|
| Iseult: tens of tons, about 1000 A, "megajoule", fraction of a ppm | not repeated; right values stand in 20 to 22 | boulant2023commissioning |
| low-helium 3 T already sold | submitted, sold nowhere on 17 Nov 2026 | philips2026horizon |
| signal strictly proportional to B0 | two routes to "hours": exponent 1 gives 1.1 h, the published voxels 2.8 h | boulant2024iseult |
| neural network restores the ratio by 3 to 5, counted like signal | the limit of the raw data stays; the reader may come nearer to it | spots() |
| foundation models: definition and promise only | three works with training, test, competitor | lyu2026prima, tak2026brainiac, falconnier2026benchmark |
| 64 mT "enough for the clinic" | 115 of 125 patients, 36 of 79 lesions | mechtler2026portable, ueffing2026posterior |
| no 14 T | under construction, somebody's plan with date | radboud2026magnet14t |
| implants at low field "practically free of risk" | out | |
| 510(k) called approval | permission to market by 510(k) | |

## Programs, second route
claims.py; tests add up the gradient waveform, simulate the fluctuation, the paired test and several lesions, solve the interval by its own equation.

## Not done
No own measurement; the test is planned, not carried out. No price of the four other missing evidences was found. No published test with hidden spots at 64 mT was looked for systematically.
