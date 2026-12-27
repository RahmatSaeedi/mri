# Chapter 8: subject expert review (2026-12-24)

**Counts:** WRONG 8, MISLEADING 6, UNCLEAR 4, WISH 4. Own programs: `_render/review-ch08-expert/` (`wall.py`, `thick.py`,
`twoshell.py`, `nums.py`); none imports the chapter's code. File names below are in `chapters/08/`.

**The answer is confirmed.** 50 % and 91 % at 1 ms after the ramp, by three routes of mine:

| Route | Aluminium 5 mm | Steel 3 mm |
|---|---|---|
| Finite wall, continuous current sheet in Legendre polynomials, inductance from I1K1 (no rings) | 0.501 | 0.915 |
| Time stepping through ramp and plateau, one layer | 0.498 | 0.915 |
| Same, thickness resolved (3 layers) | 0.497 | 0.915 |
| Chapter | 0.4997 | 0.9148 |

Modes 21.8 / 12.4 / 6.08 ms (steel 0.730 / 0.415 / 0.203), α +0.312 / +0.238 / −0.020, sum 0.532 to 0.537, 99 % at 76 and
2.44 ms: all agree with the text.

## WRONG

**W1 (WRONG)** `_08-b` table 8.2 and l. 100-112; `_08-z` exercise 5 and its answer; `matter.py` CHI["fat"]; facts file l. 105.
Now: fat «$-5.55$». Problem: this is not a magnetic susceptibility of fat. It is exactly −9.05 + 3.50: the fat–water
**chemical shift** put into a simulator as if it were susceptibility. How I know: the cited paper [@keskin2026] lists −5.55 only as
an input of its digital phantom ("were set to"). It gives no measurement, and the paper does not say how the value was made, so the origin
is my inference. Measured values do not allow it: Δχ of fat inclusions against muscle 0.61 ppm (Karampinos et al., ISMRM 2011,
abstract 265, citing Szczepaniak 2002, doi 10.1002/mrm.10086); white adipose tissue −8.8 to −8.7 and pure oils about −8.3 ppm (Ong
et al., ISMRM 2015, abstract 1705). Exercise 5 teaches the reader to separate chemical shift from susceptibility and uses
a number in which they are mixed; its 298 Hz is about 6 times too large.
Corrected row: «| چربی | حدود $-8.4$ | دیامغناطیس |», with one of these sources cited (new entry through `add_ref.py`).
Exercise 5, add at the start: «اختلاف پذیرفتاری چربی و بافت نرم را $+0.6\ \text{ppm}$ بگیرید.»
Answer 5: «$\Delta\chi=+0.6\ \text{ppm}$. در راستای میدان $+0.4\ \text{ppm}$ یا $+51$ هرتز و در پهلو $-0.2\ \text{ppm}$ یا $-26$ هرتز.
۴۳۴ هرتز از ابر الکترونی درون مولکول چربی است و بسامد پروتون‌های **چربی** را، مستقل از شکل ناحیه، تغییر می‌دهد (@sec-ch11). این‌جا
اثر چربی بر آب اطراف را حساب کردیم.» Delete −5.55 from the facts file; any other chapter that uses it has the same error.

**W2 (WRONG)** `_08-b` l. 103 and l. 112; plan, table "Corrected statements", first row; facts file l. 105, 252.
Now: «پذیرفتاری استخوان فقط ۰٫۲ ppm با بافت نرم فرق دارد. پس مرز استخوان و بافت، میدان را بسیار کمتر از مرز هوا و بافت تغییر می‌دهد.»
Problem: the first draft's −11 was nearer to the measurement. Hopkins and Wehrli 1997 (doi 10.1002/mrm.1910370404, abstract opened)
measured bone: −0.90 ± 0.02 ppm in CGS = **−11.3 ppm SI**, and says bone is more diamagnetic than marrow. −8.86 is again an input of the
simulator. The difference from soft tissue is about 2.3 ppm, not 0.2: a quarter of air–tissue. It is the reason why trabecular
bone shortens $T_2^*$.
Corrected row: «| استخوان | $-11.3$ | دیامغناطیس |» and «نخست، پذیرفتاری استخوان حدود ۲ [ppm]{.ltr} از بافت نرم منفی‌تر است. پس مرز استخوان
و بافت هم میدان را تغییر می‌دهد، ولی حدود یک‌چهارم مرز هوا و بافت.» Correct the plan's row and the facts file.

**W3 (WRONG)** `_08-g` l. 51 (caption of the skin depth table), l. 53; self-test 3 (l. 87) and its answer in `_08-z` l. 92.
Now: «در بسامد گرادیان، چند میلی‌متر هم برای این کار کافی نیست» and «ورق نازک آن مانع میدان ۱۲۷٫۷ مگاهرتزی است، ولی میدان گرادیان از ضخامت
آن می‌گذرد». Problem: this is the mistake of Hadi that the next lesson refutes, printed as a fact. A closed tube stops an alternating
field when $\omega\tau\gg1$, also if it is much thinner than δ. Exact solution for a long tube,
$B_{in}/B_{ext}=1/[\cosh kd+\tfrac{ka}{2}\sinh kd]$, $k=(1+i)/\delta$:

| Tube | d/δ | Field that gets in |
|---|---|---|
| Aluminium 5 mm, radius 45 cm, 1 kHz | 1.6 | 0.4 % |
| Steel 3 mm, 1 kHz | 0.22 | 13 % |
| Copper 35 µm, radius 35 cm, 1 kHz | 0.017 | 34 % |
| Copper 35 µm, 2.13 MHz | 0.77 | 0.02 % |

Also "چند صدم میلی‌متر" is less than one δ at 2.13 MHz. The 5 % of self-test 3 is the field at depth 3δ inside a **thick** conductor,
not the field behind a sheet (there it is far smaller).
Corrected caption: «عمق پوستی. این عدد می‌گوید میدان در یک رسانای ضخیم تا چه عمقی نفوذ می‌کند. اینکه میدان از یک لوله بسته می‌گذرد یا نه، به
جریان دور لوله هم بستگی دارد و موضوع درس بعد است.»
Corrected l. 53: «مس میان سیم‌پیچ گرادیان و سیم‌پیچ [RF]{.ltr} از همین تفاوت بهره می‌برد: ضخامت ورق چند برابر عمق پوستی در ۱۲۷٫۷ مگاهرتز و
بسیار کمتر از عمق پوستی در بسامد گرادیان است. برای آنکه میدان گرادیان واقعاً بگذرد، ورق باید شکاف هم داشته باشد (@sec-ch08-examples).»
Corrected question 3: «در یک رسانای بسیار ضخیم، دامنه میدان در عمقی برابر سه عمق پوستی چند درصد مقدار سطح است؟»

**W4 (WRONG)** `_08-h` l. 41. Now: «میدان در ۰٫۰۸ میلی‌ثانیه در ضخامت دیواره یکنواخت می‌شود». Problem: the **current** becomes
uniform; the field then falls linearly through the wall from $B_{ext}$ to $B_{in}$ (its step is $\mu_0K$). A uniform field would mean
no current. Corrected: «در حدود ۰٫۰۸ میلی‌ثانیه، جریان در ضخامت دیواره یکنواخت می‌شود و میدان از سطح بیرونی تا سطح داخلی به طور خطی
تغییر می‌کند. سپس همین جریان، دور لوله، ده‌ها میلی‌ثانیه ادامه می‌یابد.»

**W5 (WRONG)** `_08-i` l. 57, caption of the response figure. Now: «آلومینیوم نیمی از گرادیان را برای ده‌ها میلی‌ثانیه کم می‌کند.»
Calculated shortfall: 53 % at the end of the ramp, 40 % at 5 ms, 30 % at 10 ms, 17 % at 20 ms. And "almost the same at
the beginning" is true for a step; after this ramp it is 53 against 45 %.
Corrected: «با آلومینیوم، کمبود گرادیان در پایان افزایش جریان ۵۳ درصد و پس از ۵ میلی‌ثانیه هنوز ۴۰ درصد است. با فولاد نازک، کمبود از ۴۵
درصد آغاز می‌شود و در چند میلی‌ثانیه از میان می‌رود.»

**W6 (WRONG)** `_08-z` l. 116, answer 7. Now: «دیواره باید نیروی فشار جو را تحمل کند و زیر آن کمانش نکند.» Problem: air is
**inside** the warm bore and vacuum outside it. The pressure pushes the bore tube outward: it is in tension and does not buckle
under it. Hoop stress is only 15 MPa at 3 mm and 36 MPa at 1.27 mm. Buckling under outside pressure belongs to the **outer** shell
of the cryostat (that is the shell chapter 25 treats). The load that remains is axial, through the end flanges, plus the weight of the gradient coil.
Corrected: «$d=2\tau/(\mu_0\sigma a)=1.27$ میلی‌متر. هوا درون تونل و خلأ بیرون دیواره آن است؛ پس فشار جو دیواره را به بیرون می‌کشد و تنش آن
در این ضخامت حدود ۳۶ مگاپاسکال است. حد عملی را جوشکاری، نشت‌ناپذیری، وزن سیم‌پیچ گرادیان و نیروی محوری صفحه‌های دو سر تعیین می‌کند.»
In `_08-i` l. 74 replace «۳ میلی‌متر فولاد فشار جو را تحمل می‌کند» by «دیواره ۳ میلی‌متری نیروی محوری صفحه‌های دو سر و وزن سیم‌پیچ گرادیان را
تحمل می‌کند».

**W7 (WRONG)** `_08-f` l. 63 and `diagrams/ch08-electric.tex`. Now: «با افزایش بسامد، سهم جریان رسانش در ماهیچه کم می‌شود», with a
straight line from 2.13 to 63.9 MHz. Problem: the ratio first **rises**. From the four-term Cole–Cole parameters of muscle (they give the
table's values at 2.13, 127.7 and 298 MHz exactly): 6.05 at 2.13, 6.52 at 3, **6.88 at 5**, 6.83 at 7, 6.49 at 10, 5.22 at 20, 3.64 at 40,
2.68 at 63.9 MHz. The line passes about 1.9 below the truth at 10 MHz. Draw the curve with these points, `ymax=7.5`.
Corrected caption: «… راست: سهم جریان رسانش در ماهیچه تا حدود ۵ مگاهرتز اندکی زیاد و سپس کم می‌شود؛ میان ۳ و ۷ تسلا دو جریان هم‌اندازه می‌شوند.»

**W8 (WRONG)** `_08-c` l. 142, figure caption. Now: «خط میدان، با هر زاویه‌ای درون آهن، تقریباً عمود بر سطح وارد هوا می‌شود.» Not at every
angle: with $\mu_r=1000$, 89° inside gives 3.3° in air, but 89.9° gives 30°. A field exactly along the sheet does not leave at all,
which is what a magnetic shield uses. Corrected: «خط میدان تقریباً عمود بر سطح وارد هوا می‌شود، مگر آنکه درون آهن تقریباً موازی سطح باشد.» After
l. 176 add: «فقط اگر میدان درون آهن کمتر از حدود یک درجه با سطح زاویه داشته باشد، زاویه آن در هوا به چند درجه یا بیشتر می‌رسد.»

## MISLEADING

**M1 (MISLEADING)** The decision, `_08-i` l. 59-74, and `_08-z` l. 3, 229. The 91 % holds for the bore wall **alone**. Steel lets the
changing field through, and behind it stands the cold aluminium thermal shield, which the chapter itself describes in exercise 6 (48 cm,
3 mm, 0.23 s). I put that shield (length 1.7 m) behind the steel wall in a ring model: the gradient at 1 ms is **0.59, not 0.91**, still
0.62 at 10 ms and 0.74 at 50 ms. With the aluminium wall 0.50. So for a real cryostat thin steel without active shielding gains little, and the
argument for the active shield is much stronger than the text says. l. 229 only mentions "other terms", far from the decision.
Add before «تصمیم گروه»: «یک هشدار: این مدل فقط دیواره تونل را دارد. فولاد نازک میدان متغیر را عبور می‌دهد و پشت آن، پوشش حرارتی سرد از
آلومینیوم قرار دارد، با ثابت زمانی بیش از ۱۰۰ میلی‌ثانیه. اگر پوششی مانند پوشش تمرین ششم را هم به مدل بیفزاییم، گرادیان در همان لحظه با فولاد
به جای ۹۱ درصد حدود ۵۹ درصد است. پس فولاد نازک به تنهایی کافی نیست و پوشش فعال ضروری است.»
And in the opening question or directly below it: «در این فصل فقط اثر همین دیواره را حساب می‌کنیم.» Correct «کمبود گرادیان به ۰٫۴ درصد می‌رسد» to
«کمبود گرادیان ناشی از دیواره به ۰٫۴ درصد می‌رسد». A test in `test_matter.py` for the second shell is worth having.

**M2 (MISLEADING)** `_08-h` table 8.7 and l. 68: 35.5 ms is for an endless tube. The slowest pattern of the real 1.8 m wall in a uniform
axial field is **29.9 ms** (steel 1.00 ms). The caption calls 35.5 the time that decides for the bore. In `_08-i` l. 33 the
shorter times are explained by the opposite halves only; the finite length acts too.
Add to the caption of table 8.7: «برای لوله بسیار بلند؛ لوله ۱٫۸ متری در همان میدان حدود ۳۰ و ۱٫۰ میلی‌ثانیه دارد.»

**M3 (MISLEADING)** `_08-m` example 1: the foil tube has radius 35 cm, which is the patient bore (70 cm, `story.md`). The RF coil must
stand inside the foil, so there is no room. Use 37 cm (gradient loops at 38): τ = 0.47 ms; the conclusion stays. Change «شعاع ۳۷
سانتی‌متر», «(0.37)», «$4.7\times10^{-4}$», «۰٫۴۷ میلی‌ثانیه».

**M4 (MISLEADING)** `_08-m` l. 26: a slit along the axis cuts the current path only for the $z$ gradient. The $x$ and $y$ coils drive
saddle-shaped loops that also close between two axial slits. Add: «این شکاف برای گرادیان راستای $z$ است. جریان گردابی گرادیان‌های $x$ و $y$ حلقه‌های
زینی‌شکل روی لوله است؛ برای آن‌ها شکاف‌ها را بیشتر می‌کنند یا در دو راستا می‌برند.»

**M5 (MISLEADING)** `_08-k` table 8.10 (Q = 796 at 127.7 MHz) lists body, capacitor and solder as missing losses, but not radiation. For
this loop in free space $R_{rad}=20\pi^2(2\pi a/\lambda)^4=63$ mΩ beside 297 mΩ of the wire: Q = 656. At 2.13 MHz it is
negligible. Caption: «حلقه مسی تنها، بدون بدن، خازن، لحیم و تابش. در ۱۲۷٫۷ مگاهرتز، تابش به تنهایی $Q$ حلقه آزاد را به حدود ۶۶۰ می‌رساند.»
Then «$Q$ حلقه تنها با $\sqrt f$ متناسب است» needs «اگر فقط تلفات سیم را بشماریم».

**M6 (MISLEADING)** `_08-k` l. 36, Litz: «قطر هر رشته باید کوچک‌تر از عمق پوستی باشد» is necessary, not sufficient: the proximity loss grows
with the number of strands. Add: «این شرط لازم است ولی کافی نیست: هر چه تعداد رشته‌ها بیشتر باشد، رشته باید نازک‌تر باشد.»

## UNCLEAR

**U1** `_08-i` l. 63: the 17 mm assumes that the shortfall stays constant during the readout. With steel it falls to 2 % in one more
millisecond. Add «و این کمبود در مدت خواندن ثابت بماند».
**U2** `_08-f` l. 72: «ده‌ها کیلومتر» is the wavelength at about 10 kHz; at 1 kHz it is 300 km. → «ده‌ها تا صدها کیلومتر».
**U3** `_08-m` l. 16: $e^{-6}$ is the field at that depth in thick copper; behind the foil it is smaller still. Add «میدان پشت ورق از این هم کوچک‌تر
است».
**U4** `_08-z` l. 196: «سند» for susceptibilities of bone and fat hides that the paper only used them as inputs (see W1, W2).

## WISH

**S1** The answer depends strongly on the coil radius. My values for aluminium / steel: 34 cm 0.69 / 0.95; 36 cm 0.60 / 0.93; 38 cm
0.50 / 0.91; 40 cm 0.39 / 0.89 (loop distance scaled). One sentence in «دامنه کاربرد» would say so. 38 cm is a reasonable radius for a
70 cm patient bore.
**S2** Say what is usual: warm bores are usually made of stainless steel (patent US 7,962,019, seen only through a search summary: open before
citing). The chapter now says nothing about commercial walls, so the reader cannot see that the group's choice is the ordinary one.
**S3** Chapter 25 needs the **heating** by eddy currents in the shields (old text l. 856, 960 points here). One sentence in `_08-h`:
«این جریان فلز را هم گرم می‌کند؛ توان در یکای سطح $K^2/(\sigma d)$ است.»
**S4** Chapter 31 points here for a transfer function with several poles: one sentence after eq. 8.27, that each exponential is one pole.

## Recalculated and right

Rod 49.4 A/m, 62 µT; refraction 0.32°; sphere, cylinder and N with their proofs; Lorentz factors 0, +1/3, −1/6 (and in the source, p. 44);
shape table −401 / 0 / +200 / +801 Hz; air ball table; signs (positive = higher frequency, as `story.md`). Wall in the static field by summing
the bound currents: −0.041 ppm; steel −4.20 to −8.00 ppm, differences −0.31 and −0.58. Muscle ratios, 119, wavelengths, depths, relaxation time.
Skin depths; 0.080 and 0.0016 ms; 35.5 and 1.19 ms; 447. Pre-emphasis pair by solving the equation; 0.18 %. Wire ratios 5.78 and 43.0, L 0.294 µH,
Q 99. Slab 0.24 and 0.20. Implant 23.5 and 6.0 mm; bench tube 4.7 ms and 0.42 mm. Answers 1-4, 6, 8-14, except the wording in W6. Derivations
1 to 6. Position errors 17, 5.0, 0.9 mm.

## Sources

Opened: keskin2026 (values are simulator inputs), soliman2016artefacts (table 1: aluminium 20.7-20.9, titanium 182, austenitic steel
3520-6700, air 0.36: agrees), nussbaum2022thermal (supports both sentences; its thermal effects are largely from eddy currents **inside** the
gradient coil, so do not present it as evidence for the wall), spees2011eddy (abstract: agrees), zulf2025review (agrees), flynn1968steel (7.17e-7 at 20 °C:
agrees), usto33b1 (40-48 %: agrees).

## Neighbouring chapters

Chapters 14, 26, 27, 28, 32, 37 and 45 find what they point to. Chapter 25: S3. Chapter 31: S4. Chapter 29 l. 262 points here for the
scalar potential and Laplace's equation, which chapter 8 no longer has: derive it there. The surface-current boundary condition it needs is here.

## Not checked

NBS Handbook 100 and the IT'IS 5.0 files were not opened (muscle was checked through my own Cole–Cole calculation). Hopkins 1997 as abstract only;
Szczepaniak 2002 only through the abstract that cites it. The 1/20 of the active shield is an assumption, not tested. The nuclear ratio 2300 was not
recalculated. Printed pages were seen only as overview sheets, not one by one.
