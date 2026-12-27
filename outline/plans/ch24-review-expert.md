# Chapter 24, review by the subject expert (quench protection of MRI magnets)

**Counts: WRONG 5, MISLEADING 13 (3 of them safety), UNCLEAR 4 (1 safety), WISH 4.** The main answer is confirmed by an independent program. The design is acceptable on paper **only with two complete heater circuits, and the chapter
prints no number for that case**. Safety: S1 to S4 come first.

Method: own scripts in `_render/review-ch24-expert/`: `mat.py` (materials, zone, speed), `sim.py` with output `sim.out` (quench), `small.py`, `shield.py`, `recool.py`. The quench program shares no code with the
companion: random points instead of cells, own field and inductance from loops, enthalpy as the variable, speed from the travelling-wave equation by shooting, copper in field +4.5e-11 Ωm/T instead of the NIST
curve. The conductor's critical current is the book's own fit. `comp.py` runs the companion itself for cases that it does not print; those numbers are marked "companion".
From memory: the 4.5e-11 rule, the low-temperature NbTi heat capacity, the resistivity of warm shield aluminium.

## 1. Recalculated

| Quantity | Chapter | My route |
|---|---|---|
| Energy per metre; evenly spread; one coil only | 146 J/m; 64 K; 281 / 215 / 120 / 127 K | 145.5; 64.4; 282 / 216 / 120 / 128 |
| Inductance; share of end coil; volts on pairs at 10 V | 88.4 H; 0.30; 6.0 V on the end pair | 88.45; 0.301; 1.19 / 1.83 / 6.03 / 0.95 |
| Smallest zone (estimate; cosine) | 21; 32 mm | 19 (17 with k at the mean temperature); 29 mm |
| Speed along, 500 A 5.12 T; 250 A; 1 T | 5.7; 2.5; 3.1 m/s | 6.6; 2.9; 3.5 |
| Integral at 5.12 T for 50/100/150/200/300 K | 0.53/1.40/1.90/2.25/2.75 | 0.47/1.29/1.77/2.11/2.61 (5 to 11 % less: another field law) |
| Closed, no heaters: K, by starting coil | 344 / 267 / 181 / 207 | 370 / 287 / 168 / 214 |
| the same: highest inner voltage; layer | 3.5 kV; 468 V | 3.56 kV; 516 V |
| Passive 100 Ω: K | 100 / 89 / 109 / 94 | 104 / 95 / 102 / 97 |
| the same: voltage; layer; half field; 20 mT | 740 V; 95 V; 7 to 8 s; 25 s | 739 V; 109 V; 6.9 to 7.6 s; 24 to 25 s |
| 0.5 mT line at worst: middle plane; axis; time beyond 3 m | 3.6 m; 5.4 m; 8 s | 3.58; 5.34; 8 s |
| Shunts of 1 Ω without heaters | 600 A; 6.5 m | 602 A; 6.48 m |
| Lower four heaters dead | 137 K (start in end coil); 2160 V; layer 178 V | 122 to 133 K; 2218 V; layer 198 V |
| Button | 23 s; 75 K | 22.5 s; 77 K |
| Exercise 12 | 117 K instead of 89 | 125 instead of 95 |
| Largest dB/dt | 0.34 T/s | 0.34 |
| 1500 L; peak flow; coil surface | 35 %; 12 (6 to 22) kg/s; 20 m² | 34.8 %; the same from 129/245/447 kW; 20.0 m². The heat-transfer model itself was not rebuilt |
| Pipe table below 70 kPa | 200 mm, 10 K: 69 kPa | compressible flow: 200 mm passes 10.7 / 7.6 / 4.8 kg/s of 10 / 20 / 50 K gas at 50 kPa; 250 mm 17.4 / 12.3 / 7.8. Agrees |
| Oxygen; examples 1 to 3; exercises 1, 3 to 8 | as printed | the same |

Conclusion on point 1: 89 to 109 K, 740 V, 344 K, 3.5 kV and 7 to 8 s stand. Two sound programs differ by up to 10 % in temperature, so say «حدود».

## 2. Safety of people

**S1 (MISLEADING, safety)** `_24-i-helium.qmd`, warning box; `_24-j-button.qmd`, start. The box is headed «نشانه نشت هلیوم به اتاق». A loud bang and a cloud also belong to a quench whose pipe works. MHRA 4.4.6: if the oxygen
alarm sounds **or a quench is otherwise suspected**, the examination room **and the surrounding area** must be evacuated at once; stop the scan; confirm that the extract runs, which is usually not enough alone. The chapter never says that every
suspected quench means evacuation, forgets the patient (Niloofar's question) and the neighbouring rooms, and nowhere says that it is not an emergency procedure. Replace the box:

«## هر کوئنچ یا هشدار اکسیژن: اتاق و اطراف آن تخلیه می‌شود
صدای بلند، مه سفید یا هشدار اکسیژن را نشانه خطر بگیرید، حتی اگر لوله تخلیه گاز سالم به نظر برسد. راهنمای بریتانیا می‌گوید اسکن متوقف شود و، تا جایی که برای نجات‌دهنده ایمن است، بیمار و همه افراد بی‌درنگ از اتاق و فضای اطراف آن بیرون بروند. تهویه اضطراری باید روشن باشد، ولی معمولاً به تنهایی کافی نیست [@mhra2026mri]. کسی برای برداشتن وسیله یا دیدن آهنربا برنمی‌گردد. ورود دوباره فقط با اجازه فرد صلاحیت‌داری است که اکسیژن و میدان را سنجیده باشد.
این متن دستور کار اضطراری نیست. هر مرکز باید دستور مکتوب خود را، بر پایه دستور سازنده، داشته باشد و آن را تمرین کند (@sec-ch65).»

**S2 (MISLEADING, safety)** `_24-i-helium.qmd`, key idea: «تا وقتی لوله تخلیه گاز باز و سالم است، گاز بیرون می‌رود» reads as a promise. Nobody in the room can see the state of the pipe. Ready:
«لوله تخلیه گاز برای بیرون بردن گاز ساخته شده است، ولی کسی در اتاق نمی‌تواند از سالم بودن آن مطمئن باشد؛ چند ده لیتر مایع که به اتاق برسد خطر جانی دارد. پس در هر کوئنچ اتاق تخلیه می‌شود.»

**S3 (MISLEADING, safety)** `_24-j-button.qmd`, «چه وقت باید دکمه را زد؟». The text covers the fall of the object, not the helium that follows for the trapped person and the rescuers. MHRA gives the condition for pressing exactly as the chapter does; the rest follows from its 4.4.6. Add after «پس باید جلوی آسیب سقوط را گرفت»:
«زدن دکمه خودش یک کوئنچ است: در اتاق را باز نگه می‌دارند، هر کس که برای نجات لازم نیست بیرون می‌رود و خطر کمبود اکسیژن برای فرد گیرافتاده و نجات‌دهنده‌ها هم در نظر گرفته می‌شود. ترتیب این کارها را دستور مکتوب مرکز و سازنده تعیین می‌کند، نه این فصل.»
Also in the first sentence: buttons belong **in the examination room and in the control room** (MHRA 6.2.5). Ready: «در اتاق آزمون و در اتاق کنترل دکمه‌ای با درپوش محافظ هست.»

**S4 (UNCLEAR, safety)** `_24-i-helium.qmd`, end of «فشار و لوله تخلیه گاز». Liquid air enriched in oxygen feeds a fire; MHRA A1.1.7 forbids naked flames after a quench. Also, the coldest reading, 35 K, came about 100 s after the start and the gas stayed below 50 K for almost two minutes, long after the field was gone. Ready:
«کمترین دما حدود ۱۰۰ ثانیه پس از آغاز ثبت شد، وقتی میدان دیگر از میان رفته بود. در این دما هوا روی فلز مایع می‌شود. مایع حاصل اکسیژن بیشتری دارد و آتش را تند می‌کند؛ پس شعله در نزدیکی آن ممنوع است [@mhra2026mri]. تماس با این گاز یا فلز، پوست را می‌سوزاند.»

Checked and right: when to press, controlled ramp-down otherwise, fire crew, keeping low, door propped open, inward and outward door, 20 mT notice, Medsafe 2015 («the MRU may not be connected», recall begun 11 February 2015).
Useful addition for ch 65: FDA recall of the Panorama 1.0T (`@fda2023panorama`, opened again): one explosion in 22 years because of a blocked vent. It is a clinical magnet, closer to the reader than Berkeley.

## 3. WRONG

**W1** `_24-g-protection.qmd`, «کلید جریان پایا هم باید سالم بماند»: «در کل حدود ۱۳ کیلوژول گرما می‌گیرند». The paragraph describes a switch that turns normal while the coils are healthy. The 13 kJ belongs to another event, a quench of the coils (companion: "decay of case passive 2"). With healthy coils nothing but the diodes lowers the current:
3 V over 88.45 H is 0.034 A/s, so **4 hours**, 1.5 kW at the start (about 2100 L of liquid per hour), in the end 11 MJ in the diodes. The diodes only win time. Either the switch cools again (3 V on 20 Ω is 0.45 W) and takes the current back, or the magnet must be run down on purpose.
Ready, instead of the last sentence:
«دیودها پس از گرم شدن حدود ۱ ولت افت دارند. اگر سیم‌پیچ‌ها هم در حال کوئنچ باشند، جریان در چند ثانیه می‌افتد و دیودها در کل فقط حدود ۱۳ کیلوژول می‌گیرند. ولی اگر سیم‌پیچ‌ها سالم باشند، ۳ ولت جریان را در ثانیه فقط ۰٫۰۳ آمپر کم می‌کند: حدود چهار ساعت، با توان ۱٫۵ کیلووات در آغاز. دیودها برای این کار ساخته نمی‌شوند. پس باید یا کلید زود سرد شود و جریان را پس بگیرد، یا آهنربا عمداً با گرم‌کن‌ها خاموش شود. دیود فقط زمان می‌خرد.»
Also «۱۳ میلی‌ثانیه»: 3.5 MJ/(m³K) holds only near room temperature. From 4 to 300 K copper takes 720 MJ/m³, so **9 ms**. Change the data row «۳٫۵» to «۷۲۰ مگاژول بر متر مکعب از ۴ تا ۳۰۰ کلوین (مانند مس)».

**W2** `_24-g-protection.qmd`, after @tbl-ch24-robust, and @tbl-ch24-design: the design that the group chooses at the end (two circuits) is **never calculated**; every printed number belongs to one circuit. Answer to point 2: with one circuit, half of the heaters dead gives 2.2 kV inside and 178 V between layers, above 142 V: **not acceptable**.
With two circuits of 200 Ω per section, each on all eight coils **all the way round**, one dead circuit gives:

| One circuit dead | K | inner V | layer V |
|---|---|---|---|
| each circuit covers the whole circumference: companion / mine | 99 to 114 / 102 to 119 | 820 / 811 | 108 / 123 |
| each circuit covers only half of the circumference: mine (start at 400 W) | 126 to 166 | 1380 | 210 |

So the requirement is full coverage, not "two circuits". Ready, instead of «دما در همه حالت‌ها … ارزش جای خود را دارد.»:
«در این جدول هر بار فقط یک فرض عوض شده است و دما زیر ۱۵۰ کلوین می‌ماند. ولی با خرابی گرم‌کن‌های پایینی، ولتاژ درون سه برابر می‌شود و در بدترین محل آغاز، ولتاژ میان دو لایه به ۱۷۸ ولت می‌رسد، بالاتر از کمترین ولتاژ جرقه هلیوم. گروه این طرح را **نمی‌پذیرد** و آن را عوض می‌کند: دو مدار گرم‌کن جدا، هر کدام ۲۰۰ اهم برای هر بخش، که هر یک دور کامل هر هشت سیم‌پیچ را بپوشاند. دو مدار با هم همان ۱۰۰ اهم‌اند. اگر یکی از کار بیفتد، مدل ۹۹ تا ۱۱۴ کلوین، حداکثر ۸۲۰ ولت درون و ۱۰۸ ولت میان دو لایه می‌دهد. اگر هر مدار فقط نیمی از دور را بپوشاند، این نتیجه به دست نمی‌آید.»
Then: @tbl-ch24-design «دو مدار ۲۰۰ اهمی جدا، هر کدام روی دور کامل هر هشت سیم‌پیچ»; each circuit has its own diodes; @tbl-ch24-answer, row voltage: «تا ۷۴۰ ولت؛ با خرابی یکی از دو مدار حدود ۸۲۰ ولت». Add the four cases to `cases()`; 178 V is also in no file of `expected/`.
Do not write "in all cases below 150 K": half speed **and** the lower heaters dead gives 170 K (companion).

**W3** `_24-i-helium.qmd`, «میدان متغیر»: «حدود ۹ کیلوآمپر … فشاری حدود ۱۴ کیلوپاسکال». The number uses the room-temperature 6061 tube of ch 8 (25 MS/m, 5 mm). The cold shield of this magnet is another one: ch 25 and exercise 5 of ch 8 take 2.5e8 S/m, 3 mm, radius 48 cm; time constant 0.23 s instead of 0.036 s.
Mine, with warming of the shield: 52 kA/m and about **120 kPa** at 4.4 s, when the field is still about 2.4 T (long uncut tube, so an upper estimate; 20 MPa hoop stress). Ready:
«در سپر آلومینیومی سرد کرایوستات (@sec-ch25)، اگر لوله‌ای بلند و بدون شکاف باشد، حدود ۵۰ کیلوآمپر بر هر متر طول جریان می‌گذرد. در میدانی که هنوز بیش از ۲ تسلا است، این جریان فشاری در حد ۱۰۰ کیلوپاسکال، نزدیک فشار جو، رو به بیرون می‌سازد. طراح باید سپر را برای این فشار حساب کند یا آن را شکاف بدهد تا جریان دور کامل نزند.»
Ch 25 (closed) does not mention this load: tell the coordinator.

**W4** `_24-j-button.qmd`, «سرد کردن دوباره»: energy counted twice. The 900 L cool the **whole** cold mass (4714 kg) from 63 K. That heat alone is 14.2 MJ, and the boiled liquid took 3.85 MJ: 18 MJ from a field of 11.06 MJ. The 63 K is the mean of the wire just after the quench. Ch 10 (`exm-ch10-release`) gives **51 K** for the cold mass when all liquid is boiled.
With the same function: 530 L, and (530+1500)/0.8 = about 2500 L. Ready:
«سیم در پایان کوئنچ به میانگین حدود ۶۳ کلوین می‌رسد. پس از آن که هلیوم بخار شد و گرما به بقیه جرم سرد رسید، دما حدود ۵۱ کلوین است (@sec-ch10). اگر نیمی از سرمای گاز به کار آید، سرد کردن آن حدود ۵۰۰ لیتر هلیوم می‌خواهد و پر کردن ۱۵۰۰ لیتر. با ۲۰ درصد تلفات انتقال، حدود ۲۵۰۰ لیتر.»

**W5** `_24-f-voltage.qmd`: «کمترین ولتاژی که می‌تواند جرقه بزند … ۱۴۲ ولت است، در شکافی نزدیک ۰٫۰۵ میلی‌متر». The patent's curve is for gas at **room temperature** (its tests: 73 °F). The least voltage is a property of the gas; the gap depends on density. At one atmosphere it is about 17 µm at 100 K, 3.5 µm at 20 K and 0.5 µm at 4.2 K. Ready:
«کمترین ولتاژی که می‌تواند در هلیوم جرقه بزند، از منحنی‌های نظری، حدود ۱۴۲ ولت است. در گاز هم‌دمای اتاق و هم‌فشار جو این کمینه در شکافی نزدیک ۰٫۰۵ میلی‌متر رخ می‌دهد؛ در گاز سرد، که چگال‌تر است، در شکافی بسیار کوچک‌تر [@us6876203helium].»
And soften «یک حفره کافی است» to «یک حفره ممکن است کافی باشد».

## 4. MISLEADING

**M1** `_24-g-protection.qmd`, heater energy. «ثبت اختراعی … ۲ وات در یک ثانیه» is for starting a quench at **one spot**. The model makes the outer layer of all eight coils normal: 2.9 km of wire, about 170 J up to 7.5 K without losses. The assumed 200 W for 0.1 s gives 20 J. The result survives: starting at 2 kW gives 124 K, 1.2 kV, layer 77 V (mine). Ready after the citation:
«این مقدار برای آغاز کوئنچ در یک نقطه است. عادی کردن لایه بیرونی همه سیم‌پیچ‌ها دست‌کم حدود ۱۷۰ ژول می‌خواهد. در حفاظت غیرفعال این انرژی از خود میدان می‌آید.» And one row in @tbl-ch24-robust for the later start.

**M2** `_24-j-button.qmd`, «انرژی لازم کم است … ۲۳ ثانیه». The 23 s assume that the button heats all coils at once. If the unit only starts one spot, as in the cited patent, the passive heaters do the rest: about 25 s. Ready: «در مدل ما … ۲۳ ثانیه. اگر دکمه فقط یک نقطه را گرم کند و بقیه را حفاظت غیرفعال انجام دهد، حدود ۲۵ ثانیه.»

**M3** `_24-i-helium.qmd`: «برای مقایسه، از دست رفتن خلأ ۵٫۵ کیلوگرم بر ثانیه می‌ساخت» leaves open which governs. See section 6.

**M4** `_24-b-front.qmd`: the zone length differs silently from ch 21. See section 7.

**M5** `_24-z-closing.qmd`, comparison with Guo 2009: «۱۳۵ کلوین و ۲٫۷ کیلوولت». The 2.7 kV there is only the resistive drop of the normal zone, with 0 Ω shunts; the paper's own 5 Ω case gives 100 K and 1.35 kV. Ready:
«برای آهنربایی با ۱۳ مگاژول و هشت بخش، بدون مقاومت موازی ۱۳۵ کلوین و ۲٫۷ کیلوولت، و با ۵ اهم ۱۰۰ کلوین و ۱٫۳۵ کیلوولت [@guo2009mice]؛ آنجا فقط ولتاژ مقاومتی شمرده شده است.»

**M6** `_24-g-protection.qmd`, @tbl-ch24-shunt: the maximum is shown for a start in the end coil (3.3 m), while the worst case, 3.6 and 5.4 m, stands only in prose. The room is planned with the 0.9 mT line of the book: mine, at worst 3.0 m in the middle plane and 4.6 m on the axis, instead of 2.56 and 4.16. Add: «خط ۰٫۹ میلی‌تسلا، مرز خطر دستگاه، در بدترین حالت از ۲٫۶ به ۳٫۰ متر و روی محور از ۴٫۲ به ۴٫۶ متر می‌رسد.» Zhang 2011 reports the same growth (5 m and 8 m).

**M7** `_24-h-detection.qmd`: «پژوهش‌های امروز نوار را ضخیم‌تر با مس می‌پوشانند یا کنار آن حسگری می‌پیچند» generalizes one paper. Ready: «یک پژوهش سال ۲۰۲۶ دو راه را با هم بررسی کرده است: مس بیشتر، و حسگری ابررسانا که کنار نوار پیچیده می‌شود و زودتر عادی می‌شود».

**M8** `_24-i-helium.qmd`: «در سال ۲۰۰۸ آهنربایی منفجر شد، چون پس از کوئنچ یخ راه گاز را بسته بود». The page is dated July 2008; it gives no date of the event. It was a 9.4 T laboratory magnet for mass spectrometry, and a second fault was needed: a steel flange in place of the rupture disc. `facts/magnets-systems.md` calls it NMR: correct that too. Ready:
«گزارشی از سال ۲۰۰۸: در آهنربای آزمایشگاهی ۹٫۴ تسلا، پس از کوئنچ، یخ مسیر گاز را بست و به جای صفحه پاره‌شونده یک درپوش فولادی گذاشته بودند. چند روز بعد مخزن منفجر شد [@berkeley2008magnet].»

**M9** `_24-c-hotspot.qmd`: 100 to 150 K "safe" is ten Kate's slide for high-current-density high-field magnets (confirmed: "100-150 K", "200-300 K tolerable for exceptional cases"). Say «برای آهنرباهای پرمیدان».

**M10** `companion/ch24/quench.py`, note of `gas_flow`: "5 to 15 kg/s for half and double heat transfer". The program and the text give 6.3 to 21.7. A later chapter reads this note.

## 5. UNCLEAR and WISH

**U1** `diagrams/ch24-circuit.tex`: one diode symbol per branch, pointing one way; the text needs two directions and two in series on the end pair. Draw two opposite diodes in parallel.
**U2** Point 3, forces: enough, but say why the half-failed case is harmless: the two coils of a pair stay in series and carry one current, so there is no net axial force. Ready: «حتی وقتی گرم‌کن‌های پایینی کار نکنند، دو سیم‌پیچ همسان یک جریان دارند و نیروی محوری خالص صفر می‌ماند.»
**U3** `_24-h-detection.qmd`, CLIQ: «توقف طولانی بعدی» ages. Write «توقف طولانی سوم شتاب‌دهنده». The page gives 10 and 14 units; 24 is the sum.
**H1** Program: the temperature step uses the heat capacity at the start of the step; at 4 K the first 10 ms jump about 19 K. That is the 1.1 % of energy. With enthalpy as the variable the error disappears (mine at 20 ms: 15 % before, 0.4 % after).
**H2** The old hazard table named currents induced in implants by the falling field. It is now nowhere in ch 24. One line in ch 63, with 0.34 T/s for some seconds.
**H3** The old text derived the heater delay through insulation. The new one assumes 0.1 s and tests 1 s. Enough.
**H4** The ECRI figures, Pace 2019 (0.36 T/s; about 40 s), patents US 7876100 (0.01 and 0.1 V s), 9523467 (50 and 140 kPa, both **differences** from the pipe), 9324486, CERN and Medsafe say what the chapter says.

## 6. Helium: which case governs, text for both chapters

The surfaces do not contradict each other. 19 m² is the outside of the **helium vessel**, facing the vacuum (19.6 from the radii, review of ch 25). 20.0 m² is the sum of all faces of the **eight coils**, facing the liquid. The quench governs, even with its lower value: 6.3 against 5.5 kg/s.
But vacuum loss at full field warms the magnet and will end in a quench. The sum, about 17 kg/s, is an upper estimate for that case, because part of the liquid is gone by then.

Ch 24, instead of «برای مقایسه، از دست رفتن خلأ …»:
«از دست رفتن خلأ ۵٫۵ کیلوگرم بر ثانیه می‌ساخت (@sec-ch25). آنجا گرما از سطح بیرونی مخزن هلیوم، ۱۹ متر مربع، می‌آید و اینجا از سطح خود سیم‌پیچ‌ها، ۲۰ متر مربع. پس در این طرح کوئنچ مسیر تخلیه را تعیین می‌کند، حتی با کمترین برآورد آن. بدترین حادثه، هر دو با هم است: اگر خلأ در میدان کامل از دست برود، آهنربا گرم می‌شود و کوئنچ هم رخ می‌دهد؛ جمع دو آهنگ، حدود ۱۷ کیلوگرم بر ثانیه، برآورد بالای آن است.»

Ch 25, `_25-e-vacuum.qmd`, step 1 (closed; coordinator):
«1. بدترین حادثه‌ای را که می‌تواند رخ دهد معین کنید. برای آهنربای ما، از دست رفتن خلأ ۵٫۵ و کوئنچ حدود ۱۲ کیلوگرم بر ثانیه (۶ تا ۲۲، بسته به انتقال گرما) می‌سازد (@sec-ch24). پس کوئنچ تعیین‌کننده است. از دست رفتن خلأ در میدان کامل می‌تواند خودش کوئنچ بسازد؛ برای این حالت جمع دو آهنگ را برآورد بالا بگیرید.»

## 7. Agreement with other chapters

**Ch 21 (387 against 460 W/mK, 19.8 against 21.3 mm).** Not an error. Ch 21 takes k at the mean temperature 5.39 K, ch 24 at the edge, 6.58 K; the resistivity also differs a little (3.4 and 3.5e-10). The estimate is good to a factor of about 2, so change no number. Ready, after «برای سیم ما $\ell$ حدود ۲ سانتی‌متر است»:
«در @sec-ch21 همین برآورد ۱۹٫۸ میلی‌متر شد و اینجا ۲۱٫۳. آنجا رسانندگی گرمایی را در دمای میانگین ۵٫۳۹ کلوین گرفتیم (۳۸۷ وات بر متر کلوین) و اینجا در دمای مرز، ۶٫۵۸ کلوین (۴۶۰). هر دو انتخاب مجازند، چون خود رابطه فقط با ضریبی حدود ۲ درست است. عدد قابل استفاده «حدود ۲ سانتی‌متر» است.»
**Ch 10:** 51 K against 64 K: different questions (whole cold mass after boiling; wire alone). One sentence, see W4.
**Ch 22:** energy, inductance, forces (3.90 and 0.42 MN), stray field agree. **Ch 23:** 10 V, 20 Ω, 5 MW agree; ch 23 leaves the size of the insulation test to this chapter, so name it: «آزمون عایق باید از ۲٫۲ کیلوولت، ولتاژ حالت خرابی، بیشتر باشد؛ مقدار آن را استاندارد و سازنده تعیین می‌کنند» (from 820 V after W2, still with margin).

## 8. What later chapters need from `handover.json`

Present and right: `discharge_time`, `time_to_20mT_*`, `hot_spot_*`, `highest_inner_voltage*`, `helium_energy_share`, `boiloff_rate`, `gas_flow`, `largest_field_rate`, `charge_time`, `coil_surface`, `passive_mean_temperature`. Missing:

| Key (proposal) | Value | For |
|---|---|---|
| `gas_flow_low`, `gas_flow_high` | 6.3, 21.7 kg/s | 25, 54, 65 |
| `gas_flow_with_vacuum_loss` | about 17 kg/s, upper estimate | 25, 54, 65 |
| `liquid_gone_time` (+ low, high) | 21 s (12, 43) | 54, 65 |
| `stray_05mT_quench_radial`, `_axial`, `_seconds` | 3.59 m, 5.34 m, 8 s | 54, 65 |
| `stray_09mT_quench_radial`, `_axial` | 3.0, 4.6 m (mine; calculate) | 54, 65 |
| `inner_voltage_one_circuit_dead`, `layer_voltage_one_circuit_dead` | 820 V, 108 V | 59, 65 |
| `heater_resistance`, `switch_diode_voltage` | two times 200 Ω per section, 12 V | 59 |
| `cold_mass_after_quench`, `refill_litres` | 51 K, 2500 L | 59, 65 |
| `shield_quench_pressure` | order of 100 kPa, uncut tube | 25, 28 |
| file `ch24-run-passive.csv` named in the note | field and currents against time | 28 (eddy currents), 65 |

Old chapters 28, 54 and 65 still use 4 MJ, 6.25 MJ, 50 H and "half of the liquid"; they must read these keys.

## 9. Not checked

The boiling model against an experiment; a measured quench flow or pressure of a 3 T magnet; quench-back (261 K) and the REBCO example with my own program; the first-draft simulator; HTML and e-book; IEC 60601-2-33 and EN 17527 themselves; real diode data beyond Guo 2009; NBSIR 76-837 and Simon 1992 at the source;
the ISMRM, MICE, Pace and Bottura texts were read in part, MICE, Pace and Bottura from the writer's local copies. MHRA was read in a copy already in the project (v5). Figures were seen as page images at reduced size, only two pages at full size.
