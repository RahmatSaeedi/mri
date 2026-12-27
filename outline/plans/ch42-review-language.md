# Chapter 42, language review

Counts: WRONG 10, MISLEADING 17, UNCLEAR 15, WISH 3 (45 rows). Read: every sentence, the words of the nine `.tex` files, the print (p08 to p43 on the contact sheets; p08, p10, p12, p17, p23, p25, p26, p28, p29, p34, p39, p41 at full size).
Place = letter of the file in `chapters/42/` and line (`h:101` = `_42-h-answer.qmd`, line 101; `m` = main file; `n` = examples; `z` = closing).

**The three biggest items.** (1) The answer of the chapter is written with the wrong noun: «زاویه پالس» is the flip angle (W1). (2) The chapter says that no delay stands in the file, and prints the column «تأخیر» of the file (W2). (3) «خواننده» names two programs, and the text calls the second one independent although both use the same function to read the file (W3, M1).

**Title.** Main file and `chapters.yml` agree: «از پرونده توالی تا داده: Pulseq روی کنسول واقعی». Not true: z:196 says that no console was switched on. Proposal: **«از پرونده توالی تا داده: مفسّر Pulseq و آزمون آن»**. It names the two subjects and continues the title of 41.

## WRONG

**W1** g:28, g:36, g:46, g:52, g:54, g:91, h:1 to h:123, z:5, z:19, tables `record`, `matrix`, `turns`, figure `angle` (axis «زاویه (دور)»). Now: «در راه کنسول **زاویه پالس‌های بازکانونی** عوض شد»؛ «فقط زاویه پالس‌های بازکانونی نادرست است». Problem: read alone, "the angle of a refocusing pulse" is 180 degrees, the flip angle (glossary «زاویه چرخش»). The same chapter uses it so: d:7 «زاویه‌ها … ۸۰ به جای ۹۰ درجه», h:75 «در لبه‌های برش زاویه پالس کمتر از ۱۸۰ درجه است», ladder row «فانتوم: زاویه». The opening clue and the file say «فاز پالس‌ها»; the answer then uses another word. Corrected: **«فاز»** for the direction of $B_1$, **«زاویه چرخش»** for 90 and 180, everywhere.
- Definition at b:53: «پالس **فاز** هم دارد: زاویه $B_1$ نسبت به موج مرجع. فاز را با زاویه چرخش، یعنی ۹۰ یا ۱۸۰ درجه، اشتباه نگیرید.»
- h:101 and z:5: «در راه کنسول **فاز پالس‌های بازکانونی** عوض شد. عدد ستون فاز، فاز پالس در **آغاز** شکل آن است؛ مفسّر آن را فاز **مرکز** پالس گرفت.»
- h:123 (key idea): «در پرونده [Pulseq]{.ltr} ستون فاز، فاز پالس را در آغاز شکل آن می‌دهد و نویسنده توالی تغییر فاز تا مرکز را در آن جبران می‌کند. مفسّری که این عدد را فاز مرکز بگیرد خطایی به اندازه $f\,t_c$ دور می‌سازد. خطا را در مفسّر اصلاح کنید، نه در پرونده.»
- g:54: «فقط **فاز پالس‌های بازکانونی** در همان سه برش خراب نادرست است». Headers: «خطای فاز، پالس ۹۰»، «خطای فاز، پالس‌های بازکانونی»; `matrix`: «فاز»، «لحظه، فاز». Axis: «فاز (دور)».
- d:7: «زاویه‌های چرخش به همین نسبت کم می‌شوند»; h:75: «در لبه‌های برش زاویه چرخش کمتر از ۱۸۰ درجه است»; ladder: «زاویه چرخش، بسامد، تصویر».
- h:70, h:74 (echoes): «فاز مغناطش»، «فاز اکوها یک در میان عوض می‌شود».

**W2** a:42 (key idea), z:13 (table). Now: «گام ساعت، ولت، آمپر، تأخیر و حد دستگاه در آن نیست»؛ «بدون ولت، آمپر و تأخیر». Problem: 20 lines above, @tbl-ch42-row prints the column «تأخیر، ۱۴۰ میکروثانیه» of the file, and f:7 uses the delay 340. Two things: the delay of an event in its block (Ch 19) and the delay of a path (Ch 38). Corrected: «گام ساعت، ولت، آمپر، تأخیر مسیرهای دستگاه و حدهای آن در پرونده نیست.» After the table add: «ستون «تأخیر» فاصله آغاز بلوک تا آغاز پالس است و توالی آن را تعیین می‌کند. تأخیر مسیر (@sec-ch38) چیز دیگری است و در پرونده نیست.» z:13: «بدون ولت، آمپر و تأخیر مسیرها».

**W3** h:103, h:113, z:9, z:191. Now: «با خواننده‌ای مستقل»؛ «خواننده دومی بسازید که از مفسّر چیزی نگیرد»؛ «خواننده‌ای که از مفسّر چیزی نمی‌گیرد». Problem: contradicts g:28 and z:196: both programs share the function that opens the text and the list of machine numbers. Corrected h:103, z:9: «با خواننده دومی که حساب فاز، لحظه و دامنه را جداگانه و از روی مشخصات قالب انجام می‌دهد»; z:9 add «(تابع باز کردن متن پرونده در هر دو یکی است؛ خطای آن در این مقایسه دیده نمی‌شود)». h:113: «خواننده دومی بسازید که هیچ حسابی را از مفسّر نگیرد. هر چه را میان این دو مشترک می‌ماند بنویسید؛ خطای آن بخش پنهان می‌ماند.»

**W4** h:103. Now: «آزمونی که آن را روی میز نشان داد». Problem: nothing stood on a bench; the console is simulated. This is the sentence that answers the third part of the question. Corrected: «آزمونی که خطا را در شبیه‌سازی نشان داد، مقایسه خروجی ثبت‌شده با خواسته پرونده در چند برش بود. همین آزمون را می‌توان روی میز، با کنسول واقعی و بدون تقویت‌کننده و آهنربا، انجام داد؛ ما هنوز آن را روی کنسول واقعی انجام نداده‌ایم.» Same in z:9 (one sentence) and g:22: «کنسول شبیه‌سازی‌شده هادی در مرحله سوم است» for «کنسول هادی در پله سوم است. هیچ تقویت‌کننده‌ای وصل نیست.»

**W5** m:9. Now: «نیلوفر، متخصص تصویربرداری». Problem: `story.md` and 41 m:5 have «کارشناس تصویربرداری»; «متخصص» is a medical specialist. Corrected: «نیلوفر، کارشناس تصویربرداری،».

**W6** b:7, b:9, figure `chain`, z:26 (exercise 1), z:91 (answer 1). Now: box «میدان» over 9.1745 mT/m; «هرتز را به میدان تبدیل می‌کند»؛ «میدان، جریان و عدد مبدل را حساب کنید»؛ «میدان ۶٫۸۱ میلی‌تسلا بر متر». Problem: that is a gradient, not a field; the caption says so. Corrected: box «شدت گرادیان»; b:9 «نخست $\bar\gamma$ هرتز بر متر را به شدت گرادیان تبدیل می‌کند»; exercise and answer «شدت گرادیان». Also one missing step before @eq-ch42-number: «۳۹۰٬۶۲۵ هرتز بر متر همان ۳۹۰٫۶۲۵ کیلوهرتز بر متر است.»

**W7** f:3. Now: «کنسول ۶۴ عدد برمی‌گرداند.» Problem: f:22 says two numbers for each sample, f:43 says 128. Corrected: «کنسول در همین مدت ۱۲۸ عدد برمی‌گرداند که از آن‌ها ۶۴ نمونه ساخته می‌شود. بازسازی فرض می‌کند نمونه شماره ۳۲، با شمردن از صفر، در لحظه اکوست. آیا چنین است؟»

**W8** h:97. Now: «خطا وقتی پدید آمد که هر کدام قرارداد دیگری را فرض کرد.» Problem: says that each assumed the OTHER's convention; then there would be no error, or another one. Maryam followed the rule of the file. Corrected: «خطا وقتی پدید آمد که هادی، بدون پرسیدن، قرارداد جدول‌های خود گروه را برای پرونده هم به کار برد.»

**W9** e:65 (key idea). Now: «تأخیر را از سطح میان فرمان و ثبت بخوانید.» Problem: an area in ampere-microseconds is no delay; z:17 has it right. Corrected: «تأخیر برابر است با سطح میان منحنی فرمان و منحنی جریان ثبت‌شده، تقسیم بر جریان نهایی.»

**W10** d:3. Now: «دو عدد اول به جسم درون دستگاه وابسته‌اند … سومی … فقط با تعمیر یا تعویض عوض می‌شود.» Problem: the reference frequency of a permanent magnet depends first of all on its temperature (story: −2.6 kHz per °C at 50 mT); the self-test d.1 then asks about "the object". Corrected: «بسامد مرجع بیش از همه به دمای آهنربا وابسته است و عدد دوم به جسم درون سیم‌پیچ. هر دو پیش از هر اندازه‌گیری از نو پیدا می‌شوند (@sec-ch41).»

## MISLEADING

**M1** «خواننده». In g it is Maryam's program that calculates what the file asks for; in i:3, i:17, i:21, i:38, i:58 «خواننده پرونده», «خواننده ما» is the function that opens the text, the very part that both SHARE; h:97 «قرارداد میان نویسنده و خواننده» is anybody. Corrected: keep **«خواننده دوم»** for g only, defined at g:26: «پس مریم برنامه دومی می‌نویسد که خواسته پرونده را در هر لحظه حساب می‌کند. آن را **خواننده دوم** می‌نامیم.»; in i «تابع خواندن پرونده» / «این تابع»; h:97 «میان نویسنده توالی و مفسّر». Heading g:24 «دو خواننده برای یک پرونده» → «خواسته پرونده را چه برنامه‌ای حساب کند؟» One sentence should tie it to 41: «این همان فکر بازخوانی جدول در @sec-ch41 است؛ این بار به جای جدول، خروجی ثبت‌شده را می‌سنجیم.»

**M2** a:32. Now: «… در @sec-ch41 کامپایلر توالی نام داشت. در نوشته‌های Pulseq به آن مفسّر توالی می‌گویند.» Two terms for one thing, and Nexus and marga (j) are also "interpreters" of another construction. Corrected: «برنامه‌ای که پرونده را برای یک دستگاه معین به فرمان تبدیل می‌کند **مفسّر توالی** ([sequence interpreter]{.ltr}) نام دارد. مفسّر هادی پیش از شروع اسکن کل جدول رویداد را می‌سازد؛ پس همان کار کامپایلر توالی @sec-ch41 را می‌کند، این بار برای قالب [Pulseq]{.ltr}.»

**M3** h:3, h:17, a:28. Now: Hadi: «در @sec-ch38 به همین نتیجه رسیدیم»; the rule is found only at h:17. Problem: 38 i:78 already prints «در Pulseq زاویه … از **آغاز** همان پالس شمرده می‌شود، نه از مرکز آن» with the same cure and source. The attentive reader knows the answer and finds that the group forgot it; the question mark in @tbl-ch42-row looks like ignorance of our own book. Corrected, after h:5: «@sec-ch38 هشدار داده بود که [Pulseq]{.ltr} از آغاز پالس می‌شمارد. هادی مفسّر را از روی قاعده جدول‌های خود گروه نوشت و آن هشدار را به کار نبست.»

**M4** @eq-ch42-angle against 38, eq. `cure`. Here $\theta=\varphi+2\pi f(t-t_0)$; there $\varphi(t)=-2\pi\delta(t-t_p)$. Other sign, other letter, and $t_p$ is the instant of the centre there, the DURATION here. Corrected, below the equation: «در @sec-ch38 همین اختلاف بسامد $\delta$ نام داشت و فاز با علامت منفی نوشته شد، چون آنجا قرارداد $e^{-i\omega t}$ بود. اینجا مانند پرونده $\cos(\omega t+\varphi)$ را به کار می‌بریم. $t_p$ در این فصل مدت پالس است، نه لحظه مرکز آن.» (Expert: confirm the reason for the sign.)

**M5** «عدد کالیبراسیون» (d:55, g:70, h:117). In 41 it is a glossary term: the number that gives 90 degrees in a pulse of 300 µs (22,000). Here it is 1.00 nT per unit, or any of three numbers. Corrected: d:55 «کدام یک از این سه عدد …»; g:70 «میدان به ازای هر واحد عدد کهنه است»; h:117 «عددهای وابسته به دستگاه و جسم». d:7 «عدد جسم اول» → «مقدار جسم اول».

**M6** «پله» has four meanings: time step of a ramp (b:23), unit of the converter (b:19, d:3, z:158, figure `owner`), rung of the ladder (g), «گام» beside it for the tick. Corrected: «پله» only for the ramp; converter «واحد عدد» as in 41 a:49 («هر واحد عدد ۰٫۴۶ میلی‌آمپر است»؛ «نانوتسلا به ازای هر واحد عدد»); ladder «**مرحله**» («هر مرحله نردبان …»).

**M7** «گام» without its noun, in a chapter with ticks, raster, k: c:3, c:33 («لبه گام‌ها»), g ladder table («گام‌ها»), z:95, f:18 («نیم گام از صفر»). Corrected: «گام ساعت» / «گام زمانی» / «نیم گام فضای $k$». In c:33 the settled word «لبه» is the instant of a clock (39): write «آغاز گام زمانی» and «وسط گام زمانی»; heading c:31 → «آغاز یا وسط گام زمانی؟»; key idea: «بپرسید عدد برای آغاز گام زمانی است یا برای وسط آن».

**M8** d:18. Now: «زمان مرده صفر». Glossary (35): from the end of the pulse to the first good sample. In the listing `rf_dead_time` is the wait BEFORE the pulse and `rf_ringdown_time` the one after it. Corrected: «و فاصله لازم پیش و پس از پالس ([rf_dead_time]{.ltr} و [rf_ringdown_time]{.ltr}) صفر».

**M9** m:13. Now: «بلوک‌های پنج برش فقط در دو ستون با هم فرق دارند: بسامد و فاز پالس‌ها.» In 19 a line of a block contains only event numbers; these columns are in the lines of the pulses. Corrected: «در پرونده، پنج برش فقط در دو ستون خط‌های پالس با هم فرق دارند: اختلاف بسامد و فاز.»

**M10** «رویداد». In 19 an entry of the FILE (pulse, gradient, data), in 38 to 41 a row of the TABLE. Here g:30, h:115, z:9 use the first, «جدول رویداد» the second, unsaid. Add at b:3: «هر پالس، گرادیان یا نمونه‌برداری پرونده یک **رویداد** است (@sec-ch19). مفسّر از یک رویداد چندین **ردیف** جدول می‌سازد.»

**M11** g:7. Now: «تا پله‌ای خطا دارد، نباید به پله بعد رفت.» Read backwards: a rung without error permits the next, also the amplifier. Corrected: «تا مرحله‌ای خطا دارد نباید به مرحله بعد رفت. خطا ندیدن هم به تنهایی مجوز نیست: از مرحله چهارم به بعد، قطع بهره، حدهای سیمی و زنجیره توقف باید از پیش جدا آزموده شده باشند و فرد مسئول اجازه دهد.»

**M12** m:20, m:21. Heading «پرونده توالی به تقویت‌کننده فرمان می‌دهد» describes, does not forbid. «نباید نخوانده و وارسی‌نشده اجرا کرد» permits a file that was read and checked. Corrected heading: «پرونده‌های این فصل نباید برای تصویربرداری از انسان به کار روند»; text: «پرونده توالی به تقویت‌کننده فرمان می‌دهد. پرونده‌ای را که دیگران ساخته‌اند نباید بدون وارسی روی هیچ دستگاهی اجرا کرد؛ وارسی هم بی‌خطر بودن آن را نشان نمی‌دهد.» The first sentence of the box («حتی اگر همه آزمون‌ها …»), h:119 and z:202 are good.

**M13** g:81 (key idea). «این مقایسه درباره آنچه پس از کنسول است چیزی نمی‌گوید» omits the second blind spot shown just above it. Add: «و خطای عددی را که هر دو برنامه از یک جا گرفته‌اند نشان نمی‌دهد. خطا ندیدن به معنای درست یا بی‌خطر بودن پرونده نیست.»

**M14** h:110. Now: «هر سه عدد … در حد گروه‌اند» = AT the limit (41, U11). Corrected: «هر سه عدد @tbl-ch42-record در هر پنج برش کمتر از حدهای گروه است.» In the table the first number is a ratio near 1: «اختلاف نسبت اندازه با ۱».

**M15** h:77. Now: «روشنایی میانگین تصویر ۰٫۵۳ مقدار سالم است». Of which slice? The program gives 0.52, 0.53, 0.49 for 5, 10, 20 mm. Corrected: «در شبیه‌سازی برش در ۱۰ میلی‌متری مرکز، … روشنایی میانگین درون تصویر جسم ۰٫۵۳ مقدار سالم است و روشنایی بیرون جسم سه برابر می‌شود.»

**M16** h:114, n:15, z:75, h:66. Now: «$f\,t_c$ عدد کامل نباشد»، «همه عددها کامل‌اند»، «تعداد کاملی دور». «عدد کامل» is a perfect number; settled (40): «عدد صحیح». Corrected: «عدد صحیح نباشد»؛ «همه عددها صحیح‌اند»؛ «همیشه خطایی به اندازه چند دور کامل دارد». Add to h:114, or the test hides itself: «و باقی‌مانده آن از حد خطا بیشتر باشد».

**M17** e:14. Now: «پالس با بسامد خودش می‌چرخد»؛ «پالس … به اندازه $f\tau$ دور جلو می‌افتد». A pulse does not rotate; «جلو می‌افتد» sounds like time. Corrected: «فاز $B_1$ با بسامد پالس پیش می‌رود و فاز مغناطش با بسامدی که گرادیان می‌سازد. اگر گرادیان به اندازه $\tau$ دیر برسد، فاز $B_1$ نسبت به مغناطش مرکز برش به اندازه $f\tau$ دور تغییر می‌کند.» e:20: «فاز دو پالس به دو اندازه تغییر می‌کند».

## UNCLEAR

**U1** Headings that do not name the subject. b:5 «عدد» → «از هرتز بر متر تا عدد صحیح»; b:37 «لحظه» → «از لحظه در پرونده تا گام ساعت»; c:1 «یک‌پنجم گام کجا می‌رود؟» → «گرد کردن لحظه‌ها به گام ساعت»; d:1 → «کالیبراسیون و حدهای دستگاه»; e:44 «اندازه گرفتن با سطح» → «اندازه‌گیری تأخیر از سطح میان دو منحنی»; f:1 «… مال کدام لحظه است؟» → «هر نمونه به کدام لحظه تعلق دارد؟»; f:20 «کنسول ۲۰ میکروثانیه نمی‌شناسد» → «فیلترها و تأخیر دریافت»; h:1 «دو قاعده درست، یک خطا» → «فاز پالس از کجا شمرده می‌شود؟»
**U2** i:1, j:1. Settled form: «درس تکمیلی: » in front. → «درس تکمیلی: خواندن پرونده و رد کردن پرونده ناشناخته»; «درس تکمیلی: نسخه‌های قالب و مفسّرهای منتشرشده تا دسامبر ۲۰۲۶».
**U3** «ثبت» = the recording of the outputs (g), "write down" (d:9, h:112, h:117) and in 19 the event «ثبت داده». → «ثبت خروجی» in full for the first; «بنویسید» / «نگه دارید» for the second; the event of the file is «نمونه‌برداری (در @sec-ch19: ثبت داده)» at first use. Column `matrix` «ثبت در برابر خواسته» → «مقایسه خروجی با خواسته».
**U4** «نویسنده» = Maryam, the author of marga (c:29), authors of a paper (j). → «نویسنده توالی» always; table `limits`: «وارسی [PyPulseq]{.ltr} می‌سنجد؟»; heading d:11 → «وارسی زمان‌بندی چه چیزی را می‌سنجد؟»
**U5** b:13 and b:53: $I$ is the current and, one page later, the first number of the pair $I$, $Q$. → subscript the current ($I_{\text{coil}}$, or $i$), or one sentence: «این $I$ جریان سیم‌پیچ نیست.»
**U6** b:39 «مدت چهار بلوک پیشین در پرونده ۲۵۶، ۲۰۸، ۳۲۸ و ۲۴۱ است و یکای آن ۱۰ میکروثانیه» → «… و یکای این عددها ۱۰ میکروثانیه است». b:41 «جدول از این فرمان می‌شمارد» → «صفر جدول، لحظه همین فرمان است».
**U7** b:59 «آن وقت زاویه در جهت وارونه پیش می‌رود» has no condition → «اگر علامت فراموش شود، فاز در جهت وارونه پیش می‌رود و برش قرینه در طرف دیگر مرکز برانگیخته می‌شود.»
**U8** c:27 «کش بیایند» (twice) → «با یک نسبت طولانی‌تر شوند» / «با دو نسبت متفاوت». c:53 «ساعت حل شد» → «مسئله گرد کردن حل شد».
**U9** e:38 «اکوها کوچک‌تر، بیشتر در برش دورتر» (more, or stronger?) → «اکوها کوچک‌تر؛ کاهش در برش دورتر بزرگ‌تر است». Rows 2 and 3 «همان» → repeat the sign.
**U10** e:54 caption «جریانی که پشت مسیر … ثبت می‌شود» ("behind") → «جریانی که پس از گذر از مسیر … ثبت می‌شود». «سطح رنگی» is a thin strip: it is seen only with the arrow; keep the arrow.
**U11** e:61, second bullet: the input can be destroyed. Add: «دامنه این پالس باید کمتر از بیشینه ورودی برد باشد (@sec-ch40).»
**U12** f:3, f:49, f:54 «روی اکو» (an echo is an instant) → «در لحظه اکو». f:43 «میانگین این دو» → «میانگین دو عدد ۹۳۵ و ۹۴۵» (now it can be 1006 and 1016).
**U13** g:65 «نوسان‌ساز اختلاف بسامد آزاد است» → «اختلاف بسامد با نوسان‌ساز آزاد ساخته شده است» (term of 38). g:71 «مسیر گرادیان ۳۳ است، نه ۲۰» → «تأخیر مسیر گرادیان ۳۳ میکروثانیه است، نه ۲۰». g:58 «کدام خطا را می‌بیند» → «نشان می‌دهد»; `map` «هشت عیب» → «هشت خطا». g:75 «اکو بیش از نود درصد مقدار سالم را دارد» → «اندازه اکوی دوم بیش از ۹۰ درصد مقدار سالم است».
**U14** n:41 and z:34, z:95: «در ساعت نمی‌گنجد» ("not within the hour") → «مضرب گام ساعت نیست». z:16 «کوتاه‌ترین تکرار» → «کوتاه‌ترین $T_R$». z:105 «گرمای مجاز آهنربا مصرف می‌شود» → «توان میانگین ۷۲ درصد حدی است که گروه برای سیم‌پیچ گذاشته است» (the limit is the coil's, 3.6 W, Ch 31); same in z:42 and d:36 («آهنربای رومیزی میانگین گرمای سیم‌پیچ را محدود می‌کند» → «توان میانگین سیم‌پیچ محدود است، چون گرمای آن به آهنربا می‌رسد»).
**U15** i:30 «باید متوجه شود» → «باید آن را تشخیص دهد». i:42 «امضا: عددی که از همه نویسه‌های پیش از آن حساب می‌شود» is the «چکیده عددی» of 43: add «(در @sec-ch43 آن را چکیده عددی می‌نامیم)». j:20, j:32 present tense for repositories, «هنوز نادیده گرفته می‌شود» → past with the date, as in the table. j:34 «هادی از کنسول برد ۱۴ بیتی استفاده می‌کند» → «طرح کنسول هادی با برد ۱۴ بیتی است» (nothing is built).

## WISH

**S1** m:14, m:15: the caption says that the images are simulated, the clues do not. «با همان برنامه و همان کنسول **شبیه‌سازی‌شده**»؛ «در شبیه‌سازی آزمون طولانی خروجی به ورودی».
**S2** The question asks «روی میز»; z:3 to z:9 should answer the three parts in the order asked and with the same words: «عوض شد»، «سالم ماند»، «پیدا کرد». It does, except W1 and W4.
**S3** z:63, answer b.3: with the printed values 42.576 and 42.577 a reader gets 0.0023 per cent, not «۰٫۰۰۳». → «حدود ۰٫۰۰۲ درصد» (for the expert).

## Answers to the special questions

1. **One meaning each.** Good: توالی، بلوک، کنسول، خواسته، خروجی، برش (thickness and position are kept apart everywhere). To repair: پرونده (also "file" of a repository, j:34: «پرونده‌ای با نام مفسّر» → «برنامه‌ای برای تفسیر [Pulseq]{.ltr}»)، مفسّر (M2; 19 b:49 writes «برنامه مفسری» without tashdid, 38, 40 and 41 do not have the word)، رویداد (M10)، خواننده دوم (M1)، ثبت (U3)، فاز (W1)، تأخیر (W2)، گام زمانی (M7). «مرکز پالس» is an instant, but $t_c$ is a duration: «فاصله آغاز تا مرکز پالس، $t_c$». «آغاز پالس» = start of its SHAPE, after the delay in the block: say so once at h:15; it is well separated from «پالس شروع» (trigger).
2. **Glossary**, see below.
3. **Permission or promise.** M11 to M14, W3. Clear as they stand: d:57, h:119, z:202, caption of `limits`.
4. **Answer and question.** Same words except the central one (W1) and «روی میز» (W4). Simulated: said in captions, m:39, z:196; missing in the clues (S1) and the answer (W4).
5. **Listings.** Eight, all left to right, nowhere mirrored; each has a sentence before it. Without a sentence AFTER it that explains: b:63, c:22 (`by_instants`, `by_waits`), h:25, i:23. One or two lines suffice, for example h:25: «`rf.center` فاصله آغاز تا مرکز پالس است؛ خط آخر همان @eq-ch42-author است.» In the programs the phase is called `angle`; after W1 say at h:97 «در برنامه، `angle` فاز پالس است». The names `origin="start"` and "center" are explained.
6. **Title and headings**: top, U1, U2.
7. **Print**: below.

## Glossary

Now: «اجراکننده بلوک‌های توالی Pulseq روی سخت‌افزار». Wrong: an interpreter does not perform blocks; it calculates commands, and Hadi's is finished before the scan starts. Better:

```csv
sequence interpreter,مفسّر توالی,,برنامه‌ای که پرونده توالی را می‌خواند و خواسته‌های آن را با داده‌های یک دستگاه معین و کالیبراسیون به فرمان‌های کنسول آن دستگاه تبدیل می‌کند، پیش از اسکن یا هنگام آن.,42
event delay,تأخیر رویداد,,فاصله آغاز بلوک تا آغاز یک رویداد آن، که در پرونده توالی نوشته شده است؛ با تأخیر مسیر دستگاه فرق دارد.,42
RF phase,فاز پالس,,زاویه میدان $B_1$ نسبت به موج مرجع؛ با زاویه چرخش فرق دارد.,42
```

It fits 38 (it takes no part in timing), 40 (one console, its own commands) and 41 («کامپایلر توالی» = the kind that writes the whole event table before the scan). Row **event table** still says «سطر به سطر» → «ردیف به ردیف». For **sequence interpreter** give 41's row a cross-reference.

## Print

(Page numbers are those of the image files. The pages were rendered again at 14:04, while I was reading; sheets of before and after look alike.)

- Signs, minus, ranges, brackets, code: no fault of direction. Captions with right/left agree with the pictures: `angle` (p29), `ladder` (p25), order of the columns in `scene` (p08).
- p12, @eq-ch42-number: the three fractions touch each other. Put `\\[6pt]` between the lines.
- p12, figure `chain`: the notes float above the gaps, $\bar\gamma$ alone is tiny; the values prepared for the arrows ($\div 42.577$ …) are not drawn (empty node). Draw them or delete them.
- p17, table `limits`: units on the first number only («حد 10»، «حد 20»، «حد 3.1»), and one cell with three numbers. Split into «قطار مریم» and «حد», with units in both.
- p26, headers `record`: «زاویه، پالس ۹۰» without its unit → «(درجه)».
- p23: the first number line «$20$» without unit, the arrow «$71$» too: «۲۰ میکروثانیه»، «۷۱ میکروثانیه». The blue line is not named in the caption: «فرمان، خط آبی».
- p41, table `data`: «$0.71$، $1.16$،» and «$1.22$ mT/m/A» break over two lines and leave a comma at the start of the reading: put the unit into the first column. «تأخیر گرادیان و پالس: $20$ و $7$» is right in order.
- p13 and p42: listings stand on the page after the sentence that ends with a colon. p30/p31: the heading of the first supplementary lesson has four lines below it at the foot of the page. p24 is one third empty before the ladder.
- h:87, h:88 «تغییر‌یافته» contains a needless half-space → «تغییریافته».

## New recurring faults for all writers

1. «زاویه پالس» is the flip angle; the direction of $B_1$ is «فاز پالس». A chapter with both never writes «زاویه» alone.
2. A key idea "X is not in the file" is tested against the columns printed above it.
3. "Independent" for a second program: name what both share in the same sentence, also in the answer and the summary.
4. An integer number of turns: «عدد صحیح», «چند دور کامل», never «عدد کامل».
5. "Each assumed the other's rule" says the opposite of "each assumed that the other uses his rule".
6. A rule that an earlier chapter already printed is recalled, not discovered again.
7. "Shown on the bench" for a simulated bench is false, also in the happy end.
8. A quantity in mT/m is a gradient, never «میدان».

## For `picture-words.yml`

«زاویه پالس(?!‌?ها[یِ]? با)» → فاز پالس / زاویه چرخش (judge one by one); «کش بیا» → طولانی‌تر شود؛ «عدد کامل|عددها کامل» → عدد صحیح؛ «در ساعت (?:ن)?می‌گنجد» → مضرب گام ساعت است؛ «روی اکو» → در لحظه اکو؛ «پله مبدل» → واحد عدد. Run each on the whole book first.

## Not checked

The sources (no web), so also what the specification, marga and Nexus really say. The numbers, except where a sentence was compared with `companion/ch42/expected/` (M15, `matrix`, `ladder`) or could be recalculated in the head (S3, exercise 8). The programs were not run. The reason of the sign in M4 and the effect of temperature in W10 rest on `story.md` and 38. Chapters 14 and 39 were only searched for terms, 19 b, 38 f, 38 i, 40 g, 41 a, 41 c and 41 f were read. The web edition.
