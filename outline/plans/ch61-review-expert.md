# Chapter 61: expert review (2026-12-24)

Counts: WRONG 3, MISLEADING 9, UNCLEAR 7, WISH 4. Own program: `_render/review-ch61-expert/check.py` (nothing imported from the companion).

**Overall.** The central answer stands. Row 1 is the only row of the eight that lost its evidence, and no row or daily reading would show it. All printed arithmetic was recalculated and agrees. The faults lie in the join to chapters 58 and 60, in what the studio's rule means, in one calculation offered as closed by one test, and in the published study.

## The eight rows against the three changes (question 1)

| Row | Interlock switch, 45 | Cable, 61 | Version 4, 70 | Verdict |
|---|---|---|---|---|
| 1 length, day 12 | no | in the path; excused by a reason (position comes from frequency) | in the path, **not repeated** | lost |
| 2 warm gradient, day 12 | no | no | no | stands |
| 3 timing, day 11 | no | no | no | stands |
| 4 permission loops, day 45 | tested the same day | no | no | stands, but see M4 |
| 5 to 8, day 71 | no | tested after it | tested after it | stand for version 4; the group rightly reads them again for 4.1 |

159.1 x 0.975 = 155.12, so 155.1 follows. Error 4.9 is above both 4 and 3.2. Same raw data through both versions separates the reconstruction from amplifier and magnet: sound. A factor lost at a new installation is a plausible fault. Its **physical origin** as printed is not (W1).

## WRONG

**W1 (WRONG)** `_61-j-answer.qmd`, paragraph «نسبت دو طول ۰٫۹۷۵ است»; also `_61-z-closing.qmd`, data list, and ledger A-6101. Now: «سیم‌پیچ و تقویت‌کننده ساخته‌شده، با هر فرمان، ۲٫۵ درصد کمتر از طرح گرادیان می‌دهند.»
Problem: this contradicts chapter 58. There a sound coil scatters by 0.47 % in efficiency, so -2.5 % is more than five standard deviations. The chapter 58 reader has learned that such a loss means a shorted turn (one turn costs 0.03 to 3 %). The final test of chapter 58 also refuses an amplifier whose current is more than 0.6 % from the command. The reader will also ask why row 2 did not show 2.5 %.
How I know: `_58-c-groups.qmd`, `_58-i-answer.qmd` (table of the new test), `companion/ch58/expected`.
Repair: put the constant difference in the conversion from command to current, before calibration, and say why row 2 cannot see it.
Corrected, ready to paste: «نسبت دو طول ۰٫۹۷۵ است. در تنظیم‌های نسخه ۳ همین عدد پیدا شد: ضریب کالیبراسیون گرادیان محور تونل. در این داستان، مبدل کنسول و تقویت‌کننده، پیش از کالیبراسیون، با هر فرمان ۲٫۵ درصد جریان کمتری از طرح می‌دهند. این اختلاف ثابت است و با گرم شدن تغییر نمی‌کند. برای همین ردیف ۲، که فقط **تغییر** از سرد تا گرم را می‌سنجد، آن را نشان نمی‌دهد. نسخه ۳ با این ضریب طول را درست می‌کرد. نسخه ۴ از نو نصب شد و ضریب آن ۱ ماند.»
In the data list: «کاهش ۲٫۵ درصد جریان نسبت به طرح، پیش از کالیبراسیون، فرض ماست؛ آزمون @sec-ch58 انحراف را پس از کالیبراسیون می‌سنجد.»
Where the text says «گرادیان ساخته‌شده» (table caption, self-test 3) it may stay.

**W2 (WRONG)** `_61-m-examples.qmd`, @exm-ch61-amplifier, answer. Now: rows 1, 2, then 5, 6, 8, perhaps 4. Rows 3 and 7 are passed over in silence.
Problem: the 1.59 microseconds of row 3 is, in chapter 58, the error of the receiver «نسبت به گرادیان خواندن». A new amplifier can have another delay, so the quantity passes through the change. The oscilloscope test of the console alone will not show it. The example also breaks its own rule of one line of reason for each row left out.
How I know: `_58-f-rows.qmd`, first paragraph. That amplifier delay is of the order of microseconds is from memory.
Corrected, ready to paste (after the sentence on rows 5, 6 and 8): «ردیف ۳ هم به بررسی نیاز دارد: حد ۱٫۵۹ میکروثانیه درباره زمان گیرنده نسبت به گرادیان است (@sec-ch58)، و تقویت‌کننده تازه ممکن است تأخیر دیگری داشته باشد. این بار باید زمان جریان گرادیان را هم روی اسیلوسکوپ دید، نه فقط فرمان کنسول را. ردیف ۷ تکرار نمی‌شود: یکنواختی روشنایی از سیم‌پیچ گیرنده و نقشه حساسیت می‌آید؛ آزمون‌های ۱، ۵ و ۸ اثر پیش‌بینی‌نشده را نشان می‌دهند.»

**W3 (WRONG)** `_61-z-closing.qmd`, self-test of the supplementary lesson, answer 3. Now: «از ۵۶ بیمار به دست آمده».
Problem: 56 is the number of **examinations**. They come from 50 patients (144 examinations, 132 people). This is the independence lesson of 61-f, missed in the chapter's own example.
How I know: full text (Europe PMC), table 1 and results.
Corrected: «از ۵۶ تصویربرداری به دست آمده و سهم درست می‌تواند بیش از ده درصد کمتر یا نزدیک ده درصد بیشتر باشد. این ۵۶ تصویربرداری از ۵۰ بیمار است؛ پس همه آن‌ها هم کاملاً مستقل نیستند.»

## MISLEADING

**M1 (MISLEADING)** Studio, answer 1 (`_61-s-studio.qmd`), and everything that uses 2.5 %. Now: «عدم قطعیت استاندارد تغییر حجم حداکثر ۲٫۵ درصد است.»
Problem: with the rule "report above 2u" and u = 2.5 %, a true decline of 5 % is reported in only **50 %** of cases. The demand was «دیدن کاهش ۵ درصد». This is how «خواسته روی کاغذ برآورده می‌شود» can be printed for the halved limit, which sees the decline in 69 % of cases. It is the fault lesson a warns of: the demand is met, the need is not.
How I know: chance = 1 - Phi(2 - 5/u). u = 2.5: 50 %; 2.0: 69 %; 1.76: 80 %; **1.52: 90 %**; 1.37: 95 %.
Corrected answer 1: «**۱. خواسته.** اگر عدم قطعیت تغییر ۲٫۵ درصد باشد، کاهش درست ۵ درصدی درست روی مرز گزارش می‌افتد و فقط در نیمی از موارد گزارش می‌شود. این برای آزمایشگاه کافی نیست. پس احتمال را هم در خواسته می‌نویسیم: کاهش درست ۵ درصدی دست‌کم با احتمال ۹۰ درصد گزارش شود. برای این کار باید ۵ درصد دست‌کم $2+1.28=3.28$ برابر عدم قطعیت باشد: عدم قطعیت تغییر حداکثر ۱٫۵ درصد. تغییر، اختلاف دو حجم است؛ پس یک حجم حداکثر $1.5/\sqrt2=1.1$ درصد عدم قطعیت دارد. شرط: پرتقال ۸۰ تا ۲۷۰ میلی‌لیتری، پس از چهار تصویر، در دمای اتاق همان روز.»
Corrected answer 3, halved limit: «با حد $\pm0.5$ درصد، $u_\Delta$ به ۲٫۰ درصد می‌رسد. کاهش ۵ درصدی با احتمال ۶۹ درصد دیده می‌شود و خواسته هنوز برآورده نمی‌شود. اجرای این حد هم دشوار است: حد پذیرش باید …» (rest unchanged).
Follow-up: task 1 must ask for the chance («بنویسید کاهش درست ۵ درصدی با چه احتمالی باید گزارش شود»); marks row 2 «با حد خواسته خودتان مقایسه شده است»; exercise 7 «کمتر از ۱٫۵» (1.41 %, seen with 94 %); the 1.7 % of work «ت» (see M2). Handover values do not change. The choice of 90 % is mine; any stated chance will do.

**M2 (MISLEADING)** Studio, answer 4. Now: work «ت» «تنها کاری است که کل روش را با پاسخی مستقل مقایسه می‌کند».
Problem: the eight fruits are compared on one day. The user's need is a **change** in one fruit over weeks, and lesson a is built on that difference. Work «ت» validates the level, not the change. The limit 1.7 % follows the weak demand of M1. With 1.1 % and a true scatter of 0.85 %, eight fruits would still fail in about one case in ten; the scatter of the water method adds to this.
Corrected, ready to paste: «کار «ت» صحه‌گذاری حجم **در یک روز** است و حذف نمی‌شود. ولی نیاز کاربر، تغییر حجم است. پس با یک ساعت باقی‌مانده، بطری انعطاف‌پذیری را پر از آب تصویر می‌کنیم، ۵ درصد آب آن را با ترازو کم می‌کنیم و هوای آن را بیرون می‌دهیم، و دوباره تصویر می‌گیریم. اگر روش این کاهش معلوم را درست نخواند، برای پرتقال هم به کار نمی‌آید. این آزمایش هنوز اثر ده هفته را نشان نمی‌دهد؛ آن را بطری مرجع و خواندن پایانی با آب بررسی می‌کنند.»
Then the reserve hour is gone; say so, or shorten «ت» to six fruits (3 hours).

**M3 (MISLEADING, safety)** `_61-i-calculation.qmd`, paragraph «پس محاسبه پرسش را حذف نکرد». Now: «این پرسش تازه را می‌توان آزمود: منبع تغذیه را در مدار آزمایشی قطع می‌کنیم …»
Problem: one injected cause does not show that more than two thirds of **all** common failures reveal themselves. The supply is also exactly the cause chapter 62 had already removed. The other deciding assumption is not named: only one tenth of the failures is common. That is a borrowed value, not measured. With 90 % revealed, a share above about one third already misses the goal. A reader could close a safety row with one test.
How I know: `_62-j-answer.qmd` («فرض‌اند»; list of common causes); own calculation: share 0.1 gives 3.0e-5, 0.3 gives 9.0e-5, 0.4 gives 1.2e-4.
Corrected, ready to paste: «این پرسش تازه را می‌توان **تا حدی** آزمود: در مدار آزمایشی، علت‌های مشترکی را که می‌شناسیم یکی‌یکی می‌سازیم، مانند افت تغذیه، گرما و آستانه نادرست، و هر بار می‌بینیم فرمان [RF]{.ltr} قطع می‌شود یا نه. یک آزمایش موفق فقط درباره همان علت است و درباره علتی که نمی‌شناسیم چیزی نمی‌گوید. فرض دیگری هم در محاسبه هست: فقط یک‌دهم خرابی‌ها مشترک‌اند. این عدد روی این دستگاه اندازه گرفته نشده است. تا وقتی این دو فرض مدرک ندارند، ردیف باز می‌ماند.»
Also «دست‌کم دوسوم» should be «بیش از دوسوم», as in chapter 62 (exactly two thirds gives 1.0007e-4).

**M4 (MISLEADING, safety)** Row 4, 20 of 20, is never judged, though lesson f teaches how.
Problem: 20 of 20 shows only that at least **86.1 %** of openings cut the RF (95 % confidence). It is the only safety row, and the reader leaves with "20 of 20" as strong evidence.
Corrected, new paragraph after @tbl-ch61-need: «همین حساب را درباره ردیف ۴ انجام دهید. ۲۰ موفقیت از ۲۰ بار فقط نشان می‌دهد، با اطمینان ۹۵ درصد، که در دست‌کم ۸۶ درصد دفعه‌ها [RF]{.ltr} قطع می‌شود، چون $0.86^{20}\approx0.05$. برای حفاظت، این ادعای ضعیفی است. آن آزمون نشان می‌دهد حلقه‌ها درست وصل شده‌اند؛ مطمئن بودن حفاظت را طرح آن و آزمون‌های دوره‌ای باید پشتیبانی کنند (@sec-ch62).»

**M5 (MISLEADING)** Opening, log of events. Now: «گزارش رویدادها فقط سه تغییر دارد», the first on day 45.
Problem: chapter 60 prints the log of the first sixty days of the same machine: days 15, 36, 40 and 44. A switch on day 45 is not in it, and those four events are not here. The clue "only three" is false for a reader who remembers. The cable on day 61 fits chapter 60 well.
Repair: move the switch to day 65 and name the period. Corrected: «چهار رویداد شصت روز نخست را در @sec-ch60 دیدیم؛ هیچ‌کدام قطعه‌ای در مسیر آزمون‌های این پرونده را جایگزین نکرد. پس از آن سه تغییر ثبت شده است:» then day 61 cable, day 65 switch, day 70 version 4. Change ۴۵ to ۶۵ in both tables. Alternative: keep day 45 and add the row to @tbl-ch60-log (coordinator).

**M6 (MISLEADING)** `_61-k-documents.qmd`. Now: «کنترل طرح دیگر بند جدایی در مقررات آمریکا ندارد و از راه ISO 13485 خواسته می‌شود.»
Problem: 820.30 is gone, but 21 CFR 820.10(c) is a paragraph of its own on design and development. It says for which devices clause 7.3 is binding: class II, class III and certain class I.
How I know: text of 820.10 at Cornell LII; FDA's QMSR page names 820.10(c).
Corrected: «سوم، بند قدیم کنترل طرح، ۸۲۰٫۳۰، دیگر در مقررات آمریکا نیست. اکنون بند ۸۲۰٫۱۰ برای دستگاه‌های رده ۲ و ۳ و بعضی دستگاه‌های رده ۱، بند ۷٫۳ استاندارد [ISO 13485]{.ltr} را الزامی می‌کند.» Correct the row "Design control" of the plan too.

**M7 (MISLEADING)** @tbl-ch61-published. Three cells say more than the paper.
- «شرایط … بیماران بیمارستان و گروه سالم»: 24 of the 38 healthy people were scanned at the **manufacturer's** headquarters, not at the bedside.
- «پاسخ درست: سی‌تی یا MRI ۱٫۵ یا ۳ تسلا»: true for patients. For those 24 volunteers the paper states no conventional image.
- «رضایت آگاهانه در بخش پژوهشی»: right, but a second ethics board approved the scans at the company. The company also supported the study, and several authors work for it or founded it. This belongs in a lesson on who may judge (self-test 3 of lesson a).
How I know: Methods, results and competing interests in the full text.
Corrected cells: شرایط: «بیماران بیمارستان، ۱۴ فرد بی‌ضایعه از همان بیمارستان و ۲۴ داوطلب سالم در محل سازنده؛ ۱۴۴ تصویربرداری از ۱۳۲ نفر». پاسخ درست: «برای بیماران، سی‌تی یا [MRI]{.ltr} با میدان ۱٫۵ یا ۳ تسلا؛ برای داوطلبان سازنده، مقاله تصویر مرجعی گزارش نمی‌کند». اجازه: «دو کمیته اخلاق پژوهش؛ رضایت آگاهانه در بخش پژوهشی». New row: «وابستگی | سازنده دستگاه از پژوهش پشتیبانی کرده و چند نویسنده از آن شرکت‌اند».
The counts 45/56, 85/88, 16/22, 29/34 and the interval 68 to 90 are right. Fisher two-sided p = 0.31 is right if examinations are independent; add «اگر تصویربرداری‌ها را مستقل بگیریم».

**M8 (MISLEADING)** `_61-e-change.qmd`, self-test 1, answer in `_61-z-closing.qmd`. Now: «مدرک قدیم با ولت‌سنج قدیم معتبر است».
Problem: true only if the old voltmeter was sound. If it was replaced because it read wrongly, every row read with it is in doubt. This is a standard audit question.
Corrected: «ردیف ۲. نخست بپرسید چرا تعویض شد. اگر ولت‌سنج قدیم در وارسی پایانی درست بود، مدرک قدیم معتبر می‌ماند و فقط خواندن‌های بعدی به کالیبراسیون ولت‌سنج تازه وابسته‌اند. اگر خراب بود، ردیف ۲ و هر خواندن دیگری با آن، پس از آخرین وارسی سالم، بی‌مدرک می‌شود.»

**M9 (MISLEADING, safety)** `_61-j-answer.qmd`, key idea, and the summary. Now: «پرونده کامل پرونده‌ای نیست که … هر ردیف آن باید به دستگاه و نسخه امروز تعلق داشته باشد …»
Problem: this defines a complete file by currency alone. It drops lessons a, c and d (missing demands, blind tests). The chapter's last words on completeness carry no limit; the warning stands only on page 8. A self-builder may conclude that a current file is enough.
Corrected key idea: «پذیرفته شدن همه ردیف‌ها کافی نیست. هر ردیف باید به دستگاه و نسخه امروز تعلق داشته باشد، یا دلیلی نوشته‌شده بگوید چرا مدرک قدیمی هنوز معتبر است. چنین پرونده‌ای هم فقط درباره خواسته‌هایی حرف می‌زند که در آن نوشته شده‌اند.»
To add at the end of the summary: «پرونده دستگاه رومیزی، حتی وقتی همه ردیف‌هایش برای امروز مدرک دارند، فقط درباره فانتوم و میوه است. هیچ خواسته‌ای درباره ایمنی انسان در آن نیست. پس کامل بودن آن نشان نمی‌دهد که انسانی می‌تواند در این دستگاه قرار گیرد.»

## UNCLEAR

**U1** Table @tbl-ch61-file, row 6. The 102 of chapter 57 is the middle pixel **divided by the reference tube**. Without it the same machine gives 51 and fails. Corrected: demand «نسبت سیگنال به نوسان زمانی، پس از تقسیم بر لوله مرجع: دست‌کم ۸۰»; read from «سری ۱۰۰ تصویر، با لوله مرجع».

**U2** Same table, row 7: 96.8 comes from another simulated sheet than the 97 of 100. The new sheet of chapter 59, which holds the 97, prints **96.9**. Use ۹۶٫۹ (source `ch59/expected/h_new_rows.txt`; the handover value is of the other sheet).

**U3** Row 5 says 100, while chapter 59 prints 24.3 for the same package on its sheet. Different phantom, pixel and region. Add to the data list: «نسبت ۱۰۰ از بطری و توالی @sec-ch57 است؛ نسبت ۲۴ در @sec-ch59 از فانتوم و پیکسل دیگری است.»

**U4** `_61-j-answer.qmd`, rival «تغییر میدان آهنربا». Chapter 58 taught that an equal change everywhere leaves the distance unchanged. Corrected: «تغییر **اختلاف** میدان آهنربا میان جای دو لوله». For 4 mm it would need 40 microtesla, 800 ppm. Same words in self-test answer 2.

**U5** `_61-j-answer.qmd`, what the group did, 1 and 2. A new installation loses the settings of all three axes, and chapter 58 also needs the known shape correction (about 3 mm). Corrected: «۱. همه تنظیم‌های نسخه ۳ را با نسخه ۴ مقایسه کرد: ضریب هر سه محور و اصلاح شکل گرادیان. ضریب محور تونل را برگرداند و نسخه را ۴٫۱ نامید. ۲. آزمون طول را تکرار کرد، و طول را در دو راستای دیگر هم خواند.»

**U6** `_61-f-count.qmd`: «۱۲۰ سال کاری»; chapter 62 prints 82 years for the same 30,000 mornings. Corrected: «۱۲۰ سال با ۲۵۰ روز کاری، یا ۸۲ سال اگر هیچ روزی تعطیل نباشد». Lesson i: «کسی این همه سال صبر نکرد.»

**U7** `_61-k-documents.qmd`, Regulation 910/2014: «ما متن نخست را خواندیم» hides that it has been amended. Corrected: «برقرار، با اصلاح مقررات [(EU) 2024/1183]{.ltr}؛ ما متن نخست را خواندیم». (The amendment is from memory; EUR-Lex gave me an empty page.)

## WISH

**H1** `_61-h-deviation.qmd`: the chain also does not show **when** a row was written or **who** wrote it. Add: «زمان و نویسنده را هم ثابت نمی‌کند؛ برای آن‌ها ثبت خودکار زمان و امضا لازم است.» In the toy version a change of exactly 97 stays unseen (154 to 251); one clause would show why the real function has so many digits.

**H2** `_61-f-count.qmd`, 59 images of one spot in one place: they may be independent in noise and still not represent other places. Better: «۵۹ تصویر از یک لکه در یک جا، فقط درباره همان جا مدرک است.»

**H3** Self-test 2 of lesson f can carry a number: extending 59 to 93 after one miss raises the false acceptance from 5 to 7.5 %.

**H4** Definitions of the two words agree in sense with ISO 9000. One line would help: both ask for objective evidence, the first for specified requirements, the second for a specific intended use. So "validated" without a named use says nothing. For the bench machine only this may be said: «برای سنجش حجم میوه، در این شرایط، صحه‌گذاری شده است.»

## Answers to the special questions not covered above

- **Agreement with 57 to 60, 62.** Right: 159.1, 159.2, 154.1, 0.3 %, limit 1 %, 1.59 and 0.01 microseconds, 100, demand 80 (acceptance 86 and 92), 97 of 100 with rule 95, limit 87.5, reading scatter 0.5 mm, share 0.4 mm, 3 in 100,000. Not matching: W1, M5, U2, U6.
- **Statistics.** 59, 93, 124, 153, 181; 92.4 %; 17, 36, 96 %; 299; limits 4.3 to 15.7; r 0.999 and 0.90; 4.2 mL; about 24 fruits (22 already suffices): all confirmed.
- **Studio arithmetic.** 2.06, 2.9, 2.0, 0.85, 1.2 %; 39, 98 %; edge table; 3.1 %; hours and minutes: confirmed. Solvable. Other good answers: the marks fit a bottle or an outside standard, but the 2.5 % and the "halve the limit" row tie them to the sample answer. Accept any stated chance of detection.
- **What was dropped** from the first draft (V drawing, tenfold cost, 4:1 rule, IQ/OQ/PQ, 510(k) list) is wrong, unsourced, or placed in 56, 57, 75 by the plan. I checked only IQ in 56.

## References, claim against source

| Key | Result |
|---|---|
| fda2026qmsr | page read: in force 2 Feb 2026, by reference to ISO 13485: right; see M6 |
| fda2026csa | page and PDF read: issued 3 Feb 2026, supersedes 24 Sep 2025; not for device software functions; supersedes section 6 of the 2002 text: right |
| fda2002gpsv | reprint read: 3140, 242 (7.7 %), 192 (79 %), 1992 to 1998: right |
| fda2023simulation | Federal Register notice read: physics-based yes, statistical and machine learning no, risk-informed: right |
| ecfr2026part11 | eCFR blocked me; 11.10(e), 11.50, 11.70 read at Cornell LII: right; 11.100 (one person) from memory |
| eu2014eidas | EUR-Lex empty; article 25(1) and (2) read at legislation.gov.uk: right; see U7 |
| eu2026eudralex4 | page read: Annex 11 of January 2011 still listed, no Annex 22: right |
| iso13485_2016 | page read: edition 3, confirmed 2025: right |
| iec62304_2015 | page read: edition 1.1: right |
| vde2026_62304 | article of 22 July 2026 read: working draft: right. Other sites contradict each other on the stage; none shows a published edition 2 |
| bland1986agreement | author's page read: limits, root(3s2/n), limit defined in advance: right |
| mazurek2021haemorrhage | full text obtained (Europe PMC), read in the passages on subjects, consent, blinding, versions, results, interests: numbers right; see W3, M7 |

## Not checked

Full texts of ISO 13485, ISO 9000, IEC 62304 and the 2023 simulation guidance; the amended Regulation 910/2014; most figures in print (only pages 6 to 17 small and pages 21, 24, 26, 27 were looked at); the companion tests were read, not run; the 2021 paper was searched by keyword, not read end to end, so "no reference image for the volunteers" means I found none; no search for its later corrections.
