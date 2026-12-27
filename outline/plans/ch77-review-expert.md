# Chapter 77, expert review (2026-12-24)

**Counts: WRONG 5, MISLEADING 11, UNCLEAR 3, WISH 4.** File names are short: `b:44` = `chapters/77/_77-b-field.qmd` line 44.
Sources were opened as full text unless the last section says otherwise. Own scripts: `_render/review-ch77-expert/` (`recalc.py`, `spots3.py`; nothing imported from the companion).

Overall: the method, the restraint and nearly all numbers hold. None of the five verdicts turns over. The weak places are (a) one kind of evidence called missing that was published in June 2026, (b) the group's rule, whose stated 80 % leaves out half of the rule, (c) no word on implants or the known short-lived effects of strong fields.

## WRONG

**W1 (WRONG)** `c:33-35`, `h:10`, `g:16`. Now: «دوم، پراکندگی شاخص در دو نوبت از یک نفر … فقط آزمایشگاهی با چنین دستگاهی می‌تواند آن‌ها را بسنجد»; «تکرار»; «گروه‌های ۱۰ نفره سالم».
Problem: repeatability on this scanner is published. How I know: full text of Ma et al., Human Brain Mapping 47(8):e70553, 1 June 2026, doi 10.1002/hbm.70553 (PMC13266422). 20 healthy adults on the new scanner and 20 different ones on the old; corticospinal index 2.66 ± 0.54 against 3.35 ± 1.00 µm (p = 0.011); calculated limit 2.47 against 3.57 µm; scan and rescan of 7 adults, mean absolute voxel difference 0.29 against 0.65 µm. Still missing: the same tissue under a microscope, a second centre, patients. The limit agrees with the chapter's 2.3 to 3.1 µm.
Corrected, `c:31`, add at the end:
«در ژوئن ۲۰۲۶ همین گروه پژوهشی ۲۰ داوطلب را با ۲۰ داوطلب دیگر در دستگاه پیشین مقایسه کرد. هفت نفر دو بار سنجیده شدند. میانگین قدر مطلق اختلاف دو نوبت در هر وکسل ۰٫۲۹ میکرومتر بود؛ در دستگاه پیشین ۰٫۶۵ [@ma2026axon].»
`c:35`:
«دو عدد لازم است. اول، اختلاف شاخص با قطر میکروسکوپی در **همان** بافت. دوم، اختلاف شاخص یک نفر در دو **مرکز**. تکرار در یک مرکز منتشر شده است (@sec-ch49-g-repeat روش آن را نشان می‌دهد)، ولی مرکز دوم به دستگاهی از همین نوع نیاز دارد.»
`h:10`, column 3: «مقایسه با همان بافت زیر میکروسکوپ؛ تکرار در مرکز دیگر؛ بیمار»
`g:16`: «| ۲. گرادیان ۵۰۰ | گروه‌های ۱۰ و ۲۰ نفره سالم؛ تکرار در ۷ نفر، همان مرکز | مرکز دیگر و مقایسه با بافت |»
New reference: `ma2026axon`, *Axon Diameter Mapping in the Living Human Brain with Ultra-High-Gradient Diffusion MRI at 500 mT/m Gradient Strength*. Add it to `z:184` too.

**W2 (WRONG)** `b:44`. Now: «ولی از هر میدان فقط یک نفر سنجیده شده بود». Problem: two participants were measured at each field; the main figure shows one, and its caption points to the second in Supplementary Figure S4. How I know: full text of Obriot (PMC13588317), methods for both fields and Fig. 5B.
Corrected: «در ۰٫۸ میلی‌متر، نسبت دو میدان در مرکز سر از ۳ گذشت؛ ولی از هر میدان فقط دو نفر سنجیده شده بودند، و باز نفرهای متفاوت.»

**W3 (WRONG)** `b:30`. Now: «پیش از اصلاح با چند فرستنده، انحراف معیار آن در مغز ۴۵ درصد میانگین بود». Problem: the 45 % was found **with** the multi-transmit coil, driven in one fixed setting. What came after was tailored pulses. How I know: full text of Boulant 2024 (PMC11541209).
Corrected: «با یک تنظیم ثابت برای همه فرستنده‌ها، انحراف معیار آن در مغز ۴۵ درصد میانگین بود. با پالس‌هایی که برای هر فرستنده جدا طراحی شده بودند، خطا برای زاویه‌های کوچک و پالس بازکانونی به ۱۳ درصد یا کمتر رسید.»

**W4 (WRONG)** `h:63` and `h:59`. Now: «با حد ۷، در ۸۰ درصد آن‌ها [پذیرفته می‌شود]». Problem: line 2 of the rule has **two** conditions; 80 % is only the first. My simulation of 240 scans, 20 better and 10 worse per 100: at least 7 points, 0.815. At most one false spot in 60 blanks: 0.88, 0.66, 0.19 if the true rate is 1, 2, 5 %. Both together: **0.72, 0.54, 0.16**. A network with no gain passes the first condition in about 3 % of trials (15 and 15 per 100).
Corrected, replace from «با حد ۷»:
«با حد ۷، شرط اول در حدود ۸۰ درصد آزمون‌ها برقرار می‌شود. شبکه‌ای که هیچ سودی ندارد فقط در حدود ۳ درصد آزمون‌ها از این شرط می‌گذرد. شرط جزء کاذب هم باید برقرار باشد. اگر نرخ واقعی جزء کاذب ۱ درصد باشد، هر دو شرط با هم در حدود ۷۲ درصد آزمون‌ها برقرارند؛ اگر ۲ درصد باشد، در ۵۴ درصد. گروه این سخت‌گیری را می‌پذیرد، ولی پیش از آزمون آن را می‌داند.»
Keep the next sentence (one in 60, up to 8 %), but say how it is counted: 7.7 % is the **one-sided** 95 % limit, as in @tbl-ch77-none. The two-sided interval of `z:154` gives 8.9 %. Paste: «با یک جزء کاذب در ۶۰ اسکن، حد بالای یک‌طرفه ۹۵ درصد برای نرخ واقعی حدود ۸ درصد است.»

**W5 (WRONG)** `s:41`, `s:48`, `s:81`. Now: row «اگر سهم واقعی 0.93 باشد: 0.40, 0.65, 0.79, 0.94, 0.96». Problem: these belong to 28/30 = 0.9333. With 0.93, as printed, a reader gets **0.37, 0.61, 0.76, 0.92, 0.95**. The choice of 75 does not change.
Corrected: heading «احتمال موفقیت، اگر سهم واقعی 28/30 باشد»; in `s:48` «اگر سهم واقعی همان ۲۸ از ۳۰ باشد». `s:81` («از هر پنج مطالعه یکی») is then right.

## MISLEADING

**M1 (MISLEADING)** `s:77-79` and marks. Now: «$75/0.10=750$ نفر». Problem: 750 visitors give 75 sick only **on average**. Chance of 75 or more: 52 %. For 90 % one needs 857 visitors, 428,500 EUR, over the limit of condition 3. The plan is saved if patients are entered until 75 sick are reached, or by accepting fewer: the chance of success with exactly 750 visitors and a random number of sick is 0.89 at p = 0.93. The studio teaches planning, so it must say so.
Corrected, add after the list: «این عدد میانگین است. با ۷۵۰ شرکت‌کننده، فقط در حدود نیمی از مطالعه‌ها ۷۵ بیمار یا بیشتر پیدا می‌شود. پس ثبت‌نام تا رسیدن به ۷۵ بیمار ادامه می‌یابد، و بودجه ۴۰۰ هزار یورو حداکثر ۸۰۰ شرکت‌کننده را می‌پوشاند. اگر تا آن زمان به ۷۵ بیمار نرسیم، نتیجه را با همان تعداد گزارش می‌کنیم.»

**M2 (MISLEADING), safety** `g:23-42`. Now: «پیگیری تا یک هفته چیز غیرعادی نشان نداد»; the comparison group is used only to clear the field. Problem: the paper reports a difference that is left out: short dizziness on entering and leaving, and a metallic taste, between the 11.7 T group and the group with the field off. People with pacemakers, implants or metal were excluded; age 18 to 40. How I know: same full text, methods and results.
Corrected, add after `g:42`:
«یک تفاوت هم دیده شد: سرگیجه گذرا هنگام ورود و خروج، و مزه فلز در دهان. این حس‌ها در میدان قوی شناخته‌شده‌اند (@sec-ch63-d-motion). کسانی که ضربان‌ساز، ایمپلنت یا قطعه فلزی داشتند از آغاز وارد مطالعه نشدند. پس این نتیجه درباره آن‌ها چیزی نمی‌گوید.»

**M3 (MISLEADING), safety** `d` and `z:224-228`. The word implant does not occur in the chapter. The first draft said low field makes scanning beside metal implants possible; that was rightly removed, but the reader most likely to believe it finds no correction. The clinic study also excluded pacemakers and metal.
Corrected, add to `z:228`:
«میدان ضعیف هم اجازه‌ای برای اسکن ایمپلنت نیست. نیرو کمتر است، ولی کار نادرست وسیله الکترونیکی و گرم شدن سیم آن با ضعیف بودن میدان خودبه‌خود منتفی نمی‌شود. برای هر ایمپلنت فقط برچسب همان ایمپلنت و همان دستگاه معتبر است (@sec-ch63-h-implant و @sec-ch37).»

**M4 (MISLEADING)** `b:3`, `b:24`. The three images are of **different** people and use different settings (flip angle, repetition, echo: 27°, 750, 45 ms; 34°, 950, 25; 27°, 600, 20). "Similar contrast to noise" is the authors' aim, not a measured equality. The 2.8 h rests on it. The chapter blames the functional study for the same fault (`b:44`) and is silent here. Also the "second route" assumes exponent 1, while @sec-ch32-h-frequency gives a measured 1.94 ± 0.16 at the centre of a phantom, 3 to 11.7 T; that gives 14 h.
Corrected, `b:3`, add: «سه تصویر از سه نفر متفاوت‌اند و زاویه چرخش و زمان‌های توالی آن‌ها هم یکی نیست. پس مقایسه تقریبی است.»
`b:24`, replace the first three sentences: «راه دوم را هم امتحان کنیم. اگر نسبت سیگنال به نوفه فقط متناسب با میدان باشد، زمان $(11.7/3)^2=15.2$ برابر می‌شود، یعنی ۱٫۱ ساعت. در مرکز یک فانتوم، نمای اندازه‌گیری‌شده ۱٫۹۴ بود (@sec-ch32-h-frequency) و با آن ۱۴ ساعت به دست می‌آید. پس عدد دقیقی نداریم، ولی هر سه راه از یک ساعت بیشتر می‌دهند.»
`h:9`: «به حساب ما، حدود ۳ ساعت» → «به حساب ما، از یک ساعت تا چند ساعت».

**M5 (MISLEADING)** `d` (whole lesson), `h:12`. Newer evidence in favour of the weak field is not mentioned. Sorby-Adams et al., Stroke: Vasc Interv Neurol 2026;6(2):e002110, doi 10.1161/SVIN.125.002110 (PMC12959426, full text): prospective, three centres, 95 patients (62 strokes, 33 mimics), 64 mT. With diffusion in several directions the patient-level sensitivity was 95 % (71.5 to 99.9) and specificity 100 %, but only one mimic had that sequence. With one direction 78.2 and 96.8 %. Lesions above 1 mL were all seen with several directions; the best cut was about 0.4 mL; the smallest seen 0.15 mL. The authors write that very small ones are still missed. Verdict stays, but `d:49` asks for just this kind of number.
Corrected, add after `d:49`:
«بخشی از این پاسخ در ۲۰۲۶ آمد. مطالعه‌ای در سه مرکز ۶۲ بیمار مبتلا به سکته و ۳۳ نفر با علامت مشابه را سنجید [@sorbyadams2026stroke]. با توالی دیفیوژن چندجهتی، ۹۵ درصد بیماران شناخته شدند، با بازه ۷۲ تا ۱۰۰ درصد. همه ضایعه‌های بزرگ‌تر از یک میلی‌لیتر دیده شدند. ولی ضایعه‌های بسیار کوچک هنوز از دست می‌رفت، و از افراد بدون سکته فقط یک نفر با این توالی سنجیده شد. پس حکم ما درباره سکته کوچک عوض نمی‌شود.»

**M6 (MISLEADING)** `f:8`, `f:16`, `z:87`. (a) The mean area 92.0 % was reached with the image **and** the patient's history and reason for the scan as text; with images alone 90.1 %. (b) The reference diagnoses were taken from reports by a language model (accuracy of labelling 94.0 ± 1.1 %), not confirmed diagnoses. (c) The test took all patients of the following year; that none had been in training is not stated, so «۲۹ هزار بیمار تازه» (`f:48`) and «بیماران سال بعد» say more than the source. How I know: full text of Lyu 2026.
Corrected, `f:16`, add: «این عدد با تصویر، همراه با شرح حال و علت مراجعه به صورت متن، به دست آمد؛ با تصویر تنها ۹۰ درصد بود. جواب درست را هم یک مدل زبانی از گزارش پزشک بیرون کشیده بود.»
`f:48`: «آزمون روی ۲۹ هزار بیمار سال بعد» چه چیزی را نشان می‌دهد و چه چیزی را نه؟
`h:13`: «تشخیص خوب، با تصویر و شرح حال، در مراجعان سال بعد همان شبکه درمانی».

**M7 (MISLEADING)** `f:31`. Now only the winner by median rank is named, which reads as "ordinary photographs beat medical images". In the same preprint, models trained on medical images had the highest number in both disease tasks: 0.857 for Alzheimer; 0.624 for Parkinson, not a significant lead. Only a simple layer was trained on frozen weights.
Corrected, after «بهترین رتبه میانه را گرفت»: «ولی در هر دو کار تشخیص بیماری، بزرگ‌ترین عدد از آن مدلی بود که با تصویر پزشکی آموزش دیده بود.» And at the end of «احتیاط»: «فقط یک لایه ساده روی وزن‌های ثابت آموزش دید؛ با آموزش تکمیلی کامل شاید ترتیب عوض شود.»

**M8 (MISLEADING)** `e:50`. (a) «بازسازی تازه»: the summary says the reconstruction models were unchanged from the previous version; the readers compared network reconstruction with linear reconstruction, side by side, not blinded as far as the summary says. (b) The sentence that answers Hadi is not quoted: the indications for use speak of cases where full diagnostic examination is not clinically practical.
Corrected: replace «بازسازی تازه» by «بازسازی با شبکه عصبی», «تصویر تازه» by «تصویر شبکه عصبی», and add at the end: «جمله کاربرد همین پرونده هم محدود است: برای جایی که انجام آزمون تشخیصی کامل از نظر بالینی عملی نیست. این جمله دستگاه را جانشین ۱٫۵ تسلا نمی‌نامد.»

**M9 (MISLEADING)** `c:17`. «۱٫۷ برابر دستگاهی با ۸۰ میلی‌تسلا بر متر» at b = 10000 is right for the chapter's model (I get 1.72), but the paper claims at least 4 times at b = 5000 and more than 10 beyond, for pulses of fixed 8 ms. Only the milder disagreement (300 mT/m) is explained; a reader who opens the paper finds a factor over two.
Corrected, add: «برای ۸۰ میلی‌تسلا بر متر اختلاف بزرگ‌تر است: مقاله با پالس ۸ میلی‌ثانیه‌ای ثابت، در $b=5000$ دست‌کم ۴ برابر می‌نویسد. دستگاه ضعیف در آن مقایسه نمی‌تواند پالس را بلندتر کند و زمان را بهینه بگیرد؛ در حساب ما می‌تواند.»
(The reason is my reading of the paper's method; the coordinator may drop the last sentence.)

**M10 (MISLEADING)** Sheet 3, `77-frontiers-roadmaps.qmd:9`, `a:31`. «نخستین آهنربای ۳ تسلای بدون هلیوم»: a 3 T for newborns with under 2 L already had U.S. clearance (`itn2026eyas`, used in chapter 25). Same type of overstatement the chapter teaches to catch.
Corrected, add in `a:31`: «واژه «نخستین» هم شرط دارد: دستگاه ۳ تسلای کوچکی برای نوزادان با کمتر از ۲ لیتر هلیوم پیش از آن اجازه عرضه گرفته بود [@itn2026eyas]. این خبر درباره دستگاه بزرگ برای همه بدن است.»

**M11 (MISLEADING)** `h:23`, `h:25-28`, `h:59`. The trial is not yet defined enough to be run:
- With forced choice a reader must always name a place, so a "false spot" in a blank scan cannot be counted by the same task.
- Four readers give four answers per scan. The 240 of the formula is scans judged once per method. @sec-ch59-g-weak wants each reader reported separately.
- The spot's contrast must put averaging away from both 25 and 100 %; otherwise no method can differ.
Corrected, add after `h:23`:
«سه چیز را هم از پیش معلوم می‌کنند. **پاسخ هر اسکن** رأی بیشتر بیننده‌هاست؛ اگر رأی‌ها برابر شد، قرعه. نتیجه هر بیننده جدا هم گزارش می‌شود. **جزء کاذب** پرسش جداگانه‌ای دارد: در هر تصویر، پس از انتخاب جا، بیننده می‌گوید «لکه را می‌بینم» یا «فقط حدس زدم»؛ «می‌بینم» با رأی دست‌کم دو نفر در اسکن بی‌لکه، یک جزء کاذب است. **روشنایی لکه** با چند اسکن آزمایشی چنان تنظیم می‌شود که میانگین همسایه‌ها حدود ۶۰ درصد پاسخ درست بدهد. این اسکن‌ها در شمارش نهایی نمی‌آیند.»

## UNCLEAR

**U1 (UNCLEAR)** `h:40-52`. Other assumptions change the **size**, not the choice: sheets 1, 2, 3, 5 stay impossible, sheet 4 stays. But the text does not say so. Also 783 + 60 scans need 84 h, 54 h more than planned; at 40 EUR/h that is about 2200 EUR, inside the reserve of 8000. So refusing a gain of 5 is a choice, not a lack of money.
Paste after `h:40`: «ردیف دیگر جدول تعداد اسکن را عوض می‌کند، نه انتخاب برگه را: چهار مدرک دیگر با هیچ‌یک از این عددها در دسترس گروه نمی‌آید.»

**U2 (UNCLEAR)** `h:42-52`. The 300 h of work contain 30 h of scanning; who trains the network, with what data, is said nowhere, though line 1 of the rule forbids the test phantom in training. Paste under the table: «آموزش شبکه عصبی در این جمع نیست. گروه نسخه‌ای آماده را به کار می‌برد؛ اگر باید آن را آموزش دهد، داده و زمان آن هزینه جداست.»

**U3 (UNCLEAR)** `d:5-12`, `d:45`. In the clinic study the makers' share is more than money: one author is an employee and others paid consultants. `d:10`: «شرکت سازنده» → «شرکت سازنده؛ یکی از نویسندگان کارمند آن است». In the stroke study the readers worked together and knew the clinical information, and there was a median of one day between the scans; one half sentence is enough.

## WISH

**S1 (WISH)** `a:35`. Real measured or stated values exist in @sec-ch25-h-sealed: a compact 7 T with 12 L held 5 h. Paste after `a:27`: «در یک آهنربای فشرده ۷ تسلا با ۱۲ لیتر هلیوم، ۵ ساعت اندازه‌گیری شده است (@sec-ch25-h-sealed)؛ پس چند ساعت عدد دور از ذهنی نیست.»

**S2 (WISH)** `g:15`. New 11.7 T work: CEST in four healthy volunteers, MRM, 3 July 2026, 10.1002/mrm.70498 (abstract read). A letter in JAMA Neurology, 21 Sept 2026, 10.1001/jamaneurol.2026.3264, on the basal ganglia could not be opened; it may contain a patient. So keep «در دو مقاله‌ای که باز کردیم» in `b:48`, and do not write "no patient anywhere". `h:67` «هیچ‌کدام هنوز نشان نداده است» → «در منبع‌هایی که باز کردیم، هیچ‌کدام نشان نداده است».

**S3 (WISH)** `z:226`. Three directions of the first draft are missing and can be one sentence each: clinical 7 T with several transmitters, 5 T for the whole body, commercial strong head gradients (300 mT/m, cleared 2024). Paste: «سه نمونه که کنار ماندند: دستگاه‌های ۷ تسلای بالینی با چند فرستنده (@sec-ch33)، ۵ تسلا برای همه بدن، و گرادیان قوی ویژه سر که در آمریکا اجازه عرضه گرفته است.»

**S4 (WISH)** `f:18`. Correct as it stands. The model is offered by its authors for investigational use only; one clause would fit in the table row «وضع»: «داوری‌شده؛ فقط برای پژوهش».

## The nine questions

1. **Verdicts.** Sheet 1: holds, softer number (M4). Sheet 2: holds, evidence is stronger than printed (W1). Sheet 3: holds; submitted, pending, not for sale on 17 Nov 2026; I found no clearance up to late December. Sheet 4: holds; newer favourable study missing (M5). Sheet 5: holds; conditions missing (M6, M7).
2. **Narrowed sentences** (@tbl-ch77-answer). 1 needs "one image, different people". 2 fine after W1. 3 fine. 4 fine. 5 needs "with history". Nothing simulated is called measured; the spot pictures and the hold time are labelled well.
3. **Numbers.** Own route agrees: 6.25; 39; 2.8 h; 1.1 h; 7 times and 30 min; 31 and 42; echo 54.2 and 42.7, 86.1; 1.15; 1.72; 2.3 to 3.1; 2700; 3.5, 62, 7.8 voxels; all intervals; 0.79; 14, 53, 2.4, 1.0 %; scans 120, 234, 312, 783; half-width 6.8; 191.5; 349; 52; 6.7; 2.1 years; exercises 1 to 7. Spot test, own code: 30, 58, and with four times the scan time 98 % (chapter 30, 60, 99); best reader 94 by integral. 10-point limit passes 52 %, "half" is right. Not agreeing: W4, W5. The choice of evidence does not depend on the assumptions (U1).
4. **Studio.** Solvable with the data given; three other answers are accepted, waiting among them. It needs W5 and M1. The group's rule does what the text says for condition one only (W4), and "false spot" is undefined (M11).
5. **Safety.** No sentence permits a person in the bench machine; it is forbidden in the opening box, `i:19`, `s:3`, `z:228`. Too weak: implants (M3), dizziness and exclusions (M2). SAR: `n:10` is enough with the link to @sec-ch37. Nerve and heart: `c:7`, `c:27` right.
6. **Regulatory words.** «اجازه عرضه» for 510(k), «پرونده تحویل داده شده» for the 3 T, dates given: right. No "approved" used. `g:8` «کارایی» for effectiveness: chapter 75 says «اثربخشی»; use that word.
7. **Other chapters.** Agree: 20, 25 (3.5 h, 10 days, 17.9 kJ), 33, 47 (304 and 871 of 1000), 59, 63, 74 (ideal ratio), 75, 76 (40 EUR/h). Tension: 32 (exponent, M4). Chapters 13, 16, 26, 37, 46, 49, 61 only by search or in part: no contradiction met.
8. **Dropped.** The removals I checked were right: 5-fold "effective" gain from networks multiplied like signal, 7 T as "consensus sweet spot", cost proportional to $B_0^2$, implants. Access to MRI for most of the world is the one good idea lost; the studio's distant clinic carries it.
   Writer's "corrected" table: all rows right, but the row "low-helium 3 T already sold" needs "for adults" (M10), and the row on implants says "out" without a replacement (M3).
9. **References.** Opened and supporting the text: boulant2024iseult, obriot2026fmri117, huang2025connectome2, mechtler2026portable, ueffing2026posterior, lyu2026prima, tak2026brainiac, falconnier2026benchmark, fda2026k262622, philips2026horizon, itn2025optive, cea2024iseult, radboud2026magnet14t, triantafyllou2011. Exceptions are the findings above.

Notes for `references/refs.bib`:
- `huang2025connectome2` (first author is Ramos-Llordén; the key misleads but may stay): `note = {Connectome 2.0; online 16 July 2025, author correction 22 July 2025 (10.1038/s41551-025-01484-8). Opened 2026-12-24: full text (PMC12920100): gradient table, stimulation limits in 29 volunteers, echo times and signal, axon diameter index in 10 and 10 different volunteers}`
- `obriot2026fmri117`: `note = {Opened 2026-12-24: full text (PMC13588317), published online 17 September 2026: four volunteers at 11.7 T and four others at 7 T; resolution comparison with two at each field}`
- To add: `ma2026axon` (10.1002/hbm.70553), `sorbyadams2026stroke` (10.1161/SVIN.125.002110).

## Not checked, not opened

- Not opened: JAMA Neurology letter on 11.7 T (no abstract, no full text); Supplementary Figure S4 of Obriot (known from the caption only); a 2025 paper comparing MRI with histology for axon size (search result only). It could supply part of the missing "same tissue" evidence, so the writer should look before keeping `h:10`.
- The publisher's page for Connectome 2.0 failed; the full text was read at PubMed Central.
- From earlier reading or memory, not re-opened today: the products in S3.
- The first draft was read only in part (field, weak field, helium, roadmap sections). Rendered pages were seen only as a small overview of the first twelve; no layout judgement.
- Companion tests were read, not run.
