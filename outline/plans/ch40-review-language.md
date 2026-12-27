# Chapter 40, language review

Counts: WRONG 11, MISLEADING 19, UNCLEAR 17, WISH 3 (50 rows). Read: every sentence, the 10 `.tex` files, print p08 to p39 (p08 to p23 in the print with the old title, the rest, and p08, p17, p18 again, in the new one).
Place = letter of the file in `chapters/40/` and line (`i:23` = `_40-i-answer.qmd`, line 23; `m` = main file; `z` = closing; `n` = examples).

**The biggest items.** (1) The sentences that explain the fault contradict each other: the output was right at first, yet Hadi "corrected the error with the device that had the error" (W1); and lesson f says that the input gets one tenth, although the lesson of the chapter is that it gets twice that (W2). (2) The question asks how one can know that a console "does what it says"; the answer rightly says that the tests do not show this (M1). (3) Hadi connects the amplifier again after two of the seven tests, against his own rule four lines below (M2).

## The six questions

1. **One meaning each.**
   - «حلقه»: does not occur in the chapter. The word is settled and taught in Ch 38 (f:64): **«آزمون خروجی به ورودی»** ([loopback test]{.ltr}). Keep it, no new word. Only the heading f:1 should use it (U1).
   - «کنسول»: one meaning. «امپدانس»: does not occur; «مقاومت ورودی / خروجی» is used throughout, right for 2 MHz and as in Ch 34. «بار»: never the electrical load, which is «مصرف‌کننده», but that word is not introduced (U2); once «بار» for a ratio (U15).
   - «مبدل»: always the input converter. «تراشه»: here the converter chip, in Ch 39 the FPGA: write «تراشه مبدل» at b:36 and e:10.
   - «برد»: always the circuit board. b:36 puts the verb «می‌برد» beside it: use «می‌رساند».
   - «دامنه»: amplitude, but at j:33 «وارسی دامنه‌ای» is a range check (M15) and a:17 means the current (U4). «گستره»: range of gain, largest current and full scale (M14). «سطح»: output level, and once the area under a gradient (M13).
   - Not asked, but the largest: «سطر» (M12).
2. **Order and tables.** In the present print no header or cell overlaps in any of the 10 tables, and I found no Latin name, sign or unit in the wrong order (`C++`, `125-14`, $-61.4$, ranges are right). What is still poor is under "Print".
3. **Projects.** The table d:20 is dated and says that it is no ranking: good. Undated or too strong: M5, M6, M7, M8.
4. **Question and answer.** The first half is answered in the same words. The second half is not (M1), and «درست» is used for readings that were wrong (W3).
5. **Title.** Good: keep it. It names the subject and both halves of the chapter, without Latin names that grow old. `outline/chapters.yml` agrees. Ch 55, line 18, still quotes the old title (for its writer).
6. **Safety.** Five places can be read as permission: W4, M2, M3, M4, and M9.

## WRONG

**W1** i:19 (heading), i:23. Now: «چگونه خطا به عدد درست تبدیل شد؟»؛ «او خطا را با همان وسیله‌ای که خطا داشت درست کرده بود.» Problem: i:21 has just said that input AND output were right. There was no error to correct and the instrument had none; the adjustment MADE the error. Corrected heading: «چگونه تنظیم، خطا را ساخت و پنهان کرد؟» Text: «پیش از تنظیم، خروجی درست بود. خود تنظیم خطا را ساخت، و چون همان ورودی دوباره برای آزمون به کار رفت، خطا دیده نشد.»

**W2** f:14, f:16 figure `loop` (label «ورودی: یک‌دهم آن»). Now: «تضعیف‌کننده ۲۰ دسی‌بلی ولتاژ را به یک‌دهم می‌رساند … بیشترین ولتاژ ورودی ۰٫۱ ولت می‌شود.» Problem: this holds only with 50 ohm at the end. In exactly this wiring the input has 1 megohm and gets one fifth, 0.2 V (i:25, z:112). Corrected, without giving the solution away: «یک **تضعیف‌کننده** ([attenuator]{.ltr}) ۲۰ دسی‌بلی، بنا بر نوشته رویش، ولتاژ را به یک‌دهم می‌رساند. پس انتظار داریم حداکثر ۰٫۱ ولت به ورودی برسد. حتی اگر ولتاژ واقعی دو برابر این باشد، ۰٫۲ ولت است و هنوز بسیار کمتر از ۱ ولت.» Label: «ورودی: حدود ۰٫۱ ولت انتظار داریم». At i:25 add: «همان ضریب دو که در @sec-ch40-f-loop برای احتیاط در نظر گرفتیم، واقعاً رخ داده بود.»

**W3** m:5, m:11, m:13, i:53, z:3. Now: «همه آزمون‌ها بی‌خطاست»؛ «آزمونی که همه عددهایش درست بود». Problem: the numbers were not right, they agreed with what was wanted; and a test that hid a fault is not «بی‌خطا». Corrected m:5: «همه عددها همان است که انتظار داشت.» m:11: «پس کنسولی که در همه آزمون‌ها عدد مورد انتظار را داده، چه چیزی را به ما نگفته است؟» Question: see M1. i:53: «همه عددها مطابق انتظار بود، چون …». f:41: «اگر $ab=1$ باشد، عدد خوانده‌شده با عدد خواسته‌شده یکی است.»

**W4** z:184. Now: «کنسولی که همه را بگذراند، نباید برای انسان به کار رود.» Problem: read alone it forbids only the consoles that pass. Corrected: «هیچ کنسول این فصل، حتی اگر همه آزمون‌ها را بگذراند، نباید برای تصویربرداری از انسان به کار رود.»

**W5** h:29. Now: «خط‌های دیجیتال، از جمله فرمان وصل بهره، هنگام باز شدن ارتباط با کارت یک می‌شوند». Problem: «یک می‌شوند» reads "become one, unite"; «باز شدن ارتباط» can be the beginning or the breaking of the link; the consequence is missing. Corrected (writer: check the sense against the guide): «هنگام برقرار شدن ارتباط رایانه با کارت، خط‌های دیجیتال به مقدار منطقی ۱ می‌روند. فرمان وصل بهره هم یکی از آن‌هاست؛ پس ممکن است بهره وصل شود، بی‌آنکه کسی خواسته باشد.»

**W6** f:29, f:58, z:65. Now: «تعداد دورها در ۰٫۵ ثانیه عددی درست است و همان خطا دیده نمی‌شود»؛ «هر بار تعداد درستی دور است». Problem: "is a correct number"; in a chapter about right and wrong numbers this is the first reading. g:41 has the right term. Corrected: «عددی **صحیح**، یعنی بدون بخش کسری، است؛ به همین دلیل همان خطا دیده نمی‌شود»؛ z:65 «چون خطای زاویه هر بار تعداد صحیحی دور است». Also f:29 «این بسامد ۴۲۵۷٫۷۵ دور می‌زند» → «موجی با این بسامد ۴۲۵۷٫۷۵ دور می‌زند».

**W7** z:174, z:175. Now: «با سه مقاومت واقعی یک تضعیف‌کننده»؛ «با گرد کردن واقعی ۴۰۰۱ جریان سنجیده شد». Problem: reads as a laboratory test, in the chapter that teaches the difference between measured and calculated; z:178 says that nothing was measured. Corrected: «ماجرای صحنه با مقدار سه مقاومت یک تضعیف‌کننده ۲۰ دسی‌بلی و حل معادله‌های مدار دوباره **محاسبه** شد.»؛ «خطای پله گرادیان با گرد کردن ۴۰۰۱ مقدار جریان در برنامه **محاسبه** شد.»

**W8** e:44 (key idea) against e:28. Now: «عددی که با آهنربا سنجیده شده است حد بالایی برای خطای کنسول است». Problem: true for the phase scatter of e:32; false for the level, whose error disappears in the adjustment with the signal, as e:28 says. Corrected: «پراکندگی فازی که با آهنربا سنجیده شده، اثر آهنربا را هم در بر دارد و فقط حد بالایی برای پراکندگی فاز کنسول است. خطای سطح خروجی در تصویر پنهان می‌ماند.»

**W9** i:47 (caption). Now: «دو دایره خالی: دو آزمون هادی که عیب صحنه را نشان ندادند.» Problem: Hadi made only the short test (g:3: two pulses; Maryam objects). Corrected: «دو دایره خالی: دو آزمون خروجی به ورودی، که عیب صحنه را نشان نمی‌دهند.»

**W10** a:9 (caption), a:11. Now: «نوشته روی هر سیم کمیتی است که باید برای آن عدد داشته باشیم»؛ «هر کدام را با یک پرسش می‌نویسیم.» Problem: «ولت» and «آمپر» are units, «جدول» and «قطع» have no number; the table contains no question. Corrected caption: «شش اتصال کنسول. نوشته روی هر سیم می‌گوید نیاز آن اتصال درباره چیست.» a:11: «عددها را در فصل‌های پیش حساب کرده‌ایم. جدول زیر آن‌ها را کنار هم می‌گذارد.» Label «بهره» on the receiver wire: «سیگنال» (the word also stands in the box «وصل و قطع بهره»).

**W11** z:166. Now: «هر سطر یک آزمون است و هر سه‌تایی: …». Problem: in the listing below three of the seven tests take two lines. Corrected: «هر نام درون گیومه یک آزمون است. هر سه‌تایی به ترتیب مقدار خوانده‌شده، مقدار مورد انتظار و اختلاف پذیرفتنی را دارد.»

## MISLEADING

**M1** m:13, z:3. Now: «… پیش از وصل کردن تقویت‌کننده و آهنربا با چه آزمون‌هایی می‌توان فهمید که یک کنسول همان کاری را می‌کند که می‌گوید؟» Problem: promises proof, and "before connecting" sounds as if afterwards one may connect. i:65 and z:178 say the opposite. A console also "says" nothing. Corrected (both places): «**چرا آزمونی که همه عددهایش مطابق انتظار بود این خطا را نشان نداد، و با چه آزمون‌هایی می‌توان چنین خطاهایی را روی میز، بدون تقویت‌کننده و آهنربا، پیدا کرد؟**» Second half of the answer, before the five steps at i:57: «پاسخ بخش دوم پرسش، هفت آزمون @fig-ch40-tests است.» Goal in m (last bullet) fits already.

**M2** i:55, z:186. Now: after two tests «روی مقاومت آزمون ۸٫۱ ولت است»; end: «کنسول هادی حالا همان ولتاژی را می‌دهد که می‌گوید». Problem: he connects the amplifier again without the other five tests, although i:62 and h:40 demand all of them first. The reader copies what Hadi does. Corrected i:55: «اسیلوسکوپ ۱۱۵ می‌خواند، آزمون خروجی به ورودی هم ۱۱۵. سپس پنج آزمون دیگر را هم بدون تقویت‌کننده انجام می‌دهد. فقط پس از آن تقویت‌کننده را دوباره به مقاومت آزمون وصل می‌کند: ۸٫۱ ولت.» z:186: «سطح خروجی کنسول هادی حالا، با مصرف‌کننده ۵۰ اهمی، برابر مقدار خواسته‌شده است.»

**M3** i:65. Now: «این آزمون‌ها اجازه ادامه کار روی میز را می‌دهند، نه بیشتر.» Problem: a permission, with a limit that everybody reads differently. Corrected: «گذراندن این آزمون‌ها مجوز هیچ کاری نیست. فقط می‌گوید عیب‌های @fig-ch40-tests در این کنسول، با این نسخه برنامه و این سیم‌کشی، دیده نشد.»

**M4** h:31. Now: «اگر چنین نبود، ترتیب روشن کردن دستگاه از همین‌جا معلوم می‌شود: نخست کنسول …، سپس تقویت‌کننده‌ها». Problem: a failed test is answered with a switching order, as if the console could then be used. Corrected: «اگر در یکی از این پنج کار خروجی صفر نماند، تقویت‌کننده نباید وصل شود تا علت برطرف شود. در هر حال نخست کنسول روشن و آماده می‌شود و سپس تقویت‌کننده‌ها؛ هنگام خاموش کردن، برعکس. این ترتیب جای زنجیره توقف سیمی را نمی‌گیرد.»

**M5** e:28. Now: «هر سه کنسول تصویر داده‌اند. … پس کنسول‌های متن‌باز کار می‌کنند.» Problem: a guarantee for a whole class, drawn from three; the first sentence has no source for OCRA and Nexus. Corrected: «سازندگان هر سه کنسول تصویر منتشر کرده‌اند [منبع هر کدام]. … پس هر سه، دست‌کم در شرایط همان آزمایش‌ها، برای گرفتن تصویر کافی بوده‌اند.»

**M6** d:34, d:36, h:5. Now: «نشان می‌دهد»، «اکنون فقط … پشتیبانی می‌شود»، «هنوز باز است». Problem: "now" of a book has no date. Corrected: «در ۲۴ دسامبر ۲۰۲۶ صفحه مخزن … را نشان می‌داد»؛ «پرونده تنظیم [MaRCoS]{.ltr} در همان تاریخ می‌گفت که فقط ساعت ۱۲۲٫۸۸ مگاهرتز پشتیبانی می‌شود»؛ «یادداشتی از دسامبر ۲۰۲۰، که در دسامبر ۲۰۲۶ هنوز باز بود». d:36 «اعلام کرده بود» → «در ۲۰۲۵ اعلام کرد».

**M7** f:31. Now: «دستگاه‌های واقعی این آزمون را با حدهای تنگ‌تر هم انجام می‌دهند.» Problem: a device does not test itself, and only one project is cited. «در همان کار» has no owner. Corrected: «سازندگان کنسول [Nexus]{.ltr} این آزمون را با حدی تنگ‌تر منتشر کرده‌اند: … . همان سازندگان نوشته‌اند که در برنامه خود خطایی یافته‌اند: برنامه، هنگام وارسی دامنه پالس، فقط بزرگ‌ترین مقدار مثبت را در نظر می‌گرفت؛ پس پالسی با قله منفی بزرگ‌تر بریده می‌شد.»

**M8** z:61 (d, answer 2). Now: «نشان می‌دهد کاربر هست و عیب پنهان نمی‌شود». Problem: a guarantee; faults that nobody reported stay hidden. Corrected: «نشان می‌دهد کسانی برنامه را به کار می‌برند و دست‌کم بخشی از عیب‌ها را می‌نویسند.»

**M9** n:67. Now: «خروجی هر برد با دو کابل هم‌طول به ورودی برد دیگر». Problem: an instruction to join output and input without attenuator, against the chapter's own warning (f:7). Corrected: «خروجی هر برد را، پس از حساب کردن ولتاژ و از راه یک تضعیف‌کننده، به ورودی برد دیگر وصل می‌کنیم؛ دو کابل باید هم‌طول باشند.» h:29 likewise: after «با دستور توقف فرستاد» add «این راه توقف اضطراری نیست».

**M10** c:37 (key idea), z:13. Now: «در کدگذاری فازی دستگاه رومیزی، ۱۲ بیت برای گرادیان کافی است.» Problem: exercise 3 shows that 12 bits are NOT enough for 256 rows on the same machine. Corrected: «برای کدگذاری فازی تصویر ۶۴ سطری دستگاه رومیزی، با معیار ۰٫۱ رادیان، ۱۲ بیت کافی است؛ با تعداد سطر بیشتر، بیت بیشتری لازم می‌شود.» z:13: «12 بیت برای 64 سطر».

**M11** b:26 to b:47. «گستره مجاز» is a verdict without its criterion: 50 dB lies outside the range of the 14-bit board, yet 93 per cent of the SNR remains, and the reader sees no fault. Remind him at b:30: «گستره مجاز بهره (@sec-ch36) بهره‌هایی است که در آن بزرگ‌ترین سیگنال اشباع نمی‌شود و نوفه مبدل کمتر از ۵ درصد نسبت سیگنال به نوفه را کم می‌کند. ۹٫۷ دسی‌بل پایین از همین ۵ درصد به دست می‌آید.» b:47 «وضع برعکس می‌شود» → «بهره در گستره برد ۱۶ بیتی است و کمی پایین‌تر از گستره برد ۱۴ بیتی: …».

**M12** a:34, a:36, a:42, a:48, a:49, c:29, e:28, e:40, e:49, i:49, i:60, z:55, z:63, z:173 (row of a table); j:3, j:23, j:31 (line of code). Settled since Ch 38: «سطر» is only a line of the image; table **«ردیف»**, code **«خط»**. Here f:24 («یک پالس در هر سطر») and f:29 («سطر آخر قولی است که …») use both meanings within six lines. Corrected f:29: «ردیف آخر جدول چیزی را می‌آزماید که @sec-ch38 وعده داده بود.»

**M13** c:9 «سطح زیر گرادیان» (area) beside «سطح خروجی» (level). Corrected: «چون فاز هر نقطه با حاصل‌ضرب گرادیان در زمان متناسب است». And define the other at a:15: «سطح خروجی، یعنی ولتاژ قله روی ۵۰ اهم».

**M14** c:29 «**گستره.** محور تونل ۱۴٫۱ آمپر می‌خواهد»; z:140, z:142 «گستره» for the largest input. Corrected: «**بیشینه جریان.** …» (c:37 already says «جریان بیشینه»); z: «بیشینه ورودی، مقاومت». «گستره» then stays for the gain and for the 16-bit number. c:29 end: «یکی از دو برد را … کنار می‌گذارد» → «این ردیف جدول نیاز نشان می‌دهد که برد ۱۰ آمپری برای این محور کافی نیست، مگر آنکه گرادیان کمتری بپذیریم.»

**M15** j:33, j:44. Now: «وارسی دامنه‌ای ندیدیم»؛ «بریده نمی‌شود؛ علامتش عوض می‌شود». Problem: amplitude or range?; and 1.1 becomes $-0.9$, not $-1.1$. Corrected: «ندیدیم که برنامه بزرگ‌تر نبودن مقدار از ۱ را وارسی کند»؛ «مقدار کمی بزرگ‌تر از ۱ بریده نمی‌شود، بلکه ۲ واحد از آن کم می‌شود و منفی می‌شود».

**M16** f:7 against b:9. Now: «ورودی برد ۱۶ بیتی بیش از ۰٫۵ ولت قله را تحمل نمی‌کند؛ برد ۱۴ بیتی در این بسامد ۱ ولت.» Problem: the table gives 0.25 V as the largest input of the same board; the reader cannot tell "reads correctly" from "survives"; the second half has no verb and can be read "tolerates 1 V" or "does not". Corrected: «ورودی برد ۱۶ بیتی تا ۰٫۲۵ ولت قله را درست می‌خواند و ولتاژ آن نباید از ۰٫۵ ولت قله بیشتر شود. برای برد ۱۴ بیتی در این بسامد، ولتاژ ورودی نباید از ۱ ولت قله بیشتر شود.»

**M17** e:17, e:19, e:24. «حد 0.25 درصد» and «حد 0.6 درصد»: per cent of what? A jitter in per cent has no meaning by itself. And «نوشته‌اند: ادامه می‌یابد» is stronger than h:29 («شاید»). Corrected: «آزمون همراه برنامه، حد 0.25 درصد …» with the quantity named (writer: from the source); «خروجی به ورودی، خطای دامنه تا 0.6 درصد»؛ «نوشته‌اند: ممکن است ادامه یابد».

**M18** figure `tests`, rows 3 and 5. «علامت وارونه در هر دو»: both what? «دو نوسان‌ساز ناهمگام»: «همگام» is settled as "same clock and same zero", and these two have that. Corrected: «علامت وارونه در خروجی و ورودی»؛ «دو نوسان‌ساز با بسامد کمی متفاوت».

**M19** i:39. Now: «این جهت خطرناک‌تر است.» Dangerous for what? The sentence before speaks of a small signal. Corrected: «این خطا زیان‌بارتر است، چون توان چهار برابر به سیم‌پیچ و جسم می‌رسد.»

## UNCLEAR

**U1** Headings that do not name their subject. f:1 «نخستین کابل» → «آزمون خروجی به ورودی». h:1 «وقتی از کنسول هیچ نخواسته‌ایم» → «کنسول بی‌فرمان: نوفه، روشن شدن و قطع رایانه». h:9 «سکوت گیرنده» → «نوفه گیرنده با ۵۰ اهم». i:1 «نصف ولتاژ کجا رفت؟» → «مقاومت مصرف‌کننده: چرا ولتاژ نصف شد؟» d:5 «قول، در متن پروانه است» → «پروانه چه اجازه‌ای می‌دهد؟» j:1 «فرمان‌های یک کنسول منتشرشده» («فرمان» is settled as console to part) → «درس تکمیلی: خواندن برنامه یک کنسول متن‌باز».

**U2** i:13. «مصرف‌کننده» is used seven times and never introduced; an oscilloscope "consumes" nothing for the reader. → «هر چه به خروجی وصل شود، در این درس **مصرف‌کننده** نام دارد، حتی اگر فقط یک اسیلوسکوپ باشد. $R$ مقاومت آن است و $E$ ولتاژ خروجی وقتی هیچ چیز به آن وصل نیست.» Ch 35 has «دو بار ۵۰ اهمی» for the same thing (coordinator).

**U3** f:12 «بیشترین ولتاژی که وارد می‌تواند شود»: broken order. → «بیشترین ولتاژی که از خروجی بیرون می‌آید، و بیشترین ولتاژی که ورودی تحمل می‌کند.»

**U4** Table a:13. «بهره‌ای که مبدل با آن کار کند | 60 دسی‌بل، ساخته‌شده» → «بهره زنجیره گیرنده | 60 دسی‌بل (ساخته‌ایم)»؛ «گرادیان، دامنه» → «گرادیان، جریان»؛ «نخستین نمونه پاک» → «نخستین نمونه بدون اثر پالس»؛ «صفر شدن همه خروجی‌ها» → «همه خروجی‌ها صفر، بهره قطع» (as h:31).

**U5** b:24. «برد ۱۴ بیتی تا ۱ ولت جا دارد. برد ۱۶ بیتی تا ۰٫۲۵ ولت.» No verb; «بریده» here, «اشباع» in the figure and key idea. → «برد ۱۴ بیتی تا ۱ ولت را می‌خواند، ولی برد ۱۶ بیتی فقط تا ۰٫۲۵ ولت. پس مبدل برد ۱۶ بیتی اشباع می‌شود: قله‌های اکو بریده می‌شوند.»

**U6** b:36 «این نوفه در ۶۱٫۴ مگاهرتز پخش است» reads "at 61.4 MHz". → «این نوفه در باندی به پهنای ۶۱٫۴ مگاهرتز پخش است و فقط ۲۰ کیلوهرتز از آن به داده ما می‌رسد؛ توان آن ۳۴٫۹ دسی‌بل کمتر است».

**U7** b:51. «۶۳ دسی‌بل را به کار بردیم»: the number has not appeared, nor its quantity. → «گستره برد ۱۴ بیتی را با نسبت سیگنال به نوفه ۶۳ دسی‌بل حساب کردیم، که روی خود برد سنجیده شده است».

**U8** b:58 (key idea) «اگر بهره همان بماند، ممکن است اشباع شود.» No subject, and the cause is not the lower noise but the smaller largest input. → «مبدلی که بیشینه ورودی کوچک‌تری دارد، با همان بهره زودتر اشباع می‌شود.»

**U9** Four names for one paper: «برگه داده»، «برگه مشخصات» (a:34, a:42, h:40)، «برگه برد» (a:36, a:42)، «مشخصات برد» (h:29). → «برگه داده» everywhere (42 uses in volumes 4 and 5), «برگه داده برد» or «برگه داده تراشه» where it matters.

**U10** «خط ناخواسته» (e:3, e:21) is not introduced: a line of the picture, a wire? → e:3 «برای مبدل گیرنده می‌نویسد که **خط‌های ناخواسته طیف**، یعنی بسامدهایی که خود مبدل می‌سازد، ۹۰ دسی‌بل ضعیف‌تر از سیگنال‌اند»؛ table: «خط ناخواسته طیف».

**U11** g:31, g:37. «فازی که با آهنگ ثابت تغییر می‌کند یعنی دو بسامد کمی متفاوت.»؛ «حدود ۱۰ میلی‌هرتز در ۲٫۱ مگاهرتز.» → «اگر اختلاف فاز دو موج با آهنگ ثابت تغییر کند، بسامد آن‌ها کمی متفاوت است.»؛ «این اختلاف حدود ۱۰ میلی‌هرتز است، در برابر بسامد ۲٫۱ مگاهرتز. علت آن ساعت نیست، چون …». g:43 «دومی تقریباً دست نمی‌زند» → «دومی آن را تقریباً تغییر نمی‌دهد».

**U12** g:57, g:61, i:45, z:16, z:36: «بلندترین اسکن»، «آزمون بلند» («بلند» of a pulse is height). → «طولانی‌ترین اسکن»، «آزمون طولانی». g:57 «آزمون هم روشن است» reads "the test is switched on" → «آزمون لازم از همین‌جا به دست می‌آید».

**U13** h:11, h:17. «ورودی را با ۵۰ اهم می‌بندیم» ("close") → «به ورودی یک مقاومت ۵۰ اهمی وصل می‌کنیم»؛ «آزمون روی میز باید به ۱۶۰ نزدیک باشد» → «نتیجه آزمون روی میز باید به ۱۶۰ میکروثانیه نزدیک باشد»؛ h:29 «درباره سومی» → «درباره بستن برنامه».

**U14** f:35 to f:41. «ولتاژ واقعی به ازای هر عدد خواسته‌شده» reads "for every number". The equation has English words in a Persian text. → «ضریب خروجی $a$ (ولتاژ واقعی تقسیم بر عدد خواسته‌شده) و ضریب ورودی $b$ (عدد خوانده‌شده تقسیم بر ولتاژ واقعی). اگر عدد خواسته‌شده $c$ و عدد خوانده‌شده $r$ باشد:» $r=a\,b\,c$.

**U15** Pictures and ratios. c:43, g:68 «آزار می‌دهد» → «زیان دارد»؛ i:49 «هیچ ستونی همه عیب‌ها را نمی‌بیند» → «هیچ آزمونی همه عیب‌ها را نشان نمی‌دهد» (same in i:69, last sentence)؛ z:97 «۲۵۶ بار کوچک‌تر» → «یک‌دویست‌وپنجاه‌وششم آن»؛ c:31 «تغییر آن با دما را نه» → «ولی تغییر آن با دما را نمی‌توان یک بار برای همیشه کم کرد»؛ g:29 «گوشه آبی» → «کادر آبی».

**U16** i:53 «ورودی باز، دو برابر آنچه ۵۰ اهم می‌دید می‌خواند»: «ورودی باز» is an input with nothing connected; ohms do not see. → «ورودی ۱ مگااهمی دو برابر ولتاژی را می‌خواند که روی ۵۰ اهم می‌بود». i:15 caption «یک خروجی با دو مصرف‌کننده» (both at once?) → «یک خروجی، هر بار با یک مصرف‌کننده».

**U17** Summary table z:12 to z:17: telegram style, and the column «عدد دستگاه رومیزی» holds «نه پشتیبانی، نه ایمنی». → column «نتیجه برای دستگاه رومیزی»؛ z:12 «60 دسی‌بل: برد 14 بیتی مناسب، برد 16 بیتی اشباع»؛ z:14 «پشتیبانی و ایمنی را وعده نمی‌دهد»؛ z:16 «0.03 رادیان از سطر به سطر، 2.0 رادیان در کل اسکن»؛ z:17 «57 میلی‌ولت به جای 115».

## WISH

**S1** i:21, f:47: a «باتری ۱ ولتی» does not exist in a drawer, and a common cell of 1.5 V exceeds the input. → «ولتاژ ۱ ولت، که با یک باتری و دو مقاومت ساخته بود».
**S2** d:9, d:10: add one sentence: «این خلاصه جای متن پروانه را نمی‌گیرد و مشورت حقوقی نیست.» «محصولی بسته» → «محصولی که متن برنامه آن منتشر نمی‌شود»؛ «نام» → «نام صاحب اثر».
**S3** m:16 heading «نباید به انسان … برسد» → «کنسول این فصل نباید برای تصویربرداری از انسان به کار رود». The box itself is good. h:33 to h:36 is good.

## Terms of volume 5

In agreement: کنسول، جدول رویداد، پالس شروع، لرزش زمانی، تأخیر، عدد گام فاز، نوسان‌ساز مرجع / موج مرجع، ثبّات، حالت امن، زنجیره توقف، وصل / قطع بهره، سفت‌افزار، آزمون خروجی به ورودی; no «طیف‌سنج», «تیک», «تریگر», «جیتر», «نهفتگی».

| Place | Now | Settled |
|---|---|---|
| M12 | سطر (table, code) | ردیف؛ خط |
| j:1, j:3, z:178 | فرمان‌ها (lines of a program) | دستور |
| figure `tests` | ناهمگام | M18 |
| j:7, j:29 | فهرست زمان‌ها | فهرست لحظه‌ها |
| d:18 | نگهداری | نگه‌داری |
| d:18 | «جدول را … برداشتیم» (removed) | «این جدول را … از روی خود مخزن‌ها نوشتیم» |
| z:182 | تصویربرداری نفوذ | تصویربرداری دیفیوژن |
| z:67 | قفل ساعت (a lock is software in 41) | «از دست رفتن همگامی با ساعت مرجع» |
| z:150 | ماجرا ساختگی است ("faked") | «ماجرای صحنه داستان است» |
| i:29 | مربع ولتاژ | توان دوم ولتاژ |

New for the volume: load = «مصرف‌کننده» (U2); data sheet = «برگه داده»; spurious line = «خط ناخواسته طیف»; output level = «سطح خروجی».

## Glossary

The eight rows of the chapter are right. Changes: **code repository** «نگهداری» → «نگه‌داری». **attenuator**: add «نسبت نوشته‌شده روی آن فقط با مصرف‌کننده ۵۰ اهمی درست است.» New rows:

```csv
load,مصرف‌کننده,,هر چه به یک خروجی وصل شود و از آن جریان بگیرد.,40
output level,سطح خروجی,,ولتاژ قله یا توان یک خروجی روی مصرف‌کننده‌ای با مقاومت معلوم، معمولاً ۵۰ اهم.,40
```

## Print

(Page numbers are those of the image files.)

- **Tables.** Looked at all ten: p10, p11, p16, p18, p20, p22, p30, p31, p33, p37. No overlap in this print. But cells of two lines run into the next row (p16, p18, p20, p33, p37), because nothing separates the rows. Worst: p18, where «درصد», «اهم», «اسکنر» stand alone as if they were rows. Shorten the cells («سطح خروجی، 50 اهم») and add space or thin rules.
- p33: «بیرون از 26 / تا 56» breaks inside the range (cured by U17). p37: «$-61.4$،» stands alone without its unit: write $-61.4\ \mathrm{dBm}$ and one value per line.
- p10: «۲۰ میکروتسلا» and «10 میلی‌تسلا» in one column: Latin digits in cells. p37 likewise «۱٫۲ و ۱٫۱۵».
- p30, j:25: «درس @sec-…» prints «درس بخش 40.10»: delete «درس».
- p13: figure `gain` labels one cause «نوفه مبدل زیاد» and, below it, «نوفه»: use the same label. Its caption gives no conclusion: «بهره ۶۰ دسی‌بل در گستره برد ۱۴ بیتی است و از گستره برد ۱۶ بیتی بیشتر است.»
- p17: a third of the page is empty before the table; p23/p24: the self-test box is split after its first question.

## New recurring faults for all writers

1. An adjustment that creates an error does not "correct" it: say what was right before.
2. "All tests were right" for a test that hid a fault: «مطابق انتظار», never «درست» or «بی‌خطا».
3. «عدد درست» beside right and wrong readings is "a correct number": an integer is «عدد صحیح».
4. A digital line does not «یک می‌شود» ("unite"): «به مقدار منطقی ۱ می‌رود».
5. «واقعی» and «سنجیده» never stand in the description of a calculation.
6. The person in the story follows the safety order that the chapter teaches, also in the happy end.
7. A failed safety test is followed by "do not connect", not by a work-around.
8. «کنسولی که آزمون را بگذراند نباید …» forbids only those that pass: «هیچ …، حتی اگر …».
9. The state of a repository or product: verb in the past with its date, never «اکنون» or «هنوز».
10. The value printed on a part (attenuator, generator) is given with the condition for which it holds.

## For `picture-words.yml`

«آزمون سکوت|سکوت (?:گیرنده|با ۵۰ اهم)» → آزمون نوفه با ۵۰ اهم؛ «نخستین کابل» → آزمون خروجی به ورودی؛ «ستون[^.]{0,20} نمی‌بیند» → آزمون عیب را نشان نمی‌دهد؛ «یک می‌شوند» → به مقدار منطقی ۱ می‌روند؛ «برگه برد» → برگه داده. Run each on the whole book first.

## Not checked

The sources (no web), so also what the guides of Nexus and MaRCoS really say (W5, M17) and whether OCRA and Nexus published images (M5). The numbers, except where two places of the chapter contradicted each other (W2, M10, M16). The programs were not run. The web edition. The print was regenerated while I was reading; I compared p08, p17 and p18 of both versions and saw no change except the title.
