# Chapter 19, review "language" (Persian editor)

**Counts:** 59 findings: 16 WRONG, 20 MISLEADING, 20 UNCLEAR, 3 WISH. Then: title, one term each, glossary, print faults, recurring faults, nicknames.
Places: `a:59` = `chapters/19/_19-a-*.qmd` line 59; `main` = `chapters/19-bloch-pulseq-simulation-lab.qmd`. "Calc" = my own short calculation. All other judgements come from reading the text, the print (pages 7 to 40), the figure words and the glossary.

## WRONG

**R1** b:8-15, b:23, b:27, b:71, z:65. The listing shows blocks 1 to 7. Column ADC is 0 in ALL of them, and b:21 says «صفر یعنی رویدادی نیست». Still the self-test asks in which block data are recorded, the answer is «بلوک ۵», and @fig-ch19-blocks draws a recording in block 5. How I know: `bench_se.seq`; the first 16 repetitions record nothing, the first block with ADC 1 is block 117. A careful reader answers "in none" and is told that this is wrong. Easiest cure: print blocks 113 to 119 and say so:
«هفت خط زیر، بلوک‌های ۱۱۳ تا ۱۱۹، نخستین تکراری است که داده ثبت می‌کند. ۱۶ تکرار پیش از آن همین بلوک‌ها را بدون ثبت داده دارند.» Then b:23 «بلوک ۱۱۴ …» and so on; or keep blocks 1 to 7 and write after the listing:
«در این هفت خط ستون ADC صفر است، چون ۱۶ تکرار نخست داده ثبت نمی‌کنند. از تکرار هفدهم، همین ستون در خط پنجم هر تکرار ۱ است.» Self-test: «از تکرار هفدهم به بعد، داده در کدام یک از هفت بلوک هر تکرار ثبت می‌شود؟» Caption: «یک تکرار توالی گروه که داده ثبت می‌کند؛ …».

**R2** c:56 (key idea), safety. Now: «وارسی کتابخانه می‌گوید دستگاه می‌تواند توالی را اجرا کند». Read alone, this is permission to play the file. The check compares times and gradient limits with numbers that the group typed in itself, partly assumed (c:12). It knows nothing of the console, amplifier, heating. Corrected:
«وارسی کتابخانه فقط نشان می‌دهد که زمان‌ها و گرادیان‌های توالی با حدهایی که خودمان وارد کرده‌ایم سازگارند. نشان نمی‌دهد که توالی همان کاری را می‌کند که خواسته‌ایم، و مجوز اجرای آن روی دستگاه نیست. مسیر فضای $k$، زمان اکو و دامنه پالس را باید جداگانه با عددهای طراحی مقایسه کرد.»

**R3** z:184 (scope), safety. Now: «برای تصویربرداری از انسان بررسی نشده است». It describes and does not forbid; and z:168 teaches the reader to write a new file. Corrected:
«توالی این فصل یک تمرین محاسباتی است. این پرونده‌ها، و پرونده‌هایی که خودتان با برنامه فصل می‌سازید، نباید برای تصویربرداری از انسان یا جانور به کار روند. اجرای آن‌ها روی هر دستگاه واقعی، حتی با لوله آزمون، به وارسی جداگانه حدهای کنسول، تقویت‌کننده‌ها و سیم‌پیچ‌ها به دست مسئول آن دستگاه نیاز دارد (@sec-ch42).»

**R4** a:46. Now: «گرادیان بسامد اسپین را به اندازه $G x$ تغییر می‌دهد.» $Gx$ is a field; the factor is missing exactly in the chapter that warns against missing factors (b:39 defines the amplitude in Hz/m as $\bar\gamma G$). Corrected: «گرادیان بسامد اسپین را به اندازه $\bar\gamma\,G\,x$ تغییر می‌دهد.»

**R5** a:75 (self-test 3), a:31. Now: «برنامه‌ای پالس ۹۰ درجه را ۱۴ درجه می‌چرخاند.» The program does not rotate a pulse. a:31 «پالس … یک‌چهارم دور می‌چرخاند» has no object. Corrected: «در برنامه‌ای، پالس ۹۰ درجه مغناطش را فقط ۱۴ درجه می‌چرخاند. کدام ضریب جا افتاده است؟»; a:31 «… مغناطش را یک‌چهارم دور می‌چرخاند، یعنی ۹۰ درجه.»

**R6** b:21 against b:65 and the glossary. b:21 says that each event may have its own delay (c:19: the recording is delayed by the rise time). The key idea says «کدام پالس، گرادیان و ثبت داده با هم آغاز می‌شوند»; the glossary «هم‌زمان آغاز می‌شوند». Both are false for block 5, the most important one. Corrected b:21: «زمان همه رویدادهای یک بلوک از آغاز همان بلوک سنجیده می‌شود و هر کدام می‌تواند تأخیر خود را داشته باشد.» Key idea: «پرونده Pulseq فهرستی از بلوک‌هاست. هر بلوک مدت معینی دارد و پالس، گرادیان‌ها و ثبت داده آن مدت را معلوم می‌کند. …»

**R7** f:52, g:59. Now: «مدل درست نباید به تغییری بسیار کوچک در بسامد حساس باشد.» False as a general rule: signals without spoiling (balanced sequences) really depend on a few hertz. The reader would reject a right model. Corrected f:52: «گرادیان واهم‌فازساز این توالی همه فازها را در هر پیکسل پخش می‌کند. پس سیگنال جسم واقعی در این توالی نباید به تغییر بسیار کوچک بسامد حساس باشد.» g:59: «اگر گرادیان واهم‌فازساز چند دور کامل می‌دهد، بسامد همه اسپین‌ها را کمی تغییر دهید؛ نتیجه نباید تغییر کند.»

**R8** g:57-58. Rule 1: $N$ has no common divisor with the number of turns. Rule 2: «مانند ۸، ۱۱ و ۱۶». For this file (2 turns) 8 and 16 break rule 1. Corrected: «محاسبه را با دو مقدار دیگر $N$ که همین شرط را دارند تکرار کنید؛ برای ۲ دور، مثلاً ۵، ۷ و ۱۱.» And add: «۸ اسپین این فصل شرط را ندارد، ولی چهار فاز متفاوت می‌سازد که در این توالی کافی است.»

**R9** i:3, z:5, g:66 (key idea). Maryam's number is explained by «اکوی کاذب», and the key idea says that the spins «سیگنالی می‌سازند که در نمونه واقعی نیست». But her signal is 0.042, SMALLER than the right 0.193. The idea read alone predicts the opposite. What is wrong is that one phase stands for all. Corrected i:3: «مدل هادی با یک اسپین فقط یک فاز داشت. در مدل مریم اختلاف فاز دو اسپین یک دور کامل بود؛ پس آن مدل هم فقط یک فاز داشت، ولی فازی که در آن سیگنال کمترین مقدار است.» g:66: «برای هر وکسل تعداد فازهای **متفاوت** اسپین‌های محاسباتی مهم است، نه تعداد خود آن‌ها. فازهای کم، سیگنال را بسته به مقدارشان بیشتر یا کمتر از مقدار درست نشان می‌دهند. اسپین‌هایی با فاصله بسامدی یکسان $\delta f$ پس از زمان $1/\delta f$ دوباره هم‌فاز می‌شوند؛ این اکوی کاذب در جسم واقعی رخ نمی‌دهد.»

**R10** d:30. Now: «آزمون طول تنها روش اویلر را گرفت». Reads "the length test alone caught Euler"; the table shows five tests that caught it. Corrected: «آزمون طول از میان این خطاها فقط خطای روش اویلر را نشان داد؛ چهار آزمون دیگر هم آن را نشان دادند.»

**R11** d:30. Now: «بقیه فقط اندازه سیگنال را می‌بینند». The recovery test looks at $M_z$, the length test at the vector. Corrected: «زیرا نتیجه چهار آزمون دیگر به جهت چرخش بستگی ندارد.»

**R12** f:18. Now: «هر اسپین … تعداد صحیحی دور می‌چرخد و به همان جای نخست برمی‌گردد.» A spin of the model has a place, and it never left it. Corrected: «پس مغناطش هر اسپین در مدل هادی تعداد صحیحی دور می‌چرخد و جهت آن همان جهت پیش از گرادیان می‌شود. در نتیجه این مدل، گرادیان واهم‌فازساز هیچ اثری ندارد.»

**R13** c:12. Now: «کتابخانه همه این‌ها را به هرتز تبدیل می‌کند». "These" are gradient limits, $B_1$ and dead times; times do not become hertz, and $B_1$ was not given to the library (c:45 «خودمان»). Corrected: «کتابخانه حد گرادیان را به هرتز بر متر تبدیل می‌کند: ۱۰ میلی‌تسلا بر متر برابر است با $425770\ \mathrm{Hz/m}$. حد $B_1$ را باید خودمان وارسی کنیم.»

**R14** z:149. Now: «صفحه بسته». Reads "closed page"; meant is the page of the package. Corrected: «صفحه رسمی کتابخانه، و اجرا در این فصل».

**R15** z:64, s:71. $90/2\pi=14.3$ and $n=(5/13.28d)^2$: as written they mean $90/2\cdot\pi$ and $5/13.28\cdot d$ (rule of Ch 1). Corrected: `$90/(2\pi)=14.3$`؛ `$n=\left(\dfrac{5}{13.28\,d}\right)^2$` as a display.

**R16** z:163. Now: «اولی همه عددهای فصل را می‌سازد و به PyPulseq نیاز ندارد.» The numbers of c (480 errors, 3.28 ms, TE 7 and 8) are made with the library (`b_file.txt`). Corrected: «اولی عددهای شبیه‌سازی را می‌سازد … ؛ عددهای درس نوشتن توالی را برنامه سوم می‌سازد.» (Check which command does this.)

## MISLEADING

**R17** a:3, the word «اسپین» (117 times). It is said once that «اسپین» is short for «ایزوکرومات». That is good, but not true enough: in Ch 12 an isochromat is a PART OF THE SAMPLE whose moments all have the same Larmor frequency; here it is a calculated vector that also has a place, and two elements at different places can have one frequency. The glossary «spin» is a property of a particle. The key ideas («یک اسپین نمی‌تواند با خودش اختلاف فاز پیدا کند») are read alone. Then z:69 returns to «ایزوکرومات». Decision: **اسپین محاسباتی**. a:3: «در شبیه‌ساز، جسم را با تعدادی **اسپین محاسباتی** ([simulated spin]{.ltr}) نشان می‌دهیم. هر کدام یک بردار مغناطش است با یک مکان، یک بسامد و یک جفت $T_1$ و $T_2$، و نماینده میلیاردها پروتون پیرامون آن مکان است، نه یک پروتون. در این فصل آن را کوتاه «اسپین» می‌نامیم.» The full form stands in headings (f:1, g:1), key ideas (f:56, g:66, j:23), captions, table headers, the summary. z:69: «… از اختلاف بسامد چند اسپین محاسباتی به دست می‌آید.»

**R18** main:3, f:3 and all figures. «سفید، خاکستری، مایع، چربی و ضایعه» are names of tubes, but nothing says that they stand for brain tissues. «لوله سفید» reads as a white tube, and all solutions are «مایع». Then «ماده سفید» (f:3, f:48) and «لوله سفید» change places. Corrected main:3: «فانتوم پنج لوله ایستاده به قطر ۲۰ میلی‌متر دارد. فرض می‌کنیم محتوای آب و زمان‌های واهلش محلول هر لوله همان مقدارهای یکی از پنج بافت فصل ۱۶ باشد: ماده سفید، ماده خاکستری، مایع مغزی-نخاعی، چربی و ضایعه. لوله‌ها را کوتاه «سفید»، «خاکستری»، «مایع»، «چربی» و «ضایعه» می‌نامیم.» Afterwards always «لوله سفید». «برمی‌دارند» for "take" also reads "remove".

**R19** c:35, safety by contrast. Now: «چنین پرونده‌ای روی دستگاه اجرا نمی‌شود.» A promise that a machine refuses it, and by contrast that the other one runs. Corrected: «چنین پرونده‌ای را نباید به کنسول داد: زمان‌های آن با گام زمانی گرادیان سازگار نیست.»

**R20** c:68. Now: «پرونده درست است». Three lines above, the contrast of the file is «نامعلوم». Corrected: «این وارسی‌ها در پرونده خطایی نشان ندادند و هر دو برنامه همان را خوانده‌اند.»

**R21** s:13, s:51. «کدام را … باید اجرا کرد؟», «رد یا قبول شدن», «پذیرفتنی است»: a verdict on playing a sequence, for a machine that does not exist. Corrected s:13: «کدام طرح، و با چند میانگین، سه شرط را روی کاغذ برآورده می‌کند؟» s:51: «… برنامه می‌نویسد هر شرط برقرار است یا نه. اگر هر سه شرط برقرار باشد، طرح شما پاسخ درستی برای این تمرین است؛ این به معنای مجوز اجرا روی دستگاه نیست.»

**R22** f:52. Now: «با هر درجه تغییر دما … پس کمتر از یک‌هزارم درجه … کافی است», two lines after «نیم دور». «درجه» is an angle in this chapter. Calc: $1.72/2600=0.0007$. Corrected: «با هر درجه سلسیوس … ؛ پس تغییر دمایی کمتر از یک‌هزارم درجه سلسیوس برای این جابه‌جایی کافی است.»

**R23** i:19. Now: «روزی … که دستگاه روشن شود. اگر لوله مایع نزدیک نصف لوله سفید روشن بود». «روشن» = switched on, then bright. Corrected: «روزی … که دستگاه به کار بیفتد. اگر سیگنال لوله مایع نزدیک نصف سیگنال لوله سفید بود، …». Same in z:53: «سیگنال لوله مایع ۰٫۴۸ برابر سیگنال لوله سفید است».

**R24** i:31. Now: «آهنربای رومیزی اجازه دارد … ۱۶۰۰ قسمت در میلیون انحراف داشته باشد». A magnet has no permission; and the limit of Ch 20 is peak to peak. Corrected: «حدی که در @sec-ch20 برای آهنربای رومیزی گذاشتیم، ۱۶۰۰ قسمت در میلیون قله‌به‌قله در کره‌ای به قطر ۲۰ سانتی‌متر است، یعنی ۳۴۰۶ هرتز. فرض می‌کنیم انحراف با توان دوم فاصله از مرکز متناسب باشد.» Caption i:33 and field.tex:13: «میدانی با انحراف برابر حد آهنربا», not «مجاز». Also: with «۳۹ میلی‌متر» a pencil gives 518, not 530 (calc; the program uses 39.4): print ۳۹٫۴.

**R25** a:23 against e:19. «ترتیب این دو کار مهم نیست» and «ترتیب مهم است». The second lost its condition. Corrected e:19: «هنگام پالس، برخلاف زمان انتظار، ترتیب مهم است: …». And «۰٫۰۰۲۵ از جواب دقیق فاصله دارد»: of what? «… به اندازه ۰٫۰۰۲۵ مغناطش تعادلی با جواب دقیق اختلاف دارد».

**R26** a:52 (key idea). «گام کوتاه تنها هنگام پالس لازم است» : e:19 shows that one step for the whole rectangular pulse is nearly exact. Corrected: «هنگام انتظار و گرادیان، یک گام بلند هم دقیق است و برای فاز پایان گام فقط سطح گرادیان اهمیت دارد. گام کوتاه فقط هنگام پالس لازم می‌شود، به‌ویژه وقتی دامنه پالس تغییر می‌کند.»

**R27** main:21. Now: «سیگنال لوله سفید در سه روش تا ۲ درصد با رابطه می‌خواند.» The third method IS the formula. Corrected: «در هر دو شبیه‌ساز، سیگنال لوله سفید کمتر از ۳ درصد با رابطه اختلاف دارد. ولی سیگنال لوله مایع در شبیه‌ساز هادی بیش از هفت برابر مقدار آن در شبیه‌ساز مریم است.» (0.408/0.400 = 1.020.)

**R28** d:45 (key idea). «توان خود آزمون‌ها»: power (also the statistical one). «هنوز باز است» is a nickname, also main:31. Corrected: «با خطای عمدی معلوم می‌کنیم هر آزمون چه خطاهایی را نشان می‌دهد. درباره خطایی که هیچ آزمونی نشان نمی‌دهد، هنوز چیزی نمی‌دانیم.» main:31: «… کدام خطاها را آزموده‌اید و کدام را نه».

**R29** z:7. «آنچه … می‌توان دانست این است که معادله‌ها درست حل شده‌اند». d:39 taught that passed tests exclude only what they can show. Corrected: «پیش از ساخت دستگاه می‌توان نشان داد که برنامه از آزمون‌های با جواب معلوم می‌گذرد و نتیجه آن به گام و تعداد اسپین محاسباتی وابسته نیست.»

**R30** h:22. «فرضی که اختلاف را از میان ببرد، علت است.» The cause is that it does NOT hold. Corrected: «اگر با برقرار کردن یک فرض اختلاف از میان برود، علت اختلاف برقرار نبودن همان فرض در توالی است.»

**R31** h:48 (key idea). «تغییر فاز پالس سهم آن را حذف کند»: h:28 finds 6 per cent below. Corrected: «… یا تغییر فاز پالس سهم آن را تقریباً حذف کند.»

**R32** s:45. «طرح شما را بدون رابطه و با شبیه‌سازی … می‌آزماید»: "without A and B" denies both (rule after Ch 21). And the example line `--studio 200 12 26` prints plan A and 26 averages before the answer. Corrected: «برنامه همراه، سیگنال طرح شما را با شبیه‌سازی حساب می‌کند، نه با رابطه: …», example with other numbers, e.g. `400 20 10`.

**R33** a:48 against g:19, g:66. «نمونه» is the signal sample («یک گام تا نمونه بعدی», c:39, s:55) and the specimen («نمونه واقعی»). Corrected in g:19, g:66: «جسم واقعی».

**R34** h:26, h:44, z:163. Names of the two files: «پرونده گروه», «پرونده نخست», «پرونده دوم», «پرونده آماده گروه» (this one is the SECOND). Define in h:26: «پرونده‌ای را که تا اینجا به کار بردیم **پرونده نخست** و پرونده با گام فاز ۱۱۷ درجه را **پرونده دوم** می‌نامیم.» z:163: «دومی پرونده دوم گروه را … اجرا می‌کند.»

**R35** h:26. «فاز پالس با گام ۱۱۷ درجه و قاعده $n(n+1)/2$ تغییر کند»: two rules without their relation. Corrected: «فاز پالس شماره $n$ برابر $117^\circ\times n(n+1)/2$ باشد.» And «در برنامه نویسنده پرونده» reads "programmer of the file" → «در برنامه‌ای که پرونده را می‌نویسد».

**R36** f:32. «این پرانتز رابطه @eq-ch16-se است»: no bracket is in sight. «چون $M_z$ از $-y$ آغاز کرده است، $yE_1$ به آن اضافه می‌شود» loses the reason for the sign. Corrected: «این همان عبارت درون پرانتز @eq-ch16-se است … $M_z$ از $-y$ آغاز می‌کند و پالس ۱۸۰ درجه علامت آن را عوض می‌کند؛ پس تا پالس بعدی $+yE_1$ از آن می‌ماند: …». Also f:22: $y$, $z$ are here two amounts of magnetization, beside gradients on axes $x$, $y$: add «در این بخش $y$ و $z$ دو عددند، نه نام محور.»

## UNCLEAR

**R37** Programs, tests and people who see and think. d:3 «پایتون دستورها را فهمیده است» → «دستورها از نظر زبان پایتون خطا ندارند»؛ a:78 «این گام می‌داند با هر فرمان چه کند» → «این گام اثر هر فرمان را حساب می‌کند»؛ d:16, d:54 «اعتراض می‌کند» → «خطا را نشان می‌دهد»؛ d:36 «هیچ‌کدام نمی‌پرسد» → «هیچ‌کدام نشان نمی‌دهد»؛ c:33 «وارسی‌ها چه می‌بینند» → «هر وارسی کدام خطا را نشان می‌دهد»؛ c:63, d:52 «نمی‌بیند» → «نشان نمی‌دهد»؛ z:66 «فقط می‌پرسد» → «فقط وارسی می‌کند که …»؛ f:18 «برای برنامه او … وجود ندارد» (R12)؛ g:37 «هادی فقط قله را دیده است و مریم فقط دره را» → «مدل هادی فقط نقطه بیشینه این منحنی را دارد و مدل مریم فقط نقطه کمینه را». «می‌خواند», «می‌نویسد», «اجرا می‌کند» of a program are safe.

**R38** f:5, f:14, g (10 times «پیکان»). Never introduced; it stands also in the title of z:131. Once in f:5: «مغناطش عرضی هر اسپین را با یک پیکان نشان می‌دهیم.» Outside the paragraphs that describe the figure: «بردار مغناطش», «جمع برداری مغناطش عرضی».

**R39** b:45, f:5, g:39. «۲ دور به هر پیکسل می‌دهد» and «باز ۲ دور» (garden path «خوانش باز»). Say once what turns: «اختلاف فاز دو لبه پیکسل ۲ دور است.» b:45: «سطح گرادیان بلوک ۶ و سطح نیمه دوم گرادیان خوانش روی هم $1000\ \mathrm{m^{-1}}$ است؛ پس اختلاف فاز دو لبه پیکسل دوباره ۲ دور می‌شود.»

**R40** c:39, c:65. «هیچ حدی شکسته نشده», «کدام حد شکسته می‌شود؟» → «هیچ کمیتی بیشتر از حد خود نیست»؛ «کدام کمیت از حد خود بیشتر می‌شود؟»

**R41** e:1-47, c:35-43. Four things are «گام»: time step, raster, step of $k$, phase step. e:13 «گام زمانی» is the step of the simulator, c:35 «گام زمانی گرادیان» the raster, c:43 «گام دستگاه» again the raster. See the table of terms. e:47 «پرونده، گام محاسبه و طول گام کنار رفتند» → «خطا در پرونده، در رابطه‌های هر گام و در طول گام را کنار گذاشتیم. فقط شیوه نشان دادن جسم در دو برنامه مانده است.»

**R42** e:27. «از ۱۱۷ میکروثانیه به بعد»: later or shorter? «برای گام‌های ۱۱۷ میکروثانیه و کوتاه‌تر، با نصف شدن گام، خطا به حدود یک‌چهارم می‌رسد.»

**R43** e:5-11, g:41-51. Headers «مایع به سفید، هادی», «مایع، ۲ دور» name no quantity. → «نسبت سیگنال مایع به سفید، شبیه‌ساز هادی»؛ «سیگنال مایع با ۲ دور». Captions: «نسبت سیگنال مایع به سفید با سه طول گام؛ نصف شدن گام آن را تغییر نمی‌دهد.»

**R44** h:34. Header «گرادیان تنها» reads "lonely / only gradient" → «فقط گرادیان» as in Ch 16.

**R45** g:60, g:62. «مغناطش عرضی زنده است» → «هنوز مغناطش عرضی چشمگیری باقی است». «مغناطش عرضی از ده‌ها پالس باقی می‌ماند» → «مغناطش عرضی ده‌ها پالس پیشین هنوز باقی است».

**R46** g:3. «یک دور کامل است، یعنی هیچ» → «یک دور کامل است و یک دور کامل با نبود اختلاف فاز فرقی ندارد». g:29 «زمان خرابی آن را می‌دانیم» → «زمان اکوی کاذب آن را هم از پیش می‌دانیم».

**R47** f:50. Heading «نشانه‌ای ارزان» → «آزمون با تغییر کوچک بسامد».

**R48** a:5. Heading «اول بچرخان، بعد واهلش بده» : an order to whom? → «محاسبه یک گام: نخست چرخش، سپس واهلش». a:25 «پالس هم یک چرخش است» → «اثر پالس هم یک چرخش است».

**R49** h:1, h:7, h:57. «اختلاف رابطه با شبیه‌سازی» (which relation?) → «چرا رابطه ساده اکوی اسپینی با شبیه‌سازی اختلاف دارد»؛ «فرض را در شبیه‌ساز اجرا کنیم» → «فرض رابطه را در شبیه‌ساز برقرار کنیم»؛ «دو پرونده هنوز فرق دارند؟» → «آیا سیگنال مایع در دو پرونده هنوز اختلاف دارد؟»

**R50** i:35. «سایه‌روشن یکنواختی ندارد» → «روشنایی آن در همه جای لوله یکسان نیست». «اسپین‌هایی را که از تشدید دورند کامل نمی‌چرخانند» → «مغناطش اسپین‌های خارج از تشدید را کمتر از ۹۰ و ۱۸۰ درجه می‌چرخانند» (check for the angle about the tilted axis: «با زاویه و محور درست نمی‌چرخانند» is safe).

**R51** i:29. «لوله سفید به ۲۷ و لوله مایع به ۴٫۷ می‌رسد»: the quantity is lost over the display. → «پس نسبت سیگنال به نوفه در لوله سفید ۲۷ و در لوله مایع ۴٫۷ است.»

**R52** d:8, d:18. «طول مغناطش در طول پالس»: two meanings in one line. → «بدون واهلش، اندازه بردار مغناطش هنگام پالس نباید تغییر کند.» Name of the test: «اندازه بردار».

**R53** d:54, s:40. «همکاری … وارد کرده / شبیه‌سازی کرده است» reads "cooperation" → «یکی از همکاران». d:54 «کدام آزمون نخست اعتراض می‌کند؟» has no order in time → «کدام آزمون این خطا را آشکارتر نشان می‌دهد: چرخش آزاد یا بازیابی؟»

**R54** j:9-17. Three names: «نمودار توزیع فاز», «نمودار فاز گسترده», «دسته‌های هم‌فاز»; the first is never explained. After the table: «نمودار توزیع فاز گسترشی از نمودار فاز گسترده است: به جای اسپین‌های محاسباتی، مسیرهای همدوسی را دنبال می‌کند.» (expert: confirm). j:11 «در صفحه‌ها ندیدیم» → «ذکر نشده». j:12 «چند مخزن اسپین» are real spins → «چند جمعیت پروتون با تبادل» (expert: confirm). j:17 «خطر اکوی کاذب با شماست» → «باید خودتان اکوی کاذب را وارسی کنید»; «MRzero» → «MRzero-Core».

**R55** s:90. «مرز، با همه ۶۰۰ ثانیه، نزدیک ۴۶۵ میلی‌ثانیه است»: limit of what? → «اگر همه ۶۰۰ ثانیه را به کار ببریم، کوچک‌ترین $T_1$ لوله ضایعه که با آن طرح الف شرط‌ها را برآورده می‌کند، نزدیک ۴۶۵ میلی‌ثانیه است.»

**R56** z:129. «خطا را حدود یازده برابر کوچک‌تر می‌کند» → «خطا را به حدود یک‌یازدهم می‌رساند». z:137 «فقط بازگشت نخست در $t=0$ می‌ماند»: at zero nothing returns → «فقط قله $t=0$ می‌ماند و اکوی کاذبی نیست».

## WISH

**R57** z:145 «با نام از پرونده آن فصل»: notes of the project, and «پرونده» a third meaning. Delete. z:15 «ب‌م‌م» is not explained → «بزرگ‌ترین مقسوم‌علیه مشترک».

**R58** m:6, m:19, z:29: Latin digits in prose and no units. Print the line of the file as a code block (as in b:33), then ask. Amplitude in $\mathrm{Hz/m}$, times in microseconds.

**R59** Captions that say what is drawn, not what is seen. scene: add «فقط لوله مایع در دو تصویر روشنایی متفاوتی دارد.» voxel: «… جمع برداری در مدل هادی کم نمی‌شود و با هشت اسپین صفر است.» number: «ده اسپین با فاصله یکسان در ۱۰۰ میلی‌ثانیه اکوی کاذب می‌سازند.» answer: «با تغییر فاز پالس، سیگنال لوله مایع از ۰٫۴۸ به ۰٫۱۸ سیگنال لوله سفید می‌رسد.»

## Title

Now two programs stand in the title; one of them (KomaMRI) was never run, and only a supplementary lesson names it. The slash also prints badly. In the manner of 27, 29, 36, 44:
**«آزمایشگاه شبیه‌سازی: از معادلات بلاخ تا پیش‌بینی تصویر یک توالی»**. Second choice: «شبیه‌سازی توالی: از پرونده توالی تا تصویر پیش‌بینی‌شده».

## One term each

| Concept | Write | Remarks |
|---|---|---|
| simulator | شبیه‌ساز | already the same in Ch 5, 12, 15 to 18; «برنامه» only where the code is meant |
| sequence file | پرونده توالی | Ch 16 (z) and Ch 17 have «فایل توالی» once each: carry list. In this chapter «پرونده» alone is only the sequence file |
| sequence block | بلوک توالی، then «بلوک» | good |
| event | رویداد | used but never bold; «فرمان» (a:3, a:78) only before b, then «رویداد». Ch 38 has «جدول رویداد»: agrees |
| raster time | گام زمانی گرادیان | Ch 15. Replace «گام دستگاه» (c:43, z:66) |
| timing check | وارسی زمان‌بندی | good, consistent |
| time step of the simulation | گام محاسبه؛ its length «طول گام» | never «گام زمانی» alone (R41) |
| spoiler / crusher | گرادیان واهم‌فازساز / گرادیان کراشر | as Ch 15; «کراشر» alone is safe |
| phase step | گام فاز | as Ch 16, 17; never «گام» alone |
| leftover transverse magnetization | مغناطش عرضی باقی‌مانده | as Ch 16. «باقی‌مانده» alone (f:20 heading, h:20, i:40, z:18) is the glossary's "residual" of a fit: write it in full |
| dummy excitation | تکرار بدون ثبت داده؛ the pulse «پالس بدون ثبت داده» (Ch 16) | replace «تکرار آغازین» (s:80, s:96, z:154) |
| steady state | حالت پایا | good |
| phantom | فانتوم for the whole, «لوله» for one part | Ch 13, 17, 18 and glossary; «جسم آزمون» goes. «جسم» stays for the imaged object |
| element of the simulation | اسپین محاسباتی، short «اسپین» | R17 |

## Glossary

- Change `sequence block`: «بخشی از پرونده توالی با مدت معین؛ زمان آغاز پالس، گرادیان‌ها و ثبت داده آن از آغاز بلوک سنجیده می‌شود.»
- Change `false echo`: «هم‌فاز شدن دوباره تعداد محدودی اسپین محاسباتی با فاصله بسامدی یکسان؛ در جسم واقعی رخ نمی‌دهد.»
- Change `operator splitting`: «روش تقریبی حل معادله که در هر گام، اثر بخش‌های معادله را پشت سر هم حساب می‌کند، مانند چرخش و سپس واهلش.» Now it does not say that it is approximate.
- Change `verification`, `validation` (no first_chapter): the rows know only the sense of device design, the chapter prints another. Add «در شبیه‌سازی: وارسی اینکه برنامه معادله‌های مدل را درست حل می‌کند.» and «در شبیه‌سازی: مقایسه نتیجه با اندازه‌گیری، تا معلوم شود مدل برای کاربرد مورد نظر کافی است.» first_chapter 19.
- New, 19: `simulated spin, اسپین محاسباتی` «بردار مغناطشی با مکان، بسامد، $T_1$ و $T_2$ معین که در شبیه‌ساز نماینده بخش کوچکی از جسم است.»; `sequence file, پرونده توالی` «متنی که همه رویدادهای یک توالی و زمان آن‌ها را فهرست می‌کند.»; `sequence event, رویداد` «پالس، گرادیان یا ثبت داده‌ای که در یک بلوک توالی می‌آید.»; `simulator, شبیه‌ساز` «برنامه‌ای که پاسخ یک مدل را حساب می‌کند.»
- `dead time` is taught in Ch 35 but used in c:12, z:154: half a sentence there: «زمان مرده، یعنی فاصله لازم میان پالس و ثبت داده».

## Print faults

- p. 11: columns of the listing are shifted in row 7 (the number 28580). Pad the other rows.
- p. 15/16: @tbl-ch19-faults breaks after three rows, and the last row, to which a whole section refers, is on the next page. The same for the simulators (p. 28/29) and the summary (p. 33/34). Keep the first on one page.
- p. 9: the sentence «همه گام همین است:» and its code are on two pages. p. 13: indented code without its `def` line looks cut; dedent.
- p. 22: figure 19.7, the label «جواب درست (سیاه)» stands far from its curve and lies on the grid line. Names of functions inside Persian lines (check_timing, calculate_kspace, increment) print in the right order with correct spaces; monospace would help.
- p. 27: `$1.72\ \mathrm{Hz}$` in a Persian table cell is fine; «$N$های دیگر» prints as "Nهای": write «مقدارهای دیگر $N$».
- s:69 begins with a space. «حاصل ضرب» (a:46, s:25) → «حاصل‌ضرب».

## New recurring faults for all writers

1. A self-test or answer is checked against the printed data, not against the figure or the program (listing without a recording, answer "block 5").
2. "The program checked it" is read as permission: say against which numbers, who typed them, and that it is no permission.
3. An element of a model does not carry the bare name of the real thing in a key idea.
4. A test for a wrong model («نباید حساس باشد») names the sequence for which it holds.
5. Tubes or curves named after tissues: say once what is in them. «سفید» and «روشن» are not free words.
6. An example command must not contain the answer of the task.
7. A shortened name («باقی‌مانده», «گام», «پرونده») must have one meaning in the chapter.
8. «بسته» is package and closed; «تنها» before a noun phrase after a subject reads "alone".

## Nicknames for `picture-words.yml`

«نشانه‌ای ارزان» → آزمون سریع با تغییر کوچک بسامد؛ «مغناطش … زنده است» → هنوز باقی است؛ «آزمون اعتراض می‌کند» → خطا را نشان می‌دهد؛ «خطا هنوز باز است» → آزموده نشده است؛ «حد شکسته می‌شود» → از حد بیشتر می‌شود؛ «قله را دیده است» → مدل فقط یک فاز دارد؛ «زمان خرابی» → زمان اکوی کاذب؛ «آهنربا اجازه دارد» → حد پذیرش آهنربا؛ «گام دستگاه» → گام زمانی گرادیان.

## Not checked

Sources and web pages of the simulators and of the citations; the numbers, except those marked "calc" and the diffusion value 0.18 (confirmed: 0.181 from @eq-ch19-mean); the companion commands were read, not run; the web edition.
