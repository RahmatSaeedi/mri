# Chapter 25, review by the subject expert (cryogenic engineering of superconducting magnets)

**Counts: WRONG 5, MISLEADING 9, UNCLEAR 3, WISH 5.** The 10-day answer stands as an estimate for this design, but only with its range (about 6 to 18 days).

Method: own scripts `_render/review-ch25-expert/check.py`, `check2.py`, `lead.py`. Nothing is imported from the companion. Input data typed in: strap table, NIST fit
coefficients, map nodes; the helium enthalpy table is read from `companion/ch10/data`. Sources: the PDFs in `_render/scratch-ch25/src` (downloaded by the writer) were read
again at the cited places; the GE patent, and the Philips (3 T), GE and Siemens releases were opened on the web.

## 1. Recalculated: agrees

| Quantity | Chapter | My route |
|---|---|---|
| Bore wall hoop / axial stress; end force | 15 / 34 MPa; 286 kN | the same |
| Collapse, 8 mm: long tube / closed ends; factor for 6 mm | 24 / 561 kPa; 2.7 | 24 / 561 kPa; 2.69 |
| Strap integrals, 4.2–50 and 50–293 K | 9.24 and 152 W/m | 9.24 and 152.1 |
| Radial strap: load, pull, stress at 260 mm² | 144 kN, 51 kN, 200 MPa | 144.2 kN, 51.0 kN, 196 MPa |
| Shield blanket, equation, 30 layers | 1.08 W/m² | 1.077 |
| Surfaces 21 and 19 m² | assumed | 21.1 and 19.6 from the radii: right |
| Budget at 50 K | 26.0 / 1.29 W | 26.02 / 1.287 |
| Residual gas, accommodation 0.45 | 0.08 W at 1e-4 Pa | 0.083; Parma table 4 gives 0.4 at 80 K, 0.6 at 20 K, 1 at 4 K, so 0.45 is right |
| Loss of vacuum | 114 kW, 5.5 kg/s, 44 L/s | the same; Parma: 0.6 W/cm² with 10 layers |
| Lead 500 A, copper RRR 100 | 21.2 W | 21.1 W (own march along the lead) |
| Same lead at 600 A | "very hot" | steady state exists: 31 W, hottest point about 350 K; no steady state at 700 A |
| dp/dT; 7 L; 0.7 L | 95 kPa/K; 4.9 h; 0.5 h | the same |
| Eddy heat, 1 mT at 1 kHz | 1.3 W/m² | 1.26 |
| Hold time, use of gas 1 / 0.5 / 0 | 15 / 10 / 3.7 days | 15.4 / 10.3 / 3.7 days |

The map nodes agree with the maker's drawings to the thickness of the lines. Examples and exercises 1, 3, 4, 6, 7, 9, 10 are right.

## 2. Findings

### WRONG

**W1 (WRONG)** `_25-c-supports.qmd:19-24, 40`: the axial straps do not meet the chapter's own requirement.
Now: «چهار تسمه دیگر در راستای محور کشیده شده‌اند» and «گروه برای هر جهت ۳ برابر g را فرض می‌کند».
Problem: straps only pull. The cited patent fixes two axial straps to each end face, so an axial jolt loads **two**, not four: 144/2 = 72 kN, 277 MPa in 260 mm². The limit is 200 MPa.
Two repairs. (a) Axial 2 g: 185 MPa, no other number changes; the CTU Code gives at most 0.8 g on the road. (b) Keep 3 g: axial straps of 370 mm²; total 35.6 cm², 0.094 W and 2.2 W, budget 1.30 W, hold time 10.2 days. I advise (a).
Ready, instead of «گروه برای هر جهت ۳ برابر $g$ را فرض می‌کند و شرط می‌گذارد»:
«گروه برای بار قائم و بار پهلویی، هر کدام جداگانه، ۳ برابر $g$ و در راستای محور آهنربا ۲ برابر $g$ را فرض می‌کند و شرط می‌گذارد»
Ready, after the choice of 260 mm²:
«زهره ۲۶۰ میلی‌متر مربع انتخاب می‌کند. از چهار تسمه محوری، دو تسمه به هر سر آهنربا وصل‌اند و با هر تکان محوری فقط دو تسمه کشیده می‌شوند. نیروی ۲ برابر $g$ برابر ۹۶ کیلونیوتن است و هر تسمه ۴۸ کیلونیوتن می‌برد؛ با همین مقطع تنش ۱۸۵ مگاپاسکال می‌شود و پذیرفتنی است.»
Also: row «شتاب حمل‌ونقل» of @tbl-ch25-data, the strap row of @tbl-ch25-design, assumption A-501.

**W2 (WRONG)** `_25-c-supports.qmd:68`: the direction of the effect of cooling.
Now: «تسمه‌ها را هنگام نصب می‌کشند، چنان که پس از سرد شدن هم هیچ‌کدام شل نشود».
Problem: these straps join a cold mass that shrinks to a warm vessel that does not. Cooling **tightens** them. Between fixed ends the strap's own contraction (1.1 mm in 0.6 m) alone adds
about 115 MPa (E = 61.7 GPa, Tobler). A radial strap fixed to the end face at 0.49 m gains about 265 MPa. That is more than the whole allowance. The patent says the same: the preload is applied
"by the thermal contraction of the helium vessel". The 200 MPa at 3 g holds only if the cold preload is about 100 MPa, because then the upper straps reach 200 MPa just as the lower ones go slack.
Ready:
«تسمه شل ضربه می‌زند، پس تسمه‌ها باید پیش‌کشیده باشند. ولی سرد شدن آن‌ها را سفت‌تر می‌کند: جرم سرد و خود تسمه کوتاه می‌شوند و دیواره گرم ثابت می‌ماند. اگر دو سر تسمه صلب بسته شود، فقط کوتاه شدن خود تسمه حدود ۱۱۵ مگاپاسکال به تنش آن اضافه می‌کند و جابه‌جایی جرم سرد بیش از این. به همین دلیل سر گرم تسمه را روی دسته‌ای فنر می‌بندند و کشش آن را چنان تنظیم می‌کنند که در حالت سرد حدود ۱۰۰ مگاپاسکال باشد. آن‌گاه با تکان ۳ برابر $g$ تسمه‌های بالایی به ۲۰۰ مگاپاسکال می‌رسند و تسمه‌های پایینی تازه در آستانه شل شدن‌اند.»
Then: «سفتی آن‌ها، بدون فنرها، …» (springs lower the 107 MN/m and the 23 Hz). The spring pack is from memory; the contraction is computed.

**W3 (WRONG)** `_25-j-hold.qmd:52`: «اگر سطح سرد براق و تمیز باشد، برنامه ۱۴ تا ۲۰ روز می‌دهد».
Problem: the program scales the 13.8 mW/m² of the bare foil with the **blanket** equation, about T². A bare surface follows T⁴, and the shield is at 59 to 72 K here. Correct: **12 to 18 days**
(11.7 and 18.3). So the insulation alone does not explain the 22 days of the maker; at half use of the vapour it adds only 1.4 days. Named cause not tested by changing it alone.
Ready: «طرح ما بدتر است. عایق سمت سرد فقط بخشی از این اختلاف را توضیح می‌دهد: اگر سطح سرد براق و تمیز باشد، زمان ماندگاری ۱۲ روز با $\eta=0.5$ و ۱۸ روز با $\eta=1$ است. بقیه به تماس بهتر بخار با سپر و به گرمای کمتر سپر و سردساز خاموش برمی‌گردد. پس ۱۰ روز برای طرح ما برآوردی محتاطانه است، نه یک حد اثبات‌شده.»
Program: `hold()` and `operate()` need a T⁴ branch for the foil. The row «سطح سرد براق» of @tbl-ch25-variants changes from 0.49 to about 0.46 W.
Also `_25-g-cooler.qmd:60`: «همان مقداری که در @sec-ch10 دیدیم» is a coincidence. Ch 10 has a shield at 50 K and no seam, wires or gas in the neck; the same surface with the items of Ch 25 gives 0.60 W at 50 K. Delete that clause.

**W4 (WRONG)** `_25-e-vacuum.qmd:3`: «با این آهنگ، پر شدن یک بادکنک چند سال طول می‌کشد!».
A balloon of 3 L holds 300 Pa·m³; at 1e-10 Pa·m³/s that takes 3e12 s, about 95 000 years. Ready: «با این آهنگ، پر شدن یک بادکنک نزدیک صد هزار سال طول می‌کشد!» The scene becomes stronger.

**W5 (WRONG)** `_25-g-cooler.qmd:43`, data table line 154, caption of `tbl-ch25-coolers`: «اندازه‌گیری روی همین خانواده سردساز … گزارش می‌کند».
The source (slide 4, "Cryocooler model") lists these as properties of the cooler, "max. 15 %", "less than 10 %", "max 5 %", beside a figure credited to the maker. The group did not measure them; its own tests are the load map on later slides.
They are upper limits, so «پس از ۱۴ ماه هیچ حاشیه‌ای ندارد» is the worst case, not the expected one.
Ready: «یک گروه پژوهشی برای همین خانواده سردساز این حدهای بالا را فهرست می‌کند: افت توان کمتر از ۱۰ درصد در ۱۰ هزار ساعت کار (حدود ۱۴ ماه) و حداکثر ۵ درصد در دمای محیط بالا [@wirths2019loadmap].» and «در بدترین حالت، مدل ۱٫۵ واتی پس از ۱۴ ماه هیچ حاشیه‌ای ندارد.» Data table: «حدهای بالای فهرست‌شده برای مدل ۱٫۵ وات».

### MISLEADING

**M1** `_25-j-hold.qmd:12`: 500 L as lowest level is "consistent" with the maker's 70 to 80 %.
The maker speaks of magnets **in transport** after 25 days without cooling; the consequence named is a new cool-down. It says nothing about a magnet at 3 T. For a magnet at field this level is a free assumption, and it moves the answer as much as the insulation: usable 700 L gives 7.3 days, 600 L 6.3 days.
Ready: «کمترین سطح مجاز را ۵۰۰ لیتر فرض می‌کنیم؛ پس ۱۰۰۰ لیتر در اختیار داریم. این سطح را در دستگاه واقعی سازنده تعیین می‌کند. اگر سطح مجاز ۸۰۰ لیتر باشد، پاسخ این درس از ۱۰ به حدود ۷ روز می‌رسد.» Remove the citation there.

**M2** `_25-j-hold.qmd:50-52` and summary: one number for an answer that rests on four assumptions. Range:

| Change alone | Days |
|---|---|
| chapter's design | 10.3 |
| use of the vapour 0.25 / 0.75 / 1 | 7.1 / 13.0 / 15.4 |
| usable 600 / 800 / 1200 L | 6.3 / 8.3 / 12.3 |
| cold flux 25 / 35 / 70 mW/m² | 12.1 / 11.2 / 9.4 |
| stopped cooler conducts twice / half | 9.4 / 10.8 |
| helium 1e-3 Pa in the vacuum | 9.1 |
| vapour that stays behind to fill the emptied volume (13.6 % of the evaporated mass) | 9.5 |
| scanning goes on, 1 W mean in the cold mass | 8.9 |
| maker, 3 % of the fill per day (1.34 W) | 22 |

Ready, after the answer: «این عدد به فرض‌ها حساس است. اگر سپر فقط یک‌چهارم سرمای بخار را بگیرد ۷ روز، و اگر فقط ۶۰۰ لیتر قابل استفاده باشد ۶ روز می‌شود؛ با سطح سرد براق و تماس کامل بخار به ۱۸ روز می‌رسد. پس پاسخ درست نیلوفر این است: حدود ده روز، با بازه ۶ تا ۱۸ روز، تا وقتی آزمون سرد عدد واقعی را نشان دهد.»

**M3** `_25-d-blanket.qmd:36`: «دلیل آن را در @eq-ch25-blanket ببینید».
The equation gives **18** mW/m² for 10 layers between 50 and 4.2 K, not 50. Contact explains the step from 14 to 18; the other 32 are seams, holes and mounting, which the measured LHC value "includes" (Parma, section 3). A reader who calculates finds this.
Ready: «@eq-ch25-blanket برای ۱۰ لایه بی‌درز ۱۸ میلی‌وات بر متر مربع می‌دهد. یعنی حتی پتوی بی‌درز هم از ورق براق بهتر نیست، چون تابش با $T^4$ ولی تماس تقریباً با $T^2$ کم می‌شود. بقیه مقدار اندازه‌گیری‌شده، حدود ۳۰ میلی‌وات، از درزها، سوراخ‌ها و شیوه نصب می‌آید.»
Is 50 mW/m² right? Yes, as a design value for an installed blanket; the LHC pair is 50 K and **1.9 K**, which changes nothing here. It already holds seams, so the extra row «درز باز» (0.04 W) counts part of them twice. Harmless and on the safe side; say so in one clause: «مقدار اندازه‌گیری‌شده بخشی از درزها را در خود دارد؛ این سطر برای سوراخ‌های اضافی گلوگاه و سیم‌ها است.»

**M4** `_25-e-vacuum.qmd:3, 33, 37, 67`: «کوچک‌ترین نشتی که این دستگاه نشان می‌دهد 1e-10» becomes «نشتی در حد توان نشت‌یاب» as a general law in the key idea.
Helium leak detectors reach about 1e-13 Pa·m³/s (Pfeiffer ASM 340 leaflet: 1e-13; older brochure 5e-13; read as search extracts). At 5e-13 the same rise takes 9 years. 1e-10 is an acceptance limit of a workshop, not the limit of the instrument.
Ready, line 3: «نشت‌یاب کارگاه، جوشی را سالم اعلام می‌کند، چون نشت آن از حد پذیرش کارگاه، $10^{-10}$ پاسکال متر مکعب بر ثانیه، کمتر است.» Line 33: «نشتی که کارگاه می‌پذیرد، در کمتر از یک سال …». Key idea: «نشت $10^{-10}$ پاسکال متر مکعب بر ثانیه، بدون جاذب، در کمتر از یک سال خلأ را خراب می‌کند.» Line 37: «پس حد پذیرش باید بسیار سخت‌گیرانه‌تر باشد و باز هم به نشت‌یابی بسنده نمی‌کنند.»

**M5** `_25-e-vacuum.qmd:33`: «زمان به حدود ۱۰۰ روز می‌رسد».
Ch 10 says that the pressure in the heat formula is the reading of a gauge at **room temperature**. In free molecular flow the gas at 50 K then has the density of p/√(T·T_room), so the factor is √(293/50) = 2.4, not 5.9: **40 days**. Ready: «اگر همه آن ۵۰ کلوین باشد، زمان به حدود ۴۰ روز می‌رسد.» The conclusion stays.

**M6** `_25-i-gradient.qmd:30`: «اندازه‌گیری آن‌ها را تأیید کرد».
The abstract: the model predicts the main peak **positions**, but underestimates the strongest peaks by a factor of 2 to 3, and agrees only with the third-order shim coils disconnected.
Ready: «با میدان، قله‌های تشدید ظاهر شدند. اندازه‌گیری جای قله‌ها را تأیید کرد، ولی قله‌های بزرگ دو تا سه برابر محاسبه بودند [@boulant2024gradient].» Consequence worth one clause: «پس بسامدهای خطرناک را باید روی خود آهنربا اندازه گرفت.»

**M7** `_25-h-sealed.qmd:59`: 3.7 h for 7 L with a warming shield uses `use_of_gas = 0.5`. In a sealed magnet the vapour stays inside and does not cool the shield on its way out. With 0 the result is **3.5 h**. Change number, program and handover `hold_hours_7L`.

**M8** `_25-e-vacuum.qmd:37`: charcoal «حدود 1e22 مولکول بر گرم» without its temperature. The source gives it for hydrogen at **20 K**. Add «در ۲۰ کلوین».

**M9** @tbl-ch25-products: helium of the 3 T magnet is «—». The cited release gives **7 L**. Its status (submitted 17 Nov 2026, not for sale anywhere) is right. So are 0.7 L, "less than 1 %" and more than 5 h for the GE magnet, and more than 2500 installed.

### Safety: is anything unsafe?

Nothing in the chapter tells the reader to do something dangerous. The warning on the blocked vent, the two parallel relief devices and the heater against underpressure are right. Three gaps:

**S1 (counted UNCLEAR)** `_25-j-hold.qmd`, list of Zohreh: the ten days are the time in which ice is most likely, and the text is silent. 100 L/day is about 75 m³ of gas per day. MHRA 2026 (appendix A1.1.5, on containers of cryogens): icing is more likely when boil-off is large; never leave two vents open to the air. Ready, as item 4:
«۴. در این روزها روزی حدود ۷۵ متر مکعب گاز هلیوم از دستگاه بیرون می‌آید. این گاز باید از لوله تخلیه به بیرون ساختمان برود و اکسیژن‌سنج اتاق روشن بماند. هیچ مسیر خروجی بسته نشود و گلوگاه رو به هوا باز نماند: هوا در آن یخ می‌زند و راه خروج را می‌بندد. فشار مخزن را پیوسته بخوانند؛ بالا رفتن آن با جریان خروجی کم، نشانه یخ است و کار متخصص سازنده، نه کارکنان بیمارستان.»
and as item 5: «۵. اسکن متوقف شود. هر وات گرمای گرادیان، روزی حدود ۳۴ لیتر هلیوم می‌برد.»

**S2 (counted UNCLEAR)** `_25-b-vessel.qmd` and `_25-e-vacuum.qmd:56`: the 3 mm bore tube is safe only while the vacuum side has the lower pressure. If helium leaks into the vacuum space, the tube is pressed **inwards, towards the patient**. Its collapse pressure by the chapter's own formula (D = 0.9 m, L = 1.8 m) is 169 kPa; with factor 3 only 56 kPa. This is the real reason for a relief of the vacuum vessel. Ready, after «مایع در تماس با دیواره گرم می‌جوشد»:
«در این حالت فشار درون فضای خلأ بالا می‌رود و دیواره نازک تونل را به سوی بیمار می‌فشارد. فشار کمانش آن از @eq-ch25-shell فقط ۱۶۹ کیلوپاسکال است و با ضریب ایمنی ۳ به ۵۶ کیلوپاسکال می‌رسد. پس دریچه مخزن خلأ باید در فشاری بسیار کمتر از این باز شود.»

**S3 (counted UNCLEAR)** `_25-b-vessel.qmd:24-32`: the force on the end plates is computed, the plates themselves are not. A flat ring 0.6 m wide between two walls needs about 11 mm (clamped) to 13.5 mm (hinged) for 150 MPa (strip estimate); at 8 mm the stress is 285 to 430 MPa. Ready: «خود صفحه‌های انتهایی تخت‌اند و خم می‌شوند. برآورد ساده یک نوار ۰٫۶ متری نشان می‌دهد که ۸ میلی‌متر برای آن‌ها کافی نیست و دست‌کم ۱۱ تا ۱۴ میلی‌متر لازم است.» Add a row to the design table.

### WISH

1. `_25-c-supports.qmd:32`: the lives at 293 MPa are the shortest group; three specimens at 310 MPa lasted 142 000 to 746 000 cycles. Add «پراکندگی زیاد است؛ در ۳۱۰ مگاپاسکال نمونه‌هایی تا ۷۴۶ هزار چرخه دوام آوردند». The report also says that there is no fatigue limit down to 20 % of the strength; 200 MPa is 15 %, outside the tests.
2. @eq-ch25-shell: say beside it «کشسان، فولاد با نسبت پواسون ۰٫۳، پوسته میان دو سر گرد نگه‌داشته». The factor 3 of Parma stands beside his long-tube formula; used for the short shell it is good practice, not his statement.
3. Answer of exercise 8: name the temperature, «میانه سیم به حدود ۳۵۰ کلوین می‌رسد و گرمای سر سرد از ۲۱ به ۳۱ وات», instead of «بسیار داغ».
4. **50 or 60 Hz**: the maker prints both maps. At 60 Hz the first stage is colder (1.5 W model at 40 W: about 47 K instead of 54 K). Add «در شبکه ۶۰ هرتز نقشه دیگری به کار می‌رود».
5. Term: for a bath «زمان ماندگاری» is *hold time*; *ride-through time* is used for short outages of sealed magnets. Give both English words.

## 3. Chapter 10 against Chapter 25

| Quantity | Ch 10 | Ch 25 | Judgement |
|---|---|---|---|
| Cold load | 0.49 W | 1.29 W at 50 K; 1.04 W at the working point | **Ch 25 is the design value.** 0.49 W is a lower limit: clean foil, no seams, wires or gas in the neck. Ch 10 reaches 1.2 W itself with the LHC flux |
| Strap stress | 100 MPa | 200 MPa | **No contradiction in the heat, but in the word.** In Ch 10 all rods carry together; in Ch 25 four of twelve carry. Averaged over all sections Ch 25 has only 46 MPa. Setting Ch 10 to 200 MPa would halve its section and make the agreement worse. Keep 100, explain it |
| Hold time | 22.8 days | 10 days | **Both are right for their magnet.** 22.8 days uses a maker's loss of 3 % per day (1.34 W with a stopped cooler); 10 days is this design. Ch 10 must not call it the time of "our" magnet without saying so |

Ready text for Chapter 10 (closed; no number, table or figure there changes):

**`_10-f-conduction.qmd:44`**, instead of the first sentence:
«تنش مجاز کامپوزیت را ۱۰۰ مگاپاسکال **فرض** می‌کنیم و بار را میان همه میله‌ها پخش می‌کنیم. در طرح کامل @sec-ch25 هر تسمه تا ۲۰۰ مگاپاسکال بار می‌برد، ولی در هر تکان فقط بخشی از تسمه‌ها کشیده می‌شوند؛ گرمای رسیده به جرم سرد در هر دو حساب نزدیک ۰٫۰۸ وات است. سطح مقطع همه میله‌ها با هم:»

**`_10-g-radiation.qmd:65`**, instead of the whole paragraph:
«این جدول حد پایین نشت است، نه مقدار طراحی. ۰٫۲۶ وات تابش برای سطحی براق و بی‌درز است. اگر به جای آن عدد اندازه‌گیری‌شده [LHC]{.ltr} برای عایق نصب‌شده، یعنی ۵۰ میلی‌وات بر متر مربع، را بگذاریم، مجموع به ۱٫۲ وات می‌رسد. در @sec-ch25 گاز درون گلوگاه، درزها و سیم‌ها هم اضافه می‌شوند و بار جرم سرد، با سپر ۵۰ کلوین، ۱٫۲۹ وات می‌شود. سردساز نو هنوز کافی است، ولی حاشیه آن کم است و گرمایی که گرادیان‌های روشن در فلز سرد القا می‌کنند باید در همین حاشیه جا شود.»

**`_10-g-radiation.qmd:67`**, last sentence, instead of «این کاهش برابر نشت گرمایی ۱٫۳ وات است»:
«این کاهش برابر نشت گرمایی ۱٫۳ وات است و به آهنرباهای همان سازنده مربوط می‌شود؛ مقدار کرایوستات خودمان را، با سپری که گرم می‌شود، در @sec-ch25 حساب می‌کنیم.»

**`_10-m-examples.qmd:16`**: «… برای این حالت مناسب‌تر است. فرض می‌کنیم آهنربای ما هم به همین خوبی ساخته شده باشد:»

**`_10-m-examples.qmd:22`**, instead of the last two sentences:
«پس باید هلیوم ذخیره سفارش داد و سطح مایع را هر روز خواند. این پاسخ به آهنگ کاهش بستگی دارد. با ۰٫۴۹ وات @tbl-ch10-budget، که سپر را سرد فرض می‌کند، دو ماه به دست می‌آید و گمراه‌کننده است. در @sec-ch25 برای کرایوستات خودمان، با عددهای محتاطانه و سپر گرم، حدود ده روز به دست می‌آید؛ آن‌گاه سه هفته انتظار ممکن نیست.»

In Ch 25, `_25-j-hold.qmd:52`, add after the 22 days: «(@exm-ch10-hold همین آهنگ را به کار برد)».

## 4. Scene, dropped text, later chapters

- **Scene:** believable. A compressor that stands for ten days waiting for a part is long but real; the two-day test with a cold magnet at zero field is well chosen: the shield is at 71.8 K after two days, against 72.1 K at the end, so the test shows the final loss. Say this in item 1; it is the reason for "two days".
- **Choice of the group** (1.8 W cooler, bath, withdrawable leads, glass-epoxy straps): follows from the numbers after W1 is repaired.
- **«Corrected» table of the plan:** checked rows are right: warm end without heat, no 3 T sealed magnet for adults, GM usual, invented load map removed, 20.56 kJ/kg.
- **Dropped:** sizing of the vent line. Ch 24 (draft) does not have it, Ch 65 (draft, `sec-quench-pipe`) does. Send it to Ch 65 with the note that the helium vessel's permitted pressure is stated nowhere; Ch 24 or 25 must state it.

| Chapter | Finds | Missing |
|---|---|---|
| 24 | loss of vacuum, hold time, 1500 L, margin | permitted pressure of the helium vessel |
| 28 | eddy heat formula K²/(σδ), shield 3 mm, 2.5e8 S/m; it needs no cryogenic value (the draft has no cryostat lab) | nothing |
| 59 | heater power as measure of the margin, shield temperature, two-day test (the draft has no cryogenic acceptance test at all: add one) | expected values by name |
| 65 | 114 kW, 5.5 kg/s, blocked vent, EN 17527 | loss with the cooler stopped (100 L/day, 75 m³/day); link to S1 |

New keys for the handover: `vacuum_loss_heat` (114 kW), `vacuum_loss_mass_flow` (5.5 kg/s), `boiloff_cooler_off` (100 L/day), `minimum_level` (500 L), `hold_days_low` / `hold_days_high` (6 / 18).

## 5. Not checked, or only from memory

- Heat through a **stopped** cold head of this model: no published value found. 3.5 W and 0.08 to 0.20 W are steel tubes only; regenerator and gas in the cylinders are not in it. Doubling costs one day (table M2).
- Lowest permitted helium level of a real 3 T magnet at field, and a maker's hold time for a 3 T bath magnet: not found in public. The only maker's figure opened is the 3 % per day, for transport. One user's forum report (56 to 22 "helium" in 25 days, then a quench) is an anecdote; do not cite it.
- From memory: springs at the straps, good practice for buckling factors. The end-plate estimate is a strip, not a plate calculation.
- EN 17527: only the catalogue page exists in the open. The Berkeley page, the hydrogen vapour pressure and the companion's figures files were not opened again.
- The patent drawing of the axial straps was read as text only. HTML and e-book editions were not looked at.
