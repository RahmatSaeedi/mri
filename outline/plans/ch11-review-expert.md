# Chapter 11: review of the subject expert (NMR/MRI physics)

**Counts:** WRONG 2, MISLEADING 4, UNCLEAR 5, WISH 5. No printed number is wrong. No sign or sense of rotation is wrong,
in the text or in the figures.

## Findings

**W1 (WRONG)** `_11-h-signal.qmd:52`, p. 30, box «مرز دانش». Now: «با سیم‌پیچ‌های حجمی تقریباً یکسان، از ۳ تا ۱۱٫۷ تسلا اندازه گرفتند. … نه به نمای یک».
Problem: the coil at 3 T was a different one, and that is the lowest point of the fit. The box also omits that the result was
corrected for flip angle, and that theory for the centre of this sphere predicts 2.13. Without the theory value the reader
thinks that the measurement contradicts theory; it contradicts only the long-wavelength approximation.
How I know: abstract of Le Ster et al. (Europe PMC record): same birdcage design "except at 3 T"; $1.94\pm0.16$ against 2.13.
Corrected, ready to paste (replaces the first three sentences of the box):
«در سال ۲۰۲۲ گروهی نسبت سیگنال به نوفه را در **مرکز** یک کره آب‌نمک از ۳ تا ۱۱٫۷ تسلا اندازه گرفتند. سیم‌پیچ‌های حجمی، جز در ۳ تسلا، یک طرح داشتند و اثر نایکنواختی زاویه چرخش اصلاح شد. نسبت با $B_0$ به نمای $1.94\pm0.16$ بزرگ می‌شد. نظریه کامل، که طول موج کوتاه در کره را به حساب می‌آورد، برای همین نقطه نمای ۲٫۱۳ را پیش‌بینی می‌کند [@lester2022snr]. پس نمای یک، که با فرض طول موج بلند به دست آمد، برای مرکز این کره درست نیست. این نتیجه را نباید به هر نقطه از بدن و هر سیم‌پیچی تعمیم داد.»

**W2 (WRONG)** `_11-c-polarization.qmd:105`, p. 17. Now: «در روش‌های **بیش‌قطبش** … نمونه را در دمای بسیار پایین و به کمک الکترون‌ها قطبیده می‌کنند و سپس به سرعت حل و گرم می‌کنند.»
Problem: this describes ONE method (dissolution DNP) as the definition of all. Xenon-129, which the first draft named, is
polarized with laser light, without freezing or dissolving. The plan's own row "cold is used only while they are polarized" has the same fault.
How I know: standard knowledge (spin-exchange optical pumping); the cited paper describes only its own method.
Corrected, ready to paste: «روش‌های **بیش‌قطبش** ([hyperpolarization]{.ltr}) قطبشی بسیار بزرگ‌تر از مقدار تعادلی می‌سازند. گاز ${}^{129}\mathrm{Xe}$ را با نور لیزر و به کمک اتم‌های یک فلز قلیایی قطبیده می‌کنند. در روشی دیگر، نمونه را در دمای بسیار پایین به کمک الکترون‌ها قطبیده و سپس به سرعت حل و گرم می‌کنند. در آزمایشی که این روش دوم را معرفی کرد، …»

**M1 (MISLEADING)** `_11-c-polarization.qmd:12, 109`, pp. 14 and 17. Now: «نتیجه این است که گشتاورها در **همه** راستاها پراکنده‌اند» and, in the key idea, «گشتاورهای هسته‌ای در همه راستاها پراکنده‌اند».
Problem: the text states the uniform picture as a fact and calls the other picture misleading. The box at line 100 then says,
correctly, that no measurement can separate the two. A careful reader sees a contradiction.
How I know: the two density matrices are equal (I checked $\int f\,\mathbf n\,d\Omega=P\hat{\mathbf z}$). Williamson, full text: "there is
no single 'correct' vector representation"; the uniform model is preferred as more helpful, not as the only true one.
Corrected, line 12: «پس بهترین تصویر این است که گشتاورها را در **همه** راستاها پراکنده بدانیم.»
Corrected, line 109: «در تعادل گرمایی می‌توان گشتاورهای هسته‌ای را پراکنده در همه راستاها، با اندکی برتری در راستای میدان، دانست؛ مغناطش، جمع برداری آن‌ها در یکای حجم است و …»
Exercise 2 and the warning box are right as they stand.

**M2 (MISLEADING)** `_11-g-offres.qmd:3, 71`, pp. 25 and 27. Now: «فرض کنید روز آزمایش سرد باشد و میدان ۰٫۱ درصد بزرگ‌تر … شود.»
Problem: the reader imagines a very cold day. With the book's own −1200 ppm/°C (`story.md`), 0.1 % is only 0.8 °C, and the
tolerance of 711 Hz (334 ppm) is only 0.3 °C. So "measure the frequency before each experiment" is not enough if the
temperature drifts during the experiment. The decision is right but incomplete.
How I know: 1000/1200 = 0.83 °C; 334/1200 = 0.28 °C.
Corrected, line 3: «فرض کنید آهنربا در روز آزمایش فقط حدود ۰٫۸ درجه سردتر باشد. میدان آهنربای نئودیمیم با هر درجه سرد شدن حدود ۰٫۱۲ درصد بزرگ می‌شود، پس میدان ۰٫۱ درصد بزرگ‌تر از مقدار روی برگه است.»
Add after the decision in line 71: «این خطای مجاز برابر با تغییر دمای آهنربا به اندازه حدود ۰٫۳ درجه است. پس اگر دما در طول آزمایش تغییر کند، اندازه‌گیری بسامد را باید تکرار کرد.»

**M3 (MISLEADING)** `_11-g-offres.qmd:73`, p. 28. Now: «پالس بلند و ضعیف فقط یک برش نازک از بدن را برمی‌گزیند.»
Problem: a pulse alone selects a range of frequencies, not a slice. The gradient that makes frequency depend on position is missing.
Corrected: «پالس بلند و ضعیف فقط گستره باریکی از بسامد را می‌چرخاند؛ اگر گرادیان، بسامد را به مکان وابسته کرده باشد، این گستره یک برش نازک از بدن است.»

**M4 (MISLEADING)** `_11-d-resonance.qmd`, section «تصویر کوانتومی», p. 19. Now: «پس موجی با بسامد $\omega_0$ درست همان انرژی را دارد که پروتون … لازم دارد.»
Problem: the energy of a wave depends on its amplitude. The QUANTUM of the wave has the energy $\hbar\omega_0$.
Corrected: «پس هر کوانتوم موجی با بسامد $\omega_0$ درست همان انرژی را دارد که پروتون برای رفتن از یک تراز به تراز دیگر لازم دارد.»

**U1 (UNCLEAR)** `_11-h-signal.qmd:57, 61, 71`, pp. 30 and 31. Two things:
(a) the text multiplies by cosine and sine, the figure by $2\cos$ and $2\sin$. With the text's version the result is half of the printed $s_I,s_Q$, because the product of two cosines is HALF the sum;
(b) the coil gives the derivative of the flux, so $s_I,s_Q$ are the components of $M_{xy}$ only up to a scale and a constant phase.
Corrected, line 57: «سیگنال را یک بار در دو برابر کسینوس و یک بار در دو برابر سینوس **بسامد مرجع** … ضرب می‌کند».
Corrected, line 61: «حاصل‌ضرب یک کسینوس در دو برابر کسینوس دیگر، جمع یک کسینوس با بسامد … است.»
Corrected, line 71: «پس $s_I$ و $s_Q$، جز یک ضریب و یک فاز ثابت، دو مؤلفه مغناطش عرضی را در چارچوبی نشان می‌دهند که با بسامد مرجع می‌چرخد.»

**U2 (UNCLEAR)** `_11-d-resonance.qmd`, section «اگر هم‌گام نباشند», p. 18. Now: «وقتی میدان بیش از نیم دور عقب بماند».
Problem: in this case the angle already falls after a lag of 0.46 turn (218 µs), as the figure shows. Half a turn is the limit for a very weak $B_1$.
Corrected: «وقتی عقب‌ماندگی به حدود نیم دور برسد، چرخش‌های تازه، بخشی از چرخش‌های پیشین را جبران می‌کنند.»

**U3 (UNCLEAR)** `_11-j-adiabatic.qmd:43`, p. 35. Now: «وارونگی از دست می‌رود، چنان‌که سمت چپ شکل نشان می‌دهد.»
Problem: at the left edge of the figure $M_z=-0.71M_0$. Inversion is incomplete, not lost, and it is still far better than the hard pulse there (0).
Corrected: «و وارونگی رفته‌رفته ناقص می‌شود؛ در سمت چپ شکل، با نصف $B_1$ طراحی، $M_z$ فقط به $-0.71M_0$ می‌رسد.»

**U4 (UNCLEAR)** `diagrams/ch11-effective.tex`, p. 26. Both arrows $B_{\text{eff}}$ have the same length, but the fields are $1.12\,B_1$ and
$2.69\,B_1$. The circles also carry no sense of rotation. The directions and the circles themselves are right.
Add to the caption: «پیکان $B_{\text{eff}}$ فقط راستای میدان مؤثر را نشان می‌دهد، نه اندازه آن را.» An arrowhead on each circle: from the tip of $z'$ towards $+y'$ (to the right).

**U5 (UNCLEAR)** `_11-z-closing.qmd:101`, answer 4, p. 40. Now: «یونیزه کردن یک مولکول چند الکترون‌ولت انرژی می‌خواهد.» For water it is 12.6 eV.
Corrected: «یونیزه کردن یک مولکول آب حدود ۱۲٫۶ الکترون‌ولت انرژی می‌خواهد، یعنی ده‌ها میلیون برابر این کوانتوم.»

**Wishes**
1. `_11-c-polarization.qmd`: the plan's inventory promises the count for the ball ("c, reading corrected"), but the text does not have it.
   After the table: «گوی مریم $2.8\times10^{23}$ پروتون دارد. مغناطش آن برابر است با مغناطش $4.9\times10^{16}$ پروتون کاملاً هم‌راستا؛ این فقط یک هم‌ارزی است، نه شمار پروتون‌های ویژه.»
2. `_11-a-moment.qmd:27`: the plan's inventory also promises the magnitude of the angular momentum; it is missing. It explains why no moment is ever fully aligned.
   «اندازه خود تکانه زاویه‌ای $\hbar\sqrt{I(I+1)}$ است، یعنی $0.87\hbar$ برای پروتون، که از بزرگ‌ترین مؤلفه آن بیشتر است.»
3. `@tbl-ch11-nuclei`: give 0.0665 for ³¹P. The source prints $6.65\times10^{-2}$; from the table's own frequency column one gets 0.0663, which a reader rounds to 0.066, not 0.067.
4. `diagrams/ch11-frames.tex`, left: an arrowhead for the sense of rotation (seen from above clockwise: from $+y$ to $+x$). It is the one figure of the laboratory motion of $\mathbf M$ and shows no sense.
5. `@tbl-ch11-summary`, effective field: the condition $B_1\ll B_0$ is needed only for a linear field; for a rotating field the formula is exact. «برای میدان خطی: $B_1\ll B_0$»

## What was checked and holds

- **Numbers**, own script `_render/review-ch11-expert/check.py` (matrix exponentials, laboratory frame included; a separate spinor
  calculation for the sweep): all values in the text, tables 11.1 to 11.4, examples, self-tests, exercises and answers. Examples: $M_0$, 0.578 µV, 0.348 µV,
  1.96 mV and 3386 times; $M_{xy}=0.603$; 711 Hz; best $M_{xy}$ 0.690 and 0.471; sweep between −0.885 (at 1.24) and −1.00
  within ±30 %; −0.590 in 1 ms. The Bloch–Siegert values (0.085 and 4.26 Hz) I checked with the formula $\omega_1^2/4\omega_0$ and its sign, not by a simulation.
- **Signs**: clockwise from $+z$; $+y'$ for $B_1$ along $x'$; $\boldsymbol\Omega=-\omega\hat{\mathbf z}$; $\Delta\omega=\omega_0-\omega$; sweep from $+z'$ to $-z'$ with rising frequency;
  receiver $e^{-i\Delta\omega t}$; commutators in derivation 4. Figures 11.3, 11.6, 11.8 and 11.10 agree with them, also the phase of the voltage against the flux.
- **The plan's table «corrected»**: each new statement holds, except the wording on hyperpolarization (W2) and the missing 3 T exception (W1).
- **Scope**: nothing against `decisions.md`; the shared values of `story.md` are used.

## Sources

| Source | Supports the sentence? |
|---|---|
| nist_codata2022 | yes, opened; all quoted constants agree |
| harris2001nmr | yes, full text opened (copy at a university); abundances, ratios, receptivities, definition, tritium 1.0666 |
| williamson2019spins | yes for the pulse and the slight excess; no for «واقعاً» as the only true picture (M1). The equality of density matrices is our own calculation |
| ardenkjaer2003dnp | yes, abstract: 37 % for ¹³C, dissolution (W2 is about the sentence before it) |
| lester2022snr | exponent yes; "nearly identical coils" no (W1). Abstract only |
| boulant2024iseult | parallel transmission: yes, abstract. "20 volunteers": seen only in search excerpts of the paper |
| lindley2006nmr | yes: nearly a litre of paraffin, two cubic centimetres of water, second coil perpendicular, January 1946 |
| mriq_fatwater | yes: 3.3 to 3.5 ppm, several peaks. The page itself computes with 3.5; 3.4 is the book's choice |

## Not checked

- nist_webbook_water: not opened. The densities agree with the values I know.
- Full texts of Le Ster, Boulant and Ardenkjær-Larsen (the sites refused or did not answer).
- Optical pumping of xenon (W2) and the 12.6 eV of water (U5) are from my own knowledge; a source should be added if they are printed.
- The laser sentence in W2 and the −0.12 %/°C in M2 need a reference or a pointer to the chapter that owns them (Ch 17, Ch 26).
- The chapter's program was read, not run. Pages 1 to 6 and 44 to 46 were not looked at as images.
