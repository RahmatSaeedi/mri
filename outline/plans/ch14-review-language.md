# Chapter 14: review of the Persian editor

**Counts:** WRONG 13, MISLEADING 24, UNCLEAR 15, WISH 4 (56 rows). `main` = `chapters/14-rf-excitation-pulse-design.qmd`; `a` … `z` =
`chapters/14/_14-a-selection.qmd` … `_14-z-closing.qmd`; the number is the line. Pages are printed page numbers. Judgements on
usual Persian terms rest on my own knowledge (no web).

## WRONG: the sentence, taken alone, says something false

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| W1 | j:62, z:5, z:84, z:161; also main:11 «نمی‌گذرند», i:57 «نگذشت» | «پالس‌های ۱۸۰ درجه با گرادیان ثابت از این معیار می‌گذرند»؛ «VERSE از این حد می‌گذرد» | «از معیار گذشتن» is also "to pass the test". The safety result can be read as its opposite. In z:161 the limit is a LOWER bound, and VERSE goes below it: the same verb with the opposite direction. | j:62 «با پالس‌های ۱۸۰ درجه و گرادیان ثابت، $B_{1,\text{rms}}=3.58$ میکروتسلاست، بیشتر از معیار؛ پس این طرح معیار را برآورده نمی‌کند.» z:5 «در طرح بالینی، پالس‌های بازکانونی ۱۸۰ درجه با گرادیان ثابت معیار $B_{1,\text{rms}}$ را برآورده نمی‌کنند.» z:84 «و از حد بیشتر می‌شود». z:161 «انرژی VERSE می‌تواند از این حد پایین کمتر باشد، چون گرادیان آن ثابت نیست.» |
| W2 | g:17 | «فاز بخش بازکانونی در گرادیان نخست قرینه می‌شود و گرادیان دوم آن را حذف می‌کند» | The pulse reverses the phase, not the first gradient (g:9 says so). «آن را» can also be the refocused part itself. | «گرادیان نخست به مغناطش عرضی فازی وابسته به مکان می‌دهد. پالس فاز بخش بازکانونی‌شده را قرینه می‌کند، و گرادیان دوم، که همان سطح را دارد، این فاز را به صفر می‌رساند. بخش‌های دیگر در عرض برش چند دور فاز می‌گیرند و جمع آن‌ها نزدیک صفر است.» |
| W3 | c:5 (guess) | «سیگنال چند درصد جمع همه پیکان‌های برش است؟» | The signal IS the sum of the arrows, so the answer is 100. Meant: per cent of the sum if all had one direction. | «سیگنال چند درصد مقداری است که اگر مغناطش عرضی همه نقطه‌های برش هم‌جهت بود، به دست می‌آمد؟» |
| W4 | m:57 | «جمع دو پالس با بسامدهای حامل $+\delta$ و $-\delta$ برابر است با پالس نخست ضرب در $2\cos(2\pi\delta t)$» | «پالس نخست» is the pulse at $+\delta$. The factor belongs to the pulse without any offset. | «… برابر است با همان سینک با بسامد حامل $f_0$، ضرب در $2\cos(2\pi\delta t)$.» |
| W5 | h:38 | «پالس‌ها سینک ۹۰ درجه با $\mathrm{TBW}=4$ و $T_1=840$ میلی‌ثانیه است؛ این مقدار ماده سفید در ۳ تسلاست» | Broken: the pulses "are" a $T_1$; plural subject, singular verb. | «پالس‌ها سینک ۹۰ درجه با $\mathrm{TBW}=4$ هستند. برای بافت $T_1=840$ میلی‌ثانیه گرفته‌ایم، یعنی مقدار ماده سفید در ۳ تسلا (@sec-ch12).» |
| W6 | h:50 | «فاصله ۲۰ درصدی بیشترین اثر را دارد، ولی از آن لایه تصویر نداریم.» | "Effect" was defined two paragraphs earlier as crosstalk, so this says that the 20 % gap has the MOST crosstalk. «آن لایه» has no owner. | «در این جدول، فاصله خالی ۲۰ درصدی تداخل را بیش از همه کم می‌کند. بهای آن این است که از بافت میان دو برش تصویری نداریم.» |
| W7 | e:14 | «@fig-ch14-large و جدول زیر همان سینک را در پنج زاویه نشان می‌دهند.» | The figure shows three angles (30, 90, 180). | «@fig-ch14-large همان سینک را در سه زاویه نشان می‌دهد و @tbl-ch14-large در پنج زاویه.» |
| W8 | d:13 | «برای سینک، TBW تعداد گذرهای صفر به‌اضافه دو نقطه پایانی است: هر گذر $1/\mathrm{BW}$ از گذر بعدی فاصله دارد» | The two central zeros are $2/\mathrm{BW}$ apart; the reason disproves the count. | «صفرهای سینک در $t=\pm1/\mathrm{BW}$، $\pm2/\mathrm{BW}$ و … هستند. پالسی که در $\pm t_p/2$ بریده شود، با شمردن دو نقطه پایانی، به تعداد $\mathrm{TBW}$ صفر دارد؛ این برای عددهای زوج است.» |
| W9 | d:3 | «هادی سینک را در دو سر می‌بُرد … مریم می‌گوید: … هر دو درست می‌گویند.» | Hadi has said nothing. | «هادی می‌گوید: «سینک را در دو انتها ببُریم تا پالس کوتاه شود.» مریم می‌گوید: «هر چه پالس کوتاه‌تر شود، لبه برش پهن‌تر می‌شود.» هر دو درست می‌گویند.» |
| W10 | a:37 | «$\delta=426\times20=8.5$ کیلوهرتز» | False equality: the product is 8520. The same line stands in print on page 10. | «$\delta=426\times20=8520$ هرتز، یعنی حدود ۸٫۵ کیلوهرتز است.» |
| W11 | j:34 | «زاویه و چرخش گرادیان در آن بازه تغییر نمی‌کند» | "Rotation of the gradient": no gradient rotates. Two subjects, one verb. | «نه زاویه‌ای تغییر می‌کند که پالس در آن بازه می‌چرخاند، و نه فازی که گرادیان در آن بازه می‌سازد.» |
| W12 | h:63 | «چرا چربی در ۵۰ میلی‌تسلا برش را تقریباً جابه‌جا نمی‌کند؟» | Fat does not move the slice; the excited layer of fat stands elsewhere. | «چرا در ۵۰ میلی‌تسلا لایه‌ای از چربی که برانگیخته می‌شود، تقریباً همان لایه آب است؟» |
| W13 | b:35 | «سطح $k$ فاز $-2\pi kz$ می‌سازد» | $k$ is not an area; it is $\bar\gamma$ times an area (@eq-ch14-ke). | «مانند @sec-ch13، گرادیان باقی‌مانده فاز پیکان را به اندازه $-2\pi k_e(t)z$ تغییر می‌دهد.» |

## MISLEADING: a reasonable reader can take another meaning

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| M1 | main:11, i:1, i:77, j:62; j:7 «حد $B_{1,\text{rms}}$» | «چه پالس‌هایی از حد گرمای بدن نمی‌گذرند؟»؛ «حد گرما … را تعیین کرده است» | The chapter tests only its own criterion, 2 µT, taken from the simulations of one study (i:57). «حد گرمای بدن» makes the answer a promise of safety. One quantity has four names: حد گرما، معیار گرما، بودجه گرما، حد. | main:11 «و در طرح دستگاه بالینی کدام پالس‌ها معیار طراحی ما برای گرما را برآورده می‌کنند؟» Heading i:1 «نرخ جذب ویژه و حدهای آن». j:7 «معیار $B_{1,\text{rms}}=2$ میکروتسلا». j:62 «معیار گرما، نه حد فرستنده، …». After j:62 add: «این نتیجه فقط درباره معیار طراحی است و به معنای ایمن بودن پالس برای یک فرد نیست.» |
| M2 | i:36–43, i:57, i:74, z:84 | «حالت کار: عادی»؛ «در حالت عادی، افزایش دمای …»؛ «به حد عادی رسیده» | «در حالت عادی» reads "normally" (known fault). The glossary has «حالت کاری». | Header «حالت کاری». Row and text: «حالت کاری عادی». i:74 «به حد SAR کل بدن در حالت کاری عادی رسیده است». i:57 «در هیچ مدل و هیچ مکانی SAR از حد حالت کاری عادی بیشتر نشد». |
| M3 | i:43–47 | «بدن را بدون خنک شدن فرض کنید … $\Delta T=0.21$ K» | The lesson stops at the number. 0.21 beside the limit 0.7 reads "three times on the safe side". It is a mean over the body for 6 minutes only. | Add: «این عدد میانگین همه بدن در ۶ دقیقه است. نقطه‌هایی از بدن می‌توانند بسیار گرم‌تر شوند و آزمون طولانی‌تر گرمای بیشتری می‌دهد؛ پس این حساب فقط اندازه عدد ۲ را نشان می‌دهد، نه ایمنی را.» |
| M4 | i:38–39 | «بخشی از بدن: ۲ تا ۱۰» | A limit that is a range: which one applies? | Add below the table: «حد بخشی از بدن به نسبت جرم در معرض میدان به جرم کل بدن بستگی دارد: هر چه این نسبت بزرگ‌تر باشد، حد کوچک‌تر است.» (source row: `facts/standards-safety.md`, section 4) |
| M5 | a:39, b:74, z:3 | «پالس هادی چه برشی می‌سازد؟»؛ «بخش گم‌شده سیگنال هادی» | «هادی» straight after a noun reads "conductor" (settled fault); «سیگنال هادی» is the worst. | a:39 «پالس مستطیلی کوتاه چه برشی می‌سازد؟» b:74 «همین نکته نشان می‌دهد چرا بیشتر سیگنال آزمایش آغاز فصل از دست رفت.» z:3 «پالس مستطیلی کوتاه، که هادی فرستاد، دو کاستی داشت.» |
| M6 | main:28, h:5, h:13, h:19, m:6, m:31; `ch14-fat.tex:12` | «برش چربی کجاست»؛ «برش چربی، برش آب نیست» | «برش چربی» is a cut of fat. The heading is a riddle. | Define once at h:7: «لایه‌ای از چربی را که پالس برمی‌انگیزد، **لایه چربی** می‌نامیم.» Heading «جابه‌جایی لایه چربی نسبت به لایه آب». main:28 «پالس کدام لایه از چربی را برمی‌انگیزد». Figure: «لایه آب»، «لایه چربی». |
| M7 | c:23 against c:10, c:27, c:45 | «فاز از یک سطح برش تا سطح دیگر آن دو دور کامل تغییر می‌کند.» | «سطح» is a face here and the area of a gradient in every other line of the lesson. | «فاز از یک لبه برش تا لبه دیگر آن دو دور کامل تغییر می‌کند.» Keep «سطح» in this chapter for the area only; at c:10 write once «سطح زیر منحنی گرادیان (از این پس: سطح گرادیان)». |
| M8 | c:45, c:49 | «با نصف سطح بازفازساز، سیگنال لوله کامل به $7.93$ …»؛ «۱٫۰۴ برابر نصف سطح» | Reads "with half of the rephasing gradient". Meant: a rephaser whose area is half that of the slice gradient. | c:49 «با گرادیان بازفازسازی که سطح آن نصف سطح گرادیان زمان پالس است، سیگنال …». c:45 «برای ۹۰ درجه، سطحی که بیشترین سیگنال را می‌دهد $1.04$ برابر نصف سطح گرادیان زمان پالس است؛ سیگنال در آنجا ۱٫۴ درصد بیشتر از سیگنال با همان نصف است.» |
| M9 | c:53 (key idea) | «گرادیانی برعکس، با نصف سطح گرادیان زمان پالس و سطح بخش پایین‌رونده» | Reads "half of (the area during the pulse and the area of the ramp)". | «گرادیانی با علامت مخالف این فاز را حذف می‌کند. سطح آن برابر است با نصف سطح گرادیان در زمان پالس، به‌اضافه تمام سطح بخش پایین‌رونده.» |
| M10 | e:30 | «در ۹۰ درجه دامنه نادرست است، ولی شکل هنوز خوب است» | «دامنه» is the pulse amplitude $B_{\max}$ in d:23–48 and two lines above (e:12). Here it is the transverse magnetization. Same at j:19 «این دامنه‌ها» (echoes). | «در ۹۰ درجه، تبدیل فوریه مغناطش عرضی مرکز را ۵۷ درصد بزرگ‌تر از مقدار درست می‌دهد، ولی پهنای نیم‌رخ هنوز قابل قبول است: ۵٫۵ میلی‌متر.» j:19 «برای سیگنال اکوها، نسبت به پالس‌های ۱۸۰ درجه، این مقدارها را می‌دهد:» |
| M11 | f:42, f:47; `ch14-slr.tex:6`, `ch14-scene.tex:13` | «$\lvert b\rvert$ دلخواه را بنویسید»؛ «نیم‌رخ دلخواه»؛ «برش ۵ میلی‌متری دلخواه» | «دلخواه» first means "arbitrary, any" (z:184 uses it so). | «مطلوب»: «$\lvert b\rvert$ مطلوب را بنویسید»، «نیم‌رخ مطلوب». Scene: «برش مطلوب، ۵ میلی‌متر». |
| M12 | d:3, d:36–39, z:13 | «بریده» as a value in the column «پنجره»; «بریدن» of the sinc | Same root as «برش» (slice): «سینک بریده» beside «نیم‌رخ برش». And "cut" is not a window; all four pulses are cut. | Table and `ch14-sinc.tex:8`: «بدون پنجره». Text: «کوتاه کردن سینک»، «پایان ناگهانی سینک». |
| M13 | d:58 (key idea), z:13 | «حاصل‌ضرب زمان–پهنای‌باند، تیزی لبه برش را تعیین می‌کند.» | The chapter's own table disproves it: at TBW 4 the edge is 0.86 or 1.98 mm (window), and 1.32 with SLR. | «با شکل پالس ثابت، نسبت پهنای لبه به ضخامت برش را حاصل‌ضرب زمان–پهنای‌باند تعیین می‌کند: هر چه این عدد بزرگ‌تر باشد، لبه تیزتر است.» |
| M14 | d:65 | «چرا با تغییر مدت پالس در TBW ثابت، گرادیان برش نیز باید تغییر کند؟» | It need not, unless the thickness is fixed; the condition stands only in the answer. | «مدت پالس را با TBW ثابت تغییر می‌دهیم و می‌خواهیم ضخامت برش همان بماند. چرا گرادیان برش باید تغییر کند؟» |
| M15 | d:48 | «دامنه را پهنای باند تعیین می‌کند.» | False without «برای زاویه چرخش معین»; j:7 to j:19 change the amplitude with the angle. | «برای یک زاویه چرخش معین، دامنه را بیشتر پهنای باند تعیین می‌کند.» |
| M16 | h:23, z:171 | «بسامد آهنربای دائمی با هر درجه گرم شدن ۲٫۶ کیلوهرتز کم می‌شود» | A magnet has no frequency. | «با هر درجه گرم شدن آهنربای دائمی، میدان $B_0$ ضعیف‌تر و بسامد لارمور ۲٫۶ کیلوهرتز کمتر می‌شود.» z:171 «تغییر بسامد لارمور در دستگاه رومیزی». |
| M17 | h:32 | «دما باید در محدوده ۰٫۳ درجه بماند» | A total range of 0.3 or ±0.3? Which temperature, and for which goal? | «در زمان تصویربرداری، دمای آهنربا نباید بیش از ۰٫۳ درجه با دمای لحظه تنظیم بسامد فرق کند. در این حد، سیگنال لوله توپی‌دار کمتر از ۰٫۵ درصد سیگنال لوله کامل می‌ماند.» |
| M18 | h:40, h:58 | «فاصله دو برش نسبت به ضخامت» | Centre to centre, or the empty gap? With «۰ ٪» the first reading is impossible, but the reader must work that out. The last two headers name an order, not a quantity. | Header 2 «فاصله خالی میان دو برش (درصد ضخامت)», cells 0, 10, 20 without the sign. Headers 3 and 4: «سیگنال، برانگیزش به ترتیب مکان» and «سیگنال، برانگیزش یک در میان». h:58 «فاصله خالی میان برش‌ها …». |
| M19 | h:21 | «چربی و آب از دو لایه متفاوت بدن می‌آیند» | The signals come, not the substances. | «در تصویر یک برش، سیگنال چربی و سیگنال آب از دو لایه متفاوت بدن است.» |
| M20 | i:61 | «پالس یکسان در ۵۰ میلی‌تسلا حدود چند هزار برابر کمتر گرما می‌دهد.» | "Thousands of times less" (listed trap), «حدود چند», and the scaling was said to fail at 3 T. | «برای همان پالس‌ها، رابطه $f_0^2$ نسبت SAR در ۳ تسلا به SAR در ۵۰ میلی‌تسلا را حدود ۳۶۰۰ می‌دهد. این فقط مرتبه بزرگی است.» |
| M21 | j:17 | «هر پالس ۱۲۰ درجه فقط $\sin^2 60^\circ=0.75$ مغناطش را بازکانونی می‌کند» | A fraction without its whole: which magnetization? | «هر پالس ۱۲۰ درجه، در مرکز برش، فقط ۷۵ درصد مغناطش عرضی پیش از پالس را بازکانونی می‌کند: $\sin^2 60^\circ=0.75$.» |
| M22 | j:19, j:21 | «بهای ۱۲۰ درجه، ۱۳ درصد سیگنال است»؛ «توان … را می‌توان ۶۰ تا ۸۳ درصد کم کرد. یک گروه این را بدون کاهش سیگنال گزارش کرده است» | Base missing twice. «بدون کاهش سیگنال گزارش کرده» attaches to the reporting. | «پس سیگنال اکوهای بعدی ۱۳ درصد کمتر از سیگنال با پالس‌های ۱۸۰ درجه است.» «یک گروه پژوهشی گزارش کرده است که با این کار توان رادیوفرکانس، نسبت به رشته‌ای از پالس‌های ۱۸۰ درجه، ۶۰ تا ۸۳ درصد کم شد و سیگنال کم نشد» (expert: confirm the base in the source). |
| M23 | j:52 | «پس فقط حدود ۰٫۶ میلی‌متر از آن هر دو پالس را می‌گیرد» | «آن»: fat, region or pulse? «هر دو پالس» can be the two refocusing pulses just compared. | «پس پالس ۹۰ درجه و پالس بازکانونی VERSE فقط در لایه‌ای به ضخامت حدود ۰٫۶ میلی‌متر، هر دو بر چربی اثر می‌گذارند.» |
| M24 | g:52 | «تا اینجا فرض کردیم همه آب جسم در یک میدان است. چربی و برش‌های همسایه این فرض را به هم می‌زنند.» | A gradient was on all the time, so the field was never the same; and neighbouring slices do not touch this assumption. | «تا اینجا فقط آب داشتیم و هر بار فقط یک برش برانگیختیم. در بدن چربی هم هست، و در یک تصویربرداری چند برش پشت سر هم برانگیخته می‌شود.» |

## UNCLEAR: the reader has to stop

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| U1 | main:3, main:5; `ch14-scene.tex:6,19` | «یک توپی پلاستیکی»؛ «لوله توپی‌دار»؛ «لوله با توپی» | «توپی» also means "a ball-like one" and the hub of a wheel. Never explained; two names for the tube. | main:3 «… یک توپی می‌گذارد، یعنی استوانه پلاستیکی توپری به طول ۱۰ میلی‌متر که همه سطح مقطع لوله را پر می‌کند. لوله‌ای را که توپی دارد **لوله توپی‌دار** و دیگری را **لوله کامل** می‌نامیم.» Figure labels: «لوله توپی‌دار». |
| U2 | b:1, b:57 (key idea), b:20, c:23, z:3, z:70, z:94 | «جمع پیکان‌ها» in a heading, key idea, caption, answers and summary | «پیکان» is the drawing, the term is transverse magnetization. It is never introduced as a name (b:7 only says that the component «is» an arrow). | b:7 add: «در این درس‌ها این بردار مغناطش عرضی را به کوتاهی **پیکان** می‌نامیم.» Heading b:1 «زاویه‌های کوچک: جمع برداری مغناطش عرضی». Key idea: «… مغناطش عرضی هر مکان برابر است با جمع برداری مغناطش‌های عرضی کوچکی که بازه‌های پالس ساخته‌اند.» z:3 «در لوله کامل، مغناطش عرضی نقطه‌های مختلف برش یکدیگر را حذف کردند …». |
| U3 | g:15, g:17, g:40, j:17, z:80 | «بخش بازکانونی»، «سهم بازکانونی مغناطش»، «برش بازکانونی» | «بازکانونی» is the adjective of the PULSE. For the magnetization it must be passive (z:86 already has «بازکانونی‌نشده»). In g:40 the comma after «و» breaks the clause. | «بخش بازکانونی‌شده» everywhere. g:40 «سهم وارون‌شده مغناطش طولی $\lvert b\rvert^2$ است. سهم بازکانونی‌شده مغناطش عرضی نیز، اگر گرادیان‌های کراشر به کار روند، $\lvert b\rvert^2$ است.» |
| U4 | c:1 against g:9 | «بازفازسازی» and «بازکانونی» | Two neighbouring ideas, never compared; a reader takes them for synonyms. | Add at g:9: «بازکانونی کردن با بازفازسازی فرق دارد. گرادیان بازفازساز فازی را حذف می‌کند که گرادیان برش ساخته است. پالس بازکانونی علامت فاز را عوض می‌کند و فاز ناشی از نایکنواختی $B_0$ را نیز در لحظه اکو صفر می‌کند.» |
| U5 | f:34 | «هر پالس نرم را می‌توان به $n$ پالس سخت کوتاه … تقسیم کرد» | «پالس نرم» is used once and defined nowhere (Ch 11 defines only «پالس سخت»). | «هر پالسی را که $B_1$ آن با زمان تغییر می‌کند (پالس نرم، [soft pulse]{.ltr}) می‌توان با $n$ پالس سخت با فاصله $\Delta t$ تقریب زد.» |
| U6 | f:44, f:64, h:54 | «که انرژی پالس کمینه شود» | «انرژی پالس» is defined only at i:13, two lessons later, and there as something other than energy. | f:44 «که انتگرال $B_1^2$ در زمان پالس کمینه شود؛ این کمیت را در @sec-ch14-i-sar انرژی پالس می‌نامیم.» |
| U7 | a:49, main:13 | «نیم‌رخ بسامدی باید باریک‌تر شود و لبه‌های آن نیز تیز باشد … را **نیم‌رخ برش** می‌نامند» | «نیم‌رخ» is used in main:13 and at the start of a:49 before its definition; «نیم‌رخ بسامدی» is never defined; «لبه‌ها … باشد». | Put the definition first: «نمودار اندازه مغناطش عرضی بر حسب $z$ را **نیم‌رخ برش** ([slice profile]{.ltr}) می‌نامند. نیم‌رخ باید باریک‌تر شود و لبه‌های تیزتری داشته باشد. برای این کار …» |
| U8 | j:31, j:40 | «در میانه پالس آهسته‌تر و در دو سر تندتر پیش برویم»؛ «آهسته می‌رویم» | Go where? The guess cannot be made: neither gradient nor duration is named. | «دامنه پالس در میانه زیاد و در آغاز و پایان کم است. گرادیان و $B_1$ را در میانه با هم کوچک‌تر و زمان آن بخش را طولانی‌تر می‌کنیم؛ در آغاز و پایان برعکس. مدت کل ثابت است. انرژی چه می‌شود؟» j:40 «در میانه پالس، گرادیان و $B_1$ را کوچک می‌کنیم و زمان لازم را از آغاز و پایان پالس می‌گیریم.» |
| U9 | i:72 | «پالسی دو برابر طولانی‌تر و زاویه آن نصف می‌شود» | Two halves with different subjects; «دو برابر طولانی‌تر» can be 2 or 3 times. | «مدت پالسی دو برابر و زاویه چرخش آن نصف می‌شود؛ شکل آن تغییر نمی‌کند. انرژی چند برابر می‌شود؟» |
| U10 | i:21, j:7, j:13, j:17, k:36, m:37 | «$E=34.5$ دارد»؛ «$156$ می‌خواهد»؛ «انرژی … $716$ است» | Numbers without a unit, and in j:13 without a noun. | i:21 «$E=34.5\ \mathrm{\mu T^2\,ms}$». j:13 «انرژی پالس ۱۸۰ درجه … برابر $156\ \mathrm{\mu T^2\,ms}$ است، بیش از سه برابر $E_{\max}$.» k:36 likewise. |
| U11 | d:42 | «پهنای لبه فاصله ۹۰ تا ۱۰ درصد است» | Per cent of what; one edge or both? | «پهنای لبه، فاصله دو نقطه در یک سوی برش است که در آن‌ها $\lvert M_{xy}\rvert$ به ۹۰ و ۱۰ درصد مقدار بیشینه می‌رسد.» |
| U12 | e:26 | «در شکل ۱۸۰ درجه، سهم وارون‌شده یعنی $(1-M_z/M_0)/2$، و تبدیل فوریه به بیشینه ۱ مقیاس شده است.» | The first half has no verb; the reader does not learn that the vertical axis differs from the other two panels. | «در نمودار ۱۸۰ درجه، محور عمودی سهم وارون‌شده، $(1-M_z/M_0)/2$، است و تبدیل فوریه چنان مقیاس شده که بیشینه آن ۱ باشد.» |
| U13 | e:34 | «مرکز از ۱۸۰ درجه می‌گذرد و دوباره به سوی $+z$ برمی‌گردد» | The centre of the slice does not move. | «زاویه چرخش در مرکز برش از ۱۸۰ درجه بیشتر می‌شود و مغناطش آنجا دوباره به سوی $+z$ برمی‌گردد.» |
| U14 | d:54 | «اگر فرستنده بدن در این طرح …»؛ «پس حد گرادیان در دستگاه رومیزی و حد $B_1$ در دستگاه بالینی مدت پالس ۹۰ درجه را تعیین می‌کند.» | «فرستنده بدن» = "the body's transmitter". The last sentence joins two limits under one singular verb. | «اگر سیم‌پیچ فرستنده بدن …». «پس کمترین مدت پالس ۹۰ درجه را در دستگاه رومیزی حد گرادیان تعیین می‌کند و در دستگاه بالینی حد $B_1$.» |
| U15 | z:46 | «چه ضخامتی از چربی هر دو پالس را می‌بیند» | Fat does not see; a nickname in a question that is read alone. | «ضخامت لایه‌ای از چربی که هر دو پالس بر آن اثر می‌گذارند چقدر است:» |

## WISH

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| V1 | c:43, f:1, g:5, g:19, j:5 | «نصف، ولی نه دقیقاً»؛ «از نیم‌رخ به پالس: دو چندجمله‌ای»؛ «دو کار، یک کمیت»؛ «بهای یک برش خوب»؛ «بودجه گرما» | Headings must name the subject. SLR, the main method of the chapter, is in no heading. | «سطح دقیق گرادیان بازفازساز»؛ «الگوریتم شینار–لو رو: از نیم‌رخ به پالس»؛ «وارونگی و بازکانونی با $\lvert b\rvert^2$»؛ «دامنه و مدت پالس ۱۸۰ درجه»؛ «بیشترین انرژی هر پالس بازکانونی». |
| V2 | c:39, d:33, k:21, j:42 | «سمت چپ: … سمت راست: …» | Settled: a caption with two pictures begins with «راست:». j:42 does not name its panels. In d:33 «پنجره موج‌های کنار برش» reads as one noun chain. | d:33 «راست: نیم‌رخ برش. چپ: پالس‌ها. همه برای ۹۰ درجه و ۲۱۲۹ هرتز. اگر از پنجره استفاده کنیم، موج‌های کنار برش کوچک‌تر و لبه پهن‌تر می‌شود.» j:42 begin «راست: نیم‌رخ برش. چپ: $B_1$ و گرادیان.» |
| V3 | f:58 | «لبه در همان مدت، یک‌سوم باریک‌تر است و دامنه فقط ۴ درصد بیشتر.» | A comparative with a fraction. | «با همان مدت، پهنای لبه پالس SLR دوسوم پهنای لبه سینک است و دامنه آن فقط ۴ درصد بیشتر است.» |
| V4 | i:28 | «از $\alpha^2$ جلو می‌زند» | Nickname in a caption. | «در زاویه‌های بزرگ، انرژی پالس‌های SLR سریع‌تر از $\alpha^2$ زیاد می‌شود.» |

## Glossary

| Term | Problem | Proposed |
|---|---|---|
| excitation k-space | The note gives a number (an area times the ratio), not a space. | «فضایی که مکان در آن، در هر لحظه پالس، برابر است با $\bar\gamma$ ضرب در سطح گرادیان باقی‌مانده تا پایان پالس.» |
| time-bandwidth product | «سنجه تیزی نیم‌رخ برش» is true only for one pulse shape (M13). | add «برای یک شکل پالس» |
| rephasing gradient | Correct, but the text has no word «واهم‌فازشدگی». | «گرادیانی پس از پالس، با علامت مخالف گرادیان برش، که اختلاف فاز درون برش را حذف می‌کند.» |
| slice profile | The text means the transverse part for excitation, $\lvert b\rvert^2$ for the other pulses. | «اندازه مغناطش عرضی (یا سهم وارون‌شده یا بازکانونی‌شده) پس از پالس بر حسب مکان …» |
| carrier frequency | «بسامد مرجع پالس» collides with the settled «بسامد مرجع» of the receiver. | «بسامد مرکز باند پالس؛ مکان برش را تعیین می‌کند.» |
| optimal control | «معادلات بلاخ» | «معادله بلاخ», as in the text |
| hard pulse (Ch 11) | «تقریبا بی‌گزینش» | «تقریباً»; Ch 14 shows that with a gradient this pulse does select a slice of 11 mm: «با باند پهن» |
| new rows | used, but missing | soft pulse «پالس نرم»; inversion pulse «پالس وارونگی» (bold at g:7 without its English name) |

## Print faults

1. Page 32: the citation of Conolly and Hargreaves breaks over two lines; the opening bracket prints on the far left and «1988» begins the next line. Page 30:
   the citation of Parsa and Webb breaks in the same way. Shorten both sentences or move the citation to a line of its own.
2. Page 22, list of the four steps: items 2 and 3 begin with a bare letter, `**$B$.**`, and print as «B.» and «A.» like a list number. Write «**چندجمله‌ای $B$.**»، «**چندجمله‌ای $A$.**».
3. Page 39: «درون برش ۱۸۰ درجه، ۱. ۲) چون …» puts the answer 1 beside the number of the next answer. Write «درون برش ۱۸۰ درجه برابر با یک است.»
4. Answers that begin with a number: none begins with a Persian digit, and I enlarged page 39: exercises 3, 4 and 5 begin with a formula and print in the right order.
   But «تمرین ۴.» followed at once by $(25/15)^2$, and «تمرین ۳.» by $-(15+0.56)$, have no noun. Write «SAR برابر می‌شود با …» and «سطح بازفازساز برابر است با …».
5. Page 14: the English word «turns» stands in a displayed formula. End the formula at $=2$ and say «دور» in the sentence.
6. Figure 14.6 (page 17): the legend «۲، پنجره هن» does not say that the number is TBW, and writes «هن» where the text has «هَن». Write `$\mathrm{TBW}=2$، هَن`.
7. The self-test box of lesson a breaks inside question 3 (pages 10 and 11): one word, «کجاست؟», stands alone. Half of pages 8 and 13 is empty.
8. j:54 begins with a space; harmless in print.

## New recurring faults for all writers

1. **«از حد/معیار می‌گذرد»** means "exceeds" and "passes the test"; with a lower bound it even means "goes below". Write «بیشتر است از»، «کمتر است از»، «برآورده می‌کند/نمی‌کند».
2. **«دلخواه»** is "arbitrary". The wanted value is «مطلوب» or «خواسته‌شده».
3. **«برش» + a substance** («برش چربی») is a cut of that substance: «لایه‌ای از چربی که برانگیخته می‌شود».
4. **Signal as a per cent of "the sum"**: say of which sum (all in one direction).
5. **«نصف سطحِ X»** when X itself has an area: say of whose area it is the half.
6. **An adjective of the tool given to its object**: «پالس بازکانونی» refocuses, «مغناطش بازکانونی‌شده» is refocused.
7. **«هر دو درست می‌گویند»** after a scene in which only one person speaks.
8. **«A و B … را تعیین می‌کند»** for two machines with two limits: one clause for each machine.
9. **A design criterion is not «حد بدن»**: a self-chosen criterion keeps its own name in the opening question, answer and summary.

## Nicknames for `outline/picture-words.yml`

| Word | Term |
|---|---|
| «جمع پیکان‌ها»، «پیکان‌های پالس» (heading, key idea, answer) | جمع برداری مغناطش عرضی |
| «برش چربی»، «برش آب» | لایه چربی / آبِ برانگیخته‌شده |
| «پالس مکان را نمی‌شناسد» (h:3)، «SLR … را نمی‌شناسد» (f:64) | اثر پالس فقط به بسامد لارمور بستگی دارد؛ در طراحی SLR وارد نمی‌شود |
| «پالس را می‌بیند»، «مغناطش طولی را می‌بیند» | پالس بر … اثر می‌گذارد |
| «بودجه گرما» | بیشترین انرژی پالس در معیار $B_{1,\text{rms}}$ |
| «از $\alpha^2$ جلو می‌زند» | سریع‌تر از … زیاد می‌شود |
| «دامنه … جا دارد» (m:31) | دامنه می‌تواند تا … زیاد شود |
| «آهسته می‌رویم» (VERSE) | گرادیان و $B_1$ کوچک‌تر، زمان طولانی‌تر |
| «سیگنال گم‌شده» | کاهش سیگنال بر اثر اختلاف فاز |

## Not checked

- Physics beyond what a sentence claims; the numbers were only compared with `companion/ch14/expected/` where a sentence depended on them (lessons c, h, j).
- For the expert: the base of «۶۰ تا ۸۳ درصد» in Hennig 2003 (M22), and whether 2 µT in Yao 2021 covers whole-body, head and local SAR or only one of them (i:57 says «حد»).
- Sources of the citations, usual terms in published Persian texts (no web), and the HTML version.
- Print: every page from 7 to 45 was seen as an image; parts of pages 22, 32, 38 and 39 were enlarged. The code listings were not read.
