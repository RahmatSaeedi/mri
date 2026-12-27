# Chapter 38, language review

Counts: WRONG 10, MISLEADING 23, UNCLEAR 18, WISH 3 (54 rows). Read: every sentence, the 12 `.tex` files, print p08 to p42.
Place = letter of the file in `chapters/38/` and line (`h:27` = `_38-h-stop.qmd`, line 27; `m` = main file; `z` = closing; `n` = examples).
The corrected texts already use the terms settled in the table below.

**Title.** For `outline/chapters.yml` and the heading of `m`: «کنسول: از جدول رویداد تا اجرای به‌موقع پالس و گرادیان» (manner of 29, 36, 44). Second choice (manner of 27): «کنسول: زمان‌بندی، ساعت مشترک و رابط‌ها». Reasons: «هم‌زمانی» means "simultaneity" in 14 to 19; «معماری» adds nothing; no Latin, no slash.

## WRONG

**W1** Whole chapter (m:15 and m:5, c:47, e:27, f:43, h:61, i:3, i:11, i:17, i:55, i:59, z:3, z:163; also ۱۰, ۳۰, ۶۰). Now: «برش ۲۰ میلی‌متری». Problem: this is a slice 20 mm THICK. Chapters 14 to 18 write «برش ۵ میلی‌متری» at least 11 times, always for the thickness. The opening question itself therefore asks about another object. Corrected: in m:5 «… دو برش جدا از هم تصویر می‌شوند: یکی در مرکز آهنربا و یکی که مرکز آن ۲۰ میلی‌متر بالاتر است. این دومی را **برش دور از مرکز** می‌نامیم.» Question: «کدام بخش کنسول برش دور از مرکز را خراب می‌کند، و چه چیزی باید عوض شود تا همه برش‌ها مانند برش مرکز شوند؟» Elsewhere «برش دور از مرکز»؛ with another number «برشی در ۶۰ میلی‌متری مرکز»، in tables and captions «برش در $z=20\ \mathrm{mm}$».

**W2** h:23 heading, h:25 caption, h:51 key idea, z:17. Now: «سه لایه مستقل»؛ «هر کدام به تنهایی مسیر را با سیم قطع می‌کند»؛ «هر کدام بدون رایانه و شمارنده به حالت امن می‌رسند». Problem: the figure and h:33 show that the watchdog, the power monitor and the button all act THROUGH the one stop line. If the line fails, none of them works. They are not three independent layers, and the key idea reads as a promise. Corrected heading: «دو ناظر و یک خط توقف». Caption: «زنجیره توقف. فرمان عادی از راست به چپ می‌رود. زمان‌سنج نگهبان، پایش توان و دکمه مستقل از یکدیگر درخواست توقف می‌دهند، ولی هر سه از یک خط سیمی می‌گذرند؛ خرابی این خط هر سه را بی‌اثر می‌کند.» Key idea: «مداری که ممکن است خطا کند نباید تنها ناظر خود باشد. زمان‌سنج نگهبان و پایش توان باید بتوانند بدون کمک رایانه و شمارنده، از راه خط توقف سیمی، بهره را قطع کنند. هیچ‌کدام از این‌ها بی‌خطر بودن دستگاه را تضمین نمی‌کند.» Table z:17: «دو ناظر جدا از جدول و یک خط توقف سیمی».

**W3** i:47 and i:63 (key idea). Now: «زاویه $\delta$ را از مرکز هر پالس بشمارید»؛ «چرخش $\delta$». Problem: $\delta$ is a frequency (8515.5 Hz), not an angle. Corrected key idea: «فاز پالسی که بسامد آن به اندازه $\delta$ با بسامد گیرنده اختلاف دارد، به لحظه پالس بستگی دارد. برای همه برش‌ها موج مرجع را روی $f_0$ نگه دارید و زاویه $-2\pi\delta(t-t_p)$ را در جدول بسازید؛ $t_p$ لحظه مرکز همان پالس است.» i:47: «جدول این اختلاف بسامد را با چرخاندن جفت $I$ و $Q$ می‌سازد و زاویه را از **مرکز همان پالس** می‌شمارد.»

**W4** z:5. Now: «فاز در هر سطر ۰٫۷۵ دور جلو رفت». Problem: by @eq-ch38-phase the change is $-0.75$ turn; i:29 prints 0, +91, …, that is a quarter turn FORWARD. Corrected: «ولی فاز از هر سطر به سطر بعد به یک اندازه، $-0.75$ دور، تغییر کرد و تصویر جابه‌جا شد.»

**W5** b:17, b:29, b:58 (key idea), table b:31. Now: «میان آن‌ها اختلاف بسامد $f$ هست»؛ column «اختلاف بسامد». Problem: false for four of six rows. The start and the end of a gradient pulse have no frequencies; the clocks of transmitter and receiver do not DIFFER by 127732 kHz (i:17 says that they differ by $\delta$ or by zero). What is meant in all rows is the rate at which the phase changes when one of the two is shifted. Corrected: «فرض کنید دو رویداد باید فاصله زمانی ثابتی داشته باشند. $f$ را آهنگ تغییر فاز می‌نامیم: اگر یکی از آن دو یک ثانیه جابه‌جا می‌شد، فاز $f$ دور عوض می‌شد. پس با جابه‌جایی $\Delta t$، فاز به اندازه $2\pi f\,\Delta t$ عوض می‌شود.» Column: «آهنگ تغییر فاز (کیلوهرتز)». Key idea: «خطای زمانی مجاز هر رویداد با آهنگ تغییر فازی که آن خطا می‌سازد نسبت وارون دارد. یک دیرکرد معین ممکن است برای یک رویداد بی‌اثر باشد و برای رویداد دیگر تصویر را خراب کند.» (b:48, $f=0$, then needs «فاز پالس نسبت به گیرنده به لحظه پالس بستگی ندارد: $f=0$».)

**W6** m:3 and i:11. Now: «نوسان‌سازهای فرستنده و گیرنده … از یک ساعت ساخته می‌شوند»؛ «هر دو از یک بلور ساخته شده‌اند». Problem: oscillators are not made out of a clock or a crystal. Corrected: «نوسان‌سازهای فرستنده و گیرنده هم، چنان که @sec-ch36 می‌خواست، بسامد خود را از یک ساعت مشترک می‌گیرند و بی‌وقفه کار می‌کنند.»؛ «هر دو بسامد از یک بلور به دست می‌آیند، ولی …».

**W7** g:41 (key idea) and g:7, z:16. Now: «اجازه وصل شدن بهره باید با حضور یک سیگنال داده شود تا نبود آن به حالت امن برسد.» Problem: "so that its absence reaches the safe state": the absence reaches nothing; and g:26 itself says that a short circuit defeats it. Corrected: «قرارداد هر رابط کمیت، سطح، زمان و رفتار هنگام قطع کابل را می‌گوید. اجازه وصل شدن بهره باید جریان برقرار در یک حلقه باشد؛ آنگاه قطع کابل یا تغذیه، بهره را قطع می‌کند. اتصال کوتاه را این روش نشان نمی‌دهد.» z:16: «نبود جریان حلقه یعنی قطع بهره».

**W8** b:65, z:173. Now: «اسپین اکو»، «اسپین اکوی پیاپی». Problem: settled words are «اکوی اسپینی» and, for the train, «اکوی اسپینی توربو» (glossary, Ch 16); this is the only finished chapter with the other form. Corrected: «در اکوی اسپینی، پالس بازکانونی …»؛ «توالی‌های اکوپلنار، مسیرهای غیردکارتی و اکوی اسپینی توربو …».

**W9** z:114. Now: «در دستگاهی که با $f_0$ می‌چرخد». Problem: a machine that rotates; the glossary has «چارچوب چرخان». Corrected: «در چارچوبی که با بسامد $f_0$ می‌چرخد، پالس با نوسان‌ساز آزاد برابر است با پوش $B(t-t_p)$ ضرب در $e^{-i2\pi\delta t}$.» (Now «پالس پوش … را … ضرب می‌کند»: the pulse multiplies nothing.)

**W10** z:175 (last paragraph). Now: «کنسول آماده نقشه است». Read "the console is ready; it is a map". Corrected: «طرح کنسول روی کاغذ کامل شده است، ولی شمارنده آن هنوز ساخته نشده است. @sec-ch39 مداری طرح می‌کند که جدول را می‌خواند و انتظار صفر را درست اجرا می‌کند.»

## MISLEADING

**M1** b, c:33, d:23, i:23, z (17 times). Now: «زمان مجاز»، and for the same thing «مهلت» (b:3, a:36) and «خطای معمول مجاز». Problem: «زمان مجاز» reads "time allowed" (Ch 15 has «کوتاه‌ترین زمان مجاز» for a duration). «مهلت» is the deadline of the definition of «بی‌درنگ» (a:14). Three words for one quantity, one of them with another meaning. Corrected everywhere: **«خطای زمانی مجاز»**, defined at b:17: «بزرگ‌ترین انحراف معیار زمان را که می‌پذیریم **خطای زمانی مجاز** می‌نامیم و با $\sigma_t$ نشان می‌دهیم.» b:3: «خطای زمانی مجاز یکی یک‌دهم نانوثانیه و دیگری ۵۰ میلی‌ثانیه است.» «مهلت» stays only for a last moment.

**M2** c (all), a:3, e:3, h:3, n. Now: «سطر» for a line of the image, a row of the table and a line of a program; c:25 «جدول رویداد ساده‌شده یک سطر … سطرهای بیشتری می‌خواهند»؛ c:29 «پالس … ۱۸۷۹ سطر دارد». Corrected: «سطر» only for the image; «ردیف» for the table. c:13: «پنج ردیف از یک جدول»؛ c:25: «جدول رویداد ساده‌شده برای یک سطر تصویر. … شکل پالس و مقدارهای میانی گرادیان ردیف‌های بیشتری می‌خواهند.»؛ c:29 «در جدول ۱۸۷۹ ردیف می‌گیرد»؛ a:3 «همین چهار دستور».

**M3** b:42, b:46, b:48, i:25, z:101, figure `tolerance`. Now: «همه سطر»، «همه پالس». Problem: reads "all rows / all pulses" with a missing plural. The whole of ONE row is meant. Corrected: «اگر کل سطر با هم دیر شود»؛ «اگر کل پالس گرادیان با هم کمی دیر بیاید»؛ label «شروع کل سطر، برش مرکز».

**M4** m:5, c:27. Now: «رایانه هر ۶۴ فرمان شروع را چقدر دیر می‌دهد»؛ «در هر ۶۴ سطر». Problem: "every 64". Corrected: «رایانه هر یک از ۶۴ فرمان شروع را چقدر دیر می‌دهد»؛ «امروز، فردا و در همه ۶۴ سطر».

**M5** h:11 to h:19. Now: heading «چقدر فرصت داریم؟»؛ «یعنی در ۱۰ ثانیه حداکثر ۴۰ ژول بر کیلوگرم». Problem: can be read as a time and a dose that may be used. Corrected heading: «پالس گیرکرده در چه مدتی به حد می‌رسد؟» After the numbers: «این مدت‌ها برآوردند و هیچ‌کدام مدت مجاز نیست: مدار توقف باید بسیار زودتر عمل کند.»

**M6** n:42 to n:48, z:78. Now: «به‌زحمت بله» and then «در عمل نه»؛ «مهلت چقدر می‌شود؟»؛ answer «۰٫۱۳ ثانیه». Problem: the first answer to a safety question is "yes", and the last number looks like an approved setting. Corrected: «**پاسخ.** نه. در ۰٫۲۵ ثانیه $152\times0.25=38$ ژول بر کیلوگرم جذب می‌شود. این فقط در صورتی کمتر از ۴۰ است که پیش از آن هیچ توانی جذب نشده باشد.» z:78 add: «این عدد فقط کل بدن را در نظر می‌گیرد و مقدار پیشنهادی برای تنظیم مدار نیست.»

**M7** h:61. Now: «کنسول اکنون سر وقت است، تأخیرها را می‌شناسد و می‌تواند امن بایستد.» Problem: promise about an unbuilt device. Corrected: «طرح اکنون جدول، جبران تأخیر و زنجیره توقف دارد؛ هیچ‌کدام هنوز ساخته و آزموده نشده است. و جسم در برش دور از مرکز هنوز ۳۲ میلی‌متر جابه‌جاست.»

**M8** h:33, h:46. Now: «کسی باید علت را ببیند و زنجیره را از نو ببندد»؛ box heading «خط توقف را نباید **برای آزمودن توالی** دور زد»؛ «اگر زنجیره بی‌دلیل باز می‌شود، خروجی کنسول را به بار ۵۰ اهمی کم‌توان وصل کنید». Problem: anybody may reset; bypassing for another purpose seems open; the amplifier is not mentioned; «باز شدن» of a stop line can mean "released". Corrected: «فقط فرد مسئول، پس از یافتن و رفع علت، می‌تواند زنجیره را از نو برقرار کند.» Heading: «خط توقف را هیچ‌گاه نباید دور زد». Text: «هیچ بخشی از زنجیره توقف نباید با سیم اتصال کوتاه شود، حتی برای چند دقیقه یا فقط برای آزمون. اگر زنجیره بدون علت معلوم قطع می‌شود، تقویت‌کننده‌ها باید خاموش بمانند تا علت پیدا شود. توالی را می‌توان با خروجی کنسول روی بار ۵۰ اهمی، بدون تقویت‌کننده، آزمود.» h:27: «جریان خط توقف را قطع می‌کند» for «خط توقف را باز می‌کند».

**M9** m:15 to m:18 (warning box). Now: «کنسول دست‌ساز نباید به دستگاه بیمارستان یا انسان وصل شود». Problem: a console is not connected to a person; the lessons on stop chains may still be read as making it fit for people. Corrected heading: «کنسول دست‌ساز نباید برای تصویربرداری از انسان به کار رود». Text, add at the end: «زنجیره توقفی که در این فصل می‌آید این حکم را عوض نمی‌کند و مجوز ساختن یا به کار بردن دستگاه نیست.»

**M10** g:26, g:28 to g:37. «حالت امن» stands in a heading and two key ideas (g:28, g:41, h:51) and is never defined; no glossary row. Corrected, before the list: «**حالت امن** ([safe state]{.ltr}) هر بخش، حالتی است که از پیش برای آن تعیین شده تا هنگام خطا خطر معینی کم شود. این نام به معنای بی‌خطر بودن دستگاه نیست.» The list then with «باید»: «بهره تقویت‌کننده باید فوراً قطع شود»؛ «باید … روشن بمانند»؛ «جریان باید با شیب مجاز به صفر برسد».

**M11** g:26. Now: «هر خرابی را نمی‌پوشاند». Two readings: "covers no fault" / "not every fault". Also «هر سه جریان را صفر می‌کنند» reads "all three currents". Corrected: «در هر سه حالت، کابل قطع، تغذیه خاموش یا برد بیرون‌کشیده، جریان حلقه صفر می‌شود و بهره قطع می‌شود. … این روش همه خرابی‌ها را نشان نمی‌دهد: …».

**M12** h:37, h:38. Now: «تنها محاسبه SAR: …»، «تنها حفاظت تقویت‌کننده از موج بازتابیده». «تنها» is read "only the …" (trap in the brief). Corrected: «محاسبه [SAR]{.ltr}، اگر ناظر دیگری نباشد: …»؛ «حفاظت تقویت‌کننده از موج بازتابیده، اگر حفاظت دیگری نباشد: …».

**M13** h:9. Now: «هیچ‌کدام در آزمون توالی درست دیده نمی‌شود.» Read "is not seen correctly in the sequence test". Corrected: «اگر فقط توالی‌های بی‌خطا آزموده شوند، هیچ‌یک از این دو خطا آشکار نمی‌شود.»

**M14** f:18, f:61. Now: «پس تأخیر را **اضافه** می‌کنیم و برچسب نمونه‌ها را درست می‌کنیم.» Problem: the delay is added to find when the number comes OUT; for the label of a sample it is subtracted. A reader who adds it to the label doubles the error. And column 3 prints a "delay" of $-167$. Corrected: «عددی که در لحظه $t$ از فیلتر بیرون می‌آید، سیگنال جسم در لحظه $t-167$ است. پس لحظه بیرون آمدن هر نمونه برابر است با لحظه آن در جسم به اضافه ۱۶۷؛ و در برچسب نمونه، ۱۶۷ را از لحظه بیرون آمدن کم می‌کنیم.» Column: «مقداری که کم می‌شود».

**M15** f:10, f:61 (key idea), z:14. Now: heading «زمان را در جسم بنویسید»؛ «توالی را با زمان جسم بنویسید». Read "write the time inside the body"; «زمان جسم» is not defined. Corrected heading: «لحظه هر رویداد در جسم»؛ text «لحظه‌ای را که اثر یک رویداد به جسم می‌رسد **لحظه در جسم** می‌نامیم.»؛ key idea: «جدول را از لحظه رویدادها در جسم بسازید. تأخیر هر خروجی را از این لحظه کم کنید تا لحظه فرمان به دست آید، …»؛ z:14 «لحظه در جسم منهای تأخیر مسیر».

**M16** e:49 (caption), e:55 (key idea). Now: «پله‌های بلند»، «پله‌های زمانی بلند». Problem: a tall step; in the paragraph above, the height of the steps is the OTHER subject. Corrected key idea: «… و اگر فاصله زمانی دو عدد پیاپی زیاد باشد، برش دومی هم برانگیخته می‌شود.» Caption: «طرح ۳ تسلا، برش خواسته‌شده در ۶۰ میلی‌متری مرکز. با عدد تازه در هر ۱۰ میکروثانیه (خط پر)، برش دومی با مغناطش عرضی ۰٫۴۴ برانگیخته می‌شود. با عدد تازه در هر ۱ میکروثانیه، برش دوم در این محدوده نیست؛ منحنی آن در برش خواسته‌شده بر خط پر افتاده است.»

**M17** e:65. Now: «جسم در انتهای سه مسیر متفاوت است.» Read "the body is different at the end of three paths". Corrected: «فرمان‌ها از سه مسیر با سه تأخیر متفاوت به جسم می‌رسند.»

**M18** f:71. Now: «جدول می‌داند هر سیم چه زمانی عوض شود». Read "when each wire is replaced". Corrected: «حالا جدول لحظه تغییر هر خروجی را دارد. در انتهای دیگر هر کابل بخش دیگری از دستگاه است. آن بخش باید بداند چه می‌گیرد، و اگر کابل قطع شود چه کند.»

**M19** a:32, a:36, b:40. Two-reading phrases. a:36 «هنوز صد برابر کم داریم» → «بیشترین زمان پاسخ هنوز حدود صد برابر این مهلت است»؛ a:36 «هسته معمولی / بی‌درنگ» (in this book «هسته» is the nucleus) → «هسته سیستم‌عامل ([kernel]{.ltr})، یعنی بخشی که زمان پردازنده را تقسیم می‌کند»؛ b:40 «و ۱۰ در ۶۴ میلی‌متری» (reads 10 × 64) → «۳ تسلا: ۴۵ میلی‌تسلا بر متر، در ۱۱۲ میلی‌متری مرکز؛ رومیزی: ۱۰ میلی‌تسلا بر متر، در ۶۴ میلی‌متری مرکز».

**M20** a:20 to a:26, a:46. Now: header «۹۵ درصد کمتر از» (reads "95 per cent less than"); row «۶۴ سطر داستان»؛ question «ده درصد شروع‌ها بیش از یک میکروثانیه دیرند». Problem: true only for the second method; with the first one 100 % are later. Corrected header: «صدک ۹۵»، caption + «صدک ۹۵: ۹۵ درصد دیرکردها از این مقدار کمترند.»؛ row «۶۴ سطر تصویر»؛ question «در روش دوم، ده درصد شروع‌ها …».

**M21** b:54 against c:49. Now: «پس استدلال هادی درباره برش مرکز درست است». Problem: Hadi's argument was "the computer is innocent", and c:49 refutes it. Only the observation is right. Corrected: «پس مشاهده هادی درست است: دیرکرد رایانه در برش مرکز تقریباً دیده نمی‌شود. ولی نتیجه‌ای که از آن گرفت، هنوز ثابت نشده است.»

**M22** i:47, i:63, z:7, figure `clock`. «نوسان‌ساز مرجع» names two things: the one crystal of the machine (d, figure) and the wave at $f_0$ (i, z:7). And «نوسان‌ساز آزاد» is never defined, while the REMEDY is also an oscillator that runs without interruption. Corrected: «نوسان‌ساز مرجع» only for the crystal; at $f_0$ «موج مرجع» (Ch 2). Define at i:11: «چنین نوسان‌سازی را، که با بسامد $f_0+\delta$ بی‌وقفه کار می‌کند و فازش در آغاز پالس‌ها تنظیم نمی‌شود، **نوسان‌ساز آزاد** می‌نامیم.» z:5: «**عیب در نوسان‌ساز فرستنده بود: برای برش دور از مرکز با بسامدی دیگر کار می‌کرد و فاز آن در آغاز هر پالس تنظیم نمی‌شد.**»

**M23** Words with several meanings. (a) «پخش»: smearing of the image, distribution of the clock (figure `clock`), playing of waves (j:22) → «توزیع ساعت»؛ «از کارت‌های آماده بیرون داده می‌شوند». (b) «حلقه»: current loop (g), small coil (f:54), loop of a program (j) → j:11 «جدول کامل یا جدول با تکرار؟»؛ «جدول باز» → «جدول کامل». (c) «گیرنده فرمان» (g:7), "receiver" → «بخشی که فرمان را می‌گیرد». (d) c:41 «مدار این رویداد را ثبت می‌کند»: not an event of the table → «مدار این خطا را ثبت می‌کند». (e) «علامت داشته باشد / می‌گیرد» (c:41, g:17): sign → «باید نامعتبر نشانه‌گذاری شود». (f) j:9 «از شبکه … نمی‌گذرد / می‌گذرد» → «بیشتر / کمتر از ظرفیت شبکه است».

## UNCLEAR

**U1** Time words. Rule for the volume: «لحظه» = a point, «مدت» = a length, «فاصله زمانی» = between two events, «انتظار» = the number in the table; «زمان» only in fixed compounds. Now unclear: c:17 header «زمان (گام)» → «لحظه (گام)»؛ c:31, c:53 «زمان رویدادها، نه فاصله آن‌ها» → «لحظه رویدادها را گرد کنید، نه فاصله زمانی آن‌ها را»؛ f:57 «زمان خروجی‌ها» → «لحظه خروجی‌ها»؛ i:47 «زمان مرکز پالس» → «فاصله زمانی شروع تا مرکز پالس».
**U2** a:18 on, figure `late`. «خواب برنامه»، «نگاه پیوسته» are nicknames used as names in table, caption and figure. → «بیدار شدن با سیستم‌عامل»؛ «خواندن پیوسته ساعت»، both introduced in a:18. Caption: add «خط قائم: ۱٫۶ میکروثانیه، خطای زمانی مجاز خوانش رومیزی.» (the line is unexplained).
**U3** a:34 «راه‌انداز» is the glossary's driver CIRCUIT (Ch 35) → «برنامه راه‌انداز کارت ([device driver]{.ltr})».
**U4** «دیرکرد» and «تأخیر» are used consistently for two things, but never told apart. Add in a: «**دیرکرد** یعنی رویداد چقدر پس از لحظه برنامه‌ریزی‌شده رخ می‌دهد و هر بار فرق دارد. **تأخیر** مدت ثابت عبور از یک مسیر است.»
**U5** b:13 «خطای مشترک آن جسم را خراب نمی‌کند» reads "the common error of that object". → «چون بخش بزرگی از انرژی در چند سطر مرکزی است، و فازی که در این سطرها مشترک باشد تصویر اندازه را عوض نمی‌کند».
**U6** b:50 «فرصت دیگری برای بازگشت دارد» ("another chance") → «مدت بیشتر یا کمتری برای بازگشت دارد». b:42 «پالس رادیویی» → «پالس RF».
**U7** c:15 «فعلاً آن‌ها را داده بگیرید» → «فعلاً آن‌ها را بپذیرید». c:43 «نخستین تعمیر» (nothing is built) → «نخستین اصلاح طرح».
**U8** c:39 «حافظه میان این دو»: which two? A buffer «۲۰ میلی‌ثانیه‌ای» has no size. → «حافظه میان رایانه و شمارنده **بافر** … است. … پس بافری که فقط ۲۰ میلی‌ثانیه از توالی را در خود دارد، برای آن رایانه کافی نیست.»
**U9** d:7, d:38 «از هم فاصله گرفته‌اند»، «فاصله آن‌ها» of clocks → «اختلاف زمان آن‌ها ۰٫۵ میکروثانیه است».
**U10** d:19 «پالس شروع» is bold without English name and without a glossary row; «هم‌زمان شوند» → «**پالس شروع** ([trigger]{.ltr})»؛ «همگام شوند».
**U11** d:27 to d:33. «تکرارپذیری» is a defined term of Ch 17 (repeated measurements) and gets a second bold definition; «۲۰۰ برابر ریزتر»؛ «کجا می‌افتد». → «**گام ساعت** می‌گوید لحظه یک رویداد را با چه دقتی می‌توان تنظیم کرد. **لرزش زمانی** می‌گوید لحظه همان رویداد از سطر به سطر چقدر تغییر می‌کند. گام ۸ نانوثانیه‌ای یک‌دویستم خطای زمانی مجاز خوانش رومیزی است.» Key idea, end: «…؛ ولی تغییر آن میان دو اندازه‌گیری حذف نمی‌شود.»
**U12** e:21 «فاز را می‌چرخاند» → «فاز موج را عوض می‌کند»؛ e:23 «دو عدد جدول، دو موج را ضرب می‌کنند» → «دو عدد جدول در دو موج ضرب می‌شوند».
**U13** e:41 percentages without their whole: «سهم پیکان وارونه ۱ درصد است» → «دامنه مؤلفه وارونه ۱ درصد دامنه پالس است»؛ «۱٫۶ درصد مغناطش آنجا سیگنال می‌دهد» → «مغناطش عرضی در برش قرینه ۱٫۶ درصد مقدار تعادل می‌شود».
**U14** f:43, f:44 «عقب‌تر»، «عقب می‌افتد» → «۱۳ میکروثانیه دیرتر از پالس»؛ «اکو … ۲۰ میکروثانیه دیرتر رخ می‌دهد، یعنی ۰٫۴ فاصله دو نمونه». f:37 «آنچه جسم … می‌بیند» in a caption → «میدان‌ها و سیگنال در محل جسم».
**U15** f:53, f:54. Say which output, and that the second test has a powered coil: «خروجی کنسول، **نه خروجی تقویت‌کننده**، را از یک تضعیف‌کننده به ورودی خودش وصل کنید»؛ «این سنجش فقط با فانتوم و زیر نظر فرد آموزش‌دیده انجام می‌شود».
**U16** i:17 to i:23. $t_p$ has no zero, and the printed remainder does not agree in sign with the formula or in value with the figure (row 1: $-28$; row 4: 163 degrees, because three intervals of 0.5 s are added). → «$t_p$ را از لحظه‌ای می‌شماریم که دو نوسان‌ساز هم‌فاز بودند.»؛ «… ۰٫۰۸ دور می‌ماند: فاز $-28$ درجه. … سهم دیرکرد سطر چهارم ۳۷٫۳۰ دور است.» i:29/i:31: 0.75 and then 0.748, 91 and not 90: add «با ثابت دقیق‌تر، ۰٫۷۴۸».
**U17** c:47, e:39, i:31. «بالاتر / پایین‌تر» is the slice direction and also a shift inside the image. → image: «به سوی پایین تصویر» / «به سوی بالای تصویر». i:31 «تاشدگی» → «تاخوردگی تصویر» (settled after Ch 4).
**U18** g:3 heading «قراردادی که قطع کابل را هم می‌بیند» (picture word) → «رابط‌ها: کمیت، سطح، زمان و رفتار هنگام قطع کابل». g:17 «بدون مهلت سخت» → «بدون مهلت معین، تا وقتی بافر پر نشده». h:31 «فاصله احتیاط» → «حاشیه اطمینان». h:33 «صفر کردن گرادیان» → «رساندن جریان گرادیان به صفر با شیب مجاز». Map figure «با چه کسی؟» → «با چه قراردادی؟».

## WISH

**S1** i:5 to i:59: «مظنون»، «بی‌گناه»، «مقصر» are fine in the dialogue; in the conclusion i:59 write «علت در گرادیان نیست و در کنسول است».
**S2** j:24 caption «که مقاله آن‌ها خوانده شد»: how a source was read stands in the data table only → «دو کنسول متن‌باز و تقسیم کار در آن‌ها».
**S3** z:71 bullet name «پاسخ.» in a list of answers → «**فاز پالس.**».

## Command and signal

«فرمان» is used well: always from the console to a part. Keep «فرمان گرادیان» = the number sent, «گرادیان» = the field in the body. «سیگنال» has about 15 uses, 7 of them electrical (d:19, g:7, g:41, j:22, j:26, j:39, z:16). Rule for the volume: «سیگنال» alone is the signal of the body. On a wire: «فرمان» (to a part), «پیام» (packet or "alive"), «جریان حلقه» (permission), «پالس شروع». j:22: «فرمان‌های روشن و خاموش همراه داده گرادیان می‌روند تا همگام بمانند»؛ j:26 «سیگنال مرجع» may stay, with its adjective.

## Terms settled for volume 5

| English | Write | Remark |
|---|---|---|
| console | کنسول | the electronics; the operator's desk is «رایانه بهره‌بردار» |
| spectrometer | طیف‌سنج | once, as the old name; then never (Ch 40 has it 11 times) |
| event | رویداد | only an entry of the table; a mishap is «خطا» |
| event table | جدول رویداد | row = «ردیف»; «سطر» is a line of the image |
| instruction | دستور | not «دستورالعمل», not «کلمه رویداد» |
| tick | گام ساعت | not «تیک» (40, 41); «گام زمانی گرادیان» is the raster (Ch 15) |
| counter | شمارنده | |
| clock | ساعت؛ «ساعت مشترک»، «ساعت نمونه‌برداری» | |
| trigger | پالس شروع | not «تریگر», «محرک», «ماشه»; from the ECG: «پالس شروع از نوار قلب» |
| latency | زمان پاسخ؛ worst case «بیشترین زمان پاسخ» | not «نهفتگی» (40 times in 41); a:36 already does so |
| lateness | دیرکرد | changes each time |
| delay | تأخیر | fixed, of a path |
| lead time | مدت پیش‌اندازی | how much earlier a command leaves |
| timing uncertainty, jitter | لرزش زمانی | not «جیتر» (20 times in 41) |
| permitted timing error | خطای زمانی مجاز | not «زمان مجاز» |
| deadline | مهلت | a last moment |
| synchronous / synchronization | همگام / همگام‌سازی | same clock and same zero; «هم‌زمان» = at the same instant (14 to 19, 35) |
| deterministic | با زمان‌بندی معین | not «قطعی»: beside «قطع بهره», «کابل قطع» it reads "of a cut". Title of Ch 39: «… و زمان‌بندی معین» |
| real time | بی‌درنگ (سامانه) | Ch 15 and 16 use «بی‌درنگ» for "at once": in volume 5 write «بلافاصله» for that |
| buffer | بافر | not «میان‌گیر» (43) |
| underrun / overrun | خالی شدن بافر / پر شدن بافر | «سرریز» is the register (Ch 36) |
| watchdog | زمان‌سنج نگهبان | |
| safe state | حالت امن | not «حالت ایمن» (31, 41); always with M10 |
| interlock | اینترلاک | one condition that must hold; the wired series is «زنجیره توقف» |
| gate signal | فرمان دوحالتی | never «سیگنال دروازه»: «دروازه» is the transistor's (35) |
| gain on / off | وصل بهره / قطع بهره | |
| tuning word | عدد گام فاز | the number that Ch 36 adds to the phase counter; not «کلمه تنظیم» |
| reference oscillator | نوسان‌ساز مرجع | the one crystal; at $f_0$ «موج مرجع» |
| phase coherence | همدوسی فاز فرستنده و گیرنده | «همدوسی» alone is Ch 9 |

## Glossary

Wrong definitions: **console** («رایانه کنترل و رابط بهره‌بردار سامانه» is the operator's computer, not what the chapter defines) → «بخشی از دستگاه که پالس، گرادیان و دریافت را در لحظه‌های تعیین‌شده اجرا و سیگنال را ثبت می‌کند.» **spectrometer** → «نام قدیمی کنسول، از دستگاه‌های طیف‌نگاری.» **interface** (glossary: the contract; g:7: the place) → «محل اتصال دو بخش، همراه با قرارداد کمیت، سطح، زمان و رفتار هنگام قطع اتصال.» **fail-safe** → «طراحی‌ای که در آن خرابی‌های معین، مانند قطع کابل یا تغذیه، بخش را به حالت امن می‌برند.» **interlock** → «شرطی که اگر برقرار نباشد، کار یک بخش را متوقف می‌کند یا مانع آغاز آن می‌شود.» **phase coherence** → fa «همدوسی فاز فرستنده و گیرنده». **buffer**: «فاصله زمانی آن‌ها را می‌پوشاند» → «تا دیرکرد یکی، کار دیگری را قطع نکند». **watchdog timer**: «دستگاه را به حالت امن می‌برد» → «درخواست توقف می‌فرستد».
Old rows: synchronization «هم‌زمانی» → «همگام‌سازی»؛ worst-case latency «نهفتگی بدترین‌حالت» → «بیشترین زمان پاسخ»؛ deadline «مهلت زمانی» → «مهلت»، «آخرین لحظه‌ای که یک کار باید تا آن انجام شود».
New rows (first_chapter 38):

```csv
trigger,پالس شروع,,پالسی الکتریکی که شمارنده‌های همه بردها را در یک لحظه از صفر به کار می‌اندازد.,38
tick,گام ساعت,,یک دوره ساعت دیجیتال؛ کوچک‌ترین تغییر ممکن در لحظه یک رویداد.,38
lateness,دیرکرد,,فاصله لحظه رخ دادن یک رویداد از لحظه برنامه‌ریزی‌شده آن؛ هر بار فرق دارد.,38
timing tolerance,خطای زمانی مجاز,,بزرگ‌ترین انحراف معیار لحظه یک رویداد که برای خطای فاز معینی پذیرفته می‌شود.,38
safe state,حالت امن,,حالتی که از پیش برای یک بخش تعیین شده تا هنگام خطا خطر معینی کم شود؛ به معنای بی‌خطر بودن دستگاه نیست.,38
stop chain,زنجیره توقف,,مدار سیمی که با قطع شدن هر عضو آن بهره قطع می‌شود و جریان گرادیان با شیب مجاز به صفر می‌رسد.,38
free-running oscillator,نوسان‌ساز آزاد,,نوسان‌سازی که بی‌وقفه کار می‌کند و فاز آن در آغاز پالس‌ها تنظیم نمی‌شود.,38
buffer underrun,خالی شدن بافر,,حالتی که شمارنده به دستوری نیاز دارد که هنوز به بافر نرسیده است.,38
```

For 39 to 42, when they are written: response time, gate signal, tuning word, deterministic.

## Print

(Page numbers are those of the image files.)

- p30, i:31: «(@sec-ch15). ۰٫۷۴۸ دور» prints scrambled: the number jumps into the bracket. Begin the sentence with a word: «در هر سطر ۰٫۷۴۸ دور …». p28, h:19: «@sec-ch35، ۲۴ کیلووات» prints reversed; in the book two numbers would meet («فصل ۳۵، ۲۴»): «با ۲۴ کیلووات، بیشترین توان تقویت‌کننده @sec-ch35 برای دو درگاه، …». h:29: «پالس @sec-ch14 در ۳ تسلا ۴ میلی‌ثانیه» puts three numbers in a row: «مدت بلندترین پالس ۳ تسلا در @sec-ch14 برابر ۴ میلی‌ثانیه است».
- p35, n:14: the inline formula stretches the line badly; set it as a display.
- p26: in the table of interfaces the rows run into each other (two and three lines per cell, no space between rows). Add space or thin rules.
- p21 (figure `stairs`): the dashed line cannot be seen (M16).
- p14, p24, p32: a page with only a figure, one third used; p12, p25 end half empty.
- p30, i:29: Persian and Latin digits in one list («صفر، ۹۱، $-178$، $-88$»): set all four in `$…$`.
- Signs of negative times stand on the correct side everywhere, in text and tables. Ranges («۳۳۰ تا ۳۸۰») and units are in the correct order.

## New recurring faults for all writers

1. «برش N میلی‌متری» is the THICKNESS. A position is «برش در N میلی‌متری مرکز».
2. «همه» + singular («همه سطر») reads as a plural: «کل سطر».
3. "Independent layers" that act through one common line are not independent: say what they share.
4. «زمان مجاز» reads as a time that may be used: «خطای زمانی مجاز».
5. A symbol of a frequency is not called an angle.
6. A delay is added for one purpose and subtracted for the other: say which instant is calculated.
7. In a chapter with «قطع», «قطعی» is not used for "certain". «باز» and «بسته» of a stop line are read both ways: «جریان برقرار / قطع».
8. A reference at the end of a sentence is not followed by a digit.

## For `picture-words.yml`

«همه (?:سطر|پالس)(?!‌?ها)» → کل سطر؛ «جدول باز» → جدول کامل؛ «خواب برنامه» → بیدار شدن با سیستم‌عامل؛ «نگاه پیوسته» → خواندن پیوسته ساعت؛ «زمان جسم» → لحظه در جسم؛ «پله‌های (?:زمانی )?بلند» → فاصله زمانی زیاد میان دو عدد؛ «اسپین اکو» → اکوی اسپینی؛ «لایه مستقل» → ناظر جدا؛ «پیکان وارونه» → مؤلفه وارونه؛ «عقب می‌افتد» → دیرتر رخ می‌دهد؛ «تاشدگی» → تاخوردگی تصویر؛ «مهلت سخت» → مهلت معین. Run each on the whole book first.

## Not checked

The sources (no web); whether the cited papers say what the text says; the programs and curves, except the values named in U16, compared with `diagrams/data/ch38-phase-*.csv`; the physics of the interface table; the web edition. Chapters 31, 37 and 39 to 43 are still first drafts: words there were counted, not read.
