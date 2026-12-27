# Chapter 39, language review

Counts: WRONG 8, MISLEADING 24, UNCLEAR 18, WISH 3 (53 rows). Read: every sentence, the 10 `.tex` files, print p08 to p42, the printed Verilog.
Place = letter of the file in `chapters/39/` and line (`e:43` = `_39-e-tests.qmd`, line 43; `m` = main file; `z` = closing; `n` = examples).
The corrected texts use the words settled in the table below.

**Title.** «سفت‌افزار FPGA: مداری که جدول رویداد را اجرا می‌کند» is good and true: keep it. It names the subject, continues the title of 38, and drops «قطعی» and the slash. `outline/chapters.yml` still has the old title.

**The three biggest items.** (1) «گام» is at once the instant and the interval, and «فاصله» is a third name (M1). (2) The term «شبه‌پایداری» is introduced once and never used again; the answer, the summary and the figures speak of «تردید», «مردد», «خبر» (M2). (3) Two sentences contradict the chapter itself: the printed ticks (W1) and "the lines have no order" (W3).

## WRONG

**W1** d:55. Now: «هر تغییر خروجی درست در گامی رخ داد که @eq-ch39-instant می‌گوید، از وصل بهره در ۴۰۷۸۸ تا پایان در ۱٬۱۳۲٬۴۷۶». Problem: by the equation the gain is on at $2+0+40788=40790$; six lines above, the pulse stands correctly at 43290. The program prints the instants of the TABLE (`firmware.py:256` subtracts the 2). Corrected: «هر تغییر خروجی درست در گامی رخ داد که @eq-ch39-instant می‌گوید، یعنی دو گام پس از لحظه نوشته‌شده در جدول: وصل بهره در گام ۴۰٬۷۹۰ و پایان در گام ۱٬۱۳۲٬۴۷۸.»

**W2** e:43 heading. Now: «امن یعنی ناگهانی نیست». Problem: "X means Y is not"; and false: pulse and gain ARE cut at once, only the gradient goes slowly. Corrected: «حالت امن: قطع فوری پالس، کاهش تدریجی گرادیان».

**W3** a:24, a:48 against d:39. Now: «درست برعکس: سطرها ترتیب ندارند»; then d:39 «نوشته `if (stop || ...)` بالاتر از همه است؛ پس در هیچ ترکیبی، ردیف جدول بر توقف پیشی نمی‌گیرد», an argument from the order of the lines. Problem: true for two `<=` to two different registers, not in general; and in d the reason is the `else`, not the position. Corrected a:24: «این گمان درست نیست: در این مدار ترتیب دو خط اثری ندارد، چون هر کدام ثبّات دیگری را می‌نویسد و هر دو مقدار پیش از لبه ساعت را می‌خوانند.» d:39: «شرط توقف پیش از همه بررسی می‌شود و نوشتن ردیف در بخش `else` آن است. پس اگر توقف و رویداد در یک گام بیایند، این مدار توقف را اجرا می‌کند.»

**W4** j:38. Now: «تا پایان ۲۰۲۶ باز و در دسترس است». Read "available until the end of 2026". Corrected: «متن سفت‌افزار کنسول [MaRCoS]{.ltr}، با نام [marga]{.ltr}، منتشر شده است و در دسامبر ۲۰۲۶ در دسترس بود [@marga2026].»

**W5** i:73. Now: «چون $t$ در توان است»؛ i:68, i:73 «ده بار کمتر». Problem: the exponent is «نما» (decisions); «ده بار» counts events. Corrected: «چون $t$ در نماست، با هر ۱۰۸ پیکوثانیه افزایش $t$، نرخ خطا یک‌دهم می‌شود.» i:68: «نرخ خطا یک‌دهم می‌شود، یک‌صدم، یا بسیار کوچک‌تر؟»

**W6** m:9 caption and label «همیشه» of figure `scene`. Now: «بالا: پالس در همه شروع‌ها». Problem: the lower curve proves the opposite. Corrected label «شروع سالم»؛ caption: «بالا: پالس در شروع سالم. پایین: پالسی که به طور میانگین هر ۹ ساعت یک بار دیده می‌شود. از میانه شکل و پیش از رسیدن گرادیان برش به مقدار نهایی آغاز شده است.» Lower label «میانگین: هر ۹ ساعت یک بار».

**W7** e:27 heading. Now: «ردیف آخر جدول: یک گام». Problem: read as the last row of the event table; the subject is the sixth fault. Corrected: «عیب ششم: ردیفی که در یک گام هم نوشته و هم خوانده می‌شود». e:29: «عیب ششم از همه پنهان‌تر است.»

**W8** g:3. Now: «در دو امدادی، چوب باید پیش از سوت …». Problem: «دو» is read as the number two; and a relay has no whistles. Corrected: «بازی‌ای را تصور کنید: دوندگان در یک صف ایستاده‌اند و با هر سوت، هر کدام چوبی را به نفر بعد می‌رساند. چوب باید پیش از سوت بعد رسیده باشد. فاصله سوت‌ها را کندترین دونده تعیین می‌کند، نه میانگین دونده‌ها.»

## MISLEADING

**M1** b, c, d, i, z, figure `wave`. «گام» means the instant («در لحظه گام ساعت»، «پیش از گام»، «میان دو گام») and the interval («هر گام دو نیمه دارد»، «در یک گام چقدر کار جا می‌شود»); glossary (Ch 38): one PERIOD of the clock. The interval is also «فاصله», which in the same pages is a length, a wait and the time between faults. The column says «فاصله شماره», the figure «شماره گام». d:49 then calls «گام» what d:43 calls «فاصله». Rule: **«لبه ساعت»** = the instant; **«گام»** = the interval from one edge to the next; «فاصله» no longer for it. Main places:
- a:28 «خروجی فقط در لبه ساعت عوض می‌شود.» a:34 «هر گام با یک لبه ساعت آغاز می‌شود. در آن لبه همه ثبّات‌ها با هم مقدار تازه می‌گیرند. سپس سیم‌ها از روی این مقدارها به مقدار نهایی خود می‌رسند، تا لبه بعد.» a:48 «در هر لبه ساعت، همه ثبّات‌ها با هم مقدار تازه می‌گیرند، و این مقدار از حالت پیش از لبه به دست آمده است.»
- b:67 «در هر لبه ساعت»؛ b:70 «چراغ نتیجه‌ای را می‌گیرد که مقایسه پیش از لبه داشت»؛ b:72 «هر ردیف جدول، حالت مدار را در یک گام، میان دو لبه ساعت، نشان می‌دهد»؛ columns and guess «گام».
- b:123 «سیم در همان گام پاسخ می‌دهد و ثبّات در گام بعد.»
- c:20 «گام»؛ d:43 «پالس شروع در گام صفر می‌آید. در گام ۱ ردیف اول خوانده شده و شمارنده انتظار صفر است. اگر انتظار آن صفر باشد، خروجی در گام ۲ عوض می‌شود.»؛ d:49 «$N_k$ شماره گامی است که خروجی ردیف $k$ در آن دیده می‌شود».
- i:5 «لبه‌ای که درست در لبه ساعت می‌رسد» → heading «ورودی‌ای که هم‌زمان با لبه ساعت عوض می‌شود»؛ z:5, i:103 «درست هنگام لبه ساعت»؛ z:114 to z:119 «گام» for «فاصله».

**M2** i:30 to z:164 (about 20 times), headings i:1 and z:95, key idea i:109, z:5, exercise 7. After the definition (i:9) the chapter uses «مردد»، «تردید»، «تصمیم» as terms. A register does not hesitate or decide. Standard 4, rules 1 and 2. Corrected heading i:1: «شبه‌پایداری: ثبّاتی که دیر به صفر یا یک می‌رسد»؛ i:40: «بیشتر شبه‌پایداری‌ها کوتاه‌اند و زیان ندارند. زیان وقتی پیش می‌آید که شبه‌پایداری از حاشیه مسیر، ۰٫۱ نانوثانیه، بیشتر طول بکشد.»؛ z:95: «چرا احتمال شبه‌پایدار ماندن نمایی کم می‌شود؟»؛ key idea i:109: «ورودی‌ای که با ساعت ما همگام نیست، گاهی ثبّات را شبه‌پایدار می‌کند. آن را فقط به یک ثبّات بدهید و خروجی آن را فقط به ثبّات دوم. فرصت نزدیک یک گام کامل، احتمال خطا را نمایی کم می‌کند، ولی صفر نمی‌کند. عدد چندبیتی به کد گری یا یک بیت «آماده است» نیاز دارد.» «فرصت تصمیم» (text, table, axis, exercise) → **«فرصت نشست»**, defined at i:40: «مدتی را که ثبّات برای رسیدن به صفر یا یک دارد **فرصت نشست** می‌نامیم.»

**M3** i:18, i:20, i:22, i:24, z:5, b:90, e:29. «خبر» ("news") as a technical word: «وقتی خبر دیر برسد»، «خبر دیررسیده به مقصد نزدیک رسیده». Corrected heading i:18: «وقتی `s1` دیر یک می‌شود» or, without code, «وقتی خروجی ثبّات دیر یک می‌شود». Caption i:22: «راست: ثبّات ورودی دیر یک شده است؛ مقدار تازه به مقصد نزدیک رسیده و به مقصد دور هنوز نرسیده است. چپ: ثبّات دوم وقتی مقدار را می‌گیرد که ثبّات اول تقریباً همیشه به صفر یا یک رسیده است.» z:5: «**پالس بیرونی گاهی درست هنگام لبه ساعت می‌رسد و ثبّات ورودی شبه‌پایدار می‌شود.** «اجرا» روشن می‌شود، ولی بخشی از بیت‌های نشانی صفر نمی‌شوند؛ مدار از ردیفی در میانه پالس آغاز می‌کند. شبیه‌سازی شبه‌پایداری را در بر ندارد. گزارش زمان‌بندی فرض می‌کند مقدار ثبّات در لبه ساعت آماده است.»

**M4** z:7. Now: «خطای ۹ ساعت یک بار، در این مدل، عملاً از میان می‌رود». Problem: a promise, and against i:89 «همگام‌ساز احتمال را از میان نمی‌برد». Corrected: «**راه اصلاح:** ثبّات دومی پیش از هر استفاده. فرصت نشست از ۰٫۱ به حدود ۶ نانوثانیه می‌رسد. در این مدل، فاصله میانگین دو خطا از ۹ ساعت به بیش از $10^{25}$ سال می‌رسد؛ احتمال خطا صفر نمی‌شود.»

**M5** m:17 (warning box). Now: «همه آزمون‌ها بدون تقویت‌کننده‌اند.» Problem: describes, does not forbid; yet z:160 needs it as a rule. Corrected: «هیچ مدار این فصل نباید به دستگاه بیمارستان یا به تقویت‌کننده وصل شود یا برای تصویربرداری از انسان به کار رود.» Heading and the rest are good.

**M6** d:55, e:7, i:30, i:58, z:155. Now: «همین جدول را با مدار … بازی کردیم»، «نُه جدول را با هر نسخه بازی کردیم». "We toyed with it", and a reader takes it for the board. Corrected: «همین جدول را با مدار چاپ‌شده شبیه‌سازی کردیم»؛ e:7 «سپس هر نسخه را با نُه جدول شبیه‌سازی کردیم»؛ i:30 «همین حالت را شبیه‌سازی کردیم: دو بیت نشانی را عمداً صفر نکردیم. بهره …»؛ z:155 «می‌خواند و گام به گام اجرا می‌کند».

**M7** d:57 against m:3. Now: «پس این مدار روی هیچ تراشه‌ای اجرا نشده است», while Hadi has run his sequencer on the board for two days. Corrected: «ماجرای هادی داستان است؛ مدار چاپ‌شده در این کتاب روی هیچ تراشه‌ای اجرا نشده است.» And z:166 «مدار هادی حالا روی کاغذ و در آزمون سالم است» (a certificate) → «مدار چاپ‌شده همه آزمون‌های شبیه‌سازی این فصل را گذرانده است، ولی هنوز روی تراشه آزموده نشده است.»

**M8** c:34, d:73 against e:17, e:25. c says that the old-address fault stays hidden with an ordinary table; e says that the ordinary table finds exactly this fault and no other. Both are true («==» in c, «>=» in e), but the reader sees a contradiction. Add at e:25: «این همان عیب طرح اول @sec-ch39-c-memory است. آنجا با مقایسه «برابر» در جدول معمولی پنهان می‌ماند؛ اینجا با مقایسه «رسیده یا گذشته»، انتظار کوتاه‌تر ردیف پیش بلافاصله رویدادی زودهنگام می‌سازد.»

**M9** f:63 (key idea), z:16. Now: «خطای ثابت در همه سطرها فاز مشترک می‌سازد و جبران‌پذیر است»؛ «ثابت بی‌زیان، متغیر مخرب». Problem: f:53 has just shown a constant error that makes the slice thinner and moves the echo. Corrected: «خطایی که در همه سطرها یکسان است شبح نمی‌سازد، ولی ممکن است ضخامت برش یا لحظه اکو را عوض کند. خطایی که از سطر به سطر تغییر می‌کند، تصویر را خراب می‌کند. …» z:16: «یکسان در همه سطرها: بدون شبح؛ متغیر: شبح و تاری».

**M10** b:72, f:23, f:25, i:89, i:91, a:15, a:24, a:54, b:99, e:7. «سطر» is settled for the image; here it is also a row of a printed table and a line of code, once in one paragraph with «سطرهای فضای $k$». Table: «ردیف»؛ code: «خط». a:24 «خط به خط». f:25: «یک گام خطای شروع فقط در سه ردیف آخر جدول اثر دارد». i:89: «ولی نتیجه ردیف آخر با هر سه مقدار یکی است: خطا بسیار نادر می‌شود. نتیجه ردیف اول هم با هر سه مقدار یکی است: خطا در چند ساعت تا چند ده ساعت رخ می‌دهد.»

**M11** «پالس» has three owners: RF pulse, pulse on the outer wire, start pulse (m:7 «در آغاز هر حرکت یک پالس می‌دهد … یک پالس رادیویی … پالس بعدی»; h:36, h:42). Rule: «پالس RF»؛ «پالس بیرونی» (on the wire); «پالس شروع» (one tick, after the circuit). m:7: «در آغاز هر حرکت یک پالس الکتریکی می‌فرستد … یک پالس RF از میانه شکلش آغاز می‌شود … پالس RF بعدی دوباره درست است.» h:36: «نبود پالس بیرونی هیچ شروعی نمی‌سازد.» j:43 «پالس بیرونی».

**M12** d:3. Now: «فقط می‌داند کی باید ۹۶ سیم را عوض کند.» Read "when to replace 96 wires" (same fault as 38, M18); «کی» is also "who". Corrected: «نمی‌داند. فقط می‌داند در چه لحظه‌ای مقدار ۹۶ سیم خروجی باید تغییر کند.» Also b:133 «حافظه چه زمانی پاسخ می‌دهد؟»؛ z:11 «نتیجه چه زمانی دیده می‌شود؟».

**M13** d:18, d:51, j:40. Now: «دو رویداد یک‌لحظه‌ای» (coined; reads "momentary"). Settled: «هم‌زمان» = at the same instant. Corrected: «دو رویداد هم‌زمان».

**M14** i:71 caption. Now: «چند دهم نانوثانیه فرصت، ساعت را به سال تبدیل می‌کند». Problem: «ساعت» in this chapter is the clock. Corrected: «فاصله میانگین دو خطا، برای یک شروع در ثانیه. محور عمودی لگاریتمی است و هر ثابت زمانی یک خط راست می‌دهد. با $\tau=47$ پیکوثانیه، افزایش فرصت نشست از ۰٫۱ به ۰٫۵ نانوثانیه این فاصله را از ۹ ساعت به ۵ سال می‌رساند.»

**M15** h:3, z:46, z:88. «تصویر پخش می‌شود»، «تصویری کاملاً پخش می‌دهد»، «بیش از یک دور پخش می‌شود», beside j:40 «میان ۲۴ بافر پخش می‌کند». Corrected: «تصویر تار می‌شود»؛ «تصویری کاملاً مخدوش»؛ «گستره آن بیش از یک دور است»؛ j:40 «توزیع می‌کند».

**M16** f:34. Now: «یک گام در میان، فاز سطرهای زوج و فرد را …». Read "every second tick". Corrected: «ولی اگر سطرها یک در میان یک گام دیر شوند، فاز سطرهای زوج و فرد ۱۰۰ درجه با هم اختلاف پیدا می‌کند و شبحی به فاصله نصف میدان دید پدید می‌آید».

**M17** f:43, j:54. Now: «نوسان‌ساز را رها کنید تا بی‌وقفه بچرخد»؛ «بی‌وقفه بچرخانید». An oscillator does not turn; «رها کنید» = abandon. Corrected: «پس نوسان‌ساز باید بی‌وقفه کار کند و هیچ رویدادی نباید فاز آن را صفر کند.»

**M18** a:34, d:20, g:38, i:20, z:111. «برمی‌دارند» for "take" means "remove" («ثبّات خروجی ردیف آماده را برمی‌دارد»). Corrected: «می‌گیرد».

**M19** a:40. Now: «زمان‌بندی کار بخش برنامه‌پذیر است». Read "the scheduling of the work of …". Corrected: «نرم‌افزار روی آن جدول را آماده می‌کند، ولی زمان‌بندی بر عهده بخش برنامه‌پذیر است.»

**M20** a:32. Now: «**حافظه** آرایه‌ای از ثبّات‌هاست». False for the block memory of c:7, and the `reg` in the listing invites this error. Corrected: «**حافظه** آرایه‌ای از خانه‌های هم‌اندازه است. در مدارهای ما، در هر گام فقط یک خانه آن خوانده می‌شود.»

**M21** c:13 on (19 times; captions, key idea, figure `sequencer`, summary). «سن» is a nickname used as a name: «سن به انتظار آن رسیده». Corrected: **«شمارنده انتظار»** (`age` in the code): «شمارنده‌ای می‌سازیم که گام‌های گذشته از رویداد پیش را می‌شمارد. آن را **شمارنده انتظار** می‌نامیم (`age`).»

**M22** c:20, c:30, c:43, figure `sequencer`. «ردیف در دست» and «ردیف آماده» are one thing (`q`), while `ready` is another; the column prints a WAIT, not a row. Corrected: «ردیف خوانده‌شده» in text and figure; column «انتظار خوانده‌شده»؛ caption: «دو طرح با همان جدول. «انتظار خوانده‌شده» عددی است که مدار با شمارنده انتظار مقایسه می‌کند. عدد پررنگ هنوز از ردیف قبلی است.»

**M23** f:20, f:21. «لبه خوانش» («۱۰ کیلوهرتز»): what is meant is the edge of the IMAGE (38, b:23); beside «لبه ساعت» it is read as the start of the readout. Corrected: «لبه تصویر، در راستای خوانش، رومیزی». f:19 «اختلاف بسامد برش در $20$ میلی‌متری مرکز، رومیزی».

**M24** d:39. Now: «مدار پس از روشن شدن هم با فرمان توقف به همین حالت برده می‌شود.» Reads as if it happened by itself; the listing has no value for power-up. Corrected: «این مدار پس از روشن شدن خودبه‌خود به حالت امن نمی‌رود: پیش از هر کار باید یک فرمان توقف به آن داد.»

## UNCLEAR

**U1** m:3 «برد ۱۴ بیتی کشوی آزمایشگاه» → «برد ۱۴ بیتی آزمایشگاه».
**U2** c:34, f:47, b:111. «کد قدیمی هادی» has three different faults in three lessons and is never introduced. → at b:111: «نخستین توالی‌ساز هادی، که در @sec-ch38-h-stop دیدیم، …»; afterwards always «نخستین توالی‌ساز هادی» (and «مدار شروع هادی» for the input circuit).
**U3** a:1 «همه با هم، در هر گام» names no subject → «ثبّات‌ها: همه با هم در هر لبه ساعت». b:1 (reads "a counter that we count") → «شمارنده، گام به گام روی کاغذ». i:95 → «عدد چندبیتی از یک حوزه ساعت دیگر».
**U4** a:55, a:64 «دیرتر می‌شمارد؟» → «کندتر می‌شمارد؟».
**U5** b:119 «مقدار ازدست‌رفته دیگر مدار را نمی‌بندد» → «اگر شمارنده از مقدار بگذرد، مدار دیگر متوقف نمی‌ماند».
**U6** c:17 «کدام یک … آن را به دام می‌اندازد؟» → «این طرح در کدام انتظار اشتباه می‌کند؟» c:57 «کوتاه‌ترین انتظار سالم» → «کوتاه‌ترین انتظاری که درست اجرا می‌شود». j:42 «دام» → «مشکل».
**U7** c:49 (key idea, a riddle) → «حافظه محتوای نشانی‌ای را که پیش از لبه ساعت گرفته است، پس از آن لبه می‌دهد. نشانی **بعدی** را به آن بدهید تا نشانی، ردیف و شمارنده انتظار با هم تازه شوند. …»
**U8** d:51 «باید چنین جدولی را از ابتدا نپذیرد» → «باید چنین جدولی را رد کند». d:63 (key idea; reads "the sequencer of the memory") → «توالی‌ساز از یک حافظه، یک شمارنده، یک مقایسه و ثبّات خروجی ساخته شده است. …»
**U9** e:19 «جدول بی‌پایان» ("infinite") → «جدول بدون ردیف پایان». e:29 «زباله را اجرا می‌کند» → «محتوای قدیمی خانه را اجرا می‌کند». e:35 «بدون هیچ گام ساعتی» (also z:139) → «بدون شبیه‌سازی گام‌های ساعت».
**U10** e:68 «هر نُه آزمون سالم است … تصویر چه می‌بیند» → «مدار درست همه نُه آزمون را گذراند و پالس نادر هنوز توضیحی ندارد. … ببینیم یک گام خطا چه اثری بر تصویر دارد.»
**U11** f:25 «مرز گروه» → «خطای فازی که گروه در @sec-ch38 پذیرفت». f:47 to f:53: the sentence runs through the formula and «بلندتر» reads as height → «در پایان پالس، دیرکرد چنین است: [formula]. مدت پالس ۰٫۸ درصد بیشتر می‌شود و هر چه پس از آن است دیرتر می‌آید.»
**U12** g:9 «سنگین‌ترین»، g:27 «بدترین»، g:56 «کندترین مسیر» → «طولانی‌ترین مسیر» everywhere. g:11 «میان آن‌ها هفت سیم است» (between six stand five) → «با سیم پیش از نخستین و پس از آخرین جدول منطقی، هفت سیم در راه است.»
**U13** g:38 «مثبت یعنی می‌رسد.» → «حاشیه مثبت یعنی مقدار پیش از مهلت می‌رسد؛ `MET` در گزارش همین را می‌گوید.» g:46 «دقت زمان را دو برابر می‌کند» → «گام زمان را نصف می‌کند».
**U14** g:9 against g:50: the margin is 0.69 ns, then 0.1 ns, both of "the" sequencer. Add at g:50: «در مدار کامل هادی مسیر دیگری طولانی‌ترین است: مسیری که از ثبّات ورودی پالس شروع به نشانی حافظه می‌رود. حاشیه آن فقط ۰٫۱ نانوثانیه است.»
**U15** h:28 «ضربانی که جا افتاده است» ("has settled in") → «پس از ضربانی که پالس آن نیامده است، … سیگنال سطر بعد قوی‌تر است». h:30 «اپراتور» → «بهره‌بردار»؛ add «مدار نباید به جای پالس نیامده، پالس شروع بسازد: …».
**U16** h:9 «بالا می‌ماند»، «به **لبه** پاسخ دهد» and h:42 «لبه به جای سطح»: two meanings of edge (clock, input) and «سطح» unexplained → h:9 «پالس بیرونی میلی‌ثانیه‌ها در سطح یک می‌ماند … فقط به **لبه بالارونده پالس** پاسخ دهد»؛ h:42 «واکنش به لبه پالس، نه به سطح آن». `arm` and `open` in the listing need half a sentence.
**U17** i:40 «در هر ۴۷ پیکوثانیه به $1/e$ می‌رسید» → «… به $1/e$ مقدار پیش از آن می‌رسید». i:54 «این بیشترین نرخ خطای این مدل است» → «پس @eq-ch39-late حد بالای نرخ پالس نادرست در این مدل است». i:91 «همین خطا را زنده کند … به بخت چیدن سیم‌ها بسته باشد» → «دوباره پدید آورد … به چیدمان اتفاقی سیم‌ها وابسته باشد».
**U18** j:32 «تکان فاز برای خاموش کردن اکوهای ناخواسته» (glossary, Ch 16) → «تغییر فاز پالس برای واهم‌فازسازی مغناطش باقی‌مانده». j:13 «۱۲۸ کیبی‌بایت» beside «۳۰ کیلوبایت» → «۱۳۱ کیلوبایت».

## WISH

**S1** Map figure «مدار چگونه فکر می‌کند؟» → «مدار چگونه کار می‌کند؟»; caption m:31 «دسته‌ای از مظنون‌ها» → «دسته‌ای از علت‌های ممکن». «مظنون» in the running text may stay.
**S2** «درمان» (b, c, e, i, z) is medical in a book with patients: «راه اصلاح».
**S3** z:72 bullet «پاسخ.» in a list of answers → «شبه‌پایداری.»; j:46 (how the source was read) belongs to the data table.

## Terms

The chapter follows the table of volume 5: رویداد، جدول رویداد، گام ساعت (but M1)، پالس شروع، دیرکرد / تأخیر، مهلت، خالی شدن بافر، زمان‌سنج نگهبان، حالت امن، وصل / قطع بهره، عدد گام فاز are right; no «قطعی», «تریگر», «نهفتگی». Exceptions: M10 (سطر), M13 (هم‌زمان), h:30 (بهره‌بردار).

| English | Write | Remark |
|---|---|---|
| register, flip-flop | ثبّات | one word for both; if one bit matters «ثبّات یک‌بیتی»; not «فلیپ‌فلاپ» |
| clock edge | لبه ساعت | the instant; «لبه بالارونده پالس» for the input |
| tick | گام ساعت | the interval, never the instant |
| clock domain | حوزه ساعت | missing in the chapter; bold at i:97: «همه ثبّات‌هایی که با یک ساعت کار می‌کنند یک **حوزه ساعت** ([clock domain]{.ltr}) می‌سازند.» |
| metastability | شبه‌پایداری؛ «ثبّات شبه‌پایدار می‌شود» | never «تردید» |
| time to settle | فرصت نشست | «زمان نشست» (Ch 5) is the time NEEDED |
| setup time | زمان آماده‌سازی | keep |
| hold time | زمان نگه‌داشت | «نگه‌داری» is maintenance in the whole book |
| critical path | طولانی‌ترین مسیر | not سنگین‌ترین، کندترین، بدترین |
| synthesis, place and route | ساختن مدار؛ «ابزار ساخت مدار» | one name; now also «ابزار ساخت»، «ابزار»; the English once at a:38 |
| simulation | شبیه‌سازی؛ شبیه‌ساز | not «بازی کردن» |
| address | نشانی | used consistently |
| row | ردیف | also of printed tables |
| output | خروجی | used consistently |
| reset | صفر کردن (a counter); «بازگرداندن به حالت آغازین» (a circuit) | the chapter has no reset input: M24 |
| synchronizer | همگام‌ساز | used consistently |

## Glossary

Wrong or weak definitions: **firmware** «نرم‌افزار سطح‌پایین تعبیه‌شده در سخت‌افزار» contradicts a:38 → «برنامه یا پرونده پیکربندی که در خود سخت‌افزار نگه‌داشته می‌شود؛ در تراشه برنامه‌پذیر، اتصال‌های مدار را تعیین می‌کند.», `first_chapter` 39. **slack** → «آنچه از یک گام ساعت، پس از کم کردن تأخیر مسیر و زمان آماده‌سازی، باقی می‌ماند.» **metastability** «مدتی نامعلوم» → «حالتی که خروجی ثبّات پس از لبه ساعت، برای مدتی که از پیش معین نیست، میان صفر و یک می‌ماند، چون ورودی هنگام لبه عوض شده است.» **setup time** «پیش از گام ساعت» → «پیش از لبه ساعت». **synchronizer** → add «احتمال خطا را بسیار کم می‌کند، ولی صفر نمی‌کند.»

New rows:

```csv
clock edge,لبه ساعت,,لحظه‌ای که ثبّات‌ها مقدار تازه می‌گیرند؛ آغاز هر گام ساعت.,39
hold time,زمان نگه‌داشت,,مدتی پس از لبه ساعت که ورودی ثبّات باید بی‌تغییر بماند.,39
clock domain,حوزه ساعت,,همه ثبّات‌هایی که با یک ساعت کار می‌کنند.,39
formal verification,وارسی صوری,,اثبات اینکه یک گزاره در هیچ حالت مدار نقض نمی‌شود، یا یافتن نمونه‌ای از نقض آن.,39
```

`check_terms.py 39` reports «جدول منطقی» as never introduced: it stands at a:38; the English of the row has «(logic)».

## Print

(Page numbers are those of the image files.)

- Code and Persian: `<=` stands correctly everywhere, also at the end of a line (p11); lists of file names and signals run from right to left in the right order; signs, ranges (۱۲۷ تا ۹۶) and units are correct. No fault of direction found.
- p14, table of the two designs: the groups «طرح اول» and «طرح دوم» stand only over their first column; the reader cannot see that the next two belong to them. Give every column its group («طرح ۱: نشانی»، «طرح ۱: انتظار»، …) or make two tables.
- p15/p16: «تقسیم آن در مدار ما:» ends the page, the table is on the next, and a quarter of p15 is empty. p14/p15: the listing of seven lines is split. p21: the last fifth is empty before the table.
- p36: the cell «رومیزی، … در ۳ تسلا» breaks and leaves «تسلا» alone; $e^{-t/\tau}$ under the header «عدد این فصل» is no number: «$0.1\to6\ \mathrm{ns}$».
- p38, answer 8: a high inline fraction stretches the line; use a display.
- p12, p13: the figure comes after the sentence that gives the answer; good for the guess box, keep it so.
- The comments in the listings are English and the reader needs them; at a:28 one sentence is missing: «آنچه پس از `//` می‌آید توضیح است و مداری نمی‌سازد.»

## New recurring faults for all writers

1. A clock: «لبه» is the instant, «گام» the interval. One word for both makes every "one tick later" ambiguous.
2. After a term is defined, the human picture that introduced it (hesitates, decides, news) does not return in headings, key ideas, captions or the summary.
3. «بازی کردن» for "play a table" is no Persian: «شبیه‌سازی کردن»، «اجرا کردن». Say whether board or simulation.
4. The summary must not promise more than the lesson («عملاً از میان می‌رود» against «احتمال را از میان نمی‌برد»).
5. An instant read from a program is printed with its zero: table time or output time.
6. «کی» is "who" and "when": «چه زمانی». «دو» before a noun is two. «ساعت» beside a clock is not an hour: name the number.
7. «تا پایان ۲۰۲۶ در دسترس است» is a deadline: «در دسامبر ۲۰۲۶ در دسترس بود».

## For `picture-words.yml`

«ثبّات(?:ی که)? مردد|تردید ثبّات» → شبه‌پایدار؛ شبه‌پایداری؛ «فرصت تصمیم» → فرصت نشست؛ «خبر (?:دیررسیده|شروع)» → مقدار تازه خروجی ثبّات؛ «یک‌لحظه‌ای» → هم‌زمان؛ «ردیف در دست» → ردیف خوانده‌شده؛ «(?:با مدار|جدول را) بازی» → شبیه‌سازی کردن؛ «سنگین‌ترین مسیر» → طولانی‌ترین مسیر؛ «جدول بی‌پایان» → جدول بدون ردیف پایان؛ «تکان فاز» → واهم‌فازسازی با فاز پالس. Run each on the whole book first.

## Not checked

The sources (no web), so also what `marga` and the data sheet really say; the programs, except their saved output (`companion/ch39/expected/`), which I compared with W1 and M8; whether the circuit would behave as printed on a chip (M24 is read from the listing only); the web edition. Chapters 40 to 43 were not read for the new words.
