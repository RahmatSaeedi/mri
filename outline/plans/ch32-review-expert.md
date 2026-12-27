# Chapter 32, review of the subject expert (RF coils)

**Counts: WRONG 2, MISLEADING 5, UNCLEAR 5, WISH 4.**
File names are short for `chapters/32/_32-X-*.qmd` (`a:65` = lesson a, line 65; `z` = closing).
My programs: `_render/review-ch32-expert/a.py` to `e.py` (nothing imported from the companion). They solve the same half-space
problem on another integration contour with exact Bessel functions for the wire, so they test the programming and the
numbers, not the half-space model itself.

## WRONG

**W1 (WRONG)** j:24. Now: «جریان کنار خازن ۹٫۱ درصد کمتر از جریان وسط رسانا باشد».
Problem: the number is 8.7 %. How I know: $\cos(k_0\pi a)=\cos(0.4204)=0.9129$, so $1-0.9129=0.087$. The companion prints 0.9129
too (`expected/c_circuit.txt`). The other two of the series, 0.6 % (four segments) and 0.0025 % (bench), are right.
Corrected: «موج ایستاده روی آن سبب می‌شود جریان کنار خازن ۸٫۷ درصد کمتر از جریان وسط رسانا باشد.»

**W2 (WRONG)** e:3 and h:3, h:32. Now: «نیلوفر، فیزیک‌دان گروه»؛ «بهنام، فیزیک‌دان گروه»؛ «پاسخ بهنام».
Problem: `outline/story.md` has four people. نیلوفر is the imaging specialist; the physicist is مریم; there is no بهنام, and no other
chapter has him.
Corrected, e:3: «نیلوفر، کارشناس تصویربرداری گروه، حلقه لوله‌ای را …» h:3: «مریم، فیزیک‌دان گروه، می‌پرسد: …» h:32: «پاسخ مریم برای این حلقه‌ها …»

## MISLEADING

**M1 (MISLEADING)** i:26, i:46, i:50, z:18. Now (i:50): «با نوفه بدنی که حلقه روی آن است حدود $0.45d$ است؛ حلقه واقعی میان یا نزدیک این دو است.»
Problem: $d/\sqrt5$ holds only for a loop **on** the surface. The loop of the chapter is 1 cm away, and there body noise alone gives no
useful best radius: for $a\ll h$, $R_b\propto a^4$ and $\beta^2\propto a^4$, so the SNR becomes flat as the loop shrinks. What stops the shrinking
at 3 T is the loss of the **coil**. The agreement of 2.2 cm with $5/\sqrt5=2.24$ cm is a coincidence, and the 1.8 cm of the tube is not
between 2.24 and 5.
How I know: SNR against the 5 cm loop, point at $d=5$ cm:

| Radius (cm) | 0.6 | 1.0 | 1.5 | 1.76 | 2.24 | 3.0 |
|---|---|---|---|---|---|---|
| body only, static, on the surface | 0.99 | 1.21 | 1.38 | 1.42 | **1.45** | 1.39 |
| body only, static, gap 1 cm | 1.92 | 1.91 | 1.86 | 1.82 | 1.73 | 1.53 |
| body only, 3 T full wave, gap 1 cm | 1.62 | 1.62 | 1.60 | 1.58 | 1.52 | 1.39 |
| tube, 3 T, gap 1 cm | 1.07 | 1.38 | 1.50 | **1.51** | 1.49 | 1.38 |

With twice the coil loss the best radii at 3 T move from 2.2 to 2.5 cm (wire) and from 1.8 to 2.0 cm (tube).
Corrected, add after i:26: «رابطه $d/\sqrt5$ فقط برای حلقه‌ای است که **روی** جسم قرار دارد. اگر میان حلقه و جسم فاصله باشد، نوفه بدن حلقه‌های بسیار کوچک چنان کم می‌شود که کوچک‌تر کردن حلقه، تا جایی که فقط نوفه بدن را حساب کنیم، زیانی ندارد. آنگاه حد پایین شعاع را مقاومت خود حلقه تعیین می‌کند.»
i:50: «شعاع مناسب به منبع نوفه بستگی دارد. برای نقطه‌ای به فاصله $d$، با نوفه سیم‌پیچ حدود $d$ و با نوفه بدن، اگر حلقه روی بدن باشد، حدود $0.45d$ است. با فاصله از بدن، بهترین شعاع را باید با هر دو مقاومت حساب کرد؛ ممکن است از $0.45d$ هم کوچک‌تر شود.»
z:18, condition: «نوفه سیم‌پیچ غالب، یا نوفه بدن غالب و حلقه روی سطح؛ نقطه روی محور».

**M2 (MISLEADING)** j:42, z:5, f:58. Now (j:42): «سیم معمولی تقریباً کافی است»; (z:5): «جنس رسانا اهمیت کمی دارد».
Problem: that was shown for the 5 cm loop (1.01), but the answer recommends a 2 cm loop, and there copper counts again.
How I know: radius 2 cm, 3 T: tube against 1 mm wire 1.083; 2 mm wire against 1 mm wire 1.043; the coil makes 22 % of the noise variance
with the 1 mm wire and 8 % with the tube, without solder. Kumar's conference abstract gives a coil noise figure of 1 dB at a
radius of 16 mm at 3 T. By f:62, the chapter's own rule, this matters.
Corrected, j:42: «سیم ضخیم‌تر یا لوله: حدود ۸ درصد بهتر از سیم ۱ میلی‌متری؛ برای شعاع $5\ \mathrm{cm}$ فقط ۱ درصد».
z:5: «یک دور با شعاع حدود ۲ سانتی‌متر و دو قطعه مناسب است. جنس و ضخامت رسانا در حلقه ۵ سانتی‌متری تقریباً بی‌اثر بود، ولی در حلقه ۲ سانتی‌متری لوله حدود ۸ درصد بهتر از سیم نازک است.»

**M3 (MISLEADING)** g:44. Now: «مدل ما برای همان حلقه، بدون مقاومت لحیم، ۰٫۴ تا ۰٫۶ دسی‌بل می‌دهد؛ حلقه واقعی کمی بدتر است.»
Problem: only the field with the best agreement is compared. The abstract also gives 3 dB (1 T) and 1.9 dB (1.5 T). There the model gives 1.6 to
2.2 dB and 1.0 to 1.4 dB. In resistance, the real coil loses 1.35 to 2.2 times what the model has: not «کمی». This is also the
only test of the coil model against a measurement in the chapter. (Gap 2 to 5 mm and 0.7 S/m are assumed in both; the paper's own
phantom and gap I could not read.)
Corrected: «مدل ما برای همان حلقه، بدون مقاومت لحیم، در ۳ تسلا ۰٫۴ تا ۰٫۶ دسی‌بل و در ۱ تسلا ۱٫۶ تا ۲٫۲ دسی‌بل می‌دهد. پس مقاومت حلقه واقعی حدود ۱٫۴ تا ۲ برابر مدل ماست: لحیم، خازن و اتصال‌ها را نباید ناچیز گرفت.»

**M4 (MISLEADING)** a:65, z:54 (exercise 8). Now: «بیشتر مقاومت حلقه لوله‌ای از **خازن** است، نه از مس.»
Problem: this is a result of the assumed capacitor Q of 1000, printed as a finding. Share of the capacitor in $R_c$ of the tube at 127.7 MHz:
81 % (Q 300), 56 % (1000), **39 %** (2000), 30 % (3000). Good RF ceramic capacitors of a few pF reach the higher values (from memory).
The headline numbers are robust: with capacitor Q from 300 to 3000, 1.88 runs from 1.72 to 1.94, and 1.01 from 1.020 to 1.011.
Corrected, a:65: «با فرض ضریب کیفیت ۱۰۰۰ برای خازن، بیش از نیمی از مقاومت حلقه لوله‌ای در ۱۲۷٫۷ مگاهرتز از **خازن** است، نه از مس. با خازنی دو برابر بهتر، این سهم به ۳۹ درصد می‌رسد. پس در این بسامد، برگه مشخصات خازن به اندازه جنس رسانا مهم است.»
z:54: «با فرض این فصل، در ۳ تسلا بیشتر مقاومت حلقه لوله‌ای از خازن است …»

**M5 (MISLEADING)** j:43 with j:45. Now: ten turns and, in the same column, «سود … 1.97».
Problem: 1.97 belongs to one tube turn without solder and without proximity effect. Ten turns side by side with the same total surface
have a higher resistance. If proximity raises the copper resistance 1.5 times the gain is 1.75; if 2 times, 1.59 (these two factors are
examples, not a calculation of a winding). j:15 names the effect, but the table and z:5 do not.
Corrected, j:45: «حداکثر 1.97؛ اثر مجاورت دورها از آن می‌کاهد». Add after the table: «اگر اثر مجاورت مقاومت مس را ۱٫۵ برابر کند، سود ده دور از ۱٫۹۷ به ۱٫۷۵ می‌رسد.»

## UNCLEAR

**U1 (UNCLEAR)** h:18 against chapter 20. Chapter 20 prints a crossing at 0.16 T for a loop of radius 14 cm; here a loop of 5 cm crosses at 0.078 T
(tube) or 0.24 T (wire), and h:18 says «حلقه کوچک‌تر مرز را به بسامد بالاتر می‌برد». The reader sees the smaller tube loop cross **lower**.
Both are right: chapter 20 has a ball of 9 cm at the centre of the loop and 0.5 S/m, here an endless tank 1 cm away. I get 4.46 mΩ for that ball
(chapter 20: 4.5) and 89 mΩ for the 14 cm loop at 1 cm from a half-space, also 0.5 S/m.
Corrected, add to h:18: «در @sec-ch20 مرز برای حلقه‌ای ۱۴ سانتی‌متری ۰٫۱۶ تسلا بود. آنجا سر، کره‌ای ۹ سانتی‌متری دور از سیم بود؛ اینجا مخزنی بزرگ در یک سانتی‌متری سیم است و نوفه بیشتری می‌افزاید.»

**U2 (UNCLEAR)** z:74, noise answer 3. Now: «جریان‌های آب میدان را در عمق کم می‌کنند، پس توان کمتری تلف می‌شود.»
Problem: c:23 says that at 4 cm the field is 12 % **stronger**. Both hold, at different places: the loss that disappears is deeper than about 8 cm and
farther than about 10 cm from the axis. Also two effects compete: currents alone would give 8.0 Ω; the displacement current brings it back to 13.0 Ω (static 20.2).
Corrected: «جریان‌های آب میدان را در بخش‌های عمیق و دور از محور، بیش از حدود ۸ سانتی‌متر، کم می‌کنند و توان کمتری آنجا تلف می‌شود. جریان جابه‌جایی بخشی از این کاهش را جبران می‌کند؛ برای همین میدان در عمق ۴ سانتی‌متر کم نشده است.»

**U3 (UNCLEAR)** d:46, h:3 against d:19. The signal ratio is «حدود ۴۰۰۰» in the lesson and «حدود ۳۶۰۰» in its own self-test and in lesson h. The 241 and
130 of h:32 use 4000 (the stronger field at 3 T).
Corrected, d:46: «چرا سیگنال ۳ تسلا هزاران برابر، و نه ۶۰ برابر، سیگنال ۵۰ میلی‌تسلا است؟» z:72: «مغناطش و بسامد هر کدام ۶۰ برابرند: ۳۶۰۰ برابر. میدان حلقه در عمق ۴ سانتی‌متر هم ۱۲ درصد بیشتر است و نسبت به حدود ۴۰۰۰ می‌رسد.» h:3: «سیگنال، با $\beta$ ثابت، ۳۶۰۰ برابر می‌شود.»

**U4 (UNCLEAR)** j:49. The RF shield, gradient coil and cable are said only to add **resistance**. A shield close to the coil also weakens $\beta$: its
currents oppose those of the coil. The review the chapter cites (full text read) has a simulation of a head coil of 180 × 240 mm: a shield of 300 mm instead of
280 mm gives 15 % more transmit field, 320 mm about 20 %. Two Q values do not show this loss.
Corrected, add: «پوشش [RF]{.ltr} زیان دومی هم دارد: جریان‌های آن با میدان حلقه مخالفت می‌کنند و $\beta$ را کم می‌کنند. در یک شبیه‌سازی از سیم‌پیچ سر، بزرگ کردن قطر پوشش از ۲۸ به ۳۲ سانتی‌متر، میدان را حدود ۲۰ درصد بیشتر کرد [@webb2023lowfield]. دو $Q$ این زیان را نشان نمی‌دهد؛ باید $\beta$ را هم سنجید.»

**U5 (UNCLEAR)** z:134. Now: «تاریخچه این رابطه را یکی از پدیدآورندگان آن نوشته است [@hoult2009radio].» By its title and the part of the abstract I could see, the paper is
the history of the dispute whether the NMR signal is a radio wave, not of this formula. The bibliography says that the introduction was read too; I could not open it.
Corrected: «یکی از پدیدآورندگان این روش، تاریخچه بحث درباره سهم موج رادیویی در سیگنال را نوشته است [@hoult2009radio].»

## WISH

**H1 (WISH)** g:22 or b:44. The cable is the most common trap for a builder and is missing: current on the outside of the cable changes tuning, Q and safety.
One sentence is enough; the balun itself belongs to chapter 33. Text: «اگر با دست زدن به کابل، بسامد یا تطبیق تغییر کند، روی غلاف کابل جریان می‌گذرد و کابل بخشی از سیم‌پیچ شده است. راه جلوگیری از آن در @sec-ch33 است.»

**H2 (WISH)** e:48. Salt is not needed for the lopsided image: at 3 T the ratio $B_1^+/B_1^-$ at $y=+3$ cm is 1.68 in the salt water, 1.46 with
permittivity 78 and no conductivity, 1.39 with conductivity alone, 1.00 with neither. Text: «آب بدون نمک هم در این بسامد تقارن را می‌شکند، چون طول موج در آن کوتاه است.»

**H3 (WISH)** h:38. Give the quantity its name, because the first draft of chapter 34 refers to it as introduced here: «بهترین نسبت ممکن از هر سیم‌پیچی، **نسبت سیگنال به نوفه ذاتی نهایی** ([ultimate intrinsic SNR]{.ltr})».

**H4 (WISH)** j:21. For 1 W the 57 V look harmless. Voltage grows with the root of power: at 1 kW it is 1.8 kV over one capacitor. Text: «در یک کیلووات، همین ولتاژ ۱٫۸ کیلوولت می‌شود؛ خازن سیم‌پیچ فرستنده باید آن را تحمل کند (@sec-ch33).»

## Checked and right

- **Coil:** L 181.8 and 294.3 nH; wire resistance with exact Bessel functions 6.39, 39.8, 49.2, 297 mΩ; radiation 63 mΩ; Q 275, 90, 565, 396; bandwidths; 8.5 pF, 30.7 nF.
  A hollow tube equals a rod here (skin depth 45 and 5.9 µm). The crowding of current to the inner side of a single 5 cm loop is of order $(r_w/a)^2$, below 1 %.
- **Matching:** all values of b, example 1 and exercise 4; $|\Gamma|$ 0.22 and 0.96, also when the 3.5 nH change of L is included. The claim about the preamplifier is right:
  lossless matching leaves the SNR of the coil alone, and 0.5 to 1.2 dB is 12 to 32 % more variance. That 50 Ω need not be the best source is said and sent to chapter 34.
- **Field and power:** 4.44 and 4.96 µT/A; 26.7 and 0.965 µT/√W; 0.56 and 27 W. The factor 1/2 and peak against mean power are consistent.
- **Signal and noise:** M 1.64e-4 A/m, 0.62 nV, 15.0 pV/√Hz, SNR 42 and 22; the noise of a fitted amplitude $\sqrt{4k_BTR/t_s}$ is right.
- **Signs:** with $e^{+i\omega t}$ and clockwise precession both formulas and the full table are right. Phase 32.3°. Stronger transmission at $y=+3$, stronger reception
  at $y=-3$; the ellipse turns clockwise at $+3$; the contour files for 4, 2 and 1 µT/A lie on their levels within 0.5 %. The abstract of Collins says the same about reception.
- **Load:** 1/3 on the surface, 0.68 at 1 cm; 5.6 and 5.0 mΩ, 20.2 and 13.0 Ω. The half-space is a fair model of a «large tank»: a layer of 10 cm gives 12.8 Ω at 3 T (1 % less) and 4.5 mΩ at 50 mT (10 % less).
- **Frequency:** crossings 10.4, 3.3, 11 MHz; all ten local exponents; 241 and 130. 7/4 and 1 are right as limits, and the rise at 127.7 MHz is real in this model.
- **Radius:** $d$ and $d/\sqrt5$ under their conditions; 4.6, 4.0, 2.2, 1.8 cm; gains; 5.4 cm for 11 cm. Kumar 2008 ($r_8\approx0.6d$, $r_8/r_0\approx1.3$) gives $r_0\approx0.46d$ at 3 T: the literature agrees.
- **Others:** turns cancel; 6.5 % for the solder; 3.1 m; 0.09 pF; 57 and 14 V; k 0.055, 124.4 and 131.4 MHz; quadrature √2 and half the power; the other exercises and derivations 1 to 3.
- **Sources opened:** Webb and O'Reilly, full text: all four Q pairs, 37 µT/√W, 0.5 to 1.2 dB, and 15.4, 23.5, 31.2 are there. Abstracts of Kumar 2009 and 2008, Edelstein, Shen, Le Ster, Wang, Collins: they support the sentences.
  «شعاع کمتر از ۲۰ میلی‌متر» (j:30) is from the conference abstract of the Kumar group (ISMRM 2009, 4728), not from the journal abstract; the data table should say so. NBS Handbook 100: 58 m/(Ω mm²).
- **Dropped from the first draft:** the corrections in the plan are right (ring-down, fifth power, $a\approx d$, Q ratios 3 and 5, bandwidth and time together, 1.7 to 1.8 without a source).
  Saddle, birdcage, detuning, balun, preamplifier decoupling, overlap and Friis are treated in the drafts of 33 to 36 and may stay there.
- **For the coordinator:** the first draft of chapter 34 (line 39) still says that $a\approx d$ is best. Correct it with lesson i when 34 is written. Chapters 33, 35, 37 and 57 find what they refer to: $B_1^+/\sqrt P$, $Q_u/Q_\ell$, $R_b$, $|\Gamma|$.

## Not checked

- Full texts of Kumar 2009, Shen, Edelstein, Collins and Hoult 2009. For Hoult the abstract database had no text, only a search excerpt.
- The optimum number of turns in Shen and the size of the proximity effect in a real ten-turn coil.
- The loss of the electric field of the capacitors in the water; the chapter too gives only the ratio 1/16.
- A body with layers and a far wall of real shape. My «full solution» is the same half-space, solved another way.
- From memory: Q of good RF capacitors (M4).
