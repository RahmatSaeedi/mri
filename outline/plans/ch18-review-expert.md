# Chapter 18, review: expert

Counts: WRONG 4, MISLEADING 9, UNCLEAR 9, WISH 3. Own programs: `_render/review-ch18-expert/` (`own.py` own field model, `r1.py` to `r5.py`; `prof.py` only times the chapter's program). "Source opened" is stated for each citation at the end.

**Verdict on the answer.** The arithmetic is right (115 + 45 + 4.1 = 164 s, 229 s, 5.5) and the choice R = 2 / R = 3 is sensible. The choice survives my own field model. What does not survive is the *firmness*: κ at the centre is uncertain by about a factor of two (M1), the grey matter assumed at the centre is cortex (M3), and the second half of the chapter's own criterion ("no signal in a wrong place") fails for any head wider than 15 cm (M2). Keep the programme, state it as conditional, and put the condition into the answer, not 25 lines below it.

## My numbers against the chapter's

Own model: loops with uniform current on a Fibonacci lattice, own matching at the ball surface, noise as volume integral of σE·E*, wire noise from the ratios of chapter 34. "centre / maximum" of the head:

| pattern | 32 loops, chapter | 32, mine | 64, chapter | 64, mine |
|---|---|---|---|---|
| LR 2 | 1.01 / 1.10 | 1.01 / 1.07 | 1.01 / 1.01 | 1.01 / 1.01 |
| LR 3 | 1.25 / 1.50 | 1.28 / 1.62 | 1.19 / 1.24 | 1.21 / 1.24 |
| LR 4 | 2.08 / 2.90 | 2.18 / 3.04 | 1.78 / 2.00 | 1.87 / 1.97 |
| AP 3 | 1.03 / 1.06 | 1.03 / 1.07 | 1.01 / 1.02 | 1.01 / 1.02 |
| AP 4 | 1.15 / 1.30 | 1.17 / 1.36 | 1.10 / 1.17 | 1.12 / 1.17 |
| 2×2; shifted | 1.01; 1.00 | 1.01; 1.00 | 1.01; 1.00 | 1.01; 1.00 |
| 3×3; shifted | 1.37; 1.28 | 1.41; 1.32 | 1.23; 1.17 | 1.26; 1.19 |

The table and the maps are confirmed (mine uses three slices and another arrangement of the loops; turning the array changes the centre by at most 0.03 and the maximum by up to 0.6).

**1.37 against about 1.3 is settled**: it is the field of view. Mine: 180 mm gives 1.03, 1.04, **1.37** (R 3, 4, 5); 190 mm, used in the review of chapter 34, gives 1.03, 1.04, **1.33**. Neither chapter is wrong; see U1.

Also recalculated and right: 7.2, 5.1, 5.5, κ needed 58.7; both hand examples, three-point example, 1.48/1.51 with the third loop; 1/sin θ; all exercises except 9; blip 0.20 and 0.261 mT ms/m, 0.051 ms; 0.94→0.65, 0.49→0.59; 2.58; all numbers of the 15-pixel figure (0.29, 10.6, 5.5, 2.2); bench 4.0 and 4.3; 74 lines, 3.0; 197 s. The derivations 1 to 5 are correct, including the conjugations in the ESPIRiT matrix and "eigenvalue at most 1".

## WRONG

**W1** `_18-z-closing.qmd`, answer of exercise 9. Now: «چپ به راست: فاصله ۷۵ میلی‌متر، $g\approx1.86$ و نسبت … ۰٫۳۸». Problem: @fig-ch18-distance is for the centre of a **ball of 18 cm**, larger than this 150 mm field of view: three points (0, ±75) fold there. In the head of the exercise ±75 mm is one and the same pixel, so there are two points.
How I know: the chapter's own output `b_factors.txt` gives 1.10 for 8 loops, LR2, centre (maximum 1.90); my model 1.12 (1.55 to 1.96); my value for the ball is 1.90. So the text contradicts its program: the ratio is 0.64, not 0.38.
Corrected exercise, last sentence: «$R=2$ لازم است و زمان با حذف در هر دو راستا کم می‌شود. برای چپ به راست، برنامه فصل $g=1.10$ در مرکز و ۱٫۹ در بدترین نقطه می‌دهد. برای جلو به عقب، نخست فاصله نقطه‌ها را بیابید. نسبت سیگنال به نوفه مرکز را در هر دو حالت حساب و راستا را انتخاب کنید.»
Corrected answer: «چپ به راست: در مرکز $1/(1.10\sqrt2)=0.64$ و در بدترین نقطه $1/(1.9\sqrt2)=0.37$. جلو به عقب: فاصله ۱۱۲ میلی‌متر است؛ نقطه‌ای که روی مرکز می‌افتد بیرون سر است، پس $g=1$ و نسبت ۰٫۷۱. راستای جلو به عقب.»
Add to the caption of @fig-ch18-distance: «این گوی ۱۸ سانتی‌متر پهنا دارد. در سری که میدان دید را درست پر می‌کند، گاهی یک نقطه کمتر روی هم می‌افتد و $g$ کوچک‌تر است (@tbl-ch18-g).»

**W2** `_18-d-head.qmd`, «۳۲ یا ۶۴ حلقه؟». Now: «در سر ما با شتاب ۴ چپ به راست برتری ۱۷ درصد است. در یک اندازه‌گیری، برتری ۶۴ کانال در مرکز مغز با شتاب ۴ حدود ۲۰ درصد بود». Problem: the measured 1.2 belongs to **front-back** acceleration. Full text of Keil 2013, caption of figure 7: "The scans were accelerated in anterior–posterior direction".
In that direction the model gives 1.15/1.10 = 4 to 5 % (mine 4 % for fields of view of 190 to 224 mm). The agreement 17 ≈ 20 compares two directions. The honest result is that the model shows less than was measured, as chapter 34 already says. The program prints "(measured 1.2)" beside LR4; correct it too, and the row in @tbl-ch18-data («برتری 64 کانال با شتاب 4»: add «جلو به عقب»).
Corrected: «در سر ما با شتاب ۴، برتری ۶۴ حلقه در مرکز در راستای چپ به راست ۱۷ درصد و در راستای جلو به عقب ۴ درصد است. در اندازه‌گیری روی یک داوطلب، با شتاب ۴ در راستای جلو به عقب، برتری حدود ۲۰ درصد بود [@keil2013head64]. پس مدل گوی، سود حلقه بیشتر را کمتر از آرایه واقعی نشان می‌دهد.»

**W3** `_18-g-slices.qmd`, after @tbl-ch18-slices, and @tbl-ch18-data («اثر جابه‌جایی سه برش … اندازه‌گیری»). Now: «اندازه‌گیری منتشرشده نیز همین را نشان داد». Problem: the abstract says "**The Monte-Carlo simulated** average g-factor penalty … is <1% at 3 T (compared with 32%…)".
It is noise simulated through the reconstruction of measured coil data, not a measured loss.
Corrected: «محاسبه‌ای منتشرشده با آرایه‌ای واقعی نیز همین را نشان داد: نوفه ساختگی را از بازسازی گذراندند. با سه برش و ۳۲ کانال در ۳ تسلا، جریمه میانگین $g$ از ۳۲ درصد به کمتر از ۱ درصد رسید. وقتی سطرها نیز یک در میان حذف شدند، این جریمه بدون جابه‌جایی ۴۱ و با جابه‌جایی ۱۹ درصد بود [@setsompop2012blipped].» In the data table: «شبیه‌سازی نوفه».

**W4** `_18-f-kernel.qmd`, @tbl-ch18-tiny, and `tiny()` in `accel.py`. The fourth equation (target 2) needs line 3, which is «؟» in the table and is the line to be predicted. The reader has three equations for four weights, and the test uses its own answer.
How I know: written out. Repair: add the column $k=-3$ with $d_1=1,\ d_2=1$ (from $M(-4)=0$) and use the targets $-2,-1,0,1$; determinant 286, weights exactly $(0.25,0.25,1,-1)$. Corrected: «با هدف‌های $-2$، $-1$، $0$ و $1$ چهار معادله داریم …»; caption: «سطرهای $-3$ تا $2$ ناحیه کالیبراسیون‌اند. سطر ۳ حذف شده است و در یافتن وزن‌ها به کار نمی‌رود.»

## MISLEADING

**M1** `_18-j-answer.qmd`, κ at the centre («پس $\kappa$ مرکز ۶۸ تا ۷۸ است … کمی محتاطانه‌تر»). Three faults.
(a) The 65 (12 channels) and the 227 (32 channels) of chapter 16 are not alike. I opened Triantafyllou 2011: 65 comes from the ratio 1.20 of table 4 (simple root-sum-of-squares), 227 from 4.13 (combination with the noise covariance). With the same optimum combination, 12 channels give 109. This matters for chapter 16 too.
(b) The range 68 to 78 contains only the spread of the depth ratio. The same table 4, row by row, gives for 32 channels κ = 438, 396, 330, 227, 194, 178 (voxels of 3 to 75 mm³). Over my ratio 3.25 the centre is **55 to 135**; from the 12-channel column 45 to 106. For the row used, a cortex at 1.5, 2 or 2.5 cm depth alone gives 60, 70, 81.
(c) There is an independent upper limit: my model gives the thermal limit of the ball at 3 T, 310 K, as κ = **99** at the centre for 32 and 64 loops (322 at 2 cm with 32).
So a fair statement is "about 55 to 100, 65 chosen", and the limit 59 lies **inside** the range. White-grey for κ = 55, 65, 80, 99: 4.7, 5.5, 6.8, 8.4. A margin this small is acceptable in a teaching example only if the answer itself says so. Replace from «در مدل گوی، …» to «اتفاقی است.»:
«در مدل گوی، نسبت سیگنال به نوفه در عمق ۲ سانتی‌متر حدود ۳ برابر مرکز است. پس $\kappa$ مرکز حدود ۷۰ می‌شود. این برآورد دقیق نیست: ردیف‌های دیگر همان جدول منتشرشده، با وکسل‌های دیگر، برای مرکز از ۵۵ تا بیش از ۱۰۰ می‌دهند، و حد نوفه گرمایی گوی حدود ۱۰۰ است. ما ۶۵ را برمی‌داریم و در پایان درس می‌بینیم با کدام مقدار پاسخ عوض می‌شود.»
Add to the bold answer, to the key idea and to the summary: «این پاسخ به شرطی درست است که $\kappa$ در مرکز سر دست‌کم ۵۹ باشد؛ برآورد ما ۵۵ تا ۱۰۰ است.» And give the way out after «حاشیه کم است»:
«اگر اندازه‌گیری $\kappa$ کوچک‌تری نشان دهد، ضخامت ۲ میلی‌متر راه بعدی است: ۷۶ پله، ۳۸ وارونگی، ۸۷ ثانیه و نسبت ۶٫۴ در مرکز؛ این برنامه تا $\kappa=51$ معیار را برآورده می‌کند، با مرزهای مبهم‌تر.»

**M2** The field of view of 150 mm is exactly the width of the model head. Real heads are often wider, and ears lie outside (from memory). In the full scan the surplus only folds to the opposite edge. **With R = 2 it lands in the middle of the brain.**
Calculated: tissue 3, 5 or 8 mm outside the field of view, unfolded with one set of maps, leaves 0.77, 0.84, 0.98 of its amplitude at the point 75 mm away (64 loops; 0.84 to 1.10 with 32), and only 2 to 6 % at the edge. The reason: SENSE assigns the reading to the two points it knows, and the edge point on the other side has the wrong sensitivities.
That breaks the chapter's own criterion, and the deep box in e-maps already holds the cure. Add to «این پاسخ چقدر محکم است»:
«شرط دوم پهنای سر است. میدان دید ۱۵۰ میلی‌متر درست به پهنای سر مدل است. اگر سر یا گوش‌ها چند میلی‌متر بیرون بماند، SENSE با یک نقشه، بیشتر سیگنال آن بخش را در وسط مغز می‌گذارد، نه در لبه. برای سر پهن‌تر باید میدان دید را بزرگ‌تر گرفت، یا دو دسته نقشه به کار برد (@sec-ch18-e-maps). با ۱۱۲ پله ۱٫۵ میلی‌متری، میدان دید ۱۶۸ میلی‌متر، MPRAGE ۱۲۹ ثانیه و دو تصویر با هم ۱۷۸ ثانیه می‌شود.» (Without the dummy repetitions of M5; with them 189 s, so this way needs FLAIR with R = 4 or a thicker partition.)

**M3** "White-grey at the centre" uses the T1 of the **cortex** (1330 ms). The grey matter in the middle of the head is the thalamus and the basal ganglia, whose T1 at 3 T lies between cortex and white matter (from memory, roughly 1000 to 1200 ms), so their contrast is clearly smaller and would miss 5 even in the full scan. The table is a fair test of noise, not a promise about deep nuclei.
Add under @tbl-ch18-mprage: «این جدول نوفه را در عمق‌های مختلف می‌سنجد و همه جا $T_1$ قشر مغز را به کار می‌برد. $T_1$ هسته‌های عمقی به ماده سفید نزدیک‌تر است، پس اختلاف آن‌ها از این عددها کمتر است.»

**M4** Same lesson: the thicker voxel is stated openly, but two costs are missing. Lesion-white in MPRAGE falls from 6.4 to **4.9** at the centre, below the criterion (allowed, because FLAIR carries that pair, but it must be said, as it is for FLAIR's 4.8). And of the gain from 5.1 to 5.5, 20 % comes from the voxel and −9 % from fewer partitions. After «مرزها … مبهم‌ترند» add:
«اختلاف ضایعه و ماده سفید در این تصویر از ۶٫۴ به ۴٫۹ می‌رسد؛ این جفت را FLAIR نشان می‌دهد.»

**M5** Time. 164 s contains no preparation: the first inversion of MPRAGE and the first train of FLAIR start from full, not steady magnetization. One dummy repetition each costs 2.3 + 9 s: **175 s**, still under 180. Localizer, tuning and pauses come on top. In a scene where the clock starts with the patient, this belongs in the text. After @tbl-ch18-protocol:
«اگر هر یک از دو توالی اول یک تکرار بی‌خوانش برای رسیدن به حالت پایا داشته باشد، ۱۱ ثانیه افزوده می‌شود و دو تصویر در ۱۷۵ ثانیه آماده‌اند. زمان تصویر جای‌یابی و تنظیم دستگاه در این حساب نیست؛ ثانیه صفر، آغاز کالیبراسیون است.»
The inversion train itself, 5 trains for 75 lines and the 4.1 s are counted correctly.

**M6** «پس $R\le2.07$. **این حد به آرایه بستگی ندارد.**» 7.2 contains κ, which is a property of the array. What is true: at the centre more loops hardly change κ. Corrected: «**افزودن حلقه این حد را در مرکز تقریباً تغییر نمی‌دهد**، چون $\kappa$ مرکز از ۳۲ حلقه به بعد تقریباً ثابت است.» The key idea «با هیچ آرایه‌ای برنمی‌گردد» may stay (it speaks of √R).

**M7** `_18-h-sparse.qmd`, @tbl-ch18-threshold. «این عیب برنامه نیست؛ خود آستانه چنین می‌کند.» A part **is** the program: only three rounds per threshold. My converged minima: threshold 5: 5.35 and 1.29; 2: 8.05 and 4.04; 1: 9.01 and 5.01; 0.25: 9.75 and 5.75; all others 0. (Chapter: 4.54/1.45, 7.86/3.88, 8.78/4.77, 9.57/5.57, largest other 0.08.)
The converged table is also the better lesson: both pixels lose almost exactly the threshold. Print it with the caption «… پس از رسیدن به جواب نهایی برای هر آستانه» and write: «هر دو مقدار تقریباً به اندازه خود آستانه کم شده‌اند، پس پیکسل کوچک‌تر بخش بزرگ‌تری از خود را از دست داده است.»

**M8** Choice of the threshold (β) is not taught, although lesson i shows that everything hangs on it. The data are there: the smallest total error is at 1σ, the cleanest image at 5σ. Add after @tbl-ch18-spot:
«هیچ قاعده‌ای آستانه درست را برای همه تصویرها نمی‌دهد. اگر کمترین خطای کل را معیار بگیریم، $1\,\sigma$ انتخاب می‌شود؛ اگر تصویر صاف بخواهیم، $5\,\sigma$، که بیش از نیمی از اختلاف لکه را از میان می‌برد. در عمل آستانه را بر حسب نوفه اندازه‌گیری‌شده می‌نویسند، با جزء معلوم می‌آزمایند و سپس برای همان توالی ثابت نگه می‌دارند.»
In h, after the three conditions, also say that there is no guarantee: «این سه شرط راهنما هستند و تضمین نیستند: تصویر سر فقط تقریباً تنک است و از پیش نمی‌دانیم چند نمونه بس است.»

**M9** «ولی عامل شتاب آن‌ها را نمی‌توان در هم ضرب کرد». Too strong as a rule; methods that apply the two one after the other are described by a product (from memory). Corrected: «ولی نباید انتظار داشت عامل شتاب آن‌ها در هم ضرب شود: هر دو از همان نمونه‌ها استفاده می‌کنند و نوفه همان است.»

## UNCLEAR

**U1** `_18-z-closing.qmd`, tools: «۱٫۳۷ با شتاب ۵ … با محاسبه‌ای مستقل (… ۱٫۳۲) نزدیک است». Give the reason: «محاسبه مستقل با میدان دید ۱۹۰ میلی‌متر بود. با همان ۱۸۰ میلی‌متر، محاسبه مستقل دیگری ۱٫۰۳، ۱٫۰۴ و ۱٫۳۷ داد.» Chapter 34 may stay («حدود ۳۰ درصد» is for 190 mm).

**U2** Motion and GRAPPA. The claim is **right** and well tested: old calibration spoils both. But in all of the program's shifts (2, 5, 10 mm) GRAPPA is 14 to 19 % lower, so «تفاوت کم است» needs «ولی در هر سه جابه‌جایی به یک سو». The test covers one shift along one axis, without a turn. Add where the saying comes from: «این سخن معمولاً از آنجا می‌آید که GRAPPA کالیبراسیون را از همان اندازه‌گیری می‌گیرد.»

**U3** e-maps: «فقط ۶۲ مقدار منفرد بزرگ است»: 62 depends on the cut (about 3 % of the largest, in the program). And «هر پنجره درست در زیرفضا … می‌ماند» holds only approximately. «با مرز ۳ درصد بزرگ‌ترین مقدار، ۶۲ مقدار منفرد باقی می‌ماند … هر پنجره تقریباً در زیرفضای همین ۶۲ راستا قرار دارد.»

**U4** [@wiesinger2004field] «حد عملی شتاب»: the abstract speaks of the **ultimate** SNR, the best that any array could reach. «حتی برای بهترین آرایه ممکن، در میدان کم و گوی کوچک، از شتاب حدود ۴ در یک راستا به بعد $g$ به صورت نمایی بزرگ می‌شود.» Same change in the data table («حد ذاتی»).

**U5** There is no place for partial Fourier and elliptical coverage in the 3 T decision. Partial Fourier is taught in chapter 13 and appears here only in the bench table; elliptical coverage is nowhere in the book's chapters 13 to 16. Add a bullet to «چه چیز را کنار گذاشتیم»: «**فوریه جزئی و حذف گوشه‌های فضای $k$:** هر دو زمان را کم می‌کنند. فوریه جزئی (@sec-ch13) نوفه را زیاد می‌کند، که حد ما همین است. حذف گوشه‌ها وکسل مؤثر را کمی بزرگ می‌کند، مانند پله ضخیم‌تر؛ و چون هر وارونگی MPRAGE یک پله کامل را می‌خواند، فقط وارونگی‌های کامل را می‌توان حذف کرد.»

**U6** [@lee2026csmprage]: the abstract also says that white-matter volume was slightly **larger**, that subjects were young (mean 27 years) and the study retrospective. «حجم کل مغز تقریباً یکسان ماند، ولی حجم ماده سفید کمی بیشتر شد». This strengthens the chapter's point.

**U7** [@yang2024parallel50] is a preprint: «در یک پیش‌چاپ گزارش شده است که آرایه‌ای با هشت سیم‌پیچ … ». [@shimron2022crimes] says "up to 48 % artificial improvement": «بهبود ظاهری تا ۴۸ درصد بود».

**U8** i-trust: «۴۲ درصد از اختلاف لکه از دست رفته» against the answer $14/24.5=0.57$ (43 %). Use one base: «حدود ۴۳ درصد».

**U9** f-kernel: «چون دو برابر وزن را باید از معادله‌های کمتری یافت» is a cause that was not tested alone; the regularization is fixed at 1e-6. The 48-line case supports it (8.1 %). Add «با ۴۸ سطر کالیبراسیون، هسته ۴ سطری دیگر بدتر نیست».

## WISH

**S1** Published frame for the refusal of R = 4: Keil 2013 shows a whole-brain 1 mm MPRAGE with R = 4 in 3:38 min on 64 channels (TR 2.53 s, 176 partitions). One sentence would show that R = 4 is used in practice where more partitions are read.
**S2** «همان جابه‌جایی در راستای دیگر، در محاسبه ما بهبودی نداد»: true (mine: 1.014 against 1.014), but the case is not in the program's output. Add it.
**S3** The names ISTA/FISTA of the old chapter are gone although the program uses the accelerated form. One sentence in h pointing to @sec-ch46 is enough.

## Points of the task that are in order

- SENSE, GRAPPA, ESPIRiT, Ψ = 2σ² for complex noise: correct and consistent with 3, 6 and 34. CAIPIRINHA and "controlled aliasing" are named and cited correctly (2D 2006, multi-slice 2005). SAR: mean power ×3 at TR/3, B1rms ×√2 for pairs, correct; FLAIR 1.97 just meets the criterion of 2.
- Old text: dropping the unsourced g table, the recovery guarantees and "leakage below 1 %" is right. Everything else in the inventory has a home.
- Border to 46 and 47 is kept: no network is built here. Dates checked in the FDA letters: 18 Nov 2016, 20 Apr 2017, 30 Mar 2018, 4 Apr 2018, 19 Dec 2025. Deep Resolve Boost K220939 (29 Apr 2022) and Sonic DL K223523 (30 May 2023) confirmed in openFDA. SmartSpeed Precise: my openFDA query by name found nothing; the maker's page and a third-party copy (K251397, 4 June 2025) agree with "2025". Cite the maker's page or the K number. The maker's note says "not available for sale" in some markets: «مجوز گرفته‌اند» is right, "sold" would not be.

## Handover: what 19, 44, 46, 47 need

Present: times, R, partitions, κ at the centre, g values. Missing: `clinic_fast_mprage_voxel` (1.5 mm³), `clinic_fast_mprage_inversions` (50), `clinic_fast_mprage_readout_total` (44.8 s), `clinic_snr_unit_needed` (59) and the range of κ (19, 45); calibration size 32 × 32 and the ACS size 24 (44); threshold and lost contrast of the 3 mm spot (0.57 at 3σ) as the reference value that 46 and 47 should beat. The note of `clinic_snr_unit_centre` should carry the range of M1.
For **chapter 16** (closed): κ = 65 and 227 come from different channel combinations (M1a). The number 65 may stay; its sentence «با ۳۲ کانال ۲۲۷» needs «با ترکیب بهینه کانال‌ها؛ با همان ترکیب، ۱۲ کانال ۱۰۹ می‌دهد».

## Program: what can be cut

Measured here: factors 10 s, distance 2 s, slices 6 s, head 3 s, pictures 48 s (111 runs of compressed sensing; the 32 GRAPPA fits take only 1.7 s). Without loss of a printed statement:
1. The lower curves of @fig-ch18-lost: 96 of the 111 runs. Two noise seeds instead of four, and five contrasts instead of seven (drop 5 and 200 %): 36 runs. Test first that the curves move by less than about 3 points.
2. `factors`: 16 loops and "64 open" need only the patterns that are quoted (LR2, LR4); 3×2 is printed nowhere.
3. The shifts of 2 and 10 mm: keep them (cheap, and U2 uses them).
Estimate: about 40 s instead of 70 to 90 s. I did not run the shortened version.

## Sources

Full text opened: Keil 2013, Triantafyllou 2011 (body and tables), Lustig 2007 (the quoted sentence is there almost word for word), the five FDA documents (searched, not read whole). Abstract only: Pruessmann 1999, Griswold 2002, Breuer 2005 and 2006, Wiesinger 2004, Setsompop 2012, Cauley 2014, Robson 2008 (it says "for all linear" methods, which supports the chapter's limit), Sharma 2013, Shimron 2022, Lee 2026, Yang 2024. Not opened: Uecker 2014.
Beyond W2, W3, U4, U6 and U7 no sentence says more than its source.

## Not checked

The measured g maps of Keil exist only as pictures; I could use the text (64 channels: peak g lower by 24 %, "one unit of acceleration"), not values per R. The compressed-sensing images, the ESPIRiT eigenvalues, the GRAPPA errors and the slice table (@tbl-ch18-slices) were read in the program and its output, not recalculated. No coupling between loops in either model. T1 of deep grey matter, head width and M9 are from memory. Pages: 8, 16, 18, 31 and 35 at full size, the others only on contact sheets; the last sheet was not opened. While checking a file name I saw the first finding of the student's report: W4 agrees with it, but I had calculated it before.
