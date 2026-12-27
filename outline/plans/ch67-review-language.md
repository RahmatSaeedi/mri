# Chapter 67, language review

Counts: WRONG 9, MISLEADING 20, UNCLEAR 16, WISH 4 (49 rows). Read: every sentence, the words of the 12 `.tex` files, print p08 to p44 (each page once).
Place = letter of the file in `chapters/67/` and line (`j:37` = `_67-j-answer.qmd`, line 37; `m` = main file). Corrected texts already use the table of terms below, which is binding for 67 to 72.

## The seven questions in short

1. **Question.** Opening, answer and summary ask the same thing in the same words. But the verb «برمی‌گرداند» is never defined and has other meanings in the chapter (M1), and "one change" is in truth three things (M2). The answer is not given away; the third point of the opening list prepares it fairly.
2. **Which machine, which hours.** Good: a:46, table `log`, table `linac`, b:80. Not clear: M9 (the paper cabinet "was" down), U1 (work goes on day and night), U2 (fans run all year).
3. **Permission.** W5, W6, M6, M7, M8. The warning box of the opening is good apart from M6.
4. **Title and headings.** The title names a term that the chapter never uses and calls the supplementary lesson the main subject. Proposal below.
5. **Key ideas.** a, d, f good. b, c, e, g, i lose a condition or a word: M10 to M14.
6. **Assumed numbers.** Named as assumed where they first stand: yes in m, a, f, g. Missing: h:45 (W4), e:7 (M15), j:43 (M4).
7. **Print.** Confirmed in one place, figure `bars` (W1). Every other place of this kind was searched: only f:19 is at risk (see "Print").

## WRONG

**W1** Figure `bars`, lines 14 and 23, p32. Now, in the source: «نقشه A: ۲۲۲۷ ساعت». In print the reader meets «نقشه», then «۲۲۲۷», then «:A»: the number and the letter have changed places, for both drawings. How I know: enlarged page image. A Persian digit directly after a Latin letter joins the Latin run. Corrected labels: «نقشه A، در مجموع ۲۲۲۷ ساعت» and «نقشه B، در مجموع ۱۱۴۶ ساعت» (a Persian word between letter and digits).

**W2** j:37. Now: «این بیش از بازگرداندن همه خرابی‌های فن است.» Problem: "more than bringing all fan failures back". Corrected: «این کاهش از همه ساعت‌هایی که ۱۶ خرابی فن می‌سازند، یعنی ۲۶۴ ساعت، بیشتر است.»

**W3** j:41. Now: «هر دو سفر دوم ماژول گرادیان را حذف می‌کنند و نمی‌توان آن را دو بار حذف کرد. شش اتصال تازه هم ۱۲۳ ساعت پس می‌گیرند.» Problem: read "both second trips"; and the 123 hours look like a further loss, although they are already inside 1081 (2226.5 − 1145.5). Corrected: «هر یک از این دو تغییر، سفر دوم سرویس‌کار برای ماژول گرادیان را حذف می‌کند، و یک سفر را نمی‌توان دو بار حذف کرد. در عدد ۱۰۸۱، زیان شش اتصال تازه، یعنی ۱۲۳ ساعت، از پیش کم شده است.»

**W4** h:45, h:51. Now: «بهره حسگر با ۰٫۲ درصد عدم قطعیت معلوم است … خطای ۰٫۲ درصدی فقط ۰٫۴ میلی‌متر می‌سازد. پس تنظیم دوباره لازم نیست». Problem: an uncertainty is used as the largest error. In the same paragraph the other uncertainty is doubled; doubled here too it gives 0.8 mm, more than the 0.7 mm limit, and the conclusion turns round. The limit 0.7 mm belongs to the MEASURED error, but is compared with a predicted one. The assumption is not called one. Corrected h:45, first sentence: «فرض کنید کارخانه خطای بهره حسگر را حداکثر ۰٫۲ درصد اعلام کرده و همین را در حافظه ماژول نوشته است.» h:51: «خطای ۰٫۲ درصد فاصله را فقط ۰٫۴ میلی‌متر نادرست می‌کند. پس انتظار داریم تنظیم دوباره لازم نباشد. این انتظار جای سنجش را نمی‌گیرد: **سنجش دوباره لازم است**، و اگر خطای سنجیده‌شده از ۰٫۷ میلی‌متر بیشتر باشد، ماژول پذیرفته نمی‌شود.»

**W5** h:51, last sentence. Now: «سنجش، افزون بر بهره، اتصال نادرست را هم آشکار می‌کند.» Problem: false for the measurement just described. The distance between two marks does not change when the polarity is reversed; this is exactly the lesson of the page before, and here it reads as a clearance of the cables. Corrected: «سنجش این فاصله اتصال نادرست را آشکار نمی‌کند: با قطب وارونه هم فاصله دو نشانه همان است. برای اتصال، **جای** نشانه‌ها هم باید با جای درست مقایسه شود.»

**W6** k:19. Now: «پس روی نمونه نخست، با برق جداشده، فردی آموزش‌دیده که طراح نیست باید تعویض را فقط با دفترچه انجام دهد.» Problem: "with the mains disconnected" is given as the sufficient condition for hands inside a cabinet whose bank f:25 says stays charged; and «باید … فقط با دفترچه» orders a person to work on an untested manual. Corrected: «پس تعویض را روی نمونه نخست کسی می‌آزماید که طراح نیست، ولی برای همین کابینت آموزش دیده و مجاز است. پیش از آزمون، همه انرژی‌ها جدا و نبود آن‌ها اثبات می‌شود (@sec-ch64-g-isolate)؛ قطع برق کافی نیست. او فقط از دفترچه کمک می‌گیرد و فرد دومی کار را زیر نظر دارد. هر جا دفترچه مبهم باشد، کار متوقف می‌شود: نقص از دفترچه یا نقشه است.»

**W7** z:89. Now: «هر خرابی ۳۰ ساعت راه و ۱ ساعت جدا کردن دوباره را از دست نمی‌دهد». Problem: "each failure does not lose 30 hours" says nothing. Corrected: «در هر خرابی، ۳۰ ساعت انتظار برای قطعه و ۱ ساعت جدا کردن دوباره انرژی حذف می‌شود: ۳۱ ساعت. در ده سال $9\times31=279$ ساعت؛ میان فن‌ها (۱۳۲) و نام ماژول (۴۰۴).»

**W8** h:33, i:47, h:35 to 39. Now: «کجا نگه‌داری شود؟»، «چند قطعه و کجا نگه‌داری شود». Problem: «نگه‌داری» is the defined main term of the volume (maintenance). Here it means "stored". Two meanings of the bold term in one chapter. Corrected header h:33: «کجا نوشته می‌شود؟»; i:47: «چند قطعه لازم است و کجا انبار شود، موضوع @sec-ch72 است.»

**W9** h:5. Now: heading «سه رخداد واقعی». Problem: the text below says «ممکن بود» three times and h:13 «هشدار درباره امکان خطا». The heading claims that the events happened. «سه اصلاح دستگاه‌ها» (h:7, z:164) is also not understood: "three corrections of machines". Corrected heading: «سه هشدار ثبت‌شده». h:7: «سازمان غذا و داروی آمریکا سه اقدام اصلاحی یک سازنده را برای دستگاه‌های [MRI]{.ltr} او ثبت کرده است:». z:164: «برای این سه اقدام اصلاحی، ثبت عمومی آن‌ها را خواندیم». h:13, last two sentences: «در هیچ‌کدام سخن از ماژول خراب نیست؛ سخن از اتصال یا نصب نادرست است.»

## MISLEADING

**M1** «ساعت برگرداندن» in the whole chapter: m:31, a:59, d:50, e:15, e:36, f:39, h:41, i:20, j:1, j:36, j:41, z:3 to 7, figures `gain`. Problem: "return hours" is English behind Persian. In the same chapter «برگرداندن / برگشتن» also means put parts back (table a:22), bring the machine to order (a:12), the person goes back (e:3), be in place again (h:1). «بازیافته» recalls recycling. The key verb of the question must have one meaning: **«کم می‌کند»**.
- Question, m:31 and z:3: «**ساعت‌های ازکارافتادگی نقشه A صرف چه می‌شوند، و کدام یک تغییر، زمان ازکارافتادگی ده سال را بیشتر از بقیه کم می‌کند؟**»
- Heading j: «پاسخ: کدام تغییر زمان ازکارافتادگی را بیشتر کم می‌کند؟»
- Columns and axis («ساعت بازیافته در ده سال»): «کاهش زمان ازکارافتادگی در ده سال، ساعت». Prose: «۷۵۰ ساعت کم می‌شود».

**M2** m:29, i:17, j:25, j:33. Now: «زهره می‌خواهد فقط یک چیز را در نقشه A عوض کند»؛ «فقط یک چیز را … عوض می‌کنیم». Problem: the winner contains three things: one kind of module, a spare in the centre (not in the drawing at all) and settings in the memory of the module (5 of the 150 hours). By i:22 a spare alone, without any change of the drawing, already gives 250 of the 750. The reader feels cheated. Corrected m:29: «زهره می‌خواهد در نقشه A فقط یک تصمیم را عوض کند، همراه با هر چه برای اجرای همان تصمیم لازم است.» After the bullet j:33: «این تصمیم سه جزء دارد: یک نوع ماژول، یک قطعه یدکی در مرکز و مقدارهای تنظیم در حافظه ماژول. قطعه یدکی به‌تنهایی، با سه نوع ماژول، به طور میانگین ۲۵۰ ساعت کم می‌کرد (@tbl-ch67-shelf).»

**M3** i:7. Now: «به همین دلیل گروه برای نقشه A هیچ‌کدام را نخریده است.» Problem: on paper nobody buys; and table `shelf` shows that one spare would still save 250 hours, so the reason is not one. Corrected: «در فهرست فرضی نقشه A هیچ قطعه یدکی در مرکز نیست. این هم یک فرض است و در جدول زیر آن را عوض می‌کنیم.»

**M4** j:39 to 43. Now: «چه سهمی را نقشه تعیین کرده بود؟»؛ «تقریباً نیمی از ازکارافتادگی روی میز طراحی تعیین شده بود». Problem: the half includes a bought spare. «سهم» has no whole. Read as a general law, which k:21 then denies. Corrected heading: «همه تغییرها با هم». j:43: «پس در این داستان، نقشه B همراه با یک قطعه یدکی، ۴۹ درصد ساعت‌های ازکارافتادگی نقشه A را حذف می‌کند. بخش بزرگ بقیه، انتظار برای سرویس‌کار و قطعه‌های دیگر است. این نسبت از فرض‌های ما به دست می‌آید و قانونی درباره دستگاه‌ها نیست.»

**M5** «راه کارخانه» i:17, j:47, j:51 to 53, j:63, z:5; also «در راه است». Problem: a nickname, read as "the road of the factory" or "the factory's way". It stands in a table and in the summary. Corrected: «زمان رسیدن قطعه از کارخانه»; table rows: «رسیدن قطعه از کارخانه: 30 ساعت». z:5: «… ۵ خرابی ماژول گرادیان در ده سال و قطعه‌ای که ۶ روز پس از سفارش از کارخانه می‌رسد.»

**M6** m:35. Now: «فقط فرد آموزش‌دیده و مسئول، با رویه سازنده، باید کابینت را بگشاید.» Problem: «فقط … باید» states a duty to open, and a trained person reads a permission. Corrected: «هیچ‌کس نباید کابینت را باز کند، مگر کسی که برای همان دستگاه آموزش دیده و مجاز است، با رویه سازنده و پس از جدا کردن انرژی و اثبات نبود آن (@sec-ch64-g-isolate).»

**M7** f:35. Now: «هیچ‌یک از این‌ها اجازه کار روی کابینت روشن نمی‌دهد.» Problem: known fault: «اجازه نمی‌دهد» reads "prevents". «روشن» leaves out the cabinet that is off and still charged. Corrected: «هیچ‌یک از این‌ها مجوز کار نیست. هیچ‌کس نباید درون کابینتی کار کند که نبود انرژی در آن اثبات نشده است، حتی اگر خاموش باشد.»

**M8** f:30, e:15. Now: «نقطه‌ای برای سنجیدن ولتاژ بانک، بدون دست بردن به شینه‌ها»؛ «نقطه‌های آزمون روی صفحه جلو، در ولتاژ کم و جدا از مدار توان». Problem: a point at 2600 V sounds safe because no hand goes to the bars; e:15 can be read as "tests with the cabinet running are harmless". Corrected f:30: «نقطه‌ای که سازنده برای اثبات نبود ولتاژ بانک ساخته و حفاظت کرده است؛ سنجیدن آن کار شخص مجاز است». Add to e:15: «این نقطه‌ها فقط سیگنال‌های کم‌ولتاژ را نشان می‌دهند و نبود ولتاژ در مدار توان را اثبات نمی‌کنند.»

**M9** b:56. Now: «کابینت A در مجموع ۲۲۲۶٫۵ ساعت از کار افتاده بود». Problem: a paper cabinet has a past; next to it stands real data (b:80). Corrected: «در فهرست فرضی ما، کابینت A در این ده سال ۴۰ بار خراب می‌شود و در مجموع ۲۲۲۶٫۵ ساعت از کار افتاده است.» Same tense in m:27: «آماده کار نیست».

**M10** Key idea e:60. Now: «سود اصلی خودآزمایی درست، یافتن تندتر نیست. … قطعه و سرویس‌کار هم‌زمان می‌رسند. پیامی که اغلب نادرست است، زمان را بیشتر می‌کند.» Problem: false when the part travels with the person (16 of the 40 failures, self-test 2). And "often wrong" hides the threshold: in example 2 a message that is right in 60 per cent of cases still costs time. Corrected: «اگر قطعه جدا از سرویس‌کار سفارش داده شود، سود اصلی خودآزمایی یافتن تندتر نیست: با دانستن نام ماژول خراب، قطعه و سرویس‌کار با هم می‌رسند و یک سفر حذف می‌شود. این سود فقط وقتی به دست می‌آید که احتمال درستی پیام از حدی بیشتر باشد؛ در داستان ما ۰٫۵۳.»

**M11** Key idea c:42, also c:18, summary z:13. Now: «میانگین زمان کار میان دو خرابی، نرخ خرابی گروهی از قطعه‌ها … را نشان می‌دهد.» Problem: hours are not a rate; a larger number is a smaller rate. z:13 «37 درصد پس از آن سالم‌اند» has lost its condition, which the dashed curve of the same lesson disproves. Corrected c:42: «میانگین زمان کار میان دو خرابی، وارون نرخ خرابی گروهی از قطعه‌ها در مدت آزمون است: عدد بزرگ‌تر یعنی خرابی کمتر در هر ساعت کار. این عدد عمر یک قطعه نیست و درباره آغاز فرسودگی چیزی نمی‌گوید.» z:13, rule: «وارون نرخ خرابی گروه، نه عمر قطعه»; number: «با نرخ ثابت، $37$ درصد تا آن زمان سالم می‌مانند».

**M12** Key idea g:71. Now: «ماژول کوچک‌تر کار تعویض و تنظیم را کم می‌کند». Problem: exchange is not in the model or the table. Corrected: «ماژول‌های کوچک‌تر و بیشتر، کار تنظیم پس از هر تعویض را کم می‌کنند، ولی تعداد اتصال‌ها را زیاد می‌کنند و هر اتصال هم ممکن است خراب شود. پس کمترین زمان ازکارافتادگی جایی میان دو انتهاست؛ جای آن به نرخ خرابی اتصال بستگی دارد.»

**M13** Key idea i:51. Now: «یک قطعه یدکی سالم خرابی همه آن‌ها را پوشش می‌دهد». Problem: one part covers one failure at a time (i:32). Corrected: «وقتی چند جای دستگاه یک نوع ماژول می‌پذیرند، یک قطعه یدکی سالم برای خرابی هر یک از آن‌ها کافی است، به شرط آنکه تا رسیدن قطعه بعدی ماژول دیگری خراب نشود. قطعه باید واقعاً در مرکز باشد و مقدارهای تنظیم خود را همراه داشته باشد.»

**M14** Key idea b:86. Now: «نصف کردن تعداد خرابی‌ها … به یک اندازه بالا می‌برند». Exactly true for the RATE per hour of operation. «اگر میانگین‌ها با زمان تغییر نکنند» stands beside "halve the mean". Corrected: «دسترس‌پذیری برابر است با نسبت زمان آمادگی به کل زمان. نصف کردن نرخ خرابی و نصف کردن میانگین زمان ازکارافتادگی، دسترس‌پذیری را به یک اندازه بالا می‌برند.»

**M15** e:7 against f:55, g:12 and table `log`. Now: «شش بخش مظنون داریم و احتمال خرابی آن‌ها برابر است.» Problem: the table of the first page gives 9, 6, 5 (for three modules) and 4: not equal. Later «هفت ماژول», while g:12 leaves out the fans. A reader who counts finds six or seven. Corrected e:7: «بدون فن‌ها شش بخش مظنون داریم: منبع تغذیه، ماژول [RF]{.ltr}، سه ماژول گرادیان و برد کنترل. برای سادگی فرض کنید احتمال خرابی همه برابر است.» f:55: «چه کسی گفته است کابینت باید هفت ماژول (شش بخش بالا و مجموعه فن‌ها) داشته باشد، نه دو یا بیست؟» g:12: «خرابی فن‌ها تنظیم نمی‌خواهد، پس آن‌ها را در این حساب کنار می‌گذاریم.»

**M16** «پشت سر هم» b:68, z:105. Problem: in a chapter whose next question is what stands IN FRONT of a module, "several parts one behind the other" is read as places in the cabinet. Corrected, both headings: «چند بخش که همه باید سالم باشند». b:76, last sentence, where «آن» has no owner: «اگر بخش دومی بتواند جای بخش خراب را بگیرد، حساب دیگری لازم است؛ @sec-ch62-d-common نشان داد علت مشترک، سود چنین بخش دومی را محدود می‌کند.»

**M17** d:1, d:39, d:53, d:25. Now: «چند خرابی بلند، بیشتر ساعت‌ها را می‌گیرند». Problem: «بیشتر ساعت‌ها را می‌گیرند» = "take most of the hours" or "take the hours more often"; «بلند» is loud or tall: a bar is «بلند», a failure is «طولانی». Corrected heading: «میانگین یا میانه: اثر چند خرابی طولانی». Everywhere «خرابی طولانی».

**M18** a:3 to a:34. The lesson asks «تصویربرداری چه زمانی دوباره آغاز می‌شود؟» and never says it. Add after a:34: «ساعت ۱۰ صبح به اضافه ۱۸۱ ساعت، ۷ روز و ۱۳ ساعت بعد است: ساعت ۱۱ شب، یک هفته پس از خرابی. در این حساب کارها شبانه‌روزی فرض شده‌اند.» In a:34 also «اگر هادی تعویض را …»: he is the electronics engineer and does not repair: «اگر تعویض در نصف زمان انجام شود، ۱۸۱ ساعت به ۱۸۰ ساعت می‌رسد.»

**M19** k:43, table `ways`. Now: «خرابی آشکار، کوتاه و بی‌خطر | فن با جانشین هم‌زمان». Problem: «بی‌خطر» is a verdict about a failure. In our own cabinet every fan failure stops imaging, so "fan" as the model of a harmless failure contradicts m:3. Corrected: «خرابی‌ای که زود دیده و زود برطرف می‌شود، و تحلیل ریسک خطری در آن نیافته است | فنی که فن دیگری هم‌زمان کار آن را می‌کند». Name of the row: «نگه‌داری پس از خرابی».

**M20** h:25, h:26. Now: «**نقشه اجازه خطا ندهد.**»؛ «اتصال نیمه‌بسته داغ می‌شود». Problem: a promise that a key prevents every error (the key idea two boxes later denies it); «نیمه‌بسته» is on the forbidden list of volume 9 (باز / بسته). Corrected: «**اتصال نادرست جفت نشود.** … برای کابل توان، جفت شدن باید کامل هم باشد، چون اتصال ناکامل با جریان عادی هم داغ می‌شود (@sec-ch64-j-fire).»

## UNCLEAR

**U1** m:14, a:46. Work and transport are assumed to go on day and night, also at weekends. Say once, in a:46: «کار و حمل قطعه را هم شبانه‌روزی فرض کرده‌ایم.»
**U2** c:28. The fans run 8760 hours a year only if the cabinet is never switched off → «۹ فن کابینت ما، اگر همیشه روشن باشند، سالی ۱٫۶ …».
**U3** b:19. «۹۸ درصد دو برابر ۹۹ درصد روز ازکارافتادگی دارد» is a garden path → «دستگاهی با دسترس‌پذیری ۹۸ درصد دو برابر دستگاهی با ۹۹ درصد از کار افتاده است. پس به جای خود عدد، اختلاف آن را با صد بخوانید.»
**U4** b:23, definition split in two («سهم زمانی است که … از کل زمان») → «**دسترس‌پذیری** … نسبت زمانی است که دستگاه آماده کار است به کل زمان.»
**U5** m:45. «بخش اول می‌پرسد … بخش دوم …»: «بخش» is a part of the cabinet everywhere else and is also printed before section numbers in the same line → «نیمه اول فصل می‌پرسد ساعت‌ها صرف چه می‌شوند … نیمه دوم می‌پرسد هر تصمیم طراحی کدام جزء را کوتاه می‌کند».
**U6** «ماژول» is used from the first page and defined only in g:3. Move the bold definition to m:3 or a:3; g then begins with Hadi's sentence. Rule for the chapter: «ماژول» for what is exchanged as a whole, «بخش» for any part of the cabinet, «جزء» only for the eight pieces of time.
**U7** e:23, f:27. «بدون نام ماژول», «نام ماژول پیش از سفر، از دو بار یک بار ساخت» → «اگر ماژول خراب پیش از سفر سرویس‌کار معلوم باشد، انرژی به جای دو بار یک بار جدا می‌شود.» In headings and tables «نام ماژول» alone → «دانستن ماژول خراب پیش از سفر».
**U8** h:29, h:31, h:33, k:12, k:32, i:17: «عددها» without saying of what; heading «عددها با چه کسی سفر می‌کنند؟» is a riddle → term «مقدارهای تنظیم»; heading «مقدارهای تنظیم: در ماژول یا در کابینت؟»
**U9** «سینی» (f:12 a tray in front of the supply; f:31 a tray that catches water): two things. f:31 → «ظرفی که آب چکیده را از بخش برقی دور نگه دارد». The first tray needs four words at figure `reach`: what lies on it?
**U10** f:11. «این باید پیش از آن جدا شود»: which end? → «هر پیکان از چیزی آغاز می‌شود که باید زودتر جدا شود.»
**U11** f:25. The cabinet does not stand in the magnet room; say so: «کابینت در اتاق تجهیزات است، ولی میدان آهنربا هنگام کار روی آن هم برقرار است. پس …»
**U12** g:10. «دو سهم که در دو جهت تغییر می‌کنند»: a share of what? → heading «تنظیم کم می‌شود، خرابی اتصال زیاد می‌شود»; table caption: «دو جزء ازکارافتادگی و مجموع آن‌ها».
**U13** g:57, header «ساعت در بهترین تعداد» → «ازکارافتادگی با بهترین تعداد، ساعت در سال»; same for the column beside it.
**U14** k:49. «ساعتی که کار را ثبت کند» reads "an hour that …" → «شمارنده‌ای برای ساعت‌های کار».
**U15** k:25. «میانگین حداکثر ۷ ساعت» → «میانگین زمان … نباید از ۷ ساعت بیشتر شود».
**U16** z:71. «۲۳ اتصال سالی ۴۷ ساعت می‌گیرند، در حالی که تنظیم فقط ۱۰ ساعت کمتر شده است» compares a total with a difference → «از ۷ به ۲۴ ماژول، خرابی اتصال‌ها ۳۵ ساعت در سال زیاد و تنظیم فقط ۱۰ ساعت کم می‌شود.»

## WISH

**S1** d:33, z:122: «توزیع نرمال» → «توزیع گاوسی» (glossary, chapter 6). «لگ‌نرمال» stays; say once «گاوسی را نرمال هم می‌نامند؛ نام لگ‌نرمال از همین جاست».
**S2** j:63: «فایل نقشه» → «پرونده نقشه» (settled). Her note lacks the third condition of the answer; add: «مقدارهای تنظیم: در حافظه ماژول.»
**S3** k:3: «چه چیزی باید تا آن روز سالم بماند؟ … دانستن هم هست» is a riddle → «او برای کار خود به چه چیزی نیاز دارد که امروز باید بنویسیم؟»
**S4** «عدد دو کاربرد درست دارد» (c:38), «پمپ با عدد ۸۰٬۰۰۰ ساعت» (c:49): name it → «میانگین زمان کار میان دو خرابی»؛ «پمپی با [MTBF]{.ltr} برابر ۸۰٬۰۰۰ ساعت».

## Title and headings

Title now: «چرخه عمر و قابلیت سرویس: طراحی برای نگه‌داری و مستندسازی سرویس». «قابلیت سرویس» does not occur in the chapter; the term taught is «قابلیت نگه‌داری». Life cycle and documents are only the supplementary lesson. Proposal: **«قابلیت نگه‌داری: زمان ازکارافتادگی، مرز ماژول و قطعه یدکی»**. If the life cycle must stay: «قابلیت نگه‌داری در چرخه عمر دستگاه». Chapters 68, 69 and 72 (old text) quote «قابلیت سرویس»: change when they are written.

| Lesson | Judgement | Proposal |
|---|---|---|
| a, b, f, k | good | keep |
| c | good, a denial that is true | «میانگین زمان کار میان دو خرابی، عمر قطعه نیست» is easier to look up |
| d | M17 | «میانگین یا میانه: اثر چند خرابی طولانی» |
| e | whose trip? | «خودآزمایی: دانستن ماژول خراب پیش از سفر سرویس‌کار» |
| g | big or small in what? | «مرز ماژول: چند ماژول؟» |
| h | «سر جای خود برگشت» is about places, the lesson about connections | «آزمون دوباره: آیا اتصال نادرست دیده می‌شود؟» |
| i | the drawing "wants" | «قطعه یدکی: یک نوع یا سه نوع؟» |
| j | M1 | «پاسخ: کدام تغییر زمان ازکارافتادگی را بیشتر کم می‌کند؟» |
| b:78 «عدد منتشرشده» | which? | «ازکارافتادگی گزارش‌شده دستگاه‌های MRI» |
| h:43 «چقدر باید درست باشد؟» | what? | «خطای پذیرفتنی بهره» |

## Terms settled for volume 10 (chapters 67 to 72)

One word, one meaning. "Counted" = number of uses in `chapters/` now; 68 to 72 are still first drafts. Rows of the table of volume 9 stay valid (خرابی، عیب، خطا، نرخ خرابی، خرابی نهفته، ریسک، دسترس‌ناپذیری).

| Concept | Write | Meaning in one line | Never / remark |
|---|---|---|---|
| failure | خرابی | the part or machine no longer does its work: an event, afterwards a state | شکست (old 72 «نرخ شکست») |
| failed (adjective) | خراب | in the state of failure | «معیوب» only for a part with a defect that may still work |
| defect | عیب | what is wrong in part, design or document until it is removed | نقص for a missing thing in a document is allowed |
| error | خطا | wrong value, connection, command or human act | not for a failed part; «درخت خطا» is a fixed name |
| down time | **زمان ازکارافتادگی** | from the moment of failure until the end of the re-test; calendar hours, unless stated | زمان توقف («توقف» is the safety stop), خواب دستگاه. Judged: long, but exact and used nowhere else. Short form after the first use: «ازکارافتادگی» |
| planned down time | ازکارافتادگی برنامه‌ریزی‌شده | stopped on purpose for maintenance; counted separately | |
| parts of the down time | آگاهی، انتظار، جدا کردن انرژی، یافتن، رسیدن و بازگرداندن، تعویض، تنظیم، آزمون دوباره | the same eight in 67 to 72; one piece is «جزء» | مرحله (that is life cycle), سهم |
| mean down time | میانگین زمان ازکارافتادگی (MDT) | sum of down times over number of failures | MTTR for the whole time (92 uses in 68 to 76) |
| mean repair time | میانگین زمان تعمیر (MTTR) | only the work, without notice and waiting; the text says which parts it contains | as a synonym of MDT |
| mean time between failures | میانگین زمان کار میان دو خرابی (MTBF) | sum of operating time over number of failures; the inverse of a constant rate | عمر، «عدد ۵۰٬۰۰۰ ساعت» |
| availability | دسترس‌پذیری | ratio of time ready for work to all time; 1 minus دسترس‌ناپذیری | آماده‌به‌کاری (old 72) |
| reliability | قابلیت اطمینان | probability of working without failure for a stated time under stated conditions | اعتمادپذیری; never for availability |
| maintainability | قابلیت نگه‌داری | property of the design that decides how fast a failure is found, repaired and tested | قابلیت سرویس، نگه‌داری‌پذیری (old 71) |
| life | عمر | time until a given part fails or is worn out | never for MTBF |
| useful life | عمر مفید | time until wear raises the failure rate | |
| wear; worn | فرسودگی؛ فرسوده | change with use or age that raises the failure rate | استهلاک (accounting), پیری |
| maintenance | **نگه‌داری** | all acts that keep the machine ready or make it ready again | نگهداری، نگهداشت، نگه‌داری و تعمیرات. To store: «انبار کردن», «ذخیره کردن», «نگه داشتن». Finished 43 has «پذیرش نگه‌داری» (storage commitment): fixed name there, stays |
| preventive maintenance | نگه‌داری پیشگیرانه | before a failure, by time or use | |
| corrective maintenance | **نگه‌داری پس از خرابی** | after a failure | «نگه‌داری اصلاحی» (2 uses, 68): collides with «اقدام اصلاحی» (CAPA), which removes a cause |
| predictive maintenance | نگه‌داری پیش‌بینانه | before a failure, by the measured condition | |
| corrective action | اقدام اصلاحی | removes the cause so that the failure does not return; also the recorded action of a maker | for the repair itself |
| repair | تعمیر | the work that makes a failed machine ready | for the whole down time |
| exchange | تعویض | a part comes out, another goes in | جایگزینی; the new part is «ماژول تازه» |
| substitute part | قطعه جانشین | another type that may take the place of an obsolete one | جایگزین |
| module | ماژول | exchanged as a whole, without opening it | پیمانه (2 uses, 36 and 38) |
| spare part | قطعه یدکی | sound part kept for exchange | «یدکی» alone as a noun (72: 84 uses) |
| service person | **سرویس‌کار** | does the work on the machine; with «مجاز» where hands go inside | تکنسین، مهندس سرویس، مهندس خدمات، تعمیرکار. Finished 31, 35, 64 already have «سرویس‌کار» |
| field visit | سفر سرویس‌کار؛ then «سفر» | one journey of the service person to the site | بازدید، اعزام، مراجعه |
| inspection | بازدید | looking at a thing and writing down its state (65, 66) | «بازرسی» only for incoming goods and authorities (56) |
| test | آزمون | an act with a result that is compared with a limit | «بازدید» proves no function |
| re-test after repair | آزمون دوباره | tests all that was exchanged, taken off or opened, before the machine is ready | بازتأیید (71: 47 uses) |
| adjustment; settings | تنظیم؛ مقدارهای تنظیم | changing something until it is right; the stored numbers | «عددها» |
| calibration | کالیبراسیون | finding the relation between reading and known reference (57); changes nothing in the machine | for adjustment |
| check | وارسی | comparison without a decision to accept | |
| root cause | علت ریشه‌ای | cause whose removal prevents the return of the failure | علت اصلی (= the largest cause), علت ریشه |
| symptom | نشانه خرابی | what a person or sensor notices | علامت (sign), علائم. In a chapter with a phantom «نشانه» alone is its mark |
| fault finding | عیب‌یابی | from the symptom to the failed part | |
| fault tree | درخت خطا | from the unwanted event down to combinations of causes (62) | for a list of symptoms: «راهنمای عیب‌یابی» |
| log of the machine | گزارش رویدادها | written by the machine itself, with times (41) | لاگ (70: 10, 33: 6) |
| log of people | دفتر خرابی | one row for each failure, with the eight parts | |
| warning, alarm | هشدار؛ آژیر | message; loud sound | آلارم (70: 11) |
| monitoring | پایش؛ پایش وضعیت | repeated measuring of a quantity to see a change | «ناظر» is the circuit of 62 |
| procedure | رویه | written steps with conditions and an acceptance limit | دستورالعمل، روال. Finished 64 (6), 31, 35 have «دستورکار» for the same: coordinator |
| end of production | پایان ساخت | the maker no longer makes the part | پایان عمر for it |
| obsolete | منسوخ؛ منسوخ شدن | works, but can no longer be bought | |
| end of life | پایان عمر | the machine or part is no longer used | |
| decommissioning; dismantling; disposal | از رده خارج کردن؛ برچیدن؛ دفع | the decision and whole process; taking apart (65); what happens with the material | «از‑رده‑خارج‌سازی», اسقاط |
| revision | ویرایش | numbered state of a drawing or manual; software: «نسخه» | بازبینی (= review) |
| centre | مرکز | the place where the machine works | in a chapter with a bore: «مرکز تصویربرداری» |

## Glossary (14 rows of the writer)

Good as they are: mean down time, spare part, module, lognormal distribution («نرمال» → «گاوسی»).

- availability → «نسبت زمانی که دستگاه آماده کار است به کل زمان؛ یک منهای دسترس‌ناپذیری.»
- down time → «زمان میان لحظه خرابی و لحظه‌ای که دستگاه پس از آزمون دوباره آماده کار است.» («فاصله» is a length.)
- mean time between failures → «مجموع زمان کار گروهی از دستگاه‌ها تقسیم بر تعداد خرابی‌های آن‌ها؛ با نرخ خرابی ثابت، وارون آن نرخ است. عمر یک قطعه نیست.»
- repair → «کاری که دستگاه خراب را دوباره آماده کار می‌کند؛ بخشی از زمان ازکارافتادگی است.»
- maintenance → «همه کارهایی که دستگاه را آماده کار نگه می‌دارد یا دوباره آماده می‌کند.»
- maintainability, now a sentence without a noun → «ویژگی‌ای از طرح که تعیین می‌کند خرابی با چه سرعتی پیدا و برطرف و آزموده شود.»
- test point → «جایی که طراح برای اندازه‌گیری یک سیگنال بدون باز کردن بخش‌ها پیش‌بینی کرده است؛ نبود ولتاژ مدار توان را اثبات نمی‌کند.»
- built-in self-test → «آزمونی که خود دستگاه برای یافتن بخش خراب اجرا می‌کند.» (text has «خراب», row has «معیوب»). Beware: «خودآزمایی» is also the name of the self-test boxes in every chapter; in answers write «پاسخ خودآزمایی …», in 67 to 72 «خودآزمایی دستگاه» in headings.
- keyed connector → «اتصال‌دهنده‌ای که شکل آن برای جفت شدن فقط در یک جا و یک جهت طراحی شده است.» (without the promise)
- median → «مقداری که نیمی از داده‌ها از آن کوچک‌تر یا با آن برابرند و نیمی بزرگ‌تر یا برابر.» (Its own example 1, 2, 2, 3, 42 fails «نیمی … کوچک‌ترند»; same in d:9: «یعنی مقدار وسط، وقتی خرابی‌ها به ترتیب مدت چیده شوند».)
- New rows: corrective maintenance, «نگه‌داری پس از خرابی», 68; reliability, «قابلیت اطمینان», 68; root cause, «علت ریشه‌ای», 69; condition monitoring, «پایش وضعیت», 69; decommissioning, «از رده خارج کردن», 72. «preventive maintenance» and «predictive maintenance» have no first_chapter: 68, 69.

## Print (page = number of the image)

- **The reported fault.** Rule: digits directly after a Latin letter, with only a colon, comma or space between, print on the wrong side. I searched all files of the chapter. It is real in figure `bars` (W1). In running text one place has the pattern: f:19 «@tbl-ch67-stage، ۴ ساعت است». On p22 a line break hides it, so I could not see whether it reverses; make it safe: «آزمون دوباره در @tbl-ch67-stage به ۴ ساعت می‌رسد: …». «MTBF 50 000 h» (p15) and the pairs «name، MTBF» in brackets are in the right order.
- p11, figure `parts`: «هر ۱۸۱ ساعت، با یک مقیاس» reads "every 181 hours" → «کل ۱۸۱ ساعت، با یک مقیاس».
- p32: figure `bars`, the hardest picture, stands alone on a page, one page after the sentences that explain it. Labels «منبع», «RF», «گرادیان» on the B side are shorter than on the A side.
- p18: the red part of figure `tail` has no name in the caption although blue and green have; label «کوتاه» → «کمتر از ۵ دقیقه».
- p10/p11: table `stage` (eight parts) breaks after the sixth row. This is the table the whole volume uses: keep it on one page.
- p26, p27: «U.S. Food and Drug Administration» breaks inside Persian lines three times → {{FDA}}, as {{MHRA}}.
- p38, summary: «در A 0.975 و در B / 0.987» breaks between name and value; two rows «$0.975$ (نقشه A)» and «$0.987$ (نقشه B)».
- p09: the map section starts at the foot of the page and its figure is on the next. p24 is one third empty.
- `?@sec-…` for other chapters is normal in a draft. No sign or unit on the wrong side was seen in tables or equations.

## New recurring faults for all writers

1. "Recover hours" is not «ساعت برمی‌گرداند»: name the quantity and say «کم می‌کند».
2. If the opening asks for ONE change, the winner is counted: what else must be bought, stored or written for it?
3. A baseline that nobody would choose (no spare at all) is called an assumption, and the simplest improvement is printed beside the winner.
4. Digits directly after a Latin letter («A: ۲۲۲۷») change places in print, also in figures: put a Persian word between them.
5. An uncertainty is not a largest error; if one is doubled in a decision, the other is too.
6. A measurement is credited only with the faults that change its result.
7. «فقط X باید …» states a duty of X. A prohibition is «هیچ‌کس نباید … مگر …».
8. "With the mains off" is never the condition for hands in a cabinet with a capacitor bank.
9. «نگه‌داری» is maintenance; to store is «انبار کردن», «ذخیره کردن».
10. A mean time between failures is the inverse of a rate, not a rate.
11. An opening question about a clock time («چه زمانی؟») gets a clock time.
12. A heading «واقعی» over records that say "may have" claims too much.

## For `picture-words.yml`

Run each on the whole book first.
«راه کارخانه» → زمان رسیدن قطعه از کارخانه; «ساعت(?:‌های)? بازیافته» → کاهش زمان ازکارافتادگی; «خرابی(?:‌های)? (?:بسیار )?بلند» → خرابی طولانی; «نیمه‌بسته» → ناکامل; «قابلیت سرویس» → قابلیت نگه‌داری; «زمان توقف» → زمان ازکارافتادگی (68 to 72); «نگه‌داری اصلاحی» → نگه‌داری پس از خرابی; «تکنسین|مهندس خدمات|تعمیرکار» → سرویس‌کار; «بازتأیید» → آزمون دوباره; «آلارم» → هشدار; «آماده‌به‌کاری» → دسترس‌پذیری; «نرخ شکست» → نرخ خرابی; «عددها با چه کسی سفر» → مقدارهای تنظیم.
Not as a pattern: «پشت سر هم» (74 uses, mostly correct).

## Not checked

No source was opened (no web): W9 rests on the notes in `refs.bib`. I calculated only the numbers used in corrected sentences (264; 1081 and 123; 0.8 mm; 181 h = 7 days 13 h; 47.2 − 12.3 and 13.7 − 4.0; 31 h). The model with 20,000 trials was not run. W4, W6, M7 and M8 change technical or safety sentences: the expert should confirm them. Chapters 68 to 72 were searched for words, not read. Whether the @ref pattern (f:19) reverses inside a line was not tested, because I may not render. The web edition was not looked at. No other review of this chapter was read.
