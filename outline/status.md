# Status: the live state of the rewrite

Keep this file under about 150 lines; closed entries go to `outline/plans/chNN-log.md`.

## Next step (exact enough for someone with no memory of the work)

1. Ch 11 CLOSED 2026-12-24 (42 pages, `status: verified`). Ch 2 (43 pages), Ch 1 (51), Ch 7 (50) and Ch 12 (51; the target of 48 waived), Ch 22 (45), Ch 3 (44), Ch 4 (47), Ch 5 (43), Ch 8 (43), Ch 9 (41), Ch 13 (39), Ch 10 (42), Ch 6 (42), Ch 20 (38), Ch 32 (40) CLOSED (`python tools/close_chapter.py NN`).
   When a writer of wave 1 reports: `python tools/accept.py NN`, look at the sheets, three reviews with `outline/review-task.md` (writers: `outline/writer-task.md`; earlier prompts as for
   Ch 11: student sees page images only), rulings, round two by the same writer, close.
2. Facts files `outline/facts/*.md`: all four DONE 2026-12-24; shared values are in `outline/story.md`.
3. Correct the standard and the brief with what the pilot taught. Send the pilot PDF to the author. Do not wait.
4. Then the waves below, at most five writers at once.

## Waves (order of dependence)

| Wave | Chapters | Why here |
|---|---|---|
| 0 | 11 | pilot |
| 1 | 1, 2, 7, 12, 22 | mathematics and fields; Ch 22 publishes the clinical magnet; first engineering chapter tests the method |
| 2 | 3, 4, 5, 6, 8, 9, 10 | rest of volume 1 |
| 3 | 13 to 19 | volume 2 |
| 4 | 20, 21, 23 to 28 | volume 3 |
| 5 | 29 to 37 | volume 4 |
| 6 | 38 to 43, 44 to 49 | volumes 5, 6 |
| 7 | 50 to 61 | volumes 7, 8 |
| 8 | 62 to 72 | volumes 9, 10 |
| 9 | 73 to 77, appendices, preface, README, cover | volume 11 and the end |

## Chapters

States: draft (first draft, not touched), writing, review, round two, closed.

| Chapter | State | Waiting for |
|---|---|---|
| 1 to 46, 48, 50 to 70, 73 to 75 | verified | HTML check in the volume build |
| volume 1 | verified: reviews applied, Ch 1-10 accepted, PDF rebuilt (459 pages, no broken link, no lost character); left: foreword page, web and e-book in the last whole build | last wave |
| volume 2 | PDF built from Ch 11-19 (388 pages, no unresolved reference, no lost character, no overflow); empty page "پیش‌گفتار" and a one-line last page of contents to repair with the front matter; HTML open | HTML build |
| volume 7 | PDF built from Ch 50-56 (285 pages, no unresolved reference, no lost character); nearly empty page 7 (front matter); HTML open | HTML build |
| volume 3 | PDF built from Ch 20-28 (382 pages, no unresolved references, no lost characters; first and last pages viewed) | web edition; empty foreword page; rebuild at the end |
| volume 4 | PDF built from Ch 29-37 (372 pages, same result) | as volume 3 |
| volume 5 | PDF built from Ch 38-43 (242 pages, no unresolved reference, no lost character; first and last pages viewed) | as volume 3 |
| volume 9 | PDF built from Ch 62-66 (207 pages, no unresolved reference, no lost character; first and last pages viewed) | as volume 3 |
| 1 to 77 | closed | final builds |

## Carry list: corrections that other chapters must follow

| From | What changed (old, new) | Must follow | Done |
|---|---|---|---|
| decisions | firmware is «سفت‌افزار», not «میان‌افزار» | title of volume 5, title of Ch 39, README, index | |
| references | 14 institution authors had single braces and printed wrongly ("Food and Administration"); fixed 2026-12-24 | look at the printed source lists of 16, 20, 21, 28, 33, 34, 50 in the volume builds; always write institutions as `{{...}}` | |
| Ch 65 | people who cannot walk out; who does what if a person is pinned | 66 | done |
| Ch 67 terms | «رویه» for procedure in the whole book | «دستورکار» in 31, 35, 58, 64 | |
| Ch 56 terms | batch is «محموله», certificate of a batch «گواهی محموله» (50: «گواهی بسته», «هر بسته»); «شبه‌حادثه»; suppliers taught in 56 | 50, 61, 71, 72, 75 | |
| Ch 68 terms | «زمان ماندگاری» (hold time) against «زمان باقی‌مانده»; «تعویض پیش از خرابی»; «مهلت نشانه»; «پارامتر شکل»; tank at 70 per cent = 5.6 days | 69 to 72, 76 | |
| Ch 69 terms | «کمیت» against «خوانش»; «حد اقدام», «حد هشدار»; «هشدار بی‌دلیل»; «عامل زمینه‌ساز», «عامل آغازگر» («راه‌انداز» is the driver circuit) | 60, 68, 70 to 72 | |
| Ch 47 terms | table in `ch47-review-language.md`: «نمونه» only a recorded value, «تصویر مرجع», «جزء کاذب», «هدف آموزش», «لایه» against «دور»; the residual compared with the shape of a detail shows what the picture lacks | 48, 49, 72, 75, 77 | |
| Ch 74 terms | table in `ch74-review-language.md`: «لکه» in the model, «ضایعه» in a patient; «نتیجه مثبت»; «علامت» for a symptom; «ردیف» of a table; «تصویر با وزن $T_2$» | 75 to 77 | |
| Ch 20, 59 | second drift row since 2026-12-24: at most 1 ppm in a day at acceptance; 20 to be re-accepted in the last pass | 59, 60, 65 | |
| story | one clinical magnet: values from Ch 22 by name | 20, 21, 23, 24, 25, 59, 65 | |
| title | «پیشرفته» without ezafe mark in `_quarto.yml` | `cover/cover.tex`, rebuild the cover | |
| appendices | (coordinator) A: answers stand in each chapter, so A becomes a generated table "where are answers and programs"; B is written by `tools/gen_glossary.py` (run it at the end; never edit B); C and D: one writer; E, F, G: after 61, 72, 76 | end | |
| SNR and field | text W1 of `ch11-review-expert.md` (Le Ster 2022: exponent 1.94±0.16 against 2.13 in theory, centre of a sphere, coil at 3 T differed) and the two rules 7/4 and 1 | 32 | |
| Ch 11 | promises made there | 26 must state −0.12 % per °C; 32 the noise exponents; 14 slice selection; 36 the receiver | |
| draft of Ch 1 | the PDF bookmark of chapter 1 points to the page of the preface (same anchor name?) | look at it in the volume build | |
| Ch 22 | paragraphs of round two (limits, decision table) had no second language reading: read them in the pass on volume 3; load line limit 70 % and margin 1 K are the design limits for 21, 24; Jc assumption 3000 A/mm² (2500 gives 0.708) must stand in 21 | 21, 24 | |
| Ch 5 | heat equation with source for 24, 28, 30; platform with damping ratio 0.1 blocks floor vibration (2 % at 50 Hz) but amplifies it 5 times at 5 Hz: 30 must agree; 88 s discharge is too slow for protection: 24 | 24, 28, 30 | |
| Print, whole book | warning boxes split over two pages (e.g. Ch 25 printed 21/22): make `callout-warning` unbreakable in the theme before the volume builds, then check long boxes | theme | |
| Ch 31 review | cardiac limit for the hard stop and a full swing of y at 200 T/m/s: calculate with the right radius (rough estimate near or above the formula; do not print before): 63; bank energy as a check before the scan: 41; «بخش تخت» -> «بخش ثابت» everywhere | 41, 63 | |
| Ch 38 review | terms of volume 5 (table in ch38-review-language.md); «طیف‌سنج» 11 times in 40; «نهفتگی» 40 times in 41; «تیک», «تریگر» 40, 41; «میان‌گیر» 43; «حالت ایمن» 31, 41; title of 39 without «قطعی» | 31, 39 to 43 | |
| Ch 31 round two | final: 2390 V needed (y), bank 2600 V, 12 mF, 20 kW, 280 A continuous; hard stop 264 T/m/s in 171 us, soft 18.4 T/m/s in 2.45 ms; keys `clinical_amplifier_pair_draw` 5587 J, `_pair_heat` 11800 J, `_bank_usable` 6290 J; resistance near 1 kHz unmeasured (2.3 times: +130 V); amplifier does not correct B0 | 30, 39 (8 us step), 41, 50, 63 | |
| Ch 30 round two | final: loss factor of alternating current 2.3 (1.8 to 3), heat 38 kW (30 to 50), 55 L/min, insulation designed for 3000 V at a bank of 2600 V, resin 1.3 W/m/K demanded without a source, inner surface 75 to 80 C before the liner; key `clinical_middle_layer` gone | 37, 45, 50, 55, 63 | |
| Ch 39 round two | equation 39.1 is the prediction for output to input; 8192 rows with the end row; `late`/`empty` make data invalid; first wait may be 0, later waits at least 1; output 2 ticks after start, gradient 3; nothing has run on a chip | 40, 41, 42 | |
| Ch 37 round two | final: contact 116 against 23 W/kg, 12 to 18 K after 15 min; keys for local limits, partial-body formulas, volume coil, hazards of RF, room temperature rule | 45, 54, 62, 63, 66, 72 | |
| Ch 28 round two | final: 10 mm plate adds 2.4 ppm (9.3 to 11.7), 9.5 after its gradient is removed, four conditions; corridor only by measurement; keys `clinical_wall_plate_added_deviation_ppm`, `_gradient`, `_force`, `bench_top_bottom_ppm`, `bench_top_bottom_ppm_after_linear`; pipe 51 against 50 kPa needs the maker | 54, 55, 57, 65 | |
| Ch 62 final | goal: both channels unresponsive in fewer than 1 of 10,000 mornings; two supplies + permission loops + short opening tests; goal met only if more than two thirds of the common failures reveal themselves; daily work with a 2 W amplifier; term table of volume 9 in `ch62-review-language.md` | 55, 58, 61, 63, 64, 65, 66, 70, 75 | |
| references | author «American College of Radiology» (5 entries) becomes {{ACR}} as {{MHRA}}: the long name breaks inside Persian lines; do it in the last pass, before the whole build | last wave | |
| computer file | «پرونده» everywhere, not «فایل»; still wrong in finished 4, 17, 24, 26, 27, 28, 44, 45 (change in the final word pass, then re-accept) | 46, 48, 55 to 63, 69 to 72 | |
| Ch 41 | reads bank energies of Ch 31 by typed numbers (5587 J, 11800 J): replace by handover keys when Ch 31 is back; Ch 39 row count 8192 provisional ; «بار ۵۰ اهمی» in 41 c-layer:49 -> «مقاومت ۵۰ اهمی» | 41 | |
| Ch 44 review | «نگاشت به شبکه» for «گریدینگ» (43, 45, 46, 48, 55, 57, 70); «شبکه عصبی», «شبکه رایانه‌ای» in full (43, 47, 49); «هسته پخش», never «کرنل»; «نسخه» for repeated images | 43, 45 to 49, 55, 57, 70 | |
| Ch 35 review | «قطع بهره» for «بلنکینگ» (37, 40, 42, 55, 62, 64); «قطع خودکار», «توان قله», «توان رفت/بازتابیده»; «کوپلر جهت‌دار» in 62; «توان بازتابیده» in 68, appendix F; «دمای پیوند» in 69; Ch 33 (l:18, z:140 «عمر حامل بار») re-accept with the volume build | 33, 37, 38, 40, 42, 55, 62, 64, 68, 69 | |
| Ch 27 review | «پراب» for «پروب/کاوشگر» in 50 to 52, 57; «یکنواختی» for «همگنی» of the field in 28, 37, 40, 59, 63 (one word in Ch 15 closing changed, re-accept 15 with the volume build) | 28, 37, 40, 50 to 52, 57, 59, 63 | |
| Ch 36 review | «لرزش زمانی» for «جیتر» (116 times): 38, 41, 44, 48, 57, 58; «گستره دینامیکی», «ثبّات», «سرریز» (31 uses it for headroom), «مبدل توان» in 31; «کنسول متن‌باز» | 31, 38, 39, 41, 44, 48, 57, 58 | |
| Ch 18 review | exact term «تصویربرداری چندبرشی هم‌زمان»: 38, 43, 44, 55, 63, 74; «عامل شتاب» for 46, 73; calibration sizes: 44; reference value of the lost spot: 46, 47 | 38, 43, 44, 46, 47, 55, 63, 73, 74 | |
| Ch 24 review | after 24 closes: Ch 25 `_25-e-vacuum` step 1 gets the governing case (quench 12, 6 to 22, vacuum loss 5.5 kg/s) and one sentence on the pressure on the shield in a quench; old 28, 54, 65 use 4 MJ, 6.25 MJ, 50 H, half of the liquid: read the keys of 24; currents induced in implants by the falling field (0.34 T/s): 63; emergency procedure, FDA Panorama recall: 65 | 25, 28, 54, 59, 63, 65 | |
| Ch 17 review | lactate and the contrast-agent model stay short in 17; pass on: a bright diffusion image can come from long T2: 74; first five singular vectors 0.99978 of the energy: 46; EPI shift 0.71 pixel for 0.5 uT: 45, 48; ADC limit 8 % is for lesions, same scanner: 57, 74; Ch 12 should publish the tissue table (T1, T2, T2*, blood T1), now typed in 12, 16, 17 | 45, 46, 48, 57, 74 | |
| Ch 16 closed | fat shift, line time, blur, banding are only in the text, not in the handover: 45 | 45 | |
| Ch 34 review | trap switching time and 100 mA bias: 35; noise -120.5 dBm in 200 kHz: 36; noise scan before each examination, 64 channels: 38, 43; two-channel g-factor example: 18; 33 keeps detuning of the transmit coil, balun, building a cable trap | 18, 33, 35, 36, 38, 43 | |
| Ch 26 | Ch 8 tube is now only an experiment (text changed); shield tube must fit the radial budget of Ch 26 | 29, 32, 35 | |
| Ch 16 review | iron-oxide agents: 74; names FISP, GRASS, FFE, PSIF: 16 | 74 | |
| Ch 8 reviews | second cold shell behind a steel bore makes active shielding necessary (0.59, not 0.91): 25, 29, 31; heating by eddy currents K²/(σd): 25; each exponential of the wall is one pole: 31; Laplace and scalar potential are not in 8, derive in 29; susceptibility of fat and bone: 27, 45, 73 | 25, 27, 29, 31, 45, 73 | |
| Ch 9 | lactate: inversion at 1/J only if J is much smaller than the shift difference (not at 50 mT), and low-bandwidth pulses at 3 T may leave the line upright; spectral editing and multiple-quantum coherence are not in 9; sodium in tissue decays in two parts | 17 | |
| Ch 9 | «انسجام» → «همدوسی» where coherence is meant | 43, 49 | |
| Ch 13, reviews | gradient along B0 of a Halbach magnet: concomitant frequency error four times larger: 29; rows read backwards and half-field ghost: 45; old transverse magnetization keeps its k: 16; ± convention of bandwidth: 15 | 15, 16, 29, 45 | |
| Ch 13 | bench gradients 10 mT/m and 30 T/m/s are an assumption (A-260): 15 uses, 29 confirms; concomitant field 106 Hz at 50 mT; nerve stimulation of the fast example | 15, 29, 45 | |
| Ch 6, round two | window (Hann) and its noise: 44; Friis, −174 dBm/Hz, receiver exercise: 34; complex covariance gives 2σ² (not σ²): 18, 34 | 18, 34, 44 | |
| Ch 10 | lead formula only in an exercise, vapour-cooled leads and necks: 25; integral of resistivity over heat capacity: 24; sample resistance of a sphere: 32; RRR at 273 K (old 23 uses 293 K): 21, 23; oxygen, venting 1124 m³: 65; magnetic cooling is only mentioned | 21, 23, 24, 25, 32, 65 | |
| Web edition | inline formulas no longer break over lines (`theme/mathjax-config.html`); wide equations and tables scroll on phones (`theme/custom.scss`); very long inline formulas (over about 430 px) still widen a phone page: set them as displays | all writers | |
| Volume 1, first build | foreword was counted as chapter 1 on web and in the e-book (all numbers one too high): `index.qmd` now begins with an unnumbered heading; e-book valid, no broken links | volume passes | |
| Ch 20 reviews | $B_0$ shift by eddy currents after gradients: 29, 30; 0.3 and 0.1 mT lines for equipment: 54; bench gradient 10 mT/m against 1.8 of the published scanner: 29; interference circuit: 24; ramp, quench, helium lines: 24, 25; joints below 0.01 nΩ in industry: 23; loss model of the 14 cm loop must agree with 32 | 23, 24, 25, 29, 30, 32, 54 | |
| Ch 32 reviews | best radius is about d (coil noise) or smaller, not "equal to depth": old 34 line 39; cable currents and balun: 33; voltage at 1 kW: 33, 35; ultimate intrinsic SNR named here: 34 | 33, 34, 35 | |
| Ch 14 | limits of short RF averages (10 s, factor 2): MHRA states it for SAR in general and again for local coils (guidance text opened): 37, 63; core temperature rise: MHRA prints 0.5/1 and 0.7/1.3 °C in two tables | 37, 63 | |
| Ch 25 | permitted pressure of the helium vessel: 24; cryogenic acceptance test (two days with the cooler off, heater power): 59; vent line sizing, 100 L or 75 m3 of gas per day with the cooler off, ice: 65 | 24, 59, 65 | |
| Ch 15 | effective radius 0.34 m is one whole-body coil, not every coil (29, 31); published `head_epi_*` | 29, 31 | |
| Ch 14 | use of saturation pulses, varying-angle echo trains: 16; B1 limit 15 µT is an assumption: 33; transmitter on 33 % of the time: 35; 2 µT is a design criterion of two body models, not a safety limit: 37 | 16, 33, 35, 37 | |
| Ch 23 | closed: 13 joints with 8 km pieces, 31 upper estimate; persistent-current switch is «کلید جریان پایا» everywhere | 21, 24, 65 | |
| Ch 15 | 16 must teach fat suppression and RF spoiling | 16 | |
| Link test 2026-12-24 | after round two of Ch 6: no missing label in any chapter; 23 in `appendices/C-reference-tables.qmd` (old labels) | appendix C | |
| Ch 20 | all joints of the magnet together at most 2.5 nΩ: 23; hazard line 0.9 mT, 0.5 mT as cautious choice: 54, 63, 65, 66 | 23, 54, 63, 65, 66 | |
| Ch 6 | left Ch 6: body noise and field dependence to 32; Friis and converters to 34, 36; scaling of noise by the FFT to 13, 44; Ernst angle 12, 16; denoisers 47; Nyquist 1928 has no citation yet | 13, 16, 32, 34, 36, 44, 47 | |
| Ch 8 | Ch 28 inherits Labs A and B (ring model as check, see plan); strength of a 3 mm steel bore under vacuum: 25; 6061 conductivity 25 MS/m assumed | 25, 28 | |
| Ch 12 | water content works against T1 contrast at the Ernst angle (M3); T1 blood 7 T 2300; full tissue tables stand in the data section of Ch 12; Ch 17 receives diffusion tensor, restricted diffusion, phase by head motion (37° at 0.1 mm/s); Ch 12 cites the pair decay–Lorentzian from Ch 4 (`_12-d`): check when Ch 4 closes | 4, 16, 17, 74 | |
| Ch 3 | penalty of the regularization is β in Ch 3 (λ = eigenvalue there); matrix exponential of a pulse with relaxation; items for 5, 12, 34, 46, 48 in `ch03-plan.md` | 5, 18, 34, 44, 46, 47, 48 | |
| Ch 4 | Kaiser formula to 36/44; bandwidth and SNR to 6/13; 24 cm field-of-view example to 13; chemical-shift displacement to 15/45; Ch 6: windowed noise (Hann: variance 0.375, correlation of neighbours 0.67) and Cholesky; Ch 36: clean band is narrower than the rate; Ch 44: circular convolution, Hamming and Blackman; «تابع انتقال» in 30, «آلایش» in 18, 36, 45-47 | 6, 13, 15, 36, 44, 45 | |
| Ch 7 | gauge freedom; spherical harmonics as language of homogeneity; the two rotating components in transmission and reception | 28; 27; 32 | |
| Ch 2 | Fourier integral of k-space, step of k 4.26 per metre, field of view 235 mm left Ch 2; Ch 13 brings them | 13 | |
| Ch 2 | quadrature coil √2 in B1+ (half the power); spectrum kernel e^{-iωt}; Wirtinger; Cauchy integral | 33, 37; 4; 47; 4 | |

## State 2026-12-24, evening: everything built and tested, nothing committed

- `_release/first/` and `_release/companion/`: PDF, EPUB, Kindle EPUB, covers, Windows app (.msix). `_site/`: the finished website.
- Waiting for the author: the three identity values from Partner Center (`app/*.yml`, then run
  `tools/build_app.py` again); permission to commit and push. The new CI files have never run.
- Final builds were made in `_render/whole-html`, `_render/whole-epub`, `_render/volN-pdf`, `_render/first2` (web, PDF), `_render/first3` (EPUB).

## Windows app 2026-12-26: one UWP app with both books, not committed

- `python tools/build_app.py` -> `_app/MRIStudyGuide_1.0.1.msix`; Store identity in `app/app.yml`; no `runFullTrust`; x64 only; no printing.
- `name` in `app/app.yml` is the name reserved in Partner Center (author, 2026-12-26). Needs the author: Microsoft's certification kit and upload.
- The `.msix` files in `_release/first/` and `_release/companion/` are the old separate apps: do not upload them.

## State 2026-12-26: volumes and releases of both books, nothing committed

- `python tools/build_release.py` makes everything: whole book and eleven volumes of each book (PDF, EPUB, Kindle EPUB, Kindle
  cover) in `_release/`, and `_site/`. All built and checked today (epubcheck, Kindle audit, 0 unresolved references). The Windows
  apps are those of 2026-12-24 (the text has not changed since).
- Volume number: cover (`cover/volume.tex`), title, opening page. Kindle formula fix: in every Kindle file under a current name;
  `_release/first/MRI-kindle*` are the old names of `MRI-first-book-kindle*`.
- Next: the author's word to commit and push (the new CI has never run on GitHub or GitLab); Partner Center values for the apps.

## Publishing 2026-12-26 (author): GitHub and GitLab publish the committed `_site/`, they render nothing

- `.github/workflows/build.yml` uploads `_site/`; `full-build.yml` (by hand) builds from the sources and publishes nothing.
- After a change of the text: `python tools/build_release.py`, then commit `_site/`. `.gitlab-ci.yml` publishes the same folder.

## Running now

- wave 1: DONE (1, 2, 7, 11, 12, 22)
- wave 2 closed; Ch 13 to 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46 to 77 closed (ALL 77 CHAPTERS CLOSED); volume 1 corrections applied to Ch 1-10 and accepted; appendices A, B (generated), C, D, E, F, G written and viewed
