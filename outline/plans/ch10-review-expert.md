# Chapter 10: review of the subject expert (2026-12-24)

**Counts:** WRONG 3, MISLEADING 5, UNCLEAR 5, WISH 6.
Own programs: `_render/review-ch10-expert/calc1.py` to `calc4.py` (each a few seconds; nothing imported from the companion). Downloads: `_render/review-ch10-expert/dl/`.

In short: I reproduce the arithmetic everywhere I recalculated it. The central answer (about 1400 L) stands and agrees in size with two laboratories that are
not the cited manufacturer. What does not stand is the statement that 740 L is a physical lower limit: the very method the chapter
recommends (slow filling from below) can go below it, ideally to about 510 L.

## WRONG

**W1 (WRONG)** The lower limit. `_10-d-helium.qmd:30, 38-45`, `_10-h-cooldown.qmd:21, 24, 54`, `_10-z-closing.qmd:3, 61, 163`; plan line «limits 740 and 10,200».
Now: «گاز خروجی نمی‌تواند از فلز گرم‌تر باشد. پس دمای فلز بهترین حالت را تعیین می‌کند»; «هر دو ستون حدند؛ مصرف واقعی میان آن‌ها است»; «ستون نخست و آخر دو حد فیزیکی‌اند»; «حدود فیزیکی این مقدار ۷۴۰ و ۱۰۲۰۰ لیتر است».
Problem: equation 10.8 gives the metal ONE temperature at each moment. Figure 10.7 (right) and the text beside it describe the opposite: cold below, warm above. Then the gas leaves at the temperature of the warmest part, which is still 77 K while the bottom is at 4 K. Every kilogram takes up more heat, and the need is smaller than at $\eta=1$.
How I know:
- Energy balance with the gas leaving at the starting temperature to the end: 26.02 MJ / (20.56 + 386.4 kJ/kg) = 64 kg = **513 L** from 77 K, 2015 L from 293 K, 35 L from 25 K; 1 kg of copper 0.41 L from 293 K and 0.11 L from 77 K (table: 0.80 and 0.15).
- `calc2.py`: cold mass cut into N equal blocks in series, litres until 99 % of the heat is out: N = 1: 711, 2: 612, 5: 547, 10: 524, 30: 511. So the ideal is approached; it is not a paper limit.
- The first column (evaporation only) IS an upper limit of this balance, whatever the temperature distribution.
Consequence: the answer 1400 L does not change. The words and the lower number do. The keys in the table can stay if the last column is named for what it is.
Corrected, ready to paste:
- `_10-d:30`: «گاز خروجی نمی‌تواند از گرم‌ترین بخش فلز گرم‌تر باشد. نخست ساده‌ترین حالت را حساب می‌کنیم: همه فلز در هر لحظه یک دما دارد. در این حالت بهترین گاز خروجی هم‌دمای فلز است و بدترین آن در همان ۴٫۲ کلوین بیرون می‌رود. میان این دو، سهمی از ظرفیت گرمایی گاز را که به کار رفته است $\eta$ می‌نامیم؛ $\eta=1$ یعنی گاز تا دمای همان لحظه فلز گرم شود. از @eq-ch10-balance بدون نشت گرمایی:»
- `_10-d:43` (caption): «: هلیوم مایع لازم برای رساندن یک کیلوگرم مس به ۴٫۲ کلوین، اگر همه فلز در هر لحظه هم‌دما باشد. ستون نخست حد بالا است. {#tbl-ch10-perkg}»
- `_10-d:45`: «در آغاز از ۲۹۳ کلوین، ستون نخست ۳۸ برابر ستون دوم است. این همان عاملی است که در حساب نخست گم شده بود.»
- `_10-d`, after line 49: «این روش از $\eta=1$ هم بهتر است، چون فلز دیگر هم‌دما نیست. تا وقتی بالای جرم سرد گرم مانده باشد، گاز با دمای همان بخش گرم بیرون می‌رود. در حالت آرمانی همه گاز با دمای آغازین فلز خارج می‌شود و هلیوم لازم $M\int c\,dT/[L_v+h_g(T_1)]$ است؛ برای یک کیلوگرم مس، ۰٫۴۱ لیتر از ۲۹۳ کلوین و ۰٫۱۱ لیتر از ۷۷ کلوین.»
- `_10-h:24` (caption): «: هلیوم مایع لازم برای رساندن جرم سرد به ۴٫۲ کلوین، با فلز هم‌دما. ستون نخست حد بالا است. اگر پایین جرم سرد زودتر از بالای آن سرد شود، مصرف می‌تواند از ستون آخر هم کمتر شود؛ حد آرمانی از ۷۷ کلوین حدود ۵۱۰ لیتر است. {#tbl-ch10-litres}»
- `_10-h:54`: «هلیوم برای سرد کردن ۱۳۷۰ لیتر، حدود ممکن ۵۱۰ تا ۱۰۲۰۰ لیتر.»
- `_10-z:3`: «حدود فیزیکی این مقدار ۵۱۰ لیتر (گاز همیشه با دمای آغازین فلز بیرون رود) و ۱۰۲۰۰ لیتر (فقط تبخیر) است.»
- `_10-z:61`: replace «حد پایین با برنامه ۲۳۹ لیتر است. کدام داده برای محاسبه حد پایین لازم بود؟» with «اگر فلز هم‌دما و $\eta=1$ باشد، برنامه ۲۳۹ لیتر می‌دهد. کدام داده برای این حساب لازم بود؟»; `_10-z:163`: «برای حد پایین» → «برای $\eta=1$»; `_10-z:77, 167`: «حد بالا … حد پایین» → «مصرف با $\eta=0$ … مصرف با $\eta=1$».
- `_10-d:68, 106` self-test 3: «نسبت دو حد» → «نسبت دو ستون».

**W2 (WRONG)** `_10-b-boltzmann.qmd:53-55`. Now: «در ۴٫۲ کلوین مرتبه بزرگی آن $10^{-64}$ کیلوپاسکال است … این عددها فقط مرتبه بزرگی را نشان می‌دهند.»
Problem: the numbers do not even give the order of magnitude. Below 63 K the energy needed is that of sublimation (solid to gas), about 800 K per molecule, not 671 K. In an exponent this is large.
How I know: the empirical formula quoted in Wikipedia, «Solid nitrogen», for its measured range 20 to 63 K gives 8.5e-13 kPa at 20 K; the chapter prints 1.6e-9, that is about 1900 times too much. At 4.2 K, with 800 to 830 K, I get about 1e-79 to 1e-77, not 1e-64 (extrapolation). The formula fits the triple point (12.2 against 12.5 kPa). The guess «کمتر از یک‌ده‌میلیاردم» stays right.
Also line 53: «بیشتر از آن است که …»: with the mean of the latent heats at 63 and 77 K the formula gives 13.3 kPa; that explains only about half of the difference. The rest is that the vapour is not an ideal gas.
Corrected, ready to paste (53, last sentence, and 55): «اختلاف ۱۵ درصدی دو سبب دارد: گرمای تبخیر در دمای پایین‌تر کمی بزرگ‌تر است و بخار نزدیک نقطه جوش گاز آرمانی نیست.

زیر ۶۳ کلوین نیتروژن جامد است. مولکول برای جدا شدن از جامد انرژی بیشتری می‌خواهد، حدود ۸۰۰ کلوین به جای ۶۷۱. در نمایی همین تفاوت بسیار مهم است: @eq-ch10-vapour در ۲۰ کلوین $1.6\times10^{-9}$ کیلوپاسکال می‌دهد، ولی مقدار به‌دست‌آمده از اندازه‌گیری‌ها حدود $10^{-12}$ کیلوپاسکال است. هر دو کمتر از یک‌ده‌میلیاردم فشار جو است. در ۴٫۲ کلوین فشار چنان کوچک است که عملاً هیچ مولکولی به گاز بازنمی‌گردد.»
(A primary source should be found for the vapour pressure, for example Fray and Schmitt 2009; I did not open it.)

**W3 (WRONG)** `_10-b-boltzmann.qmd:57`. Now: «فقط خود هلیوم در این دما فشار بخار چشمگیر دارد.»
Problem: hydrogen too. Its saturated vapour pressure at 4.2 K is about 1e-6 Torr, that is about 1e-4 Pa: the same pressure that lesson g uses for the whole residual gas. Hydrogen comes out of the steel walls.
How I know: arXiv 2006.01574 (Cryopumping and Vacuum Systems, a CERN-related lecture), opened: «At liquid helium temperature (4.2 K) only helium and hydrogen are not pumped. At 4.2 K, the saturated vapour pressure of hydrogen is ~10-6 Torr».
Corrected: «در این دما فقط هلیوم و هیدروژن فشار بخار چشمگیر دارند؛ برای همین این دو گاز در فضای خلأ باقی می‌مانند.»

## MISLEADING

**M1 (MISLEADING)** What $\eta=0.5$ means, and its support. `_10-h-cooldown.qmd:36, 42`; `_10-z-closing.qmd:3`.
Now: «نیمی از ظرفیت گرمایی گاز هلیوم به کار رود»; the only support for 0.5 is one manufacturer's talk.
Problem: (a) in equation 10.8 it is half of the way to the temperature of the metal AT THAT MOMENT. Counted against gas that leaves at 77 K, the 1370 L use only 34 % of the capacity. A reader who compares with a published "60 % of the sensible heat" compares two different shares. (b) There are published cool-downs from other laboratories, and they support the size:
- VECC Kolkata, SMES coil, cold mass nearly 850 kg, liquid nitrogen first, then liquid helium very slowly from «roughly 100 K»: about 170 L for the cool-down, «around 60 % of sensible heat (from 4 K to 100 K)». This is 0.20 L/kg. Scaled to 4714 kg: about 940 L. (With equation 10.8 and $\eta=1$ from 100 K I get 205 to 223 L for 850 kg, so this measurement itself lies BELOW the «lower limit», as W1 says. If their start was nearer 77 K, it lies between 128 and 221 L for $\eta$ 1 to 0.6.)
- Argonne report ANL/HEP 7215 (1972), test magnet of 2000 lb: 300 L «to cool the magnet to 4 K», 0.33 L/kg, about 1560 L scaled. The starting temperature is not given.
- Lebrun, Introduction to cryogenics, table 5 (theory, iron, from 77 K): 1.46 L/kg with latent heat only, 0.12 with the gas. The chapter: 2.12 and 0.15 for copper, 2.21 and 0.17 for steel. Same size, same ratio.
Chapter: 0.29 L/kg at $\eta=0.5$. So 1400 L is realistic, on the careful side.
Corrected, ready to paste after `_10-h:36`: «این فرض را می‌توان با آزمایش دیگران مقایسه کرد. در یک آزمایشگاه شتاب‌دهنده در کلکته، سیم‌پیچی با جرم سرد حدود ۸۵۰ کیلوگرم پس از نیتروژن با حدود ۱۷۰ لیتر هلیوم سرد شد، یعنی ۰٫۲۰ لیتر برای هر کیلوگرم. هلیوم را بسیار آهسته وارد کرده بودند. در گزارشی دیگر از سال ۱۹۷۲، آهنربای آزمایشی ۹۰۷ کیلوگرمی ۳۰۰ لیتر مصرف کرد، یعنی ۰٫۳۳ لیتر برای هر کیلوگرم. عدد ما ۰٫۲۹ لیتر برای هر کیلوگرم است.»
Sources to add: https://www.vecc.gov.in/sites/default/files/inline-files/PE_&_MCD_Division.pdf ; https://www.osti.gov/servlets/purl/4271126 .

**M2 (MISLEADING)** `_10-z-closing.qmd:45, 159`. Now: «تنش مجاز فولاد را ۲۰۰ مگاپاسکال بگیرید.»
Problem: about 200 MPa is the YIELD strength of annealed 304 at room temperature (from memory: 205 MPa), so it is not an allowable stress; the magnet is also transported warm. The chapter's own source uses 150 MPa for 304L, «with a safety factor of 1.5 on Rp1.0» (Parma, text at eq. 42, opened).
Corrected: exercise «تنش مجاز فولاد را ۱۵۰ مگاپاسکال بگیرید [@parma2015cryostat]»; answer «$9.2$ سانتی‌متر مربع؛ $(9.25\times10^{-4}/0.2)\times139.8=0.65$ وات در برابر ۰٫۰۷ وات. فولاد محکم‌تر هم نه برابر گرما می‌رساند.»
The 100 MPa of the composite is reasonable: NBSIR 80-1627 (opened) says that the matrix of such laminates starts to crack at about 20 to 30 % of the breaking stress at 4 K, so the useful strength is far below the breaking stress. My figure for the breaking stress, about 400 MPa warm along the warp, is from memory. Add in `_10-f:44`: «تنش مجاز کامپوزیت را ۱۰۰ مگاپاسکال **فرض** می‌کنیم، یعنی کسر کوچکی از تنش شکست آن».

**M3 (MISLEADING)** Studio, emissivity 0.1. `_10-s-studio.qmd:27, 81`, mark table line 93.
Problem: 0.1 needs bare metal surfaces. A receive coil cannot be surrounded by a closed metal surface: induced currents would shield and load it. A dewar near a coil is glass or composite, whose emissivity is about 0.9 (the chapter's own source, Parma table 5: glass 0.94, oil paint 0.92 to 0.96; the same page warns that aluminised tape behaves as a black body).
How I know: with 0.9 on both sides, $\varepsilon_{12}=0.82$: radiation 17.0 W instead of 2.1, total 20 W, **3.6 L** in eight hours instead of 0.91.
The decision survives, the consumption is four times larger. The least change is to change the assumption.
Corrected: data table «گسیلندگی مؤثر، $\varepsilon_{12}$ | $0.8$ | فرض آموزشی؛ دیواره شیشه‌ای یا کامپوزیت»; answer 6: «تابش $5.67\times10^{-8}\times0.05\times0.8\times(293^4-77.4^4)=16.6$ وات است. با ۳ وات دیگر، مجموع ۱۹٫۶ وات می‌شود. مصرف هشت ساعت $19.6\times28800/161000=3.5$ لیتر است. دیواره براق فلزی تابش را کم می‌کرد، ولی جریان القایی در آن سیگنال را هم می‌گرفت. ۳٫۵ لیتر در روز پذیرفتنی است، به شرط آنکه گاز نیتروژن از اتاق بیرون رود.» Mark table: «۴٫۳ کیلوهرتز و ۳٫۵ لیتر در روز».

**M4 (MISLEADING)** `_10-g-radiation.qmd:44-48` and the budget: the pressure in equation 10.13.
Problem: the constant 2.13 belongs to a pressure read by a gauge at room temperature. I derive 2.10 for helium from kinetic theory at 300 K, $\frac{\gamma+1}{\gamma-1}\sqrt{R/8\pi MT}$; with the temperature of the cold space it would be more than twice as large. The text gives the constant as if it had no temperature.
Corrected, after «یکای وات بر متر مربع پاسکال کلوین دارد»: «این ضریب برای فشاری است که فشارسنجی در دمای اتاق نشان می‌دهد.»

**M5 (MISLEADING)** `_10-c-capacity.qmd:79-85`. 7.5 K is the current-sharing temperature of Bottura's example, not of the book's magnet. Ch 22 publishes `clinical_sharing_temperature` = 6.04 K, so the energy for 1 cm of OUR wire is only about 0.2 mJ (my scaling with $T^4$ of 0.51 mJ; rough). The sentence «ابررسانایی سیم در دمایی میان ۴٫۲ و ۷٫۵ کلوین از بین می‌رود» is true but hides that the margin is about half as wide.
Corrected, last sentences: «در طرح ما سیم از حدود ۶٫۰ کلوین دیگر نمی‌تواند همه جریان را بدون مقاومت ببرد (@sec-ch22)، پس انرژی لازم از این هم کمتر است. جابه‌جایی کوچک یک سیم می‌تواند خطرناک باشد. پیامدهای آن در @sec-ch24 می‌آید.»

## UNCLEAR

**U1 (UNCLEAR)** `_10-f-conduction.qmd:52-57`: which direction of the composite? The numbers are the WARP direction (along the fibres): my integrals 156.6 and 9.99 W/m warp, 107.5 and 7.99 normal. The NIST fit for warp is stated for 12 to 300 K; the chapter extends it to 4.2 K (0.9 W/m of the 10.0 comes from there). Caption, add: «رسانندگی کامپوزیت در راستای الیاف است؛ برازش آن از ۱۲ کلوین به بالا اعتبار دارد و تا ۴٫۲ کلوین ادامه داده شده است.»

**U2 (UNCLEAR)** `_10-h:32`: nitrogen. 2230 and 1430 L are for cooling the metal. If the vessel is cooled by a bath it must also be filled (about 1500 L more), and this nitrogen is then taken out. Add: «اگر ظرف را با نیتروژن پر کنند، حدود ۱۵۰۰ لیتر دیگر هم لازم است که پس از سرد شدن بیرون آورده می‌شود.»

**U3 (UNCLEAR)** Cold mass, `_10-a:58`, `_10-h`. The split decides more than is said. Below 77 K, $\eta=0.5$: other 1571 kg as steel 1366 L, as aluminium 1584 L, as glass-epoxy 1706 L; cold mass ±20 %: 1093 to 1640 L. Ch 22 calls the mass a rough estimate. Add to `_10-h:36`: «خود جرم سرد هم فقط برآورد است: اگر ۲۰ درصد بیشتر باشد، این عدد هم ۲۰ درصد بیشتر می‌شود.»

**U4 (UNCLEAR)** `_10-g:63-65`, budget. Say that a real magnet at 1.2 W leaves about 0.3 W for joints, instrument wires, the tube of the cooler and heat made by switched gradients in cold metal. Without this the 1.5 W cooler looks three times too large. Add after «ولی حاشیه آن کم می‌شود»: «سیم‌های اندازه‌گیری، اتصال‌های سیم‌پیچ و گرمایی که گرادیان‌های روشن در فلز سرد القا می‌کنند باید در همین حاشیه جا شوند.» (Gradient heating: general knowledge, from memory.)

**U5 (UNCLEAR)** RRR is defined here with 273 K (`_10-f:30`, as in NIST Monograph 177); old Ch 23 (line 76) uses 293 K. Ratio 1.09. Choose one for the book and write it into `decisions.md`.

## WISH

**S1 (WISH)** Sources for uncited statements, opened:
- Boiling stops at the lambda point, because of heat conduction (`_10-k:3, 30`): Balibar, arXiv cond-mat/0303561: «When crossing T-lambda, the liquid stops boiling. This is because the thermal conductivity of liquid helium has suddenly increased». Two-fluid picture and technical use: Lebrun and Tavian, Cooling with Superfluid Helium, CERN-2014-005.
- Regenerator (`_10-i:56`): Terada et al. (NIMS), Innovative Cryogenic Cooling Material Using Spin Frustration from Abundant Elements: names HoCu2 as the most common material and magnetic heat capacity as the reason. https://mdr.nims.go.jp/filesets/4c2faf20-ef0d-472f-aebe-ca2c4a093f70/download

**S2 (WISH)** Evidence for the studio. ISMRM 2024, abstract 1226: a liquid-nitrogen copper coil at 3.04 MHz, unloaded Q from 220 to 541, SNR 4.15 times. ISMRM 2008, abstract 2975: 0.17 T, 50 mm copper coil, G10 dewar, 10 mm foam between coil and hand: SNR only +40 %, and the authors name the distance as the reason. So 176 to 492 for Q and a gap of 8 mm are realistic, and 8 mm is not generous. One sentence: «در آزمایشی با سیم‌پیچ ۵۰ میلی‌متری و ۱۰ میلی‌متر عایق، بهبود تصویر دست فقط ۴۰ درصد بود؛ نویسندگان فاصله را علت دانستند.»

**S3 (WISH)** Safety where the reader may copy. The scope section names the hazards, but they are missing where the work is described.
- `_10-d:3`, liquid air on the vent pipe: «این مایع اکسیژن بیشتری از هوا دارد و چکیدن آن روی مواد سوختنی خطرناک است.»
- `_10-h:34`: «این کار فقط با گروه آموزش‌دیده، دریچه اطمینان باز و سنجش اکسیژن اتاق انجام می‌شود (@sec-ch65).»
- `_10-s:81`: «ظرف نیتروژن هرگز نباید بسته باشد؛ یک لیتر مایع حدود ۷۰۰ لیتر گاز می‌شود.»
(Oxygen enrichment: from memory. 692 L of gas per litre: recalculated.)

**S4 (WISH)** `_10-e:65`: «تبخیر هلیوم روی فلز گرم درست همین کار را می‌کند» is true if the cold gas goes back to the liquefier. If it is lost, the ideal work is larger still: Lebrun gives 6628 W per g/s of helium made from warm gas, that is about 830 kJ per litre against 176 kJ for the evaporation alone. One half sentence is enough.

**S5 (WISH)** Terms: Ch 6 still has «نوفه حرارتی» (11 lines with «حرارتی», none in Ch 10). `decisions.md` asks for «گرمایی».

**S6 (WISH)** Length (48 pages). What could go or move, about 6 to 7 pages:
1. The Boltzmann factor is obtained three times: product rule (b), words (i), expansion (derivation 1). Keep b and derivation 1; reduce i:24-26 to two lines.
2. Noise temperature and noise figure are in Ch 6 (`_06-d:74`) and in Ch 36. Keep in j only the definition of $T_n$, which the studio needs.
3. Magnetic cooling with derivation 4 (1.5 pages): nothing later in the outline needs it. The third law can stay in three lines.
4. Example 3 repeats the formula of lesson e and exercise 11.
5. The figure of two coils in the studio and the mark table could be half as large.
Do not cut c, d, f, g, h: Chapters 21 to 25 stand on them.

## Checked and found right (own route)

- **Heat:** 567 MJ, 384 MJ, 26.0 and 357.6 MJ, 6.8 %; all of table 10.2; 646 J of 2564 J; 7.38 L; about 500 J for the metal. Copper by the 1 J/kg test: 8.07 K. Steel for exercise 5: 4.67 K.
- **Helium:** 2.564 kJ/L, 1.40 L/h, 1506 kJ/kg, 73 and 74 times, 749, 1124 m³; every entry of tables 10.3 and 10.9 as defined by equation 10.8 (149 600, 14 100, 7540, 3910, 10 200, 2380, 1370, 740, 230, 120, 80, 50); 3600 and 2000 L; nitrogen 2230 and 1430 L; 52 K of exercise 14; 51 K of example 2.
- **Debye** by the full integral: 0.0479 at 4 K, equal shares at 3.8 K; oscillator 3.4 %.
- **Second law:** 69, 4.9, 2.8, 153; 247, 118 and 26 400 MJ; 273 W, 4 %. SHI pages opened: 1.5 W at 4.2 K, 35 W at 50 K (50 Hz), and FA-50 is among the compressors listed for this cold head, 6.5 to 7.2 kW.
- **Conduction:** steel 2924 and 139.8, composite 156.6 and 10.0 W/m. Parma table 3, independent: 3060 and 153 to 290 K. The old 18 W/m for G10 is the value to 80 K in that table, so the correction in the plan is right. Leads 45.8 and 7.8 mW/A. Table 10.5: Wiedemann-Franz holds to 1.5 %; range of RRR 50 to 500 is in Monograph 177.
- **Radiation:** 384 W, 0.26 W, 626 W, 0.35 W/m², 265 and 223 K. The measured LHC values are quoted correctly in size and unit: 30 layers, 300 to 50 K, about 1 W/m²; 10 layers, 50 to 1.9 K, about 50 mW/m². Air into the vacuum: 0.6 W/cm² with ten layers, that is 6 kW/m². Emissivities and accommodation coefficients as in Parma tables 4 and 5.
- **Losses:** 1.10 % per day at 0.49 W; 3 % per day is 1.34 W. The same article says that 70 to 80 % is lost after about 25 days, which agrees with the 22.8 days for 67 % in example 1.
- **Gandla and Mortensen:** 1.4 kW at 293 K, about one week, below 30 K, 80 %, more than 1000 L saved: all in the slides. They also state no extra loss from 20 to 4 K, which agrees with the small numbers of the 25 K row.
- **Statistics and low temperature:** Schottky peak 0.417 and 0.439; $\ln20$; entropies 0.690 at 0.5 T and 0.453 at 5 T (4.2 K), 0.453 again at 0.42 K; 3.15 K; 7.04 eV, 82 000 K, 0.50 mJ.
- **Noise:** 0.45 µV, 6.4 µV, 0.40, 0.21, 0.07 µV, 35 K, 4 %; the capacitor argument is complete.
- **Studio:** all of table 10.11, 1.36 and 2.16, 12.7 mm, 1.78, 492, 4.3 kHz, 74 µs, Q ≥ 410. The formula of the sample resistance uses the field of the centre everywhere; with the exact field of the loop I get 1.35 and 1.03 mΩ instead of 1.28 and 1.00: 5 % at most.
- **Figures:** the source files of 11 of the figures agree with the text in numbers and directions. Figure 10.7 (right) contradicts only the word «حد» (W1).
- **Plan table «corrected»:** agree with the steel, G10, copper, expansion and conductor (NbTi, not ReBCO) rows. The rest I did not test one by one.

## Later chapters

- **6 and 10:** no harmful repetition. Ch 6 proves the noise formula with a line and cites Ch 10 for equipartition; Ch 10 uses the capacitor. Only the noise figure is taught twice (S6).
- **21:** finds heat capacity, RRR and the energy of the wire. Needs the 6.04 K (M5).
- **23:** finds contraction and RRR (U5). **24:** finds enthalpy of the cold mass, 51 K; the integral of resistivity over heat capacity must be made there.
- **25:** finds everything for a first budget. The lead formula is only in exercise 7, without derivation; Ch 25 must derive it or refer to the exercise. Vapour-cooled leads and necks are not here and belong there.
- **32:** sample resistance of a sphere is only stated in the studio; Ch 32 must derive it. **34, 36:** find $T_n$. **35:** needs nothing from here.
- **65:** finds 749, 1124 m³, 44 L/s. The hand-over file publishes five keys; I would add the flux after loss of vacuum, the boil-off without cooler, and the lower limit of W1.
- **Dropped from the old text:** the two-level polarization and Curie law are in Ch 11, the Nyquist line in Ch 6, magnetic potentials reduced to what is used. I compared by headings and the plan's inventory, not line by line, and found nothing missing that a later chapter needs.

## Not checked

- Primary source of the vapour pressure of solid nitrogen (only the formula quoted by Wikipedia); its value at 4.2 K is an extrapolation.
- A measured cool-down of a clinical MRI magnet from outside one manufacturer: none found. The two comparisons are laboratory magnets, one without a starting temperature.
- That the two cooler stages are rated at the same time («هم‌زمان»): the page lists both but does not say so; I believe it from memory.
- Yield strength of 304, breaking stress of G10, oxygen enrichment of liquid air, gradient heating: from memory.
- NSRDS-NBS 18 and equation 8-1 of Monograph 177 were not recalculated; I used the NIST fits, and I took the resistivities of table 10.5 as inputs. The contraction values were checked for the composite and the steel only.
- The print was seen as overview sheets, not page by page.
