# Chapter 1, review of the Persian editor

**Counts:** 13 WRONG, 27 MISLEADING, 15 UNCLEAR, 2 WISH; 57 rows.

File names are shortened: `main` is `chapters/01-calculus-vector-calculus.qmd`; `a:38` is line 38 of
`chapters/01/_01-a-derivative.qmd`, and so on for `b` to `z`. Text after «Corrected» is ready to paste; where a row gives
a part of a sentence, the rest stays as it is, with its references.

**General judgement.** The Persian is clean and calm. The scene, Hadi's wrong but reasonable answer, the mountain map, the
ring and its shadow, the can, the coil in the store room and the rejected order all work and should stay. The page images
show no fault of bidi, sign or digit. The faults fall into five families: (1) the place of the dish is given as "10 cm from
the centre", which is true only on the axis; (2) «میدان محوری» stands both for the field ON the axis and for the
component ALONG it; (3) «خمیدگی» replaces the term «مشتق دوم»; (4) «یکنواخت» stands both for "uniform" and for "at a
constant rate"; (5) short sentences whose first words are read in another way («به جای حسگر»، «به سرعت دست»، «از جمله‌هایی»).

## WRONG

**1 (WRONG)** main:3-5, the first two paragraphs of the book. Now: «هادی سیم‌پیچی گرد به شعاع …»؛ «ریلی گذاشته که درست در راستای محور سیم‌پیچ است»؛ «زهره ظرف کوچک آب را در همان فاصله ۱۰ سانتی‌متری گذاشته، ولی ۳ سانتی‌متر کنار محور».
Problem: (a) the first word of the book is a name that is also "conductor", directly before «سیم‌پیچ», and no page before it introduces the people. (b) «در راستای محور» only says parallel to the axis; the rail lies ON it. (c) The only distance named is «۱۰ سانتی‌متری مرکز»; the dish is 10.4 cm from the centre. What is equal is the distance from the plane of the coil. (d) The 100 turns stand only in the figure.
Corrected: «هادی، مهندس الکترونیک گروه، سیم‌پیچی گرد با ۱۰۰ دور و شعاع ۱۰ سانتی‌متر ساخته و جریان ۵ آمپر از آن گذرانده است. حسگر میدان مغناطیسی را روی ریلی گذاشته که درست روی محور سیم‌پیچ قرار دارد. پس میدان را فقط در نقطه‌های روی محور اندازه گرفته است. در نقطه‌ای از محور که ۱۰ سانتی‌متر از صفحه سیم‌پیچ فاصله دارد، اندازه میدان ۱٫۱۱ میلی‌تسلا و راستای آن همان راستای محور است.»
«زهره، مهندس مکانیک گروه، ظرف کوچک آب را در همان فاصله ۱۰ سانتی‌متری از صفحه سیم‌پیچ گذاشته است، ولی ظرف روی محور نیست و ۳ سانتی‌متر از آن فاصله دارد (@fig-ch01-setup). می‌پرسد میدان در محل ظرف چقدر است.» (Hadi's answer stays.)

**2 (WRONG)** Same fault later: i:54, m:45, z:3, z:250. Now: «میدان در ۱۰ سانتی‌متری مرکز»؛ «ظرف در ۵ سانتی‌متری مرکز»؛ «۱۰ سانتی‌متر از مرکز و ۳ سانتی‌متر کنار محور». Problem: as in 1(c); in table i:54 the distance from the centre is different in each row. Corrected, i:54: «دو راه محاسبه میدان در فاصله ۱۰ سانتی‌متر از صفحه سیم‌پیچ؛ …». m:45: «ظرف در ۵ سانتی‌متری صفحه سیم‌پیچ». z:3: «۱۰ سانتی‌متر از صفحه سیم‌پیچ و ۳ سانتی‌متر از محور آن». z:250: «۱۰ سانتی‌متر از صفحه سیم‌پیچ، ۳ سانتی‌متر از محور».

**3 (WRONG)** j:43. Now: «سه خمیدگی $B_z$ در سه راستا با هم صفر می‌شوند.» Problem: reads "all three become zero at the same time". Their SUM is zero; the next sentence needs them to be non-zero. Corrected: «نتیجه مهم این است: جمع مشتق‌های دوم $B_z$ در سه راستای عمود بر هم صفر است. در مرکز سیم‌پیچ آزمایشی، $B_z$ در راستای محور بیشینه است، پس مشتق دوم آن در این راستا منفی است. در نتیجه جمع دو مشتق دوم دیگر مثبت است. به دلیل تقارن، این دو با هم برابرند، پس هر دو مثبت‌اند و $B_z$ از محور به سوی سیم‌ها زیاد می‌شود.»

**4 (WRONG)** i:42, caption of the answer. Now: «خط‌های میدان با دور شدن از سیم‌پیچ از هم باز می‌شوند؛ به همین دلیل میدان در محل ظرف کمی ضعیف‌تر از میدان روی محور است و با آن زاویه ۱۳ درجه می‌سازد.» Problem: the spreading explains the direction and the decrease along $z$, not why the field beside the axis is weaker than on it; that follows from the sign of the second derivative (in the middle plane it is stronger). «آن» can be the field or the axis. Corrected: «خط‌های میدان با دور شدن از سیم‌پیچ از هم باز می‌شوند؛ به همین دلیل میدان در محل ظرف با محور زاویه ۱۳ درجه می‌سازد. اندازه آن نیز کمی کوچک‌تر از میدان روی محور است.»

**5 (WRONG)** i:70. Now: «کرل یک پره کوچک را در جریان آب توصیف می‌کند.» Problem: curl does not describe a blade. «پره» is one blade, not the wheel, and «در هر دو طرف» reads "on both sides". Corrected: «برای دیدن معنای کرل، چرخ پره‌دار کوچکی را در جریان آب تصور کنید. اگر کرل سرعت آب در محل چرخ صفر نباشد، چرخ به دور محور خودش می‌چرخد و سرعت زاویه‌ای آن نصف کرل است. نکته مهم در @fig-ch01-wheels این است: در هر دو شکل، آب روی مسیرهای دایره‌ای حرکت می‌کند، ولی چرخ فقط در یکی از آن‌ها به دور خودش می‌چرخد.» Labels in `ch01-wheels.tex`:12, 21: «چرخ می‌چرخد»؛ «چرخ به دور خودش نمی‌چرخد».

**6 (WRONG)** a:38. Now: «هر دو ستون به عددی نزدیک ۱۶٫۶۶ می‌رسند.» Problem: the columns are negative; the sign has just been explained. Corrected: «هر دو ستون به عددی نزدیک $-16.66$ میلی‌تسلا بر متر نزدیک می‌شوند.»

**7 (WRONG)** d:32, d:34. Now: «چرا جمع مشتق، تغییر کل را می‌دهد»؛ «$V$ خود یک مشتق است. تغییرهای پیاپی میدان را جمع می‌کنیم:». Problem: it is the integral of the derivative, not a sum of derivatives; and $V$ is $-N_sA$ times a derivative. The step from strips to changes is not said. Corrected heading: «چرا انتگرال مشتق، تغییر کل را می‌دهد». Text: «ولتاژ با مشتق میدان متناسب است. پس مساحت هر نوار با تغییر میدان در همان بازه متناسب است، و به جای نوارها می‌توانیم تغییرهای پیاپی میدان را جمع کنیم:»

**8 (WRONG)** c:5. Now: «میدان … در هر سانتی‌متر حدود ۰٫۱۶۷ میلی‌تسلا کم می‌شود.» Problem: says that every centimetre takes the same amount, which is the mistake the lesson is about; table 1.1 gives 0.155 for the first one. Corrected: «میدان در ۱۰ سانتی‌متر ۱٫۱۱۱ میلی‌تسلا است و آهنگ کاهش آن در همین نقطه ۰٫۱۶۷ میلی‌تسلا بر سانتی‌متر است.»

**9 (WRONG)** e:83. Now: «هر سانتی‌متر حدود ۴ میکروتسلا از میدان کابل کم می‌کند.» Problem: the first centimetre removes 3.3 and the next ones less; a centimetre removes nothing. The size 4.0 has no unit, and the gradient is that of the size of the field at the sensor. Corrected: «در محل حسگر، گرادیان اندازه میدان کابل $(-2.4,\,-3.2)$ میکروتسلا بر سانتی‌متر است. این بردار درست رو به کابل است و اندازه آن $\sqrt{2.4^2+3.2^2}=4.0$ میکروتسلا بر سانتی‌متر است. پس هادی باید حسگر را در جهت مخالف، یعنی دور از کابل، ببرد (@fig-ch01-gradient). در آغاز این حرکت، میدان کابل با آهنگ ۴ میکروتسلا بر سانتی‌متر کم می‌شود.»

**10 (WRONG)** j:41. Now: «شیم کردن آهنربا در @sec-ch27 یعنی افزودن جواب‌های ساده این معادله به هم.» Problem: shimming adds fields to the field of the magnet, not solutions to each other. The glossary has «شیم‌بندی». Corrected: «در شیم‌بندی آهنربا (@sec-ch27) چند میدان ضعیف به میدان آهنربا افزوده می‌شود تا یکنواخت‌تر شود. هر یک از این میدان‌ها از یک جواب ساده همین معادله به دست می‌آید.»

**11 (WRONG)** k:13. Now: «اگر ضریب $\rho$ را فراموش کنیم و فقط روی شعاع میانگین بگیریم». Problem: read as "only at the mean radius" («شعاعِ میانگین»). That would give 16 in the denominator, not 12. Corrected: «اگر ضریب $\rho$ را فراموش کنیم و به همه شعاع‌ها وزن یکسان بدهیم، در مخرج به جای ۸ عدد ۱۲ می‌آید. نتیجه آن، ۱٫۰۹۲ میلی‌تسلا، نادرست است.»

**12 (WRONG)** c:71. Now: «نسبت $\sin x/x$ … برای $x$ کوچک برابر $1-x^2/6$ است». Problem: only approximately; the exact word is the subject of this lesson. Corrected: «ولی برای $x$ کوچک تقریباً برابر $1-x^2/6$ است. پس حد آن در $x\to0$ برابر ۱ است.»

**13 (WRONG)** c:87, self-test. Now: «میدان مرکز سیم‌پیچ هادی را با بسط مرتبه دوم در ۱ سانتی‌متری مرکز پیش‌بینی کنید.» Problem: asks for "the field of the centre at 1 cm from the centre"; also «سیم‌پیچ هادی» (row 14), and the value at the centre is not repeated. Corrected: «بسط مرتبه دوم را در مرکز سیم‌پیچ آزمایشی بنویسید و با آن میدان را روی محور، در ۱ سانتی‌متری مرکز، پیش‌بینی کنید. میدان مرکز ۳٫۱۴۲ میلی‌تسلا و مشتق دوم آن $B''_z(0)=-942$ میلی‌تسلا بر متر مربع است.»

## MISLEADING

**14 (MISLEADING)** b:53, c:87, i:103, j:43. Now: «سیم‌پیچ هادی». Problem: settled word: never, because it reads "conducting coil". The chapter already has a name for it (table 1.1, figure 1.1). Corrected: «سیم‌پیچ آزمایشی» in all four places. i:103: «در $z=5$ سانتی‌متر، روی محور سیم‌پیچ آزمایشی، …».

**15 (MISLEADING)** «میدان محوری»: main:23, g:35, i:9, i:60, z:3, z:110, z:266; and «میدان محور»: b:79, i:46, z:5. Problem: in g:35 it is the field ON the axis; in i:9 it is the component $B_z$ AT DISTANCE $\rho$ from the axis; the figure 1.2 calls that one «مؤلفه محوری». This difference is the whole puzzle. Corrected: on the axis always «میدان روی محور»; for $B_z$ always «مؤلفه محوری». g:35: «مؤلفه شعاعی با فاصله از محور و با شیب میدان روی محور متناسب است.» i:9: «… همین شرط، مؤلفه محوری میدان را در فاصله $\rho$ تعیین می‌کند.» i:60, z:3: «شیب میدان روی محور». z:110: «میدان روی محور در آنجا بیشینه است».

**16 (MISLEADING)** e:43. Now: «میدان سیم‌پیچ به جای حسگر و به جریان وابسته است.» Problem: «به جای حسگر» reads "instead of the sensor". «همین» and «تغییر می‌سازد» are also loose. Corrected: «محاسبه خطا نیز با همین رابطه انجام می‌شود. متغیرها لازم نیست مختصات مکان باشند: میدانی که حسگر نشان می‌دهد، هم به مکان حسگر و هم به جریان وابسته است. یک میلی‌متر خطا در مکان، میدان را ۱۶٫۷ میکروتسلا تغییر می‌دهد و یک درصد خطا در جریان، ۱۱٫۱ میکروتسلا. در بدترین حالت، اندازه این دو تغییر با هم جمع می‌شود: ۲۷٫۸ میکروتسلا.»

**17 (MISLEADING)** main:11. Now: «شاید عجیب باشد، ولی اندازه‌گیری‌های روی محور برای پاسخ کافی است. فقط باید بدانیم میدان چگونه تغییر می‌کند.» Problem: they are enough only together with the two laws and the symmetry of the coil; "how the field changes" is what the reader does not know, so the sentence is a riddle. Corrected: «شاید عجیب باشد، ولی برای پاسخ لازم نیست حسگر را به محل ظرف ببریم. سیم‌پیچ گرد است و میدان مغناطیسی از دو قانون پیروی می‌کند. به کمک این دو قانون، از چگونگی تغییر میدان روی محور می‌توان میدان را در نزدیکی محور حساب کرد. در این فصل یاد می‌گیرید:»

**18 (MISLEADING)** main:21. Now: «نخست می‌آموزیم میدان روی محور با چه آهنگی کم می‌شود و چگونه می‌توان آن را با یک سیم‌پیچ کوچک و یک ولتاژسنج وارسی کرد.» Problem: «آن» is the rate; what the small coil checks is the reading of the sensor. Corrected: «نخست می‌آموزیم میدان روی محور با چه آهنگی کم می‌شود. سپس عدد حسگر را با یک سیم‌پیچ کوچک و یک دستگاه ثبت ولتاژ وارسی می‌کنیم. در پایان، دو قانون میدان مغناطیسی این آهنگ را به میدان کنار محور پیوند می‌دهند.»

**19 (MISLEADING)** main:23, caption. Now: «مشتق میدان محوری هر دو مؤلفه میدان را در محل ظرف تعیین می‌کند.» Problem: the radial component needs the first derivative; the axial one needs the value and the SECOND derivative. Corrected: «از اندازه‌گیری روی محور تا میدان کنار محور: مشتق نخست میدان روی محور، مؤلفه شعاعی را در محل ظرف تعیین می‌کند؛ مقدار و مشتق دوم آن، مؤلفه محوری را.»

**20 (MISLEADING)** «خمیدگی» for the second derivative: c:16, 20, 22, 30, 80; i:27; j:43. Problem: a nickname used in a heading and in the key idea. In mathematics the curvature of a curve («انحنا») is another quantity. The term stands three words later: «مشتق دوم». Corrected, c:16: «خط مماس، خم شدن منحنی را در نظر نمی‌گیرد.» c:20: «افزودن مشتق دوم». c:22: «منحنی خم است، یعنی خود شیب نیز تغییر می‌کند.» c:30: «سهمی‌ای می‌خواهیم که مقدار، مشتق نخست و مشتق دوم آن در $z_0$ با منحنی یکسان باشد:». c:80: «با مقدار، مشتق نخست و مشتق دوم یک تابع در یک نقطه می‌توان مقدار تابع را در نزدیکی آن نقطه پیش‌بینی کرد؛ …». i:27: «پس مشتق دوم میدان در راستای محور تعیین می‌کند که $B_z$ با دور شدن از محور چگونه تغییر می‌کند.»

**21 (MISLEADING)** «یکنواخت» in two senses: a:70, e:89, j:3, j:15, m:39 (at a constant rate) against f:5-70, g:22, g:41, m:31 (the same everywhere). Problem: «میدانی که … یکنواخت زیاد می‌شود» contains «میدان یکنواخت», its opposite. Corrected: keep «یکنواخت» for "the same everywhere". a:70: «جریانی را در نظر بگیرید که با آهنگ ثابت زیاد می‌شود و ناگهان ثابت می‌ماند.» e:89: «هر کدام میدانی می‌سازد که مؤلفه $B_z$ آن در یک راستا به صورت خطی تغییر می‌کند:». j:3: «در طول محور با آهنگ ثابت زیاد شود». m:39: «میدان از صفر روی محور سیم تا ۱٫۰ میلی‌تسلا در سطح آن به صورت خطی زیاد می‌شود.»

**22 (MISLEADING)** f:1, e:114, z:13. Now: «شار: میدان گذرنده از یک سطح»؛ «مقدار میدانی است که از یک سطح می‌گذرد»؛ table: «میدان گذرنده از سطح». Problem: a heading and a definition that call flux a field; it has another unit. Corrected, f:1: «شار: انتگرال مؤلفه عمود میدان روی یک سطح». e:114: «نخستین قانون میدان مغناطیسی درباره شار آن از یک سطح است.» z:13: «انتگرال مؤلفه عمود میدان روی سطح».

**23 (MISLEADING)** d:1, z:11. Now: «انتگرال: جمع تغییرهای کوچک»؛ «جمع تغییرهای کوچک». Problem: the integral is the limit of a sum of products (value × step). Only the integral of a rate is a sum of changes. The row in the table is read alone. Corrected, d:1: «انتگرال: از آهنگ تغییر به تغییر کل». z:11: «حد جمع «مقدار تابع ضرب در طول بازه»؛ انتگرال آهنگ تغییر برابر است با تغییر کل».

**24 (MISLEADING)** d:3, d:113. Now: «ولتاژ به سرعت دست هادی بستگی دارد»؛ «چرا سرعت دست هادی بر سطح زیر نمودار اثر ندارد؟». Problem: «به سرعت» is first read "quickly". Corrected, d:3: «مشکل اینجاست که هرچه هادی سیم‌پیچ کاوشگر را تندتر بکشد، ولتاژ بزرگ‌تر است.» d:113: «چرا مساحت زیر نمودار به سرعت کشیدن سیم‌پیچ کاوشگر بستگی ندارد؟»

**25 (MISLEADING)** i:56. Now: «تفاوت کوچک از جمله‌هایی است که کنار گذاشتیم.» Problem: «از جمله» reads "among others". Corrected: «علت این تفاوت کوچک، جمله‌هایی است که کنار گذاشته‌ایم.»

**26 (MISLEADING)** h:45. Now: «$I_{\text{enc}}$ جریان کلی است که از درون مسیر می‌گذرد … سهم‌ها با علامت جمع می‌شوند.» Problem: «جریان کلی» is "general current", and no rule for the sign is given. Corrected: «$I_{\text{enc}}$ جمع جریان‌هایی است که از درون مسیر می‌گذرند. اگر چهار انگشت دست راست در جهت پیمودن مسیر خم شوند، جریان هم‌جهت با شست مثبت و جریان در جهت مخالف منفی است. اگر سیمی $N$ بار از درون مسیر بگذرد، جریان آن $N$ بار شمرده می‌شود.»

**27 (MISLEADING)** i:48, headers of table 1.6. Now: «$B_\rho$ از محور»، «$B_\rho$ از جریان». Problem: «$B_\rho$ از محور» beside «فاصله از محور» is read as a distance; the headers should name the two methods. Corrected: «$B_\rho$، رابطه تقریبی»، «$B_\rho$، جمع تکه‌ها»، «$B_z$، رابطه تقریبی»، «$B_z$، جمع تکه‌ها» (each with its unit). Caption: «… «رابطه تقریبی» از مشتق‌های میدان روی محور و «جمع تکه‌ها» از جمع میدان تکه‌های سیم به دست آمده است.»

**28 (MISLEADING)** a:29, d:95, headers. Now: «نقطه دوم سمت راست ($\mathrm{mT/m}$)»؛ «مقدار ابتدای نوار (درصد)». Problem: the header names a point, or a value, but the column contains a rate, or an error. Corrected, a:29: «آهنگ متوسط از $z$ تا $z+h$ ($\mathrm{mT/m}$)» و «آهنگ متوسط از $z-h$ تا $z$ ($\mathrm{mT/m}$)». d:95: «خطای راه نخست (درصد)»، «خطای ذوزنقه (درصد)»، «خطای سیمپسون (درصد)».

**29 (MISLEADING)** b:100, key idea. Now: «مشتق آن برابر است با حاصل‌ضرب دو مشتق». Problem: which two? The box is read alone. Corrected: «اگر کمیتی به یک کمیت میانی و آن کمیت میانی به متغیر وابسته باشد، مشتق کمیت بر حسب متغیر برابر است با حاصل‌ضرب دو مشتق: مشتق کمیت بر حسب کمیت میانی، و مشتق کمیت میانی بر حسب متغیر. این قاعده زنجیره‌ای است.»

**30 (MISLEADING)** b:3, b:13; also d:22, b:57, k:68. Now: `$k/3z^2$`، `$1/3z^2$`، `$-V\Delta t/N_sA$`، `$\mu_0NI/2a$`، `$\mu_0I/2\pi\rho$`. Problem: read from left to right, $k/3z^2$ is $\tfrac k3z^2$. This is the lesson on rules, for a reader from school. Corrected: `$k/(3z^2)$`، `$1/(3z^2)$`، `$-V\Delta t/(N_sA)$`، `$\mu_0NI/(2a)$`، `$\mu_0I/(2\pi\rho)$`.

**31 (MISLEADING)** b:43. Now: «به همین دلیل ولتاژ القایی در یک حلقه با بسامد بزرگ می‌شود.» Problem: «بسامد بزرگ» is read as one phrase: "becomes with a large frequency". Corrected: «به همین دلیل، با زیاد شدن بسامد، ولتاژ القایی در یک حلقه نیز بزرگ‌تر می‌شود.» The example before it has no verb: «برای مثال، از $\cos\omega t$ بر حسب زمان مشتق می‌گیریم. در اینجا $w=\omega t$ و $dw/dt=\omega$ است.»

**32 (MISLEADING)** b:79, caption. Now: «اندازه مشتق در نیمی از شعاع بیشترین مقدار را دارد.» Problem: "in one half of the radius", a region. Corrected: «میدان روی محور در مرکز سیم‌پیچ بیشینه است، پس مشتق آن در مرکز صفر است؛ اندازه مشتق در نقطه‌ای بیشترین مقدار را دارد که فاصله آن از مرکز نصف شعاع سیم‌پیچ است.»

**33 (MISLEADING)** b:29. Now: «تابع‌های واقعی از این پنج تابع ساخته می‌شوند. چهار قاعده برای ترکیب آن‌ها کافی است.» Problem: false for functions in general, «تابع حقیقی» is a near term, and three rules follow, not four. Corrected: «بیشتر تابع‌هایی که در این کتاب به کار می‌بریم از ترکیب این پنج تابع ساخته می‌شوند. برای مشتق گرفتن از آن‌ها چهار قاعده کافی است. سه قاعده نخست، با دو تابع $f$ و $g$ و دو عدد ثابت $a$ و $b$، چنین‌اند:»

**34 (MISLEADING)** b:83. Now: «وقتی منبع تغذیه سیم‌پیچ اتصال کوتاه شود، جریان … کم می‌شود.» Problem: says that the supply is shorted, a fault in which the current of the supply rises. Corrected: «اگر منبع تغذیه را از مدار جدا و هم‌زمان دو سر سیم‌پیچ را به هم وصل کنیم، جریان سیم‌پیچ به شکل $I(t)=I_0e^{-t/\tau}$ کم می‌شود.»

**35 (MISLEADING)** a:76. Now: «که خطا در آن از حد مجاز شما کمتر بماند». Problem: «حد» in the box that defines «حد» (limit). The same in z:85: «با حدهای مثال». Corrected, a:76: «که خطا در آن از $\varepsilon$ کمتر بماند.» z:85: «با همان بیشینه گرادیان و همان بیشینه آهنگ تغییر که در @exm-ch01-trapezoid آمده است، …».

**36 (MISLEADING)** a:38. Now: «حد یعنی عددی که نسبت می‌تواند به هر اندازه که بخواهیم به آن نزدیک شود». Problem: "can come near" also fits numbers that are not the limit; the rate must stay near. «نسبت» has not been introduced. Corrected: «حد یعنی عددی که فاصله آهنگ متوسط از آن، برای همه $h$های به اندازه کافی کوچک، از هر مقداری که بخواهیم کمتر می‌ماند.»

**37 (MISLEADING)** i:92, z:272. Now: «برای میدان‌های سریع»؛ «جریان‌های ثابت یا کند». Problem: a field or a current is not fast; its change is. Corrected, i:92: «برای میدان‌هایی که به‌سرعت تغییر می‌کنند، …». z:272: «فقط برای جریان‌هایی که ثابت‌اند یا به‌کندی تغییر می‌کنند، و در فضای بدون ماده مغناطیسی، درست است.»

**38 (MISLEADING)** j:19, j:63, j:72. Now: «در ناحیه بدون جریان، گردش میدان صفر است»؛ «یک پتانسیل یکتا … وجود ندارد»؛ «ناحیه‌ای بدون جریان و بدون سوراخ». Problem: the first sentence is contradicted by the warning box below it (around the cable). «یکتا» is "unique", and no potential is unique (a constant may be added); what fails is one value per point. «سوراخ» in the key idea is a nickname. Corrected, j:19: «ناحیه‌ای بدون جریان را در نظر بگیرید که هیچ مسیر بسته‌ای در آن به دور سیمی نمی‌گردد. در این ناحیه، گردش میدان روی هر مسیر بسته صفر است.» j:63: «پس در کل این ناحیه نمی‌توان پتانسیلی تعریف کرد که در هر نقطه فقط یک مقدار داشته باشد.» j:72: «در ناحیه‌ای بدون جریان، که هر مسیر بسته آن را بتوان بدون بیرون رفتن از ناحیه به یک نقطه جمع کرد، میدان مغناطیسی ثابت برابر است با گرادیان یک پتانسیل اسکالر. این پتانسیل در معادله لاپلاس صدق می‌کند.»

**39 (MISLEADING)** g:12, g:59. Now: «حرف هادی که میدان همه جا در راستای محور است»؛ «این میدان فقط می‌چرخد». Problem: Hadi spoke of the dish only; and "the field rotates" is rotation in time (this book has a rotating field). Three sentences in a row also begin with «پس»/«یعنی». Corrected, g:12: «پس هر شاری که وارد حجمی شود، از جای دیگری بیرون می‌رود و پاسخ دوم درست است (@fig-ch01-cylinder). برای این کار، میدان در دیواره قوطی باید مؤلفه‌ای رو به بیرون داشته باشد. ظرف زهره نیز بیرون از محور است؛ بنابراین میدان در آنجا نمی‌تواند، چنان‌که هادی گفت، در راستای محور باشد.» g:59: «خط‌های این میدان دایره‌اند و شار خالص خروجی از هر حجم صفر است.»

**40 (MISLEADING)** m:51, z:182. Now: «تفاوت دو زاویه از محل ۱۰ سانتی‌متری بیشتر است»؛ «میان $h$ برابر کمترین و $h$ برابر بیشترین مقدار $f$». Problem: the first compares a difference with a place; the second is the known fault «برابر» beside a symbol. Corrected, m:51: «در اینجا زاویه‌های دو راه ۰٫۸ درجه با هم تفاوت دارند، ولی در $z=10$ سانتی‌متر فقط ۰٫۲ درجه. علت این است که نقطه تازه به سیم‌ها نزدیک‌تر است.» z:182: «این مساحت از حاصل‌ضرب $h$ در کمترین مقدار $f$ در نوار کمتر نیست و از حاصل‌ضرب $h$ در بیشترین مقدار آن بیشتر نیست.»

## UNCLEAR

**41 (UNCLEAR)** z:143. Now: «نخست حد $\sin h/h$ را از یک شکل به دست می‌آوریم». Problem: there is no figure. Corrected: «نخست حد $\sin h/h$ را با مقایسه سه مساحت به دست می‌آوریم، …». In step 1: «شعاع دایره ۱ است. قطاعی با زاویه $h$ رادیان بگیرید، با $0<h<\pi/2$.»

**42 (UNCLEAR)** c:59. Now: «جمله‌های $h^2$ حذف می‌شوند و خطای باقی‌مانده از مرتبه $h^2$ است». Problem: looks like a contradiction; the division by $2h$ is not said. Corrected: «بسط $f(x-h)$ را از بسط $f(x+h)$ کم کنید. جمله‌های $h^2$ حذف می‌شوند و نخستین جمله باقی‌مانده پس از $2hf'(x)$ با $h^3$ متناسب است. پس از تقسیم بر $2h$، خطای مشتق از مرتبه $h^2$ می‌شود. خطای تفاضل یک‌سویه از مرتبه $h$ است.»

**43 (UNCLEAR)** «سطح زیر نمودار» and «مساحت زیر نمودار» for one thing: d:7, 52, 54, 58, 74, 101, 113; m:8, 16; z:85, 134, 181. Problem: two words for one quantity; and from the lesson on flux «سطح» is the surface and «مساحت» its measure. Corrected: «مساحت زیر نمودار» everywhere; d:12: «مساحت هر دور سیم‌پیچ کاوشگر $A$ …».

**44 (UNCLEAR)** d:54, caption. Now: «کشیدن تندتر ولتاژ بزرگ‌تر و کوتاه‌تری می‌سازد … ادامه نمودار آبی». Problem: a "shorter voltage"; the curve is named by its colour. Corrected: «با کشیدن تندتر، ولتاژ بزرگ‌تر و مدت آن کوتاه‌تر می‌شود، ولی مساحت زیر هر دو نمودار ۸۷ میکروولت ثانیه است. در کشیدن یک‌ثانیه‌ای، ولتاژ پس از ۰٫۵ ثانیه تقریباً صفر است.»

**45 (UNCLEAR)** d:64. Now: «این عدد با عدد حسگر می‌خواند … پس خطای مشترک آن‌ها فقط در چیزهایی مانند جای نقطه آغاز می‌تواند باشد.» Problem: «می‌خواند» also "reads"; the last sentence is hard to follow. Corrected: «این عدد با عدد حسگر سازگار است. حسگر خود میدان را اندازه می‌گیرد و سیم‌پیچ کاوشگر تغییر آن را. پس بعید است هر دو به یک اندازه خطا داشته باشند، مگر آنکه علت خطا در هر دو یکی باشد؛ برای نمونه، اگر فاصله نقطه آغاز درست ۱۰ سانتی‌متر نباشد.»

**46 (UNCLEAR)** d:103, d:107. Now: «با نصف شدن بازه‌ها»؛ «حد جمع مقدارهای تابع ضرب در بازه‌های کوچک است». Problem: half the number or half the length? In the key idea the chain of nouns hides what is multiplied and when the limit is taken. Corrected, d:103: «با نصف شدن طول بازه‌ها». d:107: «برای انتگرال، در هر بازه کوچک مقدار تابع را در طول بازه ضرب و این حاصل‌ضرب‌ها را جمع می‌کنیم؛ حد این جمع، هنگامی که طول بازه‌ها به صفر نزدیک شود، انتگرال است. انتگرال آهنگ تغییر یک کمیت برابر است با تغییر کل آن کمیت.»

**47 (UNCLEAR)** h:35, z:132. Now: «سهم‌های برابر و مخالف»؛ «دو جریان برابر و مخالف». Problem: equal things cannot be opposite. Corrected, h:35: «پس سهم دو کمان هم‌اندازه است، ولی علامت مخالف دارد، و گردش صفر می‌شود.» z:132: «دو جریان هم‌اندازه با جهت‌های مخالف».

**48 (UNCLEAR)** h:49, m:39. Now: «میدان سیم‌پیچ در فاصله دور با $1/r^3$ کم می‌شود»؛ «بیرون سیم با $1/r$ کم می‌شود». Problem: the relation is not stated («متناسب است»); beginners read "decreases when $1/r^3$ decreases or grows?". Corrected, h:49: «در فاصله دور، میدان سیم‌پیچ با $1/r^3$ متناسب است، ولی طول نیم‌دایره فقط با $r$ متناسب است. پس سهم نیم‌دایره با بزرگ شدن آن به صفر نزدیک می‌شود.» m:39: «بیرون سیم، میدان با $1/r$ متناسب است، پس با دور شدن از سیم کم می‌شود.»

**49 (UNCLEAR)** i:13, i:24, z:23. Now: «عدد درون پرانتز، فاصله از محور است» for $B_z(0)$ and $B_z(\rho)$. Problem: everywhere before, the bracket of $B_z(\cdot)$ is $z$; and $B''_z(0)=-942$ (c:87) is at $z=0$. In the summary, z:23, the warning is missing. Corrected: write both variables, `$B_z(0,z)$` and `$B_z(\rho,z)$`, in i:13, z:23 and `ch01-rectangle.tex`:12-13, and in i:13: «نخستین عدد درون پرانتز فاصله از محور و دومی مکان در راستای محور است.»

**50 (UNCLEAR)** a:56. Now: «باید جای حسگر را بهتر از یک میلی‌متر بداند.» Problem: "know better than a millimetre" is translated, and the decision has no number. Corrected: «اگر هادی می‌خواهد خطای میدان از ۱ درصد کمتر باشد، خطای مکان حسگر باید از حدود ۰٫۷ میلی‌متر کمتر باشد.»

**51 (UNCLEAR)** z:14, z:16, z:12, summary table. Now: «دیورژانس | $\nabla\cdot\mathbf B=0$ | شار خروجی تقسیم بر حجم»؛ «گرادیان … جهت تندترین افزایش». Problem: the relation is a law, the meaning is a definition, and the two do not match; the gradient is a vector, not a direction. Corrected, z:12: «برداری در جهت تندترین افزایش؛ اندازه آن بیشترین آهنگ تغییر است». z:14: «شار خالص خروجی از حجمی بسیار کوچک تقسیم بر آن حجم؛ برای $\mathbf B$ همیشه صفر». z:16: «گردش روی مسیری بسیار کوچک تقسیم بر مساحت آن؛ برای $\mathbf B$ متناسب با چگالی جریان».

**52 (UNCLEAR)** z:233. Now: «جمله‌هایی که $E_x$ در آن‌ها مشتق نمی‌خورد … مشتق می‌خورد». Problem: spoken Persian (section 4, rule 4). Corrected: «جمله‌هایی که در آن‌ها از $E_x$ مشتق گرفته نشده است … جمله‌هایی که در آن‌ها از $E_x$ مشتق گرفته شده است …».

**53 (UNCLEAR)** c:75, z:45, z:188, z:261. Now: «برای خطا سقف داریم»؛ «سقف خطای لاگرانژ»؛ «تابع‌های پایه»؛ «کتابخانه‌های پایه». Problem: three standard terms replaced: "upper bound", "elementary functions", "standard library". Corrected, c:75: «برای اندازه خطا یک کران بالا به دست می‌آوریم». z:45: «از کران بالای خطا در کادر «خطای تضمین‌شده» استفاده کنید.» z:188: «با تابع‌های مقدماتی (توانی، نمایی، لگاریتمی و مثلثاتی) نوشته نمی‌شود». z:261: «کتابخانه‌های استاندارد».

**54 (UNCLEAR)** z:241, z:81, z:77. Now: «جمله بعدی مؤلفه شعاعی نیز از دیورژانس صفر $+\tfrac{\rho^3}{16}B'''_z$ به دست می‌آید»؛ «چه عددی به دست می‌آید؟»؛ «از لوله رسانای به دور آن بازمی‌گردد». Problem: "from zero divergence plus …"; the answer $2\rho$ is not a number; a phrase without its verb. Corrected, z:241: «از صفر بودن دیورژانس، جمله بعدی مؤلفه شعاعی نیز به دست می‌آید: $+\tfrac{\rho^3}{16}B'''_z$.» z:81: «چه عبارت نادرستی به دست می‌آید؟» z:77: «و از لوله رسانایی که سیم مرکزی را در بر گرفته است بازمی‌گردد.»

**55 (UNCLEAR)** c:69, c:57, b:107, f:73, d:18. Small breaks at reading speed. Corrected, c:69: «اگر نگهدارنده‌ای به طول یک متر، یک درجه کج باشد، سر دیگر آن حدود ۱۷ میلی‌متر جابه‌جا شده است». c:57: «خطای تقریب خطی … خطای تقریب مرتبه دوم … این جمله در تقریب خطی با $h^2$ و در تقریب مرتبه دوم با $h^3$ متناسب است.» b:107: «اگر جریان سیم‌پیچ دو برابر شود، …». f:73: «تا اینجا شار گذرنده از سطح‌های باز را حساب کردیم.» d:18: «علامت منفی در اینجا یعنی وقتی میدان کم می‌شود، ولتاژ مثبت است.»

## WISH

**56 (WISH)** main:14, main:15, main:25. Translated turns on the second page. Now: «اثر یک کمیت متغیر را … جمع بزنید»؛ «معنا و حساب کنید»؛ «@sec-ch07 آن‌ها را از آزمایش می‌سازد». Corrected: «مقدارهای یک کمیت متغیر را در یک بازه زمانی یا روی یک سطح جمع بزنید؛»؛ «شار، گردش، گرادیان، دیورژانس و کرل یک میدان را حساب و تفسیر کنید.»؛ «دو قانون میدان مغناطیسی را در این فصل می‌پذیریم. در @sec-ch07 می‌بینیم که هر یک بر چه آزمایش‌هایی استوار است.»

**57 (WISH)** f:7, f:13, f:15, f:25, f:27. Now: «فقط مؤلفه عمود بر سطح از آن می‌گذرد»؛ «شاری ندارد»؛ «دست راست تعیین می‌کند»؛ «گشتاور نیروی وارد بر پروتون». Problem: a component does not pass; a ring does not own a flux; name the quantity, not its owner. Corrected, f:7: «در محاسبه شار فقط مؤلفه عمود بر سطح به حساب می‌آید.» f:15: «شار گذرنده از حلقه به زاویه میان میدان و بردار عمود بر حلقه بستگی دارد؛ اگر صفحه حلقه با میدان موازی باشد، شار صفر است.» f:25: «جهت آن با قاعده دست راست تعیین می‌شود:». f:27: «در @sec-ch11 نیز گشتاور نیروی وارد بر گشتاور مغناطیسی پروتون با ضرب برداری نوشته می‌شود.»

## New recurring faults, for all writers

1. **«یکنواخت» only for "the same everywhere"** (glossary: homogeneity). Growth: «با آهنگ ثابت»، «به صورت خطی».
2. **«میدان محوری» is ambiguous.** «میدان روی محور» (place) or «مؤلفه محوری» (component).
3. **A point beside the axis has no "distance from the centre" equal to $z$.** Write «فاصله از صفحه سیم‌پیچ» and «فاصله از محور».
4. **First words that are read as another phrase:** «به جای حسگر» (instead of), «به سرعت دست» (quickly), «از جمله‌هایی که» (among others), «جریان کلی» (general). Rebuild the sentence.
5. **«با $1/r$ کم می‌شود»** → «با $1/r$ متناسب است».
6. **A table header names the quantity of the column** (rate, error), not the point or the method alone.
7. **«با هم صفر می‌شوند»** → «جمع آن‌ها صفر است».
8. **A slash with two factors below it needs brackets:** `$k/(3z^2)$`.
9. **A person at the first appearance in a chapter gets the profession:** «هادی، مهندس الکترونیک گروه، …»; never the name directly before «سیم‌پیچ».

## Nicknames used as names, for `outline/picture-words.yml`

| Nickname | Term |
|---|---|
| خمیدگی (of a function) | مشتق دوم |
| سقف خطا | کران بالای خطا |
| پره (whole device) | چرخ پره‌دار |
| سوراخ (of a region, in a key idea) | the condition on closed paths in full |
| مشتق خوردن | مشتق گرفتن از |
| شیم کردن | شیم‌بندی |
| میدان گذرنده از سطح | شار |

## Not checked

- Numbers were recalculated only where a sentence depends on them: rows 1, 8, 9, 11, 40, 50. The rest belongs to the expert.
- The answers, the derivations and the data section were read for language, not proved.
- «کران بالا»، «چرخ پره‌دار» and «تابع‌های مقدماتی» are not in the glossary; the coordinator decides whether they get a row.
- Layout only, not a fault of language: on the first printed page «در این فصل یاد می‌گیرید:» stands alone at the foot and
  its list starts on the next page. Shortening the figure a little would keep them together.
