# Chapter 2: review by the subject expert

Counts: **WRONG 3, MISLEADING 5, UNCLEAR 4, WISH 2.**
Own program: `_render/review-ch02-expert/check.py` (does not import the chapter's code).

The central result is right. A magnetization turning clockwise 250 times a second, projected on the axes of a clockwise
frame, gives (3.00, 4.00), (3.59, 3.48), (4.95, 0.71). A simulated receiver (real voltage, two reference waves, mean) turns
clockwise when the signal is above the reference. So "250 Hz, above, raise the reference" stands, and the signs agree with
chapter 11, lessons e and h.

## WRONG

**W1 (WRONG)** `_02-m-examples.qmd:38`. Now: «در طیف، خطی ضعیف در بسامد $-\Delta f$ دیده می‌شود، یعنی قرینه خط درست نسبت به بسامد مرجع.»
Problem: by the chapter's own two definitions the weak line is at $+\Delta f$. The right signal is $e^{-i2\pi\Delta f t}$,
so in lesson d («پادساعتگرد را مثبت بگیریم») its frequency is $-\Delta f$. The spectrum of lesson j, with kernel
$e^{-i\omega t}$, also puts the right line at $-\Delta f$ and the mirror at $+\Delta f$. The sentence is true only for the
distance of the Larmor frequency from the reference, and it does not say so.
How I know: FFT of the faulty readings with $\Delta f=+40$ Hz, 1 % and 1°: strong line at −40 Hz, weak line at +40 Hz
(peak of the magnitude 0.100 against 0.003; the foot of the strong line is included in the second).
Corrected, ready to paste:
«در طیف، افزون بر خط درست، خطی ضعیف در سوی دیگر بسامد مرجع و با همان فاصله از آن دیده می‌شود. اگر بسامد لارمور به اندازه $\Delta f$ بالاتر از بسامد مرجع باشد، خط آینه‌ای در جایی دیده می‌شود که به سیگنالی با بسامد $\Delta f$ پایین‌تر از بسامد مرجع تعلق دارد.»
Add in lesson j, after @eq-ch02-spectrum, because no place in the chapter says it:
«در اینجا سیگنال در چارچوب خودش ساکن است. اگر بسامد لارمور به اندازه $\Delta f$ بالاتر از بسامد مرجع باشد، سیگنال $e^{-i2\pi\Delta f\,t}$ است و با این تعریف طیف، خط آن در $-\Delta f$ می‌افتد. برای همین، هنگام خواندن محور طیف باید قرارداد علامت آن را دانست.»

**W2 (WRONG, figure against text)** `diagrams/ch02-letter.tex:5-16`, printed p. 32, caption `_02-i-analytic.qmd:5`.
Now: «حرف می‌چرخد، بزرگ می‌شود»؛ caption «می‌چرخاند و بزرگ می‌کند».
Problem: on the page the letter under $z^2$ is slightly SMALLER than the original. The true factor is
$\lvert2z\rvert=2.45$, but the three panels have different scales (0.62 units against 1.75 units over the same 64 mm), so
the drawn factor is $2.45\times0.62/1.75=0.87$. The picture denies its own caption.
Correction, best: one scale for all three panels (for example start and conjugate 26 mm wide, square 73 mm wide). If the
scale stays, say so in the caption:
«تابع $z^2$ حرف کوچک را در هر نقطه می‌چرخاند و بزرگ می‌کند؛ تابع $\bar z$ آن را آینه‌ای می‌کند و برای همین مشتق مختلط ندارد. مقیاس شکل میانی کوچک‌تر است: حرف در واقع حدود ۲٫۵ برابر بزرگ شده است.»

**W3 (WRONG, source)** `_02-z-closing.qmd:176`, table of data. Now: «3.4 | سند؛ گستره ۳٫۳ تا ۳٫۵ [@mriq_fatwater]».
Problem: I opened the page. It gives "approximately 3.5 ppm" as its main value (220 and 440 Hz) and the range 3.3 to 3.5.
It is a source for the range, not for 3.4. The value 3.4 ppm at 37 °C is in @hernando2014 (opened, PMC4209253: "3.4 ppm
(corresponding to a body temperature of 37°C)", about −0.01 ppm per °C). That key is already in `references/refs.bib`.
Corrected: «سند؛ ۳٫۴ برای ۳۷ درجه سلسیوس [@hernando2014]؛ گستره رایج ۳٫۳ تا ۳٫۵ [@mriq_fatwater]»

## MISLEADING

**M1 (MISLEADING, named cause)** `_02-d-turning.qmd:49`. Now: «با $T_2=80$ میلی‌ثانیه، طول پس از نیم میلی‌ثانیه هنوز ۰٫۹۹۴ مقدار آغازین است. به همین دلیل واپاشی در سه خوانش هادی دیده نمی‌شود.»
Problem: Hadi has a tube of WATER in a permanent magnet. The $T_2$ of water is not 80 ms but of the order of seconds, and
the free signal there decays by the inhomogeneous field, much faster than by $T_2$. With an effective decay time of 5 ms the
last reading would already be 10 % shorter. The three lengths are equal because the readings were invented without decay
(ledger A-040), not because of 80 ms. The same paragraph should also limit "real signal decays with $T_2$".
Corrected: «بخش حقیقی نما طول بردار را تعیین می‌کند و بخش موهومی نما فاز آن را. برای نمونه، با $T_2=80$ میلی‌ثانیه طول بردار پس از نیم میلی‌ثانیه هنوز ۰٫۹۹۴ مقدار آغازین است. در آزمایش واقعی، ناهمگنی میدان درون لوله سیگنال را تندتر کوچک می‌کند (@sec-ch12). در سه خوانش هادی هر دو اثر را کنار گذاشته‌ایم.»
In the data table (`_02-z-closing.qmd:175`) replace «بدون نوفه» by «بدون نوفه و بدون واپاشی».

**M2 (MISLEADING, missing limit)** `_02-g-image.qmd:27`. Now: «$S$ و $c$ حذف شدند، به شرط آنکه میان دو تصویر تغییر نکرده باشند … اختلاف بسامد هر نقطه».
Problem: this holds only if the pixel has ONE frequency. The lesson just before shows water and fat in one pixel; there the
phase of the sum also depends on the mixture. How I know: at 3 T, two pictures at 2 and 3 ms, field error exactly 0: a pixel
with water 1 and fat 0.5 reads −125 Hz, with water 0.5 and fat 1 it reads −309 Hz. A reader would shim on this.
Add after «ولی فاز آن را تغییر نمی‌دهد.»:
«این روش فرض می‌کند که همه سیگنال پیکسل یک بسامد دارد. اگر آب و چربی در یک پیکسل باشند، فاز جمع آن‌ها به نسبت دو ماده نیز بستگی دارد و نقشه خطا پیدا می‌کند. یک راه حل این است که فاصله دو تصویر را برابر یک دوره زنش آب و چربی بگیریم، که در ۳ تسلا ۲٫۳۰ میلی‌ثانیه است؛ در این فاصله اختلاف فاز دو ماده درست یک دور تغییر می‌کند.»
Then the allowed offset is only ±217 Hz, which fits the trade-off in the next paragraph.

**M3 (MISLEADING)** `_02-i-analytic.qmd:47-53`. Now: «میدانی را در نظر بگیرید که در راستای $z$ دستگاه تغییر نمی‌کند … پس هر میدان دوبعدی از این نوع را می‌توان به صورت جمع جمله‌های $(x+iy)^n$ نوشت … @sec-ch26 و @sec-ch29 این بسط را به کار می‌برند.»
Problems. (a) The formula is right: with my own line-current field, div and curl zero give exactly the two
Cauchy–Riemann equations for $B_x-iB_y$. But it contains only the two TRANSVERSE components. That fits the Halbach magnet,
whose main field is transverse to the tunnel. In a clinical magnet the main field is along the tunnel ($B_z$) and depends
on all three coordinates; this expansion does not describe it, nor its gradient coils (Ch 29 works with $B_z$).
(b) The coefficients are complex, and $n\ge0$ is enough only in a disc without sources. (c) $z$ is the axis of the machine
here and $x+iy$ everywhere else in the lesson.
Corrected: «سود آن در طراحی آهنربای هالباخ است، که میدان اصلی آن بر محور تونل عمود است. در این بند، $z$ محور تونل است، نه عدد مختلط. فرض کنید میدان در راستای تونل تغییر نمی‌کند و ناحیه‌ای را در نظر بگیرید که در آن جریان و ماده مغناطیسی نیست.»
and after the formula: «پس درون هر دایره بی‌منبع، چنین میدانی را می‌توان به صورت جمع جمله‌های $c_n(x+iy)^n$ با $n\ge0$ و ضریب‌های مختلط $c_n$ نوشت. جمله ثابت، میدان یکنواخت است. جمله درجه یک، گرادیان یکنواخت است و جمله‌های بالاتر، ناهمگنی‌هایی که باید حذف شوند (@sec-ch26). در آهنربای بالینی، میدان اصلی در راستای تونل است و به هر سه مختصه بستگی دارد. در آنجا جواب‌های سه‌بعدی معادله لاپلاس به کار می‌آید (@sec-ch29).»
Line 55 proves the rule of the mean in the plane only. Add: «همین نتیجه در سه بعد نیز برقرار است؛ آنجا میانگین روی سطح کره گرفته می‌شود.»

**M4 (MISLEADING)** `_02-h-phasor.qmd:60`. Now: «سیگنالی با پهنای بیش از حدود ۱۶ کیلوهرتز در لبه‌ها ضعیف‌تر دریافت می‌شود.»
Problem: it says that up to 16 kHz nothing happens. The bandwidth is where 29 % of the current is ALREADY lost. Exact
circuit: 0.97 at 2 kHz from resonance, 0.89 at 4 kHz, 0.71 at 8 kHz.
Corrected: «افت از همان نزدیکی تشدید آغاز می‌شود. لبه‌های سیگنالی با پهنای ۸ کیلوهرتز به ۸۹ درصد مقدار مرکز می‌رسند و لبه‌های سیگنالی با پهنای ۱۶ کیلوهرتز به ۷۱ درصد.»

**M5 (MISLEADING)** `_02-d-turning.qmd:19`. Now: «در کتاب‌هایی که $x$ یا $y$ یا جهت میدان را به شکل دیگری انتخاب کرده‌اند، علامت مثبت می‌بینید.»
Problem: turning the $x$ and $y$ axes about the field changes only the starting phase, never the sign. The sign changes when
the field points along $-z$ (equivalently, when the plane is seen from the other side) or when the author writes $M_x-iM_y$.
Corrected: «در کتاب‌هایی که میدان را در راستای $-z$ می‌گیرند یا به جای $M_x+iM_y$ ترکیب $M_x-iM_y$ را به کار می‌برند، علامت مثبت می‌بینید. چرخاندن محورهای $x$ و $y$ به دور میدان، علامت را عوض نمی‌کند.»

## UNCLEAR

**U1 (UNCLEAR)** `chapters/02-complex-numbers-rotating-frame.qmd:15`, first page. Now: «گیرنده سیگنال آب را با موجی به نام بسامد مرجع مقایسه می‌کند.» A wave is not a frequency, and this is the quantity of the opening question.
Corrected: «گیرنده سیگنال آب را با موجی که خودش می‌سازد مقایسه می‌کند. بسامد این موج را بسامد مرجع می‌نامند.»

**U2 (UNCLEAR)** `_02-j-residue.qmd:68` against the right plot of @fig-ch02-line. The text finds the area $\pi$; the axis of
the plot is in hertz, and there the area is 0.5 (0.100 s × 3.18 Hz × π/2). A reader who checks the picture finds another number.
Add after «به $T_2$ بستگی ندارد»: «این سطح بر حسب $\omega$ است. محور @fig-ch02-line بر حسب هرتز است و سطح زیر هر دو خط در آن $\pi/2\pi=0.5$ است.»

**U3 (UNCLEAR)** `_02-f-sum.qmd:25` and `_02-m-examples.qmd:22`. The dark pixel holds for a signal that turns freely after one
pulse. In a spin echo the water–fat phase difference is zero at the centre of the echo, and the pixel of example 1 would read 1.5.
Add at the end of the interpretation of example 1: «این حساب برای سیگنالی است که پس از یک پالس آزادانه می‌چرخد. در @sec-ch16 دنباله‌ای را می‌بینید که با پالس دوم، این اختلاف فاز را در لحظه خواندن صفر می‌کند.»

**U4 (UNCLEAR)** Exercise 14 and its answer, `_02-z-closing.qmd:78, 119`. Now: «$I$ دو حالت یکسان است.» With one common
averaging interval it is not: with 3 periods of the 210 Hz term, the 230 Hz term of the second case leaks and the two $I$ differ by up to
0.08; with 5 ms by 0.17. The student would think the program is wrong.
Corrected hint: «راهنما: جمله تند در حالت نخست ۲۱۰ و در حالت دوم ۲۳۰ هرتز است. در هر حالت، بازه میانگین‌گیری را درست سه دوره جمله تند همان حالت بگیرید.»
Corrected answer: «$I$ دو حالت، جز اختلافی کمتر از یک درصد که از طول متفاوت بازه‌هاست، یکسان است.» (The factors are 0.967 and 0.972.)

## WISH

**S1 (WISH)** `_02-h-phasor.qmd:50`. $Q$ has been the second channel for the whole chapter and becomes the quality factor without a warning.
Add: «این $Q$ با کانال $Q$ گیرنده ارتباطی ندارد؛ هر دو نماد رایج‌اند.»

**S2 (WISH)** `_02-b-product.qmd:91`. The lengths $a\lvert w\rvert$ and $b\lvert w\rvert$ are right only for positive $a$ and $b$, but the
check that follows uses $1-2i$. Add to step 2: «اگر $a$ یا $b$ منفی باشد، جمله متناظر در سوی مخالف رسم می‌شود و استدلال همان است.»

## Recalculated and right

- Opening: 250 Hz, above; 5.87 µT, 117 ppm, 0.098 °C; wrong direction gives 500 Hz.
- Table of candidates: −1750, 250, 2250 Hz turn +315, −45, −405° in 0.5 ms and +63, −9, −81° in 0.1 ms. Next candidate at
  10 kHz distance (3.9 °C) really gives all three readings.
- Steps: +62, +33, +8.0, +0.12 %. Fan: 0.90, 0.64.
- Beat: 434.3 Hz, 1.15 and 2.30 ms; fat turns counter-clockwise in the frame of water; example 1: 140.7°, 0.690.
- $\Delta k=4.26$ 1/m, 235 mm, 0.917 mm. Field map: jump at $x\approx+29$ mm, 1000 Hz downwards, as drawn; the phase falls
  everywhere from left to right, so every jump is from −180° to +180°, as the text says.
- Circuit, by an exact scan: 558.9 pF, $Q$ 133.8, bandwidth 15.92 kHz; the phase is negative below resonance, as drawn.
- Cauchy–Riemann, Stokes, residue $1/(2ia)$, area $\pi/a$; line 3.18 Hz; areas $\pi$ and $\pi T_2$.
- Imbalance: 0.01005 and 0.0201, that is −40.0 and −34.0 dB; key derivation 3 re-derived term by term.
- Key derivations 1, 2 and 4; the numerical answers of all exercises and self-tests.
- Figures frame, turning, plane, product, coil: senses and angles agree with the text.
- The rows of the plan's table «Corrected statements» that contain a calculation or a sign are right, including the opposite sense of the
  frame, the $\lvert S\rvert^2$ area, the factor $\sqrt3$ for $\lvert S\rvert$ and 89.7° for 11.7 µT in 500 µs.

## Knowledge kept

Nothing of the inventory that belongs to this chapter is missing. One item leaves it and must arrive elsewhere: the old
chapter derived that a quadrature transmit coil needs half the power for the same $B_1^+$ (factor $\sqrt2$ in $B_1^+$ at
equal power). The plan sends it to Ch 33 and 37; the coordinator should put it on their lists.

## Sources

Opened: NIST CODATA table (42.577 478 461 MHz/T, free proton: right); mriquestions page (see W3); abstract of O'Reilly and
Webb ($T_2$ 102 ± 6 ms for grey and for white matter at 50 mT: right, and it supports only brain); Hernando 2014. The
chapter has no «مرز دانش» box.

## Not checked

- The new text of Ch 4, 16, 26, 27, 29, 31, 36, 47 does not exist yet, so the forward references are promises only.
- The spectrum convention (W1) must be the same in the new Ch 4. The first draft of Ch 4 uses $e^{-i2\pi\nu t}$, as here.
- I looked at the pages with figures 2.6 to 2.11 in print, and at the others only in their source files.
