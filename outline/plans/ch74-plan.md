# Chapter 74: plan

## The chapter in four lines
- Opening puzzle: four series (372 s) do not fit into 330 s. Which one can go without losing the answer to «which cause has this spot», and how does one know before the patient lies down?
- The fact that decides it: a series is needed only if without it two rival causes look the same in all remaining pictures (lesson a); the b = 0 picture already carries T2 weighting (lesson c).
- The answer on the last page: the T2-weighted series (highest contrast-to-noise ratio, nicest picture). 316 s, smallest margin unchanged 1.24; without diffusion, T2* or FLAIR a pair is lost.
- What later chapters need: handover of ch74 (times, margin, phase bandwidth of the diffusion series).

## Items of the book plan

| Item | Lesson |
|---|---|
| Survey clinical protocols and basic image interpretation | a–g, i, j |
| Understand what radiologists need from the system | a, f, h |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a | How does a question become a list of pictures? | Rivals, size, place; the rule of the needed series | «MRI of the head» is a question | tables | پروتکل بالینی، سری، تشخیص افتراقی، ایسکمی |
| b | What does a bright spot say? | Three causes, one brightness | bright = diseased | spots 3×3 | – |
| c | Why is much diffusion bright? | T2 part times diffusion part; the map removes T2 | bright = restricted | shine | ادم سیتوتوکسیک/وازوژنیک، اثر T2 |
| d | Where does fresh blood show? | Only T2* in the worst case; no dates | blood is visible everywhere | table | – |
| e | What does a minute buy? | noise, detail, coverage or a rival; order | shorten everything, done | budget | – |
| f | How small a spot? | dilution in the slice, ideal ratio, false spots | pixel size | detail | – |
| g | Does the spot mean disease? | prior probability; a negative answer is not zero | sensitivity = probability | prior | شیوع، ارزش اخباری منفی، یافته اتفاقی |
| h | What is asked of the machine? | question moves, settings do not | copy the file | shift | پرتودرمانی |
| i | Opening answer | – | – | reveal | – |
| j (supplementary) | Other organs | shortening is a tested hypothesis | – | tables | MRI دوپارامتری، پروتکل کوتاه‌شده |

## Knowledge inventory

| Old item | Kind | New home |
|---|---|---|
| T1/T2/PD weighting, signal formulas, CNR optimum, Ernst angle | derivation | duplicate of 16 |
| recognizing the weighting | result | b, corrected |
| tissue table | data | duplicate of 12, 16 |
| SNR against voxel, time, bandwidth, field | result | duplicate of 11, 13; use in e, f |
| scan time and slice count | result | duplicate of 16; e |
| parallel imaging against averaging | result | duplicate of 18 |
| brain, stroke protocol, FLAIR, SWI, DWI/ADC | data | b, c, d, i |
| haemorrhage table | data | d, without dates |
| spine, joint, liver, bile ducts, heart, vessels | data | j, table |
| prostate, breast | data | j, two trials |
| late enhancement window | result | j |
| extracellular volume | derivation | example m |
| fat suppression, STIR | result | duplicate of 16; h |
| contrast agents, dose, safety | data | duplicate of 16, 63; iron oxide in d; no dose given |
| artefacts | data | duplicate of 45 |
| Rose criterion, contrast-detail | result | f, derivation 1 |
| sensitivity, specificity, predictive value | derivation | g, derivation 2 |
| repeatability of D | data | duplicate of 57; 8 % in c |
| geometry, radiotherapy, MR-only | result | h |
| naming, DICOM, structured report | data | h; duplicate of 43 |
| protocol transfer between fields | result | h |
| low field, learned reconstruction, 7 T | data | j; duplicate of 47, 76, 77 |
| SAR | result | duplicate of 14, 37 |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| white CSF means T2 «or FLAIR» | CSF is dark in FLAIR | both dark-fluid cases named | ch16, computed |
| white matter T1 560 and 729 ms, others | differ from the book's table | 650, 840 | facts/physics-clinical |
| D = 1.2 is healthy brain | healthy white matter about 0.70 | 0.70; 1.2 is oedema-like | ch17, hagen2007edema |
| diffusion image changes first and settles stroke | negative in 16 % (10–24 %) of 16268 patients | g | alkhiri2024negative |
| bright on diffusion = restricted | T2 part | c | burdette1999shine, computed |
| blood table used as a clock | no clear relation to age in 82 haematomas | table without dates | alemany2004hematoma |
| Rose criterion per pixel | area is missing | ideal ratio | burgess1999rose, derived |
| best contrast-to-noise at another echo time than best contrast, at constant noise | identical when noise is constant | dropped | derived |
| linear agents restricted by EMA and FDA | only the European decision was confirmed | left to ch16 | – |
| normal extracellular volume 25–28 % | no source opened | no normal value | – |
| brain protocol from 10 to 5 minutes by learned reconstruction | unsourced | one knee study with its population | johnson2023knee |
| fat shift 3.5 ppm, 220 Hz | book value 3.4 ppm, 217 Hz | 434 Hz at 3 T | ch16 |

## Sources: read in full or not
Full text: wardlaw2013strive, qiba2024adc (opened for ch17/57), kramer2020cmr (ch73). All other clinical studies: abstract only.

## Programs, and the second route
`companion/ch74/clinic.py`; tests: signals against ch16, noise of the map by drawing, ball volume, threshold by drawing, predictive value by counting, shift by a Fourier transform, twins by a direct judge.

## Symbols
H, F, W, B, P: healthy tissue and four rivals (only here). π prior probability (ch06), s_e, s_p; d' ideal ratio; a_i share of voxel i; d shift (h) and ball diameter (derivation 1), each defined where used.

## Not done, and why
No picture of a person, no diagnosis, no dose. TG-284 report and the breast, prostate and stroke studies: abstract only. Ranges of the rivals are assumptions of the exercise, tested in lesson i.

## Corrected in round two

| Old statement (round one) | What was wrong | New statement | Source |
|---|---|---|---|
| Ferumoxytol in MRI is outside the label | out of date | one product approved in October 2025 for the brain in adults with malignant tumour | openFDA label, NDA 219868 |
| Filled fraction of the voxel 0.17, 0.28, 0.42, 0.83 | raster too coarse, more than geometry allows | 0.18, 0.29, 0.39, 0.80 | exact chords, `clinic.py` |
| Liver base series without T2 | T2 is required, diffusion optional | row corrected | LI-RADS v2018, ch. 12 |
| Three series show every pair | healthy tissue was a point | T2 adds no pair in the model; healthy scatter loses H-F with three and four | `refined()` in `clinic.py` |
| Real protocols not named | reader could think T2 is superfluous | a typical brain protocol keeps T2 | ACR brain parameter 2024 |
| 16 % without a lesion in diffusion | includes studies of mild stroke only | 11 to 16 % | Alkhiri 2024, full text |
