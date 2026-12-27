# Chapter 59: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: two closed receive-and-reconstruct packages for the bench machine, same coil, same phantom, same time. On the group's sheet of five image tests B wins every row and is the only one inside all limits, yet a disc of 6 mm that is 12 % weaker is seen in A and not in B. Which package may be accepted, which printed number misled, which test would have shown it?
- The fact that decides it: a printed ratio belongs to one pixel and one contrast. B averages similar neighbours (window 9 x 9, step 0.25): noise of a pixel falls ninefold, strong edges stay, a weak disc is averaged away.
- The answer on the last page: neither on this sheet. B does not meet the need (13 of 100). A fails a row that was copied from another programme; the row is not dropped, a separately measured brightness map is added, the need gets its own row BEFORE new data, and A with the map meets the new sheet (99 of 100 in new pictures).
- What later chapters need: handover `ch59` (package_*_ratio, package_*_found, disc_contrast, disc_diameter).

## Items of the book plan

| Item | Lesson |
|---|---|
| Measure SNR/CNR, resolution, geometric accuracy/distortion, ghosting, stability | a, b, c, d, e, f, g; stability: k with pointer to 57 and 60 |
| Run acceptance and performance protocols | h, i, j, k |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a ratio | Is 66 better than 40? | a ratio has conditions; compare at one voxel and one time | higher is better | table | - |
| b grain | Can two pictures with ratio 25 differ? | the ratio of one pixel says nothing about the mean of a disc | equal ratio, equal sight | two images; noise against region | noise texture |
| c sharp | Is the pixel the resolution? | edge response; lines depend on where they lie | smaller pixel, sharper | the same lines at two places | - |
| d shape | Is the diameter enough? | errors of equal sign at both ends do not change a length | right diameter, right shape | five points, two polarities | - |
| e ghost | How much ghost is in a dark corner? | magnitude noise has a floor; subtract mean squares | subtract the means | regions around the phantom | - |
| f even | What does 98 % evenness say? | noise lowers it, correction hides the coil | even picture, good coil | signal, noise, ratio before and after | PIU |
| g weak | "I can see it": how sure? | known chance level, pictures without disc, rule before | ask a good observer | guesses histogram | forced choice, low-contrast detectability |
| h many | Ten tests at 5 %: how many good machines fail? | false rejections add up; repeats until pass undo a limit | one good image is acceptance | curve | - |
| i answer | | | "B, by the rule" / "drop the row" | found against contrast | - |
| j supplementary | 3 T magnet on paper | each demand has a test and a condition | | table | - |
| k supplementary | which tests are missing, what published protocols ask | | | table | - |

Ways in, in order: two price tags; two pictures; a wrong belief; five points; a dark corner; a compliment; a coin; ten tests; the group.
Hardest picture: b (same disc, same printed ratio, other grain).

## Knowledge inventory

| Old item | Kind | New home |
|---|---|---|
| SNR, single image and two image methods, factors 0.655 and 1.253 | formula | taught in 6 and 57: used, not repeated; the false reasoning on eight channels is dropped (ch. 34, 57) |
| SNR against voxel, time, bandwidth; efficiency | formula | a |
| CNR | formula | g (depth against noise of the mean) |
| MTF, edge response, Hann 1.8 px | method | c; corrected 1.21 / 2.00 px (ch. 44) |
| Geometry: ACR 2 mm, bandwidth change | method | d, k; ACR is 3 mm for the large phantom since 2022 |
| Ghost ratio, formula, limit 2.5 % | method | e; k gives 3.0 % (ACR 2022) |
| PIU | method | f |
| Low-contrast detectability, Rose | method | b, g |
| Stability, drift, Cpk with five values, 32 ppm | method | 57, 60; Cpk claim dropped: five values cannot support it |
| Table of clinical and low-field machines; Connectome "five times" | numbers | dropped: other chapters (20, 29, 68) |
| Acceptance flow, sheet | method | h, i; sheet form is in 58 |
| Magnet acceptance | list | j |
| AI and denoising in tests | text | i, box with two opened papers |
| Python program | code | rebuilt: old program never made an image from k-space, read the edge from the noise-free object, used percentiles for PIU |

## Terms

| New word | First needed in | Simple explanation | What it is confused with |
|---|---|---|---|
| دانه‌بندی نوفه (noise texture) | b | size of the blotches that noise makes | بافت (tissue) |
| انتخاب اجباری (forced choice) | g | the observer must choose one of several places | yes/no answer |
| درصد یکنواختی تصویر (PIU) | f | from brightest and darkest small region | homogeneity of the field |
| تشخیص‌پذیری جزء کم‌کنتراست | g | smallest disc found by a fixed rule | sharpness |

## Check against neighbours

| Number or concept | Where it already stands | Here |
|---|---|---|
| noise 0.04 per part | ch44 `bench_noise_pixel_lines` | read by name |
| 1.21 and 2.00 px | ch44 | quoted |
| insertion of a disc, limit from empty pictures | ch46 i | used, not taught |
| reversed readout | ch45, ch58 | one table, other question (length against place) |
| two-image method, acceptance limit | ch57 | used |
| magnet demands | ch20, 22, 24, 25 | table j |

## Sources

| Fact | Value | Source opened | Condition |
|---|---|---|---|
| AAPM 100 | PIU 90 % at 2 T or less, ghost 1 % recommended, distortion 2 % | full text | 2010, clinical |
| ACR 2022 | 3 mm, 1.0 mm, 5.0 +- 0.7 mm, 87.5 %, 3.0 %, spokes | fact table, reference exists | accreditation, not acceptance |
| NEMA MS 3 | report evenness with and without correction | full text R2014 | method, no limit |
| Tan 2024 | SNR 45.7 against 25.2, spokes 1.4 against 7.6 | full text | digital phantom, one network |
| Yu 2026 | AUC falls about 25 % at 4 mm | arXiv v3 | synthetic data |
