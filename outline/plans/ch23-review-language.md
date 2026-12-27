# Chapter 23, review of the Persian editor

**Counts:** 9 WRONG, 25 MISLEADING, 20 UNCLEAR, 4 WISH; 58 rows.

`main` is `chapters/23-magnet-manufacturing-winding.qmd`; `a:43` is line 43 of `chapters/23/_23-a-position.qmd`, and so on for `b` to `j`, `m`, `z`.
Text after «Corrected» is ready to paste; where a row gives part of a sentence, the rest stays, with its references. Page numbers are the printed ones.

**General judgement.** Short, calm, natural Persian. The two reports, the guess boxes, the dispute about 62.9 ohm and the table «دو گزارش زهره» work and should stay.
The faults form five families: (1) one word for two things («قالب», «سیم‌پیچی», «کشش», «مقاومت», «اتصال»); (2) one thing with several names (loose place, slip, needed heat);
(3) headings and labels that are riddles; (4) conditions lost in the key ideas and the summary; (5) safety rules written as descriptions («نمی‌ایستد», «دارد»).

## WRONG

**1 (WRONG)** b:7, the guess box. Now: «در جریان ۵۰۰ آمپر، چه لغزش ناگهانی می‌تواند سیم را از حاشیه دمایی‌اش بیرون ببرد: حدود ۱۰ میکرومتر، ۱۰۰ میکرومتر یا یک میلی‌متر؟» Problem: with the chapter's own limit (8 to 32 µm) at least two of the three answers are right; the smallest slip is meant. Corrected: «در جریان ۵۰۰ آمپر، کوچک‌ترین لغزش ناگهانی که حاشیه دمایی سیم را تمام می‌کند چقدر است: حدود ۱۰ میکرومتر، ۱۰۰ میکرومتر یا یک میلی‌متر؟»

**2 (WRONG)** Figure 23.10, `diagrams/ch23-switch.tex` (page 26). Problem: in the right picture the charging current goes up the left side, so it crosses the coils from left to right; in the left picture the arrow of 500 A comes down the left side, so the coils carry it from right to left. The current seems to reverse when the switch closes. Corrected: turn the 500 A arrow round (clockwise), and give the label «0.5 A» an arrow through the switch, because now it stands between switch and source and seems to belong to the source.

**3 (WRONG)** a:18. Now: «جمع همه مرتبه‌ها انحراف قله‌به‌قله ۴۰۳ ppm می‌دهد.» Problem: the reader adds the four printed numbers and does not get 403. Even done correctly along the axis, the four printed orders give 412. Also «کره ۴۵ سانتی‌متری» does not say radius or diameter, and «سهم مرتبه $n$» does not say of what. Corrected: «هر $Z_n$ انحراف ناشی از مرتبه $n$ در نقطه‌ای است که محور به مرز کره‌ای به قطر ۴۵ سانتی‌متر می‌رسد. مرتبه ۱ در یک سوی کره $-211$ و در سوی دیگر $+211$ ppm است. برنامه میدان همه مرتبه‌ها، از جمله مرتبه‌های بالاتر از ۴، را در سراسر کره حساب می‌کند. تفاوت بیشترین و کمترین مقدار، یعنی انحراف قله‌به‌قله، **۴۰۳ ppm** است؛ این عدد جمع ساده چهار عدد بالا نیست.» (The writer should confirm that the program evaluates it this way.)

**4 (WRONG)** z:115, answer to exercise 6. Now: «نوار … ۰٫۰۵ درصد از فشردگی خود را از دست می‌دهد.» Problem: this says that 0.05 per cent of the grip is lost, which is nothing; meant is a loss of strain of 0.05 per cent, that is $5\times10^{-4}$, about the size of the whole reserve of table 23.4. Corrected: «نوار کمتر از سیم‌پیچ منقبض می‌شود، پس کرنش فشردگی میان آن دو به اندازه ۰٫۰۵ درصد، یعنی $5\times10^{-4}$، کم می‌شود.»

**5 (WRONG)** c:54, key idea. Now: «خطای یک‌سویه پهنای سیم با تعداد دورها متناسب است، ولی انحراف معیار جمع خطاهای تصادفی …». Problem: the error of the width does not depend on the number of turns; the accumulated error of the length of the layer does. Corrected: «اگر خطای پهنای سیم یک‌سویه باشد، خطای طول لایه با تعداد دورها متناسب است؛ اگر خطاها تصادفی و مستقل باشند، انحراف معیار طول لایه فقط با ریشه تعداد دورها متناسب است. پس محل هر لایه باید هنگام سیم‌پیچی اندازه گرفته شود.»

**6 (WRONG)** d:57. Now: «قالب آلومینیمی پیش از رسیدن به جریان کامل از سیم‌پیچ جدا می‌شود». Problem: table 23.4 ($g=11.4$, $\Delta\alpha=11.6$) and the caption of figure 23.6 say that all the grip is gone after cooling, before any current. Corrected: «در این مدل، سیم‌پیچ از قالب آلومینیمی در پایان سرد شدن، حتی پیش از برقراری جریان، جدا می‌شود (@fig-ch23-grip).»

**7 (WRONG)** h:15, heading. Now: «آزمونی که آن را بزرگ می‌کند». Problem: reads as a test that makes the defect larger; the partner heading h:5 «آزمونی که عیب را نمی‌بیند» is a riddle too. Corrected h:5: «مقاومت جریان ثابت، اتصال کوتاه یک دور را نشان نمی‌دهد»; h:15: «جریان متغیر، اتصال کوتاه یک دور را آشکار می‌کند».

**8 (WRONG)** g:47, heading. Now: «چرا سیم کلید مس ندارد». Problem: the matrix of the switch wire is copper–nickel, so it contains copper. Corrected: «چرا زمینه سیم کلید از مس خالص نیست».

**9 (WRONG)** e:3. Now: «گروه بدنه را دو تکه کرد تا سیم‌پیچ زیر فشار بماند.» Problem: in this chapter «گروه» is the team of the book («تصمیم گروه»، «فرض گروه»); the sentence says that our team did it. «بدنه» is a second word for «قالب سیم‌پیچ». Corrected: «آن پژوهشگران قالب را دو تکه کردند تا سیم‌پیچ زیر فشار بماند.» In the same paragraph «روی قالبی از شیشه–اپوکسی» and «انقباض قالب و سیم‌پیچ».

## MISLEADING

**10 (MISLEADING)** The indefinite «سیم‌پیچی» ("a coil") is written like «سیم‌پیچی», the act that is the subject of the chapter. Corrected:
- b:59 «سیم‌پیچی که پیش از شارژ …» → see row 25;
- h:13 «دمای سیم‌پیچی چند صد کیلوگرمی» → «دمای یک سیم‌پیچ چند صد کیلوگرمی»;
- h:25 «با سیم‌پیچی هم‌شکل و سالم» → «با یک سیم‌پیچ هم‌شکل و سالم»;
- h:67 «مقاومت سیم‌پیچی در کارگاه» → «مقاومت یک سیم‌پیچ در کارگاه»;
- m:6 «انتخاب قالب برای سیم‌پیچی ۲۴ لایه» → «انتخاب قالب برای یک سیم‌پیچ ۲۴ لایه»; m:8 «سیم‌پیچی ۲۴ لایه با همان سیم داریم» → «یک سیم‌پیچ ۲۴ لایه با همان سیم داریم»;
- z:223 «سیم‌پیچی با سطح مقطع مربعی» → «سیم‌پیچ دارای سطح مقطع مربعی».

**11 (MISLEADING)** «قالب» is the coil former (settled) and also the closed mould for the resin: e:12 «قالب بسته لازم نیست», h:48 «نشتی قالب», `ch23-resin.tex` «قالب بسته: رزین از پایین وارد می‌شود». «نشتی قالب» is read as a leak of the former. Corrected: e:12 «محفظه بسته لازم نیست»; h:48 «نشتی محفظه رزین»; figure «محفظه بسته: رزین از پایین وارد می‌شود». In e:13 add once: «هوا از محفظه بسته‌ای که سیم‌پیچ کامل در آن است بیرون کشیده و رزین وارد می‌شود».

**12 (MISLEADING)** «کشش سیم‌پیچی» is a force in the glossary and in c:23, but a stress in d:26, table 23.5, h:46, z:8 («۶۰ مگاپاسکال، ۲۸۷ نیوتن») and z:209. d:7 also begins «گروه تنش ۶۰ مگاپاسکال …», read as "a stress group". Corrected d:7: «سیم را زیر **کشش سیم‌پیچی** ([winding tension]{.ltr}) می‌پیچند. کشش یک نیروست، ولی در این فصل آن را با تنشی بیان می‌کنیم که در فلز سیم می‌سازد. فرض گروه ۶۰ مگاپاسکال است؛ نیروی آن ۲۸۷ نیوتن، برابر وزن جسمی ۲۹ کیلوگرمی، است.» d:26: «$\sigma_w$ تنش سیم بر اثر کشش سیم‌پیچی است.»

**13 (MISLEADING)** «فشردگی» is defined as the relative difference of two radii (interference), but d:41 «لایه نخست … کمی فشرده شده است», d:91 «سیم‌پیچ فشرده» and e:49 «فشردن سیم‌پیچ» use the everyday meaning (compression, density). The term is bold without its English name and is not in the glossary. Corrected d:7: «… را **فشردگی** ([interference strain]{.ltr}) سیم‌پیچ و قالب می‌نامیم». d:41: «تنش لایه نخست حتی کمی منفی، یعنی فشاری، شده است». d:91: «حتی سیم‌پیچی که محکم روی قالب نشسته است، میان سیم‌ها فضای خالی دارد.»

**14 (MISLEADING)** j:56, key idea. Now: «حرکت ناگهانی سیم در نزدیکی جریان کار آهنربا را کوئنچ می‌کند». Problem: garden path («جریان کار آهنربا»); the size is missing, and b:65 rightly says «می‌تواند»; the settled word is «لغزش». Corrected: «خطای ثابت محل را تا ظرفیت شیم‌بندی می‌توان اصلاح کرد. لغزش ناگهانی چند ده میکرومتری سیم، وقتی جریان نزدیک جریان کار است، می‌تواند کوئنچ بسازد؛ شارژهای بعدی فقط وقتی به جریان بالاتر می‌رسند که سیم در جای تازه محکم بماند.»

**15 (MISLEADING)** j:52. Now: «خطای محل، ثابت است: میدان را بد شکل می‌کند و جلوی جریان را نمی‌گیرد. لغزش … ابررسانایی را از میان می‌برد.» Problem: two of the five slips in the same lesson did nothing. Corrected: «خطای محل ثابت است: یکنواختی میدان را کم می‌کند، ولی جریان را محدود نمی‌کند. لغزش رویدادی ناگهانی است: در نقشه میدان دیده نمی‌شود، ولی در جریان زیاد می‌تواند ابررسانایی را در همان نقطه از میان ببرد و کوئنچ را آغاز کند.»

**16 (MISLEADING)** z:3, summary. Now: «لغزش ۴۰ میکرومتری … کار انجام می‌دهد» (a slip does no work, the force does) and «اگر چند نقطه سست باشد، آهنربا پس از چند کوئنچ به جریان کار می‌رسد» (condition lost). Corrected: «در لغزش ۴۰ میکرومتری در ۵۰۰ آمپر، نیروی مغناطیسی بر هر متر سیم ۰٫۱۰۲ ژول کار انجام می‌دهد. این مقدار پنج برابر گرمایی است که حاشیه دمایی سیم را تمام می‌کند. اگر فقط چند نقطه سست باشد و سیم در جای تازه محکم بماند، آهنربا پس از چند کوئنچ به جریان کار می‌رسد.»

**17 (MISLEADING, safety)** g:54 and g:55. Title now: «کلید نباید در جریان کامل باز شود». Problem: «باز» is never defined; a reader can take "open" as "switched on", and everywhere else the states are «گرم» and «سرد». «پس آهنربا همیشه مسیر موازی حفاظتی دارد» states a requirement as a fact. «گرم کردن کلید … کار کارکنان آموزش‌دیده و با روش سازنده است» is broken. Corrected title: «گرم شدن ناخواسته کلید در جریان ۵۰۰ آمپر». Text: «پس آهنربا باید همیشه مسیر حفاظتی موازی داشته باشد. … گرم کردن کلید آهنربای شارژشده فقط کار کارکنان آموزش‌دیده است و فقط با روش سازنده انجام می‌شود.»

**18 (MISLEADING, safety)** c:23. Now: «پس ناحیه کار حفاظ و کلید توقف اضطراری می‌خواهد و کسی در امتداد سیم نمی‌ایستد.» Problem: the last clause describes a habit; a rule is meant. Corrected: «پس ناحیه کار باید حفاظ و کلید توقف اضطراری داشته باشد و هیچ‌کس نباید در امتداد سیم کشیده بایستد.» Sentence before: «سیم کشیده، اگر پاره شود، با شدت پس می‌جهد؛ قالب چرخان نیز می‌تواند دست یا لباس را بگیرد.»

**19 (MISLEADING, safety)** h:36. Now: «آزمون‌های ولتاژ بالا فقط با ناحیه ممنوعه، تخلیه پس از آزمون و فرد آموزش‌دیده انجام می‌شوند. سیم‌پیچ و خازن پس از قطع منبع هم می‌توانند خطرناک باشند.» Problem: «تخلیه» is also evacuation of air or people, and the danger is not named. Corrected: «آزمون ولتاژ بالا را فقط افراد آموزش‌دیده و در ناحیه‌ای با ورود ممنوع انجام می‌دهند. سیم‌پیچ و خازن پس از قطع منبع هم ممکن است ولتاژ خطرناک داشته باشند؛ پس بار الکتریکی آن‌ها باید پیش از هر تماسی تخلیه شود.»

**20 (MISLEADING, safety)** f:23. Now: «جای آن آزمایشگاه مجهز و فرد آموزش‌دیده است». Problem: a person is not a place; the hazards are not named as such. Corrected: «این کارها با فلز مذاب، سرب سمی یا اسید خورنده انجام می‌شود و فقط کار افراد آموزش‌دیده در آزمایشگاه مجهز است.» In table 23.7 the lone word «سرب» under «دشواری» → «سرب سمی است».

**21 (MISLEADING)** The state of the closed magnet is never named. «حالت پایدار بسته» (chapters 5, 21, 25) does not occur in this chapter, although g:17 and g:18 describe exactly how it is reached; the reader cannot connect it with «کلید جریان پایا». g:17 «جریان آهنربا ثابت است و کمبود آن از کلید می‌گذرد» is a riddle as well («کمبود» of what?). Corrected steps 5 and 6: «جریان منبع آهسته به صفر می‌رسد. جریان سیم‌پیچ‌ها ثابت می‌ماند و اختلاف آن با جریان منبع از کلید می‌گذرد.» «منبع جدا می‌شود. اکنون آهنربا در **حالت پایدار بسته** است (@sec-ch21): جریان بدون منبع در مدار ابررسانا می‌ماند.» (By the rule of the decisions: no English name here. Bold is optional.) The names agree once this sentence stands: the switch is «کلید جریان پایا», the state «حالت پایدار بسته»; do not write «حالت پایا» (steady state).

**22 (MISLEADING)** f:33 to f:36, f:59, z:23. $B_1$ and $B_2$ are two readings of a loop's field; in the whole book $B_1$ is the RF field. Corrected: «پس از دو قرائت، $B(0)$ در آغاز و $B(t)$ پس از زمان $t$:» and $R=(L/t)\ln[B(0)/B(t)]$ in all places.

**23 (MISLEADING)** f:59, key idea. Now: «… $R=(L/t)\ln(B_1/B_2)$، به شرط آن که جریان و میدان زمینه حلقه مانند آهنربا باشد.» Problem: the formula holds without this condition; only its use for the magnet needs it. Corrected: «مقاومت بسیار کوچک یک اتصال را از آهنگ کاهش جریان در حلقه‌ای بسته و کوچک می‌یابیم. این مقاومت فقط وقتی برای آهنربا معتبر است که جریان و میدان زمینه حلقه مانند آهنربا باشد.»

**24 (MISLEADING)** f:3 against f:51. Now: «ولی اتصال خوب صدها برابر بهتر از این است». Problem: "better" has no quantity, and f:51 calls joints below ۰٫۰۱ نانواهم good, only eight times lower. Corrected: «ولی مقاومت برخی اتصال‌ها کمتر از $10^{-13}$ اهم است. ولتاژ چنین اتصالی در ۵۰۰ آمپر کمتر از ۰٫۰۵ نانوولت است و در نوفه گم می‌شود.»

**25 (MISLEADING)** b:59. Now: «سیم باید زیر جریان بلغزد. سیم‌پیچی که … نصب شده است، هنگام شارژ کاری انجام نمی‌دهد». Problem: "the coil does nothing during charging"; the work is that of the force. Corrected: «سیم باید **هنگام عبور جریان** بلغزد. اگر سیم‌پیچ پیش از شارژ نیم میلی‌متر دور از محل خود نصب شده باشد و دیگر جابه‌جا نشود، کار نیروی مغناطیسی هنگام شارژ صفر است.»

**26 (MISLEADING)** b:57. Now: «گرما پیش از جمع شدن به سیم‌های همسایه و هلیوم می‌رسد». Problem: «جمع شدن به سیم‌های همسایه» is read together. Corrected: «در لغزش آهسته، گرما به سیم‌های همسایه و هلیوم می‌رود و در خود سیم جمع نمی‌شود.»

**27 (MISLEADING)** b:42, header «دمای پایان حاشیه ($\mathrm{K}$)». Problem: a nickname for the glossary's «دمای اشتراک جریان» (chapters 21, 22). Corrected header: «دمای اشتراک جریان ($\mathrm{K}$)»; b:28: «… عبور دهد؛ این دما **دمای اشتراک جریان** بود.» (not bold if chapter 21 has it bold).

**28 (MISLEADING)** «حاشیه گرمایی» (e:39, j:45, z:106) is not defined and looks like «حاشیه دمایی»: joules against kelvins. The chapter already has «گرمای لازم» for it. Corrected: e:39 «گرمای لازم برای یک سانتی‌متر سیم در جریان کامل ۰٫۲۰۵ میلی‌ژول است»; j:45 «تا ۵ برابر گرمای لازم برای تمام شدن حاشیه دمایی، در ۵۰۰ آمپر»; z:106 «در جریان کم نیرو کوچک و گرمای لازم بزرگ است».

**29 (MISLEADING)** «لغزش لازم», «لغزش زیان‌آور», «کوچک‌ترین لغزش زیان‌آور» and «لغزش لازم برای کوئنچ» are one quantity, $\delta_\text{min}$. The last name is also untrue: b:58 and b:61 say that the heated zone must also be long enough and grow. Corrected: «کوچک‌ترین لغزش زیان‌آور» in the header of table 23.2, on the axis of `ch23-slip.tex` and in the header of table 23.10. One sentence at b:36: «زیان‌آور یعنی به اندازه‌ای که حاشیه دمایی را تمام کند.»

**30 (MISLEADING)** «نقشه میدان گرم» (h:51, z:75), «آزمون گرم» (i:51), «آزمون میدان گرم» (z:14). Problem: a field is not warm; "warm" here means room temperature and is never said, while «کلید گرم» in the same chapter is above the critical temperature. Corrected: «نقشه میدان در دمای اتاق», «آزمون دمای اتاق»; self-test i:62: «چرا نقشه میدان در دمای اتاق را با دو جهت جریان می‌گیرند؟»

**31 (MISLEADING)** i:16 and z:158. Now: «جمع آهنگ تغییر نیرو در سه راستای عمود بر هم صفر است». Problem: «آهنگ» is a rate in time; here the change is with position. Corrected i:16: «اگر تغییر هر مؤلفه نیرو را به ازای یک میلی‌متر جابه‌جایی در راستای همان مؤلفه حساب کنیم، جمع این سه تغییر، با علامت، صفر است. پس برای دو مجموعه سیم‌پیچ با جریان ثابت، اگر نیرو در دو راستا بازگرداننده باشد، در راستای سوم حتماً مجموعه را دورتر می‌برد.» Heading z:158: «۲. جمع مشتق‌های مکانی سه مؤلفه نیرو صفر است».

**32 (MISLEADING)** h:3, i:43, i:66. Now: «هادی مقاومت سیم‌پیچ اصلی ۳ را در دمای اتاق ۶۲٫۹ اهم اندازه گرفته است.» Problem: main:33 says «گروه این آهنربا را نمی‌سازد»; a measurement on it cannot exist. Lesson j does it well («در تمرین گروه»). Corrected h:3: «در تمرین گروه، هادی گزارش می‌دهد که مقاومت سیم‌پیچ اصلی ۳ در دمای اتاق ۶۲٫۹ اهم است. حساب نیز همین عدد را می‌دهد.»

**33 (MISLEADING)** g:28. Now: «برای ولتاژ ۱۰ ولت و کلید ۲۰ اهمی، که ثبت اختراعی آن را مقدار معمول طرح خود می‌نامد». Problem: «آن» can be the voltage or the resistance. Corrected: «ولتاژ را ۱۰ ولت می‌گیریم. مقاومت کلید را ۲۰ اهم می‌گیریم؛ ثبت اختراعی این مقاومت را مقدار معمول طرح خود می‌نامد [@us5394130switch]:»

**34 (MISLEADING)** e:29, «بخش بزرگ مقاومت رزین مصرف شده است»; z:199 «مقاومت رزین». Problem: in a chapter on ohms «مقاومت» alone is electrical resistance; "consumed resistance" has no meaning. Corrected e:29: «پس پیش از آنکه جریانی برقرار شود، تنش رزین به بخش بزرگی از مقاومت کششی آن در ۷۷ کلوین رسیده است.» z:199: «مدول، انقباض و مقاومت کششی رزین».

## UNCLEAR

**35 (UNCLEAR)** h:40, z:102 and the glossary row. Now: «مرحله‌ای را که کار تا پذیرفته شدن نتیجه آزمون جلوتر نمی‌رود، نقطه توقف می‌نامند.» Problem: the relative clause has no link to «مرحله‌ای». Corrected everywhere: «مرحله‌ای که تا پذیرفته شدن نتیجه آزمون نباید از آن جلوتر رفت». h:40: «**نقطه توقف** ([hold point]{.ltr}) مرحله‌ای است که تا پذیرفته شدن نتیجه آزمون نباید از آن جلوتر رفت.»

**36 (UNCLEAR)** h:13. Now: «جا افتادن یک لایه». Problem: "falling into place" or "being left out". Corrected: «کم بودن یک لایه». The sentence before, «هیچ کارگاهی دمای … را با این دقت نمی‌داند», is a claim about all workshops → «دانستن دمای یک سیم‌پیچ چند صد کیلوگرمی با این دقت در کارگاه بسیار دشوار است.»

**37 (UNCLEAR)** e:11, table. Now: «همه نگه‌داری با کشش است». Problem: «نگه‌داری» is the settled word for maintenance. Corrected: «فقط کشش سیم‌پیچی سیم را نگه می‌دارد».

**38 (UNCLEAR)** c:19, c:48, e:7, e:61, z:201: «مرور ۲۰۱۷» is never introduced, and a:47 has just named another «مرور». Corrected at c:19: «مروری از سال ۲۰۱۷ درباره سیم آهنرباهای تجاری MRI، که در این فصل آن را «مرور ۲۰۱۷» می‌نامیم، دو حد می‌دهد: …».

**39 (UNCLEAR)** The loose wire has six names: «محکم نگه داشته نشده» (main:6), «تکه لغزنده» (b:58), «تکه‌های آزاد سیم» (c:27, i:66), «تکیه‌گاه ضعیف» (j:7), «نقطه سست» (j:11), «سیم‌پیچ سراسر سست» (z:3). «آزاد» is also the released former in z:156. Corrected: at main:6 add «این جاها را **نقطه سست** می‌نامیم»; then «نقطه سست» in c:27, i:66, j:7.

**40 (UNCLEAR)** «حرکت», «جابه‌جایی», «لغزش». The use is nearly clean; settle it: «جابه‌جایی» = a fixed error or the slow deformation of the structure, «لغزش» = the sudden slip of a wire. i:33 «این حرکت با حرکت سیم فرق دارد» → «این جابه‌جایی با لغزش سیم فرق دارد». b:57 «در حرکت آهسته» → row 26. e:43, z:90 «حرکت» in general may stay.

**41 (UNCLEAR)** i:18. Now: «اتصال دو قالب باید در راستای محور بسیار سخت‌تر از ۱۳ کیلونیوتن بر میلی‌متر باشد.» Problem: «اتصال» is the superconducting joint and «اتصال کوتاه» in this chapter. Corrected: «سازه‌ای که دو قالب را به هم می‌بندد باید در راستای محور سختی بسیار بیشتر از ۱۳ کیلونیوتن بر میلی‌متر داشته باشد. این سازه نیروی بسیار بزرگ‌تری را هم تحمل می‌کند: …».

**42 (UNCLEAR)** «عایق تا بدنه» (h:32, h:47) and «روی بدنه محکم می‌کنند» (c:50): «بدنه» is a second word for the former, not introduced. Corrected: «عایق میان سیم و قالب»; c:50 «روی قالب محکم می‌کنند» (or name the other support).

**43 (UNCLEAR)** b:1, i:20 «زیر بار». Problem: trap word; «بار» is also load line, charge and "time". Corrected b:1: «لغزش سیم زیر نیروی مغناطیسی و گرمای آن»; i:20: «سازه زیر نیروی مغناطیسی کوتاه می‌شود».

**44 (UNCLEAR)** d:20, d:81. Now: «تفاوت انقباض نسبی قالب و سیم‌پیچ». Problem: the sign decides table 23.4 and self-test 3, but which minus which is not said. Corrected d:20: «$\Delta\alpha$ انقباض نسبی قالب منهای انقباض نسبی سیم‌پیچ، از دمای اتاق تا ۴٫۲ کلوین، است؛ مقدار مثبت یعنی قالب بیشتر منقبض می‌شود.» d:81: «… از جمع دو مقدار بیشتر باشد: انقباض اضافی قالب نسبت به سیم‌پیچ، و کرنش ناشی از جریان.»

**45 (UNCLEAR)** d:11 «از زیر آن کنار می‌رود»; d:61 «کشش سیم‌پیچی با تنش جریان در یک سیم جمع می‌شود»; d:77 «باید کمانش نکند». Corrected: «اگر قالب بیشتر از سیم‌پیچ منقبض شود، فشار میان آن دو کم می‌شود.» / «در هر سیم، تنش کشش سیم‌پیچی و تنش ناشی از نیروی مغناطیسی با هم جمع می‌شوند.» / «قالب نیز نباید زیر فشار بیرونی ۴٫۸ مگاپاسکال کمانش کند.»

**46 (UNCLEAR)** a:26, a:41, a:43. «دو نوع خطا» is read as the two reports → «جابه‌جایی محوری و افزایش شعاع به اصلاح متفاوتی نیاز دارند. بخش بزرگ اثر جابه‌جایی محوری از مرتبه ۱ است.» Caption a:41 «یک دور، نزدیک‌ترین دور لایه نخست به صفحه میانی است» → «در دو سطر آخر، دور انتخاب‌شده نزدیک‌ترین دور لایه نخست به صفحه میانی است.» a:43 «دلیلش یکنواختی میدان نیست» → «خطر آن به یکنواختی میدان مربوط نیست».

**47 (UNCLEAR)** a:7. Now: «مرتبه ۲ با مجذور فاصله و مرتبه‌های بالاتر با نماهای بزرگ‌تر.» No verb. Corrected: «مرتبه ۲ با توان دوم فاصله از مرکز و مرتبه‌های بالاتر با توان‌های بالاتر آن متناسب‌اند.»

**48 (UNCLEAR)** b:51, caption. Now: «بالاتر از آن از لغزش لازم بیشتر است». Problem: three «از», no subject; «بی‌خطر» in the caption and in heading b:38 is a verdict that depends on $\eta$. Corrected caption: «اگر نیمی از کار سیم را گرم کند، لغزش ۴۰ میکرومتری در جریان‌های کمتر از حدود ۴۰۰ آمپر حاشیه دمایی را تمام نمی‌کند، ولی در جریان‌های بیشتر آن را تمام می‌کند.» Heading: «همان لغزش در جریان کم حاشیه دمایی را تمام نمی‌کند».

**49 (UNCLEAR)** c:27, c:29. «لایه‌های فرد و زوج شیب مخالف دارند» (slope of what?) → «سیم در لایه‌های فرد و زوج در دو جهت مخالف پیش می‌رود، پس …». «راه دیگر، ساختن دیسک‌های تخت …» → «راه دیگر ساخت سیم‌پیچ این است که سیم را به شکل دیسک‌های تخت بپیچند و دیسک‌ها را کنار هم بچینند».

**50 (UNCLEAR)** c:19. Now: «اگر لبه سیم‌پیچ در این حد قرار گیرد، انحراف ۵۵۸ ppm می‌شود.» Which edge, moved where? Corrected: «اگر سیم‌پیچ ۱٫۵ میلی‌متر بلندتر از نقشه شود، انحراف به ۵۵۸ ppm می‌رسد.» (The writer checks that this is the computed case.) c:48, last sentence: singular verb and hidden consequence → «پس تقسیم سیم اصلی ۳ به شش قطعه با این شیوه سازگار نیست؛ عدد ۳۱ نتیجه فرض ماست، نه روش معمول صنعت.»

**51 (UNCLEAR)** Terms used before they are taught: e:19 «کوئنچ پیش از موعد» and e:50 «کوئنچ آموزشی», both explained only in lesson j. Corrected e:19: «سیم‌پیچ ۲ متری در آزمون پیش از رسیدن به جریان طراحی کوئنچ نکرد» (the writer checks against the source); e:50: «دو نمونه با پارافین بدون هیچ کوئنچ قبلی به جریان بحرانی رسیدند، ولی نمونه‌های رزینی نرسیدند». j:9: «پس از یک تا شش کوئنچ پیش از موعد، یعنی در جریانی کمتر از جریان کار، …».

**52 (UNCLEAR)** Table 23.9, column of limits. h:48 «کمتر از زمان کار رزین» has no subject → «زمان پر شدن کمتر از زمانی که رزین روان می‌ماند»; h:50 «20 اهم» → «دست‌کم 20 اهم»; h:46 «کشش 60 مگاپاسکال» is a set value, not a limit → «کشش 60 مگاپاسکال با رواداری معین» (the writer gives the number).

**53 (UNCLEAR)** f:5 heading «رشته به رشته» (idiom, and the usual method puts solder between the filaments) → «مسیر جریان در اتصال ابررسانا». f:9 «سیم وارد قلع مذاب در ۳۵۰ تا ۴۰۰ درجه می‌شود» → «انتهای سیم را در قلع مذاب با دمای ۳۵۰ تا ۴۰۰ درجه سلسیوس فرو می‌برند». f:23 «توان حمل جریان آن‌ها» («توان» is watts) → «جریان بحرانی آن‌ها». Table 23.7: header «گزارش‌ها» → «مقاومت گزارش‌شده یا جایگاه»; «رشته، سرب–بیسموت، رشته» → «لحیم سرب–بیسموت رشته‌های دو سیم را به هم وصل می‌کند».

**54 (UNCLEAR)** z:47 «با قالبی به سختی $s=2$» ("hardly") → «با قالبی که نسبت سختی آن $s=2$ است». z:129 «اثر پیچیدن هر لایه بر آنچه زیر آن است را می‌نویسیم» → «اثر پیچیدن هر لایه را بر لایه‌ها و قالب زیر آن می‌نویسیم». z:144 «قالب کرنش همه لایه‌ها را می‌گیرد» → «پیچیدن هر لایه قالب را کمی بیشتر می‌فشارد؛ جمع این کرنش‌ها از $k=1$ تا $N$ …». z:156 «را به $N/(N+s_b)$ برابر می‌رساند» → «را در $N/(N+s_b)$ ضرب می‌کند». z:120 «سیم‌پیچ دوم القاوری … برابر دارد» → «القاوری سیم‌پیچ دوم $(100/120)^2=0.69$ برابر القاوری سیم‌پیچ نخست است».

## WISH

**55 (WISH)** j:66. «دو بار مگاژول‌ها انرژی» stumbles → «آهنربا به میدان رسید، ولی پیش از آن، در هر یک از دو کوئنچ، چند مگاژول انرژی در چند ثانیه به گرما تبدیل شد.»

**56 (WISH)** j:3. Zohreh's «دوباره سردش کنید و دوباره شارژ کنید» sounds like a rule for every quench, against answer 3 of the same lesson. → «نه لزوماً. نخست ولتاژهای ثبت‌شده را ببینیم. اگر عیبی دیده نشد، دوباره سردش می‌کنیم و دوباره شارژ می‌کنیم.»

**57 (WISH)** Picture words: main:19 «هزینه خطای محل … بر حسب ppm» → «اثر خطای محل … بر میدان را بر حسب ppm»; c:33, h:3 insulation «زخمی» → «آسیب‌دیده» (Zohreh's speech may keep it); c:64 «پر از جریان», i:33 and i:56 «پرجریان» → «در جریان کار»; g:51 «این انتخاب بهایی دارد» → «این انتخاب عیبی هم دارد»; j:33 «یکی را می‌نشاند» → «یکی را به جای محکم‌تری می‌برد»; j:47 «درمان» → «راه اصلاح».

**58 (WISH)** Title and main:27. «اتصالات» reads as pipe fittings; the chapter writes «اتصال‌ها» everywhere. Title: «ساخت آهنربا: سیم‌پیچی، قالب، اتصال ابررسانا و کلید جریان پایا» (coordinator: `chapters.yml`). Caption 23.1 «طرح کاغذی … به نخستین شارژ می‌رسد» → «مسیر فصل از طرح کاغذی تا نخستین شارژ؛ پرسش فصل در آخرین خانه پاسخ داده می‌شود.»

## The words you asked about

| Word | Result |
|---|---|
| سیم‌پیچ / سیم‌پیچی | «سیم‌پیچ» = the coil, «سیم‌پیچی» = the act: consistent, except for the indefinite form (row 10). «پیچش» and «کلاف» are not used: good |
| لایه، دور | consistent in all lessons and figures |
| لغزش، حرکت، جابه‌جایی | rows 14, 26, 40 |
| اتصال | joint and «اتصال کوتاه» are clear from the context; the mechanical use must go (row 41) |
| کلید جریان پایا / حالت پایدار بسته | no conflict, but the state is never named (row 21) |
| رزین، آغشتن، چسب | consistent; «چسب» only in Hadi's sentence (d:91), good. «آغشته‌سازی» is not used. «ریختن رزین» (g:72) → «وارد کردن رزین»; «اپوکسی» alone (g:51) → «رزین اپوکسی» |
| قالب | former and resin mould (row 11); «بدنه» as a second name (rows 9, 42) |
| سیم‌پیچ انتهایی | chapter 22 writes «سیم‌پیچ‌های دو سر»: one of the two for both chapters. I prefer «سیم‌پیچ انتهایی» |

## Glossary

The rows of chapter 23 are used as written. Changes:

| Row | Problem | Suggested |
|---|---|---|
| hold point | broken relative clause (row 35) | «مرحله‌ای از ساخت که تا پذیرفته شدن نتیجه آزمون نباید از آن جلوتر رفت.» |
| winding tension | force only; the chapter gives it as a stress | «نیروی کششی سیم هنگام پیچیدن روی قالب؛ اغلب با تنشی بیان می‌شود که در فلز سیم می‌سازد.» |
| persistent-current switch | does not say that it superconducts when cold, or what it is for | «سیم ابررسانایی با گرم‌کن که دو انتهای مدار سیم‌پیچ‌ها را به هم وصل می‌کند: گرم، مقاومت دارد و شارژ ممکن می‌شود؛ سرد، ابررساناست و مدار را می‌بندد.» |
| voltage tap | «به بیرون می‌رساند»: outside what? | «سیم نازکی که به یک نقطه مدار آهنربا وصل است تا ولتاژ آن نقطه بیرون از کرایوستات اندازه گرفته شود.» |
| wet winding | the chapter also names wax | «پیچیدن سیمی که هنگام پیچیدن به رزین پخته‌نشده یا موم آغشته می‌شود.» |
| magnet training | correct; add the cause | «افزایش جریان کوئنچ آهنربا در شارژهای پیاپی، چون نقطه‌های سست سیم پس از لغزش در جای محکم‌تری می‌مانند.» |
| new: interference strain | «فشردگی» is bold in d:7 but has no row (row 13) | «فشردگی»: «اختلاف نسبی شعاع قالب و سیم‌پیچ، اگر هر کدام آزاد بود؛ ذخیره‌ای که سیم‌پیچ را روی قالب نگه می‌دارد.» |
| shimming | «ناهمگنی» against the settled «یکنواختی»; no `first_chapter`; bold in a:22 | «کم کردن انحراف میدان با تکه‌های آهن (غیرفعال) یا سیم‌پیچ‌های اصلاحی (فعال).»; give a `first_chapter`, and bold only there |

## Print faults (all pages 7 to 47 viewed)

- Figure 23.10: row 2. No overlapping table cells, no Latin digit in prose, no sign on the wrong side.
- Table captions without a full stop: 23.6, 23.10, 23.11, 23.12, 23.13, 23.14 (`tbl-ch23-methods`, `-sites`, `-answer`, `-sheet`, `-relations`, `-data`).
- Figure 23.13 stands inside the list «چه وقت آموزش کمک نمی‌کند؟» (page 35), and figure 23.2 one page after the text that explains it. Figure 23.6 cuts the sentence «در طرح ما با همان / کشش» (pages 17, 18).
- Figure 23.4: the arrow of «گذر لایه» ends in the gap between the two red turns, below its own label; let it start at the label. The figure has 9 turns and the text 95: say in the caption «برای نمونه با ۹ دور».
- Figure 23.9: the caption names two of the three curves and says that "resistances separate". Suggested: «هر چه مقاومت بیشتر باشد، جریان حلقه زودتر کم می‌شود: با $10^{-11}$ اهم پس از ۴ ساعت حدود یک‌چهارم جریان می‌ماند، و با $10^{-13}$ اهم پس از ۱۰ ساعت هنوز حدود ۹۶ درصد.»
- Table 23.5, header «باقی‌مانده، اصلی ۱» breaks before «۱»: widen the column. z:75 has «۳۰۵۰٫۶» beside `$-2949.4$`: put both in `$…$`.
- Latin citations that break over two lines still print with the bracket at the wrong end (pages 9, 13, 14, 17, 20, 27, 29, 34): tool chain, for the coordinator.

## New recurring faults for all writers

1. **The indefinite of a noun can be another term:** «سیم‌پیچی» (a coil / the act). Write «یک سیم‌پیچ …».
2. **«قالب» is only the coil former;** the closed vessel for resin is «محفظه».
3. **A loss "of 0.05 per cent" of a strain is an absolute strain:** write $5\times10^{-4}$, never «۰٫۰۵ درصد از فشردگی».
4. **A guess question asks for the smallest or the largest value;** otherwise several answers are right.
5. **A safety rule has «باید» or «نباید».** «کسی … نمی‌ایستد» and «همیشه … دارد» describe, they do not warn.
6. **«گرم» needs its temperature:** room temperature and "above the critical temperature" are both «گرم» in a magnet chapter.
7. **«آهنگ» is a rate in time;** for a change with position write «به ازای هر میلی‌متر جابه‌جایی» or «مشتق مکانی».
8. **«گروه» is the team of the book;** other teams are «پژوهشگران …».
9. **«مقاومت» of a material is «مقاومت کششی»** each time in a chapter that also has ohms.

## Nicknames used as names (for `outline/picture-words.yml`)

| Nickname | Term |
|---|---|
| نقشه میدان گرم؛ آزمون میدان گرم | نقشه میدان در دمای اتاق |
| دمای پایان حاشیه | دمای اشتراک جریان |
| حاشیه گرمایی | گرمای لازم برای تمام شدن حاشیه دمایی |
| پرجریان؛ پر از جریان | در جریان کار (ok: سیم پرجریان، chapter 21) |
| هزینه خطا | اثر خطا بر میدان |
| آزمون عیب را نمی‌بیند | آزمون عیب را نشان نمی‌دهد |
| عایق زخمی | عایق آسیب‌دیده |
| کوئنچ نقطه را می‌نشاند | سیم پس از لغزش در جای محکم‌تری می‌ماند |

## What I did not check

Sources, patents and citations. Numbers, except those a row needed: rows 1, 3, 4, 6, 24 and the caption of figure 23.9 were recalculated or read from `companion/ch23`; for row 3 only the four printed orders on the axis. Whether the proposed texts of rows 3, 50, 51 and 52 match the program or the source: marked in the rows. The HTML version.
