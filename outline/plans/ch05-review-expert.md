# Chapter 5: subject expert's review

**Counts:** WRONG 4, MISLEADING 6, UNCLEAR 4, WISH 4.

Own route: `_render/review-ch05-expert/check.py` (NumPy/SciPy; plate by matrix form, image sums of erfc and matrix exponential;
damping by matrix exponential; nothing imported from `companion/`). All printed numbers were recomputed except the first-draft code outputs quoted in the plan. Those not listed below agree.

## WRONG

**W1 (WRONG)** `_05-e-steps.qmd:52`. Now: «روش اویلر برای رسیدن به همین خطا به حدود ۶۰ هزار شیب نیاز دارد».
Problem: the number is five times too large. How I know: the Euler error at 400 s is 40/(2e·n) = 7.36/n. For the RK4 error of the table,
5.9e-4 K, n = 12 470; running n = 12 500 gives 5.89e-4. The table itself shows it: 0.47 K at 16 steps, times 16, is 7.5.
Cause: `steps.py`, section `e_steps`, searches for `< 1.2e-4`, but the RK4 error with h = 100 s is 5.9e-4 (`expected/e_steps.txt`).
Correct the threshold there too (use the computed RK4 error, not a typed number). The conclusion of the paragraph stands: 16 against 12 500.
Ready to paste: «روش اویلر برای رسیدن به همین خطا به حدود ۱۲ هزار و ۵۰۰ شیب نیاز دارد.»

**W2 (WRONG)** `_05-z-closing.qmd:120`, answer 13. Now: «$x=3\sqrt{5/10.6}=2.1\ \mathrm{mm}$».
Problem: the design misses its own requirement. 2.06 was rounded up; at 2.1 mm the delay is 5.2 s, and Hadi wants less than 5 s. At 2.0 mm it is 4.7 s (exact series).
Ready to paste: «$x=3\sqrt{5/10.6}=2.06\ \mathrm{mm}$. این بیشترین عمق مجاز است، پس آن را رو به پایین گرد می‌کنیم: ۲ میلی‌متر، با تأخیر ۴٫۷ ثانیه. در عمق ۲٫۱ میلی‌متر تأخیر ۵٫۲ ثانیه می‌شود.» (The rest of the answer stays.)

**W3 (WRONG)** `_05-f-stability.qmd:50`. Now: «روی محور حقیقی تا $\lvert h\lambda\rvert=2.79$».
Problem: a limit was rounded to the wrong side. The limit is 2.7853; at 2.79 the growth factor is 1.007, so the printed "limit" is unstable. The same
holds slightly for 2.83 (limit 2.8284, factor 1.004).
Ready to paste: «روی محور حقیقی تا $\lvert h\lambda\rvert\approx2.78$ و روی محور موهومی تا $2\sqrt2\approx2.82$». In answer 8 write $h=2\sqrt2/\omega_0=3.5\ \mathrm{ns}$.

**W4 (WRONG, last digit)** `_05-z-closing.qmd:110`, answer 3. Now: «$1.106$». It is 1.1071 (the program also prints 1.107); the linear rate is 9.7 % lower, so the
"about 10 percent" is right. Ready to paste: «نسبت آهنگ واقعی به آهنگ خطی $1.107$ است؛».

## MISLEADING

**M1 (MISLEADING)** `_05-c-damping.qmd:3, 60` and `_05-d-resonance.qmd:3`. The platform is there «تا لرزش کف به آن نرسد», and the lesson then chooses
$\zeta=0.78$ from the settling time alone. Problem: for vibration that comes from the floor, the damper itself carries it to the
platform. The amplitude ratio is $\sqrt{1+(2\zeta x)^2}/\sqrt{(1-x^2)^2+(2\zeta x)^2}$, not the formula of lesson d. At 50 Hz (x = 9.93) it is 0.023 for
$\zeta=0.1$ and 0.157 for $\zeta=0.78$: seven times worse. The choice serves the settling time and harms the purpose named in the first
sentence. Lesson d (force on the platform) is correct in itself, but the reader will apply it to the floor. Ch 30 states this trade-off, so the two chapters disagree.
Ready to paste, after «$\zeta=1$ بهترین انتخاب است.» in c:
«این انتخاب فقط زمان آرام گرفتن را در نظر می‌گیرد. میراگر قوی، لرزش تند کف را هم بیشتر به سکو می‌رساند: در ۵۰ هرتز، با $\zeta=0.1$ حدود ۲ درصد و با $\zeta=0.78$ حدود ۱۶ درصد دامنه لرزش کف به سکو می‌رسد. پس برای جدا کردن سکو از لرزش کف، میرایی کمتری برمی‌گزینند (@sec-ch30).»
In d, after step 3 of the derivation or after the three regions: «این رابطه برای نیرویی است که به خود سکو وارد شود. اگر کف بلرزد، میراگر نیز نیرو منتقل می‌کند و رابطه دیگری لازم است (@sec-ch30).»

**M2 (MISLEADING)** `_05-m-examples.qmd:40`. Now: «با کوتاه کردن گام، ناپایداری عددی ناپدید می‌شود، ولی ناپایداری فیزیکی می‌ماند.»
Problem: contradicts lesson f, which proves that Euler is unstable for pure rotation at **every** step. What does hold: over a fixed time the false growth tends to 1
(250 Hz, 100 ms: factor 2.0e5 with 0.1 ms, 3.4 with 0.01 ms, 1.13 with 0.001 ms).
Ready to paste: «گام را چند بار کوتاه کنید و همان بازه زمانی را دوباره حساب کنید. رشدی که از روش عددی باشد، کم می‌شود و سرانجام از میان می‌رود؛ رشد فیزیکی به مقدار معینی نزدیک می‌شود که صفر نیست.»

**M3 (MISLEADING)** `_05-h-diffusion.qmd:42`. Now: «هوای ساکن گرمای کمی می‌برد. از آن چشم می‌پوشیم».
Problem: true for the 90 s, false for the later curves of @fig-ch05-profiles and for the end temperature. With an ordinary 10 W/m²K and
$\kappa=0.19$ W/mK, $hL/\kappa\approx0.5$. I solved the plate with that loss: the delay changes from 90.5 to 92.9 s (+3 %), but at 600 s the sensor
side is at 11.3 K instead of 15.0, and finally 13.3 K instead of 20. The simplification is honest only for the question asked.
Ready to paste: «در $x=L$ هوای ساکن گرمای کمی می‌برد. از آن چشم می‌پوشیم: **شار** صفر است، پس شیب دما صفر است. این ساده‌سازی برای تأخیر ۱ درجه‌ای خوب است: با اتلاف معمول هوا (۱۰ وات بر متر مربع کلوین) تأخیر فقط حدود ۳ درصد بیشتر می‌شود. ولی دمای پایانی طرف حسگر را تغییر می‌دهد: حدود ۱۳ کلوین به جای ۲۰.»

**M4 (MISLEADING)** `_05-m-examples.qmd:22`, magnet discharge. The arithmetic is right (88.45 s, 500 V, 407 s, 13.5 %; 11.06 MJ), but the text does not say that this
discharge would not protect the magnet, and only the voltage appears as a reason to choose R. With the values of Ch 22 (4.785 mm² metal, copper ratio 8) the copper carries
118 A/mm², and $J^2\tau/2=6\times10^{17}$ A²s/m⁴. From memory (not opened), copper reaches room temperature at about 1 to 2 × 10¹⁷, so a
wire that has become normal at one point would be destroyed. Real magnets of this class spread the quench through the winding.
Ready to paste, before the last sentence of «تفسیر»: «این حساب فقط مدار را نشان می‌دهد و طرح حفاظت نیست. اگر نقطه‌ای از سیم ابررسانایی خود را از دست بدهد، تخلیه‌ای با ثابت زمانی ۸۸ ثانیه برای نجات آن بسیار کند است.»
(If Ch 24 is rewritten first, take the limit from there.)

**M5 (MISLEADING)** `_05-z-closing.qmd:5`. Now: «زهره شیاری در ورق می‌تراشد و حسگر را در ۳ میلی‌متری سیم‌پیچ می‌گذارد. همان محاسبه برای این عمق ۱۱ ثانیه می‌دهد.»
Problem: 10.6 s is the time at 3 mm depth inside an **intact** 10 mm plate. At the bottom of an open groove there is air behind the sensor, not plastic. For a wide groove
(a 3 mm plate, insulated behind) the time is 8.1 s; a narrow or refilled groove lies between the two. The decision is unaffected, since 11 s is the cautious number.
Ready to paste, after «۱۱ ثانیه می‌دهد»: «این عدد برای حسگری است که دور آن با همان پلاستیک پر شده باشد. اگر شیار پهن و خالی بماند، تأخیر به ۸ ثانیه نزدیک می‌شود، چون پشت حسگر پلاستیکی نیست که گرما را بگیرد.»

**M6 (MISLEADING)** `_05-z-closing.qmd:71`, exercise 12. The result (3.0 ms) holds only for a field **parallel** to a large sheet. A field perpendicular to a finite
sheet decays with a time set by the width of the sheet as well.
Ready to paste: «میدان مغناطیسی، موازی با سطح ورقی مسی و بزرگ به ضخامت ۲۰ میلی‌متر، در دو طرف آن ناگهان و به یک اندازه تغییر می‌کند.»

## UNCLEAR

**U1 (UNCLEAR)** `_05-i-grid.qmd:67-76`. «تفاوت‌ها تقریباً هر بار به یک‌چهارم می‌رسند» cannot be checked from the printed table: 88.4, 90.0, 90.3, 90.4 give 1.6, 0.3, 0.1.
Print two decimals: **88.44, 89.97, 90.35, 90.44**; the differences are then 1.53, 0.38, 0.09, and the exact value is **90.48**. Ready to paste after the table:
«تفاوت‌ها ۱٫۵۳، ۰٫۳۸ و ۰٫۰۹ است: تقریباً هر بار یک‌چهارم، همان‌گونه که از خطای مرتبه دو انتظار داریم.»

**U2 (UNCLEAR)** `_05-k-laplace.qmd:23`. The conclusion about the largest **deviation** needs the minimum too; only the maximum is argued. The claim itself is
right: $B_z-B_z(0)$ is harmonic, so both extremes lie on the surface.
Ready to paste: «میانگین چهار عدد از بزرگ‌ترین آن‌ها بیشتر و از کوچک‌ترین آن‌ها کمتر نیست. پس اگر دما ثابت نباشد، هم گرم‌ترین و هم سردترین نقطه روی مرز است.» and then
«پس بیشترین انحراف $B_z$ از مقدار مرکز، چه مثبت و چه منفی، روی سطح ناحیه تصویربرداری رخ می‌دهد.»

**U3 (UNCLEAR)** `_05-m-examples.qmd:28`. A percentage per kelvin needs its reference temperature. Ready to paste:
«مقاومت مس با هر کلوین حدود ۰٫۳۹ درصد مقدار آن در ۲۰ درجه سلسیوس زیاد می‌شود. دمای اتاق را ۲۰ درجه می‌گیریم.»

**U4 (UNCLEAR)** `_05-z-closing.qmd:223, 227` and ledger A-103, A-104: the inputs marked as without source now have one.

| Input | Source opened by me on 2026-12-24 | What it says |
|---|---|---|
| $D$ of plastic | Baccoli et al., *Case Studies in Thermal Engineering* 40 (2022) 102533, doi 10.1016/j.csite.2022.102533, section with table 1 | PMMA at 25 °C, eleven laboratories (their ref. 46: *High Temp.-High Press.* 42 (2013) 469, which I could not open): mean 0.113, lowest 0.095, highest 0.13 mm²/s; 1188 kg/m³; 0.193 W/mK |
| Copper, resistance | NBS Handbook 100, *Copper Wire Tables* (1966), PDF page 11, nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf | 0.00393 per °C at 20 °C; density 8.89 g/cm³ (conventional value for wire) |
| Copper, heat | NIST cryogenic material properties, OFHC copper, trc.nist.gov/cryogenics/materials/OFHC%20Copper/OFHC_Copper_rev1.htm | the fits, evaluated by me at 300 K: 396 W/mK (RRR 100, fit error 1 %), 389 J/kgK (5 %). The chapter's 400 and 385 lie inside |

$1.1\times10^{-7}$ is thus a good value for acrylic. The spread between the laboratories alone moves the delay from 77 to 105 s (88 s at the mean), so «حدود ۹۰ ثانیه» is the right precision, and "90.5" is only the solution of the model.
Ready to paste in the table: «مقدار گردشده برای پلکسی‌گلاس (PMMA)؛ یازده آزمایشگاه ۰٫۹۵ تا ۱٫۳ ضرب در $10^{-7}$ با میانگین ۱٫۱۳ یافته‌اند؛ برای طراحی واقعی، مقدار ماده خود را اندازه بگیرید».
For the copper row: «مقدار در ۲۰ درجه سلسیوس، [NBS Handbook 100]{.ltr}». Add after `:241`: «فقط پراکندگی اندازه‌گیری‌های یک نوع پلاستیک، تأخیر را میان ۷۷ و ۱۰۵ ثانیه جابه‌جا می‌کند.»

## WISH

**S1 (WISH)** `_05-h-diffusion.qmd`, after @eq-ch05-diffusion. The equation with a heat source is never written, though Ch 24 (quench), 28 and 30 (heated windings) start from it.
Ready to paste: «اگر در خود ماده هم گرما تولید شود، مانند سیمی که جریان دارد، توان تولیدشده در هر متر مکعب، $p$، به ورودی لایه افزوده می‌شود: $\partial u/\partial t=D\,\partial^2u/\partial x^2+p/(\rho c)$.»

**S2 (WISH)** `_05-f-stability.qmd:21`. With relaxation Euler does have a limit, $2T_2/(1+(2\pi\Delta f\,T_2)^2)=8.1\ \mathrm{\mu s}$ here; exercise 16 of Ch 12 asks for exactly this.
Ready to paste: «واهلش مرزی پدید می‌آورد، ولی مرزی بسیار کوتاه: برای مریم گام باید از ۸٫۱ میکروثانیه کوتاه‌تر باشد، ۱۲ برابر کوتاه‌تر از گام او.»

**S3 (WISH)** `_05-z-closing.qmd:241`. The sudden jump is a teaching case: the coil of lesson a (20 W, 400 s) cannot jump by 20 K. I ran the same plate behind that coil,
heated from room temperature: the sensor reaches 1 K after 170 s, when the coil is already 13.9 K warmer. Ready to paste:
«اگر سیم‌پیچ درس نخست با ۲۰ وات آرام گرم شود، حسگر پس از ۱۷۰ ثانیه ۱ کلوین نشان می‌دهد؛ در آن لحظه سیم‌پیچ حدود ۱۴ کلوین گرم‌تر شده است.» (It needs a line in `steps.py`.)

**S4 (WISH)** Links back. Of the chapters asked about, only Ch 12 cites @sec-ch05 now. When they are rewritten they should cite it instead of deriving again (table below).

## Checked and right

- Opening: 10 slices, 10 s, one minute, 3 mm: −782.4 K; all values with 5 slices between 0 and 18.5 K, delay 89.5 s. The growth of the fastest real mode is −3.37 (text: about −3.4).
- 90.48 s by two routes; 3 mm: 10.65 s; 5 mm plate: 22.6 s. Loss to air, slow heating and a sensor with heat capacity (5 % of the plate: 99 s) each lengthen the delay, as answer 13 says (glue not tested).
- Settling: 1.214, 0.189, 0.114, 0.184, 1.228 s; best ratio 0.7797. Q 134, 20 µs, 92 µs, 15.9 kHz agree with Ch 2. Exercise 5: 63.9 MHz, Q 161, 398 kHz, 0.8.
- Orders and halving test; growth 1.0113 and 7.4e4; implicit 1.9e-6; trapezoid 18.4°; 3.52 ns, 2.84 million steps.
- Stiffness is defined by stability against accuracy, not by the ratio alone: right. SciPy manual 1.18.0 opened: rtol 1e-3, Radau and BDF for stiff problems: agrees.
- Diffusion limit, weighted mean, 2-D and 3-D limits, Crank–Nicolson 28.6 / 90.6 and implicit 15.8 / 85.3; modes; 368 s; magnetic diffusion 0.0134 m²/s; Laplace grid; wave limit; finite element derivation.
- $e^{(A+B)t}=e^{At}e^{Bt}$ for all t only for commuting matrices: right; so is the limit "during a pulse", because without a pulse the two commute. Agrees with derivation 2 of Ch 12.
- Runaway: 47.4 K, 474 s, 128 W, 58 s. Joints: 2.46e-9 Ω. Uniqueness proof closes the promise of Ch 2.
- The plan's table «corrected»: the replacements I could recompute hold. One remark: 1.1e-4 for copper was a rounding, not an error (the NIST fits give 1.15e-4 with 8.89 g/cm³).

## Do the later chapters find what they need?

| Chapter | Finds | Missing here |
|---|---|---|
| 8 | field diffusion, slab mode; owns skin depth | nothing (M6 for the direction of the field) |
| 12 | matrix solution, growth factor | step limit with relaxation (S2) |
| 19 | exact step, order, non-commuting parts | nothing; symmetric splitting belongs there |
| 24, 28, 30 | time constant, diffusion, weak form | source term (S1); Ch 30: M1 |
| 25 | time constant, conduction law | conduction with $\kappa(T)$ belongs there |
| 31 | damping, overshoot, settling | nothing |

## Not checked

The 2013 comparison of eleven laboratories itself (seen only through Baccoli 2022); NETZSCH data pages (refused); the heating limit of copper in M4 (from memory); the first-draft program outputs quoted in the plan; figures were compared through their
source and data files and one overview sheet of the print, not page by page. Chapters 8, 19, 24, 25, 28, 30, 31 were searched, not read in full.
