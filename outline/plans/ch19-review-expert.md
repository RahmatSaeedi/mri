# Chapter 19: review, role expert (2026-12-24)

**Counts: WRONG 4, MISLEADING 5, UNCLEAR 3, WISH 3.** Changes for finished chapters (16, 20) and the handover list follow.

Own programs, nothing imported from the companion: `_render/review-ch19-expert/` `epg.py` (extended phase graph, also with
diffusion), `diff.py`, `mc2.py` (Bloch-Torrey by random walk, finite pulses, field map, timing of the file), `stir.py`, `seq.py`
(file read with PyPulseq 1.5.0.post2 from the writer's environment `_render/venv-ch19`; nothing installed).

## The deciding number, 0.48

**As a statement about the ideal model it is right.** My phase graph has no spins: liquid 0.1925, white 0.4007, ratio **0.480**;
with 117 degrees 0.0708 and **0.177**; formula 0.0749 and 0.187. All five tubes and all rows of tbl-ch19-liquid agree in every printed digit.

| Change (liquid/white) | constant phase | 117 degrees |
|---|---|---|
| as in the chapter | 0.48 | 0.18 |
| spoiler area 0.5, 1, 2, 4 turns | 0.48, no change | – |
| 90 and 180 pulse 10 % weaker / stronger | 0.47 / 0.51 | **0.16 / 0.22** |
| only the 180 pulse is 160 / 140 degrees | 0.49 / 0.51 | 0.19 / 0.22 |
| phase step 50, 84, 90, 120, 150, 180 | – | 0.18, 0.14, 0.16, 0.20, 0.13, 0.29 |
| first recorded line (16 dummies) | liquid 13 % too high | 28 % too low, next lines up to 28 % too high; exact at the centre line |
| diffusion of water, uniform field | 0.46 | 0.17 |
| **diffusion and the chapter's own field, 800 ppm** | **0.35** | 0.16 |
| **the same, 1600 ppm (the permitted limit)** | **0.28** | 0.18 |
| the same, 3300 ppm (Ch 26, before shimming) | 0.31 | 0.29 |

Order of lines: no effect on the steady state, because the phase encoding is rewound in every repetition (areas of the file
checked: 250/250, 62.5/62.5, -242.19/-242.19 per metre).

## WRONG

**W1 (WRONG)** `_19-i-answer.qmd` lines 19, 35 and 40; also `_19-z-closing.qmd` line 5 and exercise 8. Now: «دیفیوژن: … حدود ۲ درصد دیگر از باقی‌مانده آب کم می‌شود»
and «حتی در این میدان هم ۰٫۱۸ و ۰٫۴۸ از هم جدا می‌مانند».
Problem: 2 % counts only the spoiler. In the field that the chapter itself assumes (1600 ppm, growing with r²) the static gradient at
the liquid tube is 17.8 kHz/m = 0.42 mT/m. It acts during the whole 290 ms and gives 10 turns per pixel, five times the spoiler:
b is about 100 s/mm² (not 11), and 19 % is lost in the first period, much more on the longer pathways. The liquid falls from 0.193 to **0.100**, and the
ratio of the first file is **0.28**, not 0.48. The chapter never simulated file 1 in this field; it only assumed that 0.48 survives.
How I know: random walk with the file's timing gives 0.1004/0.3636 = 0.276; the phase graph with diffusion gives 0.101 to 0.116
according to the sign of the field; without a field the two agree with each other and with the chapter. With the variation of the
field along the tube the ratio falls further, to about 0.22 (phase graph, ideal pulses). Before shimming the two files can no longer be told apart.
The main lesson is not hurt (the second file is the better one: 0.16 to 0.18 in all these cases up to 1600 ppm). The «sign of the console» is.
Corrected, line 19: «این پیش‌بینی برای روزی مفید است که دستگاه روشن شود. برای پرونده نخست، نسبت ۰٫۴۸ فقط در میدان کاملاً یکنواخت و بدون دیفیوژن به دست می‌آید. در دستگاه واقعی عددی کوچک‌تر انتظار داریم (پایین‌تر حساب می‌کنیم). پس برای وارسی کنسول، یک عدد تنها کافی نیست: هر دو پرونده را پشت سر هم اجرا می‌کنیم. اگر کنسول فاز پالس‌ها را تغییر دهد، مایع در پرونده نخست باید روشن‌تر باشد. اگر دو تصویر یکسان باشند، نخستین مظنون این است که فاز تغییر نکرده است.» (then continue with «مقایسه یک شبیه‌سازی …»)
Corrected, end of line 35 (instead of «پس حتی در این میدان …»): «در پرونده نخست، ناهمگنی اثر دیگری هم دارد. شیب میدان در محل لوله مایع حدود ۰٫۴ میلی‌تسلا بر متر است و در تمام ۲۹۰ میلی‌ثانیه میان اکو و پالس بعدی باقی است؛ پس بسیار بیشتر از گرادیان واهم‌فازساز فاز می‌سازد. مولکول‌های آب در این مدت جابه‌جا می‌شوند و بخشی از مغناطش باقی‌مانده دیگر هم‌فاز نمی‌شود. با این اثر، نسبت مایع به سفید در پرونده نخست از ۰٫۴۸ به حدود ۰٫۲۸ می‌رسد. در پرونده دوم حدود ۰٫۱۸ می‌ماند. پس اختلاف دو پرونده در میدان مجاز بسیار کوچک‌تر از میدان یکنواخت است، و در آهنربای شیم‌نشده ممکن است دیده نشود.»
Corrected, line 40: «دیفیوژن در تصویرها. در میدان یکنواخت سیگنال مایع پرونده نخست را از ۰٫۱۹۳ به ۰٫۱۸۴ می‌رساند؛ در میدانی با بیشترین انحراف مجاز، به حدود ۰٫۱۰؛».
The companion needs a function for this (random walk or phase graph) and a test; the caption of fig-ch19-answer should say «میدان یکنواخت، بدون دیفیوژن».

**W2 (WRONG)** `_19-z-closing.qmd` line 53 and answer 8 (line 88). By W1, a measured 0.48 is not what explanation (الف) predicts for the real machine.
The arithmetic for (ب) is right (formula at T1 1350: 0.192), and the test «run both files» is the right test. Corrected, first sentence of the exercise:
«**مورد تازه.** فرض کنید میدان دستگاه بسیار یکنواخت است، دیفیوژن ناچیز است و پرونده دوم اجرا شده است. لوله مایع ۰٫۴۸ برابر لوله سفید روشن است، نه ۰٫۱۸.»

**W3 (WRONG)** `_19-j-public.qmd` line 11, JEMRIS, Pulseq: «در صفحه‌ها ندیدیم». JEMRIS writes Pulseq files: `src/jemris.cpp` of release 2.9.2, option `-x`: "Output Pulseq sequence file format (.seq)" (opened).
I did not find reading. Corrected: «می‌نویسد».

**W4 (WRONG for the version in the table)** `_19-j-public.qmd` lines 10 and 17, MRzero 1.6.1: «پالس لحظه‌ای … در آن دیده نمی‌شود». True of the 2024 method (abstract opened: non-instantaneous pulses are "left for future work").
But the CHANGELOG (opened) says that since 1.6.0 the importer can split each RF pulse into several instantaneous sub-pulses (`samples_onres` and others); the default is 1.
Corrected, table: «پالس لحظه‌ای؛ از ۱٫۶ می‌توان پالس را به چند تکه تقسیم کرد». Corrected, text: «در عوض، در روش منتشرشده آن پالس‌ها لحظه‌ای‌اند [@endres2024pdg]. نسخه ۱٫۶ می‌تواند هر پالس را به چند پالس لحظه‌ای کوتاه تقسیم کند، ولی تنظیم پیش‌فرض آن هنوز یک تکه است [@mrzerocore2026]. با این تنظیم، اثر پالس کوتاه خارج از تشدید، که لوله سفید ما را تاریک کرد، دیده نمی‌شود.»
Self-test 3 of the lesson stays right.

## MISLEADING

**M1 (MISLEADING)** `_19-s-studio.qmd` lines 82 to 90: 28 averages. κ = 0.58 is the thermal limit of the coil; Ch 16 (`_16-j-answer.qmd` line 105) says that the amplifier and interference make the real κ smaller.
With 28 averages the plan meets 5 only if κ is at least 0.578: any loss makes it fail. With 46 averages (592 s, still allowed) it holds down to κ = 0.45. The recommended answer should use the time that is allowed.
Corrected **۷**, beginning: «طرح الف با ۴۶ میانگین، ۵۹۲ ثانیه. ۲۸ میانگین فقط با ثابت نوفه ۰٫۵۸ کافی است، و این عدد حد گرمایی سیم‌پیچ است؛ نوفه تقویت‌کننده و تداخل آن را کوچک‌تر می‌کنند. با ۴۶ میانگین، نسبت اختلاف به نوفه ۶٫۴ است و تا $\kappa=0.45$ بالاتر از ۵ می‌ماند. لوله ضایعه تاریک‌تر دیده می‌شود.»

**M2 (MISLEADING)** same place: only T1 of the lesion is named as the weak assumption. The limit of 465 ms is **right and is told** (own: 5.08 at 465, 4.88 at 460, all 46 averages). But its water content, also an assumption, decides as strongly:
ratio 7.7 at water 0.80, 6.4 at 0.85, 5.1 at 0.90, 2.5 at 1.00. Add: «آب لوله ضایعه نیز فرض ماست: با ۰٫۹۰ به جای ۰٫۸۵ نسبت به ۵٫۱ می‌رسد و با مقدار بیشتر، طرح رد می‌شود. پس مقدار آب دو لوله را هم باید هنگام ساختن محلول‌ها معلوم کرد.»
Several answers are defensible (TR 300 with 31 averages also passes: 6.1), and the chapter says so. Good.

**M3 (MISLEADING)** `_19-i-answer.qmd` line 35: «لوله سفید ۱۴ درصد تاریک‌تر … پالس‌ها …». The pulses explain about 9 % (own simulation, 0.4000 to 0.3636). The remaining 5 % or so is stretching: at x = 34 mm the frequency changes by 23 Hz per mm,
which is 6 % of the readout gradient (391 Hz per mm), and the same signal is spread over a wider area. Check in the chapter's own output: the lesion tube, at the mirrored place with the same offset, loses only 4 %, because there the image is compressed.
Corrected: «لوله سفید ۱۴ درصد تاریک‌تر شده و سایه‌روشن یکنواختی ندارد. حدود ۹ درصد آن از پالس‌هاست: پالس‌های مستطیلی ۰٫۳ و ۰٫۶ میلی‌ثانیه‌ای، اسپین‌هایی را که از تشدید دورند کامل نمی‌چرخانند (@sec-ch11-g-offres). بقیه بیشتر از کشیده شدن تصویر در راستای خوانش است: همان سیگنال روی سطح بزرگ‌تری پخش می‌شود. در لوله ضایعه، در سوی دیگر، تصویر فشرده می‌شود و سیگنال فقط ۴ درصد کم شده است.» Self-test 2 needs the same second reason.

**M4 (MISLEADING)** `_19-h-formula.qmd` line 44 and `_19-i-answer.qmd` line 3: 0.18 as «پیش‌بینی» without the error of B1. A B1 error of ±10 % moves it to 0.16 or 0.22, more than the whole range of T2 does. Add after line 44 of h:
«این پیش‌بینی به زاویه پالس هم وابسته است. اگر $B_1$ ده درصد کمتر یا بیشتر از مقدار طراحی باشد، نسبت مایع به سفید در پرونده دوم ۰٫۱۶ یا ۰٫۲۲ می‌شود.»

**M5 (MISLEADING)** `_19-c-write.qmd` line 26: «تا مغناطش به حالت پایا برسد». For the liquid 16 repetitions (4.8 s, 1.3 T1) are not enough: the first recorded line is 13 % too high (file 1) or 28 % too low (file 2).
At the central line, 32 repetitions later, the steady state is reached, so the mean of the tube is not changed. Corrected: «۱۶ تکرار نخست داده ثبت نمی‌کنند تا مغناطش به حالت پایا نزدیک شود. در مایع، سطرهای نخست هنوز تا حدود ۳۰ درصد خطا دارند؛ این سطرها در لبه فضای $k$ هستند و تا سطر مرکزی، که کنتراست را تعیین می‌کند، خطا از میان می‌رود.»

## UNCLEAR

**U1 (UNCLEAR)** `_19-g-number.qmd` line 62. The source (opened) says N≥p for SPGR and N≥2p for FSE: agreed. Its other conclusion matters here: with diffusion, far fewer spins are enough. Add: «همان بررسی نشان می‌دهد که اگر دیفیوژن در شبیه‌سازی باشد، تعداد بسیار کمتری هم کافی است.»

**U2 (UNCLEAR)** `_19-i-answer.qmd` line 33, field image with 8 spins. Field and spoiler together give about 6 to 18 turns per pixel in the white and liquid tubes; where the total is near 8 or 16, eight spins again have one phase: the chapter breaks its own rule. The result survives (with very many spins the ratio is also 0.20), because
the second file is used. Use a prime number above 18, for example 23, and say: «در این میدان، ناهمگنی و گرادیان با هم تا حدود ۱۸ دور در هر پیکسل می‌سازند؛ به همین دلیل محاسبه با ۲۳ اسپین تکرار شد.» (after doing it).

**U3 (UNCLEAR)** `_19-i-answer.qmd` lines 39 to 42. The prediction is labelled as computed (line 36 of the main file, and here), which is good. The list lacks: concomitant field at 50 mT; motion and convection of the liquid in 290 ms; radio interference; drift of B0 during the 24 s.
Add the item: «میدان همراه گرادیان‌ها، حرکت و همرفت مایع، تداخل رادیویی و تغییر دمای آهنربا در طول اندازه‌گیری؛».

## WISH

**S1 (WISH)** `_19-b-file.qmd` line 3 or the data table: the format is at 1.5.2 (28 April 2026, specification opened); this file is 1.5.0, because PyPulseq 1.5.0.post2 does not yet fully support the features of 1.5.1. Add in `_19-c-write.qmd` line 3: «این نسخه پرونده را با قالب ۱٫۵٫۰ می‌نویسد؛ تازه‌ترین نسخه قالب در پایان ۲۰۲۶، ۱٫۵٫۲ است [@pulseqspec].»

**S2 (WISH)** Ringing after a pulse is assumed 100 µs; Ch 35 gives 127 µs for this coil without damping (`dead_time_bench`). Harmless here, since the ADC opens 3.96 ms after the 180 pulse, but the FID sequences of Ch 42 and 55 will copy the number. Say it in the assumptions.

**S3 (WISH)** `layton2017pulseq`, `endres2024pdg`, `zur1991`, `castillo2023koma`: abstracts opened today through Europe PMC; they support the sentences. The notes "bibliographic record only" of the first and last can be changed.

## Checked and right

- File: 560 blocks, 24.00 s, no timing error, TE 10.000 ms at the first and last line, kx ±246.09, ky -250 to 242.19 (first line -250), peaks 9.17 and 2.21 mT/m, 29.6 T/m/s. Phases 0, 117, 351 … on 90, on 180 (+90) and on the receiver.
  Units: Hz/m, µs, ns for the dwell, blocks in 10 µs; the four raster times are present. Areas 1250; 939.45 + 310.55; 310.55 + 689.45 = 1000 per metre.
- TE 10.005 ms: 480 errors; forgotten 250: no error, kx 3.9 to 496.1; TE 7 ms refused, 3280 µs; TE 8 ms fits (rerun with the writer's `build`, so not independent).
- **Old GRE code: it does fail.** I ran it: 256 raster errors, delays of 3.795 and 8.795 ms, `write()` stops with an AssertionError.
- One spin, two spins, table of phases, N/gcd(N, q), ρ = 0.089, false echo, exm-ch19-doped (0.308, 0.390, 0.286), studio numbers (0.245, 0.316, 0.379, 0.272; 28 and 13; 362 and 1696 s; 26), 1.72 Hz and less than 0.001 °C.
- Mean gradient power of the sequence, if x is along the bore: 1.4 W, below the 3.6 W of Ch 29.
- Versions: KomaMRI 0.15.0 (14 Oct 2026; it reads and writes Pulseq: both source files exist), MRzeroCore 1.6.1 (sign change at 1.0), JEMRIS 2.9.2, PyPulseq 1.5.0.post2 with MIT licence.
- Dropped from the old text: nothing found that is both right and lost, by the plan's inventory; I did not read all of the old chapter.

## What finished chapters must change

**Chapter 16: the writer is right.** 0.1 ms needs 58.7 µT (90°) and 117.4 µT (180°) against the assumed 20 µT. In the solenoid of Ch 33 117 µT means 23 W and about 3100 V over the coil, so the voltage forbids it, not the power.
At 20 µT the shortest rectangular 180° pulse is 0.587 ms, so 0.3 and 0.6 ms. Inversion with 0.6 ms: Mz = -0.95 at 136 Hz, -0.80 at 265 Hz, -0.31 at 530 Hz, and **no inversion at all** at 1700 Hz (+0.93).
White-grey in tbl-ch16-benchpairs then falls from 5.7 to 5.0 at 200 Hz and 4.5 at 265 Hz. The hyperbolic secant of Ch 14 at 20 µT covers ±850 Hz; ±1700 Hz would need 40 µT (2.7 W, about 1060 V).
The timing TI 90, TE 10 and echo spacing 10 ms can stay: this chapter fits 0.3/0.6 ms and the crushers in TE 10. The volume must shrink, or the field must be better.

`_16-j-answer.qmd` line 106, replace the item:
«- وارونگی کامل فرض شده است. فرستنده رومیزی حداکثر ۲۰ میکروتسلا می‌دهد (@sec-ch14)؛ پس پالس مستطیلی ۱۸۰ درجه دست‌کم ۰٫۵۹ میلی‌ثانیه طول می‌کشد. پالس ۰٫۶ میلی‌ثانیه‌ای برای اسپینی با ۲۶۵ هرتز انحراف فقط به $M_z=-0.80$ می‌رسد؛ آنجا سیگنال چربی صفر نیست و جفت نخست به ۴٫۵ می‌رسد. در لبه‌های بازه ۳۴۰۰ هرتزی این پالس اصلاً وارون نمی‌کند. پالس سکانت هذلولوی @sec-ch14-k-adiabatic با همین ۲۰ میکروتسلا تا حدود ۸۵۰ هرتز در هر سو وارون می‌کند. پس لوله‌ها باید در بخشی از میدان باشند که انحراف آن از این کمتر است.»
The test `test_inversion_at_the_edge_of_the_field` (0.1 ms) must change with it. The refocusing pulses of the echo train lose signal off resonance too; I did not simulate the train.

**Chapter 20**, `_20-d-image.qmd` line 64 («کوتاه، حدود ۰٫۱ میلی‌ثانیه»): the same conflict. Corrected: «پالس [RF]{.ltr} باید همه بسامدهای این بازه را برانگیزد. پالس مستطیلی ۰٫۱ میلی‌ثانیه‌ای این کار را می‌کند، ولی برای ۹۰ درجه ۵۹ میکروتسلا لازم دارد و حد فرستنده رومیزی ۲۰ میکروتسلاست (@sec-ch14). با این حد، پالس ۰٫۳ میلی‌ثانیه طول می‌کشد و لبه‌های بازه را ضعیف‌تر برمی‌انگیزد؛ پس جسم آزمون باید در بخش یکنواخت‌تر میدان باشد.»

Chapters 14 and 33 agree with 20 µT. Chapter 35 gives no conflicting number; the task's "1 kW-free amplifier" is their 0.66 W at the coil.

## What later chapters need from the handover

The files `companion/ch19/expected/bench_se.seq` and `bench_se_phase.seq` exist, format 1.5.0, and are not excluded by `.gitignore`, but no key in `handover.json` names them. TE, TR, scan time, field of view, dwell, phase step, five signals and two ratios are published.

| Chapter | Needs | Missing key (proposal) |
|---|---|---|
| 39 | shortest event, all durations a multiple of 10 µs, phase of 90, 180 and ADC per repetition, dwell | `bench_se_file`, `bench_se_file_phase`, `bench_se_blocks` 560, `bench_se_block_raster` 1e-5 s |
| 40 | peak B1 and pulse lengths, dead times, sampling 50 kHz | `bench_se_pulse_90` 0.3 ms, `bench_se_pulse_180` 0.6 ms, `bench_se_b1` 19.57 µT, `bench_se_dead_time` 100 µs (assumed) |
| 41 | duration, number of repetitions and dummies, line order | `bench_se_dummies` 16, first line ky = -250 per metre |
| 42 | both files, gradient peaks and slew, areas; reader for 1.5. The old converter flocra-pulseq predates 1.5 (facts file): the file cannot be given to it as it is | `bench_se_peak_gradient` 9.17 mT/m, `bench_se_peak_slew` 29.6 T/m/s |
| 45 | field assumption (1600 ppm, r²), shift 0.34 pixel, stretch 6 %, first lines not steady | `bench_se_field_signal_*`, for both files |
| 55 | acceptance numbers: signals **with field and diffusion**, uncertainty, SNR 27 and 4.7 at κ 0.58 | `bench_se_ratio_csf_white_field` 0.18 and `..._no_phase_field` 0.28 |

The note of `bench_se_ratio_csf_white_no_phase` (0.481) must say «uniform field, no diffusion; not a prediction for the machine», or Ch 42 and 55 will use it as an acceptance test and accuse a healthy console.

## Not checked

- T1 and T2 of the liquid at 50 mT (3700 and 1600) come from the facts file (O'Reilly 2022); I did not reopen that paper. Diffusion 2.02e-9 m²/s at 20 °C is the companion's value and agrees with my memory.
- The field law r², constant along the tube, is the chapter's assumption. A real shimmed magnet has another shape, so 0.28 is an order, not a prediction.
- Concomitant fields, convection and eddy currents were not simulated. KomaMRI, MRzero and JEMRIS were not run. The studio's slice timing inside TE 12 ms was only estimated. Page images were seen as contact sheets, not page by page.
- The fault table and the halving table were read, not recalculated.
