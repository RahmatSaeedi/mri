# Chapter 49: review of the subject expert (24 December 2026)

**Counts:** WRONG 4, MISLEADING 10, UNCLEAR 4, WISH 5.
Own programs: `_render/review-ch49-expert/` (`own.py` simulator and network, `prep.py`, `exp1.py` to `exp4.py`, results in `exp*.txt`). Own route: pictures drawn 6 times finer, Fourier transform, central 64 x 64 samples; 5 separately trained networks of the same size.

## Verdict on the opening case
The case is sound and not a lucky draw.

| Quantity | Chapter | Mine |
|---|---|---|
| mean volume error, raw / smoothed (%) | -0.5 / -3.2 | -0.0 to -0.4 / -2.5 to -2.9 (5 networks) |
| small gel, raw / smoothed (%) | -7.1 / -19.0 | -5.4 to -7.2 / -17.6 to -19.4 |
| repeatability coefficient, raw / smoothed (%) | 2.3 / 3.5 (20 pairs) | 2.2 to 2.3 / 3.0 to 3.1 (130 pairs, 3 networks) |
| true change -1 %: mixed, raw, smoothed (%) | -3.6, -0.95, -0.99 | -3.4 to -3.5, -0.9 to -1.0, -1.0 |
| mixed pairs beyond the limit (%) | 87 | 80 to 82 |
| equal steps beyond the limit (%) | 7 and 2 | 11 to 12 and 9 to 12 |

"Not shown; shrinkage up to about 3 % not excluded" is the right conclusion. With a t limit for 20 pairs the limits are 2.45 and 3.7; -3.7 % stays outside both intervals. What is missing is that a same-day limit is used for one year (M1), and that the named mechanism is less than half of the effect in the program really used (M2).

## WRONG

**W1 (WRONG)** `_49-g-repeat.qmd:54`. Now: «با اطمینان ۹۵ درصد میان ۱٫۷ و ۳٫۴ است.» Problem: the formula above divides by 2×20 without subtracting a mean, so there are 20 degrees of freedom: 1.76 to 3.32. (1.7 to 3.4 belongs to 19.) How I know: chi-square, `exp3.txt` F. Corrected: «از ۲۰ جفت به دست آمده است و با اطمینان ۹۵ درصد میان ۱٫۸ و ۳٫۳ است.»

**W2 (WRONG)** `_49-d-noise.qmd:26`. Now: «در ژل ما حدود ۸ برش پر داریم: $8\times5.3\times0.020=0.85$ میلی‌لیتر، یا ۳٫۸ درصد.» Problem: the gel is 36 mm long and a slice is 5 mm: at most 7.2 full slices. Eight or nine slices contain gel, but the end ones are partly filled, and there the formula does not hold. My midpoint-threshold outline loses 52 pixels per scan (4.6 %): 5.9 pixels in each central slice, as the formula says, and 26 in the others. Corrected: «ژل ما ۳۶ میلی‌متر طول دارد، یعنی به اندازه $36/5=7.2$ برش: $7.2\times5.3\times0.020=0.76$ میلی‌لیتر، یا ۳٫۴ درصد. این برآورد برای برنامه‌ای است که درست در میانه دو روشنایی مرز می‌کشد. در برش‌های دو سر، که ژل فقط بخشی از ضخامت برش را پر کرده است، کاهش بیشتر است.»

**W3 (WRONG)** `_49-z-closing.qmd:72` (answer 3 of the lesson «پاسخ»). Now: to see 1 % next year «در هر نوبت دست‌کم ۶ اسکن». Problem: six scans make the limit 0.94 %, so a true 1 % is found in only 55 % of experiments. The chapter says this itself at `_49-g-repeat.qmd:52`, then answers with the number that fails. For 80 %: $n=((1.96+0.84)\sqrt2\times0.83)^2=10.8$. Corrected: «(۳) در هر نوبت حدود ۱۱ اسکن با جاگذاری دوباره بگیرد تا کاهش ۱ درصدی در حدود ۸۰ درصد آزمایش‌ها از حد بگذرد (با ۶ اسکن فقط در حدود نیمی)؛ داده خام و نسخه برنامه‌ها را نگه دارد و هر دو نوبت را با یک زنجیره پردازش کند.» Add after the sentence on one half in lesson g: «برای آن که در ۸۰ درصد آزمایش‌ها دیده شود، تعداد اسکن باید حدود دو برابر شود: ۱۱ به جای ۶.»

**W4 (WRONG)** `_49-l-today.qmd:18`. Now: «کوچک‌ترین تغییر قابل تشخیص ۲٫۶ تا ۴٫۵ درصد می‌شود.» Problem: the paper gives the mean of the CVs of single persons. A mean of absolute differences is smaller than the standard deviation (0.8 times for a normal error). From the paper's own mean ± SD (1.44±0.87, 1.63±0.91, 0.95±0.67) the root mean square is 1.68, 1.87 and 1.16. Corrected: «اگر از میانگین و پراکندگی این ضریب‌ها جذر میانگین مربع‌ها را بگیریم (۱٫۲ تا ۱٫۹ درصد)، کوچک‌ترین تغییر قابل تشخیص حدود ۳٫۲ تا ۵٫۲ درصد می‌شود. این تقریب ماست، نه عدد مقاله.»

## MISLEADING

**M1 (MISLEADING)** `_49-g-repeat.qmd:11`, `_49-h-answer.qmd:3` and `:23`, summary table. Now: the limit of same-day pairs is «همان کوچک‌ترین تغییر قابل تشخیص» and is used for one year; «این بار در هر مقایسه فقط زمان فرق دارد». Problem: same-day pairs contain noise and position only. Brightness, temperature, gradient scale and shim may differ after a year. Chapter 17 (`_17-j-answer.qmd:40`) gives 3.5 % in one session, 5.5 after an hour and 8.5 after a week. In this very program 1 % drift of brightness moves the volume by 1.3 to 1.4 %, and 2 % by 2.6 to 2.9 % (5 networks, `exp3.txt` D), more than the whole limit. The simulation contains no drift, so the answer of the story holds, but the rule taught does not. Corrected, for lesson g after «برای یک اسکن در هر نوبت است»: «این حد از جفت‌های یک روز به دست آمده است. برای دو نوبت با یک سال فاصله، کمترین حد ممکن است: دما، روشنایی و مقیاس گرادیان هم در یک سال عوض می‌شوند (در @sec-ch17 پراکندگی پس از یک هفته بیش از دو برابر یک جلسه بود). در این شبیه‌سازی چنین تغییری نگذاشته‌ایم. در آزمایش واقعی، ژلی در ظرف بسته را در هر دو نوبت اسکن کنید.» For lesson h before «چه کسی مرز را وارسی می‌کند؟»: «روشنایی هم مهم است: برای همین برنامه مرزکش، اگر همه تصویر فقط ۱ درصد تیره‌تر شود، حجم حدود ۱٫۴ درصد بیشتر گزارش می‌شود. پس پیش از مرزکشی، هر تصویر را بر روشنایی آب همان تصویر تقسیم کنید.» In the summary table, last column of the smallest change: «یک زنجیره پردازش؛ $n$ اسکن مستقل در هر نوبت؛ بدون تغییر آرام دستگاه».

**M2 (MISLEADING)** `_49-d-noise.qmd:22-28, 56`, main idea `:64`, summary `_49-z-closing.qmd:5`. Now: the step «مرز خمیده را به درون می‌برد» is the stated cause, and «هر برش، بزرگ یا کوچک، به یک اندازه از دست می‌دهد». The formula is right for a midpoint threshold: discs of 5 to 30 mm lose 4.8 to 5.9 pixels against 5.3; it is exact in first order for every convex outline, not only a circle. It does not describe the program used:

| Disc radius (mm) | 5 | 7 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|
| loss, midpoint threshold (pixels) | 5.4 | 5.2 | 5.1 | 5.9 | 5.4 | 4.8 |
| loss, five trained networks (pixels) | 4.9 to 5.4 | 3.0 to 3.8 | 3.2 to 3.5 | 2.2 to 3.0 | 1.2 to 2.1 | -0.3 to 0.7 |

In the large gel about 60 % of the loss (16 to 17 of 27 to 29 pixels) comes from the partly filled slices near the ends; a central slice loses 2.3 to 2.7 pixels. The text admits this for the small gel only. Corrected, after the sentence on slices in «کجا کم شد؟»: «در ژل بزرگ هم همین است: بیش از نیمی از کاهش از برش‌های نزدیک دو سر می‌آید و هر برش میانی فقط ۲ تا ۳ پیکسل از دست می‌دهد، نه ۵٫۳. پس @eq-ch49-area جهت و بزرگی تقریبی اثر را می‌دهد، ولی برای برنامه آموزش‌دیده جای آزمون روی جسم معلوم را نمی‌گیرد.» Summary: «میان دو نوبت، مرحله کاهش نوفه افزوده شده بود. این مرحله روشنایی کنار مرز را عوض می‌کند: مرز خمیده کمی به درون می‌رود و برش‌های نیمه‌پر دو سر ژل کمتر شمرده می‌شوند.» After «هر برش... از دست می‌دهد»: «این نتیجه برای مرزکشی با آستانه میانه است.»

**M3 (MISLEADING)** `_49-c-overlap.qmd:57` and main idea `:72`. Now: «فاصله مرزی آن را نشان می‌دهد و شاخص نه.» Problem: the 95 % distance ignores the worst 5 % of edge pixels by design. A false spot of 4×4 pixels in one slice (+1.4 % volume, larger than the true change of the story) gives a 95 % distance of 0.0 mm; the largest distance is 51 mm (`exp4.py`). The spot in the table is seen only because it is 8 % of the volume. Corrected: «فاصله مرزی این لکه بزرگ را نشان می‌دهد و شاخص نه. ولی این سنجه ۵ درصد بدترین پیکسل‌ها را کنار می‌گذارد: لکه‌ای ۱۶ پیکسلی در یک برش، با ۱٫۴ درصد خطای حجم، فاصله ۹۵ درصد را صفر نگه می‌دارد. بیشترین فاصله یا شمردن تکه‌های جدا آن را پیدا می‌کند.» Definition `:40`, add: «این کار را از هر دو مرز آغاز کنید و عدد بزرگ‌تر را بردارید.»

**M4 (MISLEADING)** `_49-e-pixels.qmd:9-13`, table 49.5, main idea. Now: in the slice direction shifting gives new data, without a condition. The in-plane statement is correct for Fourier-encoded data with the same k-space samples. The slice statement holds only for 2D slices chosen by an RF pulse. In 3D imaging the slice direction is also Fourier-encoded and a shift is again only a phase (checked in `exp4.py`). Greenspan's abstract states the same condition: spatially selective pulses, where true 3D is not practical. Corrected, replacing the first sentence of `:13`: «در راستای **برش** وضع فرق دارد، به شرطی که هر برش با پالس انتخاب برش جدا شده باشد. (در تصویربرداری سه‌بعدی این راستا هم با گرادیان کدگذاری می‌شود و جابه‌جایی باز فقط عامل فاز است.)» In-plane, after «فقط نوفه کمتر می‌شود»: «داده تازه در صفحه یعنی نمونه‌های دورتر فضای $k$، نه همان نمونه‌ها با جابه‌جایی.» Table row: «جابه‌جایی برش‌های دوبعدی در راستای برش».

**M5 (MISLEADING)** `_49-f-learn.qmd:31`, caption `:44`. Now: «دو شبکه عصبی با یک ساختار و دو داده آموزش.» Problem: the second network also had 120 scans, not 60, and 6000 steps, not 3000 (`companion/ch49/outline.py`, `learn`). The text says 60 and 3000 only. With equal effort (60 scans, 3000 steps; 3 networks) the varied network has +1.4 to +3.4 % in the first condition, +2.9 to +5.9 % for 10 % darker, -9 to -11 % for gel 0.70. The main claim holds, the table flatters the method. The varied network also changes from training to training (gel 0.70: -6.0, -7.8, -9.1), so single values are not results to one decimal. Corrected, after «به طور تصادفی عوض کرده است»: «داده گوناگون‌تر آموزش بیشتری می‌خواهد: ۱۲۰ اسکن و ۶۰۰۰ گام، دو برابر شبکه عصبی نخست.» After the table: «با آموزش دوباره از وزن‌های آغازین دیگر، عددهای شبکه عصبی دوم تا حدود ۳ درصد عوض می‌شوند؛ الگوی جدول می‌ماند.»

**M6 (MISLEADING)** `_49-s-studio.qmd:93`. Now: the plan must be changed if آ۱ or آ۲ gives more than 2.16. Problem: with ten pairs and a true scatter of exactly 2.1 (the value the task gives), the estimate exceeds 2.16 in 39 % of cases by chance. With a true 2.5 it passes in 32 %. The rule rejects a good plan or passes a bad one about one time in three. The interval of ten pairs is 0.70 to 1.75 times the estimate. Corrected: «ده جفت، برآورد دقیقی نیست: حد ۹۵ درصد آن از ۰٫۷ تا ۱٫۷۵ برابر عدد به دست آمده است. حتی اگر پراکندگی درست ۲٫۱ باشد، در حدود ۴ آزمون از ۱۰ عددی بیشتر از ۲٫۱۶ دیده می‌شود. پس قاعده دو مرحله دارد: اگر عدد بیشتر از ۲٫۱۶ بود، پیش از تصمیم با ۸۰ دقیقه باقی‌مانده شش جفت دیگر بگیرید؛ اگر با همه جفت‌ها هم بیشتر ماند، طرح را عوض کنید.»

**M7 (MISLEADING)** `_49-s-studio.qmd:109-113`, accepted answers. Two good answers are not named and a reader will mark them wrong. (a) Tests آ۱+آ۳+آ۵+آ۶ take 460 minutes and spend the time on the scatter, where the margin is smallest. (b) Correcting the known systematic error of chain د with the known gels of آ۳. Corrected, two items: «- **آ۶ به جای آ۲ و آ۴.** آ۱، آ۳، آ۵ و آ۶ روی هم ۴۶۰ دقیقه می‌شود. پراکندگی، که حاشیه آن از همه کمتر است، با سی جفت بهتر معلوم می‌شود. بها: اثر تغییر دما آزموده نمی‌شود.» «- **زنجیره د با اصلاح خطای منظم.** اگر آ۳ نشان دهد خطای منظم فقط به اندازه ژل بستگی دارد، می‌توان آن را اصلاح کرد. اصلاح باید روی ژل‌هایی آزموده شود که در ساختن آن به کار نرفته‌اند. پنج ژل برای هر دو کار کم است.»

**M8 (MISLEADING)** `_49-l-today.qmd:4-18` and main idea `:69`. Now: only one study supports «میان دستگاه‌ها چند برابر», and for the second study only the within-scanner numbers are given. That second paper contradicts the pattern: hippocampus CV 1.64 % between all three scanners against 0.95 to 1.63 % within one (Table 5), with harmonized scans and one program. It also had one 1.5 T and two 3 T scanners, which the text omits. Corrected, after the Wittens numbers: «میان سه دستگاه، یکی ۱٫۵ و دو تا ۳ تسلا، همین ضریب ۱٫۶۴ درصد بود، یعنی تقریباً مانند یک دستگاه: پارامترهای اسکن هماهنگ شده بودند و یک نرم‌افزار به کار رفته بود. پس بدتر شدن میان دستگاه‌ها قانون نیست؛ باید برای هر زنجیره سنجیده شود.»

**M9 (MISLEADING)** `_49-l-today.qmd:49`. Now: the makers wrote «که آن وسیله پزشکی نیست». True, but the same README now also says it is part of several FDA-approved products, certified as a component of the whole system. Half of the sentence gives a wrong picture of 2026. Corrected: «سازندگان [TotalSegmentator]{.ltr} در صفحه خود نوشته‌اند که این برنامه به تنهایی وسیله پزشکی نیست و برای کار بالینی نیست. در همان جا نوشته‌اند که بخشی از چند محصول دارای مجوز است؛ مجوز به کل آن محصول داده شده است، نه به برنامه‌ای که شما دریافت می‌کنید [@totalseg_repo].»

**M10 (MISLEADING)** `_49-l-today.qmd:32-41`, title «چهار برنامه در دسامبر ۲۰۲۶». The two general programs are from 2023 and 2024. Missing: MedSAM2 (April 2025, 3D; already in `refs.bib` as `ma2025medsam2`) and the SAM 3 generation. Medical SAM3 (arXiv:2601.10880, January 2026, preprint) reports that unadapted SAM 3 drops clearly on medical images and that its apparent strength rests on boxes made from the reference outline, which supports this chapter. Corrected title: «چهار برنامه پرکاربرد؛ وضعیت دسامبر ۲۰۲۶». Add: «نسخه‌های تازه‌تر هم هست: [MedSAM2]{.ltr} برای تصویر سه‌بعدی [@ma2025medsam2] و [SAM 3]{.ltr}. در مقاله داوری‌نشده‌ای از ژانویه ۲۰۲۶، [SAM 3]{.ltr} بدون آموزش تازه روی تصویر پزشکی بسیار ضعیف‌تر شد، و نتیجه خوب آن بیشتر از کادرهایی می‌آمد که از مرز مرجع ساخته شده بودند.»

## UNCLEAR

**U1 (UNCLEAR)** `_49-k-floor.qmd:28`. Now: «$\sigma$ را از ناحیه بدون سیگنال ... به دست می‌آورید.» The standard deviation of a magnitude background is $0.655\sigma$. A reader who takes it subtracts 0.86σ² instead of 2σ². Corrected: «در ناحیه بدون سیگنال $\langle M^2\rangle=2\sigma^2$ است، پس $\sigma=\sqrt{\langle M^2\rangle/2}$. انحراف معیار تصویر اندازه در این ناحیه $0.655\,\sigma$ است و نباید به جای $\sigma$ گذاشته شود.» All other numbers of the lesson are right (own random numbers).

**U2 (UNCLEAR)** `_49-g-repeat.qmd:18` and `_49-h-answer.qmd:37`. The 20-pair limit of the smoothed chain (3.5) is a high draw: the chapter's own 200 pairs have s.d. 1.31, so a limit of 2.6. That is why only 2 % pass it. Add under the table of 200 pairs: «سهم ۷ و ۲ درصد به حدی بستگی دارد که از فقط ۲۰ جفت برآورد شده بود. از پراکندگی همین ۲۰۰ جفت، حد دو پردازش ۲٫۰ و ۲٫۶ درصد می‌شود. نتیجه ردیف نخست عوض نمی‌شود.»

**U3 (UNCLEAR)** `_49-f-learn.qmd:54-56`, can a network warn? The claim is supported by the experiment (my five networks: 60 to 63 % of wrong gel pixels above 0.9), but the reader is left with no warning at all, although a simple one works here. Add: «هشدار ساده‌تری هست: پیش از مرزکشی، روشنایی آب، نوفه و کنتراست تصویر را با بازه داده آموزش مقایسه کنید. تصویر ۱۰ درصد تیره‌تر همین جا پیدا می‌شود. این وارسی فقط تغییرهایی را می‌بیند که برای آن‌ها سنجه گذاشته‌اید.»

**U4 (UNCLEAR)** `_49-h-answer.qmd:58` (box on diagnosis) and `_49-l-today.qmd:20`. The limits for medical use are present but the reader who has a report in hand is not addressed. Add to the box: «هیچ حد یا رابطه این فصل را برای داوری درباره گزارش تصویربرداری خود یا دیگری به کار نبرید: حد تکرار آن دستگاه، آن نرم‌افزار و آن ناحیه را فقط همان مرکز می‌داند. پرسش را از پزشک بپرسید.»

## WISH

1. **Software version, 2026, low field.** Stockbridge et al., Aperture Neuro 6 (2026), doi 10.52294/001c.165475: 64 mT, 20 healthy adults, scanner software 8.8.1 against 9.0.0. Volumes shifted between versions by more than scan and rescan; the authors advise not to mix versions without adjustment. A better modern partner to the 2012 paper than anything in the lesson. Ready: «در سال ۲۰۲۶ همین اثر در یک دستگاه ۶۴ میلی‌تسلا دیده شد: با نسخه تازه نرم‌افزار دستگاه، بیشتر حجم‌ها کمتر گزارش شد و این جابه‌جایی از اختلاف دو اسکن پیاپی بزرگ‌تر بود. فقط دو نفر با هر دو نسخه اسکن شده بودند.»
2. **Computed pictures and volume bias.** European Radiology (2025/2026), doi 10.1007/s00330-025-12302-9: synthetic 3D T1 pictures overestimated most brain volumes (not hippocampus). It is the published counterpart of lesson d and tempers the 0.85 correlation at 0.064 T. Ready: «در مطالعه‌ای دیگر، تصویرهای ساخته‌شده با یادگیری ژرف بیشتر حجم‌های مغز را بیش از اندازه نشان دادند، هرچند حجم هیپوکامپ فرق آشکاری نداشت.»
3. **Dropped item.** The plan promises one sentence on differences between groups of people; it is not in the chapter. The cited MedSAM review has it. Ready: «همان مرور از دو مطالعه با ۱۷۵۷ نفر گزارش می‌کند که شاخص هم‌پوشانی میان گروه‌های سنی، جنسی و وزنی تا ۱۰ درصد فرق داشت [@zhang2026medsamreview].»
4. `maierhein2024metrics` also recommends a volume measure when volume matters (FP2.2), which is the chapter's own message. Add: «و اگر حجم مهم است، سنجه حجم نیز».
5. Preprint, 2025: FastSurfer and SynthSeg, up to 7 to 8 % volume variation in small regions in test and retest (arXiv:2504.15931, abstract). Supports the lesson on small objects.

## Sources opened

| Source | Read | Verdict |
|---|---|---|
| vannederpelt2023atrophy | full text, Table 4 | all numbers right; 4 of 6 programs above 1.35 % right |
| wittens2021interscanner | full page, Tables 4, 5 | numbers right; W4, M8 |
| barnes2009hippocampus | abstract | right |
| gronenschild2012freesurfer | article page | right |
| jung2025volumetry | abstract, results, conflict statement | right, three employees; the paper also gives mean differences (below 0.3 mL), so it is not only ICC |
| iglesias2023lowfield | abstract | right |
| guallart2026snraware | abstract page, version 3 | right |
| maierhein2024metrics | preprint text | right |
| greenspan2002interslice | abstract | right, with the condition of M4 |
| zhao2021smore, blau2018perception | abstract; Blau from memory | right |
| scheffler2002superresolution | record; content only through later papers | agrees; Peled and Yeshurun replied in the same issue (48:409) and, by a later paper, accepted the point |
| isensee2024revisited, akinci2025totalseg, mazurowski2023sam, ma2024medsam, zhang2026medsamreview, magg2026prompts | abstracts | right (0.1135 and 0.8650 are intersection over union) |
| totalseg_repo | README | M9 |
| tejani2024claim, isensee2021nnunet | record only | claim is general, no conflict |

## Checked and right
Surface 3912 mm² and 22.62 mL; shell table; all overlap bounds; the interval and its derivation; 1-D ≈ 3e/2R; derivation of $s^2/2r$; noise factor after smoothing; Rician table; five shifted stacks carry new data; studio tables, storage, night time and sign of gel 3 (-3.2 %); all six exercises and the worked examples.

## Not checked
- The trained noise-reducing network (last row of table 49.4): I did not train my own.
- The hand outline and its two volumes; the 200 of 200 separation (only that the data differ).
- Full text of Scheffler 2002, Dice 1945, Kirillov 2023 and Blau 2018 (last three from memory).
- The Springer site refused automated reading; van Nederpelt and Jung were read as open text at Europe PMC. I found no 2026 study of noise reduction and volume bias in repeated scans of the same people; my search was short.
- Pages were seen as overview sheets, not each page at full size.
