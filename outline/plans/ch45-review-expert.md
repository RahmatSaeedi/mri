# Chapter 45: expert review

**Counts:** WRONG 4, MISLEADING 7, UNCLEAR 3, WISH 3.
Own programs: `_render/review-ch45-expert/sim1.py` to `sim4.py` (nothing imported from the companion).
Files below are in `chapters/45/`.

## WRONG

**W1** `_45-h-bench.qmd`, «یک دستگاه واقعی».
Now: «خطای نقشه ساده در برش میانی ۸۰ هرتز و در ۷٫۵ سانتی‌متری مرکز ۵۰۰ هرتز بود. … این دو به حداکثر ۹ و ۲۲ هرتز رسید.»
Problem: the paragraph gives these as results of the real magnet. They are results of a **simulation** of a Shepp-Logan phantom. An error of a map can only be stated there because the true map is known. The 1500 Hz in the person was made by an external magnet fixed to the Faraday cage. The paper also shows that the model-based method did not leave the shading; the chapter leaves this out.
How I know: full text PMC8338849, Results, "Simulation experiments", Fig. 2a and 2b; Fig. 3b.
Corrected, from «خطای میدان در برش میانی» to the end of the paragraph:
«خطای میدان در برش میانی تا $\pm1200$ هرتز بود و پهنای باند ۱۵۶ هرتز بر پیکسل. خود نقشه میدان هم اعوجاج داشت، چون از همان تصویرهای اعوجاج‌دار ساخته شده بود. آن‌ها نخست این کار را شبیه‌سازی کردند، چون آنجا نقشه درست معلوم است. خطای نقشه ساده در برش میانی ۸۰ هرتز و در ۷٫۵ سانتی‌متری مرکز ۵۰۰ هرتز بود. وقتی تصویر و نقشه را چند بار پشت سر هم اصلاح کردند، این دو به حداکثر ۹ و ۲۲ هرتز رسید. سپس روش را روی فانتوم و سر یک انسان آزمودند. نقشه به دو تصویر نیاز دارد و زمان را دو برابر می‌کند. در خطای میدان حدود ۱۵۰۰ هرتز، که با آهنربایی اضافی ساخته بودند، پس از اصلاح با فاز مزدوج هنوز سایه‌ای در روشنایی مانده بود. بازسازی با مدل کامل میدان روشنایی یکنواخت‌تری داد (@sec-ch48).»
Change the row of `tbl-ch45-data` too: «$\pm1200$ هرتز، اندازه‌گیری؛ خطای نقشه‌ها از شبیه‌سازی همان مقاله».

**W2** `_45-k-spiral.qmd`, «هر پیکسل با فاز خودش». (Question 4)
Now: «آنجا همین روش اختلاف ۲۵ درصدی را به ۷۱ درصد رساند. اصلاح تصویر را بدتر کرد.» and the reason «همسایه‌های پیکسل هم تقریباً همان میدان را دارند».
Problem: the numbers are right, the lesson drawn is not. The sum @eq-ch45-conjugate puts signal in the right **place** and lacks the **density factor**. For a row-by-row echo-planar readout it is exactly $I(y+u)$, that is @eq-ch45-undo without $(1+du/dy)$. Where this factor nears zero the picture stays far too bright. So 71 % is a property of the simple sum used here, not of every correction with this map.
How I know, my own simulation of the chapter's head and sinus:

| Data | Zone | None | Conjugate phase | Times $(1+du/dy)$ |
|---|---|---|---|---|
| Echo-planar | front of the head | 40 % | 76 % | 15 % |
| Echo-planar | 30 mm round the sinus | 57 % | 110 % | 22 % |
| Spiral | 30 mm round the sinus | 25 % | 72 % | not a simple factor |

In the spiral the largest brightness in the zone is 2.92 where the truth has 1.03. The 15 % equals the chapter's own field-map result. Least squares on the spiral gave 14 % after 5 steps but 28 % after 20 to 30, so do not promise that it cures this case.
«آنجا» also sends the reader to the echo-planar data of lesson f, where the uncorrected error is 40 %; the 25 and 71 % belong to a spiral with the same field, within 30 mm of the sinus.
Corrected: «شرط آن این است که میدان با مکان آرام تغییر کند. فاز مزدوج سیگنال را به جای درست برمی‌گرداند، ولی روشنایی را اصلاح نمی‌کند: عاملی مانند $1+du/dy$ در @eq-ch45-undo در آن نیست. اگر میدان تند تغییر کند، جایی که سیگنال فشرده شده است پس از اصلاح هم بیش از اندازه روشن می‌ماند. ما همین مارپیچ را با میدان تند بالای سینوس‌های @sec-ch45-f-epi هم شبیه‌سازی کردیم. در فاصله ۳۰ میلی‌متری آن، این جمع ساده اختلاف را از ۲۵ به ۷۱ درصد رساند. این ضعف جمع ساده است، نه هر اصلاحی با نقشه میدان. بازسازی با مدل کامل میدان در @sec-ch48 می‌آید.»
Also correct the plan's row «conjugate phase "corrects" the field».

**W3** `_45-b-ghost.qmd`, «اصلاح». (Question 3)
Now: «دو یا سه سطر … این‌ها باید یکسان باشند. پس هر اختلاف فازی میان آن‌ها … همان خطاست».
Problem: they are not identical in a perfect machine. The lines are $T_L$ apart, and a field error turns the phase between them. With two lines this phase is taken for the odd-even error and the "correction" makes a ghost. This is why three lines are read.
How I know: true $\alpha=0$, $T_L=0.52$ ms. A field error of 50 Hz gives a false $\alpha=4.7^\circ$, ghost 8 %; 100 Hz gives $9.4^\circ$, ghost 16 %. With three lines (first and third averaged) it is 0. Chapter 15 also says two lines, but uses only the slope with $x$, which a uniform field does not change.
Corrected: «**اصلاح.** پیش از تصویر، سه سطر بدون کدگذاری فاز می‌خوانیم: رفت، برگشت، رفت. خطای میدان هم در فاصله دو سطر فاز را می‌چرخاند. در ۱۰۰ هرتز و $0.52$ میلی‌ثانیه این چرخش ۱۹ درجه است. اگر فقط دو سطر داشتیم، آن را به جای خطای زوج و فرد می‌گرفتیم و خود اصلاح شبحی ۱۶ درصدی می‌ساخت. میانگین فاز سطر اول و سوم، فاز میدان را در لحظه سطر دوم می‌دهد. اختلافی که پس از آن می‌ماند، چه ثابت و چه وابسته به $x$، خطای زوج و فرد است و از سطرهای تصویر کم می‌شود.» The rest of the paragraph stays.
The other parts of question 3 are right: $\pm\alpha$ is half the difference, 100° gives $\alpha=50^\circ$, picture 0.64, ghost 0.77; this agrees with chapters 15, 31 and 39.

**W4** `_45-z-closing.qmd`, exercise 7 and its answer.
Now: «تصویری دو لکه در فاصله نصف میدان دید از یک رگ دارد؛ یکی بالا و یکی پایین.»
Problem: impossible. $+\text{FOV}/2$ and $-\text{FOV}/2$ are the same pixel, as the chapter's own answer says («به هم می‌رسند»).
Corrected exercise: «تصویری یک لکه در فاصله نصف میدان دید از یک رگ دارد. همکارتان …»
Corrected answer: «… همین الگو را می‌سازد: دو شبح $+\text{FOV}/2$ و $-\text{FOV}/2$ روی یک پیکسل می‌افتند. $T_R$ را ۲۰ درصد تغییر دهید. شبح رگ به دو لکه تقسیم می‌شود که از هم دور می‌شوند. …»

## MISLEADING

**M1** `_45-j-answer.qmd`, `tbl-ch45-power`. (Question 2)
Now: «۲۱ جفت … عوض کردن دو راستا: 20 … تکرار بدون تغییر: 6».
Problem: two of the seven causes, foreign wave and spark, never make a round spot. The reader has just learned that they make a line and stripes, so the first picture already excludes them. Eleven of the 21 pairs contain one of them and inflate every row. "Repeat" gets 6 only because the spark is assumed absent the second time. The table also assumes one cause at a time, at full strength, and a field error of exactly 434 Hz.
How I know: counted from the printed signatures. For the five causes that can make a spot (10 pairs): swap 9, wide field of view 7, bandwidth 6, reversed gradient 6, $T_R$ 4, fat pulse 4, repeat 0. Swap and fat pulse together: 10. The conclusion survives.
Corrected: «برنامه همراه پنج علت را در نظر گرفت که می‌توانند لکه‌ای گرد بسازند: جزء واقعی، شبح رگ، چربی، خطای میدان ۴۳۴ هرتزی و تاخوردگی. موج بیگانه و جرقه خط و نوار می‌سازند و تصویر نخست آن‌ها را کنار می‌گذارد. از این پنج، ۱۰ جفت می‌توان ساخت. فرض کرده‌ایم هر لکه فقط یک علت دارد.» Then the counts above; «همان ۲۰ جفت» becomes «همان ۹ جفت» and «هر ۲۱ جفت» becomes «هر ۱۰ جفت».

**M2** `_45-j-answer.qmd`, «پس $A$ جزئی واقعی در همان جاست.» (Question 1)
Problem: the tests examine only the two directions in the picture. Causes that follow neither axis nor $T_R$ nor bandwidth stay open: signal from beside the slice, brightness of the coils or of $B_1$, gradient non-linearity. Lesson e itself says that the fat slice is 2.2 mm away and «این خطا را در خود تصویر نمی‌بینید», so $C$ is not proved to lie in this slice.
Corrected: «پس $A$ جزئی واقعی است و در صفحه تصویر در همان جاست. …» and after the three answers: «این آزمایش‌ها فقط دو راستای صفحه را می‌سنجند. جابه‌جایی در راستای برش، ناخطی بودن گرادیان و نایکنواختی سیم‌پیچ با هیچ‌کدام عوض نمی‌شوند. برای برش $C$، که چربی است، ممکن است چند میلی‌متر بالاتر یا پایین‌تر باشد (@sec-ch45-e-readout). در این تمرین فهرست مریم پاسخ را تأیید می‌کند؛ در تصویر واقعی چنین فهرستی نیست.»

**M3** `_45-b-ghost.qmd` and `_45-j-answer.qmd`: only 2D is described. (Question 2)
Problem: $d=f_mT_R\,\text{FOV}$ holds if neighbouring lines are $T_R$ apart. In 3D there are two phase-encoding directions, and the ghost follows the time between steps in each.
How I know: 128 lines by 32 partitions, $T_R=10$ ms, 1 Hz. Partitions as the inner loop: ghosts 41 pixels away along $y$. Lines as the inner loop: 9 partitions away along $z$ and 1 pixel along $y$. In the second case swapping the two in-plane axes does not do what the text says.
Add after `tbl-ch45-ghost`: «در تصویر سه‌بعدی دو راستای کدگذاری فاز هست. در @eq-ch45-ghost به جای $T_R$ فاصله زمانی دو گام پیاپی در همان راستا را بگذارید. ممکن است شبح در راستای برش‌ها بیفتد. آنگاه عوض کردن دو راستای صفحه به تنهایی آزمایش خوبی نیست.»

**M4** End of `_45-g-added.qmd`: «آنجا بزرگ‌ترین خطا از خود آهنربا می‌آید.» (Question 6)
Problem: true only behind a shield. Published work on 47 to 80 mT machines names radio interference as a main problem outside a shielded room [@srinivas2022editer, abstract; Parsa 2023, doi 10.1016/j.jmr.2022.107355, abstract]. Chapters 34 and 36 of this book say the same of our bench. Lesson h never mentions it. The Leiden machine also needed a correction for gradient non-linearity in one direction (O'Reilly 2021, abstract).
Corrected: «هادی می‌داند کجا را بگردد. دستگاه رومیزی اتاق محافظ ندارد، پس موج بیگانه آنجا نخستین چیزی است که باید وارسی شود [@srinivas2022editer]. وقتی تداخل مهار شد، بزرگ‌ترین خطای جای سیگنال از خود آهنربا می‌آید. مریم این خطا را بررسی می‌کند.»

**M5** `_45-h-bench.qmd`: «اگر خطای میدان از خطای نقشه خیلی بزرگ‌تر نیست، اصلاح نکنید.»
Problem: the harm comes from the raw pixel-to-pixel noise. The sentence tells the reader to smooth, but then judges by the unsmoothed error.
How I know: own simulation with a smooth 31 Hz field at 78 Hz/pixel: no correction 4 %, raw map 15 %, map smoothed with a width (sigma) of 2 pixels 3 %.
Corrected: «پس نقشه را پیش از کاربرد هموار کنید. اگر خطایی که پس از هموار کردن در نقشه می‌ماند با خطای میدان قابل مقایسه است، اصلاح نکنید.» The same in «ایده اصلی»: «اگر خطای نقشه هموارشده …».

**M6** `_45-f-epi.qmd`: «پس کم کردن خطا پیش از ثبت داده بسیار بیشتر از اصلاح پس از آن اثر داشت.»
Problem: the price is missing. One line in three means at least $\sqrt3$ less signal to noise, more with the coil geometry (chapter 18), and the simulation has no noise.
Add: «بهای آن نوفه است: با یک‌سوم داده، نسبت سیگنال به نوفه دست‌کم $\sqrt3$ برابر کمتر می‌شود (@sec-ch18). این شبیه‌سازی نوفه ندارد.»

**M7** Citations that say more than the abstract. (Question 8)
- [@noll1991homogeneity] after «میدان با مکان آرام تغییر کند»: the abstract has no such condition. Move the citation to the sentence that says a field error blurs a spiral; the abstract says exactly this.
- [@jezzard1995distortion] after «در میزان کشیدگی ضرب می‌کنیم»: the abstract speaks of moving pixels with a field map, not of the intensity factor. Put the citation after «از جای جابه‌جاشده برمی‌داریم»; the factor is derived in the chapter.
- [@spieker2024motion]: the abstract says only "at several stages of the reconstruction process". Write «در مرور اشپیکر و همکاران، این روش‌ها در مرحله‌های گوناگون بازسازی به کار رفته‌اند».

The others (Wood, Bailes, Andre, Pipe, Odille, Zaitsev, Andersson, Antun, Man) stay inside their abstracts.

## UNCLEAR

**U1** `_45-d-move.qmd`: «اکوی راهنما مرکز فضای $k$ را در هر برانگیزش می‌خواند و جابه‌جایی را می‌دهد (@sec-ch17)». The centre point alone gives no displacement, and chapter 17 uses the navigator for phase. Corrected: «**اکوی راهنما** در هر برانگیزش خطی از مرکز فضای $k$ را می‌خواند. جابه‌جایی جسم در راستای این خط، شیب فاز آن را عوض می‌کند. در @sec-ch17 همین خوانش برای اصلاح فاز به کار رفت.»

**U2** Answer 1 of lesson j: «اگر $f_mT_R$ به اندازه یک عدد صحیح تغییر کرده باشد». There is a second case: ghosts stand on both sides, so the pair also stays if the **sum** of the two values is an integer. For 120 and 150 ms this is 3.7 Hz (0.444 and 0.556 cycle). Add: «یا اگر جمع دو مقدار $f_mT_R$ عددی صحیح باشد، چون شبح‌ها در دو سوی رگ‌اند».

**U3** `_45-f-epi.qmd`, metal paragraph. (Question 9) Nothing in the chapter permits scanning a person with metal and nothing reads as diagnosis; the two closing sentences about the radiologist are good. The metal paragraph speaks only of image quality. Add: «اینکه کسی با ایمپلنت می‌تواند وارد اتاق آهنربا شود پرسشی ایمنی است و کیفیت تصویر پاسخ آن نیست.»

## WISH

**S1** (Question 5) Three patterns are missing in `tbl-ch45-causes`; one row each is enough:
- «روشنایی آرام و نایکنواخت در همه تصویر | حساسیت سیم‌پیچ یا نایکنواختی $B_1$ (@sec-ch33) | نقشه $B_1$، سیم‌پیچ دیگر»
- «زمینه روشن و تضاد کم، با شکل جسم | بریده شدن بزرگ‌ترین نمونه‌ها در مبدل (@sec-ch36) | بهره گیرنده کمتر»
- «خم شدن خط‌های راست دور از مرکز | ناخطی بودن گرادیان (@sec-ch15) | پهنای باند: تغییری نمی‌کند»

**S2** Drift of the bench magnet is absent, though chapter 26 gives 2555 Hz per degree and a measured 160 Hz in 12 minutes. In my simulation 160 Hz during a spin-echo scan at 312 Hz/pixel changes the picture by 1 %, and 800 Hz by 9 %. One sentence in «آنچه این محاسبه ندارد» is enough: «**میدان با دما رانش دارد.** ۱۶۰ هرتز رانش در یک تصویربرداری، با ۳۱۲ هرتز بر پیکسل، نیم پیکسل جابه‌جایی است (@sec-ch26). پیش از هر تصویر بسامد مرکزی را دوباره تنظیم کنید.»

**S3** Real pulse waves are not a cosine. A second harmonic of 0.25 puts another spot of 0.11 at $y=+27$ mm, above $B$. One sentence in lesson b would prepare the reader: «موج واقعی ضربان سینوسی نیست و شبح‌های ضعیف‌تری در $2d$ و $3d$ هم دارد.»

## Checked and right

- **Puzzle:** 30.7, 38.4 and 42.2 mm; fat 8.7 and 2.2 mm, towards negative $x$; wrap at 700 ms; arms at $\mp146$ mm; 233 lines. With 3.5 ppm (phantom at room temperature) fat is at 447 Hz and 8.9 mm. The scene is a body, so 434 Hz is right.
- **Would it look like this?** Yes. With beat-to-beat scatter of 2 or 5 % the mean brightness of $B$ stays 0.77, and with 10 % it is 0.76.
- **Rival causes:** the second harmonic lands elsewhere; a spike makes stripes; folding is excluded by the swap. Inflow is one way for the vessel signal to vary and does not change the answer. I did not simulate a stimulated echo.
- **Two routes (question 7):** my own programs gave the echo-planar 40 and 15 %, the spiral 25 and 72 %, the widths 1.21, 1.22 and 1.41, the gates 2.3 and 4.9. The bench trend was confirmed with another smooth field, not with the magnet's map.
- By hand: tables of lessons b, e and the triggering table, all worked examples and exercises except 7, derivations 1 to 5, signs of all displacement and phase formulas, the concomitant fields.

## Not checked

- Full texts, except Koolstra; the other twelve sources only as abstracts.
- The numbers of lesson d (rotation), the breathing pictures and `tbl-ch45-rest` were read in the program, not recalculated.
- `tbl-ch45-few` and the bench percentages with the real field maps of chapters 26 and 27.
- That three-line reference, the harm of unsmoothed maps and the $\sqrt3$ price are usual practice is from memory; the numbers beside them are calculated.
- I looked closely at printed pages 7 and 33 and at overview sheets of pages 19 to 42. Old text: only headings and inventory compared, not every sentence.
