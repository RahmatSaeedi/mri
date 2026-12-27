# Chapter 13: review of the Persian editor

**Counts:** WRONG 11, MISLEADING 24, UNCLEAR 19, WISH 5 (59 rows). File names are shortened: `main` =
`chapters/13-signal-formation-kspace.qmd`, `a` … `z` = `chapters/13/_13-a-sum.qmd` … `_13-z-closing.qmd`.
Pages are the printed page numbers. Verdicts on usual Persian terms rest only on my knowledge (no web).

## WRONG: the sentence, taken alone, says something false

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| W1 | c:22 | «آن‌ها را در کنار $C$ و $m$ در یک تابع جمع می‌کنیم» | «جمع می‌کنیم» is addition; in this chapter «جمع» is always a sum. Here the factors are multiplied. | «حاصل‌ضرب آن دو در $C(\mathbf r)$ و $m(\mathbf r,0)$ را یک تابع می‌گیریم و آن را $\rho(\mathbf r)$ می‌نامیم:» |
| W2 | c:20, c:22 | «در $t=0$ همه نماها ۱ می‌شوند»؛ «دو نمای میانی تقریباً ثابت‌اند» | «نما» is the exponent (settled). At $t=0$ the exponents are 0; the exponential factors are 1. (h:16 uses «علامت نما» correctly.) | c:20 «در $t=0$ همه عامل‌های نمایی برابر ۱‌اند و @eq-ch13-sum به دست می‌آید.» c:22 «اگر زمان خوانش کوتاه و میدان آهنربا یکنواخت باشد، دو عامل نمایی میانی در طول خوانش تقریباً ثابت‌اند.» |
| W3 | b:27 | «بسامد هر لوله ثابت مانده است. آنچه تغییر کرده **فاز** است: هر نقطه به اندازه مکان خود چرخیده است» | The frequency did change while the gradient was on (b:12: ±852 Hz). «به اندازه مکان خود» equates an angle with a place. | «پس از خاموش شدن گرادیان، بسامد دو لوله دوباره یکسان است. آنچه باقی می‌ماند اختلاف **فاز** است: مغناطش هر نقطه به اندازه زاویه‌ای چرخیده که با مکان آن نقطه متناسب است (@fig-ch13-turns).» |
| W4 | j:52 | «در شکل اول و سوم، هر پیکان یک برانگیزش است.» | In print the order from the right is مارپیچی، شعاعی، رفت‌وبرگشتی، سطر به سطر. A Persian reader counts from the right and gets the spiral and the zigzag: the opposite of what is meant. | «چهار مسیر در صفحه $k_x$ و $k_y$. در مسیرهای سطر به سطر و شعاعی، هر پیکان یک برانگیزش است. مسیرهای رفت‌وبرگشتی و مارپیچی را می‌توان با یک یا چند برانگیزش پیمود.» |
| W5 | g:14 | «فانتوم، ساخته‌شده از همه داده‌ها، از ۶ درصد … و از ۹۴ درصد …» | Same fault: the list starts with the picture on the left. There is also no verb and no conclusion. | «تصویر فانتوم. چپ: از همه داده‌ها. وسط: فقط از ۶ درصد داده‌ها در مرکز فضای $k$؛ ناحیه‌های بزرگ می‌مانند و لبه‌ها تار می‌شوند. راست: فقط از ۹۴ درصد داده‌ها در کناره‌ها؛ لبه‌ها و لوله‌های کوچک می‌مانند. در تصویر راست، خاکستری یعنی صفر.» |
| W6 | e:46, m:16, z:106 | «$5.87$ میلی‌تسلا بر متر در میلی‌ثانیه» (area) | The same words are used for a rate («۳۰ تسلا بر متر در ثانیه», z:184) and for speed (d:13). So the area reads as "mT/m per ms". An area is a product. | e:46 «این سطح $3.67\times1.6=5.87\ \mathrm{mT\,ms/m}$ است، یعنی حاصل‌ضرب گرادیان در زمان.» m:16 «$-11.74\times1=-11.74\ \mathrm{mT\,ms/m}$.» z:106 «سطح لازم در هر دو دستگاه $5.87\ \mathrm{mT\,ms/m}$ است.» |
| W7 | a:27 | «سهم واهلش هزار بار کوچک‌تر است.» | z:146 gives $5\times10^{-7}$ for relaxation against $10^{-2}$: 20000, not 1000. The thousandth belongs to the field error (or to $T_2^{*}$, as in the program). Also the trap «هزار بار کوچک‌تر». | «سهم خطای میدان و واهلش روی هم حدود یک‌هزارم این مقدار است.» |
| W8 | j:31 | «خطای بسامد ۲۵ هرتز در راستای $y$ حدود یک پیکسل و چربی حدود ۱۵ پیکسل جابه‌جا می‌شود.» | Subject of «جابه‌جا می‌شود» is the error: "the error is displaced". | «نقطه‌ای با خطای بسامد ۲۵ هرتز حدود یک پیکسل و چربی حدود ۱۵ پیکسل در راستای $y$ جابه‌جا می‌شود.» |
| W9 | j:58 | «حدود $\pi/2$ برابر خوانش بیشتر» | "π/2 times more" can mean 1.57 or 2.57 times; it is 1.57 in total. | «تعداد خوانش‌ها حدود $\pi/2$ برابر روش سطر به سطر» |
| W10 | d:48 (key idea) | «گرادیان سرعت حرکت در فضای $k$ است» | A gradient is not a speed; the factor $\bar\gamma$ is missing. Read alone it contradicts @eq-ch13-speed. The walk («ما را می‌برد») also continues in a key idea after d:40 said that it fails. | «سرعت تغییر $\mathbf k$ برابر است با حاصل‌ضرب $\bar\gamma$ در گرادیان. برانگیزش $\mathbf k$ را صفر می‌کند و پالس ۱۸۰ درجه علامت آن را عوض می‌کند. اکوی گرادیانی در لحظه‌ای رخ می‌دهد که $\mathbf k=0$ است.» |
| W11 | main:28 | «جعبه را در راستای $z$ جمع‌شده می‌گیریم» | «جمع‌شده» is "shrunk, folded". The box is not compressed; its signal is summed. | «انتخاب برش در @sec-ch14 می‌آید. تا آنجا هر نقطه تصویر دوبعدی، جمع سیگنال همه نقطه‌هایی است که $x$ و $y$ یکسان و $z$ متفاوت دارند.» |

## MISLEADING: a reasonable reader can take another meaning

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| M1 | d:15, j:7, j:15, j:21, j:27, j:59, m:42, m:44, z:56, z:93; label in `ch13-times.tex:10` | «چرخش»، «چرخش تند»، «راه و چرخش‌ها» for the reversal at the end of a line | «چرخش» is the rotation of magnetization in this book («زاویه چرخش»; b:27; z:200). One word for two things in one chapter, and the second one decides the answer. | One term, defined at j:7: «در پایان هر سطر، علامت $G_x$ را عوض می‌کنیم. این تغییر علامت را **برگشت** می‌نامیم، چون جهت حرکت در $k_x$ برعکس می‌شود. هنگام برگشت، یک پالس کوتاه $G_y$، $k_y$ را یک گام زیاد می‌کند.» Then «هر برگشت ۰٫۶۷ میلی‌ثانیه». Figure: «فقط سطرها»، «سطرها و برگشت‌ها». d:15: «پیش از هر تغییر جهت تند». j:59: «تغییر جهت ناگهانی ندارد». |
| M2 | b:14, b:25 | «یک لوله از چارچوب چرخان جلو می‌افتد …»؛ «یکی نیم دور جلوتر و دیگری نیم دور عقب‌تر است» | The tubes do not move. "Ahead" stands beside $-1/2$ in the table just above, so the sign looks wrong. «بردار لوله تندتر» is a garden path. «از بالا» of what? | b:14 «اگر از سوی مثبت محور $z$ نگاه کنیم، مغناطش ساعتگرد می‌چرخد. در $x=20$ بسامد بالاتر است؛ پس بردار مغناطش آن لوله در چارچوب چرخان ساعتگرد می‌چرخد و فازش منفی است. بردار لوله دیگر پادساعتگرد می‌چرخد و فازش مثبت است.» b:25 «در ۰٫۵۸۷ میلی‌ثانیه، یک بردار نیم دور ساعتگرد و دیگری نیم دور پادساعتگرد چرخیده است.» |
| M3 | b:16 | header «دور لوله $x=20$» | Reads as "around the tube". | «تعداد دورها در $x=20$» and «تعداد دورها در $x=-20$» |
| M4 | f:30 | «این پالس فازی متناسب با $y$ می‌سازد» | Read first as «پالس فازی» (a phase pulse), just where phase encoding is defined. | «پیش از خوانش، گرادیان $G_y$ را برای مدتی کوتاه روشن می‌کنیم. اثر این پالس فازی است که با $y$ متناسب است و در تمام خوانش باقی می‌ماند. در برانگیزش بعد، سطح زیر این پالس را به اندازه یک گام $\Delta k_y$ تغییر می‌دهیم.» |
| M5 | f:22, f:26 | «علامت سیگنال پاسخ را می‌دهد»، then «زهره اکنون می‌گوید: چینش ۲.» | The measured sign is never told, so the answer comes from nowhere. It is also unclear whether زهره reveals or concludes. | f:22 «در برنامه مریم، سیگنال در این نقطه مثبت است. پس چینش ۲ درست است (@fig-ch13-stripes). در لوله‌هایی به قطر ۸ میلی‌متر، اندازه سیگنال ۲ درصد کمتر از لوله‌های باریک است.» f:26 «زهره این پاسخ را تأیید می‌کند. یک عدد کافی بود، چون …» |
| M6 | h:34 | «خطای تصویر به ۵۲ درصد رسید» | Per cent of what? The program takes the RMS difference of the magnitudes over the RMS of the phantom image. | «ریشه میانگین مربع اختلاف دو تصویر به ۵۲ درصد ریشه میانگین مربع خود تصویر رسید.» and in the sentence before: «این اختلاف صفر بود». |
| M7 | h:38 | «فاز آهسته جسم» | «آهسته» is slow in time (so used in a:25); here the phase varies gradually in space. | «سطرهای متقارن وسط، بخشی از فاز جسم را نشان می‌دهند که با مکان به‌تدریج تغییر می‌کند.» |
| M8 | f:59 | «هر ۶۴ برانگیزش را با یک مقدار آن انجام داد» | "every 64 excitations" (one new value per group of 64). | «هادی $G_y$ را تغییر نداد و همه ۶۴ برانگیزش را با یک مقدار $G_y$ انجام داد. از این داده‌ها چه چیزی می‌توان ساخت؟» |
| M9 | j:85 (key idea) | «هر مسیر باید … راه خود را … بپیماید. نسبت طول راه به سرعت، در برابر $T_2^{*}$، کمترین شمار …» | A path that travels its own way; «مسیر» and «راه» for one thing; the relation is not stated. | «زمان پیمودن یک مسیر دست‌کم برابر است با طول آن در فضای $k$ تقسیم بر بیشترین سرعت، $\bar\gamma G_{\max}$. اگر این زمان از $T_2^{*}$ بسیار بزرگ‌تر باشد، یک برانگیزش کافی نیست و مسیر باید میان چند برانگیزش تقسیم شود.» |
| M10 | j:75 | «ترتیب گروه چنین است، ۶۴ بار با فاصله ۱ ثانیه:» | "the order of the group"; the clause has lost its verb. This is the answer to the opening question. | «گروه این سه مرحله را ۶۴ بار، با فاصله ۱ ثانیه، تکرار می‌کند و هر بار فقط اندازه $G_y$ را تغییر می‌دهد:» |
| M11 | j:23 | «هر دو گرادیان همیشه با تمام توان روشن باشند» | «توان» is power (gradient power amplifier) and exponent. | «اگر هر دو گرادیان همیشه بیشترین اندازه خود را داشته باشند، سرعت $\sqrt2$ برابر می‌شود و زمان به ۵۳ میلی‌ثانیه می‌رسد.» |
| M12 | j:58 | «حرکت به جای سایه تکراری، رگه می‌سازد» | "to the place of a shadow"; «سایه تکراری» is not explained, and the glossary word is «شبح» (ghost). | «حرکت جسم رگه می‌سازد، نه شبح (تصویر تکراری)» |
| M13 | a:33; `ch13-chain.tex:12` | «مجموع بسامدها را حذف می‌کند»؛ «حذف مجموع بسامدها» | It is not a sum that is removed but the term that oscillates at the sum of the two frequencies. | «گیرنده ولتاژ را در موج مرجع ضرب می‌کند و جمله‌ای را که بسامدش مجموع دو بسامد است حذف می‌کند (@sec-ch11).» Label: «حذف جمله پربسامد» |
| M14 | a:3 | «همه آب با یک بسامد می‌چرخید» | The water does not rotate; owner in place of the quantity. | «در @sec-ch11 مغناطش همه نقطه‌های آب با یک بسامد حرکت تقدیمی داشت و ولتاژ حلقه یک نوسان ساده بود. وقتی گرادیان روشن است، بسامد در هر نقطه متفاوت است.» |
| M15 | main:5 | «دو چینش متفاوت می‌کشد که هر دو با هر دو خوانش می‌خوانند» | «خوانش» and «می‌خوانند» (agree) side by side; «خواندن» is the technical verb of this chapter. | «مریم دو چینش متفاوت می‌کشد که هر کدام با هر دو خوانش سازگار است (@fig-ch13-scene).» |
| M16 | main:9, j:3, j:75, z:5; caption j:29 | «سیگنال … ۷ میلی‌ثانیه دوام دارد»، «دوام سیگنال» | Reads as: after 7 ms it is over. 37 % is left, and z:93 uses $T=T_2^{*}$ as "barely enough". The figure shows $T_2^{*}$. | main:9 «پس از هر برانگیزش، سیگنال با ثابت زمانی حدود ۷ میلی‌ثانیه افت می‌کند.» j:75 and z:5 «در حالی که سیگنال با ثابت زمانی ۷ میلی‌ثانیه افت می‌کند». j:29 «… در کنار ثابت زمانی افت سیگنال، $T_2^{*}$.» |
| M17 | g:7 | «بخشی از سطح جسم» | «سطح» is the area under the gradient in this chapter; here it also reads as the surface of the object. | «کدام از دست می‌رود: بخشی از خود جسم، روشنایی کلی آن، یا جزئیات کوچک آن؟» |
| M18 | g:38, g:47 | «داده‌های دور»، «یک نقطه دور از مرکز» | «دور» is the unit of phase here («دور بر متر»); "far" from what is not said in the key idea. | g:38 «… و داده‌های کناره‌های فضای $k$، لبه‌ها و جسم‌های کوچک را.» g:47 «فقط یک نقطه در کناره فضای $k$ را خراب کرده است.» |
| M19 | g:16, g:20, g:26, g:28, g:38 | «مرکز، شکل کلی و روشنایی … را دارد»؛ «فقط از مرکز»؛ «در مرکز سه لوله» | «مرکز» is k-space in one line and the tube in the next (table and caption). The first sentence reads as a list. | g:16 «داده‌های مرکز فضای $k$ شکل کلی و روشنایی ناحیه‌های بزرگ را تعیین می‌کنند.» g:20 «فقط از مرکز فضای $k$». g:26 «مقدار تصویر در وسط هر لوله. چگالی زمینه ۱ است.» g:38 «زمان خواندن مرکز فضای $k$ …» |
| M20 | g:16 | «۹۷ درصد انرژی داده‌ها در همان ۶ درصد مرکز است» | «انرژی» of data is not defined here; two percentages with different wholes. | «جمع $\lvert s\rvert^2$ در این ۶ درصد از نقطه‌ها، ۹۷ درصد جمع آن در همه نقطه‌هاست.» |
| M21 | c:60 | «۴٫۵ بار ضعیف‌تر … خطا تقریباً برابر است» | The listed trap; and 106 against 144 Hz is not "nearly equal". | «گرادیان رومیزی $1/4.5$ گرادیان بالینی و فاصله نصف است. با این همه، بسامد اضافی در هر دو از یک مرتبه است، چون $B_0$ در مخرج است.» |
| M22 | i:44 | «پروتون چربی ۴۳۴ هرتز پایین‌تر از پروتون آب است» | "the proton is lower": the quantity is missing. | «بسامد لارمور پروتون‌های چربی ۴۳۴ هرتز کمتر از بسامد لارمور پروتون‌های آب است.» |
| M23 | z:93 (۲) | «نمونه‌های پیاپی در راستای $y$» | The samples follow each other along $k_y$, not in the object. | «نمونه‌های پیاپی در راستای $k_y$ با فاصله زمانی بسیار بیشتری گرفته می‌شوند؛ پس فاز ناشی از $\Delta f$ میان آن‌ها بیشتر تغییر می‌کند.» |
| M24 | c:41, c:43 | «نتیجه شکست هر کدام»، «این شکست‌ها»؛ «ماشین» | «شکست» is failure, defeat and refraction; the book's word is «دستگاه». | c:41 «فرض‌های @eq-ch13-fourier و نتیجه برقرار نبودن هر کدام. سه فرض نخست به دستگاه …» c:43 «بیشتر این خطاها در @sec-ch45 بررسی می‌شوند. برای ردیف سوم همین‌جا یک عدد حساب می‌کنیم.» |

## UNCLEAR: must be read twice

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| U1 | b:45 | «در ردیف آخر جدول $k_x=50$ دور بر متر» | The table has no $k$; the nearest thing with rows of $k$ is the figure, whose last row is 25. | «برای ردیف آخر @tbl-ch13-two، یعنی ۱٫۱۷۴ میلی‌ثانیه، $k_x=50$ دور بر متر است و این فاصله ۲۰ میلی‌متر می‌شود.» |
| U2 | b:39 | «در یک عدد جمع شده است» | Again «جمع» without a sum. | «حاصل‌ضرب $\bar\gamma$ در این انتگرال به مکان بستگی ندارد. آن را $k_x$ می‌نامیم:» |
| U3 | b:47, b:49 | «سطح زیر گرادیان»؛ «شکل گرادیان نیست، فقط انتگرال آن هست» | Area under what? The second sentence lost its verb. | Heading: «فقط سطح زیر نمودار گرادیان مهم است». Text: «در @eq-ch13-k فقط انتگرال گرادیان آمده است و شکل آن اثری ندارد. این انتگرال **سطح علامت‌دار** زیر نمودار گرادیان بر حسب زمان است؛ از این پس کوتاه می‌گوییم سطح گرادیان.» |
| U4 | b:51 | «**نرخ تغییر گرادیان** حدی دارد» | The term is not defined where it is bold, and the unit comes only in chapter j. | «**نرخ تغییر گرادیان** ([slew rate]{.ltr}) آهنگ تغییر گرادیان با زمان است و یکای آن تسلا بر متر در ثانیه است. در هر دستگاه این نرخ بیشینه‌ای دارد؛ پس شکل پالس‌ها ذوزنقه است.» |
| U5 | b:66, z:77 | «در میانه چطور؟»؛ «در میانه، …» | Middle of what? | «$k$ در پایان چقدر است؟ در پایان ۲ میلی‌ثانیه نخست چقدر است؟»؛ «در پایان ۲ میلی‌ثانیه نخست، $\bar\gamma G$ ضرب در ۲ میلی‌ثانیه است.» |
| U6 | a:1 | «ولتاژ حلقه، جمع همه جسم» | A voltage is not a sum of a body. | «ولتاژ حلقه: جمع سهم همه نقطه‌های جسم» |
| U7 | a:13, a:45, a:57 | «هیچ برچسبی از مکان ندارد»؛ «از مکان خبری ندارد»؛ «جمع، مکان را از یاد می‌برد» | Three nicknames for one fact, one in a key idea; the integrand does contain $\mathbf r$. | a:13 «حاصل این انتگرال فقط یک عدد است و از آن نمی‌توان فهمید سهم‌ها از کدام مکان‌ها آمده‌اند.» a:45 «از این عدد به تنهایی نمی‌توان مکان سهم‌ها را یافت.» a:57 «در جمع، اطلاعات مکان از دست می‌رود. پس باید پیش از جمع، $m$ را به مکان وابسته کنیم.» |
| U8 | a:39 | «فاز آن از جهت این میدان در صفحه عرضی می‌آید» | «از … می‌آید» hides the relation. | «فاز آن را جهت این میدان در صفحه عرضی تعیین می‌کند.» |
| U9 | c:11 | «اگر بسامد لارمور نقطه‌ای بدون گرادیان، $\Delta f$ هرتز بالاتر از مرجع باشد» | "a point without gradient". | «اگر در نبود گرادیان، بسامد لارمور یک نقطه $\Delta f(\mathbf r)$ هرتز بالاتر از بسامد مرجع باشد، فاز آن $-2\pi\Delta f\,t$ است.» |
| U10 | c:34–39 (table) | «دامنه لبه جسم»، «تصویر … کج می‌شود»، «افت در زمان خوانش»، «تاری» | Owner in place of the quantity; «کج» is tilted; the glossary has «اعوجاج هندسی». | «دامنه سیگنال در لبه جسم کمی خطا دارد»؛ «اعوجاج هندسی در لبه‌های تصویر»؛ «افت سیگنال در زمان خوانش کم است»؛ «تار شدن تصویر» |
| U11 | c:28 | «این بیان را تویگ در سال ۱۹۸۳ چارچوبی … کرد» | Object, subject and complement tangled. | «تویگ ([Twieg]{.ltr}) در سال ۱۹۸۳ بر پایه همین بیان، چارچوبی برای مقایسه روش‌های تصویربرداری ارائه کرد [@twieg1983ktrajectory].» |
| U12 | d:36, d:40, j:77 | «پالس ما را به $-k_{\max}$ می‌اندازد»؛ «تشبیه پیاده‌روی کم می‌آید»؛ «برانگیزش، که ما را به مبدأ می‌برد» | Colloquial; and the walker is still there after the comparison was closed. | d:36 «این گرادیان $k_x$ را به $+k_{\max}$ می‌رساند و پالس آن را به $-k_{\max}$ تبدیل می‌کند». d:40 «اینجا تشبیه پیاده‌روی دیگر درست نیست: پالس ۱۸۰ درجه علامت $\mathbf k$ را ناگهان عوض می‌کند، بی‌آنکه از نقطه‌های میانی بگذرد. از این پس فقط از مقدار $\mathbf k$ سخن می‌گوییم.» j:77 «برانگیزش، که $\mathbf k$ را صفر می‌کند؛» |
| U13 | d:38, d:57 | «اکو جایی است که $k_x=0$ است»؛ «اکو کجا می‌افتد؟» | An echo is an instant, not a place; exercise z:32 «اکوی گرادیانی کجاست؟» the same. | «اکو در لحظه‌ای است که $k_x=0$ می‌شود»؛ «مدت گرادیان پیش‌فاز را دو برابر می‌کنیم … اکو در چه لحظه‌ای از خوانش رخ می‌دهد؟» |
| U14 | d:44, e:44 | «۶۹ درصد سیگنال مانده است»؛ «سیگنال به ۶۴ درصد می‌رسد» | Two percentages with different wholes (after excitation; start of the readout), neither named. | d:44 «اندازه سیگنال در این لحظه ۶۹ درصد مقدار آن درست پس از برانگیزش است.» e:44 «در پایان خوانش، اندازه سیگنال ۶۴ درصد مقدار آن در آغاز خوانش است.» |
| U15 | e:60 (key idea) | «گستره آن‌ها پیکسل را … گام $k$ را می‌سازد» | Pixel size is meant; the product alone, without $\bar\gamma$, is not the step. | «فاصله نمونه‌ها در فضای $k$ میدان دید را و گستره آن‌ها اندازه پیکسل را تعیین می‌کند. گام $k$ با حاصل‌ضرب گرادیان در فاصله زمانی نمونه‌ها متناسب است.» |
| U16 | g:32 | «واهلش آن لحظه را با خود دارد» | A riddle. | «هر نقطه از فضای $k$ در لحظه معینی خوانده می‌شود. پس مقدار آن به اندازه واهلش تا همان لحظه کاهش یافته است.» |
| U17 | j:37, j:46 | «زمان خوانش» (with the reversals), «سیگنال پایان به آغاز»؛ «با چهار سطر، ۱۶ ثانیه کافی است» | $T_{\text{read}}$ was the time of ONE line; a ratio without the word; four lines of what? | Headers: «از آغاز نخستین سطر تا پایان آخرین سطر ($\mathrm{ms}$)»، «نسبت سیگنال پایان به آغاز». j:46 «با چهار سطر در هر برانگیزش، تصویر در ۱۶ ثانیه کامل می‌شود.» |
| U18 | j:13, j:71, i:46 | «جعبه ۶۴ سطر دارد»؛ «۲۱ درصد کمتر از سطرهاست»؛ «جعبه ما … ۳۱۲٫۵ هرتز برای هر پیکسل دارد» | The box has no lines and no hertz; a length is compared with lines. | j:13 «داده‌های تصویر جعبه ۶۴ سطر دارند». j:71 «برای جعبه ما، طول این مسیر ۲۱ درصد کمتر از مجموع طول سطرهاست». i:46 «در خوانش جعبه با ۲۰ کیلوهرتز، پهنای هر پیکسل ۳۱۲٫۵ هرتز است.» |
| U19 | z:216 | «فقط برای مسیرهایی است که گرادیان آن‌ها را می‌پیماید و یک گیرنده دارند» | Paths that own a receiver. | «برآورد تعداد برانگیزش‌ها نیز دو شرط دارد: $\mathbf k$ فقط با گرادیان تغییر کند و سیگنال را یک گیرنده ثبت کند.» |

## WISH

| No. | Place | Now | Corrected, ready to paste |
|---|---|---|---|
| S1 | main:30 | «مسیر فصل از ولتاژ تا انتخاب مسیر خوانش.» («مسیر» twice, two senses) | «ترتیب درس‌ها: از ولتاژ حلقه تا انتخاب مسیر در فضای $k$.» |
| S2 | e:3, i:26, z:200 | «دستگاه فقط چند چیز می‌شناسد»؛ «گیرنده … تفاوتی نمی‌بیند»؛ «هیچ خبری از $k$ … ندارد» | «در دستگاه فقط این سه کمیت را می‌توان تنظیم کرد: …»؛ «از روی سیگنال نمی‌توان بسامد ناشی از مکان را از بسامد خطا جدا کرد.»؛ «در راه نخست، $k$ و تبدیل فوریه به کار نمی‌روند:» |
| S3 | i:42, h:40 | «سود نوفه از مقدار جدول کمتر است»؛ «خطر فاز» | «پس بهبود نسبت سیگنال به نوفه کمتر از مقداری است که از جدول برمی‌آید.»؛ «بهای آن فقط خطای ناشی از فاز نیست.» |
| S4 | z:75 (۱) | «مشتق نوسان، آن را در بسامد زاویه‌ای ضرب می‌کند» → | «ولتاژ برابر است با آهنگ تغییر شار، و مشتق یک نوسان با بسامد زاویه‌ای آن متناسب است.» |
| S5 | z:11, z:3 | «پالس کامل»؛ «روی کدام قطر جعبه‌اند» («قطر» is also the diameter of the tubes) | «پالس دقیقاً ۱۸۰ درجه»؛ «و نمی‌دانست کدام یک از دو چینش درست است» |

## Glossary changes

Rows are numbered as lines of `glossary/terms-fa-en.csv`.

| Line, term | Problem | Proposed definition |
|---|---|---|
| 11 نرخ تغییر گرادیان | Defined as the MAXIMUM rate; the chapter says that the rate has a limit. | «آهنگ تغییر گرادیان با زمان؛ هر دستگاه بیشینه‌ای برای آن دارد. یکا: تسلا بر متر در ثانیه.» |
| 12 فضای k | «که فوریه‌اش تصویر است»: "whose Fourier is the image" is broken Persian; the direction (inverse) is lost. | «فضای بسامدهای مکانی $\mathbf k$؛ سیگنال در هر لحظه مقدار تبدیل فوریه جسم در یک نقطه آن است.» |
| 18 اکوی گرادیانی | «بازساخته با وارونی گرادیان»: not the definition of the chapter, and with a 180° pulse no reversal is needed. | «بیشینه سیگنال در لحظه‌ای که سطح خالص گرادیان، و در نتیجه $k$، صفر می‌شود؛ حساس به $T_2^{*}$.» |
| 198 تصویربرداری اکو-مسطح | «پرکردن کل فضای $k$»: picture word, and false for several excitations. | «خواندن همه یا بخشی از سطرهای فضای $k$ پس از یک برانگیزش، با عوض کردن پیاپی علامت گرادیان خوانش.» |
| 199 کدگذاری بسامدی | Circular («کدگذاری … کدگذاری»). | «وابسته کردن بسامد سیگنال هر نقطه به مکان آن، با گرادیانی ثابت در زمان خوانش.» |
| 207 کدگذاری فازی | Circular; «جهش فاز پله‌ای» is not what happens: the area changes in steps from one excitation to the next. | «وابسته کردن فاز هر نقطه به مکان آن، با پالس گرادیانی پیش از خوانش که سطح آن در هر برانگیزش یک گام تغییر می‌کند.» |
| 209 مسیر شعاعی | «پره‌ها»: nickname; the chapter says «خط». | «مسیری در فضای $k$ از خط‌هایی با زاویه‌های متفاوت که همه از مرکز می‌گذرند.» |
| 212 بیش‌نمونه‌برداری خوانش | «تاخوردگی لبه» → settled «تاخوردگی تصویر»; the unchanged gradient is missing. | «نمونه‌برداری با نرخ بیشتر، با همان گرادیان و زمان خوانش؛ میدان دید در راستای خوانش بزرگ‌تر و از تاخوردگی تصویر جلوگیری می‌شود.» |
| 610 معادله سیگنال | "relation of the signal with the integral of M and phase" does not say what equals what. | «رابطه‌ای که سیگنال گیرنده را برابر انتگرال مغناطش عرضی جسم، با وزن حساسیت و فاز هر نقطه، می‌گیرد.» |
| 612 گرادیان پیش‌فاز | True for lines only; the purpose is missing. | add «تا اکو در میان خوانش رخ دهد». |

**Terms of the field** (my knowledge only). «فضای $k$»، «کدگذاری بسامدی»، «کدگذاری فازی»، «تقارن هرمیتی»، «اکوی گرادیانی»،
«میدان همراه» (settled) read naturally. «گرادیان پیش‌فاز» and «فوریه جزئی» are understandable; I would write «روش فوریه جزئی» in a
sentence, because «فوریه جزئی» alone is an adjective on a person's name. «اکو-مسطح» is weak: «مسطح» means flat, while "planar" means "of a
plane"; Persian radiology says «اکوپلنار». Coordinator decides, before chapters 15 to 17 use it.
«خوانش» (readout) is used from the first page and has no glossary row and no definition: add the row and define it at
main:5, for example «خوانش ([readout]{.ltr})، یعنی ثبت سیگنال هنگامی که گرادیان روشن است».

## Print faults

1. Page 33, summary table: the overbar of $\overline{s(\mathbf k)}$ touches $N_yT_R$ in the row above and looks like its underline. Write
   $s(-\mathbf k)=s^{*}(\mathbf k)$ in the table, or move the row next to a text row.
2. Page 31: the citation of Winkelmann breaks over two lines and its brackets print on the wrong sides. Shorten the sentence so that it stays in one line.
3. Page 28 (j:7): a Persian comma stands inside the Latin run `[echo-planar imaging، EPI]{.ltr}`. Use a Latin comma.
4. Page 9, figure of the chain: labels «هر نقطه / بسامد خودش» and «بخش آهسته نادیده» have no verb. → «بسامد هر نقطه / متفاوت است»؛ «بخش آهسته / نادیده گرفته می‌شود».
5. Page 12 to 13: the self-test box breaks inside question 3; its last sentence stands alone on the next page.
6. Page 31, table of paths: columns «سود» and «بها» are separated by a very narrow gap in rows 1 and 2; widen or shorten the cells.

In the pages listed below I found no table cells that overlap and no sign on the wrong side.

## New recurring faults for all writers

1. **«جمع» for "gathered" or "combined" in a chapter where sums are taken** («در یک تابع جمع می‌کنیم» for a product). Say «ضرب»، «حاصل‌ضرب»، «یک تابع می‌گیریم».
2. **Pictures in a row are named by «چپ/وسط/راست» or by their label, never «اول» and «سوم»** or by the order of a list: figures are drawn from left to right and read from right to left.
3. **A product unit is not said with «در»**: «میلی‌تسلا بر متر در میلی‌ثانیه» is a rate. Write the product unit in `$…$`.
4. **A time constant is not a duration** («سیگنال ۷ میلی‌ثانیه دوام دارد»).
5. **An indefinite «-ی» after «این + noun»** makes a false adjective: «این پالس فازی می‌سازد». Put a verb or «،» between them.
6. **«هر ۶۴ …» is "every 64"**; for the whole set write «همه ۶۴».
7. **"Ahead / behind" beside a signed table**: give the sense of rotation, because the sign convention makes the faster one negative.
8. **An instant is not a place**: «اکو کجاست» → «اکو در چه لحظه‌ای».

## Nicknames for `outline/picture-words.yml`

| Word | Term |
|---|---|
| «برچسب(?:ی)? از مکان»، «از مکان خبری ندارد»، «مکان را از یاد می‌برد» | اطلاعات مکان از دست می‌رود |
| «سیگنال … دوام دارد»، «دوام سیگنال» | ثابت زمانی افت سیگنال، $T_2^{*}$ |
| «ما را به … می‌اندازد/می‌برد» (outside lesson d) | $\mathbf k$ به … می‌رسد |
| «چرخش» at the end of a line | برگشت؛ تغییر علامت گرادیان خوانش |
| «شکست فرض» | برقرار نبودن فرض |
| «سایه تکراری» | شبح |
| «سود نوفه» | بهبود نسبت سیگنال به نوفه |
| «واهلش آن لحظه را با خود دارد» | کاهش بر اثر واهلش تا آن لحظه |

## Not checked

- Physics beyond what a sentence claims. For the expert: (a) e:50 «طیف سیگنال همان توزیع جسم»: with the sign $-2\pi k_xx$ and the kernel $e^{-i\omega t}$ the
  spectrum is mirrored (rule in `story.md`), and the text does not say so; (b) j:75 «دست‌کم ۵۳ میلی‌ثانیه» holds only if all points are read, since j:23 halves it by symmetry.
- Usual Persian terms against published Persian texts (no web). Sources of the citations. The HTML version.
- Print: looked closely at printed pages 7 to 9, 11, 12, 14, 16, 18, 20, 21, 23 to 31, 33, 35, 36, 38, 39, and at 10, 13, 15, 17 only as thumbnails. Pages 19, 22, 32, 34, 37, 40 were read in the source only.
