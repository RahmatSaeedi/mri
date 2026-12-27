# Chapter 44, language review

Counts: WRONG 8, MISLEADING 22, UNCLEAR 22, WISH 6 (58 rows). Read: every sentence of the source, the words in the 13 `.tex` files, the glossary rows of ch. 44. Print: contact sheets of all pages, 11 pages at full size.
Place = letter of the file in `chapters/44/` and line (`g:13` = `_44-g-kernel.qmd`, line 13; `main` = `44-fourier-reconstruction.qmd`; `z` = closing). Terms and title: see «Terms» after the rows.

## WRONG

**W1** g:13. Now: «این کاهش به جای نمونه بستگی زیادی ندارد و از پیش معلوم است.» Problem: (1) «به جای نمونه» is read "instead of the sample"; (2) it is false: at $x=1/8$ the loss is 0 for a sample on a grid point and 7.6 per cent for one halfway ($\cos22.5^\circ=0.924$). Only its mean over all positions is known beforehand: $1-\operatorname{sinc}^2(1/8)=5$ per cent. Corrected: «اگر نمونه روی نقطه شبکه باشد، اندازه کم نمی‌شود؛ اگر درست میان دو نقطه باشد، ۷٫۶ درصد کم می‌شود. میانگین این کاهش برای همه محل‌های ممکن از پیش معلوم است: الگوی تقسیم یک مثلث است و تبدیل فوریه آن در $x=1/8$ برابر $\operatorname{sinc}^2(1/8)=0.950$ است. پس از تقسیم بر این عدد، $0.936/0.950=0.99$ می‌شود.»

**W2** b:34 (and main:5). Now: «فقط جابه‌جایی دوم نباشد: … این همان تصویر نخست مریم است.» Problem: Maryam ran one inverse transform and nothing else (main:5), so BOTH shifts were missing. The text names a case that she did not have. Corrected: «**اگر فقط جابه‌جایی دوم انجام نشود:** صفر محورها در گوشه تصویر می‌ماند. تصویر جسم چهار تکه می‌شود و هر تکه در یک گوشه است. مریم هیچ یک از دو جابه‌جایی را انجام نداده بود. تصویر او نیز همین شکل را داشت، چون نبود جابه‌جایی نخست در تصویر اندازه دیده نمی‌شود.»

**W3** f:55. Now: «اگر حاصل در نمونه‌ای بیشتر از ۱ بود، وزن آن را بر حاصل تقسیم کنید». Problem: the weight is divided by the result at every sample, also where it is below 1; as written, weights can only fall. (The program of the chapter, `pipe_menon`, also does `w = w / …` for all samples.) Corrected: «وزن هر نمونه را بر حاصل در جای همان نمونه تقسیم کنید: اگر حاصل بیشتر از ۱ باشد وزن کم می‌شود و اگر کمتر از ۱ باشد وزن زیاد می‌شود. کار را تکرار کنید تا حاصل همه‌جا نزدیک ۱ شود [@pipe1999density].»

**W4** main:28. Now: «در این شبیه‌سازی، افت سیگنال در زمان خوانش و خطای میدان آهنربا نیست.» Problem: read as "the signal loss is not the error of the magnet's field". Corrected: «در این شبیه‌سازی دو اثر در نظر گرفته نشده است: افت سیگنال در زمان خوانش، و خطای میدان آهنربا. هر دو موضوع @sec-ch45 هستند.» Same construction in j:56: «در این آزمون، افت سیگنال، خطای میدان و تأخیر گرادیان در نظر گرفته نشده بود.»

**W5** a:36. Now: «عددی را ۹ گام … دورتر از مرکز برمی‌داریم و به آن یک چهارم $s(0)$ می‌افزاییم.» Problem: «برمی‌داریم» is "we remove". Corrected: «عددی را انتخاب می‌کنیم که ۹ گام در راستای $k_x$ و ۶ گام در راستای $k_y$ از مرکز فاصله دارد، و یک‌چهارم $s(0)$ را به آن می‌افزاییم.»

**W6** j:60 (key idea). Now: «از سطرهای منظم و خط‌های شعاعی یک تصویر به دست می‌آید … نسبت … در هر دو فایل $1.50$ است.» Problem: the two images are not one image: noise and the corners of $k$-space differ (j:40), and the measured ratios are 1.496 and 1.509. Corrected: «اگر هر عدد با $\mathbf k$ واقعی و با وزنی برابر سطح سهم خود در جمع بیاید، جای لوله‌ها، جهت تصویر و نسبت روشنایی در بازسازی سطرهای منظم و خط‌های شعاعی یکی می‌شود. در این آزمون نسبت روشنایی لوله بزرگ به آب در هر دو فایل، در حد نوفه، $1.5$ است.»

**W7** h:48. Now: «زاویه طلایی در @sec-ch13 خط‌ها را … پخش می‌کند.» Problem: chapter 13 gives the angle 111.25° and the golden ratio but never uses the name «زاویه طلایی»; the glossary has no row. The reader looks for a term that is not there. Corrected: «اگر تعداد خط از پیش معلوم نباشد، زاویه هر خط شعاعی را ۱۱۱٫۲۵ درجه بیشتر از خط پیش می‌گیرند (@sec-ch13). این زاویه **زاویه طلایی** ([golden angle]{.ltr}) نام دارد و خط‌ها را پس از هر تعداد، تقریباً با فاصله برابر پخش می‌کند.»

**W8** z:59. Now: «همکاری برنامه گریدینگ تازه‌ای نوشته است.» Problem: «همکاری» is "cooperation" (fault known since ch. 27). Corrected: «یکی از همکاران برنامه تازه‌ای برای نگاشت به شبکه نوشته است.»

## MISLEADING

**M1** «اندازه» has two meanings, twice in one table. c:51 «فاز شطرنجی، اندازه درست» (magnitude) and c:55 «اندازه نادرست در یک راستا» (size); b:38 «تغییر اندازه تصویر»; b:45 heading «اندازه را آخر از همه بگیرید» is read "measure the size last". Rule: magnitude is always «تصویر اندازه» or «قدر مطلق»; size is «ابعاد». Corrected: b:38 «تغییر تعداد پیکسل‌های تصویر»; b:45 «تصویر اندازه را در مرحله آخر بسازید»; b:49 «تصویر اندازه را در مرحله آخر بسازید»; c:1 «ابعاد، جهت و جای درست تصویر»; c:51 «نقشه فاز شطرنجی، تصویر اندازه درست»; c:55 «ابعاد نادرست در یک راستا»; j:13 «قدر مطلق هر پیکسل را حساب کن و سطر نخست را در پایین بکش»; main:11 «تصویری با ابعاد و جهت درست».

**M2** b:47. Now: «تصویر اندازه فاز را دور می‌ریزد، یعنی یکی از دو عددی را که در هر پیکسل اندازه گرفته‌ایم.» Problem: read "the image of the size of the phase"; a pixel is calculated, not measured. Corrected: «در تصویر اندازه، فاز کنار گذاشته می‌شود، یعنی یکی از دو عددی که برای هر پیکسل حساب کرده‌ایم.»

**M3** b:20, b:22, b:36, b:53, z:35. Now: «تابع تبدیل فوریه سریع نمی‌داند …»، «تابع تبدیل فوریه، صفر هر دو محور را … می‌خواهد». Problem: «تابع» here is a routine of a library; «تابع تبدیل» is the settled term for transfer function (ch. 4). Corrected: heading b:20 «قرارداد برنامه تبدیل فوریه»; b:22 «برنامه تبدیل فوریه سریع نشانی از جای $k=0$ در فایل ندارد. نخستین عدد را مربوط به $k=0$ می‌گیرد و خروجی را هم از $x=0$ آغاز می‌کند»; b:36 «برنامه هر $k$ را $k+N/2$ می‌گیرد»; b:53 «برنامه تبدیل فوریه، صفر هر دو محور را در آغاز آرایه فرض می‌کند.»

**M4** «مستقیم» has two meanings: c:22, c:53 «تبدیل مستقیم» (forward transform) and from e:50 on «جمع مستقیم» (direct sum). «تبدیل مستقیم» occurs in no finished chapter. Corrected: c:22 «اگر به اشتباه به جای تبدیل وارون، خود تبدیل فوریه (با علامت منفی در نما) را حساب کنیم»; c:53 «تبدیل وارون، با علامت مثبت در نما».

**M5** f:1 (heading). Now: «وزن هر نمونه: سطحی از فضای $k$ که نماینده آن است». Problem: says that the area represents the sample. Corrected: «وزن هر نمونه: سطحی از فضای $k$ که نمونه نماینده آن است».

**M6** f:57, j:50, j:51 «وزن‌های سطحی»، «وزن سطحی». Problem: «سطحی» is "superficial"; the same weights are also called «وزن‌های حلقه‌ای» and «$\lvert k\rvert$». One name: «وزن متناسب با $\lvert k\rvert$» for spokes, «وزن برابر سطح» in general. Corrected: f:57 «وزن‌های متناسب با $\lvert k\rvert$، با سهم مرکز $\pi h^2/6$، اختلاف کمتری داشتند ($1.0$ درصد). برای یک مسیر مارپیچی هشت‌بازویی برعکس بود: اختلاف با وزن‌های برابر سطح $4.8$ و با تکرار $2.3$ درصد شد»; j:50 «جای درست، وزن متناسب با $\lvert k\rvert$، سهم مرکز $\pi h^2/4$».

**M7** «گوشه» has two meanings: the corners of the square $k$-space (from f:45 on) and quarters of a round phantom, which has no corner (a:5, a:7, a:46 «چهار گوشه فانتوم»). Corrected: a:7 «این‌ها یک‌چهارم آرایه‌اند: ربع بالا و راست. آیا ربع بالا و راست تصویر سیاه می‌شود؟»; a:46 «میانگین روشنایی در هر یک از چهار ربع فانتوم حداکثر ۲ درصد تغییر می‌کند. هیچ ربعی سیاه نیست. در عوض لبه‌ها در هر چهار ربع آسیب می‌بینند».

**M8** «رونوشت» (17 times, also h:64, figure `ch44-kernel`). Problem: finished chapters 4 and 18 call the same thing «نسخه‌های تصویر / طیف», and g:21 sends the reader to ch. 4 for it. One word in the whole book. Corrected: «نسخه تکراری تصویر», short «نسخه»: g:21 «نمونه‌برداری در فضای $k$ نسخه‌های تکراری تصویر را می‌سازد (@sec-ch04). دنباله نسخه همسایه روی تصویر می‌افتد و تقسیم آن را حذف نمی‌کند»; figure label «نسخه همسایه».

**M9** g:83. Now: «گریدینگ دقیق همان تصویر نادرست را زودتر می‌دهد.» Problem: «دقیق همان» is read "exactly that same". Corrected: «اگر وزن‌ها یا مسیر نادرست باشند، تصویر نادرست است، حتی اگر خطای محاسبه ناچیز باشد.»

**M10** g:25, g:81. Now: «$\alpha$ بار کوچک‌تر»، «$2.6$ و … $4.1$ بار کوچک‌تر». Problem: "times smaller" is no operation (section 4). Corrected: g:25 «گام شبکه را بر $\alpha$ تقسیم می‌کنیم»; g:81 «تعداد نقطه‌های شبکه آن در دو بعد $0.39$ و در سه بعد $0.24$ برابر شبکه با $\alpha=2$ است».

**M11** z:128. Now: «خطای سهم $\pi h^2/6$ حدود ۱۶ برابر و خطای $\pi h^2/4$ چهار برابر کم می‌شود.» Same fault. Corrected: «خطا با سهم $\pi h^2/6$ به حدود یک‌شانزدهم و با سهم $\pi h^2/4$ به یک‌چهارم می‌رسد.»

**M12** h:60. Now: «سطح مربع $4/\pi$ سطح دایره است». Problem: the word that makes it a ratio is missing. Corrected: «سطح مربع $4/\pi$ برابر سطح دایره محاط در آن است، پس نسبت دو نوفه $1.155/\sqrt{4/\pi}=1.02$ است.»

**M13** d:18. Now: «قله آن در تصویر ۲ میلی‌متری کم‌رنگ‌تر از واقع است.» Problem: in a grey image «کم‌رنگ» is read "lighter" (rule after ch. 15). Corrected: «بیشترین روشنایی آن در تصویر با پیکسل ۲ میلی‌متری کمتر از مقدار واقعی است.» Also f:14 «میانگین را پررنگ‌تر از تفاوت کرده بود» → «سهم میانگین دو پیکسل را در جمع بیشتر از سهم تفاوت آن‌ها کرده بود».

**M14** d:57. Now: «نسبت می‌تواند ۶۴ برابر خطا داشته باشد.» Corrected: «نسبت سیگنال به نوفه ممکن است ۶۴ برابر مقدار درست، یا یک‌شصت‌وچهارم آن، به دست آید.»

**M15** d:48. Now: «واریانس جمع، جمع واریانس‌هاست.» Problem: true only for independent noise, and this same lesson shows dependent noise (d:20). Corrected: «چون نوفه نمونه‌های فضای $k$ مستقل است، واریانس جمع آن‌ها با جمع واریانس‌ها برابر است.»

**M16** c:18. Now: «برای همین اندازه گرادیان را با فانتومی با ابعاد معلوم تنظیم می‌کنند.» Problem: read "for this same size". Corrected: «به همین دلیل، شدت گرادیان را با تصویر فانتومی تنظیم می‌کنند که ابعاد آن معلوم است.»

**M17** i:47 (heading). Now: «آزمون جفت بودن». Problem: «جفت» is reserved for pairing (decisions, after ch. 2); nothing is paired here. Corrected: «آزمون ترانهاده مزدوج». i:49 «این روش‌ها فرض می‌کنند …».

**M18** i:45. Now: «پس تصویری بهتر از آن ممکن است.» Problem: «ممکن است» is read "maybe" and the sentence looks unfinished. Corrected: «با ۲۵ خط، نمونه‌هایی که از تصویر بازسازی‌شده حساب می‌شوند با داده اندازه‌گیری‌شده ۲۴٫۶ درصد اختلاف دارند. پس می‌توان تصویری یافت که با داده سازگارتر باشد.»

**M19** e:9. Now: «پس $k_y$ به اندازه $0.43$ گام نادرست ثبت می‌شود.» Problem: the recording is right; the reconstruction uses a wrong place. Corrected: «پس برنامه برای این نمونه $k_y$ را $0.43$ گام بیشتر از مقدار واقعی می‌گیرد.» And e:17: «برای نقطه $(0,\ 48)$ میلی‌متر», because with $x\ne0$ the error of $k_x$ also counts.

**M20** h:12. Now: «خط‌هایی روشن ظاهر می‌شوند که شعاعی از نقطه دور می‌شوند … **رگه‌های شعاعی**». Problem: «خط» is the measured spoke; here lines of the picture are meant, and nothing moves. «رگه‌های شعاعی» beside «خط‌های شعاعی» mixes data and picture. Corrected: «از آنجا به بعد نوارهای باریک روشنی در تصویر هست که در راستای شعاع از نقطه بیرون می‌آیند. به هر یک از آن‌ها **رگه** ([streak artifact]{.ltr}) می‌گوییم.»

**M21** z:222. Now: «بازسازی با شبکه‌های آموخته». Problem: «شبکه» was the grid for the whole chapter. Corrected: «بازسازی با شبکه‌های عصبی در @sec-ch47».

**M22** h:16. Now: «در اینجا همان انرژی در راستاهای زیاد پخش می‌شود.» Problem: no energy is defined, and nothing shows that it is "the same". Corrected: «در اینجا اثر داده‌های خوانده‌نشده در راستاهای بسیار پخش می‌شود و در هیچ راستایی نسخه کاملی از جسم نمی‌سازد.»

## UNCLEAR

**U1** main:9, 11 and tables e:33, f:39, h:36, j:29, j:46. «روشنایی», «سیگنال» and bare «آب»، «لوله بزرگ به آب» stand for one quantity; e:40 has «سیگنال» outside the phantom, where only the picture has a value. Settle: **سیگنال** = what the phantom gives (water = 1); **روشنایی** = value of a pixel of the magnitude image; «شدت» for neither. Add to main:9: «در این فصل روشنایی یعنی مقدار پیکسل در تصویر اندازه.» Headers: «نسبت روشنایی لوله بزرگ به آب»، «روشنایی آب». e:40: «بیرون از فانتوم روشنایی صفر نیست، در حالی که باید باشد.»

**U2** main:3. The four people come without profession (rule after ch. 1). Corrected: «مریم، فیزیک‌دان گروه، می‌خواهد برنامه بازسازی دستگاه رومیزی را پیش از رسیدن داده واقعی بیازماید. زهره، مهندس مکانیک، نقشه یک فانتوم را می‌کشد: … هادی، مهندس الکترونیک، سیگنال آن را با برنامه شبیه‌ساز می‌سازد …»؛ main:9 «نیلوفر، کارشناس تصویربرداری، …».

**U3** main:5. «فانتوم چهار تکه شده و در گوشه‌ها افتاده است.» The phantom is whole; its image is not. Corrected: «تصویر فانتوم چهار تکه شده و هر تکه در یک گوشه است.» Also a:62, b:65.

**U4** main:24. «یک عدد از فضای $k$ در تصویر چه می‌کند» → «چه اثری در تصویر دارد».

**U5** a:34 heading «دست بردن در یک عدد». Idiom for falsifying. → «تغییر یک عدد».

**U6** a:30. «برای فانتوم زهره این مقدار $0.487$ است» but a:36 uses $0.487$ as if it were $s(0)$; it is $s(0)\,\Delta k_x\Delta k_y$. Corrected a:36: «سهم $s(0)$ در هر پیکسل $0.487$ بود. پس موج تازه در همه پیکسل‌ها دامنه $0.487/4=0.12$ دارد.»

**U7** b:36. «پیکسل شماره $n$ در $(-1)^n$ ضرب می‌شود»: counted from where? z:111 has $(-1)^{n-N/2}$. Corrected: «پیکسلی که $n$ پیکسل از مرکز فاصله دارد در $(-1)^n$ ضرب می‌شود».

**U8** c:5, c:20, d:48, g:93: «از … می‌آید» hides the relation (fault 8). Corrected: c:5 «گام $k$ ابعاد تصویر را تعیین می‌کند»; c:20 «علامت نما و ترتیب سطرها جهت تصویر را تعیین می‌کنند»; d:48 «عددهای ستون نوفه با یک قاعده حساب شده‌اند»; g:93 «خطای آن نتیجه نسخه‌های تکراری تصویر است که دنباله آن‌ها روی تصویر می‌افتد».

**U9** c:32. «قاب … به چپ متمایل است» is "tilted". → «مرکز قاب یک میلی‌متر، یعنی نیم پیکسل، در سمت چپ $x=0$ است».

**U10** c:38, m:18, z:31. «داده را در فازی ضرب کنیم». One multiplies by a number of modulus 1, not by an angle. Corrected: «داده را در ضریب فاز $e^{-i2\pi\mathbf k\cdot\mathbf r_0}$ ضرب کنیم»; z:31 «داده را در چه ضریب فازی ضرب کنیم؟».

**U11** d:30. «شدت پنجره را پیوسته تنظیم می‌کند». → «تعیین می‌کند پنجره لبه‌های داده را چقدر ضعیف کند؛ $a$ هر مقدار مثبتی می‌تواند باشد».

**U12** e:29, z:76. «سهم موج‌های بلند از اندازه گذشت»: tall or long? Also idiom. Corrected: «سهم موج‌های با طول موج بلند بسیار بیشتر از مقدار درست شد»; z:76 «سهم موج‌های با طول موج بلند و کوتاه».

**U13** e:38. «ستون سوم باید ۱ و ستون چهارم نزدیک صفر باشد»: the reader must count columns, and from which side? Corrected: «نسبت آب نزدیک لبه به آب وسط باید ۱ و نسبت بیرون فانتوم به آب نزدیک صفر باشد.» Same in g:79: «سهم نسخه‌ها، بیشترین مقدار در لبه تصویر و در یک راستاست …؛ اختلاف با جمع مستقیم برای تصویر فایل دوم است.»

**U14** f:20. «نماینده حلقه میان شعاع‌های … اند. … سهم هر نمونه $\pi/4$.» No subject, no verb. Corrected: «هشت نمونه روی دایره‌ای به شعاع ۱ هستند. این هشت نمونه با هم نماینده حلقه میان شعاع‌های $0.5$ و $1.5$ هستند. سطح حلقه $\pi(1.5^2-0.5^2)=2\pi$ است، پس هر نمونه نماینده سطح $\pi/4$ است.» f:23: «با وزن، سهم مرکز $\pi$ از $3\pi$ است، یعنی یک‌سوم.»

**U15** g:51. «برای هشت جفت $\alpha$ و $W$», but the table below shows seven. The program also tests $\alpha=2$, $W=5$. Corrected: «برای هفت جفت @tbl-ch44-error و نیز $\alpha=2$ و $W=5$، مقدار $\beta$ را تغییر دادیم …»

**U16** g:53, 65, b:24 ff., j:5, m:32. «گام» is the grid step (most uses), the stage of a procedure («گام ۵ … در $\alpha=2$») and the task of the reader. Use «مرحله» for the procedure: «تا مرحله ۵ درست باشد»؛ «مرحله ۵ را هم نمی‌توان کنار گذاشت»؛ j:44, j:46 «مرحله به مرحله». «گام شما» may stay as the fixed label of the book.

**U17** g:15, 63. **جبران افت هسته** is bold once and never used again; step 5 describes it without the name, and «افت هسته» does not say what falls. Corrected g:15: «در پایان، هر پیکسل را بر تبدیل فوریه الگو تقسیم کن. … این تقسیم کاهش روشنایی به سوی لبه تصویر را اصلاح می‌کند و **جبران افت هسته** ([deapodization]{.ltr}) نام دارد»; step 5: «جبران افت هسته: هر پیکسل را بر $c(x)\,c(y)$ تقسیم کنید.»

**U18** g:25. $\alpha$ gets no name, though m:36, k:40 speak of choosing it. Corrected: «$\alpha$ را **ضریب ریز کردن شبکه** ([grid oversampling factor]{.ltr}) می‌نامیم. این کار با بیش‌نمونه‌برداری خوانش فرق دارد: نمونه تازه‌ای ثبت نمی‌شود و فقط شبکه محاسبه ریزتر است.»

**U19** i:22, 24, 38. «۳۵ درصد خطا» of what? «پیکان دوم» depends on the reading direction. Header «داده تصویر تازه در برابر داده نخست» is not understood. Corrected: caption «جمع موج‌ها با علامت مثبت (پیکان $\mathbf A^H$) جسم را پس نمی‌دهد؛ حل معادله‌ها پس می‌دهد»; header «اختلاف نمونه‌های حساب‌شده از تصویر با داده (درصد)»; i:22 «اختلاف نسبی با جسم هنوز ۳۵ درصد است» (writer: confirm the base).

**U20** k:23. «پس از تبدیل راستای کامل می‌توان مقطع به مقطع پیش رفت.» → «راستایی که همه نمونه‌های آن ثبت شده است نخست تبدیل می‌شود. پس از آن هر برش جداگانه بازسازی می‌شود.» For an image slice the book writes «برش», also m:22 «یک برش از سر».

**U21** z:64–86. «پایان درس هم‌نام», but the labels («یک عدد»، «وزن»، «خط‌ها و نوفه»، «پاسخ دو فایل») are not the names of the lessons. Use the lesson links (`@sec-ch44-a-wave` …) as labels.

**U22** z:142. «… به هم نزدیک می‌کند و خطای بیشینه را کمتر.» Verb lost; also «خطای بیشینه» → «بیشترین خطا». Corrected: «این انتخاب خطای لبه و خطای درون تصویر را به هم نزدیک و بیشترین خطا را کمتر می‌کند.»

## WISH

**X1** g:39. «هسته در لبه خود ناگهان قطع می‌شود» → «مقدار هسته در لبه بازه ناگهان به صفر می‌رسد».

**X2** j:44, i:26, headings. «هر گام سهم خود را داشت» → «اثر هر مرحله بر نسبت روشنایی»; «زبان ماتریس» → «نمونه‌برداری به شکل ضرب ماتریسی».

**X3** j:3. «هیچ یک چیزی درباره نقشه زهره نمی‌داند» → «در هیچ یک از نقشه زهره استفاده نشده است».

**X4** h:46, g:105. «تصویربرداری تند»، «بازسازی تند» in narration → «سریع» (in Hadi's speech it may stay); h:52 «هدر می‌رود» → «نوفه را کمتر از حد ممکن کاهش می‌دهد».

**X5** k:19. «جمع مربع‌ها» → «جمع مجذورها» (glossary, ch. 34).

**X6** «یک چهارم»، «سه چهارم»، «یک سوم» → «یک‌چهارم»، «سه‌چهارم»، «یک‌سوم»: finished chapters always join them; this chapter never does for «یک چهارم».

## Terms

**Title.** Proposed: «بازسازی تصویر: از نمونه‌های فضای $k$ تا پیکسل» (pattern of 29 and 36; no transliteration; covers both files and 3D). `outline/chapters.yml` still has a third version, «بازسازی فوریه (۲بعدی/۳بعدی) و گریدینگ غیرکارتزین».

**gridding = «نگاشت به شبکه»** (full: «نگاشت به شبکه منظم»). «نگاشت» is taught in ch. 3 for exactly this kind of linear operation; «شبکه‌بندی» would suggest dividing a body into elements. No finished chapter uses «گریدینگ», so only 44 and the unwritten 43, 45, 46, 48 change. If the coordinator keeps «گریدینگ», only the title must change.

| Concept | Write | Remarks |
|---|---|---|
| density compensation | «وزن جبران چگالی» (ch. 15) | keep; at f:33 say «چگالی نمونه‌ها», because «چگالی» is also that of the object (a:26); then «وزن نمونه» |
| convolution kernel | «هسته پخش» | keep; in each lesson the first use is «هسته پخش», because «هسته» is the nucleus in this book; later chapters: never «کرنل» |
| deapodization, roll-off | «جبران افت هسته» | keep, use it (U17) |
| oversampling | readout: «بیش‌نمونه‌برداری خوانش»; grid: «شبکه ریز»، «ضریب ریز کردن شبکه» | two concepts (U18) |
| zero filling | «افزودن صفر» | settled in ch. 4, consistent here |
| spoke = radial line | «خط شعاعی» | one term; «پره» is only the RF pulse of ch. 33 |
| golden angle | «زاویه طلایی» | W7 |
| non-uniform FFT | «تبدیل فوریه سریع غیریکنواخت» | keep; for samples write «با فاصله نابرابر»; not «نایکنواخت» |
| field of view / matrix | «میدان دید» in mm; «تعداد پیکسل‌ها» for the size of the matrix | never «ماتریس تصویر»: «ماتریس» is $\mathbf A$ |
| pixel / voxel | pixel in 2D, voxel in 3D | used correctly |
| ringing | «نوسان گیبس» | consistent |
| aliasing | «آلیاسینگ»; in the picture «تاخوردگی تصویر»; the repeated images «نسخه‌ها» | M8 |

**«شبکه».** Three senses in volume 6. Grid: always «شبکه منظم» or «شبکه ریز» at the first use in a paragraph; neural: always «شبکه عصبی», also in «شبکه عصبی بازشده»، «شبکه عصبی تغییراتی» (47, 49); computers: «شبکه رایانه‌ای» (43). «خارج از شبکه» alone reads "off-line": write «نمونه‌های بیرون از نقطه‌های شبکه» (heading e:1, i:5; map figure).

**«خط»، «سطر»، «نقطه».** «سطر» is both a line of $k$-space and a row of the picture (b:65, c:24, d:14). Write «سطر داده» and «سطر تصویر» where both occur: c:24 «سطر شماره صفر تصویر را در بالا می‌کشند»; d:14 «با ۶۴ سطر داده». «نقطه» is a grid point, a point object and a display point: «نقطه شبکه»، «جسم نقطه‌ای»، «پیکسل» (h:12 «تصویر یک جسم نقطه‌ای»). «نمونه» is clear throughout; «وزن» is clear after M6.

## Glossary changes

- `gridding`: fa «نگاشت به شبکه»; note «بازسازی تصویر از نمونه‌هایی که روی نقطه‌های شبکه منظم نیستند: پخش هر نمونه با یک هسته روی شبکه‌ای منظم، تبدیل فوریه سریع، و تقسیم تصویر بر تبدیل هسته.»
- `convolution kernel`: note «تابع کوتاهی که تعیین می‌کند هر نمونه به هر نقطه نزدیک شبکه چه سهمی می‌دهد.»
- `deapodization`: note «تقسیم هر پیکسل بر تبدیل فوریه هسته پخش، برای اصلاح کاهش روشنایی به سوی لبه تصویر.»
- `Kaiser-Bessel kernel`: the present note («بیرون از میدان دید بسیار کوچک») is false just outside the field of view; note «هسته‌ای کوتاه که تبدیل فوریه آن در محل نسخه‌های تکراری تصویر بسیار کوچک است.»
- `streak artifact`: fa «رگه»; note «نوار باریکی در تصویر که وقتی تعداد خط‌های شعاعی کم است از جزء روشن بیرون می‌آید.»
- `non-uniform FFT`: note «محاسبه سریع تبدیل فوریه وقتی فاصله نمونه‌ها برابر نیست.»
- `density compensation`: note «وزنی متناسب با سطحی از فضای $k$ که هر نمونه نماینده آن است.» (a weight, not «وزن‌دهی»)
- `zero filling`: the note «افزودن صفر به انتهای داده» is wrong for $k$-space, where zeros go around the centre: «افزودن صفر به لبه‌های داده پیش از تبدیل فوریه، برای محاسبه نتیجه در نقطه‌های بیشتر؛ جزئیات تازه نمی‌سازد.»
- `Ram-Lak ramp filter`: «تصویربرداری تصویری-پسگرد» is not understandable; use «پس‌افکنی فیلترشده».
- New rows, ch. 44: `direct summation` «جمع مستقیم»; `grid oversampling factor` «ضریب ریز کردن شبکه»; `filtered back-projection` «پس‌افکنی فیلترشده»; `Toeplitz matrix` «ماتریس توپلیتس»; `Hamming window` «پنجره همینگ»; `Blackman window` «پنجره بلکمن». New, ch. 13: `golden angle` «زاویه طلایی». Missing in the whole glossary: `pixel` «پیکسل», `voxel` «وکسل» (coordinator chooses the chapter).
- «جمع مستقیم» (e:50) is bold without its English name.

## Print faults

- Images p13, p27, p33 and p35: about the lower quarter to third of the page is empty.
- Displayed formula cut from its sentence: printed p9 to p10 («پس:», then a figure, then the formula); printed p35 to p36 («پس داده خام چنین است:»).
- Persian in `\text{…}`: e:14 «خطای فاز», k:10 «بایت» (in print the word stands on the left of the product). Write $\delta\varphi=2\pi\,\delta\mathbf k\cdot\mathbf r$ and define $\delta\varphi$ in the sentence; put «بایت» into the sentence.
- Table k:51 says BART 1.0.01; the reference list prints version 1.0.00. One is wrong (expert).
- `ch44-round`: «در هر خانه», but text and caption say «نقطه شبکه».

## New recurring faults for all writers

- «X نیست» after a list of things left out of a model is read as an identity: «در نظر گرفته نشده است».
- «به جای نمونه» for "on the position of the sample" is "instead of": «به محل نمونه».
- «اندازه» is magnitude and size: in chapters with images «تصویر اندازه» and «ابعاد».
- «برمی‌داریم» for "take" is "remove"; «سطحی» as an adjective of area is "superficial".
- "Independent of the position" must be tested at the two extreme positions.
- "This is what the person in the scene saw" is tested against exactly what the scene says the person did.
- A caption does not number columns or arrows; it names them.

## Nicknames for `picture-words.yml`

- «دست بردن در» → تغییر دادن
- «وزن سطحی|وزن‌های سطحی» → وزن برابر سطح سهم نمونه
- «آزمون جفت بودن» → آزمون ترانهاده مزدوج
- «زبان ماتریس» → به شکل ضرب ماتریسی
- «شبکه‌های آموخته» → شبکه‌های عصبی
- «رونوشت» → نسخه تکراری تصویر
- «از اندازه گذشت» → بیشتر از مقدار درست شد

## Not checked

Printed numbers, except those recalculated by hand in W1, M10, M12, M19; the content of the cited papers; how the proposed terms fit chapters 45 to 49, which are still first drafts (searched by word only); code listings; the plan and the companion programs (opened only for W3 and U15). Not every page was seen at full size.
