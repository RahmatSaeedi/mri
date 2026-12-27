# Chapter 47: expert review

**Counts: WRONG 5, MISLEADING 9, UNCLEAR 2, WISH 6.**

Own programs: `_render/review-ch47-expert/` (`own.py`, `tables.py`, `vote.py`, `vote2.py`, `weak.py`, `toy.py`: own fruit, machine, layers, data step; only the stored weights are read as data. `ssdu.py`: own loss and noise on a copy of `net.py`, each run under 5 minutes). "Opened" = I read the document or record today.

**The story holds.** With my own program: 663 directions, orange 98.45 % measured, pip 42.9 %, 4.93 noise units; story file C 5.67 %, D 5.53 %, misfit 0.932 and 0.911, ring depth 0.124 (0.013 + 0.111) and −0.016. Other noise draws: C draws the pip in 322 of 400 (printed 332), 400 of 400 with a pip; D 0 and 0. With the true orange 211 (printed 220). On 60 + 60 new oranges C, D, M give 6.3 / 5.9 / 5.6 % and 188 / 0 / 3 false pips of 600, as printed. The limit 1e-4 for "measured" does not matter (1e-5 to 1e-2: pip 43.1 to 42.2 %). The answer "no pip" is earned.

## WRONG

**W1 (WRONG)** `_47-h-hidden.qmd`, «با آموزش و آزمون در یک‌پنجم نوفه هم نتیجه همین بود: خطای 12.7 درصد در برابر 4.9 …»; also @tbl-ch47-nets, row R; docstring of `net.py`.
Problem: network R was **not** trained with a fifth of the noise. How I know: in `net.py`, branch `"SR"`, the noise is drawn with `mm = Machine(turn=turn, scale=m.scale)`, whose `noise` is the default 1.0; the quiet machine `m` gives only its scale. The logs agree: the loss of R is that of S at the same step (2000: 1.473 and 1.433; about 1.34 at the end of R). R is a second S, trained for fewer steps. With the noise really at 0.2 (my run, 4.7 minutes, 1190 steps) the misfit is 1.25, against 3.3 for R.
Corrected: delete the sentence and row R, or correct the line (`Machine(turn=turn, noise=m_noise, scale=…)`), train again and print the new number.

**W2 (WRONG)** `_47-h-hidden.qmd`, heading «پرتقال: این بار نشد» and «S درباره بخش ثبت‌نشده تقریباً هیچ یاد نگرفت».
Problem: this is mainly a result of **our loss**, not of the method. The hidden samples are compared without weight, so the crowded centre of k-space rules the loss. I changed one thing, weight |k| per hidden sample (the usual density weight of spokes). After only 1190 steps instead of 10,000, on 40 new oranges, 12 spokes:

| Training | total error % | missing part % |
|:--|:-:|:-:|
| S as stored (10,000 steps) | 13.3 | 12.5 |
| same data, loss weighted with abs(k), 1190 steps | 11.8 | 11.0 |
| complete pictures, same 8 spokes at the input, 1404 steps | 9.5 | 9.0 |
| D as stored (12 spokes, 6000 steps) | 6.0 | 5.4 |

So the comparison S against D also mixes two causes: no complete picture, and 8 instead of 12 spokes at the input. The SSDU paper itself (opened, full text) reports that the choice of the hidden set matters, uses a normalised l1-l2 loss, and says the method gets into trouble at 8-fold because the data are split. My runs are one each and short; they show that the null result is not a property of the method, not how good it can become.
Do: train S again with the weighted loss and add a supervised network with 8 spokes; print those. If there is no time, replace the subsection text by:
«شبکه عصبی $S$ با هدف آموزش ساده ما درباره بخش ثبت‌نشده تقریباً هیچ یاد نگرفت. این شکست از طرز آموزش ماست و نه از خود روش. ما خطای همه نمونه‌های کنارگذاشته را بی‌وزن جمع کردیم. خط‌های شعاعی در مرکز فضای $k$ فشرده‌اند، پس مرکز بر هدف آموزش غلبه می‌کند و لبه‌های تیز سهم کمی دارند. در آزمایشی کوتاه، وزن دادن به نمونه‌ها به نسبت فاصله از مرکز، خطای بخش ثبت‌نشده را کم کرد. $S$ در آموزش فقط ۸ خط در ورودی داشت و $D$ دوازده خط؛ این هم بخشی از فاصله است.»
Heading: «پرتقال: هدف آموزش مهم است». Delete «این را جدا نیازمودیم».

**W3 (WRONG)** `_47-k-evidence.qmd`, table: «مفصل ران یک داوطلب سالم ۳۰ ساله».
The abstract (opened, Europe PMC) says a 30-year-old, otherwise healthy, male **patient**; the text of the report as shown by a search says referred for hip pain. Not a volunteer.
Corrected: «مفصل ران یک بیمار ۳۰ ساله، بدون بیماری دیگر؛ آرتروگرافی با کشش». Third column: «جدا شدن غضروف در تصویر دیده می‌شد؛ به نظر نویسندگان در مفصل نبود».

**W4 (WRONG)** `_47-j-answer.qmd`, step 5: «چون آنجا نمونه‌ای نیست که دانه را رد کند».
Contradicts lesson b (43 % of the pip is recorded, 4.9 noise units) and step 4. The fall from 64 to 39 is itself the effect of those samples (mine: 55 to 28).
Corrected: «چون آنجا نمونه‌ها فقط $43$ درصد دانه را می‌بینند و نمی‌توانند بقیه آن را رد کنند.»

**W5 (WRONG)** `_47-j-answer.qmd`, main idea: «اگر شبکه عصبی در هر دو حالت یک تصویر می‌دهد، فقط اندازه‌گیری بیشتر جواب می‌دهد»; `_47-g-missing.qmd`: «نمونه‌ها این دو حالت را در آن بخش از هم جدا نمی‌کنند»; step 1 «آیا سازگاری با داده یکی را رد می‌کند؟ نه».
Problem: the **total** misfit is blind, the residual is not. I compared the residual of picture D with the signal of a pip at that place (one sum over the 1524 samples, in noise units). True orange, 400 files each:

| Measure from the same 12-spoke file | no pip | pip | pip found when 5 % false alarms are allowed |
|:--|:-:|:-:|:-:|
| residual of D compared with a pip | −0.89 | 1.30 | 381 of 400 |
| depth in picture D | −0.020 | 0.000 | 280 of 400 |
| mean square residual of D | 0.909 | 0.909 | 20 of 400 (chance) |

Story file: −0.16; as high or higher without a pip in 55 of 400, as low or lower with a pip in 5 of 400. So D misses the pip, but its residual keeps it. This is the strongest practical lesson of the chapter (keep the raw data and look at the residual), it answers Zohreh, and it is missing.
Corrected main idea, last sentence: «اگر شبکه عصبی در هر دو حالت یک تصویر می‌دهد، تصویر جواب ندارد. باقی‌مانده داده را با سیگنال همان جزء مقایسه کنید، و اگر جزء مهم است دوباره اندازه بگیرید.»
New paragraph in step 4 (numbers to be made by the companion): «یک شاهد دیگر هم در پرونده هست. باقی‌مانده $D$ را با سیگنال یک دانه در همان محل مقایسه کنید. میانگین مربع باقی‌مانده با دانه و بی دانه یکی است، چون دانه در میان ۱۵۲۴ نمونه گم می‌شود. ولی مقایسه با شکل دانه، دو حالت را در بیشتر پرونده‌ها جدا می‌کند. $D$ دانه را نمی‌کشد، ولی اثر آن در باقی‌مانده می‌ماند.» In g: «میانگین باقی‌مانده این دو حالت را از هم جدا نمی‌کند».

## MISLEADING

**M1** `_47-a-number.qmd` main idea, chapter map («بخش ثبت‌شده تصویر از دستگاه می‌آید»), `_47-b`, `_47-c` main ideas. True only for strongly measured directions. Derivation 1, line 4, says so itself: where σ² < m the network decides. In C the last m is 0.087: only 248 of the 663 "measured" directions are stronger, and 49 % of the measured pip energy lies in weaker ones. With 96 spokes the pip is 99.4 % measured, but 93 % of its energy lies in directions weaker than m. That is why C still draws false pips there; the reader meets it as a surprise after five lessons of the opposite.
Add to the main idea of c: «این مرز تیز نیست. در راستاهایی که ضعیف ثبت شده‌اند، عدد $m$ تعیین می‌کند به داده بیشتر تکیه شود یا به شبکه عصبی. پس بخش ثبت‌شده هم می‌تواند اثر آموزش داشته باشد.» Map: «بخش ثبت‌شده تصویر بیشتر از دستگاه می‌آید.»

**M2 (question 1: is the setting too extreme?)** Yes if left alone: no real training set has the same detail in every place, always at the same radius and depth. M (half of the segments) is the honest neighbour: 5 false pips of 1000, but half of the real ones lost. The answer lesson never returns to M. Add at the end of step 3:
«$C$ و $D$ دو حد افراطی‌اند: دانه در همه پره‌ها یا در هیچ پره. ما آن‌ها را چنین ساختیم تا اثر آموزش آشکار شود. داده آموزش واقعی آمیخته است. $M$ که نیمی از پره‌های آموزشش دانه داشت، در همین محل بی دانه ۱۲ بار از ۴۰۰ بار دانه کشید و با دانه ۳۴۸ بار. پس این شمارش‌ها اندازه خطر در شبکه‌های عصبی بیمارستان را نشان نمی‌دهند؛ فقط نشان می‌دهند که چنین خطایی ممکن است و چگونه شمرده می‌شود.»
(12 and 348 are in `j_answer.txt`; mine 13 and 333.)

**M3** Disclosure is complete but too late. That the ring was put on C's deepest dot, and that an earlier design showed no difference, stands only in the data section. The opening says only that the noise is not selected. Opening, after the figure: «دایره را ما روی تیره‌ترین نقطه $C$ گذاشته‌ایم.» In step 4 one sentence pointing to @sec-ch47-data. "Trained once" belongs under @tbl-ch47-test: «هر شبکه عصبی فقط یک بار آموزش دیده است.»

**M4** `_47-e-test.qmd`: «ما ساختار شبکه‌های عصبی را با پرتقال‌هایی تنظیم کردیم که در جدول‌های این فصل نیستند.» The scratch program `_render/scratch-ch47/part.py` tests networks on seeds 4750/4751, the oranges and noise of @tbl-ch47-self, and `first.py` looks at the story file while the design was still open (inferred from the files; the writer knows). Unless the writer can show otherwise: «بعضی از پرتقال‌های آزمون را هنگام طراحی هم دیده بودیم، پس عددها ممکن است اندکی خوش‌بینانه باشند.» Or draw new seeds for that table (cheap, better).

**M5** `_47-i-several.qmd`: «عیب از خود ایده نیست. وقتی … حذف‌گری گذاشتیم که توزیع تصویرها را دقیق می‌داند، همین برنامه میانگین و پراکندگی درست را داد.» The test uses independent Gaussian pixels of variance 0.1, the very number written into the sampler (`s*s*.1/(s*s+.1)`). It cannot show that the sampler is right for oranges. With the chapter's own two objects (3/4 and 1/4) and an exact denoiser the same recipe gives 69 to 70 % instead of 75 %: near, not exact.
Corrected: «برنامه را با توزیعی ساده و گاوسی آزمودیم و میانگین و پراکندگی درست را داد. برای توزیع پیچیده پرتقال‌ها، مرحله ۳ تقریبی است. پس دو علت ممکن هست: $G$ توزیع را ناقص یاد گرفته است، یا نمونه‌برداری تقریبی است. ما این دو را جدا نکردیم.» The numbers for G may stay, as a result of this small model; «این مدل کوچک» must be in the table caption.

**M6** `_47-l-market.qmd`, row AIR Recon DL: «فانتوم؛ ۳۵ مجموعه داده؛ یک رادیولوژیست». In K253808 (opened) this is the test of the **addition** for zero-echo-time sequences, not of the product cleared in 2020 and 2022. As printed it says a widely used product was tested by one reader. Same for Deep Resolve Boost in K252838: a changed version, trained on the data of the first submission.
Corrected cell: «این سند فقط افزوده تازه برای توالی‌های با زمان اکوی نزدیک صفر را می‌آزماید: فانتوم؛ ۳۵ مجموعه داده؛ یک رادیولوژیست. آزمون‌های نسخه‌های پیشین در سندهای دیگر است.» Caption, add: «هر سند درباره یک نسخه یا یک افزوده است، نه همه تاریخ محصول.» For Sonic DL add that decisions followed on 5 June 2025 and 25 November 2026 (`outline/facts/hardware-software.md`; I did not open them).

**M7** `_47-l-market.qmd`, third trap: «بخشی از داده آزمون از سازنده‌ای دیگر بود … بسیاری از شبکه‌های عصبی بدون تغییر کار نکردند.» The paper (opened) had **two** other makers; the failure was with one of them, the other wrote its files like the training data and worked much better. Corrected: «داده آزمون از دو سازنده دیگر هم آمده بود. با داده یکی از آن‌ها بسیاری از شبکه‌های عصبی بدون تغییر کار نکردند، چون فایل‌های آن نمونه‌های اضافی راستای خوانش را نداشت. با داده سازنده دیگر، که فایل را مانند داده آموزش می‌نوشت، نتیجه بهتر بود.»

**M8** Derivation 3, step 4 and «پس وزن‌هایی که یکی را کمینه می‌کنند دیگری را هم». True for the error **of the hidden samples**, not for the error of the picture, which is what D minimises. This is the gap behind W2. Add: «خطای نمونه‌ها با خطای تصویر یکی نیست: هر جا نمونه‌ها فشرده‌ترند، خطا وزن بیشتری دارد.»

**M9** Fairness of lesson k. Only one side of the stability debate is given. Darestani, Chaudhari and Heckel, arXiv 2102.06103 (abstract opened): untrained methods are also sensitive to small disturbances, and both kinds lose about equally under a change of data. Add: «روش‌های بدون آموزش هم از این خطر آزاد نیستند: مطالعه‌ای در سال ۲۰۲۱ گزارش کرد که با تغییر نوع داده، هر دو دسته تقریباً به یک اندازه بدتر می‌شوند.»

## UNCLEAR

**U1** `_47-g-missing.qmd`: «نوفه و جای خط‌ها فقط بر این اثر دارند که در کدام پره دانه پررنگ‌تر شود.» A real pip also has an effect (0.10 to 0.16, step 4). «… نوفه، جای خط‌ها و خود جسم بر این اثر دارند که …».
**U2** `_47-k-evidence.qmd`, 0.03 dB for a lesion of 100 mm³: the abstract (opened) limits it to its own error model. Add «با فرض‌های همان مرور».

## WISH

**H1 Motion is absent** (question 6). Lesson f tests noise, spokes, contrast. One sentence: «حرکت را نیازمودیم. اگر جسم هنگام اندازه‌گیری حرکت کند، $\mathbf A$ غلط است، و گام داده تصویر را به سوی داده‌ای می‌برد که هیچ جسم ساکنی آن را نمی‌سازد.» Coil and field: also untested; say so in the scope. For low field, MosaicMRI (arXiv 2604.11762, abstract opened) has a 54-volume 0.55 T test set for networks trained at 1.5 T.
**H2 Hospital list, agreement with 46 and 59.** Missing: many repetitions; limit written before the test; search over the whole picture when the place is unknown; blinded readers with random place (@sec-ch59-g-weak); a warning that a larger signal-to-noise ratio after a learned denoiser proves nothing (@sec-ch59-b-grain). Add item: «جزء را بارها، در جاهای تصادفی و با نوفه تازه بیازمایید، و بیننده نداند کجاست. حد پذیرش را پیش از آزمون بنویسید. نسبت سیگنال به نوفه بزرگ‌تر پس از شبکه عصبی، دیده شدن جزء کوچک را ثابت نمی‌کند.»
**H3 Rules.** One sentence is enough, the rest is 75: «سازنده می‌تواند برنامه تغییرهای آینده را از پیش به تصویب برساند؛ پس شبکه عصبی ممکن است پس از خرید عوض شود. شماره نسخه را بخواهید (@sec-ch75).» Use the term of the plan of 75, «برنامه ازپیش‌پذیرفته تغییر». FDA guidance: page dated August 2025. A search result said that K252379 and K241982 have such a plan; I found no such words in either document: do not print it. AI Act for high-risk AI in medical devices: 2 August 2028 at the latest, agrees with the facts file (law-firm pages only). Do not print a number of clearances: I found none that counts reconstruction alone.
**H4 Source for the method of the chapter.** Splitting a picture into measured and null part to map hallucinations is published: Bhadra et al., IEEE TMI 40(11):3249–3260, 2021, doi 10.1109/TMI.2021.3077857 (record and abstract opened). Cite in g.
**H5 A negative reading study.** van Lohuizen et al. 2024, doi 10.1007/s00330-024-10771-y (abstract opened): 1535 prostate patients, retrospective; at 4-fold the diagnostic program fell from 1.58 to 1.33 (partial area under the FROC curve). It balances the knee study.
**H6 Citations.** Antun: cite the article, PNAS 117(48):30088–30095, 2020. Chung and Ye: Medical Image Analysis 80:102479, 2022 (both records opened). Note of `shimron2022crimes`: 26 to 42 % is right for doubling with zeros (table 1 of the preprint, opened); 48 % belongs to JPEG.

## Answers to the other questions

- **Mathematics.** Derivations 1, 2, 4, 5, all worked examples and exercise answers recalculated by hand: right. Derivation 3: see M8.
- **Data step «does not protect the missing part»**: exact for σ = 0 and every m > 0; see M1 for small σ.
- **Quotable sentences.** None says that learned pictures are safe. Two can be quoted as "are false": «خطای کل تقریباً چیزی نمی‌گوید» (write «درباره دانه تقریباً چیزی نمی‌گوید») and «پس دیدن دانه در C تقریباً هیچ معنایی ندارد» (add «در این شبکه عصبی»). The bold sentence in g, «از آموزش آمده» is not «غلط», is good; keep.
- **Old text.** Rightly dropped: "all products are unrolled networks", time savings without a source, "data step lowers the risk". Worth one line each: adjustable denoising level of products; training on patients with rare findings.
- **fastMRI**: numbers, fields, licence agree with the page (opened). The page itself gives 6970 and 7002 brain scans.
- **Opened and in agreement with the text:** muckley2021 (full text), antun2019 (full text), yaman2020 (full text), johnson2023, khodakarami2026, mai2026, morshuis2025 (abstracts), shimron2022 (preprint), four FDA summaries, K220939.

## Not checked

Rows A, B, E, F and lesson i were not recalculated (A and B depend on 46; the sampler only on two pixels). MoDL, VarNet, Chung: abstracts only; E2E-VarNet: its abstract does not mention the centre lines, that claim is from memory. Bosbach full text: server refused. Effect of a second training of C and D: not measured (half an hour each). GitHub archive date, @fastmri2018 and the FDA guidance text not opened. Pages looked at: 7 and 16 to 29 of the print, reduced; no fault of figure against text seen there. No second-round text of 59 beyond lessons a, b, g.
