# Chapter 3, review of the Persian editor

**Counts:** WRONG 9, MISLEADING 23, UNCLEAR 18, WISH 1 (collected); glossary: 13 rows to change, 3 to add. All sentences,
the labels of the 12 figures and the 42 printed pages (p08 to p49) were read.

File names are shortened: `main` = `chapters/03-linear-algebra.qmd`; `a` … `z` = `chapters/03/_03-a-columns.qmd` …
`_03-z-closing.qmd`. Line numbers are those of the files now.

## WRONG

**W1 (WRONG)** The name of the winning arrangement: a:62, b:17, b:76, e:89, h:3, h:44, h:56, i:55, z:7; labels in `ch03-columns.tex`:5, `ch03-lines.tex`:36, `ch03-error.tex`:17. Now: «سیم‌پیچ‌ها در دو سر [لوله‌ها]»، «هر سیم‌پیچ را به یک سر لوله‌ها می‌برم». Problem: the «سر» of a tube is its end, along its length. A coil at the ends of the tubes would receive both tubes equally: the opposite of the matrix. `ch03-error` shows the coils on the outer left and right **sides** of the pair. Corrected: name of the arrangement everywhere «سیم‌پیچ‌ها در دو طرف». h:3 «نگه‌دارنده را عوض می‌کنم و سیم‌پیچ‌ها را در دو طرف لوله‌ها می‌گذارم، هر کدام کنار یکی از لوله‌ها.» a:62 «هادی سیم‌پیچ‌ها را به دو طرف لوله‌ها می‌برد، هر کدام کنار یکی از لوله‌ها.» b:17 «در سمت چپ، سیم‌پیچ‌ها در دو طرف لوله‌ها هستند.» z:7 «سیم‌پیچ‌ها را به دو طرف لوله‌ها ببرید.» b:76, e:89 «ماتریس سیم‌پیچ‌های دو طرف». h:44 «برای سیم‌پیچ‌های دو طرف». Tables: «دو سیم‌پیچ در دو طرف»؛ «سیم‌پیچ‌ها در دو طرف».

**W2 (WRONG)** main:34. Now: «نه درس نخست مسیر اصلی است». Problem: reads "it is **not** the first lesson that is the main route" (trap «نه»; `check_terms` does not have «درس» in its list). Corrected: «۹ درس نخست مسیر اصلی‌اند و پاسخ پرسش هادی در درس نهم کامل می‌شود.»

**W3 (WRONG)** e:82, key idea. Now: «در مسئله وارون، مؤلفه پاسخ در راستای این بردار بر مقدار ویژه تقسیم می‌شود، و خطای آن نیز.» Problem: the component of the **data** is divided; the result is the component of the answer. «مسئله وارون» has not been introduced. Corrected: «ماتریس مربعی، بردار ویژه را فقط در مقدار ویژه آن ضرب می‌کند. اگر بردارهای ویژه یک پایه بسازند، در حل $\mathbf A\mathbf x=\mathbf b$ مختصه $\mathbf b$ روی هر بردار ویژه، همراه با خطای آن، بر مقدار ویژه متناظر تقسیم می‌شود.»

**W4 (WRONG)** c:93. Now: «ماتریس چرخش بی‌خطر است، چون ستون‌هایش بر هم عمودند.» Problem: orthogonal columns are not enough: $\begin{pmatrix}1&0\\0&0.01\end{pmatrix}$ has them, and its inverse multiplies an error by 100. «بی‌خطر» is a nickname. Corrected: «ماتریس چرخش خطا را بزرگ نمی‌کند، چون ستون‌هایش بر هم عمود و همگی به طول ۱ هستند. ستون‌های $\mathbf S$ بر هم عمود نیستند. ولی شاید بتوان مسئله هادی را در محورهای دیگری نوشت.»

**W5 (WRONG)** i:24. Now: «عبارت $\beta^2\lvert\mathbf x\rvert^2$ باقی‌مانده معادله‌های $\beta x_k=0$ است.» Problem: it is the sum of the squares of the residuals, not the residual. Corrected: «عبارت $\beta^2\lvert\mathbf x\rvert^2$ برابر است با جمع مجذورهای باقی‌مانده‌های معادله‌های $\beta x_k=0$. پس ضریب‌های این معادله‌ها را زیر سطرهای $\mathbf A$ و صفرها را زیر $\mathbf b$ می‌نویسیم.»

**W6 (WRONG)** z:11, table. Now: «ماتریس ضرب در بردار». Problem: order of the words; it is not the name of an operation. Corrected: «ضرب ماتریس در بردار».

**W7 (WRONG)** z:124 (derivation 1, step 3). Now: «$\mathbf A$ بردارهای عمود بر $\mathbf v_1$ را میان خودشان جابه‌جا می‌کند» and «دست‌کم یک ریشه و پس یک بردار ویژه». Problem: «میان خودشان جابه‌جا» is a permutation; «و پس» is not Persian. Corrected: «بنابراین $\mathbf A$ هر بردار عمود بر $\mathbf v_1$ را به برداری می‌برد که باز بر $\mathbf v_1$ عمود است.» and «… دست‌کم یک ریشه و در نتیجه دست‌کم یک بردار ویژه $\mathbf v_1$ می‌دهد.»

**W8 (WRONG)** e:55. Now: «هیچ بردار حقیقی‌ای نیست که پس از ربع دور در راستای خودش بماند.» Problem: the zero vector does. Corrected: «هیچ بردار حقیقی ناصفری پس از ربع دور در راستای پیشین خود نمی‌ماند.»

**W9 (WRONG)** e:77. Now: «@eq-ch03-decomposition برای این ماتریس وجود ندارد.» Problem: an equation does not "exist for" a matrix; the decomposition does not exist. Corrected: «با این بردارها پایه نمی‌توان ساخت، پس این ماتریس تجزیه ویژه (@eq-ch03-decomposition) ندارد.»

## MISLEADING

**10 (MISLEADING)** g:75. Now: «رتبه می‌گوید اندازه‌گیری چند ترکیب مستقل از مجهول‌ها را می‌بیند.» Can mean: combinations that are "independent **of** the unknowns". Corrected: «رتبه برابر است با تعداد ترکیب‌های خطی مستقلی که اندازه‌گیری درباره مجهول‌ها به ما می‌دهد.» Same place: «تعداد بردارهای مستقل این مجموعه» (there are infinitely many) → «بیشترین تعداد بردارهای مستقل خطی در این مجموعه، یعنی **بُعد** آن، برابر است با تعداد ستون‌ها منهای رتبه.» Derivation 5: «فضای پوچ آن دست‌کم $n-p$ بردار مستقل دارد» → «بُعد فضای پوچ آن دست‌کم $n-p$ است».

**11 (MISLEADING)** f:32, and e, g:75, z:15, derivations 4 to 6. «مستقل» is used at least six times and never defined; beside «خطای مستقل» (statistics, h:64) it has a second meaning. The definition already stands at f:32 without its name. Corrected (f:32): «… یعنی هیچ ستونی ترکیب خطی ستون‌های دیگر نباشد. چنین ستون‌هایی را **مستقل خطی** ([linearly independent]{.ltr}) می‌نامند.» Afterwards «مستقل خطی» for vectors, «مستقل» for errors. «ترکیب خطی» itself: name it at a:19, after @eq-ch03-columns: «چنین جمعی را **ترکیب خطی** ([linear combination]{.ltr}) ستون‌ها می‌نامند.»

**12 (MISLEADING)** main:7, main:24, `ch03-map.tex`:6, main:33. «مخلوط شدن» for the superposition of signals. In a scene with two tubes of water, «هادی این مخلوط شدن را پیش‌تر با یک میلی‌لیتر آب اندازه گرفته است» reads as mixing the water. Corrected, main:7: «هر سیم‌پیچ سیگنال هر دو لوله را با هم دریافت می‌کند. هادی پیش‌تر با یک میلی‌لیتر آب اندازه گرفته است که هر لوله در هر سیم‌پیچ چه ولتاژی می‌سازد.» main:24: «ترکیب سیگنال‌ها، چرخش و تغییر محورها را با ماتریس بنویسید و وارون آن‌ها را بیابید؛». main:33: «نخست رابطه حجم‌ها و خوانش‌ها را با ماتریس می‌نویسیم و وارون می‌کنیم.» Figure: «خوانش‌ها چگونه از حجم‌ها\\به دست می‌آیند و برعکس؟».

**13 (MISLEADING)** main:16. Now: «ولی حجم‌ها یک میلی‌لیتر جابه‌جا شده‌اند.» Can mean: one millilitre of water moved. Corrected: «ولی حجم‌های محاسبه‌شده یک میلی‌لیتر تغییر کرده‌اند.» Also f:55 «همه پاسخ را جابه‌جا کند» → «همه مؤلفه‌های پاسخ را تغییر دهد».

**14 (MISLEADING)** a:3. Now: «سیم‌پیچ‌ها ۱ و ۰٫۹ میلی‌ولت نشان دادند.» In a text with «سیم‌پیچ ۱» this is first read as "coils 1 and …". Corrected: «خوانش سیم‌پیچ ۱ برابر ۱ میلی‌ولت و خوانش سیم‌پیچ ۲ برابر ۰٫۹ میلی‌ولت شد. سپس همان آب را به محل لوله ۲ برد؛ این بار خوانش‌ها ۰٫۹ و ۱ میلی‌ولت بود.» Add here the name used later without introduction (d:36, m, z): «این عددها **حساسیت** سیم‌پیچ‌ها به هر محل‌اند.»

**15 (MISLEADING)** d:58. Now: «مختصات سیگنال در این پایه $\mathbf f_k^{H}\mathbf x$ است، یعنی مقدار هر بسامد در سیگنال.» «مقدار بسامد» is its value in hertz. Corrected: «مختصات سیگنال در این پایه $\mathbf f_k^{H}\mathbf x$ است: عددی مختلط که دامنه و فاز مؤلفه‌ای از سیگنال با بسامد شماره $k$ را می‌دهد.»

**16 (MISLEADING)** e:31, heading. Now: «چرا خطای هادی ده برابر شد». Alone it says that Hadi made a mistake. Corrected: «چرا خطای تفاضل ده برابر می‌شود».

**17 (MISLEADING)** e:35. Now: «تفاضل حجم‌ها در خوانش‌ها ده برابر ضعیف می‌شود.» (a multiple of a decrease). Corrected: «تفاضل خوانش‌ها، بر حسب میلی‌ولت، یک‌دهم تفاضل حجم‌ها بر حسب میلی‌لیتر است. برای یافتن تفاضل حجم‌ها باید تفاضل خوانش‌ها را در ۱۰ ضرب کنیم، و خطای آن هم در ۱۰ ضرب می‌شود.»

**18 (MISLEADING)** g:17 caption. Now: «هر ماتریس دو در دو، دو راستای عمود بر هم در ورودی را به دو راستای عمود بر هم در خروجی می‌برد». Read alone: **any** two perpendicular directions; that is true only for special matrices. The scale sentence is a broken chain. Corrected: «برای هر ماتریس حقیقی دو در دو می‌توان دو راستای عمود بر هم در ورودی یافت که خروجی آن‌ها نیز بر هم عمود است. مقدارهای منفرد، طول نیم‌محورهای بیضی خروجی‌اند. مقیاس رسم دایره چهار برابر مقیاس رسم بیضی است.»

**19 (MISLEADING)** h:60. Now: «هر دو آرایش تازه خواسته گروه، ۰٫۲ میلی‌لیتر، را برآورده می‌کنند.» «آرایش تازه خواسته گروه» is read as one chain. Corrected: «در هر دو آرایش تازه، بزرگ‌ترین خطای هر حجم کمتر از ۰٫۲ میلی‌لیتر است، همان که گروه می‌خواست.»

**20 (MISLEADING)** h:13. Now: «اگر طول بردار خطا ثابت و جهت آن دلخواه باشد، خطای پاسخ یک بیضی پر می‌کند». «یک بیضی پر» is read as a filled ellipse, then the verb is lost; with a fixed length and two readings only the boundary is reached. Corrected: «اگر طول بردار خطای خوانش از $\lvert\mathbf e\rvert$ بیشتر نباشد و جهت آن دلخواه باشد، بردار خطای پاسخ همه نقطه‌های درون و روی یک بیضی را می‌گیرد که نیم‌محورهای آن $\lvert\mathbf e\rvert/\sigma_k$ است». Caption h:15: «ناحیه پاسخ‌هایی که با خطای خوانش به طول **حداکثر** ۰٫۱ میلی‌ولت ممکن‌اند، …».

**21 (MISLEADING)** h:35. Now: «$\kappa$ به یکای کل خوانش‌ها هم بستگی ندارد.» Reads: "the unit of the total reading". Corrected: «اگر یکای همه خوانش‌ها را با هم عوض کنیم، $\kappa$ تغییر نمی‌کند.»

**22 (MISLEADING)** h:64. Now: «خطای معمول میانگین $N$ خوانش $\sqrt N$ برابر کوچک‌تر است.» Corrected: «خطای معمول میانگین $N$ خوانش برابر است با خطای معمول یک خوانش تقسیم بر $\sqrt N$.» The next step divides the **largest** error, 1 ml, by 5 and calls the result typical (also i:51 to 58, where the column is headed «بزرگ‌ترین خطای هر حجم»). Corrected header: «خطای هر حجم ($\mathrm{ml}$)»; caption: «چهار چاره برای سیم‌پیچ‌های کنار هم. عددها بزرگ‌ترین خطای ممکن‌اند، جز سطر نخست که برآوردی از خطای معمول میانگین است.» The question asks for «کمتر از ۰٫۲», and 25 repetitions give 0.2: write «دست‌کم ۲۵ بار».

**23 (MISLEADING)** h:72, key idea. Now: «بزرگ‌ترین ضریب خطای مطلق پاسخ $1/\sigma_{\min}$ است و …» (factor of what, between which quantities?). Corrected: «طول بردار خطای پاسخ حداکثر برابر است با طول بردار خطای خوانش‌ها تقسیم بر کوچک‌ترین مقدار منفرد. خطای نسبی پاسخ حداکثر برابر است با حاصل‌ضرب عدد وضعیت، $\sigma_{\max}/\sigma_{\min}$، در خطای نسبی خوانش‌ها.»

**24 (MISLEADING)** i:72. Now: «پس جریمه برای جریان، خود خواسته است». Read as «خودخواسته» (voluntary). Corrected: «در طراحی سیم‌پیچ، جریان بسیار بزرگ مطلوب نیست، حتی اگر میدان را اندکی بهتر کند. پس کوچک ماندن جریان خود یکی از هدف‌های طراحی است و جریمه آن را بیان می‌کند.»

**25 (MISLEADING)** i:45 and caption i:47. Now: «جمع آن‌ها در $\beta$ حدود ۰٫۲ کمینه است … هیچ مقدار $\beta$ به ۰٫۲ میلی‌لیتر نمی‌رسد.» Two different 0.2 side by side, and it is not $\beta$ that reaches a volume. Corrected: «جمع دو خطا نزدیک $\beta=0.2\ \mathrm{mV/ml}$ کمینه می‌شود و در آنجا ۰٫۷۳ میلی‌لیتر است. پس با هیچ مقداری از $\beta$، خطای پاسخ به ۰٫۲ میلی‌لیتر نمی‌رسد.» Caption: «… جمع دو خطا برای همه مقدارهای $\beta$ بیش از سه برابر ۰٫۲ میلی‌لیتر است.»

**26 (MISLEADING)** m:26 and m:44. Now: title «دو سیم‌پیچ با اندازه یکسان و فاز متفاوت»; «دو سیم‌پیچ که در تصویر اندازه تقریباً یکسان دیده می‌شوند». The first is about the size of the coils; the second has no grammar. Corrected title: «حساسیت‌هایی با اندازه نزدیک و فاز متفاوت». m:44: «گاهی اندازه حساسیت دو سیم‌پیچ تقریباً یکسان است، ولی به کمک فاز می‌توان سیگنال دو محل را کاملاً از هم جدا کرد. برای همین در تصویربرداری موازی، نقشه حساسیت را با عددهای مختلط، یعنی با اندازه و فاز، ثبت می‌کنند (@sec-ch18).»

**27 (MISLEADING)** f:53. Now: «بخش دیگر، درون فضای ستونی، به شکل پاسخ نادرست پدیدار می‌شود و دیده نمی‌شود.» Appears and is not seen. Corrected: «بخش دیگر خطا درون فضای ستونی است: پاسخ را تغییر می‌دهد، ولی هیچ اثری در باقی‌مانده ندارد.»

**28 (MISLEADING)** f:3. Now: «به شکل عدد هشت انگلیسی … دو حلقه که سیم در آن‌ها در دو جهت مخالف می‌چرخد»، «این سیم‌پیچ $0.5x_1-0.5x_2$ را می‌خواند». The wire does not turn. Corrected: «سیم‌پیچ سوم هادی به شکل رقم [8]{.ltr} لاتین است: دو حلقه که جهت پیچیدن سیم در آن‌ها مخالف یکدیگر است. … پس خوانش این سیم‌پیچ برابر است با $0.5x_1-0.5x_2$.»

**29 (MISLEADING)** j:3, j:17. Now: «از هر نقطه نمونه ۱۶ عدد»، «سیگنال نمونه‌ای یکنواخت به شعاع ۹». In this chapter «نمونه» is also a signal sample (a:39, d:52) and an example. Corrected: j:3 «از هر نقطه جسم ۱۶ عدد می‌دهد»; j:17 «سیگنال جسمی یکنواخت به شعاع ۹ سانتی‌متر را حساب می‌کنیم. ماتریس داده برای هر نقطه جسم یک سطر و برای هر کانال یک ستون دارد.» z, data table: «شعاع آرایه ۱۴ و شعاع جسم ۹ سانتی‌متر».

**30 (MISLEADING)** `ch03-lowrank.tex`:9. Now: «هر مقدار حدود یک‌سوم کمتر از قبلی». In the figure this holds only in the middle: the second value is about 0.9 of the first, the last three are almost equal. Corrected label: «در این بخش، هر مقدار حدود دوسوم مقدار پیشین».

**31 (MISLEADING)** i:12 (also z:177, «مسائل وضعیت‌بد»). Now: «پاسخ‌های وضعیت‌بد معمولاً با مؤلفه‌های بزرگ در جهت‌های ضعیف همراه‌اند.» A matrix or a problem has a condition, not an answer; «جهت ضعیف» is a nickname. Corrected: «وقتی ماتریس بدحالت است، خطای خوانش معمولاً مؤلفه‌های بزرگی در راستای بردارهای $\mathbf v_k$ با مقدار منفرد کوچک می‌سازد. پس …» (for «بدحالت» see G1.)

**32 (MISLEADING)** z:94, print p. 42. Now: «ضریب تفاضل $0.5$ است، پس به جای ۲، ۱ میلی‌لیتر.» Printed «۲، ۱», read as a list or as ۲٫۱. Corrected: «ضریب تفاضل $0.5$ است؛ پس تفاضل، که بدون منظم‌سازی ۲ میلی‌لیتر بود، ۱ میلی‌لیتر گزارش می‌شود.»

## UNCLEAR

**33 (UNCLEAR)** «سیم‌پیچ می‌بیند» in sentences that are read alone: e:37 (bold), e:88, g:75, z:97; «ضعیف دیده می‌شوند» in main:33 and `ch03-map.tex`:7. In the speech of Hadi and in the scenes it may stay. Corrected e:37: «**در خوانش سیم‌پیچ‌های کنار هم، تفاضل حجم‌ها فقط با ضریب ۰٫۱ ظاهر می‌شود.**» e:88: «چرا خطای تفاضل حجم‌ها با دو سیم‌پیچ کنار هم بزرگ است، ولی خطای جمع آن‌ها کوچک؟» z:97: «این بار جمع حجم‌ها ضریب ۰٫۱ دارد و خطای آن بزرگ می‌شود.» Map: «کدام ترکیب حجم‌ها\\در خوانش‌ها ضعیف است؟».

**34 (UNCLEAR)** d:13 and z:169 (derivation 6). «سایه عمودی آن بر محور»؛ «سایه آن بر بردارهای پیشین». Term of Persian textbooks: «تصویر قائم». Corrected d:13: «مختصه بردار روی هر محور، اندازه علامت‌دار **تصویر قائم** ([orthogonal projection]{.ltr}) آن بر محور است (سایه‌ای که نور عمود بر محور می‌سازد)، یعنی …». Derivation 6: «از هر ستون، تصویر قائم آن بر بردارهای یکه پیشین را کم می‌کنیم و طول حاصل را به ۱ می‌رسانیم.» (there «باقی‌مانده» also collides with the residual). f:17 can use the term: «$\mathbf A\hat{\mathbf x}$ تصویر قائم $\mathbf b$ بر فضای ستونی است.»

**35 (UNCLEAR)** c:7. «ستون‌های ماتریس، تصویر دو بردار واحد محورهاست.» «تصویر» here is the output of the map, elsewhere the MR image; everywhere else «بردار یکه». Corrected: «ستون‌های ماتریس، خروجی نگاشت برای دو بردار یکه محورها هستند.»

**36 (UNCLEAR)** `ch03-projection.tex`:14 «صفحه ستون‌ها» and caption f:15 «نزدیک‌ترین نقطه صفحه». The text has just introduced «فضای ستونی». Label: «فضای ستونی $\mathbf A$». Caption: «هیچ پاسخی هر سه خوانش را دقیقاً نمی‌سازد. در پاسخ کمترین مربعات، $\mathbf A\hat{\mathbf x}$ نزدیک‌ترین نقطه فضای ستونی به خوانش‌هاست و باقی‌مانده بر این فضا عمود است.»

**37 (UNCLEAR)** f:17. «جمع مجذورهای باقی‌مانده‌ها … این روش **کمترین مربعات** است.» The reader is not told that مربع and مجذور are one thing, so the name is not explained. Add: «(مجذور را مربع هم می‌گویند؛ نام روش از همین‌جاست.)»

**38 (UNCLEAR)** b:69, key idea. «این ضریب‌ها در مقایسه با وارون درایه‌های ماتریس بزرگ‌اند.» «وارون درایه‌ها» beside «ماتریس وارون» confuses. Corrected: «هرچه راستای دو ستون ماتریس به هم نزدیک‌تر باشد، با همان طول ستون‌ها، این ضریب‌ها بزرگ‌ترند.»

**39 (UNCLEAR)** c:29. «دو محور دیگر نیز همین‌طورند.» Reads: the other two axes also stay fixed. Corrected: «در چرخش به دور $x$ یا $y$ نیز مؤلفه همان محور ثابت می‌ماند.» c:61 «چرخش‌های در صفحه استثنا هستند» → «چرخش‌های یک صفحه استثنا هستند». c:56 «پالس دوم به دور همین محور می‌چرخاند» → «پالس دوم مغناطش را به دور همین محور می‌چرخاند».

**40 (UNCLEAR)** c:48. «پالس ۹۰ درجه $x'$» is used as a name in the text, the figure, the self-test and exercise 3, but never explained. Add at c:43: «چنین پالسی را پالس $x'$ می‌نامیم.» Same box: «در زمان $t$» → «پس از زمان $t$».

**41 (UNCLEAR)** c:79, exercise 1. «آینه‌ها هم ماتریس متعامد دارند.» Term: «بازتاب». Corrected: «بازتاب نسبت به یک خط یا یک صفحه (مانند آینه) نیز ماتریس متعامد دارد.» Answer 1: «یعنی صفحه را نسبت به خط $x_1=x_2$ بازتاب می‌دهد».

**42 (UNCLEAR)** e:8 and caption e:10. «بیشتر بردارها هم کشیده می‌شوند و هم می‌چرخند»: true for about two thirds of the directions; near the difference axis they shrink. «اولی ۱٫۹ برابر» has no owner. Corrected e:8: «تقریباً همه بردارها می‌چرخند و طول آن‌ها نیز تغییر می‌کند، و خروجی آن‌ها نزدیک محور جمع قرار می‌گیرد. ولی بردارهای دو راستا نمی‌چرخند و فقط طولشان تغییر می‌کند: محور جمع و محور تفاضل.» Caption: «… طول بردار هم‌راستا با محور جمع در ۱٫۹ و طول بردار هم‌راستا با محور تفاضل در ۰٫۱ ضرب می‌شود.»

**43 (UNCLEAR)** e:59. «$\boldsymbol\Lambda$ ماتریسی است که مقدارهای ویژه روی قطر آن و صفر در جاهای دیگر آن است.» Corrected: «مقدارهای ویژه را به همان ترتیب روی قطر ماتریس $\boldsymbol\Lambda$ می‌گذاریم؛ درایه‌های دیگر آن صفرند.» i:31 «ماتریس سمت چپ قطری است و درایه‌های آن» → «… و درایه‌های قطر آن».

**44 (UNCLEAR)** d:24. «هر بردار $n$ مؤلفه‌ای را بتوان فقط به یک صورت با ترکیب آن‌ها نوشت»: at most, or exactly one? Corrected: «مجموعه‌ای از $n$ بردار یک **پایه** است، اگر هر بردار $n$ مؤلفه‌ای را بتوان دقیقاً به یک صورت به شکل ترکیب خطی آن‌ها نوشت.»

**45 (UNCLEAR)** g:54, g:71, h:33. «بردارهای ویژه جمع و تفاضل‌اند»، «$\mathbf v_1$ همچنان جمع و $\mathbf v_2$ تفاضل است»، «خوانش‌ها تقریباً در راستای جمع». A vector is not a sum. Corrected: «بردارهای ویژه آن $\mathbf q_1$ و $\mathbf q_2$ در @eq-ch03-sumdiff هستند»; «$\mathbf v_1$ همچنان در راستای محور جمع و $\mathbf v_2$ در راستای محور تفاضل است. سیم‌پیچ سوم مقدار منفرد محور جمع را تغییر نداد، ولی …»; h:33 «… نزدیک به کران بالا، یعنی ۱۹. علت آن است که بردار خوانش‌ها تقریباً در راستای محور جمع و بردار تغییر آن‌ها در راستای محور تفاضل بود.»

**46 (UNCLEAR)** i:79. «جلوتر رفتن یعنی برازش نوفه» (further in which direction?), «این قاعده به نام مروزوف». Corrected: «اگر $\beta$ را از این هم کوچک‌تر کنیم، پاسخ به نوفه داده‌ها نیز برازش می‌یابد. این قاعده **اصل اختلاف مروزوف** نام دارد.» i:73 «به شکل‌هایی بهتر از «پاسخ کوتاه»» → «و معمولاً شرط‌هایی مناسب‌تر از کوتاه بودن بردار پاسخ به کار می‌رود».

**47 (UNCLEAR)** i:37, i:41. «کسر دوم همان پاسخ بدون منظم‌سازی است» → «کسر دوم، مختصه پاسخ بدون منظم‌سازی روی $\mathbf v_k$ است». «نه‌دهم تفاضل حجم‌ها را حذف کرده است» → «۹۰ درصد تفاضل حجم‌ها را حذف کرده است». Heading i:68 «کجا منظم‌سازی درست است» → «منظم‌سازی در چه مسئله‌هایی سودمند است».

**48 (UNCLEAR)** j, one thing with several names. Heading «تقریب ماتریس با رتبه کم» (also z:95 «رتبه کم», the map) against the term «تقریب رتبه‌پایین» → heading «درس تکمیلی: تقریب رتبه‌پایین». «جمع لایه‌ها» → «ماتریس به صورت جمع ماتریس‌های رتبه ۱». Table j:29 «خطای نسبی نسبت به سیگنال» → «نسبت خطا به سیگنال بدون نوفه (درصد)». j:33 «چهار جمله آخر بیشتر نوفه‌اند» → «بخش بزرگ‌تر چهار جمله آخر نوفه است». j:21 «ضریب‌ها را در طول تصویر نیز تغییر می‌دهد» (during? along?) → «ضریب‌ها را از یک مکان به مکان دیگر در راستای خوانش نیز تغییر می‌دهد» (check against the paper).

**49 (UNCLEAR)** z:162 to z:206 (derivations 5, 6, 8). «بردار یکه‌ای مانند $\mathbf w$ در هر دو فضا هست» (only one space was named) → «… هم در فضای پوچ $\mathbf B$ است و هم ترکیب خطی $\mathbf v_1$ تا $\mathbf v_{p+1}$». «$\mathbf R$ زیر قطر صفر است» → «همه درایه‌های زیر قطر $\mathbf R$ صفر است؛ چنین ماتریسی را بالامثلثی می‌نامند». «داده‌های تک‌دقت» → «عددهای با دقت ساده ([single precision]{.ltr})». «زیر پالسی در راستای $x'$» (below a pulse) → «هنگام پالسی که میدان آن در راستای $x'$ است».

**50 (UNCLEAR)** z, answers and table. z:89 «بردار دوم $i$ برابر بردار نخست است» → «بردار دوم برابر است با حاصل‌ضرب $i$ در بردار نخست». z:88 «پالس نخست آن را» (no owner) → «پالس نخست مغناطش را». z:20 «ضریب $\sigma_k^2/(\sigma_k^2+\beta^2)$» → «ضرب مؤلفه $k$ پاسخ در $\sigma_k^2/(\sigma_k^2+\beta^2)$». z:113 «دو سیم‌پیچ دور» → «دو سیم‌پیچ در دو طرف». **Print p. 40, table 3.5:** the index $k$ of $\sum_k$ in the first row touches the exponent of $\mathbf A^{-1}$ in the second: write $x_1\mathbf a_1+\dots+x_n\mathbf a_n$. No other table has touching cells, and I found no digit or sign on the wrong side.

## WISH

**51 (WISH)** small repairs. main:25 «جهت‌هایی … آن‌ها را قوی یا ضعیف می‌کند» → «راستاهایی را بیابید که ماتریس بردارهای آن‌ها را بیشتر یا کمتر از بقیه بزرگ می‌کند». main:26 «با هم نمی‌خوانند» → «با هم سازگار نیستند». a:7 «دو خوانش را … و آن را» → «دو خوانش را زیر هم می‌نویسیم و این ستون را یک بردار می‌دانیم». b:29, b:30 «ضرب و از هم کم می‌کنیم» → «ضرب می‌کنیم و دومی را از اولی کم می‌کنیم» (b:30: «و اولی را از دومی»). c:3 «می‌ایستد» → «قرار می‌گیرد». e:65 and g:85: «برو، ضرب کن، بازگرد»، «بخوان، تقسیم کن، بگذار» → «بروید، ضرب کنید، بازگردید» (the book says «شما»). f:9 «می‌گویند ۶ و ۴» → «پاسخ دو معادله نخست ۶ و ۴ میلی‌لیتر است». g:7 «اجازه دارند … داشته باشند» → «می‌توانند … داشته باشند». h:38 «عدد وضعیت خوب» → «عدد وضعیت کوچک». m:10 «مجهول‌ها $c$ و $g$ و معادله‌ها چهارتا هستند» → «دو مجهول $c$ و $g$ و چهار معادله داریم». z:241 «نتیجه راه‌ها … سازگارند» → «نتیجه‌های این راه‌ها … سازگارند». z:155 «از مجهول‌ها کمتر» → «از تعداد مجهول‌ها کمتر».

## Glossary (rows with first_chapter 3)

| Row | Now | Fault | Proposed |
|---|---|---|---|
| **G1** ill-conditioned | وضعیت‌بد | Not a Persian word form («ماتریس وضعیت‌بد»، «وضعیت‌بد بودن»); clashes with «بدوضع», which other chapters and the row «بدوضعی» (ill-posedness) use | **بدحالت**: «ماتریس یا مسئله‌ای با عدد وضعیت بزرگ، که در آن خطای نسبی کوچک داده می‌تواند خطای نسبی بزرگ پاسخ بسازد.» Keep «بدوضع» for ill-posed only. Used only in this chapter so far (6 places) |
| **G2** matrix exponential | نمای ماتریسی | By our own rule «نما» is the exponent: this says "matrix exponent". Chapters 9 and 19 already have «نمایی ماتریس» | **نمایی ماتریس**؛ the definition stays |
| eigenvector | «برداری که جهت آن … تغییر نمی‌کند» | False for a negative eigenvalue; nonzero is missing | «بردار ناصفری که نگاشت خطی فقط آن را در یک عدد ضرب می‌کند.» |
| eigenvalue | «… را تنها در آن مقیاس می‌کند» | Word for word; «تنها» | «عددی که ماتریس، بردار ویژه متناظر را در آن ضرب می‌کند.» |
| determinant | «مساحت یا حجم را در چه عددی ضرب می‌کند» | It can be negative | «عددی وابسته به ماتریس مربعی؛ قدر مطلق آن برای ماتریس حقیقی، ضریب تغییر مساحت یا حجم است.» |
| regularization | «قید/جریمه … مسئله بدوضع» | Slash; in the chapter the problem is ill-conditioned | «افزودن شرط یا جریمه‌ای که در داده نیست، برای پایدار کردن پاسخ مسئله بدحالت یا بدوضع.» |
| Tikhonov | «جریمه نرم دوم جواب برای مهار بزرگ‌شدن آن» | «نرم» is never defined in the chapter; «دوم» reads as "the second" | «منظم‌سازی با افزودن مضربی از مجذور طول پاسخ به جمع مجذورهای باقی‌مانده.» |
| least squares | «بازمانده‌ها» | The row residual says «باقی‌مانده» | «یافتن پاسخی که جمع مجذورهای باقی‌مانده را کمینه می‌کند.» |
| singular value decomposition | «به دو پایه متعامد»؛ «مقادیر» | They are orthonormal; the other row says «مقدارهای منفرد» | «نوشتن هر ماتریس به صورت حاصل‌ضرب یک ماتریس یکانی، ماتریس قطری مقدارهای منفرد و ترانهاده مزدوج یک ماتریس یکانی دیگر.» |
| pseudoinverse | «جواب کمترین‌مربعات کمینه‌نرم» | Chain without a verb | «ماتریسی که به هر بردار داده، کوتاه‌ترین پاسخ کمترین مربعات را نسبت می‌دهد.» |
| normal matrix | «به‌طور یکانی قطری‌شدنی» | Word for word | «ماتریسی که با ترانهاده مزدوج خود جابه‌جا می‌شود و پایه‌ای متعامدیکه از بردارهای ویژه دارد.» |
| QR decomposition | «به یک یکانی و یک بالامثلثی» | Nouns are missing | «نوشتن ماتریس به صورت حاصل‌ضرب ماتریسی با ستون‌های متعامدیکه و ماتریسی بالامثلثی.» |
| orthogonal projection (no chapter) | تصویر تعامدی؛ «نگاشت نزدیک‌ترین نقطه یک بردار روی یک زیرفضا» | The definition has no meaning; textbooks say «تصویر قائم» | **تصویر قائم**: «نزدیک‌ترین نقطه یک زیرفضا به بردار داده‌شده.» first_chapter 3 |

To add, first_chapter 3: «مستقل خطی» (linearly independent), «ترکیب خطی» (linear combination), «بُعد» (dimension). The other rows are the
words of Persian textbooks. «پایه متعامدیکه», «ماتریس چرخش» (also «دوران») and «ردّ» (also «اثر») are good; keep them.

## New recurring faults, for all writers

1. **«مستقل از …» means "independent of …".** «چند ترکیب مستقل از مجهول‌ها» → «چند ترکیب خطی مستقل، ساخته‌شده از مجهول‌ها». For vectors «مستقل خطی», for errors «مستقل».
2. **«سر» of a tube, coil or magnet is its end.** For beside it: «دو طرف»، «کنار».
3. **A property of the matrix is not a property of the answer.** «پاسخ بدحالت»، «جهت ضعیف» → «ماتریس بدحالت»، «راستایی با مقدار منفرد کوچک».
4. **«جابه‌جا شدن» of a number reads as motion of the thing** (volume, field, coil) → «تغییر کردن». For a map: «… را به … می‌برد».
5. **«نه» before any noun**, not only before a unit: «نه درس نخست» → «۹ درس نخست»؛ «نه‌دهم» → «۹۰ درصد».
6. **"There exist two directions" is not "every two directions".** «هر ماتریس دو راستای عمود را …» → «برای هر ماتریس دو راستای عمود بر هم وجود دارد که …».
7. **«اندازه» beside a coil is its size.** For the modulus: «اندازه حساسیت»، «اندازه سیگنال».

## Nicknames used as names (for `outline/picture-words.yml`)

| Now | Term |
|---|---|
| مخلوط شدن (سیگنال‌ها) | ترکیب خطی سیگنال‌ها؛ دریافت هم‌زمان سیگنال هر دو لوله |
| جهت ضعیف | راستایی با مقدار منفرد کوچک |
| سایه (بردار) | تصویر قائم |
| آینه (ماتریس)، آینه می‌کند | بازتاب |
| جمع لایه‌ها | جمع ماتریس‌های رتبه ۱ |
| صفحه ستون‌ها | فضای ستونی |
| پاسخ وضعیت‌بد | پاسخ مسئله بدحالت |
| ماتریس بی‌خطر | ماتریسی که خطا را بزرگ نمی‌کند |

## For the coordinator

- G1 and G2 change words of the whole book; settle them before chapters 5, 9, 17, 18, 46 and 47 are written.
- The title says «تبدیل‌ها», the chapter teaches «نگاشت خطی» and never explains «تبدیل». Proposed title: «جبر خطی: ماتریس، تجزیه ویژه و SVD».
- Add «درس» and «دهم» to the trap «نه» in `picture-words.yml`.

## Not checked

- The HTML version, and the paper behind the compression from 32 to 6 channels (row 48).
- Numbers: recalculated only where a sentence depended on them (table of the three arrangements, the three-coil answer, 1.6 and
  93, 82 and 40, 0.35 and 0.053: all agree with the text). The 16-channel simulation and the curve of $\beta$ were only read from the figures.
- That «تصویر قائم» and «بدحالت» are the usual textbook words is my judgement; no textbook was opened.
