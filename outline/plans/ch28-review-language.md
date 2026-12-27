# Chapter 28, language review

Counts: WRONG 10, MISLEADING 22, UNCLEAR 20, WISH 6 (58 rows). Read: every sentence of the source, the words in the 12 `.tex` files, all page images p08 to p48, the glossary rows of ch. 28.
Place = letter of the file in `chapters/28/` and line (`g:63` = `_28-g-answer.qmd`, line 63; `main` = `28-em-multiphysics-sim-lab.qmd`; `z` = closing, `s` = studio). Title, terms and the ppm question: after the rows.
The corrected sentences keep «صفحه» for the plate, except where the row is about that word; if M1 is accepted, «صفحه فولادی» becomes «ورق فولادی» in them too.

## WRONG

**W1** g:63, z:3 (answer of the chapter), z:194. Now: «صفحه فولادی حدود ۲٫۷ ppm به میدان کره اضافه می‌کند، نه ۸۰۰» and «پرسش … چند ppm به انحراف میدان اضافه می‌کند … پاسخ: حدود ۲٫۷ ppm». Problem: 2.7 is the peak-to-peak value of the field OF THE PLATE. The question (main:13) asks what is added to the DEVIATION: the chapter's own table says 9.3 → 11.7, that is 2.4. And what is added to the field is about 7 ppm (g:74). Peak-to-peak values do not add; d:50 teaches exactly this. Corrected, g:63: «**میدان صفحه فولادی در کره ۲٫۷ ppm قله‌به‌قله تغییر می‌کند. اگر آن را نقطه به نقطه به میدان طرح بیفزاییم، انحراف میدان از ۹٫۳ به ۱۱٫۷ ppm می‌رسد: ۲٫۴ ppm بیشتر، نه ۸۰۰.** این دو عدد برابر نیستند، چون بیشترین و کمترین مقدار دو میدان در نقطه‌های یکسان نیست:» z:3: «پاسخ: **صفحه انحراف میدان را ۲٫۴ ppm زیاد می‌کند، از ۹٫۳ به ۱۱٫۷، و ۸۲۳ تقریباً به‌تمامی خطای شبکه بود.** میدان خود صفحه در کره ۲٫۷ ppm قله‌به‌قله تغییر می‌کند.»

**W2** a:1 (heading), `ch28-map.tex` («کمترین انرژی»), b:9, b:77 («انرژی ساده‌ای ندارند»), z:36, z:79. Now: «یک گره: میدان با کمترین انرژی». Problem: the field with the least energy is zero; self-test 2 of the same lesson says so (z:77). What is made least is field energy MINUS work of the current, and at the minimum it is negative (z:102). Corrected: heading «یک گره: کمینه کردن انرژی میدان منهای کار جریان»; after @eq-ch28-energy: «$W$ خود انرژی میدان نیست. آن را **تابعی انرژی** ([energy functional]{.ltr}) می‌نامند.» Map: «مثلث، گره، کمینه کردن $W$». b:9: «$W$ اکنون به سه مجهول بستگی دارد. در کمینه، مشتق $W$ نسبت به هر مجهول صفر است». z:36: «مقدار $W$ را در کمینه حساب کنید. نشان دهید که برابر است با منفی نصف جمله کار جریان.» z:79: «تابع ثابت شیب ندارد و جمله نخست $W$ برای آن باید صفر باشد.»

**W3** j:57. Now: «همکاری دو نرم‌افزار تجاری را با یک فایل هندسه … اجرا کرده». Problem: read "the cooperation of two commercial programs" (fault known since ch. 27; z:68 has it right). Corrected: «یکی از همکاران دو نرم‌افزار تجاری را با یک فایل هندسه و یک منحنی فولاد اجرا کرده است و هر دو یک عدد داده‌اند.»

**W4** b:3, b:5 (caption). Now: «نه گره درون شمش است.» and «نه گره درونی، ولی به سبب تقارن فقط سه مجهول». Problem: «نه» reads "not": "it is not a node inside the bar", "not an inner node, but …". Corrected: «۹ گره درون شمش قرار دارد.» Caption: «شبکه ۹ گره درونی دارد، ولی به سبب تقارن فقط سه مقدار مجهول است؛ گره‌های هم‌رنگ مقدار یکسان دارند.» Same letter group in g:17: «نُه برابر کوچک می‌شود» → «به حدود یک‌نهم می‌رسد».

**W5** z:16. Now: «گذشتن از شش وارسی اعتماد را بیشتر می‌کند». Problem: «گذشتن از» is also "to skip, to give up": the sentence can praise leaving out the checks. Corrected: «اگر برنامه در هر شش وارسی خطایی نشان ندهد، می‌توان به نتیجه بیشتر اعتماد کرد؛ ولی این وارسی‌ها درستی فرض‌ها را ثابت نمی‌کنند.»

**W6** h:49. Now: «پلاستیک گرما را پیش از رسیدن به فلز نگه می‌دارد.» Problem: false in the steady state of this lesson: nothing is held back, all 3.6 W pass. Corrected: «در این حالت گرما نخست باید از پلاستیک، که رسانندگی کمی دارد، بگذرد؛ پس سطح داخلی همچنان در بالا بسیار گرم‌تر است.»

**W7** g:23 against j:44. Now: «راهی … که هیچ چیز مشترکی با این برنامه نداشته باشد». Problem: false. Both routes use the same coils, the same wall and the same steel curve; j:44 draws its lesson from that. Corrected: «مریم می‌خواهد پاسخ را از راهی بیابد که شبکه، مثلث‌ها و صفحه تقارن این برنامه را به کار نبرد. فقط داده‌ها مشترک‌اند: سیم‌پیچ‌ها، جای دیوار و منحنی فولاد.»

**W8** s:72, s:78, s:79. Now: «لوله‌های ۲۵۰ میلی‌متری الف و ب نیز، با ۵۱ کیلوپاسکال، حاشیه‌ای ندارند». Problem: 51 is MORE than 50. The same test rejects 70 kPa for room ج, and the table of choices names no condition on the pipe for الف and ب. Corrected: «افت فشار لوله‌های ۲۵۰ میلی‌متری الف و ب، ۵۱ کیلوپاسکال، نیز از ۵۰ بیشتر است. پس در هر سه اتاق قطر لوله باید با سازنده بازبینی شود.» Table: «الف، با راهروی تغییریافته و لوله بازبینی‌شده»؛ «ب، مشروط به اندازه‌گیری و لوله بازبینی‌شده».

**W9** s:80. Now: «قرارداد ۵ روزه». Problem: a contract that lasts five days. Corrected: «ج، با لوله ۳۰۰ میلی‌متری و قراردادی که رسیدن قطعه را در حداکثر ۵ روز تعهد کند».

**W10** d:22 (caption of the table). Now: «همان شبکه‌ای که انرژی و نیرو را خوب می‌دهد، انحراف میدان را چند ده برابر نشان می‌دهد.» Problem: disproved by the table: 3150/9.3 = 339 times, 40/9.3 = 4 times. Corrected: «شبکه‌ای که انرژی را با خطای چند درصد یا کمتر می‌دهد، انحراف میدان را ۴ تا بیش از ۳۰۰ برابر مقدار طرح نشان می‌دهد. سطر آخر از @sec-ch22 است.»

## MISLEADING

**M1** «صفحه» has four meanings: steel plate (about 60 times), mid-plane («صفحه میانی», g:43), plane of symmetry (z:95, z:110), screen (main:3), web page (j:20). g:43 and the caption of @fig-ch28-mirror have two in one sentence: «آینه در صفحه میانی برای آهنربا درست است، ولی صفحه دومی می‌سازد». Corrected: the plate is «ورق فولادی» everywhere (chapters 8 and 27 write «ورق آهن», s:56 already «ورق فولاد»); «صفحه» only for a geometric plane; main:3 «نمایشگر رایانه»; j:20 «وب‌گاه سازنده».

**M2** «آینه» has two opposite meanings four paragraphs apart: the ideal steel plate (g:25, z:150) and the symmetry condition of the program (g:37 to g:53, g:101, z:11, two figures). The reader has just learned that the plate IS the mirror, then «آینه صفحه فولادی را هم دو برابر کرده است». Corrected: the condition is «شرط تقارن در صفحه میانی», the model «مدل نیمه» (against «مدل کامل»). Heading g:37 «شرط تقارنی که برای ورق درست نبود». g:43: «زهره به یاد می‌آورد که برنامه فقط نیمه سمت دیوار را حساب می‌کند و در صفحه میانی شرط تقارن دارد. این شرط برای آهنربا درست است. ولی با آن، برنامه ورق فولادی را هم در سوی دیگر تکرار می‌کند.» Tables «مدل نیمه، قرص»; figure labels «صفحه تقارن مدل», «مدل نیمه». «آینه» stays once, as a comparison, in g:25; z:150 «۶. اثر ورق آرمانی: آهنربای قرینه».

**M3** c:28 (caption), c:30, z:7, `ch28-grid.tex`. Now: «خط‌های شبکه از لبه سیم‌پیچ می‌گذرند». Problem: read "cross the edge" or "go beyond the edge", which is the fault, not the remedy. Corrected: «خط‌های شبکه بر لبه‌های سیم‌پیچ منطبق‌اند». c:30: «راه اصلاح ساده است: خط‌های شبکه باید بر لبه‌های هر سیم‌پیچ و هر قطعه فلزی منطبق باشند.» z:7: «خط‌های شبکه بر لبه‌های سیم‌پیچ منطبق نبودند».

**M4** d:48 (heading). Now: «چرا کم کردن دو انحراف درست نیست؟» Problem: «کم کردن انحراف» is "to reduce the deviation", the aim of shimming. Corrected: «چرا تفاضل دو انحراف، اثر صفحه نیست؟» In d:50 «باشد، با صفحه …» → «بسیار خوب، با صفحه …», and give the reason for the worry: «عدد منفی یعنی فولاد میدان را یکنواخت‌تر کرده است؛ این نتیجه باید او را به شک بیندازد.»

**M5** e:7. Now: «خودشان هم در مرکز میدان می‌سازند». Problem: read "in the centre of the field"; the direction is missing, so «کمتر» two lines later has no reason. Corrected: «جریان‌های سطح این جعبه خط‌های میدان را به درون برمی‌گردانند و در مرکز آهنربا میدانی در خلاف جهت میدان آن می‌سازند.»

**M6** e:35, e:37. Now: «با مرزی در ۵ متری، برنامه $1.89$ … و با مرز ۱۵ متری $2.06$ … مرز باید بسیار دورتر از ۵ متر باشد», then the right value is 1.86. Problem: the nearer boundary is the better number; the text draws the opposite conclusion and does not say why. Corrected, after 1.86: «پس عدد $1.89$ فقط تصادفاً نزدیک‌تر است: خطای مرز نزدیک و خطای خانه‌های درشت یکدیگر را تقریباً حذف کرده‌اند. وقتی مرز در ۱۵ متری است و خانه‌ها را نزدیک دیوار ریز می‌کنیم، برنامه $1.88$ می‌دهد.» Beginning of e:35: «میدان راهرو را روی محور، در ۳٫۶ متری مرکز، می‌خوانیم.» (now the field «در ۳٫۶ متری مرکز است»).

**M7** e:43 (key idea). Now: «مرز شبکه یک جعبه ساختگی است … فقط دور بردن مرز … آن را آشکار می‌کند.» Problem: «ساختگی» is "faked"; and «فقط» is false: a sum of loops shows it too (e:37 does exactly that). Corrected: «شرط مرزی $\psi=0$ آهنربا را درون جعبه‌ای ابررسانا می‌گذارد که در واقعیت وجود ندارد. خطای آن با ریز کردن خانه‌ها کم نمی‌شود؛ مرز را دورتر ببرید و تغییر همان کمیتی را ببینید که می‌خواهید.»

**M8** g:95 (key idea). Now: «فقط راه دومی که مسئله را مستقل بیان می‌کند نشان می‌دهد که آیا مسئله درست را حل کرده‌ایم.» Problem: promises too much: with the same wrong steel curve both routes agree (j:44). Corrected: «… راه دومی که مسئله را از نو بیان می‌کند، می‌تواند خطای بیان مسئله را آشکار کند؛ خطای داده‌های مشترک را نشان نمی‌دهد.»

**M9** g:74, g:76, z:3. Now: «این مقدار را تکه‌های شیم اصلاح می‌کنند» and «می‌تواند در طرح بماند، به سه شرط». Problem: a promise, and the verdict leaves out that the 40 cm sphere is still above its limit (3.5 against 3.4); the summary drops the condition about the gradient as well. Corrected: «**برای تصویر، صفحه روی کاغذ می‌تواند در طرح بماند، به چهار شرط:** پیش از شیم‌بندی نصب شود، پس از آن جابه‌جا نشود، گرادیان آن حذف شود، و شیم‌بندی انحراف کره ۴۰ سانتی‌متری را نیز به کمتر از ۳٫۴ ppm برساند. شرط چهارم را در این فصل حساب نکرده‌ایم.» Same four in z:3 and s:62.

**M10** g:91. Now: «محدودیت دسترسی … باید برقرار بماند، تا وقتی میدان واقعی اندازه گرفته شود.» Problem: read "measure, and then it ends", whatever the result; and the magnet is on paper. Corrected: «اگر چنین آهنربایی ساخته شود، محدودیت دسترسی @sec-ch20-g-fringe باید برقرار باشد. فقط اگر اندازه‌گیری نشان دهد که میدان در همه جای راهرو کمتر از ۰٫۹ میلی‌تسلاست، مسئول ایمنی می‌تواند درباره تغییر آن تصمیم بگیرد.»

**M11** f:58 (warning). Now: «آوردن هیچ قطعه فولادی به نزدیک آهنربای روشن مجاز نیست … نصب و برداشتن پوشش فولادی کار سازنده … است.» Problem: it describes; and «آهنربای روشن» suggests that the magnet is off when no image is taken. Corrected: «هیچ‌کس نباید قطعه فولادی را به نزدیک آهنربای ابررسانا ببرد، حتی اگر محاسبه نیروی کوچکی نشان دهد. این آهنربا همیشه میدان دارد، حتی وقتی دستگاه تصویر نمی‌گیرد، و نیرو با نزدیک شدن به‌شدت بزرگ می‌شود. پوشش فولادی را فقط سازنده آهنربا و مهندس سازه باید طراحی، نصب یا جابه‌جا کنند.»

**M12** Three names for one quantity: «انحراف میدان» (main, g), «توزیع میدان» (d:28, d:44, d:46, e:23, e:27, e:33, g:76, two figures), «یکنواختی» with a value (m:34). The figure prints a limit of 10 ppm for the ERROR of «توزیع میدان»; the limit belongs to the deviation. Corrected: the quantity is «انحراف قله‌به‌قله»; what the mesh or the boundary spoils is «خطای انحراف»; the line in the figure «۱۰ ppm، برابر حد انحراف»; e:33 «میدان یکنواخت انحراف را تغییر نمی‌دهد».

**M13** main:7 «تقسیم بر میدان میانگین»; chapters 20 and 22 define it «تقسیم بر میدان مرکز». Corrected: «تقسیم بر میدان مرکز», or, if the program uses the mean: «در این فصل بر میدان میانگین تقسیم کرده‌ایم؛ تفاوت آن با تعریف @sec-ch20 ناچیز است».

**M14** «کره تصویربرداری» (main:7, main:13, `ch28-scene.tex`). The term taught in chapters 20 and 22 is «کره یکنواختی». Corrected: «کره یکنواختی» in all places; first use «کره یکنواختی به قطر ۴۵ سانتی‌متر (@sec-ch20)».

**M15** «شیب» is the slope of $A$ (a:9 and on) and the ramp of the gradient pulse (i:3, i:13, i:28, i:44, z:64, z:94, z:109). «شیب گرادیان» reads "slope of the gradient". Chapter 15 settled «بالاروی». Corrected: «یک میلی‌ثانیه پس از پایان بالاروی»، «بالاروی گرادیان ۰٫۲۲۵ میلی‌ثانیه طول می‌کشد»، «زمان بالاروی».

**M16** «جدول» for the $3\times3$ matrix (b:31, b:42 to b:52, b:81 key idea, b:87, c:15, h:67, z:21, z:40, z:79, z:104, z:124) beside eleven printed tables; «خانه» for its entries (b:42, b:52, b:86) and for the cells of the mesh. Corrected: «ماتریس مثلث» and «درایه» (both from chapter 3); «خانه» only for a cell. Key idea: «هر مثلث یک ماتریس $3\times3$ به معادله‌های سه گره خود اضافه می‌کند؛ …».

**M17** f:38 (bold), f:63 (key idea), z:14. Now: «هر مثلث فولادی باید روی منحنی باشد.» Problem: a triangle does not lie on a curve; alone in the box and the summary it is a riddle. Corrected: «**در هر مثلث فولادی، $B$ و $H$ باید با منحنی مغناطش سازگار باشند.**» Key idea: «… باید محاسبه را آن‌قدر تکرار کند که $B$ و $H$ در هر مثلث فولادی با منحنی همان فولاد سازگار شوند …».

**M18** d:5, d:3. Now: «این عدد خطای شبکه است» and «که انحراف واقعی آن ۹٫۳ است». Problem: 9.3 of the 823 belongs to the design (z:3 says «تقریباً همه»); nothing «واقعی» exists, the magnet is on paper. Corrected: «برنامه برای خود آهنربا هم، که انحراف طرح آن ۹٫۳ است، همین مقدار را می‌دهد. پس تقریباً همه این عدد خطای شبکه است.» d:3: «زهره شبکه را تغییر نمی‌دهد» (not «شبکه را دست نمی‌زند»), and quotation marks for Hadi's words: «همه چیز را نگه دار …».

**M19** s:50. Now: «اگر آسانسور بیمارستان ضعیف‌تر از نمونه باشد، تغییر آن در ۵ متری حداکثر چقدر می‌تواند باشد؟» Problem: a second reading is "less than 1000"; the limit of 37 nT is not named, and only that leads to 511. Corrected: «تغییر میدان در مرکز آهنربای اتاق ب نباید از ۳۷ نانوتسلا بیشتر شود. برای این کار، تغییر میدان آسانسور در ۵ متری خود آن حداکثر چقدر می‌تواند باشد؟»

**M20** g:89 (caption). Now: «برای یکنواختی همه سطرها یک پاسخ دارند». Problem: the column shows 1.6 to 2.9; "one answer" is a verdict that the table does not print. Corrected: «اثر در کره در همه سطرها کمتر از ۳ ppm است؛ میدان راهرو، بسته به نوع فولاد، کمتر یا بیشتر از حد ۰٫۹ میلی‌تسلاست.»

**M21** f:22. Now: «کاهش در میدان ضعیف کمتر شناخته شده است … مرز ناحیه‌های مغناطیسی». Problem: read "science knows little about it"; the glossary term is «حوزه مغناطیسی» (chapter 26), and «مرز» is the outer boundary in this chapter. Corrected: «به کاهش در میدان ضعیف کمتر توجه می‌شود. در این حالت دیواره میان حوزه‌های مغناطیسی فولاد فقط اندکی جابه‌جا می‌شود.» The sentence before: «تقریباً همه گشتاورهای مغناطیسی هم‌جهت شده‌اند».

**M22** b:67 against d:34. Now: «نصف کردن ضلع مربع‌ها خطا را تقریباً به یک‌چهارم تا یک‌سوم می‌رساند», then in d «به حدود یک‌چهارم». Problem: the printed column gives 0.38, 0.33, 0.32, 0.29: never a quarter; the text of d builds its «قانون» on the quarter. Corrected, b: «هر بار نصف کردن ضلع مربع‌ها خطای مرکز را به حدود یک‌سوم می‌رساند.» d: «وقتی خانه‌ها به اندازه کافی ریز باشند، خطای شبکه تقریباً با مجذور ضلع خانه متناسب است. … نسبت واقعی را باید با سه شبکه آزمود.»

## UNCLEAR

**U1** The word «جزء» ([element]{.ltr}) never appears, so the name of the method and of the chapter is not explained. a:25, add: «هر مثلث یک **جزء** ([element]{.ltr}) است؛ نام روش اجزای محدود از همین‌جاست.» Then change c:52 «برای هر جزء تازه، جریان، فولاد یا گرما» → «برای هر پدیده تازه».

**U2** «خانه» is used from the first page and never defined, and the reader has seen only triangles. c:15, before «$r$ را»: «شبکه این برنامه از خانه‌های مستطیلی ساخته شده است و هر خانه با یک قطر به دو مثلث تقسیم می‌شود.»

**U3** e:3 and on: the settled term «شرط مرزی» (chapter 5) does not appear in the lesson about it. Corrected: «زهره شبکه را در ۱۵ متری مرکز تمام کرده و آنجا شرط مرزی $\psi=0$ را گذاشته است.»

**U4** c:7 (and z:81). Now: «شاری که از دایره هم‌محور گذرنده از هر نقطه می‌گذرد، $2\pi\psi$ است.» Corrected: «دایره‌ای را در نظر بگیرید که از نقطه می‌گذرد و مرکز آن روی محور است. شار گذرنده از سطح این دایره $2\pi\psi$ است.»

**U5** c:15. Now: «نزدیک محور خطایی میان ۵ و ۱۷ درصد پیدا می‌شود.» Error of what? Corrected: «خطای $B_z$ نزدیک محور ۵ تا ۱۷ درصد می‌شود.»

**U6** f:34. Now: «برنامه هر بار فقط ۶۰ درصد راه را می‌رود، در مقیاس لگاریتمی.» Corrected: «به همین سبب برنامه مقدار تازه را کامل نمی‌گذارد: لگاریتم $\mu_r$ را فقط به اندازه ۶۰ درصد فاصله تا مقدار تازه تغییر می‌دهد.»

**U7** f:36. Now: «بزرگ‌ترین اختلاف با منحنی پس از هر حل چنین است: ۸۸، ۵۷، …». Of which quantity? Corrected: «بزرگ‌ترین اختلاف نسبی میان نفوذپذیری به‌کاررفته و مقدار منحنی پس از حل‌های پیاپی چنین است: …»

**U8** f:26 (heading). Now: «حلقه‌ای که باید چند بار پیموده شود». In a chapter full of current loops this is one of them. Corrected: «یافتن نفوذپذیری با تکرار محاسبه».

**U9** f:24 (caption) uses «مدل قرصی»; the disc is introduced only at f:42. Corrected: move «صفحه در این مدل یک قرص است که مساحت آن با مساحت دیوار برابر است» to the beginning of f:9, with the reason: «تا مسئله حول محور متقارن بماند».

**U10** h:30. Now: «فرض کنید زهره بگوید ۳٫۶ کلوین. … باز ۳٫۶۴. … و به کل آهنربا می‌رساند: ۷٫۲ وات.» Problem: 3.6 K of what; the right value (1.82) is not recalled, and 3.6 W stands beside it. Corrected: «فرض کنید برنامه زهره اختلاف بالا و پایین را به جای ۱٫۸ کلوین ۳٫۶۴ کلوین بدهد. با شبکه ریزتر هم همین عدد به دست می‌آید و مسئله آزمون درست حل می‌شود. اکنون زهره توان گرمایی خارج‌شده از سطح بیرونی را برای کل حلقه جمع می‌زند: ۷٫۲ وات. ولی سیم‌پیچ فقط ۳٫۶ وات می‌دهد.»

**U11** h:32 (bold). Now: «تراز می‌گوید در حالت پایا، آنچه وارد می‌شود باید خارج شود.» Corrected: «**تراز گرما** ([heat balance]{.ltr})**: در حالت پایا، توان گرمایی واردشده با توان گرمایی خارج‌شده برابر است.**»

**U12** h:63. Now: «عدد یک ساعت ۴ درصد کمتر می‌شود؛ گام زمان نیز وارسی «ریزتر» خود را دارد.» Corrected: «اختلاف دما پس از یک ساعت ۴ درصد کمتر می‌شود؛ پس گام زمانی را نیز باید کوتاه‌تر کرد و دید که نتیجه تغییر می‌کند یا نه.»

**U13** h:3. Now: «اگر بالای آهنربا ۱ کلوین گرم‌تر از پایین آن باشد». «بالای» is "above"; later it is a quarter of the ring. Corrected: «اگر یک‌چهارم بالایی بدنه آهنربا ۱ کلوین گرم‌تر از یک‌چهارم پایینی باشد، …».

**U14** «مسئله معلوم» (c:52, g:19, h:30) is a problem that is known; meant is one with a known answer. Corrected: c:36 «… چنین مسئله‌ای را **مسئله آزمون** می‌نامیم», then «مسئله آزمون» everywhere; table z:8 «مسئله آزمون با پاسخ معلوم».

**U15** i:34. Now: «پاسخی بیش از ۲ واحد درصد کمتر می‌دهد». "more than … less". Corrected: «پاسخ یک لایه مثلث در دیواره ۴۰ میلی‌متری ۲٫۲ واحد درصد کمتر از پاسخ هشت لایه است.»

**U16** j:34. Now: «دقت میدان … از قسمت در میلیون بهتر است». Corrected: «خطای میدان در ناحیه تصویربرداری کمتر از یک قسمت در میلیون است».

**U17** j:46. Now: «راهنمایی نهایی … منتشر کرد». Read "a final piece of help". Corrected: «ویرایش نهایی راهنمای خود را درباره … منتشر کرد».

**U18** m:8. Now: «اثر آن … را بیشتر از چه مقداری انتظار نداریم؟» Corrected: «اثر آن در کره ۴۵ سانتی‌متری تقریباً حداکثر چقدر است؟» And m:45: «بدون پاسخ پرسش سوم نمی‌دانیم که ۴۰ ppm انحراف آهنرباست یا خطای شبکه.»

**U19** s:62, s:72, s:56. «راهرو باید تغییر مسیر دهد» → «مسیر راهرو باید تغییر کند»؛ «که حد بالای برآورد … نیز نیست، همین لوله حدود ۱۰۰ کیلوپاسکال می‌خواهد» → «که هنوز کمی کمتر از حد بالای برآورد @sec-ch24 است، افت فشار همین لوله حدود ۱۰۰ کیلوپاسکال می‌شود»؛ «بتواند با محاسبه شما مخالفت کند» → «نتیجه آن بتواند محاسبه شما را رد کند».

**U20** z:185, z:190. Now: «شبکه‌های کوچک با محاسبه مداد و شمش با جواب سری یکی است.» and «این وارسی‌ها چند چیز را نشان نمی‌دهند: منحنی فولاد واقعی، …». Corrected: «نتیجه برنامه برای شبکه‌های دارای ۱ و ۹ گره درونی با محاسبه روی کاغذ، و برای شبکه ریز با جواب سری شمش، هم‌خوان است.» «اثر چند چیز در این محاسبه‌ها در نظر گرفته نشده است: تفاوت فولاد واقعی با منحنی ما، سوراخ‌ها و درزهای صفحه، …».

## WISH

**H1** Symbols: $W$ is the functional (a), the stored energy (d:39, z:23, z:133) and at the minimum these have opposite signs: use $E$ for the energy. $h$ is the side of a square (b) and the heat transfer coefficient (h:14); $d$ a coefficient (b:42) and a thickness (h:61, i:7). One warning at h:18: «در این درس $h$ دیگر ضلع مربع نیست.»

**H2** Headings that do not name their subject: c:1 «جسم گرد و دو وارسی نخست» → «تقارن محوری، و دو وارسی نخست»; d:1 «… و معنای ۸۲۳» → «… و منشأ انحراف ۸۲۳ ppm»; d:32 «مجذور ضلع» → «خطای شبکه با مجذور ضلع خانه متناسب است»; a:11 «فنری که وزنه دارد» → «کمیتی که کمینه می‌شود»; j:1 → «انتخاب نرم‌افزار، راستی‌آزمایی و صحه‌گذاری»; h:53 «کی» reads "who" → «چه وقت مدل ساده‌تر کافی است؟».

**H3** «N بار کوچک‌تر/کمتر»: g:3 «صد بار کوچک‌تر از خطای برنامه» → «یک‌صدم خطای برنامه»; g:31 «شانزده بار کمتر» → «فقط یک‌شانزدهم»; d:44 «$\sqrt{31}=5.6$ برابر کوچک‌تر شود» → «باید بر $\sqrt{31}=5.6$ تقسیم شود»; z:87 «هزار بار کوچک‌تر» → «حدود یک‌هزارم»; h:47 «چند برابر کم می‌کند» → «به نصف تا یک‌چهارم می‌رساند»; e:27 «با مکعب فاصله … کم می‌شود» → «با عکس مکعب فاصله متناسب است».

**H4** The program and the tool do not see, know or say: a:23 «یک گره شکل را به صورت هرم می‌بیند» → «با یک گره، نمودار $A$ هرم است»; e:25 «وارسی سوم می‌گوید» → «نتیجه وارسی سوم این است»; h:55 «مدل … نمی‌بیند» → «نشان نمی‌دهد»; j:3 «هیچ کدام نمی‌داند که پرسش ما درست است» → «هیچ نرم‌افزاری نشان نمی‌دهد که پرسش ما درست است».

**H5** d:26 «برای مهندس مکانیک عددی عالی است» (an excellent ERROR) → «برای محاسبه نیرو خطایی ناچیز است»; a:48 «ppmها به این نکته بستگی پیدا می‌کنند» → «در درس‌های بعد خواهیم دید که انحراف میدان، که از $B$ خوانده می‌شود، به همین سبب خطای بزرگی دارد»; c:54 «۸۲۳ ppm سر جای خود می‌ماند» → «انحراف همچنان ۸۲۳ ppm است».

**H6** Small stumbling blocks: z:44 «سیم‌پیچی به سطح مقطع» → «یک سیم‌پیچ با سطح مقطع»; z:64 «یک لوله بسته است» (closed at the ends?) → «لوله‌ای بدون شکاف طولی است»; z:111 «صفحه نازک‌تر به میدان بزرگ‌تری می‌رسد» → «میدان درون صفحه نازک‌تر بزرگ‌تر است»; f:42 «چه منحنی دارد» → «چه منحنی مغناطشی دارد».

## Title

«آزمایشگاه شبیه‌سازی میدان و گرما: روش اجزای محدود» is good and true: static field, heat and slow eddy currents are all in it, and nothing is promised that is missing. Keep it. `outline/chapters.yml` still has the old title («الکترومغناطیس/چندفیزیک (FEMM/Elmer)»), which is false now: neither program is run. Only if the coordinator wants the main lesson in the title: «… : روش اجزای محدود و وارسی نتیجه».

## Terms settled

| English | Write | Remark |
|---|---|---|
| mesh | «شبکه مثلثی» at the introduction (a:25), «شبکه» alone only inside chapter 28; in other chapters «شبکه اجزای محدود» | bare «شبکه» is the $k$-space grid in 44 and a network in 38, 43; in chapter 5 it is the finite-difference grid. One sentence at a:25: «این شبکه با شبکه منظم @sec-ch05 فرق دارد: مثلث‌ها می‌توانند اندازه‌های متفاوت داشته باشند.» |
| node | «گره» | glossary: see below |
| element | «جزء»، «اجزا» | U1; the text goes on with «مثلث» |
| cell | «خانه» | define it: U2; a matrix has «درایه» |
| boundary / boundary condition | «مرز» (outer edge of the mesh only) / «شرط مرزی» | domains have «دیواره», two triangles «ضلع مشترک» (a:48) |
| convergence | «همگرایی» | the word does not occur; chapter 19 uses «همگرا». Add at d:46: «این رفتار را **همگرایی** ([convergence]{.ltr}) می‌نامند.» |
| mesh error / rounding error | «خطای شبکه» / «خطای گرد کردن» | the second never occurs; the difference 0.485 out of 823 raises the question. One sentence at g:9 would help: «خطای گرد کردن رایانه در اینجا بسیار کوچک‌تر از این تفاوت است» (the expert must confirm it) |
| energy | «انرژی میدان»; the functional «تابعی انرژی $W$» | W2 |
| potential | «پتانسیل برداری» | good as it is |
| material curve | «منحنی مغناطش» | good, agrees with 26 |
| saturation | «اشباع مغناطیسی» at first use | good |
| plate | «ورق فولادی» | M1 |
| sphere of imaging | «کره یکنواختی» | M14 |

«راستی‌آزمایی» and «صحه‌گذاری» (j:42) are bold with English in chapter 19 already: here without bold and without English, with a reference to @sec-ch19. The same for «روش اجزای محدود» (5, 22): correct as it is.

## Sentences that say a simulation proves something

M8, M9 and W5 above. The rest is careful: main «هیچ نتیجه‌ای از آن مجوز … نیست» (write «هیچ نتیجه این فصل», «آن» has no owner), j:50, z:16, z:196 are good. j:44 «این راستی‌آزمایی است» stays.

## Studio

Task 3 can be read two ways (M19). The others are clear with these small changes: task 1 add «روی محور»; task 4 «زمان ماندگاری و بازه آن را با زمان رسیدن قطعه مقایسه کنید» (the marking gives points for the lower end, but the task does not ask for it); table s:23 «رسیدن قطعه سردساز» → «زمان رسیدن قطعه یدکی سردساز»; table s:33 «تغییر میدان بر اثر حرکت آسانسور، در ۵ متری آن»; table s:35 «افت فشار لوله‌ای به طول ۲۰ متر و قطر ۲۵۰ میلی‌متر، با چهار زانو». The points add up to 10. The answers use only given data.

## The warnings «Latin outside LTR» for ppm

Not a fault. On all pages the number stands to the right of «ppm» and is read in the right order, also in bold (p18, p25). The real fault is a line break between number and unit: p17 «۸۲۳ / ppm سر جای خود می‌ماند». Use a no-break space between number and «ppm». Wrapping every «ppm» in `{.ltr}` is not needed; chapters 20, 22 and 27 print it in the same way. «ppmها» (a:48) goes with H5.

## Glossary

- «node (mesh)»: the text prints [node]{.ltr}, so `check_terms.py` reports it as never introduced. Make the entry `node`, «گره», note: «نقطه‌ای از شبکه اجزای محدود که مقدار مجهول در آن حساب می‌شود.» No other row has "node".
- «mesh»: note → «مجموعه مثلث‌ها (یا اجزای دیگر) و گره‌هایی که ناحیه محاسبه را می‌پوشانند.» The mesh does not consist of nodes that «پر می‌کنند».
- «flux function»: note → «حاصل‌ضرب فاصله از محور در پتانسیل برداری، در مسئله‌ای با تقارن محوری؛ $2\pi$ برابر آن شار گذرنده از دایره هم‌محور است.»
- «magnetization curve»: the note says «ماده‌ای که در آغاز مغناطیده نیست»; the lesson does not. Add to f:9: «برای فولادی که در آغاز مغناطیده نیست».
- Bold with English in the text but no row: weak form «شکل ضعیف», Richardson extrapolation «برون‌یابی ریچاردسون», Biot number «عدد بیو» (h:55 sets only «بیو» in bold: take both words). New if accepted: element «جزء», convergence «همگرایی», energy functional «تابعی انرژی», heat balance «تراز گرما».

## Print faults (pNN = image number)

1. p16/p17: «میدان مرکز آن فرمول دقیقی دارد:» ends the page; the figure of the mesh stands between it and its equation. p12/p13 the same with the three equations and the figure of nine nodes.
2. p09: the heading of lesson 28.2 stands at the foot with two lines, then the MAP figure of the section before.
3. p25, p32: a third of the page is empty; both figures of p26 follow the text that needs them.
4. p35/p36: the self-test box of the software lesson is split over two pages.
5. p34, p35, p45: author names in the narrow last column break over the line and the brackets come apart («CSC, IT» / «Center for Science 2026»). Put the citations of the tools into one sentence below the table. «تجاری» stands in the column «نسخه»: add a column «مجوز».
6. p40, table of checks: «3.66 و $4.87$» mixes two fonts in one cell; and row 4 gives one error where the header promises a wrong and a right value: «۲٫۹۹۰ و $3.000\ \mathrm T$», or change the header.
7. `ch28-steel.tex`: the shaded label «صفحه دیوار» → «میدان درون ورق». `ch28-heat.tex`: «گرما از بالا وارد می‌شود» is true only for the inner surface: «گرما از بخش بالایی سطح داخلی وارد می‌شود».

## New recurring faults for all writers

- The effect of a part on a peak-to-peak value is not the peak-to-peak value of the part: name which one answers the question.
- «گذشتن از» a check means passing it or skipping it: «وارسی خطایی نشان نداد». A line that «از لبه می‌گذرد» crosses it: «بر لبه منطبق است».
- «کم کردن» is "subtract" and "reduce": in a heading «تفاضل».
- A comparison word (آینه، ترازو، جعبه) serves one object only in a chapter.
- "Independent route": say what the two routes share (data, geometry, material curve).
- A value just above a limit is not «بدون حاشیه»; it fails the test, and the same test holds for every option of a studio.
- "N روزه/ساعته" beside «قرارداد» is the duration of the contract.
- If a worse setting gives the better number, say that two errors cancelled.

## Nicknames for `picture-words.yml`

| word | term |
|---|---|
| جدول مثلث | ماتریس مثلث |
| مسئله معلوم | مسئله آزمون با پاسخ معلوم |
| مثلث روی منحنی | سازگاری B و H با منحنی مغناطش |
| آینه برنامه، مدل آینه‌ای | شرط تقارن در صفحه میانی؛ مدل نیمه |
| آینه فولادی | آهنربای قرینه؛ ورق آرمانی |
| دنیای برنامه | ناحیه محاسبه |
| جعبه ساختگی | شرط مرزی |
| وارسی ارزان | وارسی کم‌هزینه |
| درمان ساده | راه اصلاح |
| جسم گرد | جسم با تقارن محوری |

## Not checked

Sources, web pages, and the numbers, except those that a sentence compares (9.3 to 11.7, 51 against 50, the ratios in two tables, the plate results in `companion/ch28/expected/g_plate.txt`). Whether the rounding error is really small (table of terms), and whether the two errors in M6 cancel for the reason I give, is for the expert. Chapters 5, 7, 20 to 27 and 44 were searched for the terms, not read again.
