# Chapter 6: review of the Persian editor

**Counts:** WRONG 13, MISLEADING 25, UNCLEAR 18, WISH 4 (60 rows). Then 18 glossary rows, 4 print notes, 9 recurring faults.

Files are named by their letter: `a` = `chapters/06/_06-a-readings.qmd` … `m` = `_06-m-examples.qmd`, `z` = `_06-z-closing.qmd`, `0` = `chapters/06-probability-noise-estimation.qmd`; the number is the line. «p. 12» is the printed page number.

## WRONG (the sentence says something false)

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| W1 | d:38 | «مقاومت همان نوفه حرارتی را دارد، ولی مانند سیم‌پیچ موج‌های بیرون را دریافت نمی‌کند.» | Reads "like the coil, it does not receive outside waves": the opposite of the experiment. | «مقاومت همان نوفه حرارتی را دارد، ولی برخلاف سیم‌پیچ، موج‌های بیرون را دریافت نمی‌کند.» |
| W2 | j:37 | ویژگی آزمون: «سهم قطعه‌های خشکی که به درستی اعلام نمی‌شوند» | Reads "dry parts that are NOT correctly announced", which is one minus the specificity. The glossary row has the same definition without a whole (G1). | «**ویژگی آزمون** ([test specificity]{.ltr}): نسبت تعداد قطعه‌های خشکی که آزمون برای آن‌ها «آب هست» اعلام نمی‌کند، به تعداد همه قطعه‌های خشک.» |
| W3 | j:82 | «آنگاه قطعه با اطمینان بسیار، ترک ۴ میکرولیتری نداشت. ولی «خشک» هم نبود.» | Says that the part was not dry. Meant: the test does not prove that it is dry. | «آنگاه با اطمینان بسیار می‌گفتیم که قطعه ترک ۴ میکرولیتری ندارد. ولی این به معنای خشک بودن قطعه نیست.» |
| W4 | f:39 | «خطای بزرگ ۰٫۳۲ در هشت کانال از آنجاست که زمینه، جمع ۱۶ مجذور است و میانگین آن به $3.9\,\sigma$ می‌رسد» | 0.32 is the ratio to the true value; the error is 68 per cent. The mean $3.9\,\sigma$ belongs to the root of the sum, not to the sum. | «در تصویر هشت کاناله، روش میانگین زمینه فقط ۰٫۳۲ مقدار درست را می‌دهد. دلیل آن این است که هر پیکسل زمینه، ریشه جمع ۱۶ مجذور است و میانگین آن به $3.9\,\sigma$ می‌رسد، در حالی که این روش $1.25\,\sigma$ را فرض می‌کند.» |
| W5 | z:106 (2) | «مؤلفه عمود، وتر مثلث قائم‌الزاویه‌ای را می‌سازد که از ضلع $A$ بلندتر است» | The perpendicular component is a leg, not the hypotenuse. | «سیگنال $A$ و مؤلفه عمود نوفه دو ضلع زاویه قائمه یک مثلث‌اند و اندازه، وتر آن است. وتر از ضلع $A$ بلندتر است، چه مؤلفه عمود مثبت باشد و چه منفی.» |
| W6 | g:7, g:14 | «نوفه هر کانال ۱۰ واحد است» … «نوفه آن، طبق …: 100، 80، 64» | One word, two quantities seven lines apart: first the standard deviation, then the variance. As written, the noise falls from 10 to 64. | g:7 «انحراف معیار نوفه هر کانال ۱۰ واحد است، یعنی واریانس آن ۱۰۰.» g:14 «**واریانس** نوفه آن، طبق @eq-ch06-sum:» |
| W7 | h:5 | «در **تخمین** ([estimation]{.ltr})، که در این فصل آن را بیشتر **برآورد** می‌نامیم، …» | Against the settled word and against the new title («تخمین» only for a rough guess). It teaches two names for one thing, and «بیشتر» promises both. | «پس میانگین، پاسخ مناسبی نیست. **برآورد** ([estimation]{.ltr}) یعنی حساب کردن مقداری برای یک کمیت نامعلوم از داده‌های دارای نوفه؛ خود آن مقدار را هم برآورد می‌نامیم. قاعده این حساب **برآوردگر** ([estimator]{.ltr}) نام دارد.» |
| W8 | i:5 | «سیگنالی را که در چنین زمانی خوانده می‌شود **اکو** می‌نامیم» | An echo is not any signal read some time after the pulse; Ch 12 defines it by rephasing. | «در هر تکرار، پالس‌های بعدی مغناطش عرضی را در دو زمان معین دوباره هم‌فاز می‌کنند. سیگنالی که در چنین زمانی به بیشینه بازمی‌گردد **اکو** نام دارد (@sec-ch12).» |
| W9 | k:27 (key idea) | «فیلتر خطی، نوفه هر پیکسل را کم می‌کند و در عوض …» | False in general: a sharpening filter is linear and increases the noise. | «فیلتر هموارکننده، مانند پنجره هَن، نوفه هر پیکسل را کم می‌کند، ولی نوفه پیکسل‌های همسایه را به هم وابسته می‌کند. نوفه میانگین یک ناحیه بزرگ تقریباً تغییر نمی‌کند.» |
| W10 | m:34 | «این سیگنال بسیار کمتر از نوفه است … پس کمترین مربعات واپاشی را کندتر می‌بیند» | The line above gives $A/\sigma=0.6$: less, not "much less". «می‌بیند» is a picture verb. | «این سیگنال از انحراف معیار نوفه کمتر است. … پس برازش کمترین مربعات، واپاشی را کندتر از مقدار درست نشان می‌دهد.» |
| W11 | d:28 | «هر چه گرما بسازد، نوفه هم می‌سازد» | Reads "the more heat it makes, the more noise" or "whatever makes heat". Thermal noise is there without any dissipated power. | «هر جسمی که بتواند انرژی الکتریکی را به گرما تبدیل کند، در دمای بالاتر از صفر مطلق نوفه حرارتی هم دارد، حتی وقتی جریانی از بیرون به آن نمی‌دهیم.» |
| W12 | b:62 | «احتمال آنکه بیش از $4\sigma$ شود حدود یک‌پنجم مقدار گاوسی است» | Exact value for 12 uniform errors, two sides: $2(2^{12}-12)/12!=1.7\times10^{-5}$, that is 0.27 of the Gaussian $6.3\times10^{-5}$. A simulation of a million has only about 17 such events, so it cannot decide this. Also «۱۲ خطای یکنواخت» reads as constant errors. | «جمع ۱۲ خطا با توزیع یکنواخت، در مرکز بسیار نزدیک به گاوسی است. ولی احتمال آنکه فاصله آن از میانگین بیش از $4\sigma$ شود، حدود یک‌چهارم مقدار گاوسی است.» (and delete the bracket on the simulation) |
| W13 | z:126 | «صد برابر پیکسل، آستانه را فقط ۲۳ درصد بالا می‌برد» | $\sqrt{\ln10^6/\ln10^4}=\sqrt{1.5}=1.225$: 22 per cent; 23 comes from the rounded 5.3/4.3. The start reads as "a hundred times a pixel". | «اگر تعداد پیکسل‌ها صد برابر شود، آستانه فقط ۲۲ درصد بالا می‌رود.» |

## MISLEADING (a careful reader can take it the wrong way)

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| M1 | g:11 (guess) | «کدام ضریب نوفه را کمتر می‌کند: ۱ یا ۰٫۶؟» | «ضریب نوفه» is this chapter's term for the noise factor (d:74). Reads "which noise factor reduces it". | «با کدام ضریب، نوفه حاصل کمتر می‌شود: ۱ یا ۰٫۶؟» |
| M2 | g:24 | «برای همین بهبود با تکرار، ۵۶ درصد زمان بیشتر لازم بود.» | «برای همین» is read "therefore" (so used in b:11, d:28, z:124). | «اگر می‌خواستیم با تکرار به همین بهبود برسیم، زمان آزمایش ۵۶ درصد بیشتر می‌شد.» |
| M3 | e:25 | «پس زمینه تصویر همان است که از نوفه انتظار داریم. به آب نیازی نیست.» | «پس زمینه» is read as one word, "background". The second sentence has lost its subject. | «بنابراین میانگین زمینه همان است که از نوفه انتظار داریم. برای توضیح آن لازم نیست فرض کنیم آبی در قطعه هست.» |
| M4 | f:39 | «فقط روش تفاضل در هر چهار وضعیت خطای چند درصدی دارد.» | Reads "only the difference method has an error". | «روش تفاضل تنها روشی است که خطای آن در هر چهار وضعیت از ۵ درصد کمتر است.» |
| M5 | a:13, a:19, a:25, a:57; z:102 | «فاصله هر خوانش از میانگین: $3,-12,\dots$»، «جمع این فاصله‌ها همیشه صفر است» | A distance is not negative and distances do not add to zero (rule after Ch 8). The usual word is «انحراف», and it explains the name «انحراف معیار». | a:13 «اختلاف هر خوانش با میانگین را **انحراف** آن خوانش از میانگین می‌نامیم:»; a:19 «جمع انحراف‌ها همیشه صفر است، پس میانگین آن‌ها چیزی درباره پراکندگی نمی‌گوید.»; a:57 «… یعنی ریشه دوم میانگین مجذور انحراف‌ها …». Same change in a:25, a:63, z:102. «فاصله» stays for the size («بیش از $3\sigma$ فاصله»). |
| M6 | a:33 (caption), b:67 (key idea) | «در فاصله یک انحراف معیار از میانگین‌اند»، «در فاصله $\sigma$ از میانگین‌اند» | Reads "at exactly that distance". | «حدود دوسوم خوانش‌ها کمتر از یک انحراف معیار با میانگین اختلاف دارند»; «اختلاف ۶۸ درصد خوانش‌ها با میانگین کمتر از $\sigma$ است» |
| M7 | b:67 (key idea) | «جمع خطاهای مستقل بسیار، توزیع گاوسی دارد.» | «مستقل بسیار» is a broken chain; "approximately" is lost, and a warning box just above says that the tail differs. | «توزیع جمع تعداد زیادی خطای مستقل، که هیچ یک از آن‌ها از بقیه بسیار بزرگ‌تر نباشد، تقریباً گاوسی است. در توزیع گاوسی، …» |
| M8 | b:77 | «پس صد پیکسل، با نوفه‌ای به این بزرگی، ناگزیر چند پیکسل روشن دارد.» | «ناگزیر» makes a probability certain; the chapter gives 24 and 45 per cent. | «پس در میان صد پیکسل، دیدن یک یا چند پیکسل بسیار روشن‌تر از بقیه عجیب نیست، حتی اگر فقط نوفه باشد.» |
| M9 | b:33 | «خوانش ۱۳۲ برای لوله هادی ۳٫۲ انحراف معیار از میانگین فاصله دارد.» | «لوله هادی» is a conducting pipe, and the number after the name joins it. | «در آزمایش لوله، خوانش ۱۳۲ به اندازه ۳٫۲ انحراف معیار از میانگین دور است.» |
| M10 | c:23 | «**واریانس‌ها جمع می‌شوند، نه انحراف معیارها.**» | Bold, without its condition, and disproved by the next paragraph (identical errors). | «**اگر خطاها مستقل باشند، واریانس‌ها جمع می‌شوند، نه انحراف معیارها.**» |
| M11 | c:61 | «همبستگی ۴ درصدی در یک تصویر دیده نمی‌شود» | A correlation coefficient is no percentage; 4 per cent of what? | «ضریب همبستگی ۰٫۰۴ در یک تصویر دیده نمی‌شود، ولی کمترین خطای میانگین ۲۵۶ تصویر را تعیین می‌کند.» |
| M12 | c:78 | «خط‌کشی ۱ میلی‌متر کوتاه است.» | «خط‌کشی» is first read as "drawing lines"; "short" compared with what? | «یک خط‌کش، ۱ میلی‌متر کوتاه‌تر از طول نوشته‌شده روی آن است. از صد اندازه‌گیری با این خط‌کش میانگین می‌گیریم. کدام بخش خطا کم می‌شود و کدام نه؟» |
| M13 | d:20; z:152 | «میانگین انرژی گرمایی هر نوسان … پهنای باند، تعداد نوسان‌ها را تعیین می‌کند» | "Number of oscillations" reads as a count of cycles. Meant are modes; the settled word is «مد» (Ch 5). | d:20 «… میانگین انرژی گرمایی هر مد نوسان در تعادل $k_BT$ است و پهنای باند تعیین می‌کند چند مد در محاسبه وارد شود.»; z:152 «میانگین انرژی هر مد در تعادل …» |
| M14 | d:54 | «حذف بخش بیرونی نوفه را ۲۲ درصد کم می‌کند.» | «بخش بیرونی نوفه» is read as one phrase and the verb has no object. Beside «سهم ۴۰ درصد» it must be clear that 22 belongs to the r.m.s. value. | «اگر بخش بیرونی حذف شود، مقدار مؤثر نوفه ۲۲ درصد کم می‌شود.» |
| M15 | e:9 (caption) | «ولی در پیکسل خالی، فاصله نقطه‌ها از مبدأ همیشه مثبت است» | "But in the empty pixel" suggests that it is not so in the other one. | «پراکندگی نوفه در پیکسل خالی و در پیکسل دارای سیگنال یکسان است. در پیکسل خالی، با آنکه سیگنال صفر است، نقطه‌ها از مبدأ فاصله دارند؛ شعاع دایره، میانگین این فاصله است.» |
| M16 | f:28, f:33; z:107 | «حساسیت ناهمسان یعنی سیگنال از یک سوی ناحیه تا سوی دیگر ۲۰ درصد تغییر می‌کند» | Sensitivity of what? Later the chapter has test sensitivity. And a sensitivity does not "mean" a signal. | «در وضعیت دوم، حساسیت گیرنده در همه جا یکسان نیست؛ برای همین سیگنال از یک سوی ناحیه تا سوی دیگر ۲۰ درصد تغییر می‌کند.» In the table and in z:107: «حساسیت گیرنده ناهمسان». |
| M17 | i:65 (key idea) | «کران … کمترین واریانس … را … از حساسیت سیگنال به کمیت نامعلوم و از نوفه حساب می‌کند» | A third «حساسیت»; a bound does not calculate; "the least variance" suggests that it is reached. | «کران کرامر–رائو مقداری است که واریانس هیچ برآوردگر بدون اریبی از آن کمتر نمی‌شود. این کران را می‌توان پیش از آزمایش، از نوفه و از مشتق سیگنال نسبت به کمیت نامعلوم حساب کرد. رسیدن به آن تضمین نشده است.» |
| M18 | j:11 (guess) | «پیکسلی به روشنی ۳۲ یا بیشتر دارند» | «به روشنی» is read "clearly". | «دست‌کم یک پیکسل با مقدار ۳۲ یا بیشتر دارند» |
| M19 | j:24 | «$P(D\mid W)$ یعنی احتمال داده $D$، به شرط آنکه آب ($W$) باشد» | «احتمال داده» is read "gave a probability"; $D$ is never said to be an event of this example. | «$P(D\mid W)$ یعنی احتمال مشاهده $D$ (در اینجا پیکسلی با مقدار ۳۲ یا بیشتر)، به شرط آنکه در قطعه آب باشد ($W$).» |
| M20 | j:36, j:38 | «سهم قطعه‌های آب‌داری که درست اعلام می‌شوند»؛ «سهم اعلام‌هایی که درست است» | A share without its whole; the whole is exactly what separates the two. | «نسبت تعداد قطعه‌های آب‌داری که آزمون برای آن‌ها «آب هست» اعلام می‌کند، به تعداد همه قطعه‌های آب‌دار»; «نسبت تعداد اعلام‌های درست به تعداد همه اعلام‌های «آب هست»؛ همان احتمال پسین» |
| M21 | j:7 | «۵۰ قطعه آب دارد، دست‌کم ۴ میکرولیتر در یک پیکسل» | The 54 per cent and the table hold for exactly 4 µL. | «۵۰ قطعه آب دارد. برای سادگی فرض می‌کنیم در هر کدام درست ۴ میکرولیتر آب در یک پیکسل باشد. …» |
| M22 | g:73–74 (warning) | «سه شرط این روش: کانال دوم نباید سیگنال جسم را داشته باشد؛ وگرنه بخشی از سیگنال هم کم می‌شود» | «این روش» follows the general formula, which allows signal in both channels (exercise 10 does so). «کم می‌شود» is "decreases" or "is subtracted". | Title: «سه شرط کم کردن تداخل با کانال دوم». Text: «اگر کانال دوم سیگنال جسم را هم دریافت کند، $x_1-wx_2$ بخشی از سیگنال را هم حذف می‌کند و باید @eq-ch06-combine را با $\mathbf s$ درست به کار برد. …» |
| M23 | g:40, g:56, g:84 | «نوفه کانال‌ها مستقل و هم‌اندازه می‌شود» | Whitening makes the noise uncorrelated; independence follows only for Gaussian noise, and lesson 3 has just taught the difference (c:37). «هم‌اندازه» in a chapter on «اندازه» is not "of equal variance". | g:56 «… نوفه کانال‌ها ناهمبسته و واریانس همه آن‌ها ۱ می‌شود؛ برای نوفه گاوسی، ناهمبسته بودن همان مستقل بودن است.» g:84 «سفیدسازی با وارون عامل چولسکی، نوفه کانال‌ها را ناهمبسته و واریانس آن‌ها را برابر می‌کند.» |
| M24 | i:3, i:55 | «اگر روشنایی پیکسلی واقعی باشد»؛ «کمی اریبی گاهی خطای کل را کم می‌کند» | "A real pixel"; "smallness of the bias". | i:3 «اگر پیکسلی واقعاً سیگنال داشته باشد، شاید آن سیگنال از آب نباشد.» i:55 «گاهی یک برآوردگر با اریبی کوچک، خطای کل کمتری از برآوردگر بدون اریبی دارد، چون …» |
| M25 | l:35 | «این جریمه، عددهای کوچک را درست به صفر می‌رساند» | "Correctly brings to zero": praise instead of "exactly zero". | «این جریمه، برآورد عددهای کوچک را دقیقاً صفر می‌کند» |

## UNCLEAR (must be read twice)

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| U1 | a:25 | «چرا ۹ و نه ۱۰؟ … پس جمع ۷۷۶ به طور متوسط کمی کوچک است» | «نه» after a number is read "nine". One number is not small "on average". | «چرا بر ۹ تقسیم کردیم، نه بر ۱۰؟ … پس چنین جمعی به طور متوسط کوچک‌تر از جمعی است که با مقدار درست به دست می‌آمد. تقسیم بر $N-1$ این کمبود را در واریانس جبران می‌کند.» |
| U2 | a:53 | «پس ۹٫۳ هادی با مقدار ۱۰ سازگار است، که در شبیه‌سازی … به کار رفته است. در این فصل $\sigma$ دستگاه، برای یک تصویر و هر یک از دو بخش سیگنال، ۱۰ واحد است.» | A name straight after a number; "the two parts" have not been named. | «پس مقدار ۹٫۳، که از ده خوانش به دست آمد، با $\sigma=10$ سازگار است؛ شبیه‌سازی دو هزار خوانش با همین ۱۰ انجام شده است. در این فصل، انحراف معیار نوفه در بخش حقیقی و در بخش موهومی یک تصویر، هر کدام ۱۰ واحد است.» |
| U3 | c:3, c:59 | «میانگین تصویرها را حساب می‌کند. انتظار دارد خطا به یک‌شانزدهم برسد.»؛ «خطای میانگین ۲٫۰ واحد است» | Two averages (over images, over pixels) and one word «خطا»: the reader is not told what the points of the figure are. | c:3 «صبح، در هر پیکسل میانگین ۲۵۶ تصویر را حساب می‌کند. سپس انحراف معیار مقدار پیکسل‌ها را در این تصویر میانگین می‌سنجد. انتظار دارد این عدد به یک‌شانزدهم مقدار آن در یک تصویر برسد.» c:59 «انحراف معیار پیکسل‌ها در تصویر میانگین ۲٫۰ واحد است، نه …» |
| U4 | b:61; z:103 | «دنباله توزیع دیرتر گاوسی می‌شود» | «دنباله» is never explained (first meaning: a sequence); "later" in time? | Title: «احتمال خطاهای بسیار بزرگ، دیرتر به مقدار گاوسی نزدیک می‌شود». First sentence: «بخش دور از میانگین را **دنباله** ([tail]{.ltr}) توزیع می‌نامند. با زیاد شدن تعداد خطاها، مرکز توزیع زودتر از دنباله آن به شکل گاوسی نزدیک می‌شود.» |
| U5 | d:3 | «چقدر آن اصلاً کار تقویت‌کننده است؟» | "How much is the amplifier's job"; the question is answered later by a share of the variance. | «چه بخشی از واریانس نوفه‌ای که اکنون می‌بینیم از تقویت‌کننده است؟» |
| U6 | d:26, d:73 | «چگالی در هر هرتز نصف می‌شود»؛ box title «عدد نوفه و کف نوفه» | Density of what (so far only probability density)? «کف نوفه» stands in the title and nowhere in the text. | d:26 «اگر بسامدهای منفی را هم بشمارید، نوفه در هر هرتز نصف می‌شود، یعنی $2k_BTR$، و پهنای باند دو برابر.» d:76, at the end of the second sentence: «این مقدار را **کف نوفه** ([noise floor]{.ltr}) در دمای ۲۹۰ کلوین می‌نامند.» |
| U7 | e:7, e:87 | «همان ابر به اندازه بردار سیگنال جابه‌جا شده است»؛ «اندازه سیگنال توزیع رایس دارد» | «به اندازه» (by as much as) in the lesson that defines «اندازه» as modulus. The signal itself has no distribution. | e:7 «همان ابر با بردار سیگنال جابه‌جا شده است.» e:87 «اندازه پیکسل دارای سیگنال توزیع رایس دارد و …» |
| U8 | e:55, e:63 | headers «میانگین اندازه بر $\sigma$»، «اریبی بر $\sigma$»; caption «اریبی توزیع رایس …» | «بر» is read as the preposition "on"; a distribution has no bias, the magnitude as an estimate of $A$ has. | Headers: «میانگین اندازه (بر حسب $\sigma$)»، «اریبی (بر حسب $\sigma$)»، «انحراف معیار اندازه (بر حسب $\sigma$)». Caption: «اگر اندازه را برآورد سیگنال بگیریم، اریبی آن با بزرگ شدن سیگنال کم می‌شود» |
| U9 | e:71, e:73, e:83 | heading «ترتیب کارها»; «شانزده تصویر اندازه را میانگین می‌گیرد»; «سیگنال ۵ واحدی در ترتیب اول … این روش یک شرط دارد» | The heading names nothing; «را میانگین گرفتن» is English syntax; «این روش» follows the magnitude average, but the complex average is meant. | Heading: «میانگین‌گیری پیش از محاسبه اندازه یا پس از آن». e:73 «نیلوفر از شانزده تصویر اندازه میانگین می‌گیرد. … «اول از عددهای مختلط میانگین بگیر، بعد اندازه را حساب کن.»» e:83 «در میانگین تصویرهای اندازه، سیگنال ۵ واحدی فقط ۰٫۸ واحد از زمینه بالاتر است. میانگین مختلط یک شرط دارد: …» |
| U10 | f:37 (caption) | «نسبت مقدار سنجیده‌شده به مقدار درست» | Value of what? The columns are named after noise measurements. | «نسبت سیگنال به نوفه‌ای که هر روش می‌دهد، تقسیم بر مقدار درست آن؛ میانگین ۴۰۰ شبیه‌سازی …» |
| U11 | f:47, f:53; d:60–66 | «نوفه برآورد»؛ «تعداد همه نمونه‌های ثبت‌شده» beside «تعداد خوانش» | «برآورد» as a noun comes only in lesson 8. $N_s$ is what d:62 calls «تعداد خوانش»; elsewhere a «خوانش» is a whole pixel value. | f:47 «نوفه میانگین نیز، طبق …». In d:60–70 use «نمونه» for the samples of the receiver: «گیرنده در هر ثانیه تقریباً $B$ نمونه مستقل از سیگنال می‌دهد»; headers «نوفه یک نمونه»، «تعداد نمونه». |
| U12 | h:25, h:58 | «جمع مجذورهای باقی‌مانده»؛ «برآورد اغلب صفر می‌شود … تقریباً برابر است، ۶٫۷ و ۶٫۹» | "The remaining squares" (Ch 3 writes «باقی‌مانده‌ها»). «اغلب» holds only for $A=0$: my simulation gives zero in 55 per cent there, 27 per cent at $A=10$. Which number belongs to which method? | h:25 «جمع مجذور باقی‌مانده‌ها». h:58 «اگر سیگنال ضعیف باشد، برآورد در بسیاری از تکرارها صفر می‌شود (برای $A=0$ در بیش از نیمی از آن‌ها). … ۶٫۷ واحد برای میانگین تصویرهای اندازه و ۶٫۹ واحد برای بیشینه درست‌نمایی.» |
| U13 | i:54 | «در شبیه‌سازی با نسبت ۱۰ در اکوی نخست … با نسبت ۵، …» | Ratio of what? A list item is read alone. | «در شبیه‌سازی با نسبت سیگنال به نوفه ۱۰ در اکوی نخست، … اگر این نسبت ۵ باشد، …» |
| U14 | j:48, j:58 | header «$\sigma$ میانگین»; «۱۶ تصویر، ۳۲ دقیقه» | "Mean of σ" or "σ of the mean"? The 2 minutes per image stand only in the data table (z:218). | Header: «$\sigma$ پس از میانگین‌گیری». j:58 «۱۶ تصویر با آستانه ۱۰ واحد. هر تصویر ۲ دقیقه زمان می‌برد، پس آزمون ۳۲ دقیقه طول می‌کشد.» |
| U15 | j:68, j:74 | «۵ درصد زهره خودش از ۱۰ قطعه به دست آمده»؛ «چگالی احتمال این خوانش با آب ۶٫۷ برابر رزین است» | "Five per cent of Zohreh herself"; a density compared with a liquid. | j:68 «احتمال پیشین ۵ درصد، خود از دیدن فقط ۱۰ قطعه آب‌دار به دست آمده و دقیق نیست.» j:74 «چگالی احتمال این خوانش، اگر مایع آب باشد، ۶٫۷ برابر چگالی احتمال آن است اگر مایع رزین باشد.» |
| U16 | l:9, l:17, `ch06-prior.tex` 9 | «منهای لگاریتم آن چنین است»; the second formula, 4.5, has no name; label «خوانش» | A constant is left out; the reader must guess what 4.5 is; the caption says «درست‌نمایی یک خوانش». | l:9 «منهای لگاریتم چگالی پسین، جز یک مقدار ثابت، چنین است:»; after l:19 «عدد دوم، ۴٫۵، انحراف معیار چگالی پسین است.»; label «درست‌نمایی» |
| U17 | m:8, m:20 | «زنان با بافت متراکم پستان»؛ «احتمال بیماری از ۱ به ۷ درصد رسیده و برای بقیه به ۰٫۰۵ درصد کم شده است» | English order; "the rest" are those with a negative result, a statement that matters medically. | m:8 «در پژوهشی روی زنانی که بافت پستان آن‌ها متراکم است، برای یک پروتکل کوتاه تصویربرداری، حساسیت آزمون ۹۵٫۷ درصد و ویژگی آزمون ۸۶٫۷ درصد گزارش شد». m:20 «برای کسی که نتیجه مثبت دارد، احتمال بیماری از ۱ به ۷ درصد می‌رسد؛ برای کسی که نتیجه منفی دارد، به ۰٫۰۵ درصد.» |
| U18 | z:36, z:47, z:63, z:178, 0:21 | «کی، ۸ کانال»؛ «نوفه ورودی مبدلی ۳ پله است»؛ «گیرنده‌ای سه طبقه دارد: … و گیرنده»؛ «خطای نسبی ریشه دوم نصف خطای نسبی خود عدد است»؛ «درس تکمیلی یازدهم» | «کی» is read "when / who"; a broken chain; a receiver that contains a receiver; "root of half the error"; "the eleventh supplementary lesson" (there are two). | z:36 «کی ([chi]{.ltr})، ۸ کانال»; z:47 «انحراف معیار نوفه در ورودی یک مبدل، ۳ پله است.»; z:63 «یک زنجیره گیرنده سه طبقه دارد: تقویت‌کننده …، کابل …، و مدار گیرنده با …»; z:178 «اگر خطا کوچک باشد، خطای نسبی ریشه دوم یک عدد، نصف خطای نسبی خود آن عدد است»; 0:21 «فقط درس یازدهم، که تکمیلی است، به …» |

## WISH

| No. | Place | Now | Reason | Suggestion |
|---|---|---|---|---|
| S1 | b:45, d:44–46, m:14–16 | Persian words inside `\text{…}` | They print in the right order here (p. 12, 18, 42), but the brief forbids them. | Name the event before the formula: $P_1$؛ use a small table for the two displays. |
| S2 | b:35 | heading «صد خوانش، نه یک خوانش» | Does not name its subject; «نه یک». | «احتمال خطای بزرگ در میان صد خوانش» |
| S3 | e:49 | «$I_0(x)$ میانگین … است» | The function has a name that the reader needs in order to look it up. | «$I_0$ **تابع بسل تعدیل‌شده مرتبه صفر** ([modified Bessel function]{.ltr}) است: میانگین $e^{x\cos\varphi}$ روی همه زاویه‌ها.» |
| S4 | z:234, 0:11 | «کوی و باسر»؛ «دستگاه با حجم‌های معلوم آب تنظیم شده است» | «کوی» is a Persian word (quarter, lane). «تنظیم» is adjusting; meant is calibration. | «کوآی و باسر»; «پاسخ دستگاه را با حجم‌های معلوم آب سنجیده‌ایم: …» |

## One word, several meanings: proposals for the whole chapter

- **نوفه / خطا.** «نوفه ۱۰ واحد است»، «خطای معمول»، «خطای میانگین» all mean the standard deviation. Add one sentence at the end of a:53: «از این پس «نوفه ۱۰ واحد» کوتاه‌شده «نوفه با انحراف معیار ۱۰ واحد» است.» Where a variance is meant (W6), always write «واریانس». «خطا» stays for one deviation from the true value.
- **حساسیت.** «حساسیت گیرنده» (M16), «حساسیت آزمون», and no third one (M17). In j:58 «ویژگی» and «حساسیت» stand alone directly after the definitions: safe.
- **میانگین.** Say over what: pixels of one image, repeated images, or the distribution (U3).
- **اندازه.** In this chapter only the modulus. For "size of the noise" write «انحراف معیار»; for «هم‌اندازه» write «با واریانس برابر» (g:40, h:25, h:62).
- **توان, آستانه, کانال, احتمال / درست‌نمایی:** used consistently; no change.

## Glossary (`glossary/terms-fa-en.csv`)

| No. | Term | Problem | Proposed note |
|---|---|---|---|
| G1 | test specificity | "which the test does not announce", no whole | نسبت تعداد موردهای منفی واقعی که آزمون منفی اعلام می‌کند به تعداد همه موردهای منفی واقعی. |
| G2 | test sensitivity | no whole | نسبت تعداد موردهای مثبت واقعی که آزمون مثبت اعلام می‌کند به تعداد همه موردهای مثبت واقعی. |
| G3 | positive predictive value | whole unclear | نسبت تعداد نتیجه‌های مثبت درست به تعداد همه نتیجه‌های مثبت؛ به احتمال پیشین بستگی دارد. |
| G4 | Cramér–Rao bound | «کمترین واریانس ممکن» is false: it may not be reached (the chapter says so itself) | کران پایین واریانس هر برآوردگر بدون اریبی؛ ممکن است هیچ برآوردگری به آن نرسد. |
| G5 | noise whitening | «مستقل و هم‌اندازه», see M23 | ترکیب خطی کانال‌ها به گونه‌ای که نوفه آن‌ها ناهمبسته و با واریانس برابر شود. |
| G6 | Gaussian distribution | defined by its origin, not by its form | توزیع زنگوله‌ای متقارنی که با میانگین و انحراف معیار کاملاً معین می‌شود؛ توزیع نرمال. |
| G7 | central limit theorem | a condition is missing (the text has «هم‌توزیع») | توزیع جمع تعداد زیادی متغیر مستقل و هم‌توزیع با واریانس متناهی به توزیع گاوسی نزدیک می‌شود. |
| G8 | variance | «فاصله», see M5 | میانگین مجذور انحراف از میانگین. |
| G9 | complex Gaussian noise | «هم‌اندازه» | نوفه‌ای که بخش حقیقی و موهومی آن مستقل، گاوسی و با واریانس برابر است. |
| G10 | correlation coefficient | «از ۱- تا ۱»: the sign prints on the wrong side | کوواریانس تقسیم بر حاصل‌ضرب دو انحراف معیار؛ عددی میان منفی یک و یک. |
| G11 | signal-to-noise ratio | «سطح نوفه» does not fit $A/\sigma$ | نسبت سیگنال بدون نوفه به انحراف معیار نوفه یک بخش (حقیقی یا موهومی) در همان پیکسل. |
| G12 | noise covariance matrix | «جدول» | ماتریسی که درایه‌های قطری آن واریانس نوفه کانال‌ها و بقیه درایه‌ها کوواریانس نوفه هر دو کانال است. |
| G13 | Fisher information | circular («معیاری از اطلاعات») | عددی که نشان می‌دهد توزیع داده‌ها با تغییر کمیت نامعلوم چقدر تغییر می‌کند؛ وارون آن کران کرامر–رائو است. |
| G14 | prior | circular; the chapter uses it for any quantity, not only an image | آنچه پیش از دیدن داده درباره کمیت نامعلوم می‌دانیم، به صورت توزیع احتمال. |
| G15 | noise factor | whose? | برای یک تقویت‌کننده یا گیرنده: نسبت واریانس نوفه کل به واریانس نوفه منبع، هر دو در ورودی. |
| G16 | thermal noise | «بارها» is also "times" | نوفه ناشی از حرکت گرمایی بارهای الکتریکی در هر مقاومت؛ نوفه جانسون. |
| G17 | NEW: noise figure | taught in bold in d:74, no row | عدد نوفه؛ ضریب نوفه بر حسب دسی‌بل. first_chapter 6 |
| G18 | NEW: mean; independent; tail; noise floor | bold in the text (a:13, b:42) or needed after U4 and U6; no rows with chapter 6 | میانگین؛ مستقل؛ دنباله توزیع؛ کف نوفه |

**Usual terms (from my own knowledge, no book was opened).** Standard in Persian statistics texts: اریبی، برآوردگر، برآورد، درست‌نمایی، امید ریاضی، انحراف معیار، خطای معیار، همبستگی، پیشین / پسین، قضیه حد مرکزی، ارزش اخباری مثبت. Also usual beside the chapter's form: «اطلاع فیشر» (chapter: «اطلاعات فیشر»)، «ناهمبسته»، «نااریب» (chapter: «بدون اریبی»)، «برآورد درست‌نمایی ماکسیمم»، «قضیه بیز»، «دم توزیع». «سفیدسازی» is the word of signal processing, not of statistics. No change is needed; «نااریب» could be named once in brackets at i:42, because the reader will meet it elsewhere.

## Print

1. p. 7: the title still prints «احتمال، نوفه و تخمین». The source has «برآورد»; a new render must show it (the running text of h:5 is W7).
2. p. 45, second table on distributions: in the row «رایس» the cell «میان $0.43\,\sigma^2$ و $\sigma^2$» breaks before the last symbol. Write «از $0.43\,\sigma^2$ تا $\sigma^2$» and widen the column.
3. The table of the four methods (f:30) and the table of the tests (j:48): two-line headers, no cells touch. In the bias table (e:55) the headers nearly touch at the left margin; the longer headers of U8 need relative widths.
4. `ch06-blocks.tex` 8: «1 منهای ویژگی آزمون: ۳٫۳ درصد» prints a Latin 1 beside Persian digits. Better: «اعلام نادرست در قطعه‌های خشک: ۳٫۳ درصد».

## New recurring faults for all writers

1. **«مانند X … نمی‌کند» is read "like X, it does not".** For a contrast: «برخلاف X».
2. **«برای همین» before a noun is read "therefore".** → «برای رسیدن به همین …».
3. **«پس» before «زمینه» makes «پس‌زمینه».** → «بنابراین». In the same way «به روشنی ۳۲» is "clearly", «کمی اریبی» is "smallness of bias", «احتمال داده» is "gave a probability", «خط‌کشی» is "drawing lines".
4. **«که به درستی … نمی‌شوند» negates "correctly".** Say what the instrument does announce.
5. **A result that was not proved is not its opposite.** «خشک هم نبود» → «این به معنای خشک بودن نیست».
6. **A ratio to the true value is not the error.** 0.32 is an error of 68 per cent.
7. **«نوفه» with a number: standard deviation or variance?** Say it once in the chapter, and write «واریانس» wherever squares are added.
8. **«در فاصله $\sigma$ از …» is "at", not "within".** → «کمتر از $\sigma$ با … اختلاف دارد».
9. **«فقط روش X خطای کوچکی دارد»** is read "only X has an error". → «X تنها روشی است که خطای آن کوچک است».

## Nicknames for `outline/picture-words.yml`

| word | term | where |
|---|---|---|
| `ابر نقطه‌ها\|مرکز ابر` | نقطه‌های خوانش در صفحه مختلط (allowed in lesson 5, where it is introduced) | e:5–43 |
| `نوفه جزئیات ریز` | نوفه با بسامد مکانی زیاد | k:21 |
| `در نوفه گم می‌شود` | از انحراف معیار نوفه کمتر می‌شود | i:30 |
| `واپاشی را .{0,12}می‌بیند` | واپاشی را … نشان می‌دهد | m:34 |
| `کانالی که آب را نمی‌بیند` | کانالی که سیگنالی از آب دریافت نمی‌کند (safe in the spoken line g:3) | g:3 |
| `هم‌اندازه` beside «نوفه» | با واریانس برابر | g:40, h:25, h:62 |

## Not checked

- The physics and statistics beyond what a sentence claims. I recalculated only: the tail of 12 uniform errors, the 22 per cent, the zeros and r.m.s. errors of the Rice estimate, the 54 per cent of the test for 4 and 2 µL, the ratio 6.7, the 22 per cent of the thermal lesson.
- The cited papers and what they say; the Persian spelling of the names of authors.
- The Persian terms against printed textbooks: the verdict above is my knowledge only.
- The pages were read as reduced images, four to a sheet, except p. 7, 9, 11, 12, 14, 17 and 42; a small shift of a character could have escaped me. The HTML output was not looked at.
