# Chapter 46: language review

Read: all 15 lesson files, the main file, the words in `diagrams/ch46-*.tex`, pages p08 to p47 of `_render/accept-ch46`. Compared with 3, 6, 17, 18, 44, 45 (terms), the first draft state of 47, `companion/ch46/expected/`. Files are named by their letter (`i:41` = `_46-i-insert.qmd` line 41; `main` = the chapter file; `z` = closing).

**Counts:** WRONG 8, MISLEADING 18, UNCLEAR 21, WISH 6 (53 rows). Then: the six special questions, table of terms for 46 to 48, glossary, print, recurring faults, nicknames.

## WRONG

**W1** i:41. Now: «از لکه‌های کم‌عمق $0.28$ و از لکه عمیق $0.37$ را برمی‌گرداند. جریمه مقداری تقریباً ثابت کم می‌کند، نه کسری ثابت.» Problem: the table above disproves it. The loss in $B$ is 0.058, 0.102, 0.151, 0.199: it grows with the depth; the FRACTION is nearly constant for the first three rows. How I know: subtraction of the printed columns; `expected/i_insert.txt` gives 0.29, 0.28, 0.29, 0.37. Second problem: a reader who divides the printed columns gets 0.17, 0.22, 0.25, 0.34, because the program first subtracts the value without a spot (about $-0.008$ in $B$), which is not said. Corrected:
«**نسبت عمق در روش $B$ ثابت نیست.** نسبت عمق را چنین حساب می‌کنیم: عمق در تصویر، منهای میانگین همان محل بدون لکه، تقسیم بر عمق افزوده. در $B$ این نسبت برای عمق‌های $0.07$ تا $0.20$ حدود $0.28$ و برای عمق $0.30$ برابر $0.37$ است. پس آزمون با لکه‌ای بسیار تیره، روش را برای لکه‌ای کمی تیره تأیید نمی‌کند.»
Add the value without a spot as a first row of the table (depth 0), so that a pencil reaches the ratios.

**W2** h:43 (caption). Now: «ضریبی که خطای کل را کم می‌کند، لکه را هم کم می‌کند.» Problem: false as a rule. From 2 to 1 the total error falls (11.5 to 10.2) and the depth RISES (0.030 to 0.052). True only from 1/8 to 1/2. Corrected: «پرتقال مریم. عمق درست $0.20$ است؛ عددهای ستون عمق میانگین ۴۰ پرونده‌اند. از ضریب یک‌هشتم تا نصف، خطای کل در @tbl-ch46-weight کم می‌شود، ولی عمق لکه هم کم می‌شود.»

**W3** j:54 to j:61. Now: a table with 156 of 200, then «فرق پره‌ها نتیجه را عوض نمی‌کند.» Problem: the row "nothing changed" is missing. The only number the reader can compare with is 385 of 400 (96 per cent) above, against 78 per cent here: the sentence looks false. That 385 belongs to another object ($B$ plus a spot of 0.11). `expected/j_answer.txt` has the right partner: Hadi's orange, unchanged: 167 of 200, limit 0.061, 0 of 200. Corrected: first row «بدون تغییر | 0.061 | 167 | 0» (let the program count with the limit 0.061; its 167 is counted with 0.062), caption «نقشه هادی با لکه‌ای به عمق $0.13$ در داده؛ ۲۰۰ پرونده با لکه و ۲۰۰ پرونده بدون لکه برای هر ردیف.», text «اگر سیگنال پره‌ها ۵ درصد با هم فرق داشته باشد، تعداد تشخیص از ۱۶۷ به ۱۵۶ می‌رسد و نتیجه همان است.»

**W4** g:9. Now: «۳۲ نمونه در هر ۱۰۰ جسم». Problem: "in every 100 objects", a rate; meant is all 100. «بازیافتن مطمئن» promises what 100 trials cannot. Corrected: «با ۸ پیکسل غیرصفر، ۱۶ نمونه در ۷ جسم از ۱۰۰ جسم کافی بود، ۲۴ نمونه در ۹۵ جسم و ۳۲ نمونه در همه ۱۰۰ جسم. در این آزمایش برای بازیافتن دست‌کم ۹۵ جسم از ۱۰۰ جسم، حدود سه نمونه برای هر پیکسل غیرصفر لازم بود.» (24/8 = 3; for 16 pixels the figure has 99 at 40, 2.5 per pixel.)

**W5** h:49. Now, to «می‌توانی هر تصویری را که بخواهی بسازی؟»: «بله، ضریب تصویر را عوض می‌کند.» Problem: the "yes" answers "ANY picture you like", which lesson a disproves: the well-measured part is fixed by the data. Corrected: «جواب نیلوفر این است: نه هر تصویری را، چون بخشی که خوب اندازه گرفته شده است تقریباً تغییر نمی‌کند. ولی ضریب، بخشی را که ضعیف اندازه گرفته شده است عوض می‌کند، و لکه‌های کوچک در همین بخش‌اند. پس ضریب باید …»

**W6** z:208. Now: «آزمون‌ها این انتخاب را به کار نمی‌برند.» Problem: they do: the test object is picture $B$ of the selected file and $0.086$ is its value. Only the noise is new. Corrected: «نوفه آزمون‌ها تازه است و به این انتخاب بستگی ندارد. ولی جسم آزمون، تصویر $B$ همین پرونده است و عمق $0.086$ هم از همین پرونده آمده است.» Say also how many files were tried: «پرونده بیست‌وهشتم از ۴۰ پرونده، نخستین پرونده‌ای بود که سه شرط داشت» (`expected`: seed 28 of 1 to 40).

**W7** z:123. Now: «همان رفتار در دقت دو برابر هم دیده شد». Problem: says "at twice the accuracy"; meant is double-precision arithmetic. Corrected: «همان رفتار با حساب ۶۴ بیتی به جای ۳۲ بیتی هم دیده شد.»

**W8** c:42. Now: «پس بازتولید داده با دقتی بهتر از نوفه، یعنی نوفه را وارد تصویر کرده‌ایم.» Problem: broken sentence (a noun phrase «یعنی» a clause). Corrected: «پس اگر تصویر، داده را با اختلافی کمتر از نوفه بازتولید کند، بخشی از نوفه وارد تصویر شده است.»

## MISLEADING

**M1** «باقی‌مانده» names two quantities. In b, e and example 1 it is the difference $\mathbf d-\mathbf A\mathbf x$ (glossary, ch. 3). In c:44, d:48, h:15, j:7 «باقی‌مانده $0.82$» is a ratio of SUMS OF SQUARES (`misfit` in the program), and no line says so; 0.82 is read as an 18 per cent smaller difference (it is 9). Chapter 45 has the right name: «میانگین مربع باقی‌مانده نسبت به نوفه». Corrected, at c:10 (caption) and c:12: «از اینجا به بعد اندازه باقی‌مانده را چنین می‌نویسیم: میانگین مربع باقی‌مانده، تقسیم بر مقداری که نوفه به تنهایی می‌سازد. عدد ۱ یعنی به اندازه نوفه.» Then headers «میانگین مربع باقی‌مانده نسبت به نوفه» or, short, «باقی‌مانده نسبی». Check answer c(3) after this: half the noise means a target of 0.25.

**M2** «کمبود» is used for the residual (b:3), for $\mathbf b-\mathbf H\mathbf x$ (d:24 to 34, z derivation 3) and for the value a pixel lost (e:35, z:183); «اختلاف با داده» is a third name of the residual (main:5, c:3, c:7, c:48). Corrected: «باقی‌مانده» for $\mathbf d-\mathbf A\mathbf x$; «باقی‌مانده برگشته به تصویر» for $\mathbf b-\mathbf H\mathbf x$; «کمبود» only for the lost value of a pixel. b:3: «پس ۴ واحد کم داریم. این اختلاف داده ثبت‌شده با داده تصویر **باقی‌مانده** نام دارد. آن را به کدام پیکسل بدهیم؟»

**M3** main:3 to 5, and the word «شبیه‌سازی». The opening never says plainly that orange and data are simulated; «داده واقعی ندارد» and «نوفه گیرنده را می‌افزاید» leave it to be inferred, and «هادی اندازه‌گیری دوم … نمی‌دهد» sounds like a measurement. That the noise draw was selected appears first in j:34. Corrected, after the first paragraph: «پرتقال، داده و نوفه همه شبیه‌سازی‌شده‌اند. این پرونده را هم از میان چند پرونده انتخاب کرده‌ایم؛ شرط‌های انتخاب را پس از پاسخ می‌گوییم.» and main:15 «هادی پرونده دوم و تصویر مرجع نمی‌دهد.»

**M4** j:38, z:7. Now: «**لکه در پرتقال هست.** تصویر $A$ درباره آن درست می‌گوید.» Problem: bold, read alone, an unconditional verdict and a promise that image $A$ is true. The conditions stand 25 lines later. Corrected: «**لکه در پرتقال هست، اگر نوفه و مسیر خط‌ها همان باشد که در پرونده نوشته شده و بقیه پرتقال مانند تصویر $B$ یکنواخت باشد.** تصویر $A$ در این محل به جسم نزدیک‌تر است. آزمون دو شمارش بود، هر کدام با ۴۰۰ پرونده شبیه‌سازی‌شده از روی همین یک پرونده: برنامه $A$ بدون لکه چند بار جایی به این عمق نشان می‌دهد، و برنامه $B$ لکه موجود را چند بار نشان نمی‌دهد.» Same condition in z:7: «پاسخ: لکه هست، با فرض‌هایی که در @sec-ch46-j-answer آمد.»

**M5** j:38. Now: «چند بار بدون علت پدید می‌آید». Problem: noise is the cause. Covered by M4's text: «بر اثر نوفه».

**M6** j:13. Now: «چنین لکه‌ای کمتر از یک بار در صد پرونده پدید می‌آمد.» Problem: 0 of 400 without its confidence (rule after ch. 62). $1-0.05^{1/400}=0.75$ per cent. Corrected: «صفر بار در ۴۰۰ پرونده یعنی، با اطمینان ۹۵ درصد، احتمال چنین عمقی کمتر از ۱ درصد است.»

**M7** three limits for one thing. i:22: 0.059 and 0.047; j:13, j:27: 0.062 and 0.046, for the SAME object ($B$ without a spot), without a word. The reader looks for the change. Corrected, j:13: «این حد را پیش‌تر از ۱۰۰ پرونده $0.059$ یافتیم؛ با ۴۰۰ پرونده دقیق‌تر است.»

**M8** j:34 against z:208. «در این ۴۰۰ پرونده فقط ۸ بار چنین کم شد» (2 per cent) and «در ۳۵ پرونده از ۲۰۰ پرونده» (17.5 per cent) seem to contradict each other: the first object is $B$ plus a spot, the second Hadi's drawing. Corrected, z:208: «در ۲۰۰ پرونده تازه از نقشه خود هادی، عمق در $B$ ۳۵ بار به اندازه این پرونده یا کمتر بود. در آزمون @sec-ch46-j-answer، که جسم آن تصویر $B$ با لکه افزوده بود، ۸ بار از ۴۰۰ بار.»

**M9** «مرز» has four meanings: detection limit (h, i, j), boundary between data and choice (a:36), edge of the peel (j:48), validity of the answer (j:63); and it is not said that a number above it is "seen" by a program, not by a person. «دیده‌شده», «نشان می‌دهد» sound like readers. Corrected: the limit is «حد تشخیص» everywhere (header, figure, text), defined once at h:32: «**حد تشخیص** عددی است که بیشترین عمق در ۹۵ درصد تصویرهای بی‌لکه از آن کمتر است. اگر عمق در محل لکه از این حد بیشتر باشد، می‌گوییم لکه تشخیص داده شده است. این شمارش را برنامه انجام می‌دهد، نه بیننده.» j:63 «حدود اعتبار پاسخ» → «این پاسخ چه چیزی را نشان نمی‌دهد». «آستانه» stays for soft thresholding only.

**M10** «عمق» is defined at h:32 but used from f:20 on (rule, figure, key idea f:60). Undefined, «عمق لکه» is the distance below the peel. Corrected, f:20: «**عمق لکه** در این فصل یعنی اختلاف سیگنال لکه با سیگنال اطرافش، نه فاصله آن از سطح. در @sec-ch18 همین کمیت اختلاف لکه نام داشت.» And «عمیق‌ترین جای تصویر» at first use: «جایی که بیشترین عمق را دارد».

**M11** main:5, i:41, h:47, m:21. «لکه تیره کم‌رنگی», «لکه‌ای پررنگ», «کم‌رنگ‌ترین ضایعه» in grey images (fault known since ch. 15). «تیره کم‌رنگ» contradicts itself. Corrected: main:5 «لکه‌ای با قطر حدود ۵ میلی‌متر هست که کمی تیره‌تر از اطراف است»; h:47 «لکه‌ای کم‌کنتراست»; m:21 «کوچک‌ترین و کم‌کنتراست‌ترین ضایعه».

**M12** e:47 (key idea). Now: «تعادل این دو جواب است.» Problem: read "the balance of these two answers is …". «مقدارهای مانده» also "remaining/stale". Corrected: «جواب جایی است که این دو کار اثر یکدیگر را خنثی کنند. در آن تصویر، مقدارهای کوچک صفر شده‌اند و اندازه مقدارهای غیرصفر از مقدار درست کمتر است، به‌ویژه در جاهایی که ضعیف اندازه گرفته شده‌اند.»

**M13** f:23, @eq-ch46-lost. The quantity is in English inside the formula (`lost depth`) and is never translated; derivation 6 has the symbols. Corrected: before the formula «عمق لکه در جسم $h$ و در تصویر $c$ است.», formula $h-c=\dfrac{2\beta}{r}$. Add the case below: «اگر $h$ از $2\beta/r$ کمتر باشد، $c$ صفر است.»

**M14** z:82 (k 1). Now: «نوفه را بهتر می‌کند؛ شکاف میان خط‌ها را نه.» "Improves the noise". Corrected: «نوفه را کم می‌کند، ولی شکاف میان خط‌ها را پر نمی‌کند.»

**M15** m:28 (key idea), m:24. «چون جریمه نخست همان را کم می‌کند» is given as the reason for all studies, while two of the three compare a neural network, which has no written penalty. m:24 «شبکه انتظار خود را از تصویرهای آموزش می‌گیرد» gives the network an expectation. Corrected: m:28 «… جزء کوچک را جدا بررسی کنید: میانگین همه ضایعه‌ها یا خطای کل می‌تواند از دست رفتن آن را نشان ندهد.»; m:24 «آنچه در جریمه با دست نوشته می‌شد، در شبکه از تصویرهای آموزش به دست می‌آید.»

**M16** m:7 to m:9. «حساسیت» is here the diagnostic one; in d:54 it is the coil's, in h:55 the picture's response to the data. «72.4 و 78.6» does not say which is which. Corrected: «حساسیت آزمون» (term of ch. 6), and in the liver cell «ضایعه‌های کوچک‌تر از ۱ سانتی‌متر: حس‌گری فشرده 72.4 و شبکه عصبی 78.6 درصد» (check the order in the source). h:55 → «از اینکه تصویر با تغییر کوچکی در داده چقدر عوض می‌شود».

**M17** j:48. «مرز پوست و پره‌ها در آن بهتر دیده می‌شود. … $B$ برای اندازه‌گیری پره‌ها [بهتر است].» No number of the chapter tests this, and h:5 shows the same penalty wiping out membranes. Corrected: «با این همه، $B$ تصویر بدی نیست: خطای کل آن کمتر است. برای کارهای دیگر، مثلاً اندازه‌گیری پهنای پره‌ها، باید همان کار را جداگانه آزمود.»

**M18** fig-ch46-answer. (a) The axis «عمق لکه در تصویر» also carries the curve WITHOUT a spot. (b) Caption «پرونده هادی از ناحیه نارنجی بیرون است», while the orange curve has a mark above zero at 0.085, on the red line (one file between 0.08 and 0.09). (c) The percentage is per class of 0.01, not said. Corrected: axis «عمق در تصویر»; caption: «توزیع عمق در ۴۰۰ پرونده بی‌لکه و ۴۰۰ پرونده با لکه؛ هر نقطه، درصد پرونده‌ها در بازه‌ای به پهنای $0.01$ است. نارنجی: بیشترین عمق در هر جای تصویر $A$ بدون لکه. آبی و بنفش: عمق در محل لکه، در $A$ و $B$. در هیچ پرونده بی‌لکه‌ای عمق به $0.086$ نرسید.»

## UNCLEAR

**U1** Lessons called by count: main:39 «درس دهم», b:33 and `ch46-round.tex:10` «درس پنجم», g:3 and g:13 «درس نخست», j:7 «درس سوم», l:41 «درس نهم», m:15 «درس ششم», m:24. In print these are 46.11, 46.6, 46.2, 46.4, 46.10, 46.7: every count is one off for the reader. Use `@sec-…`; in the figure «آستانه یا جریمه لبه».

**U2** «خواندن» is used for agreement with the data about 15 times («با داده می‌خواند»), beside «سازگار». Exact agreement (lesson a) and agreement within the noise (opening, j) are not separated. Corrected: «با داده سازگار است»; at b:45 one sentence: «در داده نوفه‌دار، سازگار یعنی باقی‌مانده بیشتر از نوفه نباشد.» j:46 «برآورد ما با آن سازگار است: اختلاف کمتر از $0.026$ است.»

**U3** «گام» has four uses: size $s$; «گام داده» (an operation); «دو گام برای دو مجهول» (rounds, d:13); items of a list («در گام ۱ و ۲», f:54). Keep the first two. d:13 «دو دور برای دو مجهول»; d:44 «پس از دو دور … پس از سه دور»; f:54 «ضریب $\rho$، که در کار «داده» و کار «جریمه» به کار رفته است، فقط …»; e:25 «یک عدد را خودتان وارسی کنید».

**U4** «جهت» for a line. Settled: «جهت» has a sense, «راستا» is a line; ch. 3 writes «راستاهایی با مقدار منفرد کوچک». Here «جهت» in a:14, a:36, c:36, c:48, d:56, e:35, f:32, k:21, z:106 to 119. Corrected: «راستا» in these places; «جهت» only for a step (d:24, d:32). c:36 «در یک جهت تنها» reads "in one direction only" → «برای یک راستا به تنهایی».

**U5** main:28 «دانسته پیشین», b:45 «احتمال پیشین». Chapter 6 has «دانش پیشین» and «احتمال پیشین». → main:28 «نوفه و دانش پیشین».

**U6** «خطای کل» is never defined here (c:3 only "relative to the drawing"), and its reference is not the drawing (z:210). Corrected, c:3: «… خطای کل، یعنی ریشه میانگین مربع اختلاف با تصویر مرجع، تقسیم بر همان کمیت برای تصویر مرجع (@sec-ch18). مرجع، تصویر همین نقشه از داده کامل و بدون نوفه است.»

**U7** i, j: «برمی‌گرداند», «نسبت برگشت», «سهم برگشته» for the share of the depth, while «برگشت» is $\mathbf A^{\mathsf H}$ in b and d. Corrected: «نسبت عمق» as defined in W1; i:39 «در تصویر $A$ حدود نیمی از عمق ($0.52$) دیده می‌شود»; j:17 «بر نسبت عمق $0.52$ تقسیم می‌کنیم»; z exercise 8 «نسبت عمق در $B$».

**U8** i:43, i:51 (key idea), z ex. 7. «نبودن لکه در $B$ خبری نیست»، «فقط وقتی خبر است که …». Corrected: i:43 «**ندیدن لکه در $B$ نشانه نبودن آن نیست.**»; i:51 «ندیدن لکه فقط وقتی نشانه نبودن آن است که روش، لکه‌ای با همان اندازه و عمق را تقریباً همیشه نشان دهد.» («معمولاً» is too weak: $A$ shows 0.13 in 68 of 100.) l:35 «خبر دارند» → «خط‌های زمان‌های دیگر هم همان پیکسل‌ها را اندازه می‌گیرند».

**U9** j:17. «حتی از جسم $B$»، «$B$ خود اثر ضعیفی … دارد». A picture is called a body. Corrected: «مریم در این آزمون تصویر $B$ را به جای جسم می‌گذارد. خود $B$ در محل دایره عمق $0.017$ دارد. برنامه $A$ از داده این جسم، بدون لکه افزوده، به طور میانگین عمق $0.027$ نشان می‌دهد.»

**U10** f:28, f:60. «لکه پهن و لکه باریک» for round spots, «لبه‌های بلند و طولانی» (high or long twice). Corrected: «لکه بزرگ (راست) و لکه کوچک (چپ) با عمق یکسان …»; f:60 «لبه‌های طولانی با اختلاف زیاد را تقریباً حفظ می‌کند».

**U11** f:14 (caption). «جمع مربع‌ها راه تدریجی را ارزان‌تر می‌داند». A sum knows nothing; "cheap" is a nickname. Corrected: «جمع مربع‌ها برای تغییر تدریجی کمتر است، پس جریمه آن لبه‌ها را تار می‌کند. جمع اندازه‌ها برای هر دو یکی است.»

**U12** f:38. «ناسازگاری دو نسخه» beside «سازگاری با داده». → «حافظه $u$ اختلاف مجهول و رونوشت را در دورها جمع می‌کند.»

**U13** c:20, e:43. «کند» after a noun is read as the verb. → c:20 «بخش ضعیف آهسته به مقدار خود نزدیک می‌شود»; e:43 «این روش، مثل گام ساده @sec-ch46-d-fast، دورهای بسیاری می‌خواهد.»

**U14** b:51 (key idea). «دور بیشتر، نمونه تازه نیست.» → «افزایش تعداد دور، نمونه تازه‌ای به داده نمی‌افزاید.»

**U15** g:5, i:7, z:208. «بردارید», «برمی‌دارد» for choosing means "remove". → «انتخاب کنید», «انتخاب می‌کند». In g:5: «چند نمونه تصادفی از فضای $k$ نگه دارید».

**U16** g:30. «ناهمدوسی و تنکی به معنای معمول آن قضیه‌ها برقرار نیست»; «موج‌های بلند تصویر»; «را می‌نشاند». Corrected: «در کاربردهایی مثل تصویربرداری پزشکی، تنکی و ناهمدوسی به آن معنایی که قضیه‌ها لازم دارند برقرار نیست … آن‌ها به جای آن، نمونه‌برداری چندسطحی را پیشنهاد می‌کنند … مؤلفه‌های با طول موج بلند تقریباً همه ضریب‌های بزرگ دارند».

**U17** l:23 to l:41. «زمان ۱۲» is the twelfth echo, but reads as 12 ms or 12 o'clock. → header «شماره اکو», text «در اکوی دوازدهم ($T_E=120$ میلی‌ثانیه)» (10 to 320 ms in steps of 10). l:13 «سهم انرژی» without its whole → «سهم هر تعداد بردار از انرژی کل منحنی‌ها»; label «هر زمان جداگانه» → «هر اکو جداگانه».

**U18** k:10, h:32. What is averaged is not said. → k:10 «برای هر حالت ۲۴ پرونده با نوفه متفاوت ساختیم. عددهای جدول میانگین این پرونده‌ها هستند.» and in h:32 «عمق در جدول، میانگین ۴۰ پرونده است.»

**U19** m:1 and m:37. The title names no subject. «تصویر تندتر» is faster or sharper. → title «درس تکمیلی: حس‌گری فشرده در مطالعه‌های بالینی تا پایان ۲۰۲۶»; m:37 «خوانندگان، تصویرهای روش کوتاه‌تر را ترجیح دادند».

**U20** z:183. «تا ۸ درصد با این رابطه خواند». → «با این رابطه حداکثر ۸ درصد اختلاف داشت».

**U21** a:26. «پس بهتر است همه سهم به $x_1$ برسد.» Share of what? → «پس جمع اندازه‌ها وقتی کمترین است که $x_2=0$ باشد.»

## WISH

**H1** g:1 title «چه وقت انتخاب، خود واقعیت است؟» → «چه وقت تصویر انتخاب‌شده همان جسم است؟»
**H2** c:1 «و دوباره زیاد» (it was never increasing before) → «خطا نخست کم و سپس زیاد می‌شود»; the same words in `ch46-map.tex:6`.
**H3** a:36 «نمونه‌های میانی تقریباً تکراری‌اند», k:31 «نمونه تکراری»: «تکراری» is the word of the title (iterative). → «تقریباً یکسان‌اند», «تکرار نمونه پیشین».
**H4** i:43 «همان لکه در $A$ دو بار از هر سه بار دیده می‌شود» → «در $A$ ۶۸ بار از ۱۰۰ بار»: one kind of count in one paragraph.
**H5** j:65 «هسته» alone is a nucleus in this book → «هسته پرتقال».
**H6** e:9 «نشت کرده», e:33 «نشت»: 18 uses «نشت» for signal between slices. Here → «در چهار پیکسل دیگر پخش شده است».

## The six special questions

1. **One meaning each?** تکراری: two (H3). کمینه، جمله، تنک، آستانه‌گذاری، عملگر: one, as in 18. وزن: only the density weight of 44 (d:56), good; the penalty has a «ضریب». پیش‌فرض: not used. همگرا: only in «نیم‌همگرایی». باقی‌مانده: two quantities and three names (M1, M2). خطا: total error undefined here (U6). انحراف: not used. سازگاری با داده: one meaning, but «می‌خواند» competes (U2).
2. **Same words as the opening?** Yes: «لکه در پرتقال هست» answers «آیا لکه در پرتقال هست»; z:3 repeats the question. The second half ("which test, with this one file") needs the words "simulated from this one file" (M4). Simulated and selected: not clear before j:34 (M3).
3. **Statistics.** Counts have their whole nearly everywhere. «۳۹۰ بار از ۴۰۰ بار» counts files with new noise in which the depth at the place of the ADDED spot in $B$ stays at or below $0.046$; not readers, not oranges, and with a spot of 0.11, not 0.13. j:34 should say so: «در ۳۹۰ پرونده از ۴۰۰ پرونده با لکه افزوده، عمق در محل لکه در تصویر $B$ از حد $0.046$ بیشتر نشد.» See also W3, W4, M6 to M8, U18.
4. **Will and promise.** Will: h:26 «پیش‌بینی خط‌ها … فرقی نمی‌بیند» → «خطای پیش‌بینی در ضریب نصف و ضریب کامل تقریباً یکی است»; h:28 «خطای کل چه چیزی را نمی‌بیند» → «خطای کل چه چیزی را نشان نمی‌دهد» (the wording of 18); e:33 «آستانه تصمیم گرفته» → «آستانه تعیین کرده است»; c:36 «نه چون چیزی یافته بود» → delete; z:228 «قاعده ایستادن گمراه می‌شود» → «قاعده ایستادن دور نادرستی را انتخاب می‌کند»; f:14, m:24 above. «برنامه انتخاب می‌کند» may stay: it is explained in lesson a. Promise: j:38 (M4).
5. **Title.** No. «بازسازی تکراری» is read "repeated reconstruction", «منظم‌سازی» and «جریمه» are trade words. It is true for the main route. Proposal: **«تصویر از داده ناکافی: بازسازی تکراری و جریمه»**. The first half is plain, the second holds the words a reader will look up; both fit the supplementary lessons too. `chapters.yml` must follow.
6. **Print:** below.

## Terms settled for chapters 46, 47 and 48

| Concept | Write | Not |
|---|---|---|
| iterative reconstruction | بازسازی تکراری؛ یک بار آن «دور» | تکرار (= repeated acquisition or noise), گام |
| step size; data step | گام $s$؛ گام داده | گام for a round or a list item |
| forward, adjoint | رفت $\mathbf A$، برگشت $\mathbf A^{\mathsf H}$ | عملگر پیشرو، الحاقی |
| operator | عملگر، only in names («عملگر مجاورت») | عملگر for a program |
| minimize; minimum | کمینه کردن؛ کمینه | بهینه کردن |
| term of a sum | جمله | عبارت |
| objective | هدف محاسبه؛ ch. 47 for training: «هدف آموزش» | تابع هزینه، زیان without a definition |
| penalty; its factor | جریمه $P$؛ ضریب جریمه $\beta$ | وزن جریمه، $\lambda$ |
| learned penalty | جریمه آموخته | پیشین آموخته |
| regularization | منظم‌سازی | بهنجارش |
| prior | دانش پیشین؛ احتمال پیشین | دانسته پیشین، پیش‌فرض |
| weight | وزن: of samples (44), of receivers (18), and in 47 «وزن‌های شبکه» | وزن alone in 47 |
| sparse, sparsity | تنک، تنکی | خلوت، کم‌پشت |
| soft thresholding; its level | آستانه‌گذاری نرم؛ آستانه | آستانه for the limit of a test |
| converge | همگرا شدن (to the minimum, not to the object) | به واقعیت رسیدن |
| residual; its size | باقی‌مانده $\mathbf d-\mathbf A\mathbf x$؛ میانگین مربع باقی‌مانده نسبت به نوفه | بازماند، کمبود، اختلاف با داده |
| consistent with the data | سازگار با داده (within the noise) | می‌خواند، وفادار |
| total error | خطای کل (definition of 18) | خطا alone, کیفیت |
| deviation; bias | انحراف معیار؛ اریبی | انحراف for an error |
| depth of a spot; share | عمق؛ نسبت عمق | نسبت برگشت |
| limit of the test | حد تشخیص | مرز، آستانه |
| hit; its rate | تشخیص؛ «در N پرونده از M»؛ حساسیت آزمون | موفقیت |
| miss | تشخیص ندادن؛ منفی کاذب (new row) | خطا |
| false alarm | مثبت کاذب (glossary, 17) | هشدار نادرست, هشدار کاذب (the latter is for alarms of machines) |
| hidden (lost) detail | جزء ازدست‌رفته | پنهان: the detail is not behind something |
| invented detail | جزء کاذب؛ in 47 once «جزء کاذب ([hallucination]{.ltr})» | توهم، جعلی، ساختگی |
| neural network | شبکه عصبی in full | شبکه alone, شبکه آموخته |
| deep learning | یادگیری ژرف | یادگیری عمیق |
| training; training data; test data | آموزش؛ داده آموزش؛ داده آزمون (never used in training) | یادگیری دادن؛ مجموعه پنهان |
| unrolled network | شبکه بازشده: «شبکه‌ای که هر لایه آن یک دور است» | باز شده |
| denoiser | حذف‌گر نوفه | نوفه‌زدا |
| simulated | شبیه‌سازی‌شده | ساختگی |
| real | only «دستگاه واقعی»، «داده اندازه‌گیری‌شده»; for a detail: «جزئی از جسم» | لکه واقعی (g:32) |
| computer file | پرونده | فایل |

Conflict to rule on: `chapters.yml` names chapter 47 «بازسازی با شبکه آموخته», `picture-words.yml` line 127 forbids «شبکه‌های آموخته». Proposal: «بازسازی با شبکه عصبی: از داده آموزش تا تصویر».

## Glossary (coordinator)

| Row | Problem | New definition |
|---|---|---|
| L-curve | «بهنجارش», «بازماند»: words of no chapter | نمودار جریمه در برابر باقی‌مانده، هر دو لگاریتمی، برای انتخاب ضریب جریمه؛ گوشه منحنی انتخاب می‌شود. |
| Morozov | «پارامتر», «بازماند» | قاعده‌ای که ضریب جریمه یا تعداد دور را چنان انتخاب می‌کند که باقی‌مانده به اندازه نوفه باشد، نه کمتر. |
| data consistency | a slash, "output" | سازگار بودن داده‌ای که از تصویر حساب می‌شود با داده ثبت‌شده، در حد نوفه. |
| proximal operator | circular | محاسبه‌ای که از یک تصویر، تصویری نزدیک به آن با جریمه کمتر می‌سازد؛ برای جمع اندازه‌ها همان آستانه‌گذاری نرم است. |
| preconditioning | «عدد وضعیت», «تسریع» | تبدیل مسئله به مسئله‌ای هم‌ارز که مقدارهای منفرد آن به هم نزدیک‌ترند، تا دورهای کمتری لازم باشد. |
| total variation | «بزرگی گرادیان» (gradient is a field here) | جمع اندازه اختلاف پیکسل‌های همسایه؛ به صورت جریمه، نوفه را کم و لبه‌های طولانی را تقریباً حفظ می‌کند. |
| low-rank reconstruction | «کم‌رتبه‌بودن» against «رتبه‌کم» | بازسازی یک سری تصویر با این فرض که منحنی زمانی همه پیکسل‌ها ترکیب چند بردار است. |
| conjugate gradient | says "explicit inverse" only | روش تکراری حل دستگاه خطی متقارن و مثبت، که در آن هر جهت تازه کار جهت‌های پیشین را خراب نمی‌کند. |
| penalty function | term is only half the English | keep; English name «penalty» |
| hallucination | «توهم ساختار», «بازساز» | جزء کاذب: جزئی در تصویر که در جسم نیست و بازسازی آن را ساخته است. (first_chapter 47) |

New rows: «حد تشخیص» (detection limit, 46), «منفی کاذب» (false negative, 46).

## Print

1. Figures 46.5 (p14) and 46.6 (p15): the captions run «چپ … وسط … راست», against the reading order, and 46.6 so tells 40, 5, 2 rounds while the picture reads 2, 5, 40 from the right. Begin with «راست:». All other rows of images agree with their captions (46.1, 46.8, 46.9, 46.11, 46.13 checked).
2. Figure 46.4: the box «از درس پنجم» (U1).
3. Equation 46.3: English words (M13).
4. Table 46.12: the third header breaks into «لکه از مرز / گذشته، از / 200». Put the 200 into the caption. Table 46.11: the header «$B$ از مرز خود، $0.046$، گذشته» breaks after the comma: «$B$: بیشتر از حد $0.046$».
5. «بی لکه» (j:29, j:54, figure 46.12) and «بی‌لکه»: one spelling, with the half space.
6. Self-test box of lesson j is cut between p32 and p33 with one question on the next page.
7. Symbols in sentences, signed numbers, tuples and both listings print in the right order; the listings fit. Their comments are English («what is still missing»): one Persian sentence before each listing should name `r` and `p`: «`r` باقی‌مانده برگشته به تصویر و `p` جهت گام است.»
8. `?@sec-…` appears as expected in a draft.

## New recurring faults for all writers

- A ratio quoted from the program must follow from the printed columns; if an offset was subtracted, print it.
- "The setting that lowers X also lowers Y" is tested on every neighbouring pair of rows, not only on one half of the table.
- A table "one assumption changed at a time" needs the row with nothing changed, for the same object.
- A residual printed as a number says whether it is a difference or a (relative) sum of squares.
- The same limit found from 100 and from 400 files has two values: say so at the second.
- "Seen" by a program's limit is not "seen" by a reader.
- Zero of N: print the upper limit and its confidence.
- A lesson called by its count («درس پنجم») does not match the printed number.
- "Yes" to a question with "any" or "every" affirms the "any".
- A story whose data are simulated and selected says both in the opening.

## Nicknames for `picture-words.yml`

- {word: 'نسبت برگشت', term: 'نسبت عمق در تصویر به عمق افزوده'} (one other use, in chapter 29: run first)
- {word: 'مرز هشدار نادرست', term: 'حد تشخیص'}
- {word: 'راه تدریجی را ارزان', term: 'جریمه تغییر تدریجی کمتر است'}
- {word: 'خبری نیست|فقط وقتی خبر است', term: 'نشانه نبودن … نیست'}
- {word: 'خطای کل[^.؟]{0,20}نمی‌بیند', term: 'خطای کل … را نشان نمی‌دهد'}
- {word: 'شبکه آموخته', term: 'شبکه عصبی'}
- {word: 'ساختار جعلی|توهم ساختار', term: 'جزء کاذب'}

## Not checked

- No source was opened: g:3, g:17, g:30, h:47, m and all names of authors are judged only as sentences.
- I did not run the program. Numbers were compared with `companion/ch46/expected/` where a sentence depends on them (W1 to W4, W6, M1, M6 to M8, M18); the count 167 is for the limit 0.062, not 0.061.
- The nicknames were not run on the whole book. The student's and expert's reports were not opened. Chapter 47 was read only in extracts of its old state, 48 only in its headings. Web edition not seen.
