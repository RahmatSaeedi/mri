# Plan of chapter 55: from finished parts to the first signal

Title: «اولین سیگنال: از بخش‌های آزموده تا تصویر فانتوم» (old: «یکپارچه‌سازی سامانه: گرفتن «اولین سیگنال» و عیب‌یابی کل زنجیره»).

## Opening question and answer
Every part passed its own test. At 2.1289 MHz a narrow peak stands at -2.47 kHz. It vanishes with the bottle and returns with it, but 64 averages lower it with the noise, and it is far smaller than calculated.
**Is it the water? Which one test, chosen before switching on, tells it, and where is the water?**
Answer (last main lesson): no. Change only the pulse (its phase turned from record to record, or its voltage zero): the peak does not follow. It is the fifth harmonic of the supply converter, brought in by the thermometer cable, which left with the bottle. The water stands 30.6 kHz lower: the mean field of the magnet is 49.3 mT, inside the batch range of chapter 26, and the sheet did not print it.

## Wrong beliefs and where they meet their number
| belief | lesson |
|---|---|
| all parts passed, so the whole works | c (two numbers that never met: field and reference) |
| no signal = broken receiver | d (noise at the expected height clears the receiver) |
| more power or averages help | f (missing factor larger than 650; 100 averages give 10) |
| a peak is the water | e |
| switch on everything, then look | b |

## Lessons
| file | question | idea | figure | guess |
|---|---|---|---|---|
| a-expect | how large must the signal be? | write the number at each point before switching on | chain | yes |
| b-order | what is connected first? | each step uses only what is proved | order | no |
| c-interface | what does a sheet of a part not say? | an interface is also a number handed over | window | yes |
| d-noise | what can be proved without water? | noise and a small loop test both halves | noise | no |
| e-peak | who made the peak? | change only the cause you claim | sources, phases | yes |
| f-halving | which test first? | missing factor removes suspects; then halve, weighted by time | faults | yes |
| g-search | how wide and with which pulse? | width from the spread, step from the pulse and filter | search | no |
| h-ladder | what does each success prove? | five successes, five different proofs; 270 degrees | flip, echo | yes |
| i-answer | the evening again | measured chain, water found, first picture | answer | no |
| j-notes (supplementary) | what does the next person need? published first signals | two numbers, one change, one conclusion | none | no |

## Inventory of the old chapter
| old item | new home |
|---|---|
| matrix of interfaces | c (bench numbers) |
| 66 pairs with p = 0.05 | removed: independence and p invented |
| level budget kW to uV | a (bench numbers) |
| phase jitter, star ground, clocks | c in one row each; theory in 38, 52, 54 |
| 13-step order, gates | b |
| transmitter on dummy load, tuning, isolation | b, c; theory 32, 33, 35 |
| Johnson noise, Friis, Y factor | d in one paragraph; theory 34, 36 |
| frequency sweep, step, Lorentz line | g; line width in 12 |
| flip calibration, saturation | h, exercise; 41 |
| delay phase, echo, T2 decay | h |
| drift, lock | c, i; 27 and 41 |
| projection, scale, sign | h |
| eddy currents, pre-emphasis | pointer to 29 and 45 |
| first picture, Rayleigh noise | h, i; 44 |
| PyPulseq FID and GRE code | removed: chapters 19 and 42 carry tested sequences |
| halving "3 tests for 8" | f |
| feedback loops opened before halving | f |
| symptom table | f (calculated), closing table |
| two narrative cases | replaced by the scene and two worked examples |
| runbook, records | j; quality system in 56 |
| state of 2023 to 2026 | j, only opened sources |
| judge hardware with plain Fourier reconstruction | h |

## Corrected
| old statement | what is wrong | new | source |
|---|---|---|---|
| 66 interfaces, 5 % each: failure almost certain | invented probability, independence assumed | two parts within tolerance agree to 1.4 %, one record sees 52 % of the range | ch26, program |
| magnet -0.1 %/K | bench material -0.12 %/K | -2555 Hz/K | ch26 |
| largest FID at 35 degrees taken as 90 | saturated repetition | wait 5 T1, start from low voltage, test a third of the voltage | derivation |
| MRI4ALL: image "in a few days" | first image after a break of two weeks | hackathon in October, image in early November 2023 | page of the organizers |
| halving always gives log2 N | equal chance, yes/no, one steady fault | with chance and time; limits given | program |
| clinical kW to uV levels | not the bench | bench levels | ch33, 35, 36 |

## Rejected
- Offset of -12.8 kHz: the receive filter is flat to 14 kHz, the water would have been seen.
- Gradient heating as cause of the offset: exceeds the mean power allowed on the bench.
- Broken cable as hidden fault: found by the noise in one minute, no puzzle.
