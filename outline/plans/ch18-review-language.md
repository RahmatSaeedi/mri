# Chapter 18, review "language" (Persian editor)

**Counts:** 57 findings: 14 WRONG, 24 MISLEADING, 15 UNCLEAR, 4 WISH. Then the decisions on words, title, glossary, print faults, recurring faults, nicknames.
Files are `chapters/18/_18-X-*.qmd`, written `a:59` = lesson file a, line 59; `main` = `chapters/18-acceleration-parallel-cs-sms.qmd`.
"Calc" = my own short calculation from numbers printed in the chapter.

## WRONG

**R1** c:3. Now: «نصف سطرها یعنی نصف زمان خوانش، پس نسبت سیگنال به نوفه **دست‌کم** به $1/\sqrt2$ می‌رسد.» Problem: "reaches at least 0.71" promises a lower limit; $g\ge1$ makes 0.71 the UPPER limit. The bold word turns the lesson round. «برعکس است» before it says that the noise doubles. Corrected:
«چنین نیست. … نصف سطرها یعنی نصف زمان خوانش، پس نسبت سیگنال به نوفه **حداکثر** $1/\sqrt2$ برابر مقدار آن در تصویر کامل است، یعنی حدود ۷۱ درصد آن.»

**R2** j:34 (bold). Now: «پس $R\le2.07$. **این حد به آرایه بستگی ندارد.**» Problem: 2.07 is $(7.2/5)^2$, and 7.2 is proportional to $\kappa$, a property of the array. The table of the same lesson (j:67) gives 1.0 to 3.2 for $\kappa$ from 45 to 80 (calc). Only the separation of the points does not enter. Corrected:
«پس $R\le2.07$. **جدا کردن بهتر نقطه‌ها این حد را بزرگ‌تر نمی‌کند**، چون در آن $g=1$ گرفته‌ایم. فقط سیگنال به نوفه بیشتر در تصویر کامل، یعنی $\kappa$ بزرگ‌تر یا وکسل بزرگ‌تر، آن را بالا می‌برد.»

**R3** h:67 (key idea). Now: «آستانه، ضریب‌های کوچک را کوچک‌تر یا صفر می‌کند.» Problem: @eq-ch18-soft lowers EVERY coefficient by $t$, also the large ones; the table of the lesson shows 10 → 9.57. Read alone, the sentence promises that large details are untouched. Corrected:
«آستانه‌گذاری نرم اندازه همه ضریب‌ها را به مقدار $t$ کم می‌کند و ضریب‌های کوچک‌تر از $t$ را صفر می‌کند؛ پس ضریب‌های کوچک نسبت بزرگ‌تری از مقدار خود را از دست می‌دهند.»

**R4** h:67 (key idea). Now: «هم با عددهای کمی نوشته می‌شود». Problem: reads "with quantitative numbers" (کمّی, the subject of the chapter before) or "small numbers". Corrected: «تصویری می‌سازد که با داده سازگار است و در نمایشی مناسب، تعداد ضریب‌های غیرصفر آن کم است.»

**R5** m:4. Now: «فاز، دو سیم‌پیچ هم‌اندازه را از هم جدا می‌کند». Problem: "two coils of the same size"; and the moduli are not equal either: coil 1 has 1 and 0.5, coil 2 has 0.5 and 1. What is equal is the set of moduli of this example and of @fig-ch18-fold. Corrected title: «اثر فاز حساسیت بر ضریب هندسه». m:6: «اندازه حساسیت‌ها همان عددهای @fig-ch18-fold است، ولی فازها فرق دارند.»

**R6** g:45. Now: «خطر آن این است که مانند نوفه به چشم نمی‌آید». Problem: reads "like noise, it cannot be seen" (fault already listed for Ch 6). Corrected: «برخلاف نوفه، این خطا در تصویر آشکار نیست: سیگنال فعالیت مغز در یک برش ممکن است در تصویر برشی دیگر ظاهر شود.»

**R7** g:49. Now: «با یک پالس تحریک». Settled word: «تحریک» is for nerves, «برانگیزش» for magnetization. Together with «این معمولاً شدنی است» it is also a verdict on RF heating (see M3). Corrected: «با یک پالس برانگیزش».

**R8** a:15-19 with diagrams/ch18-fold.tex:6-10. The guess asks «$x_1$ بزرگ‌تر است یا $x_2$؟», and the figure directly above prints $x_1=4$ and $x_2=2$ and both sums. The guess cannot be made. Corrected labels: «نقطه $x_1$»، «نقطه $x_2$»، «سیم‌پیچ ۱: $1\cdot x_1+0.5\cdot x_2=5$»، «سیم‌پیچ ۲: $0.5\cdot x_1+1\cdot x_2=4$».

**R9** f:24 and f:45, tbl-ch18-tiny. Now: «اینجا سطر ۳ را پنهان کرده‌ایم تا جواب را بیازماییم» beside «سطرهای کامل از $-2$ تا $3$ … به کار می‌روند». Problem: the target $k=2$ needs row 3. (1) The reader sees «؟» and cannot write the fourth equation. (2) Row 3 was used to find the weights that then "predict" row 3, so the test proves little. The printed program does the same (`fit=[1,2,3,4]`, k = −1…2). Calc: with one more column, $k=-3$: $d_1=1$, $d_2=1$ (that is $M(-4)=0$, $M(-3)=1$), the targets $-2,-1,0,1$ give (0.25, 0.25, 1, −1) uniquely (determinant 286) and never touch row 3. Corrected caption:
«داده دو سیم‌پیچ. وزن‌ها از سطرهای $-3$ تا $2$ به دست می‌آیند که همه ثبت شده‌اند. سطر ۳ در یافتن وزن‌ها به کار نرفته است؛ پس می‌توان جواب را با مقدار واقعی آن، ۳٫۵، آزمود.» f:45: «با هدف‌های $-2$، $-1$، $0$ و $1$ چهار معادله داریم …». Table and program change too.

**R10** d:32. Now: «به همین دلیل لبه سر در تصویر هادی خوب ماند.» Problem: the picture was calculated by نیلوفر (main:5, j:34). Corrected: «به همین دلیل در تصویر نیلوفر، نوفه نزدیک لبه سر کمتر از وسط آن بود.»

**R11** d:54 (key idea). Now: «ضریب هندسه بیش از هر چیز به فاصله نقطه‌های روی هم افتاده بستگی دارد … پخش کردن حذف در دو راستا و جابه‌جا کردن نمونه‌ها این فاصله را زیاد می‌کند.» Problem: (1) @fig-ch18-distance: at 60 mm, 8 loops give about 4 and 32 loops about 1.1, so the number of loops matters as much. (2) d:50 says that the same shift in the other direction brought nothing. Corrected: «در آرایه‌ای با ۳۲ حلقه یا بیشتر دور سر، ضریب هندسه بیش از هر چیز به فاصله نقطه‌های روی هم افتاده بستگی دارد. … پخش کردن حذف در دو راستا، و جابه‌جا کردن نمونه‌ها در جهت درست، می‌تواند این فاصله را زیاد کند.»

**R12** i:10 (caption). Now: «هر چه اختلاف لکه با اطراف کمتر … باشد، بخش کمتری از اختلاف بازمی‌گردد.» Problem: the curves are flat below 20 per cent, and lowest at 10, not at 5 (data: 60, 58, 63 for 6 mm; 49, 48, 50 for 3 mm). Corrected: «پایین: از لکه کوچک‌تر، یا با نمونه‌های کمتر، بخش کمتری از اختلاف بازمی‌گردد. وقتی اختلاف لکه با اطراف کمتر از حدود ۲۰ درصد باشد، این بخش در هر سه منحنی میان ۴۰ و ۶۳ درصد است.»

**R13** j:36, a:3-5, m:48. Now: «ضخامت پله‌ها را ۱٫۵ میلی‌متر می‌گیرد: ۱۰۰ پله همان ۱۵ سانتی‌متر را می‌پوشاند». Problem: «پله» was introduced as a step of $k$ (a:3 «این راستا ۱۲۰ پله دارد»). A step in $k$ has no thickness in millimetres and covers no centimetres. Chapter 16 says «۱۲۰ بار … یک بار برای هر سطر راستای سوم فضای $k$» and never «پله»; in Ch 6 «پله» is the step of the converter. Corrected a:3: «… ۲۲۴ سطر خوانده می‌شود که همه یک مقدار $k$ در راستای چپ به راست دارند. در این راستا ۱۲۰ مقدار $k$ لازم است، پس ۱۲۰ وارونگی.» j:36: «نیلوفر وکسل را در راستای چپ به راست ۱٫۵ میلی‌متر می‌گیرد. برای همان ۱۵ سانتی‌متر ۱۰۰ مقدار $k$ لازم است و با $R=2$، ۵۰ وارونگی کافی است.» Table rows: «همه ۱۲۰ مقدار $k$، وکسل $1.25\ \mathrm{mm}$»; also j:20, m:48, m:52.

**R14** j:54 against j:60. Now: «پیشنهاد هادی نه به سبب تعداد حلقه‌ها، بلکه به سبب زمان خوانش کنار گذاشته شد.» Problem: Hadi's proposal, as tested in the opening, is $R=4$ left to right; six lines later it fails «به سبب $g$», and j:34 says "both prices together". Corrected: «پیشنهاد هادی در یک راستا به سبب هر دو بها رد شد: $\sqrt R=2$ و $g=1.8$ در مرکز. پخش کردن همان حذف در دو راستا $g$ را به ۱ نزدیک می‌کند، ولی $\sqrt R$ باقی می‌ماند و به‌تنهایی برای رد کردن آن کافی است.»

## MISLEADING

**M1** main:9, d:1, d:61, d:66, z:3. Now: «وسط سر را خراب می‌کند»، «چرا وسط سر خراب می‌شود»، «چرا لبه سر با $R=4$ کمتر از وسط آن آسیب می‌بیند؟» Problem: out of the page, a patient's head is damaged. It is the image that is noisy. Corrected: heading «چرا نوفه در وسط تصویر سر بیشتر است»; main:9, z:3 «… ولی با حذف سه‌چهارم آن‌ها، وسط تصویر سر پر از نوفه می‌شود؟»; d:61 «چرا با $R=4$ نوفه نزدیک لبه سر کمتر از وسط آن زیاد می‌شود؟»; answer label z:71 «**نوفه در وسط تصویر.**»

**M2** main:9, main:11, j:54, z:3. «قابل اعتماد» for an image of a patient. The definition covers noise and misplaced signal, only for MPRAGE; but the question and the summary ask it for BOTH images, and FLAIR ends at 4.8 for white and grey (j:38). Corrected, after main:11: «برای FLAIR همین معیار را برای جفت ضایعه و ماده سفید به کار می‌بریم. این تعریف فقط درباره نوفه و جابه‌جا شدن سیگنال است؛ نمی‌گوید تصویر برای تشخیص کافی است.»

**M3** g:49. Now: «این معمولاً شدنی است.» A promise about RF heating without a limit. Corrected: «در تصویر اکوپلنار، با یک پالس برانگیزش برای هر برش، توان میانگین در آغاز کم است؛ با این حال سه برابر شدن آن را باید در برابر حد SAR بررسی کرد (@sec-ch14-i-sar).»

**M4** i:34. Now: «SENSE با نقشه درست چنین رفتاری ندارد … کنتراست لکه را تغییر نمی‌دهد و فقط نوفه را زیاد می‌کند. ضعف آن در تصویر **دیده می‌شود**.» Problem: reads as "SENSE loses nothing". A spot with 24 per cent contrast disappears in the noise as well; with a wrong map (f:67) or with regularisation (b:48) signal is also moved. Corrected: «SENSE با نقشه درست و بدون منظم‌سازی خطی است: میانگین کنتراست لکه را تغییر نمی‌دهد، ولی نوفه را زیاد می‌کند. لکه کم‌کنتراست ممکن است در این نوفه دیده نشود. تفاوت این است که نوفه زیاد در تصویر پیداست و بیننده را آگاه می‌کند؛ ضعیف شدن لکه در بازسازی غیرخطی نشانه‌ای ندارد.»

**M5** c:43. Now: «$g=1$ یعنی … جدا کردن هیچ نوفه‌ای نمی‌افزاید.» Taken alone: acceleration without noise. Corrected: «$g=1$ یعنی ستون‌ها بر هم عمودند و جدا کردن نقطه‌ها نوفه‌ای بیش از سهم $\sqrt R$ نمی‌افزاید.»

**M6** main:5 and main:9. Now: «تصویر فقط کمی نوفه بیشتر دارد» / «حذف نیمی از سطرها بی‌خطر به نظر می‌رسد». Problem: the noise is 41 per cent higher, and «بی‌خطر» beside a patient is a word of safety. Corrected: «با یکی از هر دو سطر، افزایش نوفه در تصویر به‌سختی به چشم می‌آید.» / «چرا حذف نیمی از سطرها به چشم نمی‌آید، ولی …»

**M7** j:119. Now: «اگر بیمار اکنون پس از سه دقیقه حرکت کند، نیلوفر دو تصویر کامل دارد.» Problem: «کامل» is this chapter's word for "all lines recorded", which is exactly what was given up; and 164 s is «فقط زمان اندازه‌گیری», without the pauses. Corrected: «اگر بیمار پس از سه دقیقه حرکت کند، اندازه‌گیری هر دو تصویر تمام شده است؛ به شرط آنکه پیش از آن حرکت نکرده باشد و فاصله میان توالی‌ها از ۱۶ ثانیه بیشتر نشود.»

**M8** z:7. Now: «پاسخ: نیمی از سطرهای MPRAGE و دو سوم سطرهای FLAIR.» No verb: recorded, or left out? Two thirds and one third are opposite answers. Corrected: «پاسخ: نیمی از سطرهای MPRAGE و دو سوم سطرهای FLAIR را می‌توان ثبت نکرد.» The same everywhere: «می‌توان نگرفت» (main:9, j:54, z:3) is an odd negative that is read as «نمی‌توان گرفت»: write «می‌توان ثبت نکرد».

**M9** j:36. Now: «با ضخامت ۱٫۲۵ میلی‌متر ۱۳۸ ثانیه لازم است و جایی برای FLAIR نمی‌ماند.» 42 s do remain; the reader needs the sum. Corrected: «با وکسل ۱٫۲۵ میلی‌متری، کالیبراسیون و MPRAGE با هم ۱۴۲ ثانیه طول می‌کشند. ۳۸ ثانیه می‌ماند، ولی FLAIR حتی با $R=3$ به ۴۵ ثانیه نیاز دارد.»

**M10** d:38. Now: «۶۴ حلقه در برابر ۳۲ حلقه … فقط ۳ تا ۴ درصد بهتر است … برتری ۱۷ درصد است … برتری ۶۴ کانال … ۲۰ درصد». Per cent of what? Corrected: «در مرکز گوی، با میدان دید ۱۸۰ میلی‌متر، نسبت سیگنال به نوفه با ۶۴ حلقه در شتاب ۳ و ۴ فقط ۳ تا ۴ درصد بیشتر از ۳۲ حلقه است و در شتاب ۵ حدود ۳۷ درصد. در سر ما با شتاب ۴ چپ به راست، این نسبت در مرکز ۱۷ درصد بیشتر است.»

**M11** g:41. Now: «وقتی سطرها نیز یک در میان حذف شدند، این کاهش ۴۱ و ۱۹ درصد بود». Which is which, and is $\sqrt2$ in it? Corrected: «وقتی سطرها نیز یک در میان حذف شدند، کاهش ناشی از $g$ بدون جابه‌جایی ۴۱ درصد و با جابه‌جایی ۱۹ درصد بود. کاهش ناشی از $\sqrt2$ در این عددها نیست.» (Expert: please confirm the last sentence in the source.)

**M12** g:55 (key idea). Now: «با جابه‌جا کردن برش‌ها $g$ نزدیک ۱ می‌ماند». Four paragraphs above, the measured loss is 19 per cent when lines are also skipped. Corrected: «اگر سطری حذف نشود و برش‌ها چند سانتی‌متر فاصله داشته باشند، جابه‌جا کردن تصویر برش‌ها $g$ را به ۱ نزدیک می‌کند.»

**M13** j:107 (key idea). Now: «هر دو را در ۱۶۴ ثانیه می‌دهد». «هر دو» can be the two limits, just named. The condition is also missing. Corrected: «در این مدل، با $\kappa=65$ در مرکز، اندازه‌گیری MPRAGE با $R=2$ و وکسل ۱٫۵ میلی‌متر مکعبی و FLAIR با $R=3$ در ۱۶۴ ثانیه تمام می‌شود.»

**M14** j:3. Now: «FLAIR ضایعه را از بافت‌های دیگر جدا می‌کند.» A statement on diagnosis, and «جدا کردن» is the chapter's word for solving equations. Corrected: «در این مدل، اختلاف سیگنال ضایعه با بافت‌های دیگر در FLAIR بیشتر است.»

**M15** i:30. Now: «در یک ارزیابی با پزشکان متخصص، شتاب حدود ۲ برای برخی توالی‌های دوبعدی مغز پذیرفته شد». Reads as a permission for $R=2$. Corrected: «در یک ارزیابی، پزشکان متخصص کیفیت تصویر برخی توالی‌های دوبعدی مغز را تا شتاب حدود ۲ پذیرفتنی دانستند. این نتیجه برای همان توالی‌ها و همان بازسازی است و توصیه نیست.»

**M16** f:65. Now: «این را آزمودیم. آرایه را … جابه‌جا کردیم و سپس … تصویر گرفتیم». A simulation told as an experiment (fault listed after Ch 26); the direction of the 5 mm is missing. Corrected: «این را در سر عددی شبیه‌سازی کردیم. آرایه را پس از کالیبراسیون ۵ میلی‌متر در راستای … جابه‌جا کردیم و داده $R=4$ را بدون نوفه ساختیم.»

**M17** f:51, f:79. «خطای کل ۹٫۴ درصد» is used two lessons before «خطای کل» is defined (i:7), and has no whole. Corrected at f:51: «خطای کل، یعنی ریشه میانگین مربع اختلاف با تصویر درست تقسیم بر همان کمیت برای خود تصویر، با هسته‌ای که ۲ سطر ثبت‌شده را به کار می‌برد ۹٫۴ درصد و با هسته ۴ سطری ۱۳٫۳ درصد بود.»

**M18** a:33 onward. «خوانش» has two meanings: the number a coil gives (a:22, 33, 43, 49, 62; b:3, 18, 28; c:5, 9; e:17; f:90; z:53) and the settled term for readout (a:5 «نقطه‌های یک خوانش», c:3 «زمان خوانش», g:12, h:63, j:34). In lesson c they stand two lines apart. Corrected: keep «خوانش» for readout; the number is «مقدار سیم‌پیچ»: a:22 «دو مقدار دو معادله می‌دهند»; a:43 «مقدار هر سیم‌پیچ خطایی تصادفی دارد»; c:5 «همان داده سیم‌پیچ‌ها، وقتی نقطه تنهاست، …».

**M19** b:28, b:42, e:27, f:77, j:89. «سطر» is the line of $k$-space, the subject of the chapter, and also the row of a matrix and of a table. b:42 «نوفه همه سطرها مستقل و برابر است» is read as lines of $k$; f:77 «تفاوت دو سطر اول». Corrected: b:42 «نوفه همه سیم‌پیچ‌های ترکیبی مستقل و هم‌واریانس است»; f:77 «تفاوت دو روش با کالیبراسیون قدیمی کم است»; for a matrix always «سطر ماتریس», for a table «ردیف جدول» (also j:116).

**M20** b:44-46, b:24, i:26. «وزن» has five meanings; in b:46 two in one paragraph («با وزن ۱ می‌بیند … به هر سه وزن برابر بدهیم»). Corrected b:44: heading «چه وقت وزن‌دهی نوفه نتیجه را تغییر می‌دهد»; b:46: «سیم‌پیچ سوم در هر دو نقطه حساسیت ۱ دارد، ولی انحراف معیار نوفه آن دو برابر است. با وزن‌دهی بر پایه کوواریانس، نوفه جواب از ۱٫۴۹ به ۱٫۴۸ می‌رسد. اگر نوفه سه سیم‌پیچ را یکسان فرض کنیم، ۱٫۵۱ می‌شود.» i:26: «اثر چهار پیکسل در میان هزاران پیکسل ناچیز است.» Rule: see Decisions.

**M21** h:47. Now: «پیکسل کوچک‌تر، سهم بیشتری از خود را از دست داده است … سرنوشت یک لکه کم‌کنتراست را تعیین می‌کند.» The pixels have one size; «سرنوشت» is on the list of picture words (`check_terms` reports it). Corrected: «پیکسلی که مقدار کمتری دارد، نسبت بزرگ‌تری از مقدار خود را از دست داده است. … در درس بعد، به همین دلیل کنتراست یک لکه کم می‌شود.»

**M22** j:103. Now: «آستانه اول همان‌ها را ضعیف می‌کند». Reads "the first threshold". Corrected: «آستانه‌گذاری، پیش از هر چیز همین اختلاف کوچک را ضعیف می‌کند.»

**M23** e:33 (caption). Now: «بزرگ‌ترین مقدار ویژه (خط پر) در سراسر سر نزدیک ۱». The curve falls to about 0.9 at the centre, and the map is grey there; that is just the place the chapter worries about. Corrected: «بزرگ‌ترین مقدار ویژه (خط پر) در بیشتر سر نزدیک ۱ است و در مرکز به حدود ۰٫۹ می‌رسد.» One sentence in e:35 should say why, or say that it was not examined.

**M24** d:28, answer to the guess. «راستای جلو به عقب بهتر است» is left without its price: a:5 has shown that in MPRAGE lines dropped in that direction save almost no time. Add: «ولی در MPRAGE حذف در این راستا زمان را تقریباً کم نمی‌کند (@sec-ch18-a-fold). پس راستای بهتر برای $g$ همیشه راستای مفید برای زمان نیست.»

## UNCLEAR

**U1** g:20, g:18, m:22, j:62. «برش‌ها را جابه‌جا کنیم»: nobody moves a slice; its image is shifted. Corrected heading: «جابه‌جا کردن تصویر برش‌ها»; g:20 «اگر تصویر هر برش را در میدان دید به اندازه‌ای متفاوت جابه‌جا کنیم، …».

**U2** g:31. «فاز پس از سه سطر به جای نخست برمی‌گردد. پس پالس‌ها را به ترتیب ۱، ۱ و منفی ۲ می‌گذارند». «به جای نخست» = "instead of the first"; «پالس» is the RF pulse in this lesson; the list prints «۱،۱». Corrected: «پس از سه سطر، فاز یک دور کامل شده است. بنابراین مساحت گرادیان‌های کوتاه را به ترتیب یک واحد، یک واحد و دو واحد با علامت منفی می‌گیرند تا …». m:42: «گرادیان کوتاه سوم، که مساحت آن دو برابر و منفی است، چقدر طول می‌کشد؟»

**U3** g:51. «از معیار طراحی ۲ میکروتسلا می‌گذرد» (listed trap: exceeds or passes). «۴۰ برش در جفت‌های هم‌زمان» is not explained. Corrected: «اگر در همان $T_R$ به جای ۲۰ برش، ۴۰ برش را دو به دو هم‌زمان برانگیزیم، این مقدار ۲٫۵۸ میکروتسلا می‌شود که از معیار طراحی ما، ۲ میکروتسلا، بیشتر است.»

**U4** g:12. «نوفه یک بار وارد می‌شود، نه سه بار» does not explain: in separate slices the noise also enters once per slice. Corrected: «انحراف معیار نوفه این خوانش مشترک همان مقدار خوانش یک برش تنهاست، و سیگنال هر برش هم کم نشده است.»

**U5** g:16. «سیگنال از ۰٫۹۴ به ۰٫۶۵ می‌رسد … بازده … از ۰٫۴۹ به ۰٫۵۹». No unit or whole. Corrected: «سیگنال از ۰٫۹۴ به ۰٫۶۵ مغناطش تعادلی می‌رسد. اگر آن را بر ریشه دوم $T_R$ بر حسب ثانیه تقسیم کنیم، از ۰٫۴۹ به ۰٫۵۹ می‌رسد: …».

**U6** g:60. «پاسخ پرسش حدس چیست؟» is not a question that can be read alone. Corrected: «سه برش هم‌زمان با $T_R$ ثابت و $g=1$ خوانده می‌شوند. نسبت سیگنال به نوفه هر برش چند برابر حالتی است که جداگانه خوانده شود، و چرا؟»

**U7** e:1, e:3. «حساسیت‌ها از کجا می‌آیند؟» asks for physics (the field of the loop); the lesson measures. «سر هر بیمار جای دیگری از آرایه است» is broken. Corrected: «نقشه حساسیت را چگونه به دست می‌آورند؟»; «سر هر بیمار جای متفاوتی درون آرایه دارد».

**U8** e:17. «چه برداری در هر پیکسل **ثابت می‌ماند**؟» constant under what? «تصویر قائم می‌کند» breaks the term, and «تصویر» is the image everywhere else. Corrected: «راه سوم هم از سطرهای کالیبراسیون استفاده می‌کند، ولی از پرسش دیگری آغاز می‌شود: کدام بردار با ضرب در ماتریسی که از داده ساخته‌ایم تغییر نمی‌کند؟ … ماتریسی می‌سازیم که تصویر قائم (projection) هر بردار روی راستای $\mathbf v$ را می‌دهد:». e:29: «گرفتن تصویر قائم پنجره روی آن زیرفضا …».

**U9** e:29. «فقط ۶۲ مقدار منفرد بزرگ است» = "only 62 singular values, is large". «هر پنجره درست در زیرفضای …» is exact only without noise and cut-off. Corrected: «از ۲۸۸ مقدار منفرد فقط ۶۲ تا بزرگ‌اند. … هر پنجره، جز نوفه، در زیرفضای همین ۶۲ راستا قرار دارد.»

**U10** e:35. «دست‌کم ۹۹٫۹۹ درصد … هم‌راستا بودند». A percentage of alignment is not defined. Corrected: «اندازه ضرب داخلی بردار ویژه با حساسیت مدل، هر دو با طول ۱، در نیمی از نقطه‌ها دست‌کم ۰٫۹۹۹۹ و در ۹۵ درصد آن‌ها دست‌کم ۰٫۹۹۸ بود.»

**U11** e:46 (key idea). «برداری است که شرط سازگاری داده آن را ثابت نگه می‌دارد» cannot be understood alone. Corrected: «روش ESPIRiT از سطرهای کالیبراسیون برای هر نقطه یک ماتریس می‌سازد. بردار ویژه آن با مقدار ویژه ۱، نسبت حساسیت سیم‌پیچ‌ها در آن نقطه است.» e:58: «از سطرهای کالیبراسیون می‌توان بدون نقشه حساسیت هم سطرهای ثبت‌نشده را ساخت.»

**U12** h:3. «یک گیرنده داریم و فقط بخشی از نمونه‌ها را.» has no verb for its second half; «مگر اینکه …» stands as a sentence. Corrected: «یک گیرنده داریم و فقط بخشی از نمونه‌ها ثبت شده است. تعداد معادله‌ها از مجهول‌ها کمتر است، پس بی‌نهایت جواب وجود دارد، مگر اینکه درباره تصویر چیزی از پیش بدانیم.»

**U13** h:15. «این تفاوت را **ناهمدوسی** می‌نامند». The difference is not the incoherence; and a reader of Ch 9 knows «همدوسی» as a property of spins. Corrected: «اگر خطای زیرنمونه‌برداری به جای چند نسخه بلند، در همه جا پراکنده و کم‌دامنه باشد، آن را **ناهمدوس** می‌نامند و این ویژگی الگوی نمونه‌برداری **ناهمدوسی** ([incoherence]{.ltr}) است. این واژه اینجا به همدوسی اسپین‌ها (@sec-ch09) مربوط نیست.»

**U14** c:47 (key idea). «$\sqrt R$ از کمتر اندازه گرفتن می‌آید … $g\ge1$ از شباهت … می‌آید» hides the relation («از … می‌آید» is a listed fault). Corrected: «با عامل شتاب $R$، نسبت سیگنال به نوفه بر $g\sqrt R$ تقسیم می‌شود. $\sqrt R$ نتیجه زمان خوانش کوتاه‌تر و در همه نقطه‌ها یکسان است. $g\ge1$ نتیجه شباهت حساسیت‌ها در نقطه‌های روی هم افتاده است و از نقطه‌ای به نقطه دیگر فرق می‌کند.»

**U15** i:24 and z:76. One lesson says «۴۲ درصد از اختلاف لکه از دست رفته» ($1-14/24$), its answer says 0.57 comes back ($14/24.5$): 42 + 57 ≠ 100. Choose one whole. Corrected z:76: «$14/24=0.58$ اختلافی که در تصویر کامل دیده می‌شود.»

## WISH

**S1** Headings without the word a reader looks up: g:1 «چند برش با هم» → «تصویربرداری چندبرشی هم‌زمان (SMS)»; i:1 «تصویر تمیز، تصویر درست نیست» (reads "a clean image is wrong") → «نوفه کم، نشانه درستی تصویر نیست»; j:1 and ch18-map.tex:7 «برنامه‌ای که پیش از سه دقیقه نتیجه می‌دهد» → «برنامه کوتاه‌شده معاینه سر»; j:65 «این پاسخ چقدر محکم است» → «پاسخ به کدام فرض‌ها بستگی دارد».

**S2** Short false readings: d:30, j:82 «به سرعت زیاد/بزرگ می‌شود» → «تندتر و تندتر بزرگ می‌شود»; j:82 «بالای ۷۰ میلی‌متر» → «برای فاصله بیشتر از ۷۰ میلی‌متر»; j:84 «پوشش» (shield in this book) → «ناحیه تصویر»; j:93 and header j:95 «لوله‌های سفید و خاکستری» → «لوله‌های ماده سفید و ماده خاکستری»; k:21 «جزئی را بسازند» ("partial") → «یک جزء را بسازند»; h:63 «زمانی کم نمی‌کند» → «زمان را کم نمی‌کند»; a:49 «دستگاه بدحالت» → «دستگاه معادله‌های بدحالت»; d:46 «در هر ردیف دوم» → «در ردیف‌ها یک در میان»; c:41 «نقطه وسط سه‌تایی» → «نقطه وسط در مثال سه نقطه».

**S3** k:3, k:9, k:15. «روش‌های این فصل آزمایشگاهی نیستند» → «بخشی از روش‌های این فصل در محصول‌های بازار هست»; «کبد، ناتوانی در حبس نفس» (reads as a disease) → «کبد، برای کسی که نمی‌تواند نفس را نگه دارد»; «حجم مغز تقریباً یکسان ماند» → «حجم اندازه‌گیری‌شده مغز تقریباً یکسان بود»; «مغزهای طبیعی درباره یک ضایعه کوچک چیزی نمی‌گویند» → «معاینه‌های بدون ضایعه نشان نمی‌دهند که یک ضایعه کوچک دیده می‌شود یا نه».

**S4** a:11, a:53. After «میدان دید را نصف می‌کند», «نصف میدان دید» has two values. Say once: «در این فصل، میدان دید یا FOV همیشه میدان دید تصویر کامل است.»

## Decisions on the words

| Word | Decision | Reason |
|---|---|---|
| عامل شتاب | **keep**, always with «شتاب» | used in Ch 18 and 74. «عامل» alone is a contrast agent (Ch 16), so b:64 «نوفه دو عامل دارد» → «نوفه به دو سبب زیاد می‌شود». Ch 46 «فاکتور شتاب», Ch 73 «ضریب شتاب» change later |
| ضریب هندسه | **keep** | already in Ch 34 and 46; say once that it multiplies the noise |
| تصویربرداری موازی / ارسال موازی | **keep both** | one is several receivers, the other several transmitters. Add one sentence at a:39: «در ارسال موازی (@sec-ch33) چند کانال فرستنده داریم؛ اینجا چند گیرنده.» |
| سطرهای کالیبراسیون | **keep** | exact; not «خط» |
| هسته درون‌یابی | **keep, never «هسته» alone** in the first sentence of a paragraph | «هسته» is the atomic nucleus in this book: f:51 «هسته بزرگ‌تر» → «هسته درون‌یابی بزرگ‌تر» |
| نقشه حساسیت | **keep** | used in Ch 3, 6, 34 |
| آلیاسینگ / آلیاسینگ کنترل‌شده | **keep** | decision after Ch 4; CAIPIRINHA is a shift of the copies, not a removal: say so once |
| روی هم افتادن / تاخوردگی / گشودن | points «روی هم می‌افتند»; the image is «تاخورده»; the operation is «جدا کردن نقطه‌ها» | three words for three things, and the chapter keeps them apart. «گشودن» only stands in the glossary: remove it there |
| نشت میان برش‌ها | **keep** | clear, and different from «تداخل برش‌ها» (Ch 14); one half-sentence should say so |
| حس‌گری فشرده | **keep** | settled in 7 chapters |
| تنک / تنکی | **keep** | the technical word of mathematics; first use needs «یعنی بیشتر مقدارهای آن صفر است» (there) |
| ناهمدوسی | **keep, with a warning** (U13) | same word as Ch 9, another object. Spelling «ناهمدوس», not «ناهم‌دوس» |
| موجک | **keep** | plural «موجک‌ها», never «موجک (wavelet)ها» |
| آستانه‌گذاری نرم | **keep**; «آستانه» is the number, «آستانه‌گذاری» the operation | «آستانه را اعمال کنید» and «آستانه … ضعیف می‌کند» mix them |
| روش تکرار ساختگی | **change to «روش تکرار شبیه‌سازی‌شده»** | «ساختگی» is "faked", in a chapter on trust and beside «بیمار داستان ساختگی است» (z:147). «نوفه ساختگی» → «نوفه شبیه‌سازی‌شده» |
| زیرنمونه‌برداری پس از ثبت / هنگام ثبت | **change the first to «زیرنمونه‌برداری پس از ثبت کامل»**, keep the second | after recording nothing is sampled any more; «کامل» says that a complete set existed. i:41 title «حذف سطر هنگام اندازه‌گیری» → «ثبت نکردن سطرها در خود اندازه‌گیری» |
| وزن | sensitivity: «حساسیت» («وزن» once, at a:13, as explanation); least squares: «وزن‌دهی نوفه»; GRAPPA: «وزن‌های درون‌یابی»; $\beta$: «ضریب منظم‌سازی» | no body weight is used in this chapter, so the rule of Ch 33 does not forbid the word; five meanings do |
| کانال / حلقه / سیم‌پیچ | Ch 34 rule: «حلقه» = part of the array (geometry, $g$, number of loops), «کانال» = path of the data (GRAPPA, compression, raw data); «سیم‌پیچ» in the small examples a to c | say it once at a:13: «هر حلقه آرایه یک سیم‌پیچ است و سیگنال آن در یک کانال ثبت می‌شود.» d:38 jumps from «۶۴ حلقه» to «۶۴ کانال» |
| کدگذاری فاز (h:63, z:41) | «کدگذاری فازی» | glossary, Ch 13 |
| سرعت تغییر گرادیان (m:24) | «نرخ تغییر گرادیان» | Ch 13 |
| سیگنال به نوفه (c:56, g:41, j:91, z:12) | «نسبت سیگنال به نوفه» | the ratio needs its name |
| مقادیر، ضرایب | «مقدارها»، «ضریب‌ها» | both forms stand side by side (h:59) |

## The title

Now three lines in print, with a list, a slash and brackets, and «چندبرشی هم‌زمان» without its noun. It names tools, not what is learned.
Proposed: **«شتاب‌دهی: کوتاه کردن زمان تصویربرداری و بهای آن»** (one line; covers skipped lines, slices together and compressed sensing; the "price" is the thread of the chapter).
Second choice: «تصویربرداری سریع‌تر با چند گیرنده و نمونه‌های کمتر» (leaves out SMS). `outline/chapters.yml` changes, and Ch 44 line 17 quotes the old title.

## Glossary (rows with first_chapter 18)

| Line, term | Verdict | New note, ready to paste |
|---|---|---|
| 25 parallel imaging | translated phrase | استفاده از تفاوت حساسیت چند گیرنده برای جبران سطرهایی از فضای $k$ که ثبت نشده‌اند. |
| 26 compressed sensing | spelling; third condition missing | بازسازی غیرخطی تصویری که در نمایشی مناسب تنک است، از نمونه‌های کم با خطای زیرنمونه‌برداری ناهمدوس. |
| 115 soft-thresholding | «عملگر مجاورت نرم اول» unreadable; «نرم» is read as "soft" and as "norm" in one row | کم کردن اندازه هر عدد به مقدار آستانه، و صفر کردن عددهایی که اندازه آن‌ها از آستانه کمتر است. |
| 120 wavelet | «زمان–بسامد» does not fit an image | تابعی کوتاه که در جاها و اندازه‌های گوناگون به کار می‌رود؛ بیشتر ضریب‌های موجکی یک تصویر نزدیک صفرند. |
| 193 acceleration factor | **wrong**: the ratio is upside down («نسبت … گرفته‌شده به … کامل» is $1/R$) | نسبت تعداد سطرهای تصویر کامل به تعداد سطرهای ثبت‌شده؛ نماد آن $R$ است. |
| 221 undersampling | «برداشت» | ثبت نمونه‌هایی کمتر از تعدادی که شرط نایکوئیست برای میدان دید لازم دارد. |
| 234 incoherence | «پراکندگی شبه‌نوفه‌ای آرتیفکت» unreadable | ویژگی الگویی از نمونه‌برداری که خطای نمونه‌های ثبت‌نشده را در همه تصویر پراکنده و کم‌دامنه می‌کند، نه به صورت چند نسخه بلند. |
| 243 SENSE | «گشودن», «حوزه» | تصویربرداری موازی که نقطه‌های روی هم افتاده را در خود تصویر، با نقشه حساسیت، از هم جدا می‌کند. |
| 244 GRAPPA | too short | تصویربرداری موازی که سطرهای ثبت‌نشده فضای $k$ را از سطرهای همسایه همه کانال‌ها می‌سازد؛ وزن‌ها از سطرهای کالیبراسیون به دست می‌آیند. |
| 245 sensitivity map | no phase, no value | حساسیت مختلط (اندازه و فاز) یک سیم‌پیچ گیرنده در هر نقطه تصویر. |
| 249 sparsity | «پایه مناسب» is linear algebra; an adjective row is missing | ویژگی سیگنال یا تصویری که در نمایشی مناسب، بیشتر ضریب‌های آن صفر یا نزدیک صفر است. New row: sparse, تنک. |
| 830 geometry factor | good; add the limit | … در بازسازی خطی؛ هرگز از ۱ کمتر نیست. |
| 831, 832, 833, 834, 835, 839 | good | 833: «یافتن **نسبت** حساسیت سیم‌پیچ‌ها در هر نقطه …»; 834: «جابه‌جا کردن نمونه‌ها یا **تصویر** برش‌ها …» |
| 836 pseudo multiple replica | rename | روش تکرار شبیه‌سازی‌شده: افزودن نوفه شبیه‌سازی‌شده با کوواریانس اندازه‌گیری‌شده و تکرار بازسازی، برای یافتن انحراف معیار نوفه هر پیکسل. |
| 837 retrospective | rename | زیرنمونه‌برداری پس از ثبت کامل: حذف بخشی از سطرهای یک اندازه‌گیری کامل در رایانه، برای آزمودن بازسازی. |
| 838 prospective | the note has no verb and can be read "a real measurement of only …" | اندازه‌گیری‌ای که در آن فقط بخشی از سطرها ثبت می‌شود و زمان واقعاً کوتاه‌تر است. |
| 214 simultaneous multi-slice (no first_chapter; bold in g:3) | word order: «هم‌زمان چندبرشی» | تصویربرداری چندبرشی هم‌زمان; ordinary imaging of many slices is «چندبرشی», this one is also «هم‌زمان». Ch 14, 38, 44, 74 follow. Set first_chapter where it is first bold |

## Print faults

1. Number and Latin unit change places in right-to-left lines: tbl-ch18-mprage and its rows print «mm 1.25», tbl-ch18-protocol «mm³ 1.5», tbl-ch18-firm header «mm 1.5», tbl-ch18-data «cm 10.5». Write `$1.25\ \mathrm{mm}$`.
2. h:51 prints «موجک (wavelet)ها»: move the plural before the bracket.
3. Captions with several pictures do not begin with «راست:» (angle, eigen, slices, spikes); in eigen the right-hand map is explained last.
4. tbl-ch18-g and tbl-ch18-slices: «۶۴ حلقه: بیشینه» touches the left margin; in tbl-ch18-slices «بیشینه» stands twice without saying of which case. Write «بیشینه، بدون جابه‌جایی».
5. fig-ch18-answer: «GRE» in the drawing, «اکوی گرادیانی» in table and text; the red dashed line crosses the label $T_2$.
6. fig-ch18-spikes has no label on the vertical axis (مقدار پیکسل).
7. c:29-35: the sentence breaks at a lone «پس» before the equation and goes on with «که $\theta$ …». Finish it before the equation: «پس $g$ برابر است با نسبت طول کل ستون به طول بخش عمود آن:»
8. z:147 «از چند مقاله فقط چکیده را خوانده‌ایم» and k:3 «که خود آن‌ها را خوانده‌ایم»: notes on how a source was read do not belong in print (writer's brief). The coordinator decides where the honest information goes.
9. b:24 (printed p. 11): two formulas inside the sentence stretch the line. Set them as a display.
10. Printed pages 29 and 30 (a guess box, then a figure alone) leave more than half of a page empty.

## NEW recurring faults, for all writers

- «دست‌کم» and «حداکثر» with a value that FALLS: "at least a loss of" is «حداکثر» for what remains. Name the quantity, then choose the word.
- «هیچ … نمی‌افزاید»، «فقط …» in a chapter on savings are read as promises: say which other loss remains.
- A damaged or noisy IMAGE of the head is not a damaged head: «تصویر سر», in headings and questions too.
- An omitted thing needs its verb: «نیمی از سطرها» is read as recorded or as left out.
- A bold "does not depend on X" is tested against the table that varies X.
- A figure above a guess box must not carry the answer in its labels.
- A test value must not be used to find the coefficients that predict it.
- A step of $k$ has no thickness; a voxel has. A slice is not moved; its image is shifted.
- «عددهای کمی»، «ضریب کمی»: after Ch 17 always «تعداد کمی …» or «کمّی».

## Nicknames for `picture-words.yml`

- {word: 'وسط سر (?:را )?خراب', term: 'نوفه در وسط تصویر سر زیاد می‌شود'}
- {word: 'لبه سر[^.؟]{0,20}آسیب', term: 'نوفه نزدیک لبه سر'}
- {word: 'پیکسل کوچک‌تر', term: 'پیکسلی با مقدار کمتر'}
- {word: 'ضخامت پله', term: 'اندازه وکسل در راستای …'}
- {word: 'لوله‌های سفید', term: 'لوله‌های ماده سفید'}
- {word: 'تکرار ساختگی|نوفه(?:‌ای)? ساختگی', term: 'تکرار شبیه‌سازی‌شده؛ نوفه شبیه‌سازی‌شده'}
- {word: 'خبر تازه', term: 'اطلاعات مستقل'} (f:3)
- {word: 'نتیجه را نجات می‌دهد', term: 'خطا را کم می‌کند'} (f:77)
- {word: 'جای نقطه‌ها را از هم نمی‌شناسند', term: 'نسبت حساسیت آن‌ها در همه نقطه‌ها یکسان است'} (j:91)

Run each on the whole book first; I did not.

## Not checked

- No source was opened: the figures quoted from papers and from the FDA documents (d:38, g:41, i:30, i:42, k) are judged only as sentences.
- Numbers of the simulations ($g$ maps, table of the spot, errors of GRAPPA) were not recalculated. By hand I checked the small examples of lessons a, b, c, the GRAPPA example, the times and ratios of lesson j that I quote, and exercise 6.
- All pages of the chapter (images p08 to p49) and the source were read; the front matter (p01 to p07) and the web edition were not.
- The student's report for this chapter exists; I did not open it.
