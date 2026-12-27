# Chapter 2, review of the Persian editor

**Counts:** 10 WRONG, 29 MISLEADING, 20 UNCLEAR, 1 WISH; 60 rows.

File names are shortened: `main` is `chapters/02-complex-numbers-rotating-frame.qmd`; `a:43` is line 43 of
`chapters/02/_02-a-plane.qmd`, and so on for `b` to `z`. Text after «Corrected» is ready to paste; where a row gives a
part of a sentence, the rest stays as it is, with its references.

**General judgement.** Clean, natural Persian; the scene of the three readings, the spoken lines, the car, the tuning of
two strings and the guess box all work and should stay. Settled words and the ezafe rule are respected. The faults fall
into five families: «برابر» beside a symbol (times or equal?), «نما» for a power, «برابر» for vectors of equal length,
the sign of a frequency used in two senses, and headings or summary cells that do not name their subject.

## WRONG

**1 (WRONG)** j:66, caption. Now: «با نصف شدن $T_2$ خط دو برابر پهن‌تر و نصف بلندتر می‌شود». Problem: «نصف بلندتر» says that the line becomes taller by one half. It becomes half as tall. Corrected: «راست: با نصف شدن $T_2$، پهنای خط دو برابر و ارتفاع آن نصف می‌شود، ولی سطح زیر بخش حقیقی طیف ثابت می‌ماند.»

**2 (WRONG)** e:84-86, table 2.3 in print (page 22). Now printed: «1750−»، «315+»، «63+»، «45−»، «9−». Problem: the sign stands on the right of Latin digits, in the table that decides the sign. (Negative numbers with Persian digits in the prose print correctly.) Corrected rows: `| $-1750$ | $+315$ | $+63$ |`، `| $250$ | $-45$ | $-9$ |`، `| $2250$ | $-405$ | $-81$ |`

**3 (WRONG)** d:25 against e:68. Now: «چرخش ساعتگرد با ۲۵۰ دور در ثانیه، بسامد ۲۵۰− هرتز دارد»; one lesson later the same clockwise vector gives «$\Delta f=250$ هرتز». Problem: the two sentences contradict each other for a reader, exactly on the sign that the chapter is about; the change of meaning is never announced. Corrected, add after the first sentence of e:68: «مواظب علامت باشید: $f_0$ و $f_{\text{ref}}$ هر دو مثبت‌اند و تعداد دورهای **ساعتگرد** در ثانیه را می‌شمارند. پس $\Delta f$ مثبت یعنی بردار در چارچوب چرخان ساعتگرد می‌چرخد. بسامد همین بردار با تعریف درس پیش، که پادساعتگرد را مثبت می‌گرفت، $-\Delta f$ است.»

**4 (WRONG)** b:3. Now: «اکنون کاغذ را یک ربع دور پادساعتگرد بچرخانید. نوک بردار به خانه $(-1,3)$ می‌رسد.» Problem: the grid turns with the paper, so on the paper the tip stays at $(3,1)$. A point is also not a «خانه» (a square). Corrected: «اکنون بردار را به دور مبدأ یک ربع دور پادساعتگرد بچرخانید و محورها را ثابت نگه دارید. نوک بردار به نقطه $(-1,3)$ می‌رسد.»

**5 (WRONG)** b:72. Now: «دو بخش آن برابرند و بخش موهومی منفی است.» Problem: 0.708 and −0.707 are not equal; a positive and a negative number cannot be. Corrected: «بخش حقیقی آن مثبت و بخش موهومی آن منفی است و قدر مطلق این دو، با دقت خوانش‌ها، برابر است.»

**6 (WRONG)** main:15. Now: «گیرنده سیگنال آب را با موجی به نام بسامد مرجع مقایسه می‌کند.» Problem: a wave is not a frequency; later the text itself says «موج مرجع». Corrected: «گیرنده سیگنال آب را با موجی به نام موج مرجع مقایسه می‌کند. بسامد این موج را **بسامد مرجع** می‌نامیم. هادی باید آن را با بسامد لارمور آب، یعنی بسامد چرخش مغناطش آب، برابر کند.»

**7 (WRONG)** j:72. Now: «بخش موهومی قطب بسامد نوسان را می‌دهد». Problem: it is the angular frequency; a factor $2\pi$. Also «نمای سیگنال، $e^{-t/T_2}$، همین عدد است»: the exponent is $-t/T_2$, not $-1/T_2$. Corrected: «در سیگنال $e^{-t/T_2}$ نیز ضریب $t$ در نما همین عدد است.» و «بخش موهومی قطب، بسامد زاویه‌ای نوسان را می‌دهد و بخش حقیقی آن، آهنگ رشد یا میرایی را.»

**8 (WRONG)** h:66, key idea. Now: «فازور هر نوسان را به یک عدد مختلط ثابت تبدیل می‌کند و مشتق زمانی به ضرب در $i\omega$ تبدیل می‌شود.» Problem: the phasor does not convert the oscillation; it IS the number (as h:13 says). Corrected: «در مدار خطی و در یک بسامد معین، هر نوسان را می‌توان با فازور آن نشان داد: عدد مختلط ثابتی که اندازه‌اش دامنه نوسان و فازش فاز آغازین آن است. مشتق گرفتن از نوسان نسبت به زمان، معادل ضرب کردن فازور آن در $i\omega$ است.»

**9 (WRONG)** z:18, summary table. Now: «مشتق فازور | ضرب در $i\omega$». Problem: a phasor is a constant; its derivative is zero. Corrected: «مشتق زمانی نوسان | فازور ضرب در $i\omega$»

**10 (WRONG)** z:11, summary table. Now: «$\varphi$ از علامت هر دو بخش». Problem: the signs give the quadrant only, not the phase. Corrected: «$r=\sqrt{a^2+b^2}$؛ $\tan\varphi=b/a$ و ربع از علامت $a$ و $b$»

## MISLEADING

**11 (MISLEADING)** b:35, c:25, d:21. Now: «وتر آن $\lvert w\rvert$ برابر $\lvert z\rvert$ است»؛ «مشتق آن همیشه $i$ برابر خودش است»؛ «سرعت نوک بردار، $\omega_0$ برابر طول آن است». Problem: beside a symbol, «برابر» reads as "equal to": "the hypotenuse $|w|$ equals $|z|$", "the speed $\omega_0$ equals its length". Corrected, b:35: «پس طول وتر آن برابر است با حاصل‌ضرب $\lvert w\rvert$ در $\lvert z\rvert$، و زاویه وتر با $w$ برابر است با فاز $z$.» c:25: «مشتق آن همیشه برابر است با $i$ ضرب در خود تابع، همان‌طور که مشتق $e^{cx}$ برابر است با $c$ ضرب در $e^{cx}$.» d:21: «اندازه سرعت نوک بردار برابر است با حاصل‌ضرب $\omega_0$ در طول بردار. ضریب $-i$ می‌گوید که بردار سرعت نسبت به خود بردار ۹۰ درجه ساعتگرد چرخیده است، یعنی بر آن عمود است.»

**12 (MISLEADING)** f:67 (key idea), f:11 (caption), f:73, `ch02-beat.tex`:9. Now: «بردارهای برابری که یکنواخت روی یک دور کامل پخش باشند»؛ «اگر دو بردار برابر باشند»؛ «هشت بردار برابر». Problem: in school, equal vectors have the same length AND direction; such vectors cannot be opposite or spread. Corrected, f:67: «بردارهای هم‌اندازه‌ای که با فاصله‌های زاویه‌ای یکسان روی یک دور کامل پخش باشند، جمع صفر دارند.» f:11: «اگر طول دو بردار برابر باشد، …». f:73: «هشت بردار هم‌اندازه». Figure: «دو بردار هم‌اندازه»; the other label: «طول‌های ۰٫۸ و ۰٫۲».

**13 (MISLEADING)** f:43. Now: «بردار مکان $x$ در چارچوب چرخان به اندازه $\bar\gamma Gxt$ دور ساعتگرد چرخیده است.» Problem: «بردار مکان» is the fixed Persian term for the position vector. Corrected: «پس از زمان $t$، بردار مغناطش در نقطه $x$، از دید چارچوبی که با بسامد نقطه $x=0$ می‌چرخد، به اندازه $\bar\gamma Gxt$ دور ساعتگرد چرخیده است.»

**14 (MISLEADING)** f:3. Now: «صدا آهسته بلند و کوتاه می‌شود.» Problem: «آهسته» for a sound means "soft", and «بلند و کوتاه» can be length. Corrected: «اگر بسامد دو سیم اندکی فرق داشته باشد، بلندی صدا به‌کندی کم و زیاد می‌شود. صدای هیچ‌یک از دو سیم به تنهایی چنین تغییری ندارد.»

**15 (MISLEADING)** h:73, d:63, c:67, b:61. Now: «مقاومت سیم‌پیچ هادی به ۲ اهم می‌رسد»؛ «بردار هادی». Problem: «هادی» is also "conductor"; next to a coil and a resistance it reads «سیم‌پیچِ رسانا». And the vector is the signal's, not Hadi's. Corrected, h:73: «مقاومت سیم‌پیچ گیرنده به ۲ اهم می‌رسد. ضریب کیفیت و پهنای باند چقدر می‌شود؟» d:63: «ولی بردار سیگنالی که هادی خواند در نیم میلی‌ثانیه فقط ۴۵ درجه چرخید.» b:61: «چرخش بردار سیگنال میان دو خوانش».

**16 (MISLEADING)** z:143, e:100. Now: «بسامدهای منفی حذف و بسامدهای مثبت دو برابر می‌شوند»؛ «همه بسامدهای منفی را حذف و بقیه را دو برابر کنیم». Problem: says that 100 Hz becomes 200 Hz. «بقیه» also includes frequency zero, which z:144 excludes. Corrected, z:143: «پس جمله‌های با بسامد منفی حذف می‌شوند و دامنه جمله‌های با بسامد مثبت دو برابر می‌شود». e:100: «اگر از سیگنال حقیقی همه جمله‌های با بسامد منفی را حذف و دامنه جمله‌های با بسامد مثبت را دو برابر کنیم، …»

**17 (MISLEADING)** f:37, j:3, j:23, j:81, z:126, m:48, and the glossary row «ریشه‌های واحد». Now: «نمای $n$ام هر یک از آن‌ها»؛ «انتگرال هر نمای درست $z$»؛ «کدام نمای $z$»؛ «سپس نمای یک‌چهارم بگیرید». Problem: «نما» is the exponent ($n$); here the power ($z^n$) is meant. "The exponent of $z$" has no integral. Corrected, f:37: «اگر هر یک از آن‌ها را $n$ بار در خودش ضرب کنیم، حاصل $e^{i2\pi m}=1$ است.» j:3: «انتگرال $z^n$ را، با $n$ درست، روی دایره‌ای به مرکز صفر حساب کنید.» j:23: «مانند $1/(z-z_0)^m$ با $m$ درست و مثبت». j:81: «به ازای کدام $n$ درست، انتگرال $z^n$ روی دایره‌ای به دور صفر ناصفر است؟» (answer z:94: «(۱) $n=-1$»). z:126: «$i^n$ به ازای $n=0,1,2,3$ به ترتیب $1,\,i,\,-1,\,-i$ است و سپس تکرار می‌شود.» m:48: «سپس ریشه چهارم بگیرید: اندازه را به ریشه چهارم آن و فاز را به یک‌چهارم آن تبدیل کنید.»

**18 (MISLEADING)** f:39. Now: «اندازه میانگین آن‌ها ۰٫۶۴ طول هر بردار است». Problem: "their average size" is 1; what is meant is the size of the average vector. Corrected: «وقتی بردارها یکنواخت روی نیم دور پخش باشند، طول بردار میانگین (جمع بردارها تقسیم بر تعداد آن‌ها) ۰٫۶۴ برابر طول هر بردار است و برای یک‌چهارم دور ۰٫۹۰ برابر.»

**19 (MISLEADING)** d:13 and z:14. Now: «مغناطش آب را از نوک میدان آهنربا نگاه کنید»؛ «ساعتگرد از نوک $B_0$». Problem: a field has no tip; the reader cannot know where to stand, and the sense of rotation depends on it. Chapter 11 says it exactly. Corrected, d:13: «فرض کنید میدان $B_0$ آهنربا در سوی مثبت محور $z$ است. در سوی مثبت این محور بایستید و به مبدأ نگاه کنید.» and «از معادله حرکت مغناطش نشان می‌دهیم». z:14: «ساعتگرد، از دید ناظری در سوی مثبت $z$ که به مبدأ نگاه می‌کند».

**20 (MISLEADING)** a:5. Now: «فقط راستای آن‌ها فرق دارد.» Problem: known fault («راستا» is a line, «جهت» has a sense). Corrected: «فقط جهت آن‌ها فرق دارد.» Also a:23: «و با زاویه آن از **سوی مثبت** محور افقی».

**21 (MISLEADING)** d:39 and m:30. Now: «هر نوسان روی یک خط، جمع دو چرخش مخالف است». Problem: true for a sinusoidal oscillation with constant amplitude; «دامنه» of a rotation is undefined. Corrected, d:39: «پس **هر نوسان سینوسی در راستای یک خط برابر است با جمع دو بردار که با همان بسامد در دو جهت مخالف می‌چرخند**؛ طول هر بردار نصف دامنه نوسان است.» Then «میدان رادیویی» → «میدان RF». m:30: «طبق @eq-ch02-cossin، هر نوسان سینوسی را می‌توان …».

**22 (MISLEADING)** g:7, g:37 (key idea). Now: «تصویر خام تشدید مغناطیسی در هر پیکسل یک عدد مختلط دارد». Problem: in MRI, "raw" is the word for the data before reconstruction, not for an image. Corrected, g:7: «تصویری که از بازسازی سیگنال به دست می‌آید، در هر پیکسل یک عدد مختلط دارد.» g:37: «هر پیکسل تصویر بازسازی‌شده تشدید مغناطیسی، پیش از آنکه فقط اندازه آن نمایش داده شود، یک عدد مختلط است؛ …»

**23 (MISLEADING)** i:5 (caption) and i:3. Now: «تابع $z^2$ حرف کوچک را در هر نقطه می‌چرخاند و بزرگ می‌کند». Problem: each panel of the figure has its own scale, and the letter under $z^2$ looks no larger than the first. The caption contradicts the eye. Corrected, add to the caption: «هر قاب با مقیاس خود رسم شده است؛ در واقع، طول‌های حرف در قاب $z^2$ حدود ۲٫۵ برابر طول‌های حرف نخست است.» (From the figure data: the area ratio is 6.05, so the length ratio is 2.46.) i:3: «این بار حرف وارونه می‌شود» → «این بار حرف آینه‌ای می‌شود، مانند تصویر آن در آینه».

**24 (MISLEADING)** b:1 (heading), i:9. Now: «چرخاندن و بزرگ کردن بردار»؛ «یک چرخش و یک بزرگ‌نمایی یکسان». Problem: for $\lvert z\rvert<1$ the vector becomes shorter. Corrected, b:1: «ضرب مختلط: چرخش و تغییر طول بردار». i:9: «چرخاندن گام و ضرب کردن طول آن در یک عدد» and «یک چرخش یکسان و یک ضریب طول یکسان».

**25 (MISLEADING)** b:34 and b:37. Now: «مثلث سمت راست … همان مثلث … است که $\lvert w\rvert$ برابر بزرگ شده»؛ «همان مثلث $z$ را روی بردار $w$ می‌سازد». Problem: geometry has the word: the triangles are similar, not the same. The lengths $a\lvert w\rvert$، $b\lvert w\rvert$ need positive $a$ and $b$. Corrected, b:34: «با $a$ و $b$ مثبت، طول این دو جمله $a\lvert w\rvert$ و $b\lvert w\rvert$ است. پس مثلث سمت راست @fig-ch02-product با مثلث سمت چپ متشابه است: هر ضلع آن در $\lvert w\rvert$ ضرب شده و خود مثلث به اندازه فاز $w$ چرخیده است.» b:37: «ضرب در $z$ مثلثی متشابه با مثلث $z$ روی بردار $w$ می‌سازد؛ …»

**26 (MISLEADING)** b:75 (key idea), b:72. Now: «فاز حاصل برابر است با زاویه چرخش از بردار مخرج تا بردار صورت.» Problem: only up to full turns; lesson 5 turns on exactly this. A key idea is read alone. Corrected: «در تقسیم، فاز حاصل، بدون در نظر گرفتن دورهای کامل، برابر است با زاویه چرخش از بردار مخرج تا بردار صورت.»

**27 (MISLEADING)** h:50, z:58, z:92, z:108. Now: «$Q=\omega_0L/R$». Problem: in this chapter $Q$ is the second output of the receiver; the same receiver now gets a second $Q$ with no warning. Corrected, after the formula: «این $Q$ نماد رایج ضریب کیفیت است و با مؤلفه $Q$ گیرنده ارتباطی ندارد.» In z:58: «ظرفیت خازن، ضریب کیفیت و پهنای باند را بیابید.»

**28 (MISLEADING)** g:27. Now: «زهره با همین نقشه میدان آهنربا را یکنواخت‌تر می‌کند». Problem: read first as «نقشه میدان آهنربا». Corrected: «زهره به کمک این نقشه، میدان آهنربا را یکنواخت‌تر می‌کند».

**29 (MISLEADING)** g:11, caption. Now: «نقشه اختلاف بسامد تا جایی درست است که اختلاف کمتر از ۵۰۰ هرتز باشد.» Problem: read alone it is a general limit; it belongs to 1 ms. Corrected: «…، و نقشه‌ای که از دو تصویر با فاصله زمانی ۱ میلی‌ثانیه حساب شده، فقط جایی درست است که قدر مطلق اختلاف بسامد کمتر از ۵۰۰ هرتز باشد.»

**30 (MISLEADING)** i:47. Now: «میدانی را در نظر بگیرید که در راستای $z$ دستگاه تغییر نمی‌کند». Problem: in this lesson $z=x+iy$; one symbol, two meanings, in neighbouring lines. «سود آن» has no clear owner either. Corrected: «این نتیجه در طراحی آهنربا و سیم‌پیچ به کار می‌آید. میدانی را در نظر بگیرید که در طول محور آهنربا تغییر نمی‌کند (این محور را در فصل‌های دیگر $z$ می‌نامیم؛ آن را با عدد مختلط $z=x+iy$ اشتباه نگیرید)، و …»

**31 (MISLEADING)** h:58, caption, and h:60. Now: «در ۸ کیلوهرتز دورتر از تشدید، امپدانس ۴۵ درجه فاز می‌گیرد»؛ «سیگنالی با پهنای بیش از حدود ۱۶ کیلوهرتز در لبه‌ها ضعیف‌تر دریافت می‌شود». Problem: below resonance the phase is −45°, as the figure shows; "edges" of what, weaker than what? Corrected, h:58: «در ۸ کیلوهرتز بالاتر و پایین‌تر از تشدید، فاز امپدانس ۴۵+ و ۴۵− درجه است و دامنه جریان به ۷۱ درصد بیشینه می‌رسد.» h:60: «بخش‌هایی از سیگنال که بیش از ۸ کیلوهرتز از بسامد تشدید فاصله دارند، با کمتر از ۷۱ درصد دامنه بیشینه دریافت می‌شوند.»

**32 (MISLEADING)** f:43. Now: «او میدان را در طول نمونه … با شیب ثابت $G$ تغییر می‌دهد.» Problem: can be read as a change in time. Corrected: «او میدانی اضافه می‌کند که اندازه آن در راستای $x$ با شیب ثابت $G$ زیاد می‌شود. بسامد لارمور در نقطه $x$ به اندازه $\bar\gamma Gx$ با بسامد لارمور در $x=0$ تفاوت دارد.»

**33 (MISLEADING)** f:63. Now: «دو نقطه … میان هر دو خوانش درست یک دور با هم فرق می‌کنند … و پهنای تصویر را محدود می‌کند.» Problem: the phase differs, not the points; it is the region shown without ambiguity that is limited. Corrected: «برای دو نقطه با فاصله $1/\Delta k=235$ میلی‌متر، اختلاف فاز از هر خوانش تا خوانش بعدی درست یک دور کامل زیاد می‌شود. پس خوانش‌ها آن دو نقطه را از هم جدا نمی‌کنند. این همان ابهام دور کامل در درس پیش است و پهنای ناحیه‌ای را که تصویر بدون ابهام نشان می‌دهد محدود می‌کند.»

**34 (MISLEADING)** z:3, z:106. Now: «آب تندتر از موج مرجع است»؛ «آب کندتر از موج مرجع است». Problem: water is not fast; name the quantity (known fault 5). Corrected: «… یعنی بسامد لارمور آب بالاتر از بسامد مرجع است.» و «بسامد لارمور آب پایین‌تر از بسامد مرجع است؛ …»

**35 (MISLEADING)** e:51. Now: «این جابه‌جایی ناظر، نیروها و میدان‌ها را هم به شکل تازه‌ای نشان می‌دهد. میدان آهنربا از دید او ضعیف‌تر به نظر می‌رسد.» Problem: «جابه‌جایی» is a translation; here the observer rotates. Corrected: «رفتن به چارچوب چرخان فقط شکل حرکت را عوض نمی‌کند. از دید ناظر چرخان، مغناطش طوری حرکت می‌کند که گویی میدان آهنربا ضعیف‌تر شده است.»

**36 (MISLEADING)** `ch02-frame.tex`:50. Now: «محور $x'$ ساکن است و ۱۵ درجه در هر گام می‌ماند». Problem: read as "the axis is at rest and stays 15 degrees". Corrected: «از دید ناظر چرخان: محور $x'$ ساکن است و مغناطش در هر گام ۱۵ درجه ساعتگرد می‌چرخد». Line 49: «از دید آزمایشگاه: در هر گام، مغناطش ۴۵ درجه و محور $x'$ ۳۰ درجه ساعتگرد می‌چرخد».

**37 (MISLEADING)** z:191. Now: «مؤلفه‌های بردار روی محورهای $x'$ و $y'$ تصویر شدند.» Problem: the vector is projected; its components are the result. Corrected: «بردار روی محورهای $x'$ و $y'$ تصویر شد و مؤلفه‌های تازه با سینوس و کسینوس به دست آمدند.» Also «همه با هم می‌خوانند» → «نتیجه‌های دو راه در همه موردها با هم سازگارند».

**38 (MISLEADING)** d:29. Now: «از روی $I$ تنها نمی‌توان جهت چرخش را فهمید.» Problem: known fault 3 («تنها» also means "only"). Corrected: «فقط با دانستن $I$ نمی‌توان جهت چرخش را فهمید.»

**39 (MISLEADING)** h:52, j:37. Now: «سهم سیم‌پیچ … زیاد و اندازه سهم خازن به همین مقدار کم می‌شود»؛ «سهم آن حدود $\pi/R$ است و با بزرگ شدن $R$ صفر می‌شود». Problem: a share of what? Corrected, h:52: «امپدانس سیم‌پیچ به اندازه $i\,2\pi L\,\delta\!f$ زیاد می‌شود و اندازه امپدانس خازن تقریباً به همین مقدار کم می‌شود.» j:37: «پس بخشی از انتگرال که روی نیم‌دایره است، حدود $\pi/R$ است و با بزرگ شدن $R$ به صفر میل می‌کند.»

## UNCLEAR

**40 (UNCLEAR)** f:31. Now: «عدد $n$ بردار از این دست چنین‌اند:» Problem: reads as "the number $n$ …"; subject and verb do not agree. Corrected: «عددهای مختلط متناظر با $n$ بردار از این نوع، با طول ۱، چنین‌اند:»

**41 (UNCLEAR)** e:64. Now: «میانگین آن در زمانی کوتاه تقریباً صفر است و حذف می‌شود. … پس خوانش‌های هادی از دید ناظری است …». Problem: who removes it, and how? Corrected: «گیرنده روی بازه‌ای کوتاه میانگین می‌گیرد. میانگین جمله دوم در این بازه تقریباً صفر است، پس فقط جمله نخست می‌ماند. بخش حقیقی آن $I$ و بخش موهومی آن $Q$ است. پس $I$ و $Q$ مؤلفه‌های مغناطش از دید ناظری‌اند که با بسامد مرجع می‌چرخد.»

**42 (UNCLEAR)** e:105, key idea. Now: «بردار مغناطش فقط با تفاوت دو بسامد می‌چرخد.» Problem: read alone, which two? Corrected: «در این چارچوب، بسامد زاویه‌ای چرخش مغناطش برابر است با تفاوت بسامد زاویه‌ای لارمور و $\omega$.»

**43 (UNCLEAR)** e:14. Now: «فاصله زاویه‌ای مغناطش از محور $x'$ در سه گام ۱۵ و ۳۰ و ۴۵ درجه است.» Problem: reads as three different rotations. Corrected: «فاصله زاویه‌ای مغناطش از محور $x'$ پس از گام اول ۱۵، پس از گام دوم ۳۰ و پس از گام سوم ۴۵ درجه است.»

**44 (UNCLEAR)** b:7. Now: «این ربع دور همان چیزی است که $i$ انجام می‌دهد.» Problem: $i$ was only a label until now, so this is a definition but reads as a known fact. Corrected: «اکنون می‌توانیم به $i$ معنا بدهیم. ضرب در $i$ را همین ربع دور تعریف می‌کنیم: **ضرب در $i$ بردار را ۹۰ درجه پادساعتگرد می‌چرخاند:**»

**45 (UNCLEAR)** a:39, d:27, e:43, g:29, h:5, headings. Now: «دام دو ربع روبه‌رو»؛ «آنچه یک کانال پنهان می‌کند»؛ «آنچه از دو میلیون دور می‌ماند»؛ «دو تصویر با چه فاصله‌ای»؛ «نوسان به صورت یک عدد ثابت». Problem: known fault 10; none has the word a reader would look up, and «فاصله» can be a length. Corrected: «چرا نسبت $b/a$ برای یافتن فاز کافی نیست»؛ «جهت چرخش با یک کانال معلوم نمی‌شود»؛ «حرکت مغناطش از دید ناظر چرخان»؛ «انتخاب فاصله زمانی دو تصویر»؛ «فازور: نمایش نوسان با یک عدد مختلط ثابت».

**46 (UNCLEAR)** h:26-30. Now: «مقاومت، $v=R\,j$ …» and only after the list «در این رابطه‌ها $j$ جریان است». Problem: a:17 has taught that engineers write $j$ for $i$; the reader takes it for $\sqrt{-1}$. Corrected: move the definition in front of the list: «جریان را با $j$ نشان می‌دهیم، چون $i$ در این کتاب واحد موهومی است. (این $j$ همان $j$ مهندسان برق در درس نخست نیست.) برای سه قطعه داریم:»

**47 (UNCLEAR)** m:28, m:30. Now: «اختلاف فاز دو موج مرجع به جای ۹۰ درجه، ۹۱ درجه است»؛ «دو مؤلفه هماهنگ دارد». Problem: the lessons have one complex reference; "two reference waves" appear here for the first time. «هماهنگ» says nothing exact. Corrected, before m:28: «گیرنده برای ساختن $I$ و $Q$، سیگنال را در دو موج مرجع با اختلاف فاز ۹۰ درجه ضرب می‌کند.» m:30: «… است و دو مؤلفه هم‌دامنه با اختلاف فاز ۹۰ درجه دارد.»

**48 (UNCLEAR)** z:7. Now: «اندازه آن ثابت بود و فاز آن خبر را داشت.» Problem: a riddle on the page that closes the story. Corrected: «اندازه آن ثابت بود، پس سیگنال نه قوی‌تر شده بود و نه ضعیف‌تر؛ تغییر فاز آن، اختلاف بسامد را نشان داد.»

**49 (UNCLEAR)** z:5. Now: «اگر علامت را اشتباه می‌خواند و آن را پایین می‌آورد، خطا به ۵۰۰ هرتز می‌رسید.» Problem: «آن» can be the sign. Corrected: «اگر علامت را اشتباه می‌خواند و بسامد مرجع را ۲۵۰ هرتز پایین می‌آورد، اختلاف به ۵۰۰ هرتز می‌رسید.»

**50 (UNCLEAR)** i:45, i:74. Now: «هر تابع تحلیلی، دو جواب معادله لاپلاس را رایگان به ما می‌دهد»؛ «$1/z$ فقط در یک نقطه مشکل دارد». Problem: nicknames in place of the relation. Corrected: «پس بخش حقیقی و بخش موهومی هر تابع تحلیلی، هر کدام یک جواب معادله لاپلاس است.» و «$1/z$ فقط در یک نقطه، $z=0$، تحلیلی نیست. درس بعد نشان می‌دهد که همین یک نقطه مقدار انتگرال روی مسیر بسته را تعیین می‌کند.»

**51 (UNCLEAR)** d:43. Now: «سیگنال واقعی در حال چرخش کوچک هم می‌شود. … دو نمایی را در هم ضرب می‌کنیم». Problem: «چرخش کوچک» joins at first reading; «دو نمایی» lacks its noun. Corrected: «بردار سیگنال واقعی هم می‌چرخد و هم کوتاه می‌شود. اگر ثابت زمانی این واپاشی $T_2$ باشد، دو تابع نمایی را در هم ضرب می‌کنیم:»

**52 (UNCLEAR)** c:65. Now: «به جای ۲ هر عدد درست دیگری هم می‌توان گذاشت (**قضیه دموآور**).» Problem: a bold term with no English name, no formula and no glossary row. Corrected: «برای هر عدد درست $n$ نیز $(\cos\varphi+i\sin\varphi)^n=\cos n\varphi+i\sin n\varphi$ است. این رابطه **قضیه دموآور** ([de Moivre's theorem]{.ltr}) نام دارد.»

**53 (UNCLEAR)** c:67. Now: «در زبان تازه، نسبت دو خوانش هادی $e^{-i\pi/4}$ است.» Corrected: «با این نوشتار، نسبت خوانش آخر به خوانش نخست $e^{-i\pi/4}$ است.»

**54 (UNCLEAR)** g:15. Now: «بردار هر پیکسل با اختلاف بسامد همان نقطه می‌چرخد.» Problem: "rotates with a difference". Corrected: «در چارچوب چرخان، تعداد دورهای بردار هر پیکسل در ثانیه برابر است با اختلاف بسامد لارمور آن نقطه با بسامد مرجع.»

**55 (UNCLEAR)** d:13, i:59. Now: «آن‌ها را در یک عدد جمع می‌کنیم»؛ «دو شیب … را در یک عدد مختلط جمع کنید». Problem: «جمع» is addition, and this chapter adds numbers and vectors all the time. Corrected, d:13: «آن‌ها را بخش حقیقی و بخش موهومی یک عدد مختلط می‌گیریم». i:59: «شیب $\partial E/\partial a=2a$ را بخش حقیقی و شیب $\partial E/\partial b=2b$ را بخش موهومی یک عدد مختلط بگیرید.»

**56 (UNCLEAR)** j:58. Now: «بیشینه آن در مرکز است و $T_2$ مقدار دارد.» Corrected: «این تابع در مرکز خط، $\omega=0$، بیشینه است و مقدار بیشینه برابر $T_2$ است.»

**57 (UNCLEAR)** m:22. Now: «این پیکسل ۱٫۵ واحد سیگنال دارد». Problem: its signal is 0.69; 1.5 is the sum of two magnitudes. Corrected: «جمع اندازه‌های دو سیگنال ۱٫۵ است، ولی چون فازشان فرق دارد، روشنایی پیکسل ۰٫۶۹ است؛ حتی کمتر از پیکسلی که فقط همین مقدار آب را دارد.»

**58 (UNCLEAR)** z:46, exercise 6. Now: «این رابطه چگونه تعداد ضرب‌های لازم را در جمعی که همه $W_m$ در آن هستند نصف می‌کند؟» Problem: no sum is given, so the answer («از هم کم می‌کنیم») cannot be guessed. Corrected: «فرض کنید $x_0$ تا $x_7$ هشت عدد معلوم‌اند و می‌خواهیم $\sum_{m=0}^{7}x_mW_m$ را حساب کنیم. این رابطه چگونه تعداد ضرب‌ها را از هشت به چهار می‌رساند؟»

**59 (UNCLEAR)** g:47. Now: «سه درس بعد … همین عددها را به مدار، میدان و طیف می‌برد.» Corrected: «سه درس بعد تکمیلی است و عددهای مختلط را در مدار الکتریکی، میدان مغناطیسی و طیف به کار می‌برد.»

## WISH

**60 (WISH)** small repairs, one place each. main:19 «در این فصل یاد می‌گیرید:» → «در این فصل یاد می‌گیرید که:». `ch02-map.tex`:5 → «بسامد لارمور آب چند هرتز بالاتر یا پایین‌تر از بسامد مرجع است؟». a:17 «عددی معمولی است» → «عددی حقیقی است». a:41 «مخالف هم است» → «در دو جهت مخالف‌اند». e:3 «با سرعت ۲ دور می‌شود» → «با سرعت ۲ کیلومتر بر ساعت دور می‌شود». e:40 «پادساعتگرد چرخیده می‌بیند» → «در حال چرخش پادساعتگرد می‌بیند». f:7 «پایین‌تر از آب است» → «پایین‌تر از بسامد لارمور آب است». f:57 «$k$ در هر خوانش» → «$k$ از هر خوانش تا خوانش بعدی». i:29 «این … است» → «این دو رابطه … نام دارند». z:34 «$ab>0$ است. و برای هر عدد ناصفر» → «$ab>0$ است. همچنین برای هر عدد ناصفر».

## New recurring faults, for all writers

1. **«برابر» beside a symbol means "times" or "equals".** «وتر آن $\lvert w\rvert$ برابر $\lvert z\rvert$ است» → «طول وتر برابر است با حاصل‌ضرب $\lvert w\rvert$ در $\lvert z\rvert$». With a number («۱۳۴ برابر ولتاژ کل») it is safe.
2. **«نما» is the exponent, not the power.** «انتگرال هر نمای $z$» → «انتگرال $z^n$»؛ «نمای یک‌چهارم بگیرید» → «ریشه چهارم بگیرید».
3. **«بردارهای برابر» have the same direction too.** For equal length: «بردارهای هم‌اندازه».
4. **«دو برابر کردن بسامد» changes the frequency.** For the strength: «دامنه جمله‌های با بسامد مثبت دو برابر می‌شود».
5. **«هادی» is a person and a conductor.** Beside coil, wire or resistance write «سیم‌پیچ گیرنده» or «سیم‌پیچی که هادی ساخت», never «سیم‌پیچ هادی»; for the conductor I propose «رسانا» in the whole book (coordinator to settle: the glossary row «ابررسانا» itself defines it with «هادی»).
6. **A comparative cannot carry a fraction.** «نصف بلندتر» → «ارتفاع آن نصف می‌شود».
7. **Signed Latin numbers in table cells go into `$…$`;** otherwise the sign prints on the right («63+»).

## Nicknames used as names (for `outline/picture-words.yml`)

| Now | Term |
|---|---|
| نوک میدان، نوک $B_0$ | سوی مثبت محور $z$ |
| دام (در عنوان) | نام خود خطا |
| خبر را داشت (فاز) | اختلاف بسامد را نشان داد |
| زبان تازه | نوشتار نمایی |
| مشکل دارد (تابع) | تحلیلی نیست |
| رایگان می‌دهد | برابر است با؛ جواب … است |
| فاز می‌گیرد | فاز آن … درجه است |
| تصویر خام | تصویر مختلط بازسازی‌شده |

## For the coordinator

- Glossary: the definition of «ریشه‌های واحد» has the fault of row 17; add «قضیه دموآور» if it stays bold. «موج مرجع» has no row, only «بسامد مرجع».
- «ضریب کیفیت» and the quadrature channel share the letter $Q$ in every RF chapter, not only here: settle one sentence for all (row 27).
- Row 3 affects chapters 11, 13 and 36 too: say once whether a positive offset means clockwise.

## Not checked

- The HTML version; only the print images and the sources of the figures.
- Numbers: recalculated only where a finding needed them (the ratio in b:67, the steps in c:17, the 0.1 ms candidates, 0.78 and 1.14 in answer 13). Sources and citations were not opened.
