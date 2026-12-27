# Chapter 59, expert review (2026-12-24)

Counts: WRONG 2, MISLEADING 6, UNCLEAR 7, WISH 3. The arithmetic is sound: every number I recalculated agrees within sampling scatter. The faults are in what the numbers are said to mean, and in two source claims.
My programs (nothing imported from the companion): `_render/review-ch59-expert/scripts/` `rebuild.py`, `sheet.py`, `small.py`. Sources as opened: `_render/review-ch59-expert/dl/`.

## Answers to the special questions

**1. Puzzle.** Rebuilt with k-space by a direct Fourier sum, other seeds, own filter code.

| | book | mine |
|---|---|---|
| ratio A / B | 24.5 / 237 | 24.1 / 241 to 249 |
| edge A / B, mm | 1.7 / 1.2 | 1.67 / 1.23 |
| PIU A / B / A corrected | 83.5 / 98.2 / 96.8 | 83.5 / 98.1 / 96.5 |
| discs found A / B, % | 98 / 13 | 98 / 12 to 15 |

*Observer:* the conclusion does not hang on it. With false alarms in 1 / 5 / 20 / 50 % of empty pictures, A corrected finds 95 / 97 / 100 / 100 %, B 3 / 12 / 25 / 33 %. At a known place d' is 5.9 against 1.7.

*Threshold of B:* the conclusion hangs on it strongly. 0.25 is 6.2 times the noise.

| step (in noise units) | 0.08 (2) | 0.10 (2.5) | 0.12 (3) | 0.15 (3.8) | 0.18 (4.5) | 0.20 (5) | 0.22 (5.5) | 0.25 (6.2) | 0.30 (7.5) |
|---|---|---|---|---|---|---|---|---|---|
| ratio | 58 | 85 | 128 | 200 | 240 | 241 | 244 | 249 | 247 |
| found, % | 95 | 96 | 87 | 82 | 77 | 50 | 32 | 15 | 5 |

From 0.18 to 0.30 the ratio stays at 240 to 250 while the discs fall from 77 to 5 %. The window matters too: 5 x 5 with step 0.25 gives ratio 123 and 87 %.

*Other filters on the same data* (brightness corrected, my settings):

| filter | ratio | edge, mm | PIU | found, % |
|---|---|---|---|---|
| bilateral, range 0.20 | 194 | 1.25 | 97.9 | 93 |
| non-local means, 0.06 | 194 | 1.74 | 97.9 | 94 |
| total variation, 0.04 | 288 | 1.75 | 97.9 | 98 |
| total variation, 0.12 (strong) | 795 | not run | not run | 45 |

So B is a legitimate model of ONE failure, an edge-preserving filter set far too strong, but not of edge-preserving or learned filters in general. The text says this too weakly, and only in the closing sections: see M1.

**2. Model observer.** Defined correctly (disc mean minus ring mean, 9 and 72 pixels, maximum over places, limit from empty pictures). A and B are compared on equal terms, because each has its own limit at 5 % of empty pictures. Human readers: the text rightly says that the program is not an eye. Direct evidence exists and is missing: four human observers in Herman et al., see X1. I found no human-reader study of the ACR phantom with a learned MRI reconstruction; my search was short.

**3. Overlap with chapter 46.** Repeated: detection limit from empty pictures; depth ratio that changes with depth; «a deep disc says nothing about a shallow one»; smaller total error or noise with a lost disc. New: a whole sheet passes; the high-contrast edge as the trap; the limit 20 with its hidden conditions; forced choice; rule before data; the decision. Cuts: see U7.

**4. Formulas.** Two-image ratio, slanted edge, reversed readout, PIU, mean squares: right. Checked: 1.78 mm edge of a band-limited step (book 1.7), Hann 3.9 (book 4.2 from the slot), ghost table exact, scatter 0.00035, half of the ghost hidden (49 %), PIU 86.6 / 97.5, 183 ppm. Pitfalls that are missing: M2, U1, U2, U3.

**5. Protocols.** ACR: the guidance dated 19 October 2022 is still the one attached to the ACR page revised 6 February 2026. All ACR limits in the table are right. Two things are not: W1 and M5. AAPM 100: all table entries right; M4 on what was left out. IEC 62464-1: edition 2.0 of 2018 is current (catalogue: stability date 2028). NEMA: MS 1, 2, 3, 6, 9 are 2008 texts, reaffirmed 2020; MS 5-2018; MS 12-2016 «active». The NEMA years come from search listings of the NEMA and ANSI shops; the pages themselves did not open.

**6. Several tests.** 40, 4.9, 64, 49, 67, 26 % and 0.85 %, 2.39, 21.4, 23.4 are right. Independence is stated. Missing: the false rejection of the new row itself, U4.

**7. Magnet.** See M3 and M4. Chapter 20's 0.1 ppm/h is right for its purpose (shift within a 30-minute series). 1 ppm/day (0.042 ppm/h) is right for the decay of the current during acceptance. Chapter 20 needs no new derivation, but one row: it itself says that its number describes the decay of the closed circuit, and for that the published value is 2.4 times stricter. Resistance for 1 ppm/day: 1.0 nanoohm instead of 2.5.

**8. Citations.** Table at the end.

**9. Old text.** Kept or rightly dropped, except X2 and X3. Slice thickness with numbers, uncertainty, symptom table: enough in 57, 58 and table k; the symptom table belongs to chapter 70.

## WRONG

**W1 (WRONG)** `_59-k-table.qmd`, last paragraph before the self-test. Now: «راهنمای ۲۰۲۲ کالج رادیولوژی، برای تصویر فانتوم، بازسازی با یادگیری عمیق را نمی‌پذیرد [@acr2022phantom]. پس عدد آن برنامه درباره تصویری نیست که در کار روزانه با چنین بازسازی‌ای ساخته می‌شود.»
Problem: (a) the 2022 guidance does not contain this; a search of its full text for «deep», «artificial», «DL», «AI» gives nothing. The rule stands on the ACR web page (added 10 March 2023, clarified 6 February 2026). (b) It holds for the two **ACR series** only. The programme also requires two **site series** with the hospital's own routine protocol, so the conclusion «پس …» does not follow.
How I know: both opened. Page: "It is not acceptable to use deep learning or artificial intelligence (DL or AI) reconstruction options for the ACR series of the phantom submissions."
Corrected: «صفحه راهنمای کالج رادیولوژی، با بازنگری فوریه ۲۰۲۶، بازسازی با یادگیری عمیق را در دو سری تصویر استاندارد فانتوم نمی‌پذیرد [@acr2022phantom]. دو سری دیگر با پروتکل روزانه خود مرکز گرفته می‌شوند و این ممنوعیت برای آن‌ها نوشته نشده است. پس کنار هر عدد بنویسید تصویر از کدام سری و با کدام بازسازی است.»
Coordinator: the note of the reference and `facts/standards-safety.md` (line «ACR series … no deep-learning reconstruction») need the same correction.

**W2 (WRONG)** `_59-i-answer.qmd`, frontier box, second paragraph. Now: «… از بازسازی معمولی بهتر شدند. ولی توان تشخیص یک خط از دو خط به طول ۴ میلی‌متر، در مقایسه با داده کامل، حدود ۲۵ درصد کمتر بود» under the title «نسبت بهتر، لکه کمتر».
Problem: the two halves have different partners. The similarity indices are compared with ordinary reconstruction of the SAME reduced data, the detection with FULL data. Against the same reduced data the network was **better** at 4 and 5 mm. So this study does not show «better index, worse detection» at one-fifth of the data. Its real contrast is at 16.4 times less data: indices much better, detection similar or slightly worse. Also, the observer was a program (AUC), trained to agree with human readers.
How I know: arXiv v3, section III-C: "At an acceleration factor of 4.9x, the U-Net exhibited significantly higher performance than rSOS for shorter signal lengths (4 mm and 5 mm)"; "At 16.4x … similar to or slightly inferior to rSOS for most signal lengths".
Corrected: «پیش‌نوشتی از ۲۰۲۶ شبکه دیگری را با داده کمتر آزمود. بیننده برنامه‌ای بود که با پاسخ بیننده‌های انسانی تنظیم شده بود، و کار آن جدا کردن یک خط از دو نقطه نزدیک به هم. با حدود یک‌پنجم داده، شبکه برای طول ۴ میلی‌متر از بازسازی معمولی همان داده بهتر بود، ولی حدود ۲۵ درصد کمتر از داده کامل. با حدود یک‌شانزدهم داده، دو شاخص رایج شباهت تصویر، [PSNR]{.ltr} و [SSIM]{.ltr}، هنوز بسیار بهتر از بازسازی معمولی بودند، ولی در خود کار، شبکه برای بیشتر طول‌ها بهتر نبود [@yu2026observer].»
(The paper calls the pair singlet and doublet: one line, or two points. «یک خط از دو خط» is also not exact.)

## MISLEADING

**M1 (MISLEADING)** `_59-i-answer.qmd`, «آیا $B$ همیشه بد است؟», and the box sentence «$B$ مدلی آموزشی است، ولی این الگو در برنامه‌های واقعی هم دیده شده است».
Problem: the reader leaves with «ratio 237 and a sharp edge mean that weak discs are lost». My tables above show filters with ratio 194 to 288 that keep 93 to 98 %. That B is set at six times the noise is said nowhere; its sensitivity to the step stands only in the data section. The honest version is also the stronger lesson: the ratio tells nothing in EITHER direction.
Corrected, add after «… پیدا کردن لکه در جای نامعلوم است.»: «این شکست از هر برنامه کم‌کننده نوفه نمی‌آید. گام ۰٫۲۵ بیش از شش برابر نوفه یک پیکسل است؛ مریم آن را عمداً بزرگ گرفته بود. با گام ۰٫۱۰، همین برنامه ۹۶ درصد لکه‌ها را نشان می‌دهد و نسبت آن هنوز ۸۹ است. برنامه‌های دیگری هم هستند که نسبت را چند برابر می‌کنند و لکه را نگه می‌دارند. پس نسبت بزرگ نه خوبی بسته را ثابت می‌کند و نه بدی آن را؛ فقط آزمون لکه جواب می‌دهد.»
(0.10, 96 % and 89 are the companion's own numbers. If a named example is wanted, add total variation to the companion.)

**M2 (MISLEADING)** `_59-i-answer.qmd`, «کدام عدد گمراه کرد؟». Now only the ratio is accused, and the edge «کنتراست نادرستی را می‌آزمود».
Problem: two rows already gave the alarm, and the chapter does not say so. From k-space limited to 64 rows, a linear reconstruction without a window gives an edge of about 1.78 mm (own calculation). 1.2 mm cannot come from these data linearly. Likewise 25 is the ceiling for independent 2 mm pixels with noise 0.04. A value BETTER than the data allow is a sign of a non-linear program. This is the most useful practical rule in the whole story.
Corrected, add before «**آزمونی که نشان می‌داد:**»: «برگه دو نشانه هم داشت که کسی نخواند. نوفه داده ۰٫۰۴ است؛ با پیکسل مستقل، نسبت از حدود ۲۵ بیشتر نمی‌شود. پهنای لبه هم در بازسازی خطی همین داده از حدود ۱٫۷ میلی‌متر کمتر نمی‌شود (@tbl-ch59-edge). $B$ هر دو را بهتر از این نشان داد، بی‌آنکه لبه تارتر شود. عددی که از حد داده بهتر است نشانه خوبی نیست؛ نشانه این است که برنامه خطی نیست و باید با کنتراست خود لکه آزموده شود.»

**M3 (MISLEADING)** `_59-j-magnet.qmd`, table row on drift, the paragraph «عدد عمومی و عدد قرارداد», and self-test 1.
Problem: the paragraph says that the strictest is written into the contract, but the table and the answer («حد به ۲٫۴ ppm می‌رسد») use the looser 0.1 ppm/h over a whole day. That lets a magnet pass that the cited report would reject. The report's second value (typically below 0.25 ppm/day after 1 to 2 months) is not mentioned. The two numbers answer different questions: shift inside one scan, and decay of the current.
Corrected table row: «رانش در میدان کامل | [0.1 ppm]{.ltr} در هر ساعت؛ [1 ppm]{.ltr} در شبانه‌روز | – | دو عدد جدا: بیشترین تغییر در یک ساعت، و تغییر کل یک شبانه‌روز؛ چند روز پس از برقرار شدن جریان؛ دمای اتاق ثبت شود»
Corrected paragraph: «گزارش [AAPM]{.ltr} رانش آهنربای ابررسانا را هنگام پذیرش تا ۱ [ppm]{.ltr} در روز می‌پذیرد و می‌گوید پس از یک تا دو ماه معمولاً به کمتر از ۰٫۲۵ می‌رسد [@aapm100_2010]. خواسته ما، ۰٫۱ [ppm]{.ltr} در ساعت، از جابه‌جایی تصویر در یک آزمون نیم‌ساعته آمده بود (@sec-ch20). اگر همین آهنگ یک روز ادامه یابد، ۲٫۴ [ppm]{.ltr} می‌شود. پس یک عدد کافی نیست: اولی تغییر درون یک اسکن را محدود می‌کند و دومی افت پیوسته جریان را. هر دو را در قرارداد می‌نویسیم.»
Corrected answer 1: «هیچ؛ عدم قطعیت از حد کمتر نیست. ۲۴ ساعت صبر کنید و تغییر کل را با حد ۱ [ppm]{.ltr} در روز مقایسه کنید؛ عدم قطعیت ۰٫۱ اکنون یک‌دهم حد است.»
Chapter 20 (coordinator): keep the derivation; add to the sheet a second drift row «افت در یک شبانه‌روز هنگام پذیرش: حداکثر ۱ ppm».

**M4 (MISLEADING)** same paragraph. Now: «برای ناهمگنی در کره ۳۵ سانتی‌متر، انحراف معیاری کمتر از ۰٫۵ ppm را پیشنهاد می‌کند.»
Problem: the report gives this for routine imaging and **0.1 ppm** for echo-planar imaging and spectroscopy. Our clinical machine is specified by exactly such a series (chapter 20, drift).
Corrected: «برای ناهمگنی در کره ۳۵ سانتی‌متر دو عدد می‌دهد: انحراف معیار کمتر از ۰٫۵ [ppm]{.ltr} برای تصویربرداری معمول و کمتر از ۰٫۱ [ppm]{.ltr} برای تصویربرداری اکوپلنار و طیف‌نگاری.»

**M5 (MISLEADING)** `_59-f-even.qmd`, «حد ۸۷٫۵ برای چه کاری است؟».
Problem: the source uses this limit in a way that changes the story. It is for the large phantom; it is the recommended value, and failure is below 85 %; and the ACR page tells sites with multi-channel coils to APPLY the maker's brightness correction to these series. So the limit was copied without its condition, and the later step «correction allowed» is what the source itself does. A (83.5) fails under both numbers.
Corrected, add after «برای این دستگاه و این لکه نوشته نشده است.»: «شرط آن را هم ننوشته است: این عدد برای فانتوم بزرگ آن برنامه است، کمتر از ۸۵ مردود است، و برای سیم‌پیچ چندکاناله خود برنامه می‌خواهد اصلاح روشنی روشن باشد.»
In `_59-k-table.qmd` the cells should read «$\ge87.5$؛ مردود: کمتر از ۸۵» and «$5.0\pm0.7$؛ مردود: بیش از ۱٫۰ خطا».

**M6 (MISLEADING)** `_59-j-magnet.qmd`, table row «خط ۰٫۹ میلی‌تسلا».
Problem: the group's own specification (chapter 20, `tbl-ch20-sheet`) has a NUMERICAL demand for the 0.5 mT line, 5 m on the axis and 3 m at the side (design 4.7 and 2.7 m). For the 0.9 mT line it only asks the maker to state the value. The acceptance table tests the second and forgets the first.
Corrected, additional row: «خط ۰٫۵ میلی‌تسلا (@sec-ch20) | حداکثر [3 m]{.ltr} کنار، [5 m]{.ltr} روی محور | [2.7 m]{.ltr} کنار، [4.7 m]{.ltr} روی محور | پس از نصب آهن ساختمان؛ فاصله از مرکز آهنربا، نه از بدنه»

## UNCLEAR

**U1** `_59-a-ratio.qmd`. The chapter never says how 24.5 and 237 were measured or where. The two-image method sees only what changes between two pictures, and one central region says nothing about places with other noise. In B the noise at the rim (44 to 48 mm) is twice that of the centre (0.0094 against 0.0048), in A corrected 1.4 times.
Add after the conditions table: «در این فصل نسبت از تفاضل دو تصویر تکراری و در مربعی ۴۰ میلی‌متری در مرکز خوانده شده است (@sec-ch57). این روش فقط نوفه همان ناحیه را می‌دهد. پس از اصلاح روشنی، بازسازی موازی یا برنامه غیرخطی، نوفه از جایی به جای دیگر فرق دارد؛ آن‌گاه ده‌ها تصویر تکراری بگیرید و پراکندگی هر پیکسل را جدا حساب کنید.»

**U2** `_59-c-sharp.qmd`. The edge is measured in one direction only, and the text does not say so. The phase direction has its own k-space range, and decay during the readout or along an echo train widens one direction only. AAPM 100 asks for both directions and three planes.
Add: «یک دیوار فقط یک راستا را می‌آزماید. آزمون را با دیوار دیگری در راستای کدگذاری فازی تکرار کنید: گستره فضای k و واهلش در دو راستا یکی نیستند.»

**U3** `_59-k-table.qmd`, ghost row. The limits 1 and 3 % belong to the difference-of-means formula, which lesson e has just shown to read too low. Even with noise 0.01 (ratio 100) a true 3 % reads 1.9 %. The group's own 3 % is a true share. The two are not the same quantity.
Add below the table: «حدهای شبح در هر دو سند برای تفاضل میانگین‌هاست، نه برای @eq-ch59-ghost. با نسبت ۱۰۰، شبح درست ۳ درصدی در آن روش حدود ۱٫۹ درصد خوانده می‌شود.»

**U4** `_59-i-answer.qmd`, step 2. Only the false acceptance of the new row is given (6 %, correct). After lesson h the reader expects the other side. My values: a package that finds 98 % passes with 98 %; 97 % passes with 92 %.
Add: «بسته‌ای که ۹۷ درصد لکه‌ها را نشان می‌دهد، با احتمال ۸ درصد نادرست رد می‌شود.»

**U5** `_59-i-answer.qmd` and data section. The new row used only TWO places, taken in turn (`machine.py`, `decision`: `PLACES[j % 2]`); the text and the scope section say three, and lesson g asks for a random draw. In my run B finds 18, 15 and 3 % at the three places, so the choice of places matters for B.
Corrected in the data section: «… و در برگه تازه ۱۰۰ لکه در ۱۰۰ تصویر، به نوبت در دو جای بالایی.» Better: use all three places in random order and run again.

**U6** `_59-j-magnet.qmd`, row «تبخیر با سردساز خاموش». Now the condition is «دو روز کامل», while the text says that the shield NEEDS two days to reach its final temperature. An average over these two days is too good. The value to use is the rate at the end. (98 L/day is chapter 25's mean over the whole hold; the final 3.0 W give 101 L/day.)
Corrected: «دو روز خاموش؛ آهنگ از ساعت‌های پایانی خوانده شود، نه میانگین دو روز؛ آهنربا سرد و بی‌میدان»

**U7** Overlap with chapter 46. Cuts:
- lesson g, «بیننده‌ای که خسته نمی‌شود»: replace the explanation of the limit by one sentence: «حد تشخیص، مانند @sec-ch46-i-insert، عمقی است که فقط ۵ درصد تصویرهای بی‌لکه جایی از آن می‌گذرند.»
- lesson i, before `tbl-ch59-kept`: «در @sec-ch46-i-insert دیدیم که سهم باقی‌مانده عمق می‌تواند ثابت نباشد. اینجا همان آزمون نشان می‌دهد چرا لبه برگه فریب داد.» The table then needs four rows: 5, 12, 30, 100.
- add to the opening or to lesson i one sentence that says what is new: «در @sec-ch46 یک تصویر را بازجویی کردیم؛ اینجا باید درباره یک دستگاه، پیش از خرید، حکم بدهیم.»

Small: `_59-a-ratio.qmd` «نسبت ۲۵ می‌شود ۶۶»: 25/0.375 = 66.7, so ۶۷, or start from 24.8.

## WISH

**X1** One human-reader result in the box. Herman et al., J. Med. Imaging 11(4), 045503 (2024), doi 10.1117/1.JMI.11.4.045503 (I read the arXiv version 2210.12161v1 in full, of the journal only the record). Four observers, 200 pairs each, small blurred disc: from 2 to 3 times less data the right answers fell from 93 to 80 %, while SSIM stayed the same (0.901 and 0.910). Ready: «در بررسی دیگری چهار بیننده انسانی میان دو تصویر، تصویر لکه‌دار را انتخاب کردند. وقتی داده از یک‌دوم به یک‌سوم رسید، پاسخ درست از ۹۳ به ۸۰ درصد کم شد، ولی شاخص شباهت [SSIM]{.ltr} تقریباً ثابت ماند.»

**X2** Lost from the old text: separation of field and gradient errors with two bandwidths, for machines on which the readout gradient cannot be reversed. One sentence in lesson d: «اگر برنامه دستگاه وارونه کردن گرادیان را اجازه نمی‌دهد، پهنای باند را دو برابر کنید: سهم میدان نصف می‌شود و سهم گرادیان نه.»

**X3** Lost: the order of tests. AAPM 100 gives one: static field, RF, gradients, combinations, whole system. In lesson j or k: «ترتیب هم مهم است: نخست میدان ایستا، سپس [RF]{.ltr} و گرادیان، و در پایان آزمون‌هایی که همه را با هم می‌سنجند [@aapm100_2010].» MS 12, the method for mapping geometric distortion, also belongs in the list of methods.

## References, opened

| Key | Opened | Verdict |
|---|---|---|
| aapm100_2010 | full text | record right; claims in a, c, e, k right; j incomplete (M3, M4) |
| acr2022phantom | guidance PDF and web page (revised 6 Feb 2026) | limits right; W1, M5 |
| nemams3_2008 | full text, R2014 | right: noise warning, small regions, «both ways where possible». Its scope is single-channel volume coils: do not cite it for arrays without saying so. A 2020 reaffirmation exists |
| iec62464_1_2018 | catalogue page | right; it adds that levels for acceptance «are not provided for all tests» |
| fda2023mr510k | full text | right that FDA sets no limits; it does ask the maker for pass/fail criteria fixed BEFOREHAND. Worth half a sentence: it is the lesson of h |
| tan2024phantoms | full text | right: 25.2 to 45.7, 7.6 to 1.4; M4Raw training 7.1. Disc contrast there is 20 % |
| yu2026observer | arXiv v3 | W2 |

## Not checked
NEMA MS 1, 2, 5, 6, 9, 12 and IEC 62464-1 were not read in full (edition years of NEMA: search listings only). The filter table uses my own settings on simulated data; I did not tune the filters fairly against each other. The two-day course of the shield temperature and the quench distances were compared with chapters 24 and 25, not recalculated. I read the page images only as contact sheets of pages 7 to 30, and of the neighbours only the parts that touch this chapter: 6, 13, 34, 44, 45, 55 and 58 not in full.
