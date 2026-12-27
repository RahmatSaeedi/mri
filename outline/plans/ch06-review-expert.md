# Chapter 6: review of the subject expert (2026-12-24)

**Counts:** WRONG 6, MISLEADING 5, UNCLEAR 7, WISH 5.
Own programs: `_render/review-ch06-expert/check1.py` to `check4.py` (check2 takes 27 s, the others seconds). Nothing is imported from the companion.
`check4.py` re-types the picture generator of `noise.py` in order to test it.

In short: the formulas and nearly all numbers are right. The faults lie in what some numbers are said to mean, and in what the data section says about the pictures.

## WRONG

**W1 (WRONG)** `companion/ch06/noise.py`, `scene()`; `chapters/06/_06-i-bound.qmd:75` («شانزده تصویر تازه گرفته شده است»); `_06-j-decision.qmd:3, 64`.
Problem: the text says the 16 images are new. In the program the first image is number 1 of the 16 (`first = abs(x[0,:,0])`, then `x.mean(axis=0)` over all 16). The data are used twice, and the picture was selected on that first image.
How I know: read in the code and re-typed. The red pixel is 3.02 in the mean of all 16, but 1.63 in the mean of the other 15; the green pixel is 18.58 against 18.70. The decision does not change, but the statement is false.
Correction: change the program, not the text. Draw 17 images at the first echo, use number 1 only for the first picture, average the other 16, search the seed again, and update 18.6, 5.7, 3.7, 93, 6.7, 17 pixels and figure 6.14.
If the program must stay, the text has to say, in `_06-i-bound.qmd:75`: «پانزده تصویر دیگر گرفته شده است؛ با تصویر نخست، شانزده تصویر داریم.» This is the weaker solution, because the first image was taken before the second coil and the alternating phase existed.

**W2 (WRONG)** `_06-z-closing.qmd:232`. Now: «آغازگر مولد تصادفی، نخستین عددی است که در آن روشن‌ترین پیکسل تصویر نخست حدود ۳۲ باشد و پیکسل آب در میان نوفه پنهان بماند.»
Problem: seed 871 is not the first with these two properties. `good()` also asks that the SECOND measurement comes out well: water pixel 18.5 to 21.5, all others below 7, second echo 5.5 to 8, old bright pixel below 4. The reader is told only of the harmless half of the selection.
How I know: 38 smaller seeds meet the two stated conditions (reading "hidden" as 14 to 23, as the program does); the first is 4. For a real 4 microlitre crack the three main hidden conditions have probabilities 0.55, 0.81 and 0.48, together about 0.21.
Corrected, ready to paste: «آغازگر مولد تصادفی را برای داستان انتخاب کرده‌ایم. شرط‌ها هم درباره تصویر نخست بود (روشن‌ترین پیکسل حدود ۳۲، و پیکسل آب پنهان در نوفه) و هم درباره اندازه‌گیری دوم (سیگنال آب نزدیک ۲۰، بقیه پیکسل‌ها کمتر از ۷ و اکوی دوم نزدیک مقدار مورد انتظار). برای ترکی با ۴ میکرولیتر آب، اندازه‌گیری دوم تقریباً در یک‌پنجم موارد چنین به مقدار مورد انتظار نزدیک است.»
Also correct ledger A-129.

**W3 (WRONG)** `_06-m-examples.qmd:47`. Now: «تصحیح ساده، در پیکسل‌هایی که زیر رادیکال منفی می‌شود مقدار صفر می‌گذارد و خطا را وارونه می‌کند.»
Problem: the named cause is not the cause. Putting zero for a negative number RAISES the value.
How I know: 20 000 own fits (uncertainty 0.04 ms). With zeros 57.7. Without zeros (signed root) 55.5, so worse. The mean of the corrected values is below the truth in every echo, most in echoes 7 to 10 (−1.3 to −1.8 units), and only −0.07 in the last echo, where 57 % are zeros. The cause is the root: the mean of a root is smaller than the root of the mean. $M^2-2\sigma^2$ is unbiased for $A^2$; its root is not unbiased for $A$.
Corrected, ready to paste: «تصحیح ساده خطا را وارونه می‌کند. $M^2-2\sigma^2$ به طور میانگین $A^2$ است، ولی میانگین ریشه دوم یک کمیت پراکنده از ریشه دوم میانگین آن کمتر است. پس سیگنال تصحیح‌شده در اکوهای میانی و دیر، به طور میانگین از مقدار درست کمتر می‌شود و واپاشی تندتر به نظر می‌رسد.»

**W4 (WRONG)** `_06-b-gauss.qmd:62`. Now: «حدود یک‌پنجم مقدار گاوسی است (شبیه‌سازی با یک میلیون تکرار)».
How I know: exact, $2(2^{12}-12)/12!=1.705\times10^{-5}$ against $6.33\times10^{-5}$: ratio 0.27. The simulation had about 14 events, so 0.22 ± 0.06.
Corrected: «ولی احتمال آنکه بیش از $4\sigma$ شود فقط حدود یک‌چهارم مقدار گاوسی است (حساب دقیق: $1.7\times10^{-5}$ در برابر $6.3\times10^{-5}$).»

**W5 (WRONG, last digit)** `_06-z-closing.qmd:131`. Now: «به دست می‌آید: ۳۱٫۶». The equation gives $10\sqrt{-2\ln(1-0.5^{0.01})}=31.54$. Corrected: «به دست می‌آید: ۳۱٫۵».

**W6 (WRONG, last digit)** `_06-z-closing.qmd:126`. Now: «آستانه را فقط ۲۳ درصد بالا می‌برد». The ratio is $\sqrt{\ln10^6/\ln10^4}=\sqrt{1.5}=1.2247$. Corrected: «آستانه را فقط ۲۲ درصد بالا می‌برد ($\sqrt{1.5}=1.22$)».

## MISLEADING

**M1 (MISLEADING)** `_06-j-decision.qmd:20`, `:60`; `_06-z-closing.qmd:5`. Now: «تصویر نخست احتمال را از ۵ درصد به ۵٫۹ درصد رساند.»
Problem: the chapter breaks its own rule. 5.9 % is right for the test "some pixel is 32 or more" if 32 was fixed beforehand. Here 32 is the value that was seen, and line 60 says that such probabilities "are no longer right".
How I know: likelihood ratio for "the largest of 100 pixels IS 32": 0.97, so 5 % becomes 4.9 %. With all 100 printed values (water in any one pixel, equally likely, unknown phase): ratio 0.78, so 3.9 %. Own simulation of 40 000 blocks: water in 5.8 ± 0.2 % when the maximum is ≥ 32, and in 4.6 ± 0.2 % when it is between 31 and 33. So the image did not raise the probability at all. This strengthens the lesson.
Corrected for line 20: «پس اگر آزمون «پیکسلی با مقدار ۳۲ یا بیشتر» را از پیش تعیین کرده بودیم، نتیجه مثبت آن احتمال را فقط از ۵ به ۵٫۹ درصد می‌رساند. ولی عدد ۳۲ را پس از دیدن تصویر برداشتیم. اگر خود این مقدار را بسنجیم، یعنی چگالی احتمال آنکه روشن‌ترین پیکسل درست ۳۲ باشد، نسبت قطعه آب‌دار به خشک ۰٫۹۷ است و احتمال ۴٫۹ درصد می‌شود. تصویر نخست تقریباً هیچ خبری از آب نداد. زهره حق داشت که قطعه را همان روز نبرید.»
Corrected for closing line 5: «آن پیکسل نوفه بود و احتمال وجود آب را تقریباً در همان ۵ درصد نگه داشت.»

**M2 (MISLEADING)** `_06-i-bound.qmd:61` («تصمیم مریم»). Now: «مریم اکوی دوم را ۱۱۰ میلی‌ثانیه پس از اکوی نخست می‌گذارد … خطای ۲۹ درصد برای جدا کردن ۲۰ از ۱۰۰ میلی‌ثانیه کافی است.»
Problem: the best spacing for MEASURING $T_2$ is used for another question, water or resin. For that question it is a poor choice.
How I know: the two signals differ most at $\Delta t=\ln5/(1/20-1/100)=40$ ms: 13.4 against 2.7, or 5.3 σ; at 110 ms 6.7 against 0.1, or 3.3 σ. With known amplitude the likelihood ratio points the wrong way in 0.4 % of cases at 40 ms, and in 10 % (water) and 8 % (resin) at 110 ms (400 000 trials each, uncertainty 0.05 points). With unknown amplitude: about 0.3 and 1.1 % against 4.8 and 5.7 %. The ratio of only 6.7 in lesson j is the price of this choice.
Corrected, numbers of the story unchanged: «مریم اکوی دوم را ۱۱۰ میلی‌ثانیه پس از اکوی نخست می‌گذارد، یعنی در ۱۲۰ میلی‌ثانیه، چون می‌خواهد $T_2$ مایع را هم بداند. اگر فقط می‌پرسید «آب یا رزین؟»، طرح دیگری بهتر بود: دو سیگنال در فاصله ۴۰ میلی‌ثانیه بیشترین اختلاف را دارند، ۱۳٫۴ در برابر ۲٫۷ واحد، یعنی بیش از پنج انحراف معیار. در ۱۱۰ میلی‌ثانیه این اختلاف ۳٫۳ انحراف معیار است. بهترین طرح آزمایش به پرسش آن بستگی دارد.»
This also makes a good exercise. If the program is changed for W1 anyway, 40 ms could be used, but then figure 6.12 no longer serves the story.

**M3 (MISLEADING)** `_06-j-decision.qmd:68` and `:76`. Now: «طبق @tbl-ch06-tests، احتمال نادرست بودن چنین اعلامی کمتر از ۱ درصد است.» … «روی هم، احتمال وجود آب حدود ۹۸ درصد است.»
Problem: 99.3 % is the mean over ALL alarms above 10. This alarm is 18.6. And 0.993 × 0.985 mixes two calculations: the false-alarm group is not tested against the second echo.
How I know: likelihood ratio of "largest pixel 18.6" about $2\times10^{15}$, so noise is excluded within the model. One calculation with three cases (water 5 %, resin 0.5 %, dry 94.5 %) gives 98.4 % for the class "above 10" and 98.5 % for 18.6. The final «حدود ۹۸ درصد» stands; almost all remaining doubt is resin, not noise.
Corrected for line 68: «طبق @tbl-ch06-tests، از همه اعلام‌های بالاتر از ۱۰ کمتر از ۱ درصد نادرست است. مقدار ۱۸٫۶ از آستانه هم بسیار دورتر است؛ اگر مدل نوفه درست باشد، نوفه به تنهایی عملاً چنین مقداری نمی‌سازد.»
Corrected for line 76, last sentence: «تردید باقی‌مانده تقریباً همه از رزین است، نه از نوفه. احتمال وجود آب را، با احتیاط، حدود **۹۸ درصد** می‌گوییم. این عدد به نسبت ۱۰ به ۱ وابسته است: با نسبت ۳ به ۱، حدود ۹۵ درصد می‌شد.»

**M4 (MISLEADING)** `_06-g-channels.qmd:36, 68`. Now: «(برای داده مختلط، $T$ را با $H$ جایگزین کنید.)»
Problem: with $\mathbf C=\mathrm E[\mathbf n\mathbf n^H]$, which line 36 describes and which scanners store, $1/(\mathbf s^H\mathbf C^{-1}\mathbf s)$ is the variance of BOTH components, $2\sigma^2$. The chapter's σ is that of one. A reader of Ch 18 or 34 gets an SNR too small by $\sqrt2$.
How I know: simulated $\mathbf C=\begin{pmatrix}200&120\\120&200\end{pmatrix}$ gives 128, not 64.
Corrected for line 68: «(برای داده مختلط، $T$ را با $H$ جایگزین کنید. ضریب‌ها تغییر نمی‌کنند. ولی اگر $\mathbf C$ را از $\mathrm E[n_jn_k^{*}]$ حساب کنید، واریانس هر دو بخش را با هم دارد؛ آنگاه $1/(\mathbf s^H\mathbf C^{-1}\mathbf s)$ برابر $2\sigma^2$ است و برای $\sigma$ یک بخش باید آن را نصف کنید.)»

**M5 (MISLEADING)** `_06-f-snr.qmd:41`. Now: «در اندازه‌گیری با فانتوم، روش تفاضل به طور میانگین ۲٫۷ درصد … و روش‌های زمینه خالی ۳۴ تا ۳۸ درصد».
Problem: the source averages over one and eight channels, with and without parallel imaging, and five filters. The standard deviations are 1.6, 25.9 and 38.1 %. Without this the reader takes 34 % for a simple image, where table 6.6 rightly gives 1.00.
Corrected: «در اندازه‌گیری با فانتوم، با یک و هشت کانال، با و بدون تصویربرداری موازی و با پنج فیلتر بازسازی، روش تفاضل به طور میانگین ۲٫۷ درصد با روش تکرار بسیار فرق داشت. اختلاف روش‌های زمینه خالی به طور میانگین ۳۴ تا ۳۸ درصد بود و از حالتی به حالت دیگر بسیار تغییر می‌کرد [@dietrich2007snr].»

## UNCLEAR

**U1 (UNCLEAR)** `_06-h-likelihood.qmd:51-54`, table 6.7. The column of the mean magnitude (12.6, 15.4, 22.7, 31.6) is simulated, although it is known exactly from Rice: 12.5, 15.5, 22.7, 31.7. Table 6.5 prints 12.5 and 22.7. Use the exact values and say: «ستون دوم از رابطه توزیع رایس و ستون سوم از ۴۰۰۰ شبیه‌سازی است؛ عدم قطعیت ستون سوم حدود ۰٫۱ است.»

**U2 (UNCLEAR)** `_06-d-thermal.qmd:60`. Now: «گیرنده در هر ثانیه تقریباً $B$ خوانش مستقل می‌دهد.» A real voltage of one-sided bandwidth $B$ gives $2B$ real samples per second, or $B$ complex ones. The table is right for complex samples. Corrected: «گیرنده در هر ثانیه تقریباً $B$ خوانش **مختلط** مستقل می‌دهد؛ نوفه هر بخش آن همان $v_n$ است.»

**U3 (UNCLEAR)** `_06-d-thermal.qmd:24`. Now: «نوفه در هر هرتز، چه نزدیک ۲ مگاهرتز و چه نزدیک ۱۰۰ مگاهرتز، یکسان است.» True only for the same $R$; the resistance of a coil grows with frequency (Ch 32). Corrected: «برای **مقاومت یکسان**، نوفه در هر هرتز، چه نزدیک ۲ مگاهرتز و چه نزدیک ۱۰۰ مگاهرتز، یکسان است. مقاومت خود سیم‌پیچ با بسامد تغییر می‌کند (@sec-ch32).»

**U4 (UNCLEAR)** `_06-z-closing.qmd:146`, central limit theorem, step 4. Uniqueness alone does not finish the proof. One also needs: if these functions converge near zero, the distributions converge. Corrected: «همین تابع برای توزیع گاوسی با واریانس ۱ نیز $e^{u^2/2}$ است. دو قضیه را بدون اثبات می‌پذیریم: این تابع نزدیک صفر توزیع را یکتا تعیین می‌کند، و اگر دنباله‌ای از این تابع‌ها به چنین تابعی نزدیک شود، توزیع‌ها نیز به توزیع آن نزدیک می‌شوند. اثبات کلی‌تری وجود دارد که فقط به متناهی بودن واریانس نیاز دارد.»

**U5 (UNCLEAR)** `_06-e-magnitude.qmd:11`. The independence of PIXELS carries the 45 % and all of lesson j, but it is never given a reason; the sentence shows only that a pixel is Gaussian. Add: «اگر نوفه همه داده‌ها مستقل و هم‌اندازه باشد و داده را در پنجره‌ای ضرب نکنیم، نوفه پیکسل‌ها نیز مستقل و هم‌اندازه است (@sec-ch04-k-functional).»

**U6 (UNCLEAR)** `_06-f-snr.qmd:28, 39`, table 6.6. The true SNR is not stated (20, and 13.3 in the last row), and the 1.03 depends on it: with SNR 100 I get 1.00. Add to line 28: «سیگنال در هر چهار تصویر ۲۰ واحد و نوفه زمینه ۱ واحد است.» After line 39: «عدد ۱٫۰۳ در هشت کانال از اریبی خود سیگنال است و در نسبت سیگنال به نوفه ۱۰۰ از میان می‌رود.»

**U7 (UNCLEAR)** `_06-j-decision.qmd:46`. The 50 blocks hold "at least" 4 microlitres, but the sensitivity is that of exactly 4. Add: «این حساسیت برای کوچک‌ترین ترک مهم است؛ ترک بزرگ‌تر آسان‌تر یافت می‌شود.»

## WISH

**H1** `_06-d-thermal.qmd:9`. Nyquist is named without a reference. Accessible source, opened and read: <https://122.physics.ucdavis.edu/sites/default/files/files/Jonhnson%20Noise/Nyquist-1928.pdf>. H. Nyquist, "Thermal Agitation of Electric Charge in Conductors", Physical Review 32, 110-113 (July 1928); DOI 10.1103/PhysRev.32.110 (DOI from memory). It has the same steps as derivation 2: line of impedance R, short circuits at both ends, modes at $v/2l$, energy $kT$ per mode, transit time $l/v$, $4RkT$ per hertz for positive frequencies.

**H2** `_06-g-channels.qmd`, after eq. 6.15. Ch 17, 18 and 46 cite this chapter for the covariance of a fit with several unknowns, which is not here. One sentence serves all three: «اگر چند کمیت نامعلوم باشد و $\mathbf x=\mathbf A\boldsymbol\theta+\mathbf n$، همان کار $\hat{\boldsymbol\theta}=(\mathbf A^H\mathbf C^{-1}\mathbf A)^{-1}\mathbf A^H\mathbf C^{-1}\mathbf x$ را می‌دهد و ماتریس کوواریانس آن $(\mathbf A^H\mathbf C^{-1}\mathbf A)^{-1}$ است.»

**H3** `_06-m-examples.qmd:8`. The sensitivity of 95.7 % is 22 of 23 women, 95 % interval 79.0 to 99.2 %. In a chapter on uncertainty this belongs in the text: «این حساسیت از ۲۳ بیمار به دست آمده است؛ بازه اطمینان ۹۵ درصدی آن از ۷۹ تا ۹۹ درصد است.»

**H4** `_06-z-closing.qmd:245`. Give the number for a crack shared by two pixels (10 + 10 units, threshold 10): «حساسیت آزمون از تقریباً ۱۰۰ به ۷۹ درصد می‌رسد.» ($1-0.46^2$.)

**H5 Length: 46 pages against 26 planned.** What could go or move, in this order (page counts are estimates from the print):
1. Lesson k (about 1.5 pages): move to Ch 44. Keep the three-line variance and correlation calculation as an exercise, because Ch 4 points here for it.
2. Lesson l (about 2 pages): reduce to one page. Keep eq. 6.21, the 26/12 example, the rare case, and the link to β; Ch 46 needs these. Drop the figure.
3. Derivation 4 (error of a standard deviation) and exercises 3, 9, 12: drop, or move 9 to Ch 34 (about 1 page with answers).
4. Table 6.11 of distributions: keep only the rows not already in the lessons (half a page).
5. The code listing and the example 6.3, which repeats the 1×1×3 calculation of lesson f (about 1 page).
6. In lesson d, the box on noise figure could go to Ch 34, with exercise 6 (about 1 page), if Ch 34 then owns −174 dBm/Hz and Friis.

Together about 6 to 7 pages. Lessons a, c, e, g, h, i, j are needed as they are.

## Checked and right

- **Probabilities.** 0.0060 per pixel, 45.1 % (own simulation 45.4 ± 0.3), 53.5 %, 26.8 and 428 blocks, 5.88 %. All five rows of table 6.8. Predictive values 98.2 and 99.7 % for priors of 2 and 10 %. 54 % and 0.9 % for 2 and 1 microlitre. 17 brighter pixels, counted in the printed data. The search over 100 pixels is in both sensitivity and specificity. The prior stays 5 %, not 5.9 %, for the second test: consistent. The range 2 to 10 % for "10 of 200" is reasonable.
- **Water or resin.** Ratio 6.68 (printed 6.7); with 18.6 instead of 20 as amplitude 7.6, so 6.7 is cautious. $T_2$ = 93 ms. 98.5 %. The second echo has its own noise, so multiplying the ratios is allowed. The prior of 10 to 1 fits 0 against 10 of 200 cases.
- **Threshold beforehand.** The claim is right for the frequencies in the table; M1 is about applying it.
- **Averaging.** Eq. 6.7, 2.09 at N = 256, 1.22 for the difference, $\sqrt{96/N}$ with alternating sign (simulated 2.46 at 16; expected 2.45).
- **Thermal noise.** One-sided bandwidth and r.m.s. right; 12.72 nV; 120.5, 20.4, 161.8 nV²; 40, 7, 53 %; 3 and 22 %. F = 1.126 at 293 K and 1.128 at 290 K, both 0.5 dB, so "negligible" is right. −174 dBm/Hz. $hf/kT=2.1\times10^{-5}$. The 40 % from outside agrees with the covariance of 60 in lesson g.
- **Bandwidth and time.** Table 6.3 right; agrees with Ch 13, lesson i.
- **Rayleigh and Rice.** Table 6.4 by direct integration; second moment; $\sigma^2/2A$; table 6.5; derivation 3.
- **SNR methods.** Table 6.6 repeated with 1000 trials per row, all within 0.01. Eight channels: 3.938 and 0.701.
- **Volume and time law**, examples 6.1 and 6.3.
- **Whitening.** Cholesky factor, 0.6, 8, 56 %, exercise 10. Combination formula right for real data.
- **Likelihood.** 12.2, 11.1, half at A = 0; ML column (3.9, 8.8, 19.6, 30.0, each ± 0.07); r.m.s. errors 6.7 and 6.8 against 6.9 printed.
- **Cramer-Rao.** 1.109, 2.878, 0.29, 0.48, 58; 75 to 135 ms; 5.7 % failures at ratio 5; derivations 6 and 7. The limits stated (unbiased only, not guaranteed) are right.
- **$T_2$ fit.** 65.1, 57.7, 62.0, 60.3 ms and all spreads.
- **Hann window.** 0.375, 0.67, 0.17, 0.319, 0.204. Weights agree with Ch 4 and with the statement on neighbours there.
- **MAP.** 14.8, 4.5, 17.6, 22.5; $\beta^2=(\sigma/\tau)^2$ agrees with the definition in Ch 3.
- **Nyquist derivation** agrees with the original paper. The other exercise answers are right.
- **Old text.** What the plan calls wrong is wrong: transit time 2L/v, the "limit" 1.91, precision with the square of SNR, Koay from a single measurement, second moment "nearly unbiased". What was dropped on purpose has a home: field dependence and body noise Ch 32, effective channel number Ch 34, news Ch 47. Not in this chapter any more, so the owner must bring it: noise temperature and the derivation of Friis (Ch 34), the floor formula with NF (Ch 36), noise after the unitary FFT (Ch 4, already there).
- **Later chapters.** Ch 13, 16, 32, 36, 44, 47, 60 find what they cite. Ch 17, 18, 46 need H2. Ch 34 also needs M4 and U2.
- **Sources opened.** Comstock, Dietrich, Srinivas, Gudbjartsson, Koay, Roemer: abstracts, all support the sentence (M5 and H3 are about completeness; EDITER 76 % and nine-fold are in the abstract). NIST table: exact value confirmed.

## Not checked

- Full texts of the six papers; only the abstracts were read. That Roemer and co-authors also treat the root of the sum of squares is from memory.
- The DOI of Nyquist's paper (from memory).
- $T_2$ of water in a crack and of liquid resin: stated as teaching assumptions, not compared with measurements.
- Later chapters 16 to 60 exist only as old text; I searched them for references to this chapter and did not read them in full.
- Persian style: left to the editor.
