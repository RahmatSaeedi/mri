# Chapter 33, review by the expert

**Counts: WRONG 5, MISLEADING 7, UNCLEAR 3, WISH 4.** Own programs (nothing imported from the companion): `_render/review-ch33-expert/`: `cage_own.py`, `cage2.py` (cage in a shield, spectral domain),
`ell_own.py` (slice, cylindrical harmonics, least squares on the ellipse), `beta.py`, `nums.py`, `shim8.py`. One run used the companion's own solver and is marked so.

## What I confirmed by my own route

| Quantity | Chapter | Mine |
|---|---|---|
| ring capacitor; without charge | 42.2; 48.7 pF | 42.0; 48.7 |
| ring current per ampere of a rung | 1.54 | 1.55 |
| field, with shield; without | 0.643; 4.45 µT/A | 0.649; 4.52 |
| radiation resistance without shield | 1618 ohm | 1672 |
| modes 1, 2, 3, 4, 8 | 127.7, 99.5, 81.0, 69.1, 53.4 MHz | 127.7, 99.6, 81.0, 69.1, 53.4 |
| field at z = 10, 15, 20, 25 cm | 0.90, 0.78, 0.62, 0.44 | 0.90, 0.78, 0.62, 0.44 |
| low-pass: without charge; with | 3.7 pF; none | 3.7 pF; none |
| body coil of van Leeuwen; fall of the GE coil at 22.5 cm | 36.3 pF; 0.52 | 36.2; 0.52 |
| muscle ellipse: spread, lowest, highest, place | 0.33, 0.43, 1.91, 6 cm | 0.335, 0.432, 1.92, 6.0 cm |
| all other rows of the table of bodies | | agree within 0.02 |
| wrong sense: mean, centre | 0.73, 0.49 | 0.73, 0.49 |
| two channels; eight channels | 0.22/0.61; 0.21/0.68 | 0.22/0.62; 0.21/0.68 (40 starts) |
| 7 T head: quadrature; eight channels | 0.28/0.40; 0.15/0.06 | 0.28/0.41; 0.15/0.03 to 0.05: the hole is real |

By hand also right: 6.1, 7.7, 11.9 kW; 860 V for the current stated; quadrature against linear (total half, each port a quarter); 140 W; match, reflection, quarter wave, trap; PIN charge; flip angle formulas;
estimate of about 40 in reception; bench coil (169 µT/A, 94 ohm, 25 µT/√W, 0.66 W, 530 V); exercises 1 to 7. **The bench field direction is right**: B0 lies across the 0.30 m bore, so a coaxial solenoid gives B1 perpendicular to it, and the 15 cm coil fits.

## WRONG

**W1 (WRONG)** c:27, «با ۲۳ پیکوفاراد بسامد حدود ۳۵ درصد بالاتر»; c:«تا حدود ۲۰ درصد خازن، یعنی ۱۰ درصد بسامد»; answer «خازن» (۱) «۲٫۵ درصد پایین‌تر». Problem: these use f ∝ 1/√C, ten lines before the chapter explains
that charge on the strips makes this false for this coil. How I know: with 23 pF my cage resonates at 159 MHz, **25 %** higher. C −20 % gives +9.3 %, C +20 % gives −7.4 %, C ±5 % gives ∓2.1 %. Corrected:
- «با ۲۳ پیکوفاراد، بسامد تشدید در محاسبه کامل حدود ۲۵ درصد بالاتر از بسامد کار می‌شد.»
- «… تا حدود ۲۰ درصد خازن، یعنی ۷ تا ۹ درصد بسامد …»
- «(۱) رابطه نردبان ۲٫۵ درصد پایین‌تر می‌دهد؛ در محاسبه کامل، چون بخشی از بار روی خود نوارهاست، حدود ۲٫۱ درصد.»

**W2 (WRONG)** h (equation of the split, table of tolerances), derivation 2, example «دو اوج». Same cause: the energy of the charge on the strips does not belong to the 32 capacitors, so one capacitor holds less than 1/16 of the electric energy. The ladder matrix that "checks" the
formula contains the same omission, so this check cannot fail. My sensitivity is d ln f/d ln C = −0.42, not −0.5. So 0.20 MHz becomes about **0.17 MHz**, all splits of the table fall by about 15 %, and the wrong capacitor of the example is about 17 to 18 %, not 15 %. Corrected, after the equation:
«این رابطه فرض می‌کند همه انرژی الکتریکی در ۳۲ خازن است. در سیم‌پیچ ما بخشی از آن در میدان میان نوارها و پوشش است؛ پس فاصله واقعی حدود ۱۵ درصد کمتر از این مقدار و مقدارهای جدول است.» In the example: «خازن حدود ۱۵ درصد، و با در نظر گرفتن بار روی نوارها ۱۷ تا ۱۸ درصد، خطا دارد.»

**W3 (WRONG)** h:3 «هادی و زهره … نمونه‌ای از سیم‌پیچ را درون پوشش آن گذاشته‌اند» and the steps that follow. `story.md`: the clinical machine is a design study, "never said to be built". The chapter's own closing says no coil was built. It also makes a body coil at kilowatts look like laboratory work for the team. Corrected:
«این سیم‌پیچ فقط روی کاغذ است. اگر سازنده‌ای مجاز آن را بسازد، آزمون‌ها از ساده به دشوار پیش می‌روند. هادی و زهره فهرست این آزمون‌ها و عددهایی را که باید دیده شود آماده می‌کنند.» The later «هادی خازن‌ها را یک‌به‌یک اندازه می‌گیرد …» → «در ساخت، خازن‌ها را یک‌به‌یک اندازه می‌گیرند …»; the same in d («هادی این را با فانتوم … می‌آزماید» → «آزمون آن: …») and g («هادی یک تله را کنار درگاه می‌گذارد»).

**W4 (WRONG)** f:«۲۴ میکروتسلا قله‌ای است که راهنمای بریتانیا برای سیم‌پیچ‌های تنه ۳ تسلا فهرست می‌کند», and the row «قله $B_1^+$ سیم‌پیچ تنه ۳ تسلا» in the data table. The source (MHRA, table A2.5) is titled "B1+peak Limitation Under MROC": a ceiling that the scanner applies when the operator enables that mode for a conditional implant. It is no
property of body coils. Chapter 14 states it correctly. Corrected: «۲۴ میکروتسلا سقفی است که دستگاه ۳ تسلا، در حالت محدودشده برای بیماران دارای ایمپلنت مشروط، برای قله $B_1^+$ سیم‌پیچ تنه اعمال می‌کند [@mhra2026mri]؛ نه توان معمول سیم‌پیچ است و نه مجوز.» Table: «سقف قله $B_1^+$ در حالت محدودشده، سیم‌پیچ تنه ۳ تسلا». Then «عددهای ما با این‌ها همخوان است» → «مرتبه بزرگی یکی است؛ این آزمون مدل نیست.»

**W5 (WRONG)** j, «آنچه امروز هست»: «شیم‌بندی ثابت برای سر و اندام‌ها [K232322]». The summary itself says more and less. More: "B1 shimming **or full 8ch pTx operation**" with the 8-channel head coil, and "dynamic pTx for TFL (for MAGNETOM Terra.X only)" in its list of functions. Less: the improvement by shimming is claimed "especially in the brain"; head and extremities is the use of the system,
not of the shimming. Corrected: «سیستم ۷ تسلای تأییدشده‌ای برای سر و اندام‌ها، با هشت کانال فرستنده؛ سند آن شیم‌بندی ثابت، به‌ویژه برای مغز، و در یکی از دو مدل پالس موازی پویا برای یک نوع سکانس را فهرست می‌کند [@fda2024k232322]». The clinical paper [@middlebrooks2025ptx] calls its method a **prototype**: «… و گزارش کاربرد نمونه اولیه پالس‌های موازی پویا در بیماران، در تصویربرداری مغز در ۷ تسلا».

## MISLEADING

**M1 (MISLEADING), the most important number problem.** f and g: 860 V, 29 A, 119 ohm are called «با بیمار». They combine the measured efficiency with a **phantom that is a shell**: 295 mm inside, 345 mm outside, air in the middle (Boskamp 2016). This shell leaves the field per ampere unchanged (−1.5 %, companion's solver). A body does not. In the chapter's own muscle ellipse the mean B1+ per ampere
is **0.69** of the empty value and the centre 0.58 (my slice; a muscle cylinder of 15 to 17 cm radius in the companion's finite cage gives 0.71 and 0.68). With 0.5 S/m and 50 it is 0.80, with 0.3 S/m and 40 it is 1.02. So for a **mean** of 12.07 µT in an abdomen the ring current is 29 to 42 A and the voltage **860 to about 1250 V**; at 24 µT up to about 2500 V. The efficiency also moves:
the muscle cylinder gives 0.11 to 0.12 µT/√W, 10 to 12 kW at the coil instead of 6.1. Also «سهم بدن ۰٫۶۰» holds for this phantom only. Corrected, after the voltage equation:
«این جریان برای سیم‌پیچ خالی یا فانتوم پوسته‌ای است که میدان هر آمپر را تقریباً تغییر نمی‌دهد. بدن آن را تغییر می‌دهد: در شکم مدل، میانگین $B_1^+$ هر آمپر، بسته به بافت، ۰٫۷ تا ۱ برابر مقدار سیم‌پیچ خالی است. پس برای همان میانگین در شکم، ولتاژ ۸۶۰ تا حدود ۱۲۵۰ ولت است، و خازن را با مقدار بزرگ‌تر می‌سنجند.»
In f and g write «با فانتوم» for «با بیمار» beside 0.60, 58, 119 and 2.2 MHz; in figure «watts» «فانتوم» for «بدن».

**M2 (MISLEADING)** i and j: 13 degrees and «از ۱۳ به ۱۸ درجه» read as facts about the abdomen. They belong to a homogeneous muscle ellipse, which is the strong end. Measured, 3 T, two transmit channels, ten volunteers, upper abdomen: spread **26.6 ± 1.8 %** before and **16.4 ± 2.1 %** after two-channel shimming (Sprinkart et al., ISMRM 2014, 4337, full abstract opened).
A liver study uses 0.59 to 1.14 of the nominal angle as the range at 3 T (PMC10952198; it cites an older source, which I did not open). My model: muscle 0.33 → 0.22; 0.5 S/m and 50: 0.25 → 0.13, lowest 0.53 → 0.75, that is 16 → 22 degrees. The measurement lies between the two. So the claim "two dark places, and two channels weaken them" is sound; the degrees are not general. Also «۱۸ درجه» is the lowest angle
at the *smallest spread*: other weights of the same two channels raise it to 22 degrees with a spread of 0.29. Add to i, after the table: «در ده داوطلب در ۳ تسلا، پراکندگی اندازه‌گیری‌شده $B_1^+$ در بالای شکم ۲۷ درصد بود و با شیم‌بندی دو کاناله به ۱۶ درصد رسید [منبع تازه]. مدل ماهیچه‌ای ما با ۳۳ درصد در سوی شدید است و مدل ۰٫۵ زیمنس بر متر با ۲۵ درصد به اندازه‌گیری نزدیک‌تر.»
In the answer: «در مدل ماهیچه‌ای، و با معیار کمترین پراکندگی، کمترین زاویه از ۱۳ به ۱۸ درجه می‌رسد؛ با بافت کم‌رساناتر از ۱۶ به ۲۲.»

**M3 (MISLEADING), pregnancy.** j: «در شبیه‌سازی بارداری … تا ۱۰۶ درصد». Right for the *average* SAR of the fetus, maximum over seven models, optimised for efficiency **and** uniformity. The reader is not told what follows. The MHRA guide of the same chapter: use of RF shimming in pregnancy is "currently discouraged", the circularly polarised mode is the safest approach, shimming should be avoided unless supported by safety data. Corrected:
«در شبیه‌سازی هفت مدل بارداری در ۳ تسلا، بهینه‌سازی $B_1^+$ بدون قید گرما، میانگین گرمای جذب‌شده جنین را تا ۱۰۶ درصد بیشتر کرد [@yetisir2021fetal]. راهنمای بریتانیا شیم‌بندی را در بارداری توصیه نمی‌کند و راندن ربعی را ترجیح می‌دهد، مگر داده ایمنی و مدل‌سازی معتبر پشتیبان آن باشد [@mhra2026mri].»

**M4 (MISLEADING)** c, trust in the model. The 17 % and the 34 % are said beside their tables, which is good. But «برای سیم‌پیچ تنه، محاسبه تا حدود ۲۰ درصد خازن … درست است» rests on **one simulated** body coil; no built one was compared. And the 0.64 µT/A, on which every current and voltage stands, has no measurement beside it. Corrected: «برای سیم‌پیچ تنه فقط یک مقدار شبیه‌سازی‌شده برای مقایسه داریم و اختلاف با آن ۲۱ درصد است.» In f: «این ۰٫۶۴۳ از مدل است و با اندازه‌گیری سنجیده نشده است.»

**M5 (MISLEADING)** h, «پیش از کیلووات». Raising the power in small steps reads as a procedure to follow. Corrected first sentence: «آزمون توان کار سازنده یا آزمایشگاه مجاز است، با فانتوم، محفظه بسته، قطع خودکار و فرد آموزش‌دیده؛ آنچه در پی می‌آید فقط می‌گوید این آزمون چه چیزی را نشان می‌دهد، نه روش انجام آن.» Add for the high voltage: «ولتاژ هنگام پالس صدها تا بیش از هزار ولت است و سوختگی رادیویی عمیق می‌سازد.» (the depth of RF burns is from memory)

**M6 (MISLEADING)** example «از نسبت تا ولتاژ»: «ولتاژ باید ۱٫۳۵ برابر و توان ۱٫۸ برابر شود», in a head. It reads as an instruction to raise power by 80 %. Corrected: «برای این زاویه، ولتاژ ۱٫۳۵ برابر و توان ۱٫۸ برابر لازم است. آیا این توان مجاز است؟ نقشه زاویه پاسخ آن را ندارد؛ دستگاه باید گرما را جداگانه بسنجد (@sec-ch37).»

**M7 (MISLEADING)** l, stored charge: the series diode carries the *rung* current, 19 A, as the text says four lines earlier, but the charge is worked out for 29 A. In the parallel trap the diode is off during the pulse. Corrected: «برای ۱۹ آمپر میله، ۴۷ نانوکولن.» (If the diode is in the ring: 29 A and 72 nC, and say so.)

## UNCLEAR

**U1 (UNCLEAR)** figure of 7 T, left: the element is drawn with three capacitors; the text calculates with four. Draw four.

**U2 (UNCLEAR)** e, no shield: 0.16 against 0.23 holds with the Q of 154 fitted to another, shielded coil. Add «با همان ضریب کیفیت ۱۵۴ برای اتلاف‌های دیگر».

**U3 (UNCLEAR)** i, "dielectric resonance". The passage is right and agrees with both abstracts. One limit is missing: Collins and colleagues write that interference is "likely" the larger contributor in weakly conducting samples. «محاسبه نشان داد» → «محاسبه و آزمایش با فانتوم کروی نشان داد … در بافت رسانا سهم تشدید واقعی احتمالاً کوچک است». Both sources were read as abstracts; mark them so in the data table, as was done for two others. The same holds for Yarnykh, Setsompop, Vaughan and Middlebrooks.

## WISH

**S1** Dielectric pads: add the two practical limits: the pad changes the load and tuning, and its effect depends on place, thickness and filling. The heating statement (49 %, insulation removed, phantom) agrees with the abstract.
**S2** Answer «توان» (۱): «۲٫۵ برابر کمتر از واقع» is the forbidden form; write «حدود ۴۰ درصد مقدار لازم».
**S3** Table of errors in detuning, third row: name the case in clinical use: head coil transmitting inside a body coil.
**S4** Eight channels hardly better than two (0.21 against 0.22): right for this ellipse and confirmed; add «در این مدل دوبعدی». In my other bodies the gain of two channels itself changes (0.40 → 0.34 for the large body).

## Burn statements against the primary source

Contact, loop, proximity, "most frequently reported", "not immediately perceived", injuries within the operating limits, thick pads, clothing often not sufficient, no loops or crossing of cables: all are in MHRA 2.4.2 and 5.3.7. No sentence is a permission to scan people with a home-made coil; the opening warning is clear. W3, M5 and M6 are the only places that weaken it.

## Agreement with chapters 14, 32, 34: which peak for the loop that stays tuned

12.07, 4.03 and 1.82 µT and the bench 12.8 µT agree with chapter 14; 0.97 µT/√W and 1.8 kV with chapter 32. **Chapter 34 uses 13.5 µT, which it lists as a teaching assumption, without calculation or source.** Recommendation:
- **Peak current, voltage, trap and diode: 15 µT**, the limit that chapter 14 sets for this design: the fault can happen in any pulse the machine can send, not only in the 90 degree pulse. For the loop of chapter 34 (5 cm, 13.5 ohm, load 12.97 ohm): **95 V, 7.0 A, 318 W** during the pulse. Say once that at the 24 µT ceiling it is 151 V, 11.2 A, 814 W. 12.07 µT is not a worst case.
- **Average heat: the B1+rms**, not a peak with an assumed 5 % duty. 1.82 µT gives 4.7 W, the 2 µT criterion 5.7 W. The 5 % at 13.5 µT mean 3.0 µT rms, above the criterion of the book.
- Both are values for the mean field. At the flanks of the model abdomen B1+ is 1.9 times the mean, so a loop there sees up to 1.9 times the current and 3.7 times the power.

Best: `ch33` publishes `transmit_peak_limit` = 15 µT (from chapter 14) and chapter 34 reads it.

## `handover.json`: what later chapters need by name

| For | Present | Missing or to change |
|---|---|---|
| 35 | peak powers, 1 dB, 50 ohm, 2 channels | power **per port** (5.95 kW at 15 µT); power at 24 µT; reflection 0.43 (18 %) with the coil empty; `loaded_q` 58 and bandwidth 2.2 MHz; `average_power_amplifier` 176 W; diode voltage and rung current; range of loads (0.11 to 0.154 µT/√W) |
| 36 | nothing needed | the T/R isolation belongs to 35 |
| 37 | efficiency, average power | `body_share_phantom` 0.60; field per ampere empty and its factor 0.7 to 1 in the body; range of point heating of two-channel weights 0.61 to 1.34; abdomen model (axes, tissue) |
| 42 | bench efficiency, 0.66 W at 20 µT | bench power at 12.8 µT (0.27 W), current 118 mA, voltage 530 V, ring-down 7 µs (needed for the RF dead time) |

Notes in the file: `capacitor_voltage_15uT` and `port_gap_resistance_loaded` must say "shell phantom, see M1". The old chapter 35 still uses 2 µT/√kW = 0.063 µT/√W; the measured 0.154 is 4.9 µT/√kW, so its 32 kW must go.

## Sources

Opened (the writer's downloads; I read the passages that carry the chapter's numbers, only Boskamp's abstract entire): Boskamp, van Leeuwen, Kemper, Gurler, O'Reilly, Venegas, Yetisir, MHRA, K232322, K233673, K253780. Numbers agree, except W4 and W5. Clearance date of K253780, 6 February 2026: agrees. Read as abstracts: Collins, Van de Moortele, Yarnykh, Setsompop, Brink, Cloos, Middlebrooks, Vaughan. A web search found no later 7 T clearance in 2025 or 2026; that is no proof.

## Old text

What was corrected was really wrong. Dropped: the matrices of local heating with constraints (promised to chapter 37: check there), the Smith chart (I did not look for it in chapter 32), and the worked shim with a SAR constraint. No loss of a needed idea if chapter 37 takes the first and third.

## Not checked

The pad rows, the point heating and the total loss of the shim table; the end-ring mode at 157 MHz; the kT-point spread of 0.01; the 400 random coils (only their common scale, W2); the efficiencies for other gaps; the 7 T capacitor; the saddle coil; Webb 2023 and IT'IS values against the source. Measured minimum of B1+ in the abdomen: I found spreads, no map with a printed minimum at the midline.
I looked at only part of the page images (overview of pages 19 to 30 and two single pages).
