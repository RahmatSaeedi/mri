# Chapter 69, expert review (power electronics reliability, condition monitoring, statistics, MRI service)

**Counts: WRONG 2, MISLEADING 9, UNCLEAR 3, WISH 5.** Own program `_render/review-ch69-expert/r.py` (nothing imported from the companion); downloads in `_render/review-ch69-expert/dl/`.
The arithmetic is sound: apart from W1 and W2 all numbers I recomputed agree (list at the end). The weak places are the physics of the burnt transistor, what the experiment is said to prove, and two sources read too thinly.

## WRONG

**W1 (WRONG)** `_69-c-rare.qmd`, paragraph on the hospital, and `exr-ch69-5`. Now: «چهار هشدار از پنج هشدار درست بود، فقط به این دلیل ممکن شد که هشدار بی‌دلیل حدود یک در ۹۰۰ بود.»
Problem: the paper did not raise a flag from one examination. An element was investigated only after low signal in three consecutive examinations, or 4 of 5, or 5 of 8, because one low value can be innocent (little tissue near the element). So a rate "per examination" is not the rate of its rule. The paper is a published example of exactly the lesson of this section (repeat before you alarm), and the chapter misses it. The fifth flag was an intermittent fault that was recognised; the authors say the true precision may be higher than 80 per cent.
How I know: page of the journal, sections on the criteria and on Figure 4.
Corrected, ready to paste (replaces the paragraph from «در یک سال و ۸۹۲ آزمون»):
«در یک سال و ۸۹۲ آزمون، پنج هشدار داد و چهار خرابی تأیید شد [@keaveney2024coilqc]. در پنجمی هم خرابی گاه‌به‌گاه دیده شد، ولی آرایه تعویض نشد. یک خوانش کم به‌تنهایی هشدار نبود، چون گاهی فقط بافت کمی کنار آن عنصر بود. هشدار وقتی داده می‌شد که سیگنال عنصر در سه آزمون پی‌درپی، یا در چهار آزمون از پنج، یا در پنج آزمون از هشت کم باشد. اگر هر آزمون جداگانه هشدار می‌داد و فقط ۲ درصد آن‌ها بی‌دلیل بود، حدود ۱۸ هشدار نادرست کنار آن ۴ خرابی می‌نشست.»
Exercise 5 may stay: it says «برنامه دیگری».

**W2 (WRONG, small)** `_69-e-date.qmd`, «تصمیم امروز». Now: «پس سفارش باید پیش از هفته ۶٫۳ داده شود.» $8.03-0.74-0.93=6.36$, and with the printed numbers $7.3-0.9=6.4$. Corrected: «پس سفارش باید پیش از هفته ۶٫۴ داده شود.»

## MISLEADING

**M1 (MISLEADING, the most important)** Lessons a, f, h, j: the transistor burns because the case is 35 K above the air. In the first failure the intake air was near 17 °C, so the case was near 52 °C; in the third near 62 °C (the companion prints 57 °C for module 2). Silicon power transistors are commonly rated for 150 to 175 °C at the junction (from memory). At 40 W even 1 K/W from junction to case adds only 40 K. A designer will not believe that this burns a transistor.
The layer has the same problem. The whole rise from 0.50 to 0.88 K/W must come from the grease. With grease A of DeVoto 2017 (0.270 mm²K/W per µm plus 4.2, layer of 50 µm) a base of 10 cm² starts at 0.018 K/W, so the layer must become 22 times worse; with 2.5 cm², 6 times. A published figure I met only second-hand is +50 per cent after 2000 power cycles.
The story can be saved without changing a number: the sensor sits on the case, away from the hot spot, and the layer fails first under the transistor. Say so in lesson a after «پس راه عبور گرما بدتر شده است»:
«حسگر روی بدنه است، نه روی ترانزیستور. اگر لایه درست زیر ترانزیستور خراب شود، دمای خود ترانزیستور بسیار بیشتر از این ۱۵ کلوین بالا می‌رود. پس ۳۵ کلوین دمایی نیست که ترانزیستور را بسوزاند؛ نشانه‌ای است که راه گرما بد شده است.»
And in the data section, «داستان»: «سرعت و اندازه این فرسودگی فرض داستان است و از هیچ آزمایشی نیامده. در ماژولی با کف چند سانتی‌متر مربع، مقاومت لایه باید چندین برابر شود تا مجموع از ۰٫۵۰ به ۰٫۸۸ کلوین بر وات برسد؛ این بسیار تندتر از فرسودگی معمول است.»

**M2 (MISLEADING)** `_69-a-early.qmd`: «وقتی $\Delta T$ به ۳۵ کلوین می‌رسد و $P$ همان ۴۰ وات است، $R$ به ۰٫۸۸ … رسیده است.» The reading gives only the product $PR$. A constant output fixes the delivered power, not the heat. An ageing transistor or capacitor loses more, and 70 W with a sound layer also gives 35 K. This is a rival the chapter never names. In the story the maker's three reports close it. Add: «این نتیجه به ثابت بودن گرمای ۴۰ وات تکیه دارد. ماژولی که اتلاف آن به ۷۰ وات رسیده باشد هم ۳۵ کلوین گرم می‌شود. برای جدا کردن این دو، توان ورودی را هم باید سنجید: گرما، توان ورودی منهای توان خروجی است. در داستان ما گزارش‌های سازنده بد شدن لایه را نشان دادند.»

**M3 (MISLEADING)** `_69-h-why.qmd` («ماژول تا دمای هوا سرد می‌شود»), `tbl-ch69-swing`, `_69-j-answer.qmd`. 20 K holds only if scan and pause are both several time constants long. My calculation, new against old setting:

| time constant | scan / pause, min | swing new, K | swing old, K |
|:--:|:--:|:--:|:--:|
| 2 min | 10 / 10 | 19.7 | 5.9 |
| 3 min | 10 / 10 | 18.6 | 5.6 |
| 3 min | 5 / 2 | 8.7 | 2.6 |
| 3 min | 3 / 1 | 4.9 | 1.5 |

The ratio 3.3 survives in every row; the 20 K does not. The ten-minute test has the same limit: at 3 min it reaches 96 per cent when new and, if the time constant grows with $R$, about 85 per cent when worn. State 2 minutes instead of «چند دقیقه».
Corrected: «نسخه تازه خروجی را قطع می‌کند. ثابت زمانی گرمایی این ماژول ۲ دقیقه است؛ پس در مکثی ده‌دقیقه‌ای تقریباً تا دمای هوا سرد می‌شود. در مکث‌های یک‌دقیقه‌ای نوسان بسیار کوچک‌تر است، ولی باز هم بیش از سه برابر نوسان نسخه پیشین.»
A designer would plausibly cut the output (energy saving, less mean heat); that part is credible.

**M4 (MISLEADING)** `_69-j-answer.qmd` and the bold answer in `_69-z-closing.qmd`: «این تنظیم نوسان دما را از ۶ به ۲۰ کلوین رساند، نوسان لایه تماس را فرسوده کرد و ترانزیستور داغ شد و سوخت.» The experiment proves setting → slope. It does not prove **swing** → slope: cutting the output also adds a switch-on, with its inrush current, at every scan. `tbl-ch69-links` is honest («محتمل»، «فقط در نوسان بزرگ‌تر»); the answer drops the grades.
Is "proved before the fourth failure" earned? Yes for "this setting makes the reading rise". For "this setting burns the transistor" it rests on three of three earlier failures having followed that rise.
Corrected, for j: «آزمایش ثابت کرد که این تنظیم گرم شدن را تندتر می‌کند. محتمل‌ترین راه آن نوسان دما است، که از ۶ به ۲۰ کلوین رسید؛ ولی روشن شدن دوباره خروجی در هر اسکن هم با همین تنظیم آمده بود و جدا آزموده نشد. برای اقدام اصلاحی این تفاوت مهم نیست: هر دو با برگرداندن تنظیم حذف می‌شوند.» In the closing: «… نوسان دما را از ۶ به ۲۰ کلوین می‌رساند؛ این محتمل‌ترین راه فرسودگی است.»

**M5 (MISLEADING)** `_69-g-test.qmd`, «یک گام دیگر», and lesson i: the state of the **oven** in these 2 + 4 weeks is not given. If it was off, the step confounds again exactly what the lesson teaches to separate. If it was on, the four weeks say more than the chapter claims: slope $0.08\pm0.10$ **with the oven on** limits the oven, with the old setting, to about 0.3 and not 0.7.
Corrected, g: «کوره در این مدت مانند پیش هر روز روشن است.» In j replace the first point of «آنچه هنوز نمی‌دانیم»: «اثر کوچک کوره کنار گذاشته نشده است. آزمایش فقط تا حدود ۰٫۷ کلوین در هفته را رد کرد؛ چهار هفته پس از اصلاح، با کوره روشن، این مرز را به حدود ۰٫۳ رساند. اگر کوره فقط همراه تنظیم تازه اثر کند، این مرز درباره آن چیزی نمی‌گوید.»

**M6 (MISLEADING)** Independence of successive mornings carries ±0.29, ±0.10 and the band, and is named only for the limit in lesson b. With correlation 0.5 from one morning to the next (my simulation): error of an effect 0.42 instead of 0.29 (software still 3.5 errors); the band that should hold 95 per cent holds 78 per cent for a true line and 61 instead of about 70 per cent for the curved wear. The conclusion survives; the printed errors do not.
An internal check exists: the two pairs of like periods (1.13 and 1.39; −0.24 and −0.20) give an error of 0.13 for an effect, from only two differences.
Add in g after «عدم قطعیت هر اثر هم ۰٫۲۹ است»: «این عدد فرض می‌کند خطای هر صبح از صبح پیش مستقل است. اگر همبستگی دو صبح پی‌درپی ۰٫۵ باشد، عدم قطعیت به ۰٫۴۲ می‌رسد؛ اثر نسخه تازه هنوز بیش از سه برابر آن است.» Add in e under «چیزی که نوار نشان نمی‌دهد»: «نوار، خوانش‌های مستقل را هم فرض می‌کند؛ با خوانش‌های همبسته باید پهن‌تر باشد.»

**M7 (MISLEADING)** `_69-k-learned.qmd`: «از هر ۱۰۰ هشدار مدل اول در آن داده، ۵۹ هشدار درست است.» The main text gives our number as a fact; the reader learns only in the data section that the paper prints 90.
Recomputed from its Table 1 (LSTM: precision 90.10, recall 84.16, FP 1.33, TP 84.17; share 2.2 per cent): $0.022\times0.8417/(0.022\times0.8417+0.978\times0.0133)=0.587$. For 90 per cent the false rate would have to be 0.21 per cent. The other rows differ too: FCN 48 against 75.5, ResNet 45 against 75.7, TCNN 70 against 82.6. **Our sum is right and the paper is not shown to be wrong:** the caption says averages over ten folds, and a mean of ten precisions is not the precision of the means. Example: all false alarms in one fold of ten gives a mean precision of 91 per cent with 59 per cent pooled. In the group's next paper the share of broken sequences runs from 0.2 to 8.2 per cent between folds.
Corrected, main text: «مقاله می‌گوید ۹۰ درصد هشدارهای این مدل درست بود. از نرخ‌های میانگین همان جدول، با شمارش @sec-ch69-c-rare، ۵۹ درصد به دست می‌آید. این دو لزوماً متناقض نیستند: عددهای مقاله میانگین ده بخش داده‌اند، و میانگین ده نسبت با نسبت میانگین‌ها برابر نیست.» Data section, replace the last sentence: «اگر بیشتر هشدارهای بی‌دلیل در یکی از ده بخش باشد، هر دو عدد می‌توانند درست باشند. مقاله عدد هر بخش را چاپ نکرده است.»

**M8 (MISLEADING)** Same place: the model is offered as an answer to «خودش خرابی را پیش‌بینی می‌کند؟», with the column «خرابی‌های دیده‌شده». The data are sequences labelled normal or defective; no time before failure is reported. It recognises a coil that is already defective. Add: «این مدل آرایه‌ای را که اکنون خراب است می‌شناسد. مقاله نمی‌گوید چند روز پیش از خرابی هشدار می‌دهد.»

**M9 (MISLEADING)** Box, GE HealthCare: the footnote of the page also says that data were collected for six months and extrapolated to a year. Add after «در سال ۲۰۲۰ است»: «داده شش ماه گردآوری و به یک سال تعمیم داده شده است.»

## UNCLEAR

**U1** `_69-h-why.qmd`, use of Card 2017. Fair as far as it goes, and the chapter admits that it read only the annotation. I could not open the paper either (the journal refused, 403). The annotation says more than the chapter: the author values the method for teaching and doubts its use for root cause analysis in health care. A search excerpt of the article says it should not be used there at all; I did not verify this. Corrected: «مقاله‌ای در [BMJ Quality & Safety]{.ltr} این روش را برای آموزش مفید می‌داند، ولی برای یافتن علت ریشه‌ای رویدادهای پزشکی نه، چون پیچیدگی رویداد را بیش از حد ساده می‌کند [@card2017whys].» The next sentence, one answer for each "why", is the chapter's own argument; begin it with «به نظر ما».

**U2** `_69-i-proof.qmd`: «به طور میانگین هر ۱۲ هفته». The three failures came in 33.6 weeks, a mean of 11.2. Write «تقریباً هر ۱۲ هفته» at the first use.

**U3** `_69-k-learned.qmd`, remote access. The three sentences are correct but not enough: real remote service does send commands. Replace the second and add a fourth: «دوم، راهی که خوانش‌ها را بیرون می‌برد باید از راه فرمان دادن جدا باشد. … چهارم، اگر سرویس از راه دور چیزی را عوض می‌کند، فقط با اجازه کسی که کنار دستگاه است، وقتی هیچ‌کس در تونل یا پشت کابینت نیست، و با ثبت نام و زمان. قانون‌های امنیت در @sec-ch75 می‌آیند.» The plan says that security has no home. It has one: old chapter 75 has a section on it (`sec-75-cyber`) and 72 a note. 41, 43 and 62 only say that they do not treat it. Tell the writer of 75.

## WISH

**S1** Published studies the box lacks. I read the first in full text, the second as a conference abstract, the last two only as abstracts.
- Rücker, Pflüger, Maier, J Digit Imaging 2021, doi 10.1007/s10278-020-00411-4, PMC7887121: **peer-reviewed** sequel of Kuhnert 2020; 68 scanners, 57 sound coils and only **11 that broke**; LSTMFCN found 80.7 per cent with 0.14 per cent false alarms (99.35 per cent correct). Prefer it to the preprint, or put it beside it: "11 failures" answers question 1 of the five.
- Nelson et al., ISMRM 2024, abstract 1575, doi 10.58530/2024/1575: coil failure seen in patient images; 99 per cent correct when images of one case were in both training and test, **55 per cent when cases were kept apart**. The best possible example for question 4 of the five.
- Med Phys 2023, doi 10.1002/mp.16361: trained on simulated coil faults, 91.7 per cent correct on 109 unseen images; radiographers about 60 per cent.
- IEEE JBHI 2026, doi 10.1109/jbhi.2025.3637215: remaining life from CT and MRI operating data; the abstract gives no alarm counts.

For cold head, helium and gradient amplifier I also found **no** reviewed clinical study with true and false alarms (web, Europe PMC, OpenAlex; patents and one maker's claim only). The sentence of the box may stay.

**S2** The ratio of the wear rates is defensible, and the chapter could say so. Published power-cycling laws take life as swing to a negative power; Semikron Danfoss AN 21-001 uses 4.3, with an even longer life at small swings. $(20/6)^{n}$ gives 11, 177 and 412 for $n=2$, 4.3 and 5; the story's 27 corresponds to $n=2.7$. Those laws are for solder and bond wires, not grease. For the data section: «نسبت ۲۷ میان دو آهنگ، در قانونی توانی، توان ۲٫۷ برای نوسان دما می‌خواهد. برای لحیم و سیم‌های درون ماژول‌های توان، سازنده‌ای توان ۴٫۳ به کار می‌برد؛ برای خمیر عددی نیافتیم.» This needs a new reference.

**S3** Lesson e tests on modules 2 and 3 only. Add: «ماژول اول را کنار گذاشتیم، چون از ۲۲٫۶ کلوین آغاز کرد. ماژول چهارم هم عمر کامل ندارد: پیش از خرابی بیرون آمد. در فهرست عمرها باید نوشت «دست‌کم ۶ هفته»، نه «۶ هفته» (@sec-ch68).» The coverage «۶۷ درصد» came out as 70 in my 3000 trials; «حدود دو سوم» is safer. Control charts can stay in 60; I saw no overlap that needs cutting.

**S4** Dropped from the old text, needed, and not planned for 70 to 72 as far as I could see: (a) a mark for a dead sensor, so that 0 or −999 never enters a trend; (b) persistence and different on and off levels against alarm floods; (c) self-test at switch-on and on command, which the outline bullet b1 names and the chapter has only as the morning test; (d) a map of readings for MRI: `tbl-ch69-early` has three rows, the old one covered gradient, RF, coils and image. For (a), in lesson a: «حسگر قطع‌شده را با صفر ثبت نکنید؛ کنار هر خوانش بنویسید که معتبر است یا نه. وگرنه خط روند، صفرها را هم داده می‌گیرد.» For (d) add rows for current error of the gradient amplifier at a fixed pulse, reflected over forward power, and noise of each array element.

**S5** Safety: I found nothing a reader could carry out inside a cabinet; exchanges are left to the authorised engineer. A pointer for stored charge is missing. In the warning box: «ماژول خاموش هم ممکن است بار ذخیره‌شده داشته باشد (@sec-ch64).» Also say in g that the maker agreed to the change of version and setting.

## Sources

| Key | Opened | Verdict |
|:--|:--|:--|
| keaveney2024coilqc | page of the journal with full text | numbers right; the alarm rule is missing (W1) |
| kuhnert2020coils | full text | numbers right; see M7, M8 |
| devoto2017grease | full text, archived copy (the cited OSTI link now gives 404) | right: damage seen after 30 cycles, shape largely stable from 30 to 100, no change of resistance given. "Additional voiding and movement" was still seen up to 100: add «هرچند حفره‌ها و جابه‌جایی تازه هم دیده شد». Change the link to the record page osti.gov/biblio/1378438 |
| beyer2017coldhead | full text | right |
| ge2024onwatch | page | right, incomplete (M9) |
| card2017whys | annotation only | U1 |

## Recalculated and in agreement
13.5 alarms a year; 0.16 and 0.93; the whole of `tbl-ch69-trade` and the best limits 1.5, 2.0, 2.4; 9 of 29; slope 1.17 ± 0.07; all four rows of `tbl-ch69-dates`; 62 weeks to 22.6 K; lives 9.2, 12.4, 12.0; 3.5 to 4.3 weeks from 30 K to failure; effects 1.48 and 0.11; `tbl-ch69-wait`; drift example; $e^{-t/T}$ values; 59 and 22 of 100; worked examples 1 to 3; exercises 1 to 8.

## Not checked
Card's full text; the original grease power-cycling papers; the full texts of the 2023 and 2026 papers in S1; the junction ratings (from memory); the maker's page beyond its text. I did not re-run the companion program, read the finished neighbours 31, 35, 41, 57, 62, 64, 67 in full (searched only for the points above, and used the handover numbers of 67 and 68), or look at every page image closely (contact sheets of pages 19 to 42 only).
