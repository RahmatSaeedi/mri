# Chapter 29, review by the subject expert (design of gradient coils)

**Counts: WRONG 4, MISLEADING 8, UNCLEAR 3, WISH 3. The coil design itself is right: my own integration of the wires gives the printed efficiency, inductance,
resistance and voltage. The faults are in what the numbers are said to mean.** Handover values that must change: `bench_mean_power_limit` (W1),
`clinical_z_nonlinearity` (W4), `clinical_y_stray_cold_shield` (M7).

Scripts: `_render/review-ch29-expert/`. From the companion I took only the design (coefficients of the stream functions, `dump.py`). `mine.py` contours in closed form and
Biot-Savart; `ind.py` inductance as a double integral of J·J'/R in real space, and eddy currents per wave number; `nerve.py` electric field from the vector potential of the
WIRES; `bench.py`, `golay.py`, `heat25.py`, `extra.py`, `sens.py`. Two what-if tests, `designtest.py` and `lp.py`, call the companion's own design code or matrices: they are not independent.

## 1. Calculated again

| Quantity | Chapter (x, y, z) | My route |
|---|---|---|
| Efficiency, µT/m/A | 37.5, 37.5, 38.2 | 37.54, 37.48, 38.21 |
| Inductance, µH | 369, 382, 366 | 369, 382, 366 (sheets) |
| Volt-amperes, MVA; x without shield | 2.36, 2.45, 2.26; 0.96 | 2.356, 2.447, 2.258; 0.959 |
| Resistance, mΩ; closest pitch, mm | 104, 113, 112; 10.4, 9.9, 10.3 | 103.8, 112.7, 112.3; 10.40, 9.89, 10.29 |
| Largest field error, 40 cm sphere, % | 5.0, 6.0, 5.7 | 5.2, 6.0, 5.7 (whole sphere, wires) |
| Radial field at 0.48 m, wires, mT | 2.8, 3.0, 2.4 | 2.8, **3.2**, 2.4 |
| Missing gradient after 1 ms, x: no shield / shield | 44 / 1.3 % | 44 / 1.7 % (shells of infinite length) |
| E on the skin at 200 T/m/s, V/m | 4.97, 8.76, 4.19 | 4.97, 8.73, 4.21 |
| Ratio to the threshold, full swing | 1.26, 2.21, 1.06 | 1.25, 2.20, 1.06 |
| Bench: mT/m/A | 0.71, 1.22, 1.16 | 0.710, 1.222, 1.156 |
| Bench: µH; Ω; V; W | 441, 460, 466; 0.36, 0.35, 0.36; 24, 14, 15; 72, 24, 27 | 439, 459, 466; 0.364, 0.353, 0.358; 23.7, 14.2, 15.2; 72, 24, 27 |

Also right: Maxwell pair and its table, Golay places and 6.13 µT/m/A, 575 and 144 Hz, 426 Hz (200 ppm), 87 kN, 3.9 kN m, 15 kW, both 0.77 and 0.79 MVA.
"Four times" is right for the gradient along B0 (and upwards) against the clinical **axial** coil.

## 2. Findings

**W1 (WRONG)** `_29-l-bench.qmd`, heat; `bench_mean_power_limit` = 0.1 W. Now: «برای آنکه میدان بیش از ۱۰ ppm تغییر نکند، توان میانگین باید کمتر از ۰٫۱ وات باشد، یا …».
The arithmetic is right, the limit is not one of this machine. Chapter 20 allows **0.3 K (360 ppm)** between two frequency updates, that is 3.6 W with **no** update even in
the steady state. Chapter 27 updates every 1.2 s; 10 degrees of phase at 20 ms then allow 1.16 Hz/s, and 1 W gives 0.048 Hz/s: 24 W. The chapter's own row (0.44 W) and
the STIR protocol of chapter 16 (16 readouts of 0.94 ms at 10 mT/m per 1.2 s, with ramps: 1.1 W for the readout along the bore, phase coding and crushers extra) both
break 0.1 W, yet both work: 1.1 W for 576 s shifts the field by 13 ppm = 29 Hz against 1064 Hz per pixel. Uneven heat: even if the whole 0.3 K stood
between top and bottom it would add 170 ppm, to 660 (95 %: 900) after shimming, below the 1600 of chapter 20. So 0.1 W is **not** a usable figure for chapters 31 and 55.
Corrected: «پس بیشینه‌ها شدنی‌اند، ولی کار پیوسته با آن‌ها نه. حد @sec-ch20 میان دو تنظیم بسامد ۰٫۳ کلوین، یعنی ۳۶۰ ppm، است. اگر بسامد هیچ‌گاه دوباره تنظیم نشود، توان میانگین باید کمتر از
$12\times0.3=3.6$ وات بماند. توالی @sec-ch16 با خوانش در طول تونل، فقط برای خوانش حدود ۱ وات می‌خواهد: در ۱۰ دقیقه حدود ۱۳ ppm یا ۲۹ هرتز، در برابر ۱۰۶۴ هرتز پهنای یک پیکسل. با تنظیم مکرر بسامد (@sec-ch27) رانش یکنواخت
دیگر حد اصلی نیست؛ گرمای نابرابر حد اصلی است.» Then keep the two sentences on uneven heat. Publish `bench_mean_power_limit` = 3.6 W, note "0.3 K of chapter 20, no frequency update, 12 W/K". Main idea box: «… در آهنربای دائمی، گرمای میانگین گرادیان
حدی جدا از بیشینه جریان و ولتاژ است.»

**W2 (WRONG)** `_29-c-arcs.qmd`, «دو ایراد» and «با شش سیم نمی‌توان …». The second fault is not a fault by the chapter's own measure (@eq-ch29-error). On the whole 40 cm
sphere the Golay coil has **5.3 %**, and with the return arcs at 70 cm **4.9 %**: the same as the final x coil (5.2 %). The slope at 20 cm along the bore, given as the defect
(84 and 82 %), is **79 %** in the final coil. The real gain of spread wires is energy: the short Golay coil with each arc as a 6 cm wide bundle needs about 1.7 MVA (my
estimate), the spread coil without shield 0.96. A small error (1 or 3 %) and a shield also need free wires. Corrected: «ایراد دوم در میدان نیست. با کمان‌های برگشت در ۷۰ سانتی‌متری، طول درست می‌شود و بیشترین خطا در کره
۴۰ سانتی‌متری، طبق @eq-ch29-error، ۴٫۹ درصد است. ایراد در تمرکز جریان است: هر کمان ۷۳۴۵ آمپر-دور را در نواری باریک می‌برد. میدان کنار آن بسیار قوی است و انرژی زیادی ذخیره می‌کند. برای خطای کمتر، برای پوشش فعال و برای انرژی کمتر باید
سیم‌ها را پخش کرد و جای هر سیم را آزاد گذاشت.» Main idea: drop «ولی جمله‌های بالاتر باقی می‌مانند» or add «و جریان را در چند کمان متمرکز می‌کنند».

**W3 (WRONG)** `_29-h-wires.qmd`, «پس تقویت‌کننده‌ای با ۱۲۰۰ آمپر و ۲۲۵۰ ولت برای هر محور کافی است». For y it is not. It needs 1201 A before any pre-emphasis. With copper 60 K
hotter (the chapter's own case) 2174 V becomes 2206 V. With 1.3 % pre-emphasis and 3 % for the leads (my assumption) it is about 2300 V and 1217 A, before the
extra resistance at high frequency (skin depth 2.1 mm at 1 kHz, strip 5 × 8.4 mm). Corrected: «پس تقویت‌کننده ۱۲۰۰ آمپر و ۲۲۵۰ ولت فقط روی کاغذ و بدون حاشیه کافی است. با مس ۶۰ درجه گرم‌تر، ولتاژ $y$ به ۲۲۱۰ ولت می‌رسد، و
پیش‌تأکید، سیم‌های رابط و مقاومت بسامد بالا هنوز حساب نشده‌اند. @sec-ch31 باید حدود ده درصد حاشیه بگذارد یا نرخ محور $y$ را کم کند.» Same remark for the answer in lesson j and for exercise 4.

**W4 (WRONG)** Handover: `clinical_z_nonlinearity` = 0.05, table and wires 0.057. The key publishes the limit of the sheet, not the result. Publish the wire values 0.052, 0.060, 0.057.

**M1 (MISLEADING)** `_29-h-wires.qmd`, «برنامه سیم را نمی‌شناسد، مگر آنکه حد سیم را در مسئله بنویسیم», «حد ما ۱۵۰», and the main idea. Tested: **without** any limit on the
wires the chosen design is identical (2.356 MVA, 115 kA/m, 10.4 mm). The limit is never active. What made the coil buildable was giving up the wishes. And with
the wishes kept, no limit helps: the smallest possible density is 464 kA/m, pitch 2.6 mm (linear program). Corrected, after «حد ما …»: «با خواسته‌های مریم این حد دست‌یافتنی نیست: کمترین چگالی ممکن
۴۶۰ کیلوآمپر بر متر است. پس باید از خواسته‌ها کم کرد. در طرح انتخاب‌شده بیشترین چگالی ۱۱۵ کیلوآمپر بر متر است و حد سیم دیگر اثری ندارد؛ آن را نگه می‌داریم تا اگر خواسته‌ها تنگ‌تر شد، برنامه هشدار دهد.»

**M2 (MISLEADING)** `_29-j-nerve.qmd`, table and warning: valid for whom? The result holds for one centred 40 × 20 cm body. My runs, ratio at full swing (x, y, z): 34 × 20 cm 1.25, 1.92,
0.99; 45 × 25 cm 1.56, 2.45, 1.29; **50 × 30 cm 1.85, 2.70, 1.51**; body 5 cm off centre 1.31, 2.30, –. So for a large person the "80 %" slew rates fall from 99, 48, 126 to **59, 38, 77**. The model also leaves out
fat, muscle and bone (Roemer: inhomogeneous models give local peaks and lower thresholds), arms and skin contact loops, and combined axes. The threshold is a mean of the population. Add to the warning box: «عددها برای بدنی با مقطع ۴۰ در ۲۰
سانتی‌متر در مرکز تونل است. برای بدن ۵۰ در ۳۰ سانتی‌متر، همین محاسبه نسبت‌های ۱٫۸۵، ۲٫۷ و ۱٫۵ می‌دهد و نرخ‌های ردیف آخر به ۵۹، ۳۸ و ۷۷ می‌رسد. چربی، استخوان و حلقه‌ای که با تماس دست و بدن بسته می‌شود در مدل نیست و می‌تواند میدان را در نقطه‌ای بیشتر کند. آستانه هم میانگین افراد است؛ پس حتی
زیر ۸۰ درصد، کسی ممکن است تحریک را حس کند.» Caption of the last row: «… برای ۸۰ درصد آستانه، بدن مدل».

**M3 (MISLEADING)** Same lesson, «برای سیم‌پیچ‌های سر اختلاف حدود ۲۰ درصد بود» [@roemer2020pns]. The source: about 5 % for ONE body coil, measured for y and xy only (table 6; x and z were not
measured); about 20 % for the **symmetric** head coil and only with 0.669 ms instead of 0.36; for the **asymmetric** head coil 60 to 70 %. The asymmetric kind is the subject of the next lesson. Corrected: «پژوهشگران با همین مدل ساده، آستانه یک سیم‌پیچ بدن را در
راستای $y$ و در راستای میان $x$ و $y$ با اختلاف کمتر از ۱۰ درصد نسبت به آزمایش با داوطلبان پیش‌بینی کردند. برای سیم‌پیچ سر قرینه، با ثابت زمانی دیگری، اختلاف حدود ۲۰ درصد و برای سیم‌پیچ سر نامتقارن ۶۰ تا ۷۰ درصد بود [@roemer2020pns].»
A good check to add: their coil has a calculated 55 T/m/s and 19.7 mT/m on y, ours 50 and 18.1; measured 59.5 and 20.9, which gives **1.9** instead of 2.2 at full swing.

**M4 (MISLEADING)** Same lesson, threshold: «این مقدارها برای تنه انسان به کار رفته‌اند». Roemer says more: the standard **prescribes** 2.2 V/m and 0.36 ms for body coils when the limit is calculated from the electric field. And
the text never says how this relates to the rule of chapter 15. Corrected: «به نوشته این پژوهشگران، استاندارد IEC 60601-2-33 همین دو عدد را برای سیم‌پیچ بدن تعیین کرده است. رابطه @sec-ch15 با ۲۰ تسلا بر ثانیه راه دوم همان استاندارد است؛ راه سوم، آزمایش با داوطلبان است.
راهنمای بریتانیا حدهای ۸۰ و ۱۰۰ درصد را از ویرایش ۲۰۲۲ نقل می‌کند [@mhra2026mri]. متن خود استاندارد را ندیده‌ایم.» (Roemer 2020 cites an edition before 2022; that 2.2 V/m stands unchanged in edition 4 is not checked.)

**M5 (MISLEADING)** `_29-l-bench.qmd` and «وارسی‌ها»: our transverse model "0.76 instead of 0.95; آرایش سیم‌ها یکی نیست". The pattern is not the reason. Table I of de Vos gives **their own simulation 0.81 and 0.82**, measured 0.95 and 1.02: the measurement is 17 and 24 %
above their simulation; we are 6 % below it. Hand check: a long cos 2φ pattern with N turns per eye gives at most µ0N/a² = 0.78 mT/m/A for 12 turns at 139 mm. The measured
R, L and efficiency exceed ours by 1.17, 1.45 and 1.25, as if the coil had about 1.2 times the turns (N, N², N); that is my inference, the paper does not say it. Our own coil agrees with the hand rule (1.24 against
1.22), so 15 A and 30 V stand. If a real coil behaved like theirs, the current would be lower and the voltage at most 20 to 25 % higher (14 → 18 V): still inside. Corrected: «… برای سیم‌پیچ عرضی ۰٫۷۶ می‌دهد. شبیه‌سازی خود آن گروه ۰٫۸۱ و اندازه‌گیری آن‌ها ۰٫۹۵ است. پس مدل ما
به شبیه‌سازی آن‌ها نزدیک است؛ علت اختلاف هر دو با اندازه‌گیری در مقاله نیامده است.» In «وارسی‌ها» replace «با آرایش متفاوت سیم‌ها، این فقط مرتبه عددها را تأیید می‌کند» accordingly.

**M6 (MISLEADING)** `_29-a-pair.qmd` / `_29-h-wires.qmd`: "error 5 %" sounds harmless. It is the error of the FIELD. The local gradient at the edge is what stretches a pixel: on the coil's own axis at 20 cm it is **0.73, 0.76 and 0.77** of the centre (x, y, z), so an uncorrected
pixel there is squeezed by about a quarter, and slice thickness and b-value change with it; software moves pixels but does not bring back resolution. Add after the design table: «خطای ۵ درصد خطای میدان است. شیب میدان در لبه کره بیشتر عوض می‌شود: در ۲۰ سانتی‌متری، گرادیان محلی فقط ۷۳ تا ۷۷ درصد مقدار مرکز است. نرم‌افزار جای
پیکسل‌ها را اصلاح می‌کند، ولی تفکیک مکانی کمتر آنجا را برنمی‌گرداند.» Also qualify «و نرم‌افزار آن را اصلاح می‌کند» in the reason for the 6 %.

**M7 (MISLEADING)** Residual at the cold shield, y: 3.0 mT; my finer grid along z finds **3.2** at z = 0.73 m. Change table, handover and «یک‌ونیم برابر» to «۱٫۲ تا ۱٫۶ برابر».

**M8 (MISLEADING)** `_29-g-shield.qmd` with chapter 8: peak field and lost gradient are two measures. The peak falls 17 → 2.8 mT (1/6), the lost gradient after 1 ms 44 → 1.3 % (**1/34**; with my infinite shells 1/26). The cause is the second limit (eddy field in the sphere): the companion's own run without it keeps the same peak field but loses 8.6 %. Add: «بیشترین میدان در سپر به یک‌ششم می‌رسد، ولی کمبود گرادیان
به کمتر از یک‌بیستم، چون میدان جریان‌های گردابی در کره را هم جداگانه محدود کرده‌ایم. بدون این حد، با همان بیشترین میدان در سپر، کمبود ۸٫۶ درصد می‌شود.»

**U1 (UNCLEAR)** `_29-l-bench.qmd`: «در سیم‌پیچ گرد بالینی» → «در سیم‌پیچ محوری دستگاه بالینی»; the clinical x coil also has the full companion field.
**U2 (UNCLEAR)** `_29-i-forces.qmd`: 87 kN is for one side of the middle plane. The middle of the tube feels 2 × 87 = 175 kN (18 t) one way and each end 87 kN the other way. Add: «نیمه دیگر لوله همین نیرو را در همان جهت دارد؛ وسط لوله روی هم ۱۷۵ کیلونیوتن می‌بیند.»
**U3 (UNCLEAR)** `_29-g-shield.qmd`, «۵۸ و ۱۰۵ میلی‌ثانیه»: the two terms have opposite signs (−2.4 and +3.9 %), so the residual does not decay for 50 ms. One clause, chapter 31 needs it.

**H1 (WISH)** One sentence that heat goes to three coils at once: the 15 kW is x alone.
**H2 (WISH)** From the old text: design on surfaces of any shape (boundary elements) and open design tools; one line with a pointer.
**H3 (WISH)** The 1.7 mm between layers (5 mm strip, 6 mm step) for insulation and crossings: name it as a task for chapter 30.

## 3. Finished chapters: decisions

- **Chapter 8, shield 1/20: stays.** Its row is a missing gradient (2.1 %), and this coil reaches 1.3 (1.7) %. Add under the table: «سیم‌پیچ @sec-ch29 این کمبود را به ۱٫۳ درصد می‌رساند، با آنکه بیشترین میدان در سپر فقط شش برابر کم می‌شود.»
- **Chapter 25, 1 mT: conclusion stays, one sentence added.** I calculated the heat behind the steel wall. With the EPI of chapter 15 (18.6 mT/m) the cold shield takes **4.7 W (x, y) or 6.8 W (z)** while the train runs; 1 mT over the whole shield (5.1 m² × 1.3 W/m²) gives 6.5 W. At 45 mT/m, 1 kHz without pause: 23 (x, y) and 34 W (z), as much as
  the whole load of the shield (26.4 W). The steel wall takes 270 to 400 W during the train. Text after «چند متر مربع سپر چند وات می‌گیرد»: «سیم‌پیچ @sec-ch29 در سپر تا ۳ میلی‌تسلا می‌سازد، ولی فقط در گرادیان کامل و در چند ناحیه کوچک. محاسبه با دیواره فولادی، برای خوانش اکوپلنار @sec-ch15، ۵ تا ۷ وات در سپر می‌دهد؛ همان اندازه برآورد ما. نوسان پیوسته
  ۴۵ میلی‌تسلا بر متر در ۱ کیلوهرتز ۲۳ تا ۳۴ وات می‌شود، به اندازه کل بار سپر.» Then «برای سپر مهم نیست» → «در اسکن معمول برای سپر مهم نیست». No vibration in this figure.
- **Chapter 15, nerve.** Effective radius of THIS coil, from the electric field and with the axis weights taken out: 0.28 (x), **0.40** (y), 0.27 m (z), against 0.34. The chosen EPI left-right stays allowed (78 % of the normal limit; chapter 15: 93). Front-back stays forbidden (136 against 117 %). The **spiral** at 91 T/m/s does not hold: 117 % of the
  normal limit on y. Add to `_15-f-nerve`: «در طرح @sec-ch29، محاسبه میدان الکتریکی شعاع مؤثر ۰٫۲۸ متر برای چپ به راست و ۰٫۴۰ متر برای جلو به عقب می‌دهد. انتخاب گروه مجاز می‌ماند.» and to `_15-h-paths`: «با شعاع ۰٫۴۰ متر @sec-ch29، همین مارپیچ به ۱۱۷ درصد حد می‌رسد و باید آهسته‌تر شود.»
- **Chapter 15, smaller sphere** (`_15-i-field`, line 19): true, small. «… در بدن $dB/dt$ کمتری می‌سازد؛ در سیم‌پیچ تمام‌بدن @sec-ch29، کره ۳۵ به جای ۴۰ سانتی‌متری میدان الکتریکی را فقط ۵ درصد کم می‌کند.»
- **Chapter 27, trays:** its files now say 0.415 m, inside the free ring 0.404 to 0.427. Settled; delete the line in the plan of chapter 29.
- **Chapter 26:** the coils take 14 mm, not 10 to 12; free radius 111 to 118, not 113 to 122. `_26-i-errors`: «سیم‌پیچ گرادیان بدون پوشش فعال ۱۴ (@sec-ch29) … شعاع ۱۱۱ تا ۱۱۸ میلی‌متر می‌ماند».

## 4. What later chapters need from the handover

Present and right: efficiencies, L, R, currents, voltages, radii, lengths, strip width, wire length, E-field. **Missing, proposed names:**
- **30:** `clinical_{x,y,z}_loops` ([80,56], [80,56], [60,50]), `_psi_max` ([23950,16330], [24270,16640], [35900,29640] A), `_copper_mass` (107, 103, 113 kg), `_closest_pitch`, `_power_45mT` (149, 162, 156 kW), `clinical_epi_heat_y`, `_z`, `clinical_{x,y}_push_primary`, `_push_shield` (87.5 and 67.3; 90.0 and 69.5 kN, each side of the middle plane), `_half_moment`
  (−1510 A m², 4.5 kN m opposite on the halves), `clinical_free_ring` (0.404 to 0.427 m), and the wire paths as a file.
- **31:** `clinical_{…}_energy` (265, 275, 254 J), `_eddy_terms` (amplitudes with sign, time constants), `_resistance_hot`, a note that y needs a margin (W3); bench as W1.
- **45:** `clinical_{…}_nonlinearity` from the wires (W4), a small field table or harmonic coefficients per axis, `_edge_gradient` (0.73, 0.76, 0.77), `clinical_concomitant_transverse_20cm` 575 Hz, `_axial` 144 Hz, `bench_concomitant_10cm` 426 Hz.
- **54:** `clinical_peak_power_per_axis` 2.7 MVA, mean heat to the cooling water, three pairs of leads through the filter panel (1200 A, 2250 V), bench 15 A, 30 V.
- **37, 63:** `clinical_{…}_nerve_slew_80` (99, 48, 126) with the body, and the 50 × 30 cm values (59, 38, 77).

## 5. Sources

Opened and right: Blasche 2017 (76/66 cm, 900 A, 2250 V, fifth power), Wade 2014 (68 cm, 519 µH, 101 mΩ), de Vos 2020 (see M5), Roemer 2020 (see M3, M4), MHRA 2026 (80 and 100 %), MAGNUS abstract 2018, FDA K241242, Cima.X, GE 2025 (8 MVA), Impulse.

## 6. Not checked

- Roemer and Rutt 2021 (1/1.8, 1/2.8, 12, 30, 25 %), Foo 2018 (0.129 mT/m/A, 0.234 mH) and Connectome 2.0: the sites refused my program. For the last two the facts file says that they were opened.
- The text of IEC 60601-2-33. Resistance at high frequency, vibration, heat path of the bench coil: no calculation.
- The energy of the Golay coil (1.7 MVA) depends on the assumed 6 cm bundle. Old text: compared by headings and by the sections on eddy currents, design and nerve, not line by line. Figures: seen on reduced pages, not measured; the closing section only as source.
