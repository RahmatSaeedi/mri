# Chapter 15, review of the Persian editor

**Counts:** 13 WRONG, 26 MISLEADING, 15 UNCLEAR, 4 WISH; 58 rows.

`main` is `chapters/15-gradients-spatial-encoding.qmd`; `d:44` is line 44 of `chapters/15/_15-d-bandwidth.qmd`, and so on for `a` to
`j`, `m`, `z`. Text in the last column is ready to paste; «…» means that the rest of the sentence stays, with its references.

**General judgement.** Calm, short, natural Persian; the opening, the guesses and the decision at the end work and should stay. The
faults form six families: «حالت عادی», which reads "normally"; «سر» for a head, an end and a place; «هادی» directly after a noun (it is
also "conductor"); «دور» as turn, cycle and "far"; «کوتاه» for a line in time and in $k$-space; safety verdicts («مجاز») without the
assumption they rest on.

## WRONG

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 1 | d:44 | «چهار برابر کردن آن، نسبت را از مقدار فعلی کمتر می‌کند.» | False by @eq-ch15-best: $T=12.8$ ms gives 0.90 of the best value, the present $3.2$ ms gives 0.88. The program never computed this case (`d_band.txt` stops at $14.24$ ms = 0.858). It is the answer to the guess box. | «چهار برابر کردن آن، نسبت را فقط به ۹۰ درصد بهترین مقدار می‌رساند. پس پاسخ حدس منفی است: نسبت سیگنال به نوفه به جای دو برابر شدن، تقریباً همان مقدار فعلی می‌ماند.» |
| 2 | main:3 | «تصویری از همه سر، پس از فقط یک برانگیزش» | "The whole head" in one excitation; the chapter reads ONE slice (64 lines). | «تصویر یک برش کامل از سر، پس از فقط یک برانگیزش» |
| 3 | i:15 (caption 15.12) | «با گرادیانی که در ۲۰ سانتی‌متری ۵ درصد کمتر است … نقطه، لبه سر را نشان می‌دهد.» | (1) The FIELD is 5 % low; the local gradient there is 15 % low. (2) The dot stands at 10 cm, the edge of the head is at 8.5 cm (g:48). (3) There is also a red dot at the centre of the grid, which is not the edge of anything. | «شبکه مربعی (خاکستری) و تصویر آن (بنفش)، هنگامی که میدان گرادیان در ۲۰ سانتی‌متری مرکز ۵ درصد کمتر از مقدار خطی است (چپ). جابه‌جایی به سوی مرکز با مکعب فاصله متناسب است (راست). نقطه بنفش، جابه‌جایی ۱٫۲۵ میلی‌متر در ۱۰ سانتی‌متری مرکز است.» |
| 4 | d:34 | «سیگنال مرکز به اندازه $e^{-T/(2T_2^{*})}$ افت کرده است» | "Has dropped BY" this amount; it has dropped TO it. | «سیگنال در لحظه مرکز سطر، $e^{-T/(2T_2^{*})}$ برابر مقدار آغازین است» |
| 5 | g:32 | «شبح سر، دو سمت پررنگ و خط وسط تاریک دارد» | In a grey-scale picture «پررنگ» is dark; the sides of the ghost are bright. | «شبح سر در دو سمت روشن و روی خط $x=0$ تاریک است» |
| 6 | z:51 | «هر گام $y$ نیز ۱۹۲ مقدار دارد» | Says that each step has 192 values. | «کدگذاری فازی در راستای $y$ نیز ۱۹۲ گام دارد» |
| 7 | z:3 | «مستطیل هادی سه‌چهارم راه را می‌رفت، زیرا سیم‌پیچ گرادیان به زمان نیاز دارد.» | The rectangle would have gone all the way; the real pulse did not. Also «مستطیل هادی» = "conducting rectangle". | «پالس مستطیلی که هادی فرمان داد، در عمل مثلثی شد و مسیر را فقط تا سه‌چهارم راه برد، زیرا جریان سیم‌پیچ گرادیان نمی‌تواند ناگهان تغییر کند.» |
| 8 | m:15 | «زمان بالاروی و پایین‌روی سهم ثابتی دارد که با سطح پالس تغییر نمی‌کند»؛ «۳٫۶ برابر سریع‌تر» | The AMOUNT is constant; the share falls as the area grows. | «گرادیان دستگاه بالینی ۴٫۵ برابر است، ولی مدت پالس رومیزی فقط ۳٫۶ برابر مدت پالس بالینی است. دلیل، جمله $G_{\max}/S$ است که به سطح پالس بستگی ندارد و در دستگاه رومیزی ($0.333$ میلی‌ثانیه) فقط ۱٫۵ برابر دستگاه بالینی ($0.225$ میلی‌ثانیه) است.» |
| 9 | h:39 | «پس دلیل هادی و مریم هر دو بخشی از پاسخ است.» | Hadi gave no reason, he asked a question (h:3). | «پس مریم درست می‌گوید که مارپیچ شبح ندارد، و پرسش هادی هم پاسخ دارد: مارپیچ خطای بسامد را به تاری تبدیل می‌کند.» (delete the next sentence) |
| 10 | h:55, z:116 | «حذف آن‌ها با کدام ویژگی جدول مارپیچ یکی است؟» | There is no «جدول مارپیچ», and the answer (wider edge) is in no row of @tbl-ch15-paths. | «۳. در شبکه مربعی، گوشه‌های فضای $k$ هم داده دارند. اگر این داده‌ها را حذف کنیم، لبه‌ها در تصویر چه تغییری می‌کنند؟» Answer: «لبه‌ها حدود ۱۷ درصد پهن‌تر می‌شوند، مانند مسیر شعاعی و مارپیچی، چون فقط دایره‌ای از فضای $k$ پوشانده می‌شود.» |
| 11 | z:122 | «پهنای باند هر پیکسل حدود هزاران هرتز است» | "About thousands" is not a number; nowhere in the chapter is it given. $286/64=4.5$ kHz. | «در راستای خوانش پهنای باند هر پیکسل $286/64=4.5$ کیلوهرتز است و ۳۰ هرتز در برابر آن ناچیز است. در راستای فاز، پهنای باند هر پیکسل فقط ۴۲ هرتز است.» |
| 12 | i:31; i:54; z:5 | «برنامه آن را محاسبه و برش را جابه‌جا می‌کند»؛ «با اصلاح برش»؛ «اصلاح برش‌های دور» | "Moves the slice" = excites another slice. What is moved is the image of the slice, along $y$. | i:31 «برنامه جابه‌جایی را حساب می‌کند و تصویر هر برش را به همان اندازه در راستای فاز برمی‌گرداند»؛ i:54 «با اصلاح جابه‌جایی تصویر برش»؛ z:5 «با حذف چربی و اصلاح جابه‌جایی تصویر برش‌های دور از مرکز، …» |
| 13 | z:79 | «مورب است: در زمان ثبت، $k_y$ نیز تغییر می‌کند.» | True only for the first half; the question says that $G_y$ is on in the first half only. | «نیمه نخست آن مورب است، چون $k_y$ هم‌زمان با $k_x$ تغییر می‌کند. نیمه دوم افقی است.» |

## MISLEADING

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 14 | main:11; f:32, f:38, f:42, f:49, f:85; m:27, m:37; z:5, z:13, z:63, z:152, z:193; i:50 | «در حالت عادی مجاز نیست»؛ «برخی افراد در حالت عادی هم چیزی حس می‌کنند» | Reads "is normally not allowed", "some people normally feel something". The glossary has «حالت کاری» for operating mode. | «**حالت کاری عادی** ([Normal Operating Mode]{.ltr})» everywhere; f:32 also «حالت کاری کنترل‌شده سطح یک»; f:32 «چون آستانه، میانگین افراد است، برخی بیماران حتی با رعایت حد این حالت هم تحریک را حس می‌کنند.» |
| 15 | f:88; f:65; i:58; z:3 | «خوانش اکنون مجاز است.»؛ «کوتاه‌ترین خوانش مجاز … است» | A verdict of permission that rests on an ASSUMED radius of 20 cm. At a peak of 36 the output is exactly at the limit. Read alone, it is a promise. | f:88 «با شعاع فرضی ۲۰ سانتی‌متر، خروجی این خوانش از حد حالت کاری عادی کمتر است. برای دستگاه واقعی، داده سازنده لازم است. …»؛ i:58 and z:3: add after «مجاز» «با شعاع فرضی ۲۰ سانتی‌متر» |
| 16 | f:85, z:104 | «رعایت حد حالت عادی یعنی هیچ بیماری چیزی حس نمی‌کند؟» | «هیچ بیماری» reads "no illness"; «یعنی … نمی‌کند» is the known trap. | «۳. آیا رعایت حد حالت کاری عادی تضمین می‌کند که هیچ‌کس تحریک را حس نکند؟» Answer: «خیر. آستانه، میانگین افراد است. آستانه بعضی افراد کمتر از ۸۰ درصد این میانگین است و آن‌ها تحریک را حس می‌کنند.» |
| 17 | d:62; a:3, a:24, a:60 | «تصویر سر هادی باید ۶۴ سطر را پشت سر هم بخواند»؛ «پالس اول هادی» | "The image of Hadi's head"; «پالس اول هادی» = "the first conductor pulse". | d:62 «در تصویر زانو، هر برانگیزش فقط یک سطر می‌دهد. در تصویر سر، ۶۴ سطر باید پیاپی پس از یک برانگیزش خوانده شوند، و آنجا زمان مهم‌ترین محدودیت است.»؛ a:3, a:24, a:60 «نخستین پالس» or «پالس آغاز مسیر» |
| 18 | g:1, g:3, z:106 | heading «تأخیر گرادیان و سر دوم»؛ «یک سر در وسط است و سری دیگر …»؛ «سر جایش بماند» | «سر دوم» is a nickname in a heading, before it is explained; «سری» reads "series" or "secret"; «سر جایش» puns on the head. | heading (g:1, z:106) «تأخیر گرادیان و شبح اکوپلنار»؛ g:3 «تصویر سر در وسط است و تصویر دومی از همان سر، نیم میدان دید بالاتر، روی آن افتاده است. … مریم توجه می‌کند که شکل دو تصویر یکسان است. اگر یک خطای مکان در کار بود، تصویر سر فقط جابه‌جا می‌شد و دو بار دیده نمی‌شد.» |
| 19 | b:39; g:34; z:136 | «اندازه تصویر تقریباً تغییر نمی‌کند»؛ «در اندازه تصویر دیده نمی‌شود» | «اندازه تصویر» is its size. The glossary's term is «تصویر اندازه» (magnitude image). | b:39 «تصویر اندازه تقریباً تغییر نمی‌کند، ولی فاز تصویر در طول $x$ به صورت خطی تغییر می‌کند»؛ g:34, z:136 «در تصویر اندازه دیده نمی‌شود» |
| 20 | e:51 (key idea); e:3, e:23, e:58; b:39 | «سطر کوتاه‌تر هم سریع‌تر است و هم اعوجاج کمتری دارد» | A shorter line in $k$-space means a larger pixel; b:39 uses «کوتاه‌تر» in exactly that sense. | key idea: «… نمونه‌برداری هنگام تغییر گرادیان، مدت هر سطر را کم می‌کند. … پس با کم شدن مدت هر سطر، هم خوانش سریع‌تر می‌شود و هم اعوجاج کاهش می‌یابد.»؛ e:3 «اگر مدت هر سطر ۰٫۱ میلی‌ثانیه کم شود»؛ e:23 «مدت هر سطر ۲۹ درصد کم شد» |
| 21 | main:5 | «۳۰ میلی‌تسلا بر متر در ۰٫۱۱۲ میلی‌ثانیه. این سطح درست است» | «در» reads as a rate of change (30 mT/m reached in 0.112 ms), the very quantity of the chapter. «سطح» has not been introduced. | «۳۰ میلی‌تسلا بر متر، به مدت ۰٫۱۱۲ میلی‌ثانیه. سطح زیر نمودار این مستطیل درست است، ولی …» |
| 22 | e:29 | «حد نایکوئیست باید در تندترین بخش رعایت شود» | "The steepest part" of the pulse is the ramp; meant is the flat part, where $k$ changes fastest. | «حد نایکوئیست باید در بخش ثابت پالس رعایت شود، چون $k$ آنجا سریع‌تر از هر جای دیگر تغییر می‌کند» |
| 23 | j:1, j:29, glossary | «جبران جریان» | In a chapter on coil current, eddy current and their compensation (g:52 «پیش‌تأکید آن‌ها را جبران می‌کند») it reads "current compensation". | «**جبران جریان خون** ([flow compensation]{.ltr})»; heading «درس تکمیلی: گشتاور گرادیان و جبران جریان خون» |
| 24 | j:29 | «پالس سوم زمان و سطح بیشتری می‌خواهد. شتاب خون را هم جبران نمی‌کند.» | Third pulse is not larger than the first; the subject of the second sentence is lost, and «هم» suggests that something else is not compensated either. | «بهای این روش، یک پالس اضافی و زمان اکوی طولانی‌تر است. فاز ناشی از شتاب خون نیز صفر نمی‌شود.» |
| 25 | f:30, f:32, f:34, f:42 | «خروجی گرادیان»؛ «خروجی وزن‌دار» | Never defined; reads as the output of the gradient amplifier. | f:32, before the first use: «مقدار $dB/dt$ که گرادیان در بدن می‌سازد، **خروجی گرادیان** نام دارد. در حالت کاری عادی، این خروجی نباید …» |
| 26 | f:38 | «$0.8\times20(1+0.36/0.30)=35.2$» | $0.8$ is here the 80 per cent of the threshold; four lines above it is the weight of left-right. The reader takes it for the weight and the table then applies it twice. | «حد حالت کاری عادی ۸۰ درصد آستانه است: $16(1+0.36/0.30)=35.2$ تسلا بر ثانیه. وزن راستا در ستون خروجی جدول وارد شده است، نه در حد.» |
| 27 | f:59 | «هر برگشت باید زیر هر دو خط باشد» | The figure has THREE lines, and the chosen reversal ($\pm30$) lies ON the machine line. | «هر برگشت باید روی یا زیر خط دستگاه و روی یا زیر خط حد عصب در راستای خود باشد» |
| 28 | f:76 | «پس گرادیان قوی‌تر در مسیر اکوپلنار همیشه خوانش مجاز سریع‌تری نمی‌دهد» | Reads "always gives none". | «پس در مسیر اکوپلنار، گرادیان قوی‌تر لزوماً مدت خوانش مجاز را کم نمی‌کند» |
| 29 | f:67 | «در دستگاه رومیزی، بدن انسانی نیست.» | Reads "the body is not a human one". | «در دستگاه رومیزی انسان قرار نمی‌گیرد.» |
| 30 | f:3 | «بدن بیمار چه می‌بیند؟ … اگر این میدان به اندازه کافی قوی باشد» | Bodies do not see; «این میدان» has two owners; the units of $\pm30$ are missing, and the change happens BETWEEN two lines. | «گرادیان از هر سطر به سطر بعد از $+30$ به $-30$ میلی‌تسلا بر متر می‌رود. این تغییر بر بدن بیمار چه اثری دارد؟» … «طبق قانون فارادی، میدان مغناطیسی متغیر در بافت میدان الکتریکی می‌سازد. اگر میدان الکتریکی به اندازه کافی قوی باشد و …» |
| 31 | c:35, c:40, c:42, c:44, c:48; `ch15-crush.tex` | «سیگنال تازه»؛ «سیگنال تازه پالس»؛ «سهم سیگنال تازه $0.17$» | Nickname in a key idea, a caption and a figure. The term is settled (Ch 12): فروپاشی القای آزاد. The base of $0.17$ is missing. | c:35 «… از مغناطش طولی، مغناطش عرضی تازه‌ای می‌سازد. سیگنال آن **فروپاشی القای آزاد پالس ۱۸۰ درجه** است و اندازه آن $\sin170^\circ=0.17$ سیگنال پالس ۹۰ درجه است.»؛ figure «FID پالس $180^\circ$»؛ c:48 «… و فروپاشی القای آزاد خود پالس ۱۸۰ درجه را حذف می‌کنند» |
| 32 | c:39, c:40 | «مغناطش مطلوب هر دو پالس را می‌بیند»؛ «فقط پالس دوم بر آن اثر می‌گذارد» | Three pulses are in play (180° and two crushers); «پالس دوم» can be the 180° pulse. | «هر دو کراشر بر مغناطش مطلوب اثر می‌گذارند. …»؛ «فقط کراشر دوم بر آن اثر می‌گذارد …» |
| 33 | h:7, h:9 | «تا $143$ دور بر متر، ۳۲ دور لازم است»؛ «دور از مرکز، هر دور تقریباً دایره‌ای …» | «دور» = cycle, turn of the spiral, and "far", in one sentence. | «حلقه» for a turn of the spiral: h:7 «فاصله حلقه‌های مارپیچ باید $1/\mathrm{FOV}$ باشد. تا $143$ دور بر متر، ۳۲ حلقه لازم است»؛ h:9 «در فاصله زیاد از مرکز، هر حلقه تقریباً دایره‌ای به شعاع $k$ است»؛ also h:13, z:144, z:160 «فاصله حلقه‌ها»؛ z:115 «برای پیمودن دایره‌ای با شعاع کوچک» |
| 34 | b:13 | «سیگنال فقط به جمع سطح‌ها تا لحظه ثبت بستگی دارد» | False alone: the signal also depends on the object and on $T_2^{*}$. | «مکان در فضای $k$ فقط به جمع سطح‌ها تا لحظه ثبت بستگی دارد» |
| 35 | b:45 (key idea) | «با جمع سطح همه بخش‌های گرادیان تعیین می‌شود» | Without «علامت» and without a start, the pre-phaser would add to the readout. | «در هر لحظه، مکان در فضای $k$ با جمع سطح همه بخش‌های گرادیان، با علامت آن‌ها و از لحظه برانگیزش، تعیین می‌شود؛ بالاروی‌ها هم جزو آن‌اند.» |
| 36 | g:21 | «تصویر همه داده‌ها را به دو بخش تقسیم می‌کند» | The image divides nothing (garden path: «تصویر همه داده‌ها»). | «ضریب فاز هر سطر را می‌توان به صورت جمع دو بخش نوشت:» |
| 37 | h:33 against `ch15-images.tex` | table columns from right: سطر به سطر … مارپیچی; figure columns from left | The same four paths in opposite order on facing pages. | Reverse the figure: `\foreach \cx/\p/\nm in {99/cart/…, 66/epi/…, 33/radial/…, 0/spiral/…}` |
| 38 | z:39 | «سیم‌پیچ سر فقط ۱۰ سانتی‌متر از بدن را در میدان متغیر قرار می‌دهد» | A length of body is given; the solution uses it as the radius $r$. | «برای یک سیم‌پیچ سر فرض کنید بیشترین میدان متغیر در بدن مانند نقطه‌ای در ۱۰ سانتی‌متری مرکز است.» |
| 39 | z:148 | «پس نرخ تغییر را بیشتر خودالقایی تعیین می‌کند» | Reads "a larger self-inductance determines the rate". Settled word: «القاوری» (also z:55 «با خودالقایی»). | «پس بخش بزرگ‌تر ولتاژ برای غلبه بر القاوری سیم‌پیچ لازم است.»؛ z:55 «با القاوری ۰٫۷ میلی‌هانری» |

## UNCLEAR

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 40 | a:29, a:37; first use b:19 | «هر ضلع $G_p/S$ طول می‌کشد»؛ «بالاروی» | A triangle has three sides and a side has no duration. «بالاروی»، «پایین‌روی»، «بخش ثابت» are used in every lesson and never introduced. | a:29 «بخش صعودی را **بالاروی** ([ramp-up]{.ltr}) و بخش نزولی را **پایین‌روی** ([ramp-down]{.ltr}) می‌نامیم. اگر قله $G_p$ باشد، هر کدام $G_p/S$ طول می‌کشد.»؛ a:37 «میان بالاروی و پایین‌روی یک **بخش ثابت** ([flat top]{.ltr}) می‌آید» |
| 41 | b:3 | «زهره … از دستگاه رومیزی یک جدول زمانی می‌خواهد» | She asks the machine. | «زهره … برای دستگاه رومیزی یک جدول زمانی می‌خواهد» |
| 42 | b:39, g:15 | «$1.3$ گام شبکه»؛ «$0.57$ گام شبکه» | «شبکه» was not named in this chapter; «گام» is also the raster time (b:19) and the blip (e:37). | «$1.3$ برابر فاصله دو نمونه در فضای $k$ ($1/\mathrm{FOV}$)»; the same in g:15 |
| 43 | c:7, c:13, c:55; e:29 | «دو سر وکسل»؛ «در دو سر نزدیک‌ترند»؛ «بر سر اکو چه می‌آید؟» | «سر» is the head of the patient in this chapter. Header «سهم باقی‌مانده» has no whole. | «دو لبه وکسل» (also in `ch15-crush.tex`, c:42)؛ «در دو انتهای سطر»؛ c:55 «اکو چه تغییری می‌کند؟»؛ c:13 «سیگنال، تقسیم بر سیگنال بدون این گرادیان» |
| 44 | d:9 | «$b$ بزرگ‌تر، ثبت کوتاه‌تر و گرادیان قوی‌تر می‌خواهد» | Reads as a list of three things. | «هرچه $b$ بزرگ‌تر باشد، ثبت کوتاه‌تر است و گرادیان قوی‌تری لازم است»؛ d:11 «…، چون با $b$ بزرگ‌تر زمان جمع‌آوری سیگنال کوتاه‌تر است» |
| 45 | d:31, d:44, `ch15-best.tex` | «در جعبه رومیزی»؛ «جعبه با ثبت ۳٫۲ میلی‌ثانیه‌ای …»؛ axis «مدت خوانش» | The box of Ch 13 is not introduced here. The text calls the same time «مدت ثبت». «چهار برابر طولانی‌تر» is a listed trap. | d:31 «سیگنال جعبه آب در دستگاه رومیزی (@sec-ch13) با ثابت زمانی … اگر مدت ثبت را چهار برابر کنیم، …»؛ figure «جعبه آب، $3.2\ \mathrm{ms}$»، axis «مدت ثبت تقسیم بر $T_2^{*}$» |
| 46 | d:42 (caption 15.6) | «نسبت سیگنال به نوفه در مقدار بیشینه ۱ است. تا حدود نصف $T_2^{*}$ سود زیادی … به دست می‌آید» | Says neither the normalization nor the conclusion. | «نسبت سیگنال به نوفه، تقسیم بر بیشینه آن، در برابر مدت ثبت. بیشینه در $T=T_2^{*}$ است، ولی نصف این مدت ۹۱ درصد آن را می‌دهد. خط‌چین، حالت بدون افت سیگنال است.» |
| 47 | e:35 | «زمان نابرابر در بخش‌های مختلف سطر، نوفه را ۱۴ درصد بیشتر از سرعت ثابت می‌کند» | Compares noise with a speed. | «چون مسیر بخش‌های مختلف سطر را با سرعت‌های متفاوت می‌پیماید، نوفه ۱۴ درصد بیشتر از سطری با همان مدت و سرعت ثابت است.» Before it: «این فاصله زمانی با پهنای باند ۲۸۶ کیلوهرتز معادل است.» |
| 48 | e:47 | «در مقایسه با پهنای باند خوانش، … فقط … $42$ هرتز» | The other side of the comparison is not given. | «پهنای باند هر پیکسل در راستای خوانش $286/64=4.5$ کیلوهرتز و در راستای فاز فقط $1/(64T_L)=42$ هرتز است.» |
| 49 | f:14 | «میدان گرادیان از مرکز دستگاه زیاد می‌شود» | Broken; z:102 has it right. | «میدان گرادیان با فاصله از مرکز دستگاه زیاد می‌شود. … فرض می‌کنیم بیشترین مقدار $dB/dt$ در بدن برابر مقدار آن در ۲۰ سانتی‌متری مرکز است» |
| 50 | g:46, g:48 | «نوفه هر نقطه ۲ درصد قله است»؛ «شبیه‌سازی با نوفه ۲ درصد» | Peak of what? In this chapter «قله» is the peak of the gradient. | «انحراف معیار نوفه، ۲ درصد بیشترین مقدار نیم‌رخ است» (both places) |
| 51 | i:35, i:37 | «نیروی مغناطیسی … **نوفه صوتی** می‌سازد. این نیرو با هر برگشت عوض می‌شود و سیم‌پیچ را می‌لرزاند»؛ «تکرار برگشت‌ها هر $2T_L$ یک نوسان می‌سازد» | Effect before cause; «عوض می‌شود» is not "changes sign"; «نوفه» is the noise of the signal everywhere else. | «نیروی مغناطیسی روی سیم‌پیچ گرادیان با هر برگشت تغییر جهت می‌دهد و سیم‌پیچ را می‌لرزاند. این لرزش **صدای گرادیان** ([acoustic noise]{.ltr}) را می‌سازد. هر دو سطر پیاپی یک دوره کامل نوسان است، پس بسامد اصلی صدا …» |
| 52 | i:39 | «دسی‌بل [dB(A)]{.ltr}»؛ «محافظ گوش پیشنهاد می‌کند»؛ «میانگین صدای گوش با محافظ» | Unit twice; "sound of the ear". A safety rule must be plain. | «… میان $82.5$ و $118.4$ [dB(A)]{.ltr} بود … طبق راهنمای بریتانیا، بالای ۸۰ [dB(A)]{.ltr} باید محافظ گوش در اختیار بیمار گذاشته شود و بالای ۸۵ [dB(A)]{.ltr} استفاده از آن الزامی است. میانگین یک‌ساعته صدایی که با محافظ به گوش می‌رسد نباید از ۹۹ [dB(A)]{.ltr} بیشتر شود» (the coordinator checks «باید … گذاشته شود» in the source) |
| 53 | i:41 | «گرادیان مؤثر این خوانش $20.5$» | Undefined; «مؤثر» is already the word of the stimulus duration. | «ریشه میانگین مربع گرادیان ([rms]{.ltr}) در این خوانش $\sqrt{\langle G^2\rangle}=20.5$ میلی‌تسلا بر متر است» |
| 54 | i:60 | «نوفه هم ۲٫۶ برابر ۶۴ خوانش آرام ۲ میلی‌ثانیه‌ای است»؛ «به ۵۹ درصد آغاز آن» | Reads "2.6 times 64 readouts". | «نوفه آن نیز ۲٫۶ برابر نوفه تصویری است که با ۶۴ برانگیزش و خوانش‌های ۲ میلی‌ثانیه‌ای ساخته می‌شود»؛ «به ۵۹ درصد مقدار آن در آغاز خوانش می‌رسد» |

## WISH

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 55 | b:17, b:37–39, f:59, f:63, f:65, e:37–39, i:58 | «ضریب … $100$ و … ۸۰»؛ «را در $72$ و … را در ۴۸»؛ «$23.5$ … ۳۶» | Persian and Latin digits alternate inside one sentence. | A plain number in prose without a formula: Persian digits (۷۲ و ۴۸؛ ۲۳٫۵؛ ۰٫۳۶۶). Latin only inside an expression. |
| 56 | f:38, f:63, h:11, m:27, m:37, z:152, z:175; e:60; a:43 | «با نرخ ۲۰۰»؛ «قله ۳۶»؛ «سطح ۲۰ را امتحان کنید» | A bare number reads as an index («نرخ شماره ۲۰۰»). | First time in each lesson with its unit; in a:43 «سطح $20\ \mathrm{mT\,ms/m}$ را امتحان کنید»; in questions and examples always. |
| 57 | i:3, i:5 | heading «خط‌کش ناراست» | The comparison is good in the paragraph; as a heading it is a picture word, and «ناراست» is "dishonest". | heading «ناخطی بودن گرادیان» |
| 58 | m:31; z:8–9 | «**گام شما.**»؛ «پیش از $A=G_{\max}^2/S$، یا پس از آن» | «گام» has three technical meanings here; the condition does not say which formula goes with which side. | «**نوبت شما.**»؛ «رابطه اول برای $A\le G_{\max}^2/S$، رابطه دوم برای سطح بزرگ‌تر» |

## Verdict on the usual terms

These verdicts rest on my own knowledge of Persian usage; I opened no source.

| Term | Verdict |
|---|---|
| نرخ تغییر گرادیان | Good. Keep «نرخ» for the gradient and «آهنگ» for $dB/dt$, as the chapter does. |
| پالس ذوزنقه‌ای | Good. «شیب ذوزنقه‌ای» is wrong: «شیب» is a slope. |
| تحریک عصبی محیطی | «محیطی» then belongs to the stimulation. It is the NERVE that is peripheral: «تحریک عصب محیطی». Used so in Ch 37, 42, 58; Ch 15, 19, 29, 30, 31, 56 and the glossary have the other form. The heading of f already says «تحریک عصب». |
| گرادیان واهم‌فازساز | Good, and consistent with «واهم‌فازشدگی». |
| گرادیان کراشر | Acceptable as a borrowed word, explained where it is used. Keep. |
| نمونه‌برداری هنگام تغییر گرادیان | Longer than «نمونه‌برداری روی بالاروی», but it also covers the ramp down. Keep. |
| جبران جریان | Usual, but ambiguous in this book; see row 23. |
| میدان همراه | Settled; used correctly. |
| بلیپ | Acceptable; explained once in e:37. It needs a glossary row. |

## Glossary changes

| Row | Now | Proposed |
|---|---|---|
| trapezoidal gradient | شیب ذوزنقه‌ای: «… بالاروی، سطح ثابت و پایین‌روی»; no chapter | **پالس گرادیان ذوزنقه‌ای**: «پالسی با بالاروی، بخش ثابت و پایین‌روی؛ برای سطح‌های بزرگ‌تر از $G_{\max}^2/S$ کوتاه‌ترین شکل ممکن است.» first_chapter 15. («سطح ثابت» collides with the area.) |
| spoiled | اشباع‌شده/خراب‌شده: «نابودکردن عمدی مغناطش …» | Wrong twice: saturation is another process, and nothing is destroyed. English **spoiling**, Persian **واهم‌فازسازی مغناطش باقی‌مانده**: «صفر کردن جمع مغناطش عرضی باقی‌مانده در هر وکسل پیش از برانگیزش بعدی، با پالس گرادیان یا تغییر فاز پالس RF.» For the sequence name in Ch 16: «اکوی گرادیانی با واهم‌فازسازی ([spoiled GRE]{.ltr})». first_chapter 15 or 16 (coordinator). |
| peripheral nerve stimulation | تحریک عصبی محیطی | **تحریک عصب محیطی**: «تحریک ناخواسته عصب‌های محیطی بر اثر میدان الکتریکی‌ای که تغییر سریع گرادیان در بدن می‌سازد.» |
| flow compensation | جبران جریان: «… صفرکردن فاز ناشی از جریان» | **جبران جریان خون**: «طراحی پالس‌های گرادیان به گونه‌ای که گشتاور مرتبه یک صفر شود و سرعت ثابت فازی باقی نگذارد.» |
| gradient moment | «انتگرال زمانی گرادیان؛ گشتاور صفرم …» | True only for order zero. «انتگرال زمانی $G\,t^n$؛ مرتبه صفر، جابه‌جایی در فضای $k$ و مرتبه یک، فاز ناشی از سرعت ثابت را می‌دهد.» |
| crusher gradients | «دو پالس هم‌سطح گرادیان …» | «هم‌سطح» = level with each other. «دو پالس گرادیان با سطح و علامت یکسان، در دو سوی پالس ۱۸۰ درجه، که فروپاشی القای آزاد آن پالس را حذف می‌کنند و اکوی اسپینی را نگه می‌دارند.» |
| gradient nonlinearity | «… تصویر را … کج می‌کند» | «… که مکان نقطه‌های دور از مرکز را در تصویر جابه‌جا می‌کند.» |
| ghost (first_chapter 20) | «… در جهت کدگذاری فازی …» | «در راستای کدگذاری فازی»; first_chapter 15, where it is now taught in bold. |
| acoustic noise | نوفه صوتی; no chapter | **صدای گرادیان**: «صدای ناشی از لرزش سیم‌پیچ گرادیان بر اثر نیروی لورنتس.» first_chapter 15. Also in Ch 30. |
| operating mode | حالت کاری | Keep; add the short names «حالت کاری عادی»، «حالت کاری کنترل‌شده سطح یک». |
| NEW | – | **blip** = بلیپ: «پالس کوتاه گرادیان در راستای فاز که در مسیر اکوپلنار، هنگام برگشت، مسیر را به سطر بعد می‌برد.» 15 |
| NEW | – | **ramp-up / ramp-down** = بالاروی / پایین‌روی, **flat top** = بخش ثابت. 15 |

EPI (first_chapter 13) is printed in bold with its English name again in e:3; density compensation (no chapter, planned for Ch 44) is bold in h:17.

## Print faults

- p20 (e:3 onwards) and p16–p17: figures float away from their text. p19 carries only Figure 15.7, p29 only Figure 15.11, both with more
  than half a page of white.
- p39, answer 15.7: «معادله 15.12 ۳۶٫۳ میلی‌ثانیه می‌دهد» prints two numbers side by side. Write «مدت آن از @eq-ch15-spiraltime برابر ۳۶٫۳
  میلی‌ثانیه است».
- p31 and p41: the citation (Price et al. 2001) breaks over two lines and its brackets end up on the wrong sides; also (MHRA 2026) in
  Table 15.8. Put the citation at the beginning of the sentence or in its own cell line.
- p41: «برای $t_s$ بزرگ، حد به …» is stretched badly because of the long formula after it; also p11 «$2\times0.34+0.28=0.96$» and p39,
  answer 15.6. Move the formulas to displays.
- Table 15.4: «91٪» prints as Latin digits with a Persian sign on the left. Put (٪) into the header «نسبت خروجی به حد (٪)», which also
  names the whole, and leave bare numbers.
- No touching or overlapping cells and no lost characters seen. The three bold rows of Table 15.7 print as three.

## New recurring faults for all writers

1. **An operating state called «حالت عادی» is read "normally".** Name it «حالت کاری عادی».
2. **«مجاز» is a verdict.** A sentence with it names the assumption (radius, weights) and who may change it, also in the bridge and the summary.
3. **«هیچ + noun in -ی»** can be another noun («هیچ بیماری» = no illness, «سری دیگر» = another series): «هیچ‌کس»، «سر دیگری».
4. **«به اندازه X افت می‌کند» is BY X, «به X می‌رسد» is TO X.** With an exponential factor write «… برابر مقدار آغازین».
5. **«کوتاه» of a line of $k$-space:** in time or in $k$? Write «مدت سطر» or «گستره سطر».
6. **«پررنگ / کم‌رنگ» in a grey image** mean dark and light, the opposite of strong and weak signal: «روشن»، «تاریک».
7. **«اندازه تصویر» is size, «تصویر اندازه» is the magnitude image.**
8. **An organ and a preposition are the same word** («سر», also «پشت سر هم»، «سر جای خود»، «دو سر»): in a chapter with a head, use «لبه»، «انتها»، «پیاپی».
9. **One factor with two origins** (0.8 = 80 per cent and 0.8 = weight): say which one stands in the formula.
10. **The answer to a guess box is calculated for the exact case of the question** (row 1: 4 times was asked, 4.4 times was computed).
11. **A table and a figure with the same columns** run in the same direction on paper.

## Nicknames for `outline/picture-words.yml`

```yaml
  - {word: 'سر دوم|دو سر، از نظر شکل', term: 'شبح (ghost)'}
  - {word: 'سیگنال تازه', term: 'فروپاشی القای آزاد پالس ۱۸۰ درجه'}
  - {word: 'خط‌کش ناراست|خط‌کش تصویر', term: 'ناخطی بودن گرادیان'}
  - {word: 'خوانش آرام', term: 'خوانش طولانی با گرادیان ضعیف'}
  - {word: 'بدن[^.؛،]{0,12} می‌بیند|پالس را می‌بیند', term: 'بر … اثر می‌گذارد'}
  - {word: 'شیب ذوزنقه‌ای', term: 'پالس گرادیان ذوزنقه‌ای'}
  - {word: 'اشباع‌شده/خراب‌شده', term: 'واهم‌فازسازی مغناطش باقی‌مانده'}
```

«سقف» (a:47) is a marked comparison in its own paragraph and may stay. I did not run these patterns on the whole book.

## Not checked

- Sources: none opened. The sound limits (i:39), the threshold formula and weights (f:24–34), the volunteer study and the 500 mT/m machine
  (f:71) are judged as Persian only. For the expert: the title of the paper cited for «۱۴ دستگاه» (i:39) says 15 scanners.
- Numbers: I recalculated those whose sentence looked doubtful and most of the answers; not the 20 to 56 per cent of Table 15.5,
  or the simulated spread of 11 ns.
- The sign conventions of the ghost (g:21–30) and of the phases in Figures 15.5 and 15.13.
- The code listings and the reference list were only looked at; other chapters only by searching for terms.
