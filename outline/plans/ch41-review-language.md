# Chapter 41, language review

Counts: WRONG 13, MISLEADING 20, UNCLEAR 18, WISH 3 (54 rows). Read: every sentence, the 13 `.tex` files, print p08 to p46, the printed listings, and `companion/ch41/expected/` where a sentence reports a result.
Place = letter of the file in `chapters/41/` and line (`h:41` = `_41-h-states.qmd`, line 41; `m` = main file; `z` = closing; `n` = examples).
The corrected texts use the words settled in the table below.

**Title.** Not good: replace it. The chapter itself says that the computer does NOT time the pulses (d:59) and that the fault had nothing to do with lateness (d:69); half of the chapter (calibration, order, states, orders of events) is not named; «انتزاع سخت‌افزار» without «لایه» says nothing to a Persian reader; «سیستم‌عامل بی‌درنگ» is one subsection; «بی‌درنگ» stands twice. Proposal, in the manner of 38 and 39: **«نرم‌افزار کنترل: از پرونده توالی تا جدول رویداد و حالت‌های اسکن»**. Second choice: «نرم‌افزار کنترل: کامپایلر توالی، کالیبراسیون و ماشین حالت». Heading of `m` and `outline/chapters.yml`.

**The three biggest items.** (1) Two sentences of the scene mislead unfairly: "she repeats everything" (W1) and the messages (M1). (2) The key idea on the limits says that the sequence is NOT correct and the machine NOT safe; it means "this does not show that …" (W2). (3) «عدد ۹۰ درجه» is defined without the pulse to which it belongs, and as a name it cannot be read beside other numbers (W3).

## WRONG

**W1** m:9. Now: «نیلوفر برنامه را می‌بندد، باز می‌کند و همه چیز را تکرار می‌کند: همان پرونده، همان جسم.» Problem: "everything" includes the stop and the second start. With them the program would not calibrate "completely and anew" (j:26); the decisive difference is hidden by a false sentence. Corrected: «نیلوفر برنامه را می‌بندد و باز می‌کند، همان پرونده و همان جسم را برمی‌گزیند و شروع را می‌زند. این بار اسکن را متوقف نمی‌کند، و تصویر درست است.»

**W2** b:60 (key idea). Now: «گذشتن از آن فقط یعنی هیچ‌یک از پرسش‌های فهرست پاسخ منفی نداشته است؛ نه توالی درست است و نه دستگاه بی‌خطر.» Problem: states "the sequence is neither correct nor the machine safe". Corrected: «اگر وارسی خطایی نشان نداد، فقط می‌دانیم که پاسخ هیچ پرسش فهرست منفی نبوده است. این به معنای درست بودن توالی یا بی‌خطر بودن دستگاه نیست.»

**W3** f:3, and a:40, b:53, c:37. Now: «عددی … که با این سیم‌پیچ و این جسم زاویه ۹۰ درجه می‌سازد … **عدد ۹۰ درجه**». Problem: a number gives 90 degrees only with a stated pulse. The same object has 13,874 (a:40, slice pulse) and 22,000 (f, 300 µs pulse); the reader sees 6000 and 3784 for one fault and no sentence connects them. The name is also used at c:60 before it is defined, and it collides with numbers: «عدد ۹۰ درجه ۲۷٬۶۰۰ می‌دهد» (z:45), «عدد ۹۰ درجه ۱۶٬۰۰۰ دارد» (z:29). Corrected name everywhere, also in the figures `map`, `order`, `translate`: **«عدد کالیبراسیون»**. f:3: «عددی را پیدا کند که در یک پالس ۳۰۰ میکروثانیه‌ای با ارتفاع ثابت، با این سیم‌پیچ و این جسم، زاویه ۹۰ درجه می‌سازد. … نتیجه را **عدد کالیبراسیون** می‌نامیم. کامپایلر، عدد قله هر پالس دیگر را از روی آن حساب می‌کند: برای جسم دوم، ۲۲٬۰۰۰ به قله ۱۳٬۸۷۴ در پالس برش می‌انجامد و ۶۰۰۰ به قله ۳۷۸۴.»

**W4** j:24 (caption) and row j:22. Now: «هر وارسی به پرسش خودش درست پاسخ داد.»; mark: «آیا کالیبراسیون انجام شده؟». Problem: false for the fourth row: the calibration was NOT done and the mark said "yes". Corrected caption: «سه وارسی اول به پرسش خود درست پاسخ دادند؛ نشان «کالیبره شده» نادرست بود.» Cell: «سری ناتمام را کامل گرفته بود و نمی‌گفت نتیجه از کدام اجراست».

**W5** j:13. Now: «نوفه و بهره گیرنده عوض نشده بود، پس زمینه یکی ماند.» Problem: «پس زمینه» is read "background" (trap of Ch 6) and the sentence has no subject. Corrected: «نوفه و بهره گیرنده عوض نشده بود؛ به همین دلیل نوفه زمینه در هر دو تصویر یکی است.»

**W6** d:34. Now: «زمان پاسخ کار $i$، مدت خودش است به‌علاوه هر بار که کاری مهم‌تر آن را قطع کرده است». Problem: adds a number of times to a duration. Corrected: «زمان پاسخ کار $i$ برابر است با مدت خود آن، به‌علاوه مدت همه کارهای مهم‌تری که پیش از پایان آن اجرا می‌شوند».

**W7** d:23. Now: guess «پر کردن بافر حداکثر چقدر منتظر می‌ماند؟», answer 37. Problem: the waiting is 35; 37 is the response time. Corrected: «پر کردن بافر حداکثر چند میلی‌ثانیه پس از درخواست **تمام می‌شود**؟»

**W8** d:79. Now: «برنامه‌ای در یک میلیون آزمون هیچ‌گاه بیش از ۲ میلی‌ثانیه دیر نکرده است. آیا مهلت ۳ میلی‌ثانیه تضمین شده است؟» Problem: compares a lateness with a deadline that holds for the response time. Corrected: «زمان پاسخ برنامه‌ای در یک میلیون آزمون هیچ‌گاه از ۲ میلی‌ثانیه بیشتر نشده است. آیا …؟»

**W9** h:48. Now: «تابع `step` هیچ شرط پنهانی ندارد. هر چه برنامه می‌تواند بکند در جدول دیده می‌شود.» Problem: the listing just above has a condition outside the table (`if event == "interlock"`), and clearing the number, named in the next sentence, is not in the table either. Corrected: «هر تغییر حالت یا در جدول `NEXT` آمده است یا در شرط اول تابع `step`، که اینترلاک را از هر حالتی به «خطا» می‌برد.»

**W10** e:70 (self-test). Now: «در ستون راست @tbl-ch41-chain». Problem: in print the right column is the list of steps; the real-time kernel stands on the LEFT. Corrected: «در طرح با هسته بی‌درنگ (@tbl-ch41-chain)». Likewise e:32 «در ستون اول» → «در طرح با رایانه معمولی».

**W11** k:39 (self-test). Now: «چه کار مشترکی میان این داستان و تصویر تیره هست؟» Problem: "what common job"; «کار» is the task in this lesson. Corrected: «خطای کاوشگر و خطای تصویر تیره چه ویژگی مشترکی دارند؟»

**W12** z:76. Now: «پردازنده حتی یک لحظه هم بیش از توانش کار نخواسته است». Problem: the processor asks for work. Corrected: «با آنکه مجموع کارها از توان پردازنده بیشتر نیست».

**W13** f:33 (table). Now: «سهمی از قله و دو همسایه آن». Problem: reads "a share of the peak" (سهمی: parabola / a share). Corrected: «منحنی درجه دوم گذرنده از بزرگ‌ترین نقطه و دو نقطه مجاور آن».

## MISLEADING

**M1** m:9 and j:7. Now: «آخرین پیام‌های آن «کالیبراسیون تمام شد» و «اسکن تمام شد» است.» Problem: read as "after the second start it calibrated, then scanned". In fact the first message was written 0.1 s after the stop, before the second start, and the program also reported the start of the scan (`d_story.txt`). The answer never returns to this message, so the reader does not recognise the solution. Corrected m:9: «سه پیام آخر آن به ترتیب «کالیبراسیون تمام شد»، «اسکن آغاز شد» و «اسکن تمام شد» است.» Add at j:7: «پیام «کالیبراسیون تمام شد» که در آغاز فصل دیدیم، همین‌جا نوشته شد: ۰٫۱ ثانیه پس از توقف و پیش از شروع دوم.»

**M2** m:5. Now: «می‌بیند جسم کج قرار گرفته است … جسم را صاف می‌کند». Problem: the object is simulated (line above); the reader sees a person at a machine that does not exist. Corrected: «می‌بیند زاویه جسم را در برنامه اشتباه وارد کرده است. توقف را می‌زند، زاویه را درست می‌کند و دوباره شروع را می‌زند.»

**M3** m:3, m:5, m:9. «برنامه» is the control program, the simulator and «برنامه هادی»: «این برنامه نوفه هم دارد» is the simulator, «برنامه هیچ خطایی» the other. Corrected m:3: «پس به جای کنسول واقعی، یک **کنسول شبیه‌سازی‌شده** می‌گذارد: برنامه‌ای جدا که رفتار کنسول، سیم‌پیچ و جسم را حساب می‌کند. این کنسول نوفه هم دارد …». Afterwards «برنامه» is only the control program.

**M4** m:3, d:7, h:39, i, j. «پاسخ» is (a) the measured signal of a pulse, (b) the reply "outputs are off", (c) the answer to a check, (d) part of «زمان پاسخ», a defined term with another meaning. The word on which the solution rests is never defined. Corrected m:3: «سیگنال هر پالس را، مانند دستگاه واقعی، کمی دیرتر برمی‌گرداند. این پیام را **پاسخ پالس** می‌نامیم.» (b) → «پیام «خروجی‌ها خاموش‌اند»»؛ h:39: «فقط با این پیام کنسول تمام می‌شود … اگر این پیام تا پایان مهلت نرسید». Its 0.3 s are the «تأخیر پاسخ پالس», never «زمان پاسخ».

**M5** c:22. Now: «زنجیره توقف سیمی @sec-ch38 از این لایه نمی‌گذرد و به آن نیازی ندارد.» Problem: can be read "and there is no need for it" (for the chain). Corrected: «زنجیره توقف سیمی @sec-ch38 جدا از این لایه کار می‌کند و باید بدون رایانه و بدون نرم‌افزار هم عمل کند. فرمان «توقف» جای آن را نمی‌گیرد.»

**M6** m:5, h:3, h:37. «توقف را می‌زند» does not say which stop; h:41 has another button. A reader can take the key on the screen for the emergency stop. Add at h:37: «این «توقف» دکمه‌ای در برنامه است که اسکن را پایان می‌دهد. هنگام خطر باید دکمه توقف اضطراری را زد، نه این دکمه را.»

**M7** h:39. Now: «در «خطا» هیچ شروعی پذیرفته نمی‌شود تا کسی علت را پیدا کند.» Problem: anybody, and finding is enough; Ch 38 says the responsible person, after REMOVING the cause. Corrected: «در حالت «خطا» هیچ شروعی پذیرفته نمی‌شود، مگر آنکه فرد مسئول علت را یافته و برطرف کرده باشد.»

**M8** e:61. Now: «حد جذب پالس در بدن و توقف اضطراری. … پایش هنگام اسکن کار مداری است که توان واقعی را می‌سنجد و بدون رایانه عمل می‌کند … توقف حق دیر رسیدن ندارد.» Problem: no verb in the answer; reads as a description of a protection that exists. Corrected: «پایش جذب پالس در بدن و توقف اضطراری نباید به این برنامه وابسته باشند. … ولی پایش هنگام اسکن باید با مداری انجام شود که توان واقعی را می‌سنجد و بدون رایانه عمل می‌کند. … اگر توقف دیر برسد، ممکن است کسی آسیب ببیند. وجود این مدارها هم به معنای بی‌خطر بودن دستگاه نیست.»

**M9** c:17. Now: «می‌گوید خروجی‌ها واقعاً روشن‌اند یا خاموش». Problem: «واقعاً» promises more than a console can know (a stuck amplifier). Corrected: «وضعی را که کنسول برای خروجی‌هایش ثبت کرده است برمی‌گرداند؛ خود تقویت‌کننده را نمی‌سنجد».

**M10** h:41. Now: «**حالت امن** ([safe state]{.ltr}) در این برنامه یعنی …», in the lesson where «حالت» has just been defined as one of six; the safe state is none of them. Corrected: «در @sec-ch38 برای هر بخش حالت امن تعیین کردیم. اینجا یعنی بهره قطع، عدد پالس صفر و گرادیان صفر. حالت امن وضع **خروجی‌هاست** و یکی از شش حالت برنامه نیست. … به معنای بی‌خطر بودن نیست.» No bold, no English (it was introduced in 38).

**M11** a:51, h:9, i. «رویداد»: in 38 and 39 a row of the table, here also a key press or a message; «جدول رویداد» and «جدول حالت و رویداد» (h:26) stand in one chapter. Corrected: a:51 «لحظه هر ردیف»; h:9 add «**رویداد** در این درس یعنی چیزی که به برنامه می‌رسد: زدن یک دکمه یا پیامی از کنسول. با ردیف‌های جدول رویداد کنسول اشتباه نشود.»; h:26 «بخشی از جدول حالت‌ها». d:65 «رخداد» → «این خطا».

**M12** z:97, z:86, z:99, z:164. «حالت پایدار» → **«حالت پایا»** (decision of Ch 9; Ch 12 and 16 have only this).

**M13** j:41 (key idea). Now: «وضع اسکن را به یاد می‌سپارد، و حافظه نادرست … تصویر نادرست می‌سازد.» Problem: "faulty memory" is a hardware fault. Corrected: «نرم‌افزار کنترل نتیجه کالیبراسیون و مرحله کار را نگه می‌دارد. اگر آنچه نگه داشته برای جسم کنونی معتبر نباشد، حتی جدولی مجاز و به‌موقع هم تصویر نادرست می‌سازد.»

**M14** d:7 (and d:11). Now: «**مهلت** لحظه‌ای است …؛ بیشترین زمان پاسخ آن از مهلت کمتر باشد»; column «مهلت (میلی‌ثانیه)». Problem: a duration is compared with an instant. Corrected: add «مهلت را از لحظه درخواست می‌سنجیم؛ «مهلت ۱۰ میلی‌ثانیه» یعنی کار باید حداکثر ۱۰ میلی‌ثانیه پس از درخواست تمام شده باشد.»

**M15** e:22 and e:28. The row «دیرکرد سیستم‌عامل، بیشترین» holds 44 ms (a lateness, Ch 38) beside 0.16 ms (a RESPONSE TIME, d:59). Corrected label: «انتظار برای سیستم‌عامل، بیشترین مقدار دیده‌شده»; caption: «۴۴ دیرکردی است که در @sec-ch38 اندازه گرفتیم و ۰٫۱۶ زمان پاسخی است که برای دو برد کوچک گزارش شده است».

**M16** d:59, z:63. Now: «مهلت آن‌ها حدود یک میکروثانیه است»؛ «مهلت پالس». Settled word (38 b:70): «خطای زمانی مجاز». Corrected: «چون خطای زمانی مجاز درون سطر حدود یک میکروثانیه یا کمتر است».

**M17** a:21, b:7, b:21, b:60, c:41, f:73, g:63, i:31, z:76. «گذشتن از» means to exceed, to pass a test, to slip through a test, and to go beyond the peak: «از حد می‌گذرد» beside «گذشتن از وارسی». Corrected: exceed → «از حد بیشتر می‌شود»; pass → «وارسی … خطایی نشان نمی‌دهد»; c:41 heading → «خطایی که هیچ‌یک از دو آزمون نشان نمی‌دهد»; f:73 → «سری باید تا پس از قله ادامه یابد»; i:31 → «هر پنج بار بیرون این بازه افتاده باشد»; z:76 → «از مهلت بیشتر می‌شود»; m:17 → «خطا نشان ندادن وارسی حدها و آزمون‌های این فصل».

**M18** i:23 and glossary. Now: «خطایی که فقط با ترتیب خاصی از دو رویداد هم‌زمان رخ می‌دهد». Problem: simultaneous events have no order; here 0.1 s lie between them. The glossary has a third word («هم‌روند»). Corrected: «گاهی نتیجه برنامه به این بستگی دارد که از دو رویداد مستقل کدام زودتر برسد. این خطا را **وابستگی به ترتیب رویدادها** ([race condition]{.ltr}) می‌نامیم.»

**M19** i:68. Now: «هیچ آزمون دستی آن را پیدا نمی‌کند. کوتاه‌ترین آن‌ها ۱۴ رویداد دارد». Problem: "none" is not shown; and ALL orders of this table have 14 events. Corrected: «یافتن آن‌ها با چند آزمون دستی بسیار نامحتمل است. در ترتیب‌های کوتاه‌تری که آزمودیم (۶ و ۱۰ رویداد) این خطا دیده نشد.» z:87 «کوتاه‌ترین ترتیب نادرست ۱۴ رویداد دارد» needs lengths 11 to 13 to be tested, or: «در ترتیب‌های ۱۰ رویدادی نبود و در ۱۴ رویدادی بود».

**M20** i:48, i:64, i:80, j:31, z:7. The lesson adds ONE number (run); key idea, answer and summary speak of two («شماره اجرا و شماره جسم»), and the listing compares only `run`. Corrected at i:48: «با عوض شدن جسم، اجرای تازه‌ای لازم است؛ پس شماره اجرا جسم را هم مشخص می‌کند.» Then everywhere only «شماره اجرا». i:80: «همراه پاسخ هر پالس باید شماره اجرای کالیبراسیون بیاید.»

## UNCLEAR

**U1** «ترجمه»، «مترجم»، «کامپایلر»، «تبدیل» for one thing (m:30, figure `map`, a:78, c:53, z:60). → program «کامپایلر» (never «مترجم»), act «ساختن جدول». m:30 «ساختن جدول، وارسی حدها و آزمون کامپایلر».
**U2** c:24, c:26, c:30, j:20, z:13, z:148 «جدول را برعکس بخوانید» reads "from the last row to the first". → one name **«بازخوانی جدول»**, explained once: «برنامه دیگری از روی جدول حساب می‌کند که در جسم چه رخ می‌دهد، یعنی راه کامپایلر را در جهت وارونه می‌رود». c:43 «برنامه بازخوان» → «برنامه بازخوانی».
**U3** c:12, c:20 «پیمان» → «قرارداد» (38, table and key idea on interfaces).
**U4** c:63, d:69, e:75 «نامزد» (also "fiancé"); → «علت ممکن» (39). d:69 «هادی این علت را کنار می‌گذارد».
**U5** d:11 header «هر چند میلی‌ثانیه»: «هر چند» is read "although". → «فاصله درخواست‌ها (میلی‌ثانیه)».
**U6** d:59 «از ۳۳۰ تا ۳۸۰ به ۹۰ تا ۱۶۰ میکروثانیه رسید» → «بیشترین زمان پاسخ با هسته معمولی ۳۳۰ تا ۳۸۰ میکروثانیه و با هسته بی‌درنگ ۹۰ تا ۱۶۰ میکروثانیه بود». d:55 «بخش‌هایی از هسته» → «بخش‌هایی از هسته سیستم‌عامل»: alone «هسته» is the nucleus. «وقفه» and «وصله» are not explained: «رسیدگی به پیام‌های سخت‌افزار (وقفه‌ها)»؛ «افزونه‌ای جدا».
**U7** d:63 «بافر باید بیش از بدترین دیرکرد رایانه جدول آماده داشته باشد» → «مدت جدولی که در بافر آماده است باید از بیشترین دیرکرد رایانه بیشتر باشد». d:73 (key idea) «بافر، دیرکرد رایانه را تا اندازه خودش بی‌اثر می‌کند» → «دیرکرد رایانه تا وقتی از مدت جدول آماده در بافر کمتر است، لحظه پالس‌ها را عوض نمی‌کند». Same line «از پردازنده سریع‌تر مهم‌تر» → «ترتیب درست اولویت‌ها بیش از سرعت پردازنده اثر دارد».
**U8** a:40 «پس قله یک پالس، ۱۲٬۳۶۰ یا ۱۳٬۸۷۴ است» → «پس عدد قله همین پالس با جسم اول ۱۲٬۳۶۰ و با جسم دوم ۱۳٬۸۷۴ است». It also gives the answer to the guess box directly below: move the box above this paragraph. a:47 «جدول درست دو جدول متفاوت است» → «برای دو جسم، دو جدول متفاوت لازم است».
**U9** a:55 header «بزرگ‌ترین عدد» over $-9856$ → «عدد با بزرگ‌ترین قدر مطلق». a:15 «سیم‌پیچ رومیزی ۱۰ میلی‌تسلا بر متر می‌خواهد» (the coil wants) → «می‌خواهیم سیم‌پیچ گرادیان دستگاه رومیزی ۱۰ میلی‌تسلا بر متر بسازد».
**U10** «گام» without its noun: a:73 «گام ۱۰ میکروثانیه»، n:6، c:13 and figure `translate` «گام‌ها» → «گام زمانی گرادیان» / «گام‌های زمانی»; «گام ساعت» stays for the tick.
**U11** b:41 «در حد است؟» (AT the limit) → «از حد کمتر است؟». b:42 «کاربر» → «بهره‌بردار»; i:74 «اپراتوری ماهر» → «یک بهره‌بردار ماهر» (not «بهره‌برداری ماهر», which reads "exploitation").
**U12** e:38 «انتظار تأخیر ۵۰ تا ۷۰ میلی‌ثانیه بود»: «انتظار» is waiting in e:24 and in 39 → «تأخیر پیش‌بینی‌شده ۵۰ تا ۷۰ میلی‌ثانیه و تأخیر اندازه‌گیری‌شده ۸۰ میلی‌ثانیه بود»; also z:128. e:3 has no subject → «دیافراگم چقدر جابه‌جا شده است؟»
**U13** h:7, h:57, g:54, c:17 «وضع» beside «حالت»: «روی هر کدام یک وضع بنویسید» → «یک حالت». Keep «وضع» for the command and the outputs; g:54 «در کدام وضع» → «در کدام محل و زاویه». Names of states: h:19 cell «کالیبراسیون» → «در حال کالیبراسیون»; figure «سری کامل و قله درون آن», «پایان» against table «سری کامل و درست», «پایان جدول» → the words of the figure and «پایان جدول» in both.
**U14** g:41, g:43 «بسامد جابه‌جا می‌شود», n:36 «نتیجه را … جابه‌جا کرد» → «تغییر می‌کند / تغییر داد». g:17 (caption without a subject) → «اثر خطای بسامد بر کالیبراسیون. پالس ۳۰۰ میکروثانیه‌ای …». g:45 heading «نتیجه، تاریخ مصرف دارد» → «نتیجه کالیبراسیون تا چه زمانی معتبر است؟»
**U15** i:3 «زمان هر کلید» → «زمان فشردن هر دکمه»؛ «خط‌های بعدازظهر» → «ردیف‌های بعدازظهر». i:11, i:13 «پالس ۶۰۰۰ فرستاده شد» reads "6000 pulses" → «پالس سوم با عدد ۶۰۰۰ فرستاده شد»، «پاسخ پالس سوم رسید» (also f:78 «سیگنال‌های ۱۰٬۰۰۰ و ۲۰٬۰۰۰» → «سیگنال پالس‌هایی با عددهای …»). i:59 «قاعده را می‌شکنند» → «قاعده در آن‌ها برقرار نیست». i:68 «قاطی می‌شوند» → «با هم شمرده می‌شوند».
**U16** m:11 «رایانه کند چرا باید تصویر را یکنواخت تیره کند؟»: «کند» twice, first read as the verb. → «چرا کندی رایانه باید همه تصویر را به یک نسبت تیره کند؟» m:25 «کی» → «چه زمانی».
**U17** k:9, k:18 «کار میانی» → «کار با اولویت میانه» once, then «کار میانه». k:10 «با قفل کاری ندارد» → «به قفل نیازی ندارد». k:24 «صف پیام» is not explained → «صف پیام: فهرستی که کار کم‌اهمیت در آن می‌نویسد و کار فوری هر وقت خواست از آن می‌خواند». k:28 «ناظر برنامه رایانه را از نو راه انداخت»: a person? → «کار دیگری که سر وقت بودن کارها را وارسی می‌کرد، رایانه را از نو راه انداخت» (from memory of the letter; check). k:32 → «زمان انتظار به کار سومی بستگی دارد که از آن قفل استفاده نمی‌کند».
**U18** n:44 «۱ میلی‌ثانیه هر ۵، ۴ میلی‌ثانیه هر ۲۰، ۱۰ میلی‌ثانیه هر ۵۰» prints «۵، ۴» and «۲۰، ۱۰» as pairs → «کار اول ۱ میلی‌ثانیه طول می‌کشد و هر ۵ میلی‌ثانیه درخواست می‌شود؛ کار دوم ۴ میلی‌ثانیه، هر ۲۰؛ کار سوم ۱۰ میلی‌ثانیه، هر ۵۰.»

## WISH

**S1** «درمان» (k:20, k:28, z:7) → «راه اصلاح» (as in 39). h:37 «دروغ است» → «نادرست است».
**S2** b:23 «یک پالس مجاز، هزار پالس غیرمجاز» → «حدهایی که فقط در کل قطار پالس دیده می‌شوند». i:35 and the listing: the repaired program still takes the LARGEST point (`max`), the method that f:28 rejects: one sentence is missing, «برای کوتاه ماندن کد، اینجا بزرگ‌ترین نقطه برداشته شده است».
**S3** k:42 «می‌بینیم» and z:174: the last bridge leads to 40, which stands BEFORE this chapter. → k:42 «در @sec-ch40 دیدیم …»; z:174 a bridge to @sec-ch42: «@sec-ch42 همین راه را با پرونده استاندارد توالی از آغاز تا تصویر می‌پیماید.»

## Answers to the special questions

1. **Software words.** «لایه», «قفل» and «اولویت» have one meaning. «کامپایل»: U1. «حالت»: M10, M12, U13; no collision with 39 if «حالت امن» always has both words. «رویداد»: collides with 38 and 39 (M11). «صف»: once, unexplained (U17); the list of pulses is rightly «فهرست». «کار»: a task, but also "work" (a:9, a:51, h:15, k:10, k:39): in d and k only the task. «شماره اجرا»: good, but alone (M20).
2. **Times.** Not everywhere apart: W7, W8, M4, M14, M15, M16. «دیرکرد» and «تأخیر» are otherwise used as settled; no «نهفتگی», no «جیتر».
3. **Scene and answer.** Same words for stop, start, dark, same file, equal noise. Broken links: W1, M1, M2, M4 (the word «پاسخ»). j:47 uses the equal noise well. Hadi's sentence on the buttons is taken up in the last key idea: good.
4. **Stopping and safety.** The warning box, h:41 (last three sentences), i:76 and z:172 are clear. To be changed: W2, M5 to M9.
5. **Title.** See the top.
6. **Tables and code.** See Print.

## Terms

Kept as settled: کنسول، جدول رویداد، گام ساعت، ردیف / سطر، خالی شدن بافر، زنجیره توقف، وصل / قطع بهره، پالس شروع از نوار قلب. Departures: رویداد (M11)، مهلت for a tolerance (M16)، بهره‌بردار (U11)، قرارداد (U3)، حالت امن introduced a second time (M10); «بی‌درنگ» (d:7) and «پیش‌اسکن» (g:3) are again bold with English although introduced in 38 and 36: repeat the meaning with a reference, without English.

| English | Write | Remark |
|---|---|---|
| sequence compiler; to compile | کامپایلر توالی؛ ساختن جدول | not «مترجم», «ترجمه» |
| event of the program | رویداد | defined at h:9; an entry of the event table is «ردیف» |
| state | حالت | one of the six; «وضع» only for outputs and the HAL command |
| state table | جدول حالت‌ها | not «جدول حالت و رویداد» |
| task, job | کار | not «وظیفه» |
| priority; to preempt | اولویت؛ «کار … را موقتاً قطع می‌کند» | always with the object «کار»: «قطع» alone is the gain |
| lock | قفل | |
| run number | شماره اجرا | of a calibration |
| answer of a pulse | پاسخ پالس | the console's report on stopping is a «پیام» |
| delay of the answer | تأخیر پاسخ پالس | never «زمان پاسخ» |
| transmitter calibration number | عدد کالیبراسیون | W3 |
| replay of the table | بازخوانی جدول | |
| kernel | هسته سیستم‌عامل | «هسته بی‌درنگ» is safe |
| interlock opens | «اینترلاک برقرار نیست» | not «قطع اینترلاک» (h:11) |

## Glossary

Wrong or weak definitions: **priority inversion** («بلوکه‌شدن وظیفه …») → «وضعی که در آن کاری با اولویت بالا منتظر کاری با اولویت پایین می‌ماند، چون آن کار قفل مشترک را دارد و کارهای دیگر آن را قطع می‌کنند.» **race condition** → «وابسته بودن نتیجه برنامه به اینکه از دو رویداد مستقل کدام زودتر برسد.» **transmitter calibration** → «یافتن عددی که در پالسی معین، با سیم‌پیچ و جسم کنونی، زاویه ۹۰ درجه می‌سازد.» **priority inheritance** «اولویت بلندترین کار» → «تا اندازه اولویت مهم‌ترین کار منتظر». **sequence compiler** «مترجم توصیف توالی» → «برنامه‌ای که پرونده توالی را، با داده‌های دستگاه و کالیبراسیون، به جدول رویداد تبدیل می‌کند.» **event table** «سطر به سطر» → «ردیف به ردیف». **deadline**: `first_chapter` 41. **worst-case latency** has the same Persian as "longest response time": give it 41 and the definition «بیشترین مقدار زمان پاسخ یک کار در همه وضع‌های ممکن».

New rows:

```csv
real-time operating system,سیستم‌عامل بی‌درنگ,RTOS,سیستم‌عاملی که انتظار کار مهم‌تر برای شروع در آن کوتاه و کران‌دار است.,41
lock,قفل,,نشانی که هر بار فقط یک کار می‌تواند آن را بگیرد و تا رها شدن آن، کارهای دیگر برای همان داده منتظر می‌مانند.,41
priority,اولویت,,رتبه‌ای که تعیین می‌کند کدام کار زودتر پردازنده را می‌گیرد.,41
run number,شماره اجرا,,شماره‌ای که همراه هر پالس و پاسخ آن می‌آید و نشان می‌دهد به کدام اجرای کالیبراسیون تعلق دارد.,41
calibration number,عدد کالیبراسیون,,عددی که در پالس ۳۰۰ میکروثانیه‌ای با ارتفاع ثابت زاویه ۹۰ درجه می‌سازد.,41
```

## Print

(Page numbers are those of the image files.)

- **Order of the tables of states and events:** right. p30: the first column (state) stands on the right, the next state is read towards the left; the cells agree with the listing. p29: arrows and labels agree with the table. p32: both time lines run from left to right with an arrow «زمان»; for a Persian text say it in the caption: «زمان از چپ به راست می‌گذرد».
- p30: the table shows 5 of 10 events, although h:15 promises «**همه** خانه‌ها»; a reader who looks for the way out of «خطا» finds only dots. Print the whole table (states as columns, ten events as rows), or say below it: «پنج رویداد دیگر: سری نادرست، جسم تازه، پاسخی نیامد، اینترلاک، علت برطرف شد».
- p30/p31: the listing of the table is split after its second line. Keep it on one page. The state names are English in the listing and Persian in the text, without a key: add one line, «`IDLE` بی‌کار، `CALIB` در حال کالیبراسیون، `READY` آماده، `RUN` در حال اسکن، `STOPPING` در حال توقف، `FAULT` خطا».
- p10/p11: the listing of `ramp_time` and `height` is split over two pages.
- p43, derivation 1, step 2: «$S_0$ .$S_2=2S_0\sin\alpha\cos\alpha=\dots$ حذف می‌شود» prints as one chain of formulas: two sentences meet at a full stop between two symbols. → «پس $S_2=\dots=2S_1\cos\alpha$. ضریب $S_0$ در نسبت حذف می‌شود و …».
- p40, summary table: «$111\ \mathrm{ms}$: $2.4\ \mathrm{mm}$» prints as a pair without a meaning → «با $111\ \mathrm{ms}$ تأخیر، $2.4\ \mathrm{mm}$». «$1000\ \mathrm{Hz}$ خطا: $+25$ درصد» → «با خطای بسامد $1000\ \mathrm{Hz}$، عدد $25$ درصد بزرگ‌تر».
- p13, table 41.2: «ولتاژ پایان آخرین بالاروی:» stands only over the first of three columns. → «ولتاژ، جفت اول»، «ولتاژ، جفت دوم»، «ولتاژ، جفت چهارم»; the caption says which voltage.
- p22, table 41.8: the last two headers name a method, not a quantity → «خطا با آخرین محل»، «خطا با پیش‌بینی».
- p39 and p42: two lines with long inline formulas are stretched (n:14; z:81): set the formulas as displays.
- p28/p29 and p36/p37: a self-test box leaves its third question alone on the next page.
- Signs, minus, quotation marks at line ends, brackets and file names: no fault of direction found.

## New recurring faults for all writers

1. "Repeats everything" in a scene is a statement: the solution must still hold when the reader takes it literally. A message quoted in the opening is taken up again in the answer, with its time.
2. «نه A درست است و نه B» after a warning asserts that both are false: «به این معنا نیست که …».
3. A calibration value is defined together with the pulse (or load, or setting) for which it holds.
4. Waiting time and time to completion are two numbers: guess box and answer use the same one.
5. In a chapter on software «برنامه», «پاسخ» and «حالت» need an owner: whose program, answer to what, state of what.
6. «ستون راست» and «ستون اول» are counted in print, where the first column is on the right: name the column.
7. "The table contains everything" is tested against the printed listing.
8. «هر چند» in a header is "although"; «سهمی از» is "a share of"; «پس زمینه» is "background".
9. A key on a screen and an emergency stop never share the bare word «توقف» without one sentence that separates them.

## For `picture-words.yml`

«عدد ۹۰ درجه» → عدد کالیبراسیون؛ «(?:جدول|خواندن) (?:را )?برعکس» → بازخوانی جدول؛ «برنامه بازخوان(?!ی)» → برنامه بازخوانی؛ «آزمون مترجم» → آزمون کامپایلر؛ «تاریخ مصرف دارد» → تا چه زمانی معتبر است؛ «حافظه نادرست» → نتیجه نامعتبر نگه‌داشته‌شده؛ «حدها سبز» → وارسی خطایی نشان نداد؛ «قاعده را می‌شکن» → قاعده برقرار نیست؛ «حالت پایدار» (ok: «حالت پایدار بسته») → حالت پایا؛ «سهمی از قله» → منحنی درجه دوم گذرنده از …. Run each on the whole book first.

## Not checked

The sources (no web), so also the sentences on Therac-25, Pathfinder, the kernel version and the diaphragm; U17 on Pathfinder is from memory. The numbers, except where a sentence contradicted the saved output, the listing or its neighbour. The programs were not run; whether an order of 11 to 13 events breaks the rule (M19) is open. Chapters 40, 42 and 43 were not read for the new words; 38 and 39 only through their term tables and a word search. The web edition.
