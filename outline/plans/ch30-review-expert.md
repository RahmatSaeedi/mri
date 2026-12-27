# Chapter 30: review of the expert (gradient coil engineering, vibration, insulation), 2026-12-24

**Counts: WRONG 7, MISLEADING 9, UNCLEAR 3, WISH 4.** Own programs: `_render/review-ch30-expert/src/` (`fe.py`, `train.py`, `wang.py`, `ac.py`, `field.py`, `swap.py`, `misc.py`, `extra.py`); nothing imported from the companion, only the wire files of chapter 29 read as data.

**What stands.** Forces (87.2 and 67.0 kN on one half from my sum over the wires; sum zero; the shield wins in the middle 8 cm), modes (my solid model: 494 and 818 Hz; writer 493 and 822), 27 to 30 and 79 mm/s, conduction, flow, pressure, adiabatic heating, trapezoid harmonics, A-weighting, bench table, all exercises: recalculated and right, except the points below.

## 1. Answers to the special questions

### Q1. The opening

| | Writer (thin shell) | Mine (3D elasticity, finite elements, forces from the wires) |
|---|---|---|
| excited modes, 15 GPa | 493, 822, 886, 1231 Hz | 494, 818, 873, 1162 Hz |
| 0.60 minus 0.52 ms, steady state | +8.7 dB(A) | +8.0 dB(A) |
| the same, real train of 64 lines with run-in and ring-down | not calculated | +7.3 dB(A); damping 0.009: +10; 0.05: +3.4 |

**Wang 2005 is solved.** I calculated all 12 modes of their table (one and three half waves) with the closed Love solution. The ratio (their formula / ours) is 1.057 in frequency, 1.118 in its square, for **every** mode, whether stretching or bending dominates. Only a wrong E/rho does that: a wrong length, radius, wall thickness, Poisson ratio or end condition would change the modes differently. So the paper's formula was evaluated with an E/rho 12 % larger than the printed one (for example 3.13 instead of 2.8 GPa; which of the two numbers is off cannot be known). The only mode outside the pattern, (1,5) 654.1 Hz, fits exactly if two digits were swapped (645.1). The writer's program is right. The comparison with the measurement tests the pattern of the modes, not the absolute scale.

**Stiffness and damping in opened sources.** Nobody publishes a measured pair for a whole-body tube that I could find.
- Models of head coils: 13 GPa, 1600 kg/m3, Poisson 0.4 (ISMRM 2015, 1020, and the review in Frontiers in Physics 2022, 907619, both opened); 10 GPa (ISMRM 2015, 3089, opened).
- Damping: only 0.018 as input of a model of a head coil (PMC5435555; **search excerpt only**, the page did not open). If it is a loss factor, the damping ratio is 0.009.
- The first of these also finds additional damping by currents induced in the moving copper, which grows with B0 squared: largest acceleration at 3 T above 400 g without it, 85 g with it, 62 g measured. The chapter does not mention this.
- So 15 GPa is plausible inside about 10 to 30 GPa, and 0.02 inside about 0.01 to 0.05; both remain assumptions.

**Range in which the answer keeps its sign.** My model, 10 to 30 GPa, damping 0.009 to 0.05: the slower train is louder only between about **13 and 17 GPa** and above 29 GPa. That is a **quarter** of the range, for every damping. In two thirds to three quarters of the range the two trains differ by more than 3 dB, in one direction or the other. Poisson 0.2 or 0.4 instead of 0.3 gives +12 or +4.5 dB.

**Is it honest?** The puzzle may stay; the lesson is true and real machines show it (Seginer: 0.42 ms refused, the faster 0.40 ms accepted). But the opening must say that the numbers were chosen, and the general result must be the robust one: "fewer reversals" does not decide; the distance from the modes does. See M1.

### Q2. Space between the layers

**2 mm is right, and there is better support than the writer uses.** The maker's test boards (Seeber 2007 and 2008) are 1 mm sheet plus 1 mm glass, that is 2 mm, with 3 mm copper. In a third page of the same group (ISMRM 2008, 1161, https://cds.ismrm.org/protected/08MProceedings/PDFfiles/01161.pdf, opened) three complete impregnated coils were tested between all axes: discharge began slightly below **3.5 kV**, no white pixels appeared at full drive, and the authors say there is room to **reduce** the spacing. Patent US 8674692 (opened) gives 1.5 to 3 mm conductor and says that voids can lower the inception to about 1 kV.
So: 0.5 mm cannot be defended; 1 mm needs the best resins or a coating; 2 mm is a sensible choice. "Cannot be built" is too strong for 1 mm (M3).
Voltage: chapter 31 now takes a bank of 2500 V, so the worst case between two axes is 2.5 kV, not 2.13: 1.25 kV/mm at 2 mm.

**The changed order x, z, y is the expensive part, and it is not needed.** Same field inside, new radii, my calculation in wavenumber space (check: 1 cm narrower gap gives 1.175, chapter 29 has 1.15; both layers 5 cm in gives 0.50, chapter 29 has 0.49):

| | volt-amperes | largest current density | consequence |
|---|---|---|---|
| y at 399.5 instead of 393.5 mm, shield 443 | **× 1.20** | × 1.15 | 382 → about 457 uH; 2.17 → about 2.6 kV; pitch 9.9 → 8.6 mm; strip 8.4 → 7.1 mm |
| z at 393.5 instead of 399.5 mm, shield 432 | × 0.81 | × 0.84 | 366 → about 297 uH; 2.05 → about 1.7 kV |
| z a hollow bar 7 mm high, middle at 401 mm | × 1.06 | × 1.05 | order unchanged |

y is already the axis that decides voltage and nerve stimulation. With the new order it fits neither 2250 nor 2500 V, and chapters 29, 31 and 37 change.

**My recommendation (coordinator decides): keep the order x, y, z.** The writer's own table row 2 gives 41 K for it with a filled resin of 1 W/m/K, less than the 45 K of the new order. A published 3 T body coil has exactly this order with a water-cooled z layer (Nussbaum). Then the patterns, efficiency, inductance, shielding and forces of chapter 29 **stay**; only copper thickness, resistance, heat and gaps change:

| Chapter 29 | now | after |
|---|---|---|
| copper, primary / shield | 5 / 5 mm | 4 / 3.5 mm |
| gap, primary / shield | 1 / 0.5 mm | 2 / 2 mm |
| R at 20 °C, x, y, z | 104, 113, 112 mohm | 138, 150, 149 mohm (× 1.33 for each axis; I checked the lengths) |
| R at 80 °C | 128, 139, 139 | 170, 185, 185 mohm |
| voltage at 20 °C, x, y, z | 2.09, 2.17, 2.05 kV | 2.13, 2.22, 2.09 kV |
| 45 mT/m without pause | 149, 162, 156 kW | 199, 217, 207 kW |
| EPI, direct current | 15 kW | 20 kW |
| efficiency, inductance, stray field, force | | unchanged (middle radii kept) |

If the coordinator keeps x, z, y instead, chapter 29 must design y and z again, not only correct a table.

**Sentences for chapter 29** (`_29-h-wires.qmd`)
- after «تابع جریان هر لایه را … تعیین می‌کنند»: «ضخامت ۵ میلی‌متر انتخاب نخست ما است. در @sec-ch30 عایق جای بیشتری می‌خواهد و مس نازک‌تر می‌شود: ۴ میلی‌متر در لایه اصلی و ۳٫۵ میلی‌متر در لایه پوششی. شعاع وسط لایه‌ها، آرایش سیم‌ها، کارایی و القاوری تغییر نمی‌کند، ولی مقاومت و گرمای هر محور ۱٫۳۳ برابر می‌شود.»
- replace «عایق و عبور سیم‌ها باید در همین فاصله جا شود؛ این مسئله @sec-ch30 است.» by «برای ولتاژ حدود ۲ کیلوولت میان دو محور این فاصله‌ها کم است. @sec-ch30 آن‌ها را با مس نازک‌تر به ۲ میلی‌متر می‌رساند.»
- heat, after «≈15 kW»: «با مس نازک‌تر @sec-ch30 این عدد ۲۰ کیلووات می‌شود.»
- handover: publish `clinical_{x,y,z}_resistance_built` 0.138, 0.150, 0.149 and `_built_hot` 0.170, 0.185, 0.185; keep the old names.

**Chapter 31** (y axis, hot 0.185 instead of 0.139 ohm)
- `_31-a`: flat top 163 → 217 kW at 20 °C; «گرمای سیم‌پیچ داغ، با مقاومت ۰٫۱۳۹ اهم در ۸۰ درجه، ۲۰ کیلووات» → «۰٫۱۸۵ اهم … ۲۷ کیلووات» for direct current; the ratio one thirty-first becomes about one twenty-third.
- @tbl-ch31-budget, row RI: 153, 167, 164 → about 204, 222, 218 V; sums about 2310, 2395, 2255 V. The last rise needs about **2400 V**, not 2340.
- @eq-ch31-bank: energy 4240 → about 5580 J. With 2500 V the bank becomes about **23 mF**; with 2600 V full it stays **11 mF**. Easiest repair: 2600 V, 12 mF.
- opening scene: 2181 V becomes about 2225 V at 20 °C, still below 2250. The scene survives, but the numbers of the simulation must be run again.
- Cheaper alternative: leave the scene on chapter 29's first drawing and add to `_31-j`: «این بودجه با مس ۵ میلی‌متری نقشه نخست حساب شده است. با مس نازک‌تر @sec-ch30 مقاومت ۱٫۳۳ برابر می‌شود. محور $y$ در پایان آخرین خیز حدود ۲۴۰۰ ولت می‌خواهد و بانک پر باید حدود ۲۶۰۰ ولت باشد.»

**Chapter 27** (`_27-f-iron.qmd`): replace «و در فاصله ۲۳ میلی‌متری دو لایه جا می‌شود» by «. فضای ۲۳ میلی‌متری میان لایه‌های سیم‌پیچ گرادیان با لوله‌های آب مشترک است (@sec-ch30)؛ با یک ردیف لوله، یک لایه ۶ میلی‌متری در سینی جا می‌شود.» Table 27 stays valid: it needs one layer of 6 mm. With thinner copper the ring is about 24.7 mm (403.5 to 428.2 after 2 mm insulation on each side), so two rows of 8 mm leave 8.7, one row 16.7 mm.

**Chapter 28**: nothing to change; no number of the clinical gradient build is used there.

### Q3. Heating and cooling
Conduction (45 K for one gap), flow (36 L/min), pressures and 11 s are right. Three things are not: the loss factor (W3), the water path (W1), the shield layers (W2).
Resin 0.3 W/m/K is plausible for glass-epoxy (from memory); 1 W/m/K needs a source or a measurement.

### Q4. Sound
Difference and level are separated, and the limits agree with `facts/standards-safety.md`. But the reason given for trusting the difference is not right (M2).

### Q5. Bench
Numbers right (my values: 66, 64, 65 m; 0.10, 0.034, 0.038 K/s; 5, 15, 13 %). Buildable. One safety gap: U3.

### Q6. Old text and handover: section 4.

## 2. Findings

**W1 (WRONG)** `_30-c-path`, `_30-d-water`, table 30.3 and summary table. The chosen design cools through a hollow z conductor, but the copper is 4 mm high, and the water is calculated in a separate pipe of 6 mm bore. That bore does not fit into a 4 mm conductor. A flat bore of 6.8 × 2 mm (walls 1 mm) with the same 20 circuits and 36 L/min gives 2.2 m/s and about **380 kPa**, not 48, and leaves 21.6 mm2 of copper: R of z is 2.0 times that of chapter 29, not 1.33. A bar 7 mm high with a bore of 6.8 × 4.5 mm gives about 46 kPa and × 1.42. Corrected, after table 30.3: «این جدول برای لوله‌ای جدا با قطر درونی ۶ میلی‌متر است. چنین لوله‌ای در نوار ۴ میلی‌متری جا نمی‌شود. اگر لایه $z$ خود راه آب باشد، باید بلندتر شود: در نواری با ارتفاع ۷ میلی‌متر، مجرای $6.8\times4.5$ میلی‌متری با ۲۰ مدار حدود ۴۶ کیلوپاسکال افت فشار دارد.»

**W2 (WRONG)** `_30-c-path`: «با آب در لایه $z$، یک ردیف لوله برای لایه‌های پوششی بس است». The shield layers from inside are z, x, y. y lies three gaps from pipes in the free ring, two if the z shield is hollow. Closest pitch of the y shield 16.5 mm, 3.5 mm copper: 5.2 kW/m2, 35 K for each gap. With reading along y: 104 K, or 69 K with a hollow z shield. This is hotter than the 45 K called the hottest point. Corrected: «لایه‌های پوششی هم همین مسئله را دارند. لایه پوششی $y$ بیرونی‌ترین است و سه فاصله تا لوله‌های فضای آزاد دارد. اگر خوانش روی محور $y$ باشد، برآورد ما برای آن حدود ۱۰۰ کلوین است. پس لایه پوششی $z$ نیز باید با آب خنک شود، یا رزینی با رسانندگی بیشتر لازم است.»

**W3 (WRONG)** `_30-c`, `_30-d`, derivation 3: factor 1.5 "between 1.07 and 1.76". The formula sees only the strip that carries the current. The time-varying field of the x coil also heats the **y and z copper** beside it. My two-dimensional model of the strips at 960 Hz, densest place, in units of the direct-current loss of the x layer: x itself 1.25, z and y together about 1.8 after scaling to the field from the wires (68 kA/m of a sheet density of 115). Averaged over the coil I get a factor of about **2.3 (1.8 to 3)**. The load then becomes about **38 kW (30 to 50)** and the water 55 L/min. The hot spot of x changes little if the neighbour is water-cooled (own factor 1.25 instead of 1.5: 38 K for one gap). That the neighbouring coils belong into this calculation is shown by a published model with all three axes: 0.25, 0.23, 0.24 ohm **measured** at 1 kHz for a head coil (ISMRM 2013, 2711, https://cds.ismrm.org/protected/13MProceedings/PDFfiles/2711.PDF, opened; no direct-current value given, so no ratio follows). Corrected: «جریان متناوب دو اثر دارد. جریان در بخشی از خود نوار متمرکز می‌شود، و میدان متغیر آن در مس دو محور دیگر هم جریان گردابی و گرما می‌سازد. برآورد دوبعدی ما برای مجموع، ضریبی میان ۱٫۸ و ۳ است؛ ۲٫۳ را به کار می‌بریم. این ضریب را باید روی سیم‌پیچ ساخته‌شده اندازه گرفت.» Then 25 → 38 kW, 36 → 55 L/min in d, summary, exercises, handover.

**W4 (WRONG)** `_30-b-gap`, key idea and the sentence before it. «در نمونه‌های آزمایش‌شده و بدون پوشش، این کار از حدود ۱٫۴ کیلوولت بر میلی‌متر آغاز شد». The third row of the same table is also uncoated: 1.9 kV over 2 mm is **0.95 kV/mm**, below the 1.07 of the new design. Corrected: «در نمونه‌های بدون پوشش، آغاز تخلیه جزئی میان حدود ۰٫۹۵ و ۲٫۲۵ کیلوولت بر میلی‌متر بود، بسته به رزین. پس فاصله لایه‌ها و نوع رزین را باید با هم انتخاب و با هم آزمایش کرد.» Exercise 3 and self-test 3 follow; add to table 30.1, row 3: «0.95 تا 2.25 کیلوولت بر میلی‌متر».

**W5 (WRONG)** table 30.9, Iwadate. 68.4 dB(A) is the zero-echo-time **imaging** at 1.5 T; the silent navigator had 69.4, the conventional one 102.5. Corrected row: «68.4 (تصویربرداری) و 69.4 (ناوبر)، در برابر صدای زمینه 68.3 $\mathrm{dB(A)}$ | تصویربرداری شکم، ۱٫۵ تسلا».

**W6 (WRONG)** `_30-g-shapes`: «در سیم‌پیچ گرادیان جاسازی‌شده در یک دستگاه ۴ تسلا، نخستین مد نزدیک ۷۵۰ هرتز بود». "Insert" is the name of a small coil that is put into the bore. The modes were measured with this coil **free, outside** the scanner; in the scanner the resonances were higher. Corrected: «در یک سیم‌پیچ گرادیان کوچک که برای قرار دادن در تونل دستگاه ۴ تسلا ساخته شده بود، نخستین مد نزدیک ۷۵۰ هرتز بود و تا ۳۱۰۰ هرتز ۱۵ مد دیده شد. این اندازه‌گیری روی سیم‌پیچ آزاد، بیرون از دستگاه انجام شد.»

**W7 (WRONG, small)** table 30.4, row 1: 42.2/(1 − 0.00378 × 42.2) = **50** K and **80** °C, not 51 and 81 (the program's file also says 50). The same place is 76 °C at the end of lesson d. Add there: «این عدد اثر گرم شدن مس را با ضریب ثابت دارد؛ حساب دقیق‌تر در درس بعد ۸۰ درجه می‌دهد.»

**M1 (MISLEADING)** opening and answer. The reader learns only in lesson i that the case was chosen beside a mode. Corrected, second paragraph of the opening: «همه انتظار داشتند قطار دوم آرام‌تر باشد، چون گرادیان آن کمتر برمی‌گردد. ولی در مدلی که در این فصل می‌سازیم، با یک مقدار فرضی برای سختی لوله، قطار دوم بلندتر است.» Answer 2, last sentence: «این نتیجه برای سختی فرضی ۱۵ گیگاپاسکال است. میان ۱۰ و ۳۰ گیگاپاسکال، در حدود یک‌چهارم بازه قطار آهسته‌تر بلندتر است و در بقیه آن قطار تندتر. آنچه به این انتخاب وابسته نیست این است: تعداد برگشت‌ها به‌تنهایی صدا را تعیین نمی‌کند.» Summary: add «با سختی فرضی ۱۵ گیگاپاسکال».

**M2 (MISLEADING)** `_30-i-sound`: «اختلاف دو قطار به این ضریب کمتر وابسته است، چون بسامدهایشان نزدیک است.» Not in a tube. The air in a rigid open tube of radius 0.35 m and length 1.5 m has modes about every 100 Hz here (for the sideways pattern 744, 850 and 959 Hz, a second family from 831 Hz). The path from wall to ear can differ by many dB between 833 and 962 Hz. What the model compares safely is the **vibration of the wall**. Corrected: «ضریب مشترک در تفاضل حذف می‌شود، ولی راه صدا از دیواره تا گوش در دو بسامد یکی نیست: هوای درون تونل هم تشدیدهایی با فاصله حدود ۱۰۰ هرتز دارد. پس ۹ دسی‌بل اختلاف لرزش دیواره است. اختلاف صدا در گوش می‌تواند چند دسی‌بل با آن فرق داشته باشد.» In the question, the answer and the handover call it a difference of the wall vibration, expressed in dB.

**M3 (MISLEADING)** `_30-b-gap`: «پس سیم‌پیچ با فاصله‌های این نقشه ساختنی نیست». Corrected: «فاصله ۰٫۵ میلی‌متری از همه این نمونه‌ها فراتر می‌رود. فاصله ۱ میلی‌متری فقط با بهترین رزین یا پوشش نیم‌رسانا ممکن است و حاشیه‌ای ندارد. **پس این نقشه با این فاصله‌ها قابل اعتماد نیست.**» Add the test of complete coils: «در سه سیم‌پیچ کامل یک سازنده، تخلیه جزئی میان محورها کمی زیر ۳٫۵ کیلوولت آغاز شد.» (new reference, ISMRM 2008, 1161).

**M4 (MISLEADING)** `_30-b-gap`: «هر جرقه موجی رادیویی می‌فرستد که گیرنده دستگاه آن را ثبت می‌کند». The same page of 2008 found the pulses below about 25 MHz, far below 128 MHz, and no white pixels. Corrected: «جرقه پالسی الکتریکی با پهنای باند زیاد می‌سازد. اگر بخشی از آن به بسامد گیرنده برسد، نقطه‌های بسیار روشن در داده تصویر پدید می‌آید.»

**M5 (MISLEADING)** `_30-b-gap`, voltage. 2090 and 2170 V are what the coil needs; the insulation sees what the amplifier can give, 2500 V full in chapter 31. Corrected, after the equation: «عایق را باید برای بیشترین ولتاژ تقویت‌کننده برگزید، نه برای نیاز سیم‌پیچ. با بانک ۲۵۰۰ ولتی @sec-ch31، ولتاژ میان دو محور به ۲۵۰۰ ولت می‌رسد و میدان در ۲ میلی‌متر ۱٫۲۵ کیلوولت بر میلی‌متر می‌شود.»

**M6 (MISLEADING)** derivation and «وارسی»: «دلیل آن را پیدا نکردیم». Corrected: «بسامدهای فرمول آن گزارش برای هر دوازده مد ۱٫۰۵۷ برابر بسامدهای ما است؛ تنها مد (۱،۵) بیرون از این الگو است و به نظر می‌رسد دو رقم آن جابه‌جا چاپ شده باشد. ضریب یکسان فقط از نسبت $E/\rho$ می‌آید: محاسبه آن‌ها باید با نسبتی حدود ۱۲ درصد بزرگ‌تر از عددهای چاپ‌شده انجام شده باشد. پس شکل و ترتیب مدهای برنامه ما درست است، ولی این مقایسه مقدار مطلق را نمی‌آزماید.»

**M7 (MISLEADING)** table 30.8. Rows are single points on a steep curve. At 12 GPa the writer has 0, my model −5; at 17 GPa it is +0.6, at 18 −6. Say below the table: «نزدیک جاهایی که علامت عوض می‌شود، نتیجه به ریزه‌کاری مدل هم وابسته است: مدل دومی با همان فرض‌ها در ۱۲ گیگاپاسکال ۵- و در ۱۵ گیگاپاسکال ۸+ دسی‌بل می‌دهد.» Better: replace the table by a curve of the difference against E from 10 to 30 GPa.

**M8 (MISLEADING)** lesson h and i treat the train as endless. The mode needs 1/(2π × 822 × 0.02) ≈ 10 ms to build up, and the train lasts 33 to 38 ms. My calculation for one train: 7.3 instead of 8.0 dB. One sentence in h: «لرزش پس از آغاز قطار با ثابت زمانی حدود ۱۰ میلی‌ثانیه به دامنه نهایی می‌رسد. در قطار ۶۴ سطری ما این اثر اختلاف را کمتر از ۱ دسی‌بل کم می‌کند. در قطارهای کوتاه، زمان میان قطارها هم مهم است.» The last sentence is what Seginer shows.

**M9 (MISLEADING)** table 30.9, Hutter: two changes in one number. Measured: trapezoid 920 → 507 Hz: 113.4 → 106.7; sinusoid at 507 Hz: 100.4. For the spin-echo train 877 → 507 Hz gave only 112.6 → 111.8 with trapezoids. Corrected result cell: «113 → 107 با تغییر بسامد؛ 107 → 100 با خوانش سینوسی». Heismann: the maximum includes changes of the protocol, not only slower ramps: «شیب آهسته‌تر و تنظیم پروتکل».

**U1 (UNCLEAR)** `_30-g`: «مقطع‌هایش روی هم می‌لغزند» reads as slipping layers. «تغییرشکل برشی آن در برابر خمش ناچیز نیست».

**U2 (UNCLEAR)** `_30-c`: figure and table count only the heat of x, while lesson d has three axes. In the old order y and z add their heat to the same gaps. One sentence: «اگر $y$ و $z$ هم روشن باشند، گرمای آن‌ها از همان فاصله‌های بیرونی می‌گذرد و لایه $x$ باز هم گرم‌تر می‌شود.» Also `_30-k`: «پنج‌هزار بار کمتر» → «یک پنج‌هزارم».

**U3 (UNCLEAR, safety)** `_30-k`. 72 W without a time limit heats the wire by up to 60 K in ten minutes if nothing cools it. Add as step 6: «منبع را با حد جریان و زمان‌سنج قطع خودکار به کار ببرید؛ با ۱۴ آمپر پیوسته، سیم بدون خنک شدن در ده دقیقه تا ۶۰ کلوین گرم می‌شود. جریان را پیش از جدا کردن سیم‌ها صفر کنید، چون القاوری سیم‌پیچ هنگام قطع ناگهانی جرقه می‌سازد.»

**H1 (WISH)** The inner surface of the tube is at 75 to 80 °C, a few centimetres from the patient. One sentence in e: the liner and an air gap must keep the surface that a person can touch within the limits of the standard; chapter 37.
**H2 (WISH)** Damping by induced currents (Q1) as one sentence in h, "from a model".
**H3 (WISH)** The person who stays in the room with the patient needs hearing protection too (lesson i).
**H4 (WISH)** `_30-j`: name the measured fact early in lesson h: a real 7 T machine refuses 0.42 ms and accepts 0.40 ms. It carries the puzzle better than our tube.

## 3. Citations
Opened and agreeing: Wang, Mechefske (but W6), Seeber 2007 and 2008 (bars read as 1.4/1.7 and 2.1/2.65; points 1.9 to 4.5 kV, glass transition 49 to 138 °C), Wade (18.0 °C at 6.9 kW), Zapp (785 Hz), Nussbaum (order x, y, z, z cooled; shift about one linewidth), Hutter (M9), Seginer. Abstract only: Edelstein, Moelker, Hamaguchi, Heismann, Boulant, Iwadate (W5). Price and MHRA not opened again; compared with the facts file and the reference notes.

## 4. Old text and handover
Rightly dropped: sqrt(f) from direct current, the oval bore, loads and levels without a case, the table of three classes without sources, "cure at home". Thinner than before:
- hoop stress (I B a / A): one exercise is enough; with 1200 A, 3 T, 0.3875 m, 35.6 mm2 it is 39 MPa if the copper alone carries it. A better argument for fatigue than the 0.40 MPa of the glue;
- residual torque of an asymmetric build: one sentence in f, pointing to 29;
- megohm test before the high-voltage test and mutual inductance between axes: two words in table 30.5.

| Reader | Needs, and is it published? |
|---|---|
| 31 | resistance factor for **all three** axes 1.33 (only x now); loss factor with range 1.8 to 3; force on a lead 3.6 kN/m; trip by current and time: 11 s primary, **8.4 s shield** (the smaller one decides; publish 8) |
| 37 | temperature of the inner surface of the tube, 75 to 80 °C, before the liner: missing |
| 45 | forbidden echo spacings as an example with their assumption; 3.2 Hz/K of iron; 1.9 kHz for 1 mm off centre at 45 mT/m: missing as keys |
| 50 | resin: glass transition above working temperature, conductivity 0.3 to 1, discharge test at the peak voltage; hollow copper: missing |
| 55 | bench order of work, 0.36 ohm, 440 to 470 uH, share of time 5/15/13 %: in the text, no keys |
| 57 | map at low current before resin, discharge, response of the tube cold and warm: in table 30.5, enough |

`clinical_sound_difference` should be renamed or its note changed to "wall vibration, 15 GPa assumed; sign changes with the stiffness". `clinical_middle_layer` goes if the order stays.

## 5. Not checked, and limits
- No opened measurement of stiffness or damping of a whole-body tube, and none of the thickness of insulation in a finished product.
- My loss factor is two-dimensional with scaled fields: good to about 30 %. The changed y and z coils are estimates with ideal shields on endless cylinders, good to about 5 to 10 %; not a new design.
- Tube as one isotropic material. If the layers shear more easily than that, the modes fall.
- From memory: 0.3 W/m/K for glass-epoxy. Not checked: Dittus-Boelter constants beyond recalculation, the language, pages 32 to 42 in print.
