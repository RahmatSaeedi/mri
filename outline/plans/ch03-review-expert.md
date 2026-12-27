# Chapter 3: subject expert's review

**Counts: 1 WRONG, 9 MISLEADING, 7 UNCLEAR, 3 WISH.**

Every printed number was recalculated and every derivation re-derived by my own route (`_render/review-ch03-expert/check.py`,
`check2.py`; the chapter's code was not imported). **No arithmetic error found.** The rotation matrices, the sign convention
(clockwise precession, x' pulse z → +y'), the product order and the proofs are right. The faults are in what results are said to mean,
and in the calibration of the opening experiment.

## WRONG

**W1 (WRONG)** `_03-a-columns.qmd`:3, `03-linear-algebra.qmd` (sentence «هادی این مخلوط شدن را پیش‌تر با یک میلی‌لیتر آب اندازه گرفته است»), `_03-h-condition.qmd`:68.
Problem: the matrix itself was measured with 1 ml and the same amplifier. One such reading is 1 mV with an error up to 0.1 mV, so each entry
may be wrong by about 10 %, not the 1 % that lesson h considers. The experiment then cannot give the printed results.
How I know: entries wrong by up to 0.1 mV, tubes 5.6 and 4.4 ml, exact readings. Worst error of a volume, coils at the two sides: **1.25 ml**, not
0.125. Coils side by side: the determinant can even be zero. With 1 % error of one entry: up to 0.28 ml (side by side) and 0.06 ml (two sides). With every
entry averaged over 100 readings (standard deviation 0.05/10 = 0.005 mV): standard deviation of a volume 0.25 ml and 0.04 ml. So the chapter's decision
stands, but only with an averaged calibration, and averaging the 25 *runs* does not remove the matrix error.
Corrected, ready to paste:
- a:3: «پیش از آزمایش، هادی یک میلی‌لیتر آب را در محل لوله ۱ گذاشت. هر سیم‌پیچ را صد بار خواند و میانگین گرفت، تا خطای این عددها بسیار کمتر از خطای یک خوانش تنها باشد. میانگین‌ها ۱ و ۰٫۹ میلی‌ولت بود. سپس همان آب را به محل لوله ۲ برد و ۰٫۹ و ۱ به دست آورد.»
- h:68, whole paragraph: «تا اینجا $\mathbf S$ را دقیق گرفتیم. هادی آن را هم اندازه گرفته است. اگر یکی از درایه‌ها یک درصد خطا داشته باشد، اثر آن مانند خطای خوانش است و با همان ضریب‌ها بزرگ می‌شود. برای لوله‌های این آزمایش، خطای حجم در آرایش کنار هم به حدود ۰٫۳ میلی‌لیتر می‌رسد و در آرایش دو طرف به حدود ۰٫۰۶. این خطا در همه اجراها یکسان است، پس تکرار اجراها آن را کم نمی‌کند. برای همین هادی هر درایه را از میانگین صد خوانش به دست آورده بود. اگر هر درایه را فقط یک بار می‌خواند، خطای آن به ۰٫۱ میلی‌ولت می‌رسید و هیچ‌یک از این آرایش‌ها خواسته ۰٫۲ میلی‌لیتر را برآورده نمی‌کرد.»
- i:60, first sentence: «گروه نگه‌دارنده را عوض می‌کند و هادی چهار درایه ماتریس تازه را، باز با میانگین صد خوانش، اندازه می‌گیرد: ۱ و ۰٫۲.»

(The last sentence of h:68 was calculated for all three: worst errors 1.25 ml for two sides, 1.68 ml with the figure-of-eight coil, unlimited side by side.)

## MISLEADING

**M1 (MISLEADING)** `_03-h-condition.qmd`:64; `_03-i-regular.qmd`:53, 58. Now: «برای رسیدن از ۱ به ۰٫۲ میلی‌لیتر باید $\sqrt N=5$ باشد» and the note «خطای معمول میانگین است: یک‌پنجم خطای یک اجرا».
Problem: 1 ml is the WORST error of a run, not its typical error; only the typical error falls as 1/√N. The result 0.2 is also not «کمتر از ۰٫۲».
How I know: with the spread of exercise 13 (0.05 mV) the standard deviation of a volume in one run is 0.354 ml, after 25 runs 0.071 ml; 0.2 ml is then 2.8 standard deviations. The number 25 can stay, with another reason.
Corrected, h:64 from «برای رسیدن»: «خطای معمول را باید از بدترین خطا جدا کرد. اگر خطای معمول هر خوانش ۰٫۰۵ میلی‌ولت باشد، خطای معمول هر حجم در یک اجرا حدود ۰٫۳۵ میلی‌لیتر است (@exr-ch03-13). میانگین ۲۵ اجرا آن را به ۰٫۰۷ می‌رساند. پس خطای بیش از ۰٫۲، که نزدیک سه برابر این مقدار است، به‌ندرت رخ می‌دهد.»
Table i:53, column of the error: «معمولاً 0.07؛ به‌ندرت بیش از 0.2». Note i:58: «عدد سطر نخست خطای معمول میانگین است، با خطای معمول ۰٫۰۵ میلی‌ولت برای هر خوانش؛ عددهای دیگر بدترین خطا هستند.» The plan's answer line («25 repeats: 0.2 ml») follows.

**M2 (MISLEADING)** `_03-i-regular.qmd`:45, 47, 56 and `_03-z-closing.qmd`:7. The claim «هیچ مقدار β به ۰٫۲ نمی‌رسد»، «همیشه بیش از سه برابر».
Problem: the number 0.73 is right (own search over all signs: 0.734 at β = 0.21) but belongs to THESE volumes. In the table it stands beside 0.15 and 0.13, which hold for any volumes.
How I know: smallest worst error over β, total 10 ml: volumes 5/5: 0.22; 5.1/4.9: 0.31; 5.6/4.4: 0.73; 6/4 and 7/3: 1.0, i.e. no gain at all. Also, the best β was found from the true volumes, which Hadi does not know.
Corrected, append to i:45: «این عدد به خود حجم‌ها بستگی دارد: برای دو لوله تقریباً برابر، خطا کمتر است، چون فرض پنهان جریمه درست از آب درمی‌آید. برای لوله‌هایی با ۶ و ۴ میلی‌لیتر، هیچ مقدار $\beta$ بدترین خطا را از ۱ میلی‌لیتر کمتر نمی‌کند. هادی از پیش نمی‌داند کدام حالت را دارد، و بهترین $\beta$ را نیز ما فقط با دانستن حجم‌های درست یافتیم.» Table i:56: «دست‌کم 0.73 برای همین دو لوله». Caption i:47, last clause: «برای این دو لوله، جمع دو خطا همیشه بیش از سه برابر خواسته گروه است.»

**M3 (MISLEADING)** `_03-f-squares.qmd`:49. Now: «تغییری که پیش‌تر یک میلی‌لیتر بود، به ۰٫۰۲ رسید.»
Problem: the third reading was held fixed. The difference of the volumes is now taken almost entirely from it. The reader concludes that the error is 0.02 ml; it is 0.15.
How I know: third reading 0.7 or 0.5 instead of 0.6 gives 5.71/4.29 or 5.51/4.49.
Append: «ولی این به معنای خطای ۰٫۰۲ نیست. اکنون تفاضل حجم‌ها بیشتر از خوانش سوم به دست می‌آید، و ۰٫۱ میلی‌ولت خطا در همان خوانش، هر حجم را حدود ۰٫۱ میلی‌لیتر جابه‌جا می‌کند. بزرگ‌ترین خطای ممکن را در @sec-ch03-h-condition حساب می‌کنیم.»

**M4 (MISLEADING)** `_03-f-squares.qmd`:9. Now: «هیچ جفتی از بقیه درست‌تر نیست.»
Problem: false for pairs, true for readings. Coils 1 and 2 give a worst error of 1.0 ml; the figure-of-eight coil with either other coil gives **0.158 ml** (κ = 1.9). It also follows that no third coil or channel is needed: replacing one coil also meets 0.2 ml, against the price in i:54 and `_03-z`:7.
Corrected f:9: «چرا آن را؟ هر سه خوانش به یک اندازه خطا دارند. هیچ خوانشی از بقیه درست‌تر نیست.» Table i:54, price: «یک سیم‌پیچ و یک کانال گیرنده بیشتر (اگر جای یکی از دو سیم‌پیچ را بگیرد، بدون کانال بیشتر: 0.16)».

**M5 (MISLEADING)** `_03-m-examples.qmd`:22. Now: «دو ستون تقریباً هم‌راستا می‌شوند و عدد وضعیت از ۱٫۶ به ۹۳ می‌رسد.»
Problem: the unknowns c and g have different units, so κ depends on the unit of z. The reader learns a wrong use of κ just before Ch 27.
How I know: κ before and after the shift: z in cm 1.6 → 93; in mm 16 → 927; in **metres 63 → 64**. What does not depend on the unit: the error of c grows 7.7 times (0.50 → 3.83 times the error of a reading), the error of the slope does not change.
Corrected, from «اگر زهره مبدأ»: «اگر زهره مبدأ محور را ۱۲ سانتی‌متر جابه‌جا کند و مختصه‌ها را از ۱۰ تا ۱۴ بنویسد، دو ستون تقریباً هم‌راستا می‌شوند. میدان و شیب آن همان است و خطای شیب نیز تغییر نمی‌کند. ولی $c$ اکنون میدان در نقطه‌ای دور از همه خوانش‌هاست و خطای معمول آن ۷٫۷ برابر می‌شود. عدد وضعیت هم از ۱٫۶ به ۹۳ می‌رسد، ولی این عدد به یکای $z$ بستگی دارد، چون یکای دو مجهول یکی نیست: با متر، پیش و پس از جابه‌جایی ۶۳ و ۶۴ است. در چنین مسئله‌ای خطای هر مجهول را جداگانه حساب کنید.»
And h:35, after «$\kappa$ به یکای کل خوانش‌ها هم بستگی ندارد.»: «ولی اگر مجهول‌ها یکاهای متفاوت داشته باشند، با عوض کردن یکای یکی از آن‌ها عوض می‌شود.»

**M6 (MISLEADING)** `_03-e-eigen.qmd`:82 (main idea). Now: «در مسئله وارون، مؤلفه پاسخ در راستای این بردار بر مقدار ویژه تقسیم می‌شود، و خطای آن نیز.»
Problem: it is the component of the READINGS that is divided. And 1/λ measures the growth of the error only if the eigenvectors are perpendicular: $\begin{pmatrix}1&100\\0&1\end{pmatrix}$ has λ = 1 twice, yet its inverse stretches an error 100 times (σ_min = 0.01). Nothing in e or g warns of this.
Corrected: «ماتریس مربعی، بردار ویژه را فقط در مقدار ویژه آن ضرب می‌کند؛ اگر بردارهای ویژه یک پایه بسازند، در مسئله وارون مؤلفه خوانش‌ها در راستای هر بردار ویژه، همراه با خطای آن، بر مقدار ویژه تقسیم می‌شود.»
Append to g:61: «برای بزرگ شدن خطا، مقدار منفرد ملاک است، نه مقدار ویژه. ماتریس $\begin{pmatrix}1&100\\0&1\end{pmatrix}$ فقط مقدار ویژه ۱ دارد، ولی وارون آن بعضی خطاها را ۱۰۰ برابر می‌کند، چون کوچک‌ترین مقدار منفرد آن ۰٫۰۱ است.»

**M7 (MISLEADING)** `_03-i-regular.qmd`:18. Now: «آن را با $\lambda$ نشان می‌دهند».
Problem: chapters 18, 27, 46 write $\lambda\lvert\mathbf x\rvert^2$ and $\mathbf A^H\mathbf A+\lambda\mathbf I$. Their λ is β², not β. Ch 29 puts its λ on the data term, so there it works the other way round.
Corrected: «در بسیاری از کتاب‌ها، و در فصل‌های بازسازی این کتاب، ضریب جریمه را $\lambda$ می‌نامند و جریمه را $\lambda\lvert\mathbf x\rvert^2$ می‌نویسند؛ آن $\lambda$ برابر $\beta^2$ ماست. در اینجا $\lambda$ مقدار ویژه است.»

**M8 (MISLEADING)** `_03-j-lowrank.qmd`:33. The conclusion that eight channels are not enough because the data error «بیش از دو برابر» is.
Problem: the table measures the error of the DATA. An image reconstructed from virtual channels uses sensitivities compressed with the same $\mathbf v_k$; dropped signal then costs SNR and does not make a wrong image. Likewise, dropping terms 13 to 16 does not improve a properly combined image.
How I know: own simulation of the same ring, matched sensitivities. Increase of image noise with p = 8: mean 0.05 % without acceleration, 0.3 % (worst pixel 1.6 %) with 4-fold acceleration. With p = 4: 2.6 % and 41 % (worst pixel 2.8 times). So 8 is quite enough here, 4 is not. The table itself is confirmed (four other noise seeds: 27.1, 4.4, 1.9, 1.5, 1.6 %).
Corrected, replace «پس درصد جمع مجذورها ... یا نه.»: «پس درصد جمع مجذورها نشان نمی‌دهد خود داده چقدر دقیق مانده است. برای آن، مقدار منفرد حذف‌شده را با سطح نوفه بسنجید. ولی کیفیت تصویر پرسش دیگری است. اگر نقشه حساسیت سیم‌پیچ‌ها با همان ضریب‌ها فشرده شود، حذف یک کانال مجازی تصویر را نادرست نمی‌کند و فقط نوفه آن را زیاد می‌کند. در همین شبیه‌سازی، هشت کانال مجازی نوفه تصویر را حتی با شتاب ۴ برابر به طور میانگین کمتر از یک درصد زیاد می‌کند، ولی چهار کانال حدود ۴۰ درصد. شتاب دادن در @sec-ch18 می‌آید.» (If used, add this calculation to `companion/ch03`.)

**M9 (MISLEADING)** «دو سر لوله‌ها» everywhere (a:62, b:17, h:3, i:55, z:7, tables, `ch03-columns.tex`, `ch03-lines.tex`, `ch03-error.tex`).
Problem: it reads as the two ENDS of each tube. A coil at an end sees both tubes alike, so the entries 1 and 0.2 would be impossible. `ch03-error.tex` shows the tubes in cross-section and one coil on the outer side of each.
Corrected: «سیم‌پیچ‌ها در دو طرف»; h:3: «نگه‌دارنده را عوض می‌کنم و هر سیم‌پیچ را به پهلوی بیرونی یکی از لوله‌ها می‌برم.»; z:7: «سیم‌پیچ‌ها را به دو طرف بیرونی لوله‌ها ببرید.»

## UNCLEAR

**U1** `_03-c-rotation.qmd`:90 and `_03-z-closing.qmd`:35. Pulses are named by x', i.e. in the rotating frame, where on resonance there is no precession. The answer of the exercise (+x') also depends on the sign of the offset: with the frequency below the reference it is −x'. Corrected, exercise: «... سپس، چون بسامد لارمور کمی بالاتر از بسامد مرجع است، مغناطش در چارچوب چرخان ربع دور ساعتگرد به دور $z$ می‌چرخد، و سپس یک پالس ۹۰ درجه $x'$ دیگر اجرا می‌شود.» Self-test: the same with «نیم دور».

**U2** `_03-c-rotation.qmd`:79, `_03-b-solve.qmd`:79, `_03-d-basis.qmd`:58. «خطا را بزرگ نمی‌کند» is true for the LENGTH of the error vector, but the chapter's own criterion is the error of each unknown with each reading ±0.1. A 45° rotation makes that 0.141. Append to c:79: «خطای یک مؤلفه به تنهایی می‌تواند کمی بیشتر شود: با چرخش ۴۵ درجه، دو خطای ۰٫۱ در یک مؤلفه ۰٫۱۴ می‌سازند. ولی طول کل بردار خطا همان است.» d:58: «و طول بردار خطا را تغییر نمی‌دهد.»

**U3** `_03-h-condition.qmd`:13, 15. With a FIXED length of the error, two coils give only the edge of the ellipse, not a filled one. And the figure allows a total length 0.1 mV, while table and lesson b allow 0.1 mV for each reading (length up to 0.14), so the figure shows less than the table's 1.00 ml (0.71 ml per volume). Corrected h:13: «اگر طول بردار خطا از $\lvert\mathbf e\rvert$ بیشتر نباشد و جهت آن دلخواه باشد، خطای پاسخ یک بیضی پر می‌کند که ...»; caption, add: «در جدول، هر خوانش جداگانه تا ۰٫۱ میلی‌ولت خطا دارد؛ برای همین عددهای جدول کمی بزرگ‌ترند.»

**U4** `_03-g-svd.qmd`:79. «برنامه‌ها ... معمولاً کوتاه‌ترین پاسخ» is not general: some solvers return an answer with as many zeros as possible, here (10,0) or (0,10). Corrected: «بسیاری از برنامه‌های کمترین مربعات، مانند تابع [`lstsq`]{.ltr} در [NumPy]{.ltr}، در این وضعیت **کوتاه‌ترین** پاسخ، در اینجا $(5,5)$، را می‌دهند. برنامه‌ای دیگر شاید $(10,0)$ بدهد.»

**U5** `_03-z-closing.qmd`:195 to 202. The formula with $\mathbf V^{-1}$ needs a basis of eigenvectors; not stated. The pulse matrix itself has none when ω1 = ½(1/T2 − 1/T1). Add to step 1: «فرض می‌کنیم $\mathbf A$ به تعداد $n$ بردار ویژه مستقل دارد.» Add after step 3: «اگر چنین پایه‌ای نباشد، نمای ماتریسی باز هم وجود دارد و با سری $\mathbf I+\mathbf At+\frac{1}{2}(\mathbf At)^2+\dots$ تعریف می‌شود.»

**U6** `_03-z-closing.qmd`:55 (exercise 8). The condition for the inverse is missing. Add: «ستون‌های $\mathbf A$ مستقل‌اند.»

**U7** `ch03-lowrank.tex`: «هر مقدار حدود یک‌سوم کمتر از قبلی». The first two steps are 11 % and 24 %, the last four 29, 19, 7 and 2 %. Corrected label: «از پنجمی تا دوازدهمی، هر مقدار ۳۰ تا ۴۰ درصد کمتر از قبلی».

## WISH

**S1 Later chapters.** Present and correct for Ch 5, 9, 27, 47: eigendecomposition, Hermitian theorem, x^H y, SVD, κ, filter factors, largest stretch. Two gaps:
(a) Ch 6 (first draft, lines 181 and 904) says that Cholesky was taught in Ch 3; it no longer is. Either Ch 6 teaches it (as the plan says; tell its writer) or add to derivation 2, step 2: «ماتریس هرمیتی با مقدارهای ویژه نامنفی را **نیمه‌معین مثبت** ([positive semidefinite]{.ltr}) می‌نامند؛ اگر همه مثبت باشند، **معین مثبت** ([positive definite]{.ltr}).» Ch 6, 9 and 46 use these words.
(b) Ch 29 penalizes power or energy, not |x|². Add to i:72: «جریمه می‌تواند $\beta^2\lvert\mathbf L\mathbf x\rvert^2$ با ماتریس دلخواه $\mathbf L$ باشد؛ آنگاه در @eq-ch03-tikhonov به جای $\mathbf I$ عبارت $\mathbf L^{H}\mathbf L$ می‌نشیند.»

**S2 `companion/ch03/mixing.py`, Tikhonov sweep.** The curve «بزرگ‌ترین خطا» uses only reading errors of opposite sign. For β > 0.44 equal signs are worse (at β = 1: 1.72, plotted 1.69). The minimum is not affected. Use `ERR*max(0.1/(0.01+b*b), 1.9/(3.61+b*b))`. The label «positions 10 to 13» in the same file should be 10 to 14.

**S3 Data table.** Say that all three coils are assumed to have the same reading error and that the near sensitivity stays 1 after the coils are moved; both are assumptions that the comparison needs. 0.1 mV as a hard limit is also a teaching assumption: real noise has no largest value.

## Tested and found right

- Opening: 5.6/4.4 ml would read 9.56/9.44, 6.48/5.52 and 0.60 mV; all printed readings are within 0.06 mV. 1 mV per ml after an amplifier is a free choice of gain, so believable; opposite-sign errors of this size are ordinary.
- Bounds: 1.00, 0.125, 0.151 ml by trying all signs; σ, κ, the ratio 18.6; the proofs of both bounds.
- Lesson f: volumes, residuals, normal equations, and the statement on what a small residual does not prove.
- SVD example; minimum-norm proof; filter factors; Eckart–Young in both norms; QR and κ²; Rodrigues and the trace; Hermitian and normal matrices.
- Matrix of the pulse with relaxation against dM/dt = γ M × B: signs right; −11 ± 314.03i.
- All 14 exercises and all self-test answers (exercises 3 and 8 with U1, U6). Exercise 13 with 10⁶ trials: 0.354, 0.053, 0.053.
- Examples 2 and 3, including «۹۰ درجه بهترین حالت»: the inner product of the columns is 1.8 cos φ.
- The plan's table «corrected»: the rows with numbers or theorems (κ = 82 against 40.5; 7.9 and at most 10; Fourier matrix; unitary only if square; uniqueness) are right.
- Zhang 2013: bibliographic data and abstract (Europe PMC) support the sentence, including 32 to 6 channels, pediatric coil, 3D data, coefficients that vary along the fully sampled direction.

## Not checked

- Zhang 2013 beyond the abstract. The pages at full size: I read the `.qmd` and `.tex` sources and looked only at contact sheets of the first 36 text pages.
- The needs of Ch 5, 6, 9, 18, 27, 29, 47 were judged by searching their first drafts, not by reading them whole.
- Whether real coils of this size give 0.9 and 0.2: these are declared teaching assumptions; no field calculation was made.
