# Chapter 17: review of the subject expert

Counts: **WRONG 3, MISLEADING 8, UNCLEAR 5, WISH 4.** Own programs in `_render/review-ch17-expert/` (`a_t1.py` isochromats with RF spoiling, `b_rest.py`, `c_mrf_qsm.py`; nothing imported from the companion).
Every number I recalculated agrees with the print (list at the end). The faults are in what numbers and sources are said to mean. Files are in `chapters/17/`.

## WRONG

**W1 (WRONG)** `_17-c-angles.qmd`, paragraph before the key idea. Now: «این داستان در داده واقعی هم دیده شده است. مقایسه‌ای در سال ۲۰۱۵ نشان داد $T_1$ منتشرشده … از ۶۹۰ تا ۱۱۰۰ … است و خطای $B_1$ و مغناطش عرضی بخش بزرگی از اختلاف روش‌ها را توضیح می‌دهد».
Problem: in the source the two-angle method gives a **higher** T1 than inversion recovery; in our story it gives a lower one. And the source says the two errors "could account for" the differences, not that they explain a large part.
How I know: abstract of @stikov2015t1: "variable flip angle overestimating the inversion recovery T1 values", "could account for the observed differences".
Paste: «اختلاف روش‌ها در داده واقعی هم دیده شده است. $T_1$ منتشرشده ماده سفید در ۳ تسلا از ۶۹۰ تا ۱۱۰۰ میلی‌ثانیه است. در مقایسه‌ای روی ده فرد سالم، روش زاویه چرخش متغیر عددی **بزرگ‌تر** از وارونگی داد، برخلاف مثال ما. شبیه‌سازی همان پژوهش نشان داد که نقشه نادرست $B_1$ و مغناطش عرضی باقی‌مانده می‌توانند چنین اختلافی بسازند [@stikov2015t1]. جهت خطا به این بستگی دارد که زاویه واقعی کمتر از اسمی باشد یا بیشتر.»

**W2 (WRONG)** `_17-j-answer.qmd`, «سند توافقی دیفیوژن، تغییر ضریب ظاهری **مغز** را در یک فرد فقط وقتی واقعی می‌شمارد که از حدود ۸ درصد بیشتر باشد».
Problem: the 8 % is for **lesions** in the brain, on the same scanner and protocol; studies of healthy volunteers were excluded. It is the proposed update; the claim of the profile in force is 11 %.
How I know: full text of @qiba2024adc (PMC11537247): "excluding studies with healthy volunteers for brain", "for brain (from 11% to 8%)", "when the same MRI scanner and protocol is used".
Paste: «برای دیفیوژن، سند QIBA حد تغییر واقعی را فقط برای **ضایعه** مغزی و با همان دستگاه و همان تنظیم‌ها داده است: ۱۱ درصد، و در بازنگری پیشنهادی سال ۲۰۲۴، ۸ درصد [@qiba2024adc]. این حد را نمی‌توان برای بافت سالم یا مقایسه دو دستگاه به کار برد.»
The same limit in `outline/facts/physics-clinical.md`, section 6, needs the same correction (coordinator).

**W3 (WRONG)** `_17-i-spectrum.qmd`, «پهنای پایه خط آب از خود متابولیت‌ها بزرگ‌تر است», and answer 1 of this lesson «پایه خط آب از خط متابولیت‌ها بزرگ‌تر است و آن‌ها را می‌پوشاند».
Problem: a width is compared with a molecule, and the reason fails for the chapter's own case. With the chapter's 6 Hz Lorentzian lines the water tail at NAA (340 Hz away) is $0.8\times10^{-4}$ of the water peak, NAA is $3.9\times10^{-4}$: five times larger than the tail.

| line width (Hz) | tail at NAA ($10^{-4}$) | NAA | tail at creatine | creatine |
|---|---|---|---|---|
| 6 | 0.8 | 3.9 | 2.0 | 1.9 |
| 10 | 2.2 | 3.9 | 5.6 | 1.9 |
| 20 | 8.7 | 3.9 | 22 | 1.9 |

The metabolites ride on a sloping base near the water; the other reasons are the non-Lorentzian foot of a real line, side bands from vibrating gradients and the range of the receiver (from memory).
Paste (text): «نخست، سیگنال آب هزاران برابر است. دامنه خط آب تا بسامد متابولیت‌ها کشیده می‌شود: اگر پهنای خط ۱۰ هرتز باشد، ارتفاع آن در جای کراتین سه برابر خود کراتین است. نوسان کوچکی در سیگنال آب، مثلاً از لرزش گرادیان، نیز قله‌های دروغین می‌سازد.»
Paste (answer 1): «دامنه خط آب در جای بعضی متابولیت‌ها از خود آن‌ها بلندتر است و خطای کوچکی در سیگنال آب نیز از سیگنال آن‌ها بزرگ‌تر می‌شود.»

## MISLEADING

**M1 (MISLEADING), opening answer, T1** `_17-j-answer.qmd` («پس از اصلاح … به ۸۴۰ می‌رسد … **اختلاف از دستگاه و مدل بود**»), `_17-c-angles.qmd`, summary.
My own simulation confirms 679, 709, 877 and 840. But the return to exactly 840 is **circular**: the same pulse train with the same T2 = 70 made the data and the table. What is not circular is the B1 map (709 to 877), because the angle is measured separately. With other plausible inputs:

| input of the correction | corrected T1 (ms) |
|---|---|
| table with T2 = 50 / 70 / 90 | 853 / 840 / 829 |
| B1 map reads 0.87 / 0.90 / 0.93 | 899 / 840 / 787 |

So 0.90 with an error of 3 % leaves 790 to 900: the cause is supported, the value 840 is not proven. The chapter admits the shared model only in the tools section. It also changes two things at once, against its own rule; the clean test is the inversion method in hospital B.
Paste after «به ۸۴۰ می‌رسد»: «بازگشت دقیق به ۸۴۰ در این مثال تعجبی ندارد، چون داده و جدول اصلاح را با یک مدل و یک $T_2$ ساخته‌ایم. در عمل، اگر نقشه $B_1$ سه‌صدم خطا داشته باشد، نتیجه میان ۷۹۰ و ۹۰۰ است، و اگر در جدول $T_2$ را ۵۰ یا ۹۰ بگیریم، ۸۵۳ یا ۸۲۹. پس بیمارستان «ب» آزمون مستقلی هم انجام می‌دهد: روش وارونگی را روی همان داوطلب اجرا می‌کند. فقط اگر آن هم نزدیک ۸۴۰ باشد، نتیجه می‌گیریم که اختلاف از زاویه و مدل بوده است.»

**M2 (MISLEADING), opening answer, flow** `_17-j-answer.qmd` («تغییر ۲۰ درصدی … از هر دو حد بزرگ‌تر است … فقط آزمایش یک‌روزه … قانع‌کننده بود»).
(a) The repeat is two hours later, but the text compares with "one session" and "one week". The source has the right interval: **1 hour, 5.5 %**, limit $1.96\times5.5=10.8$ %. (Table 1 of @chen2011asl. Its definition is indeed the deviation of the difference, so 1.96 is right; if one used the usual 2.77 the limits would be 9.7, 15.2 and 23.5 %, and 20 % still passes at one hour.)
(b) Before and after coffee also differ in time of day, lunch, rest and position. One pair cannot separate them. @vidyasagar2013caffeine used a placebo on another day; the 20 % is an average of 20 men, not a prediction for one person.
Conclusion: 20 % is larger than the noise of repetition; "coffee" is supported only with a control day. The second leg (hospital B gives 60 without coffee) does exclude labelling efficiency 0.68 and should be said to do so.
Paste (replace the sentences on the limits): «… در یک جلسه ۳٫۵ درصد میانگین، پس از یک ساعت ۵٫۵ و پس از یک هفته ۸٫۵ درصد بود [@chen2011asl]. ضرب در ۱٫۹۶، حد ۹۵ درصد را می‌دهد: ۶٫۹، ۱۰٫۸ و ۱۶٫۷ درصد.» and «دو اندازه‌گیری ما دو ساعت فاصله دارند، پس حد نزدیک‌تر ۱۰٫۸ درصد است و تغییر ۲۰ درصدی از آن بزرگ‌تر است.»
Paste (experiment): «بیمارستان «الف» در یک روز، پیش از قهوه و دو ساعت پس از آن اندازه می‌گیرد: ۶۰ و ۴۸. ساعت روز، غذا و جای سر هم در این دو ساعت عوض شده‌اند. پس روز دیگری همان دو اندازه‌گیری را با قهوه بدون کافئین تکرار می‌کند: ۶۰ و ۶۰. بیمارستان «ب» نیز بدون قهوه ۶۰ می‌گیرد، پس کارایی نشان‌گذاری آن کمتر نبوده است.»
Change the middle box of `diagrams/ch17-answer.tex` accordingly.

**M3 (MISLEADING)** `_17-j-answer.qmd`, T1 challenge: only the phantom (6.1 and 2.9 %) is given in a lesson about a person. The same abstract gives humans: genu 5.9 and 3.2 %, **cortex 16 and 6.9 %**.
Paste after «۲٫۹ درصد بود»: «در مغز، این دو عدد در بخشی از ماده سفید ۵٫۹ و ۳٫۲ درصد و در قشر ۱۶ و ۶٫۹ درصد شد [@boudreau2024t1].»

**M4 (MISLEADING)** `_17-d-diffusion.qmd` and `_17-j-answer.qmd`: noise can imitate the kurtosis result. Without any kurtosis, D = 0.70 and magnitude images with $\mathrm{SNR}_0\approx6$ give 0.59 at b = 2000 (own calculation, 0.66 at b = 1000). The water phantom would not show it if its SNR was higher. The scene excludes noise, but the reader will copy the reasoning.
Paste after the experiment on diffusion: «یک علت دیگر هم باید کنار گذاشته شود: در تصویر اندازه با $\mathrm{SNR}_0$ حدود ۶، نوفه به تنهایی ۰٫۷۰ را در $b=2000$ به ۰٫۵۹ می‌رساند. در اینجا نوفه نداریم؛ در عمل، سیگنال به نوفه تصویر $b=2000$ را گزارش کنید.»

**M5 (MISLEADING)** `_17-h-bold.qmd`, «اگر آستانه را بر تعداد آزمون‌ها تقسیم کنیم، احتمال حتی یک مثبت کاذب کمتر از ۵ درصد می‌شود». The threshold of this paragraph is 0.001; dividing it gives 0.1 %, not 5 %. The number divided is 0.05.
Paste: «اگر به جای ۰٫۰۰۱، آستانه را ۰٫۰۵ تقسیم بر تعداد آزمون‌ها بگیریم، یعنی $5\times10^{-7}$، احتمال حتی یک مثبت کاذب در همه مغز حداکثر ۵ درصد می‌شود، ولی اثرهای ضعیف‌تر از دست می‌روند (@fig-ch17-tests).»
Next paragraph: say that @eklund2016 found the fault in tests of **clusters**; the tests of single voxels were conservative.

**M6 (MISLEADING)** `_17-j-answer.qmd`, bench table, BOLD «حدود 0.08 درصد». It takes the change as **proportional** to the field and $T_E=47$ ms, neither of which is printed. A straight line through the three measured values (0.51, 0.98, 2.55 at 1.5, 3, 7 T) reaches zero at about 0.25 T, so the data do not fix a value at 50 mT; with a longer $T_E$ of 90 ms the proportional rule gives 0.15 %. "No" is right; the figure is only an order of magnitude.
Paste: «با فرض تناسب با میدان و $T_E=47$ میلی‌ثانیه، حدود ۰٫۱ درصد؛ فقط مرتبه بزرگی، زیرا کمتر از ۱٫۵ تسلا اندازه‌گیری نشده است» and add "in this study" («در آن مطالعه»).

**M7 (MISLEADING)** `_17-g-perfusion.qmd`. (a) The $\mathrm{SNR}$ argument counts only thermal noise. A breath that changes static tissue by 1 % is larger than the whole 0.7 % difference; this is why the 2015 paper asks for **background suppression**, which the chapter never names (it is in our facts file). (b) $\lambda=0.9$ is an average of the brain; 0.98 for grey matter (from memory) raises 60 to 65, so it belongs to the assumed constants. (c) The chapter gives only the paper of 2015; the study group published recommendations for several delays in 2024 (`woods2024asl`, already in the bib; opened: 3 T, delays fitted together with arrival time).
Paste (a), after the 36 pairs: «این حساب فقط نوفه گرمایی را دارد. تغییر یک‌درصدی بافت ساکن بر اثر تنفس یا حرکت، از خود تفاضل بزرگ‌تر است. به همین دلیل با چند پالس وارونگی سیگنال بافت ساکن را پیش از خواندن نزدیک صفر می‌کنند: **سرکوب زمینه** ([background suppression]{.ltr}).»
Paste (c), after «چند تأخیر متفاوت، زمان رسیدن را هم مجهول می‌گیرد»: «توصیه‌نامه سال ۲۰۲۴ همین روش را برای ۳ تسلا شرح می‌دهد [@woods2024asl].»
Paste (b), in key idea: «کارایی نشان‌گذاری، $T_1$ خون، نسبت آب بافت به خون و زمان رسیدن فرض شده‌اند.»

**M8 (MISLEADING)** `_17-g-perfusion.qmd`, contrast passage: an injected drug appears with no word on its risk and no link; and $\mathrm{CBF}$ by this way needs an intact vessel wall. In a leaking vessel $T_1$ shortening hides part of the signal loss.
The plan says "DCE, Tofts: named in g". It is **not** there: only «نفوذپذیری رگ» in the scope section. Old lines 582 to 597 are lost, and Ch 74 uses dynamic contrast.
Paste: «عامل کنتراست دارو است و خطرها و محدودیت‌های آن در @sec-ch16-l-agent آمده است.» and «اگر عامل از رگ به بافت نشت کند، فرض این معادله برقرار نیست. اندازه‌گیری همین نشت با تصویرهای پی‌درپی $T_1$ روش دیگری است ([dynamic contrast-enhanced MRI، DCE]{.ltr}) که مدل خود را لازم دارد.»

## UNCLEAR

**U1** Data table and A-706: «$T_2$ لاکتات ۲۴۰ میلی‌ثانیه فرض». It now has a source: 246 ± 20 ms in 18 patients with glioma at 3 T, PRESS (ISMRM 2014, abstract 2948, opened). Paste: «۲۴۰ میلی‌ثانیه؛ نزدیک ۲۴۶ ± ۲۰ که در تومور مغز در ۳ تسلا اندازه گرفته‌اند؛ برای مغز سالم مقداری نیافتیم». With 150 or 350 ms the drawn peak would be 0.70 or 1.21 times as high; the conclusion stays.

**U2** `_17-e-tensor.qmd`, «در ۶۳ تا ۹۰ درصد وکسل‌های ماده سفید»: these are two algorithms on the same data (63 % and about 90 %), not a range. Paste: «مطالعه‌ای با دو روش محاسبه، در ۶۳ و حدود ۹۰ درصد وکسل‌های ماده سفید بیش از یک راستا یافت».

**U3** «پیچش»، «می‌پیچانیم» for convolution in g, h, l. The settled word is «کانولوشن» (`outline/decisions.md`, section 2). Write «کانولوشن پاسخ بافت با …»، «کانولوشن برنامه کار و استراحت با پاسخ خونی را حساب می‌کنیم».

**U4** Two citations carry more than was read. (a) @pierpaoli1996: the abstract gives the trace 2100, that is 0.70, but **no b value**; «تا $b=1000$ مقدار ۰٫۷۰ در …» is not supported by it. Write «میانگین ۰٫۷۰ از @pierpaoli1996؛ نسبت دادن آن به $b=1000$ فرض ماست». (b) @preibisch2009 has its own correction algorithm and finds **50 degrees** stable, while most steps err; it is no source for "a table for 117 gives 840". Write «اصلاح مشابهی در [@preibisch2009] آمده است؛ آن پژوهش گام ۵۰ درجه را پیشنهاد می‌کند».

**U5** Typed-in values in `companion/ch17/quantify.py` that have an owner: inversion quality 0.95 (`clinic_inversion_quality`, Ch 16) and phase step 117 (`rf_spoil_increment`, Ch 16) are published and should be read by name. T1, T2, T2* and blood T1 (840, 70, 1330, 47, 1650) agree with Ch 12 and Ch 16, but neither publishes them, so they are typed in three programs: Ch 12 should publish them (coordinator).

## WISH

**H1 Handover.** Missing for later chapters: kurtosis 1.0 (only D is published, so nobody can rebuild 0.59); ASL constants (0.85, 0.9, 1.65 s, 1.8 s, 1.8 s); bench b = 420 s/mm²; EPI shift 0.71 pixel for 0.5 µT (45, 48); lines and T2 of the metabolites (74); share of the first 5 singular vectors 0.99978 (46).
**H2 Ch 46 and 47.** `ch17-coverage.yml` item x10 says "singular vectors" are covered in lesson k. They are **not** in the text, only in `k_fingerprint.txt`. Old Ch 46 builds its low-rank series on "quantitative MRI (Ch 17)". Paste in k, after the 7790 entries: «این ۷۷۹۰ سیگنال بسیار به هم شبیه‌اند: پنج بردار تکین نخست (@sec-ch03) بیش از ۹۹٫۹ درصد انرژی همه آن‌ها را در خود دارند. @sec-ch46 از همین ویژگی برای بازسازی استفاده می‌کند.»
**H3 Ch 74** needs: a bright diffusion image can come from a long $T_2$. One sentence in d: «تصویر $b=1000$ به تنهایی نقشه دیفیوژن نیست: وکسلی با $T_2$ بلند هم در آن روشن است. فقط نسبت دو تصویر $T_2$ را حذف می‌کند.» Ch 44 and 48 need only the EPI figures of lesson f.
**H4 Unused rows** added to `references/refs.bib` with this chapter and cited by no chapter: `deoni2003despot`, `addicott2009caffeine`, `nilsson2017diameter`, `miller2003navigator`, `ogawa1990bold`, `handwerker2004hrf`, `near2021mrs`, `jiang2017fingerprint`, `weingartner2022`, `zhou2003apt`, `ametepe2026` (11). Worth citing: `ogawa1990bold` (BOLD), `handwerker2004hrf` (response differs between persons, now without a source), `miller2003navigator` (navigator), `addicott2009caffeine` (250 mg, 27 %: a second value beside 20 %). Delete the rest or use them.

## Answers to the ten points

1. See M1, M2, M4. Diffusion: two hospitals measuring both b values does justify "definition, not machine".
2. T1, T2, T2* agree with the shared table. 1800/1800/2000 ms, 0.85, 0.9, 1650 agree with our facts file for the 2015 paper; I could not open its full text myself.
3. QMIC: formed 2025 as successor of QIBA, confirmed on its home page; its documents are now called "Technical Guidelines". Limits: W2, M2, M3.
4. BOLD physiology is right. 0.98 is right. 70 teams, 20 groups, 18 submissions are right. The factor 2.3 holds for long blocks as the text says; for the 20 s blocks of the scene with an image every 2 s I get 1.9 and t = 4.0.
5. Referencing, inversion at 1/J, 4 % per ppm, semi-LASER and editing are right. Water suppression: W3.
6. See M8.
7. No sentence gives medical advice. The coffee sentence describes; it does not advise. Leave «قهوه» out of any instruction to the reader. Example 3 uses 2.3 s for a person of 75; the 2015 paper says 2.0: add «این مقدار فقط برای مثال است».
8. See U5. Chapters 12 and 16 agree in every value I compared; the half width of 21 Hz is that of Ch 12.
9. See H1 to H3. 10. See H4.

## Recalculated by my own route, all agree

T2 with noise floor (71, 81, 108, 143); inversion (580, 559, 809, 814, 107 min); two angles (679, 709, 877, 840); b 1069 and 420; 0.70, 0.59, 0.65; error table; 0.44; TE 61 and 16; tensor MD, FA 0.64, 0.80 and noise FA 0.25; 6.42 rad, 37 degrees, 7.8, factor 3000; flow 5.9; all of the ASL table and example 3; BOLD 2.9 %, 92 %; NAA 1/2600, 65, 19.5, creatine factor 3.1; exercises 2, 3, 5, 6, 7; fingerprint table (7790 entries; 844/69, 820/80, 4165/219; similarity of the last row 0.988 against 0.989); susceptibility (0.091, 0.081, errors 0.031 and 0.009).

## Not checked

- Only abstracts read: Stikov, Boudreau, Marques, Preibisch, Vidyasagar, Pierpaoli, Jeurissen, Maier-Hein, Logothetis, van der Zwaag, Eklund, Gasparovic, Zaaraoui, Buonincontri, O'Reilly, Stupic, Malyarenko, Jones, Jensen, Chen 2021. Full text searched: Chen 2011, Lätt, Boss, Wilson, Bissell, Woods.
- Not opened: Alsop full text, Ostergaard 1996, Ma 2013, Basser 1994, Botvinik (author list only), the numbers "22 in 14 minutes" of mrx2026 (not in the part of the abstract I saw).
- From memory: grey matter partition coefficient 0.98, side bands of the water line, leakage in contrast passage.
- The SNR of 150 for NAA, the FA 0.44 of the crossing, the three-orientation result, the random maps of the BOLD figures and the noisy fingerprint trials were read in the program, not recalculated. Pages were seen as contact sheets, not one by one.
