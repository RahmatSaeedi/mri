# Chapter 62, language review

Counts: WRONG 10, MISLEADING 22, UNCLEAR 17, WISH 2 (51 rows). Read: every sentence, the words of the 10 `.tex` files, print p08 to p44.
Place = letter of the file in `chapters/62/` and line (`f:62` = `_62-f-time.qmd`, line 62; `m` = main file). Corrected texts already use the table of terms below.

## The seven questions in short

1. Words: «خطر», «ریسک», «آسیب», «موقعیت خطرناک» are clean and used with one meaning. Not clean: «مستقل/نامربوط», «بخش/سهم/کسر مشترک», «شرط» for "condition", «بی‌پاسخ» (definition), «رد شدن», the names of the loop. Table below.
2. The powers of ten are right. The target sentence and "better than the target" can be read in two ways (M1, M8, M10).
3. The answer in `z` uses the words of the question; the answer in `j` does not and has no number (M2).
4. Not always (M7).
5. The title is good: four terms, in the order of the chapter, no Latin. Keep it. But «تحلیل خطر» never occurs in the chapter, and «مدیریت ریسک» is never introduced in bold (U1). Chapters 63 and 64 (old text) still quote the old title with «حالت ایمن».
6. Guarantee tone: W7, W8, M13, M14. Legal tone: only a:13 and f:60; both acceptable after W2.
7. Print: no colon on the wrong side; the equations have no Persian words. Faults in three figures (W4, M4, M5) and a few in tables, see "Print".

## WRONG

**W1** f:62, h:32. Now: «طرح هادی از این شرط رد نمی‌شود»؛ «مرزی یافت که نتیجه از آن رد شود». Problem: «رد شدن» is "to pass", "to be rejected" and "to exceed". The first sentence is naturally read "is not rejected", the opposite of what is meant. Elsewhere in the chapter «رد کردن» is "to reject" (d:3, d:25). Corrected f:62: «منبع مشترک هم یک خرابی است که دو حفاظت را با هم از کار می‌اندازد. پس طرح نخست هادی این خواسته را برآورده نمی‌کند.» h:32: «وگرنه همیشه می‌توان معیاری نوشت که نتیجه آن را برآورده کند.»

**W2** f:58, f:60, f:62, z:141, glossary. Now: «شرط تک‌خرابی». Problem: «شرط» is a requirement or a premise, not a state; "single fault condition" is a state, and the definition itself says «وضعی که». «دستگاه را در شرط تک‌خرابی می‌سنجد» has no meaning, and two lines later «این شرط» is the requirement. Corrected: term **«وضعیت تک‌خرابی»**. Heading: «وضعیت تک‌خرابی». f:60: «استاندارد … دستگاه را در **وضعیت تک‌خرابی** ([single fault condition]{.ltr}) هم می‌سنجد: وضعی که در آن یکی از وسیله‌های کاهش ریسک معیوب است یا یک وضع غیرعادی وجود دارد.» f:62: «این خواسته ساده به نظر می‌رسد، …».

**W3** c:42, c:44, glossary "minimal cut set". Now: «کوچک‌ترین مجموعه‌ای از رویدادهاست که … کافی باشد». Problem: false. "Minimal" is not "smallest": d:47 has two minimal cut sets, one with 2 members and one with 3. Corrected: «**مجموعه برش کمینه** ([minimal cut set]{.ltr}) مجموعه‌ای از رویدادهاست که برای رویداد بالا کافی است و هیچ عضو اضافی ندارد: اگر یکی از عضوها رخ ندهد، بقیه کافی نیستند. یک درخت می‌تواند چند مجموعه برش کمینه با اندازه‌های متفاوت داشته باشد. («برش» اینجا با برش تصویر ارتباطی ندارد.)» Heading: «ترکیب‌های کافی، بدون عضو اضافی».

**W4** Figure `tree2` and its caption (d:45). Now: labels «خرابی خود توان»، «خرابی خود زمان»; caption «عددها سهم زمان بی‌پاسخ بودن‌اند». Problem: "failure of power itself", "failure of time itself". The caption is false for one number: 0.004 under the pulse is a probability per day, while 0.004 under the supply is a share of time. Two equal numbers with two meanings stand side by side. Corrected labels: «خرابی خاص\\کانال توان»، «خرابی خاص\\کانال زمان»، «قطع منبع\\مشترک». Caption: «همان درخت، با منبع تغذیه: یک رویداد زیر هر دو شاخه است. عدد پالس گیرکرده احتمال در یک روز است؛ سه عدد دیگر سهم زمان بی‌پاسخ بودن از کل زمان‌اند.»

**W5** b:14, glossary rows 293 and 294. Now: «روش **حالت‌خرابی و آثار آن**». Problem: the word "analysis" is missing, so the method is called "failure-mode and its effects"; «حالت‌خرابی» with a half-space differs from «حالت خرابی» two lines below. Corrected: «روش **تحلیل حالت‌های خرابی و آثار آن‌ها** ([failure mode and effects analysis]{.ltr}، [FMEA]{.ltr}) از قطعه آغاز می‌کند.» The table has one name everywhere: «جدول حالت‌های خرابی» (now also «جدول خرابی» in m:39, c:50, j:62, z:64).

**W6** g:52. Now: «دور زدن موقت برای تعمیر باید دیده شود، ثبت شود و با بستن کابینت نتواند بماند». Problem: read as permission to bypass if one writes it down. Chapter 38 (h, warning box) says: «خط توقف را هیچ‌گاه نباید دور زد … حتی برای چند دقیقه». «با بستن … نتواند بماند» is no Persian sentence. Corrected: «هیچ‌کس نباید حلقه را دور بزند (@sec-ch38-h-stop). اگر سازنده برای سرویس حالتی بدون یکی از حفاظت‌ها پیش‌بینی کرده است، فقط فرد مسئول و آموزش‌دیده باید آن را به کار ببرد؛ این حالت باید از بیرون دیده و در دفتر ثبت شود، و با بسته شدن در کابینت خودبه‌خود پایان یابد.»

**W7** i:13. Now: «اولی حتی وقتی همه چیز خراب است اثر دارد.» Problem: a guarantee, and i:33 disproves it: the current limiter of the supply is a part that «باید آزموده شود». Corrected: «اولی معمولاً به سالم بودن حفاظت‌ها وابسته نیست: تقویت‌کننده‌ای که بیش از ۲ وات نمی‌دهد، با هر دو کانال بی‌پاسخ هم بیش از ۲ وات نمی‌دهد.»

**W8** m:9 against b:22, b:32. Now: «اگر چراغ کانالی روشن نشود، آن کانال **بی‌پاسخ** است». Problem: the word that carries the opening question is defined by the lamp. A channel with a shorted output lights its lamp and does not stop the pulse: by m:9 it is healthy, by table b and by the question it is not. Corrected: «کانالی را که هنگام نیاز توقف نمی‌سازد **بی‌پاسخ** می‌نامیم. در آزمون صبحگاهی نشانه آن خاموش ماندن چراغ است؛ در @sec-ch62-b-parts می‌بینیم که این نشانه همه خرابی‌ها را آشکار نمی‌کند. کانال بی‌پاسخ پیش از کار تعمیر می‌شود.»

**W9** z:48 (exercise 7). Now: «حلقه اجازه پس از هر توقف درست کار می‌کند، ولی یک روز پس از توقف کانال توان، بهره وصل می‌ماند.» Problem: read "one day after the stop of the power channel". Corrected: «تا دیروز هر درخواست توقف بهره را قطع می‌کرد. امروز کانال توان درخواست توقف می‌دهد، ولی بهره وصل می‌ماند.»

**W10** f:7. Now: «در حالت پایه». Problem: «حالت پایه» is the ground state (Ch 9; trap in the brief). The settled name of Ch 37 and 38 is «حالت کاری عادی». Corrected: «راهنمای بریتانیا برای هر ۱۰ ثانیه حدی می‌گذارد که در حالت کاری عادی برابر ۴۰ ژول بر کیلوگرم است».

## MISLEADING

**M1** m:28, m:30, j:3, z:3. Now: «تا هر دو کانال در کمتر از یک صبح از هر ۱۰٬۰۰۰ صبح با هم بی‌پاسخ باشند». Problem: can be read as a count in a particular block of 10,000 mornings, and the quantity that all later tables print (a probability per morning) has no name. Corrected question: «**چرا حاصل‌ضرب دو احتمال گمراه کرد، و چه چیزی باید در طرح عوض شود تا هر دو کانال، به طور میانگین، در کمتر از یک صبح از هر ۱۰٬۰۰۰ صبح با هم بی‌پاسخ باشند؟**» m:30: «یعنی احتمال آن در هر صبح باید کمتر از ۰٫۰۰۰۱ باشد. این حد را **هدف** می‌نامیم. گروه آن را برای همین دستگاه برگزیده است؛ حد هیچ استانداردی نیست و …».

**M2** j:69. Now: «هر دو ساکت می‌شدند»، «باید بخش مشترک جدا شود، سکوت به معنای توقف باشد، و خرابی خود را نشان دهد». Problem: the question asks about «بی‌پاسخ» and one in 10,000; the answer says «ساکت» and gives no number. «خرابی خود را نشان دهد»: who shows whose failure? Corrected: «حاصل‌ضرب گمراه کرد، چون فقط برای خرابی‌های مستقل درست است و دو کانال یک منبع تغذیه مشترک داشتند. وقتی منبع قطع می‌شد، هر دو کانال بی‌پاسخ می‌شدند و نبود درخواست توقف، نشانه سلامت شمرده می‌شد. در طرح تازه هر کانال منبع، حلقه و راه قطع جدا دارد، نبود جریان حلقه بهره را قطع می‌کند، و مقایسه‌ها بیشتر خرابی‌ها را بلافاصله آشکار می‌کنند. اگر یک‌دهم خرابی‌ها مشترک باشد و ۹۰ درصد آن‌ها بلافاصله آشکار شود، که هر دو فرض‌اند، هر دو کانال به طور میانگین در یک صبح از ۳۳٬۰۰۰ صبح با هم بی‌پاسخ‌اند.»

**M3** «نامربوط», 16 times (a, c, d, e, k, n, z). Problem: "irrelevant": «دو کانال نامربوط», «شاخه نامربوط», «دلیل نامربوط» are read as channels that do not belong there. The term «مستقل» is defined in c:18 and in Ch 6, and the answer uses it. Corrected everywhere: «مستقل» («دو کانال با خرابی‌های مستقل»، «بخش مستقل»، figure `share`: «مستقل»). a:26: «این حاصل‌ضرب به مستقل بودن دو رویداد نیاز ندارد. حاصل‌ضرب هادی به آن نیاز داشت؛ به این تفاوت برمی‌گردیم.» For things that are only separate: «جدا» (i:57 «تنها حفاظت مستقل، به آدمی …» → «تنها حفاظت دیگر، هشداردهنده دیواری، به آدمی …»).

**M4** «بخش مشترک» (14), «سهم مشترک» (11), «کسر مشترک» (1, the only defined term). Problem: «بخش مشترک» is the supply (g:43, j:69, k:22 "the voter"), the fraction β (d:72) and the term βq (d:76, z:77); and «بخش» is also a unit of the machine and, in print, a section («بخش ۶۲٫۳»). The defined word is never used again. Corrected: β = **«سهم مشترک»**, defined in d:60: «سهم این خرابی‌ها از همه خرابی‌های یک کانال را **سهم مشترک** ([beta factor]{.ltr}) می‌نامیم»; the thing = «منبع مشترک», «قطعه مشترک», in general «علت مشترک»; the term = «جمله مشترک» / «جمله مستقل». d:72: «دو کانالی که فقط **یک‌دهم** خرابی‌هایشان مشترک است». Heading d:1: «علت مشترک: چرا دو کانال با هم بی‌پاسخ می‌شوند». Key idea d:86, last words: «… جای برداشتن علت مشترک را نمی‌گیرد.» k:28: «ولی سهم مشترک را کم نمی‌کند».

**M5** Figure `times` (f:32). Now: the cross at 0.26 s has the label «حد ۱۰ ثانیه»; circles «زمان رسیدن … به وضعی که از پیش تعیین شده است», but two of them say «هنوز ولتاژ دارد»، «هنوز ۲۰ میلی‌تسلا». Problem: on a time axis the cross is read as "10 seconds". The capacitor bank and the magnet have not arrived anywhere. Corrected label: «۴۰ ژول بر کیلوگرم»; the second cross has no label and lies under the circle: move it. Caption: «دایره: لحظه‌ای که هر بخش به وضع نوشته‌شده کنار آن می‌رسد. ضربدر: لحظه‌ای که انرژی جذب‌شده در پالس گیرکرده به ۴۰ ژول بر کیلوگرم می‌رسد. هیچ‌کدام از این زمان‌ها مهلت مجاز نیست. طرح ۳ تسلا روی کاغذ؛ محور لگاریتمی است.»

**M6** Figure `share` (d:74). Now: long bar = 100, short bar = 10,000, title «هر دو بی‌پاسخ: یک صبح از هر …». Problem: the bar grows while the number beside it falls; a first look takes 10,000 as the worst. Add to the caption: «میله بلندتر یعنی هر دو کانال در صبح‌های بیشتری با هم بی‌پاسخ‌اند.»

**M7** Assumed numbers not marked in their own sentence or table: h:3 («احتمال سوختگی شدید: $2.5\times10^{-5}$» stands alone until h:7); h:20 (caption); h:13 («تقریباً معلوم» in a table where everything is assumed); j:42 to j:50; j:46; z:12. Corrected: h:3 «هادی برای طرح ۳ تسلا، با ورودی‌هایی که فرض کرده است، می‌نویسد: …»; h:9 header «بازه فرضی» for «ممکن است», row 3 «ثابت گرفته شده»; h:16 «: ورودی‌های برآورد؛ همه فرض آموزشی‌اند.»; h:20 «همان برآورد، با ورودی‌های فرضی، …»; j:50 «: احتمال بی‌پاسخ بودن هر دو کانال در هر صبح. سهم مشترک یک‌دهم و درصد خرابی‌های آشکار، فرض‌اند.»; z:12 «با فرض $\beta=0.1$: یک صبح از ۹۲۵».

**M8** d:56, i:33, j:13, j:28, j:40. Now: «ده برابر بهتر»، «۲۶ برابر بیشتر»، «دوازده برابر بهتر از هدف»، «سه برابر بدتر از هدف». Problem: not defined operations; the target is an upper limit, so "better than" is read in two directions; "26 times more" is 27 times. Corrected: d:56 «اگر احتمال خرابی خاص هر کانال را به یک‌دهم برسانیم»؛ i:33 «به جای ۰٫۲۶ ثانیه، ۶٫۹ ثانیه: زمان ۲۶ برابر می‌شود»؛ j:13 «حدود یک‌دوازدهم هدف!»؛ j:28 «یک بیست‌وششم مقدار امروز، ولی هنوز سه برابر هدف»؛ j:40 «کمتر از یک‌سوم هدف».

**M9** j:54, j:60, j:81. Now: «۵۰۰ صبح بی‌عیب فقط می‌گوید احتمال کمتر از ۰٫۶ درصد است.» Problem: (a) the confidence of 95 per cent is missing, though the answers in z:72 have it; as printed it is a certain statement. (b) «صبح بی‌عیب» is read "no fault at all"; meant is a morning on which the two were not both dead. (c) «اگر این عدد ۵ درصد باشد»: why 5? Corrected: «… $p\approx3/n$. مقدارهای بزرگ‌تر $p$ را کنار می‌گذاریم، چون با آن‌ها چنین دفتری کمتر از ۵ درصد احتمال داشت.»؛ «۵۰۰ صبح بدون خرابی مشترک فقط می‌گوید، با اطمینان ۹۵ درصد، که احتمال آن در هر صبح کمتر از ۰٫۶ درصد است. برای هدف $10^{-4}$، یعنی یک در ۱۰٬۰۰۰، به ۳۰٬۰۰۰ چنین صبحی نیاز است: ۸۲ سال.»

**M10** j:42 to j:48. Now: column «هدف» with «نه»، «نه، نزدیک»، «بله، در مدل»; values 0.000008, 0.000030. Problem: "Target: no". Zeros must be counted. Corrected columns: «طرح | احتمال در هر صبح | یک صبح از هر | کمتر از هدف؟» with 125; 125,000; 3,300; 8,300; 33,000, and in the last column «نه | گمراه‌کننده | نه | نه | بله، با این فرض‌ها». The value 0.00012 is above the target: «نزدیک» softens a failure.

**M11** d:58. Now: heading «چقدر اشتراک کافی است تا دو کانال بی‌فایده شود؟» Problem: false: with one tenth the pair fails on 1 in 925 mornings, one channel on 1 in 100; also «شود» with a plural. Corrected: «سهم مشترک چقدر از فایده کانال دوم می‌کاهد؟»

**M12** d:76. Now: «کوچک شدن $q$ دو کانال نامربوط را به توان دوم بهتر می‌کند، ولی بخش مشترک را فقط به توان اول.» Problem: "improves to the second power" is no operation. Corrected: «اگر $q$ به یک‌دهم برسد، جمله مستقل به یک‌صدم می‌رسد، ولی جمله مشترک فقط به یک‌دهم.»

**M13** z:5, j:75. Now: «سه تغییر لازم است: …». Problem: necessity is not shown; the chapter shows that the three are enough in the model, and j:32 adds a fourth (test near the limit). Corrected: «سه تغییر می‌دهیم: …»، and at the end: «این نتیجه فقط در مدل است؛ آستانه جابه‌جاشده هنوز نهفته می‌ماند و آزمون صبحگاهی باید با توان نزدیک حد هم انجام شود.»

**M14** d:41 and glossary "fault injection". Now: «خرابی را عمداً، یکی یکی و بدون خطر برای کسی، می‌سازیم»؛ «در شرایط بی‌خطر». Problem: reads as a property that the method has. Corrected: «خرابی را عمداً و یکی یکی می‌سازیم و پاسخ را می‌بینیم. پیش از آن باید مطمئن شد که خود آزمایش کسی را در معرض خطر نمی‌گذارد؛ اینجا سیم‌پیچ جدا و بار آزمون وصل است.»

**M15** f:1, f:9, f:22, f:71, f:72. Now: «چقدر وقت داریم، …»، «حد پر می‌شود»، «زمان‌سنج نگهبان … چند ژول بر کیلوگرم اجازه می‌دهد؟» Problem: the heading and the question read as time and dose that may be used, which f:13 forbids; a limit is not "filled". Corrected heading: «مهلت واکنش و حالت امن هر بخش»; f:9 «پس انرژی جذب‌شده در این زمان به حد می‌رسد»; f:22 «تقریباً همان لحظه‌ای عمل می‌کند که انرژی به حد رسیده است»; f:71 «… تا لحظه عمل کردن زمان‌سنج نگهبان ۲۵۰ میلی‌ثانیه‌ای چند ژول بر کیلوگرم جذب شده است؟»; f:72 «چرا زمان رسیدن به حد، مهلت مجاز طراحی نیست؟» z:87 «۲۵ ژول بر کیلوگرم می‌گذرد» → «تا آن لحظه ۲۵ ژول بر کیلوگرم جذب می‌شود».

**M16** f:50, f:52. Now: «اینجا شتاب کردن خود آسیب می‌سازد»؛ «خطای نرم‌افزار، در باز یا آتش کوچک کابینت». Problem: the first claims harm where table f:41 says «ممکن است»; «در باز» is read "in the open". Corrected: «اینجا قطع ناگهانی خود ممکن است آسیب بزند.»؛ «پس خطای نرم‌افزار، باز بودن در اتاق یا آتش کوچکی در کابینت **نباید خودکار** کوئنچ بسازد.»

**M17** g:9 (caption) and figure `loop`. Now: «خرابی‌ای که حلقه تنها آن را نمی‌بیند»؛ label «بهره می‌ماند». Problem: "the only failure that the loop does not see": false, the table below lists others. Corrected: «حلقه اجازه. جریان باید از همه بخش‌ها بگذرد. سیم پاره بهره را قطع می‌کند. خط‌چین سرخ: اتصالی که جریان را از کنار کنتاکت‌ها می‌گذراند؛ این خرابی را حلقه به خودی خود آشکار نمی‌کند.» Label: «بهره وصل می‌ماند».

**M18** m:41, `map`, g:1, g:7, g:9, g:58. The loop has the names «حلقه اینترلاک», «حلقه اجازه», «رله اجازه», «خط توقف»; Ch 38 has «زنجیره توقف» for the wired series and already introduced «اینترلاک» in bold as ONE condition. g:7 defines it again, in another way («پیوندی است که تا شرطی برقرار نباشد کاری را ناممکن می‌کند»: garden path). Corrected g:7: «در @sec-ch38-h-stop هر شرطی را که نبود آن بهره را قطع کند اینترلاک نامیدیم، و مجموع سیمی آن‌ها را زنجیره توقف. در طرح تازه این زنجیره حلقه‌ای است که جریان برقرار در آن اجازه وصل بهره است: **حلقه اجازه**.» m:41 and `map`: «حلقه اجازه».

**M19** e:16. «دسترس‌ناپذیری» is introduced in bold and never used; instead: «سهم زمان بی‌پاسخ بودن», «سهم زمان بی‌حفاظت», «سهم زمان بدون هیچ کانال», «سهم نهفته» (j:34, which is a probability per morning, not a share of time). Corrected: use the term in the caption of e:53, in key idea e:69 («دسترس‌ناپذیری، یعنی سهم زمان بی‌پاسخ بودن، برابر است با …») and in z:13. j:34: «احتمال خرابی نهفته در هر صبح به … می‌رسد».

**M20** d:18, d:52, n:6. «A» and «B» in the equations («pulse, own A, own B») are never connected with the power and the time channel; b:40 uses A and B for two rows of another table. Corrected: before d:17 «کانال توان را A و کانال زمان را B می‌نامیم.»; in b:40 «ردیف ۱» and «ردیف ۲», outside the formula.

**M21** b:28, z:10. Now: «چهار ردیف دیگر ساکت‌اند.» Problem: in the last row the lamp lights and a request is sent (b:22). Meant: they stay hidden during work. Corrected: «چهار ردیف دیگر هنگام کار عادی نهفته می‌مانند.» z:10: «کدام خرابی نهفته است؟». «ساکت» and «سکوت» only for the missing request, explained once in g:3.

**M22** h:40. Now: «مقدار میانی یک‌چهارم سوختگی شدید می‌دهد و بالای بازه ۱۱ تا.» Problem: a quarter of a burn; «۱۱ تا» is read "11 to …". Corrected: «با هزار دستگاه در ده سال، مقدار میانی به طور میانگین ۰٫۲۵ مورد سوختگی شدید می‌دهد و انتهای بالای بازه ۱۱ مورد.»

## UNCLEAR

**U1** a:36 to a:49. «مدیریت ریسک» (glossary, Ch 62) is never bold with its English name, and «تحلیل خطر» of the title never appears. After the heading: «**مدیریت ریسک** ([risk management]{.ltr}) پاسخ دادن به شش پرسش و تکرار آن‌هاست. دو پرسش نخست را **تحلیل خطر** ([hazard analysis]{.ltr}) می‌نامیم.» (Here a table directly follows a heading, without a sentence.)
**U2** g:1 «حلقه‌ای که سکوتش هم معنا دارد»: riddle. → «حلقه اجازه: نبود جریان یعنی قطع بهره».
**U3** h:1, z:12 «می‌ارزد». → «به یک عدد ریسک چقدر می‌توان اعتماد کرد؟»؛ «دو کانال چقدر بهتر از یکی‌اند؟»
**U4** e:10, z:95 «دندانه اره» as a name in headings. → «میانگین میان دو آزمون»؛ «از نرخ خرابی تا دسترس‌ناپذیری». In the text once: «نمودار مانند دندانه‌های اره است».
**U5** «می‌خرد» in e:43, k:22, n:56. → «اگر فاصله آزمون‌ها کمتر شود، چه به دست می‌آید؟»؛ «کانال سوم توقف‌های بی‌دلیل را کم می‌کند، نه احتمال بی‌پاسخ ماندن را»؛ «تندتر قطع کردن گرادیان اینجا فایده‌ای ندارد».
**U6** «می‌بیند / نمی‌بیند» of tests, tables and loops (13 times; key ideas b:55, e:69; headings b:47, e:57, g:13). → «آشکار می‌کند / آشکار نمی‌کند»; for the table «نشان نمی‌دهد». Allowed for a person and, in quotation, for the relay.
**U7** n:46, n:58, z:79 «پالایه». Settled: «فیلتر» (decisions, volume 1). n:56 «نرم کردن داده» → «میانگین‌گیری فیلتر». n:44, n:46 «پمپ می‌ایستد»، «ایستادن پمپ» → «پمپ از کار می‌افتد»، «از کار افتادن پمپ» (rule after Ch 21). z:90 «ساعت ایستاده» → «ساعت از کار افتاده».
**U8** f:76, j:54 «کی» ("who"). → «می‌دانیم در چه مدتی و به کدام حالت.»؛ «چه زمانی می‌توانی این را نشان بدهی؟»
**U9** b:20, b:30. «آستانه ده برابر زیاد» → «آستانه، ده برابر مقدار درست»؛ «ردیف سوم در آزمون صبحگاهی قبول می‌شود» → «کانالی با خرابی ردیف سوم در آزمون صبحگاهی سالم به نظر می‌رسد».
**U10** f:27, f:30. Only one of five times is explained. → «به ترتیب: مدت آشکار کردن، تصمیم، اقدام و فرو نشستن انرژی باقی‌مانده؛ جمع آن‌ها باید کمتر از مدت رسیدن به آسیب باشد.»
**U11** f:54 to f:56 «زمان‌سنجی که زود رسیدن را هم خطا می‌داند»، «زمان‌سنج راضی است»، «حلقه کوچکی». → «زمان‌سنج نگهبان پنجره‌ای»؛ «زمان‌سنج درخواست توقف نمی‌دهد»؛ «اگر برنامه چند دستور را بی‌پایان تکرار کند و فرستادن پیام یکی از آن‌ها باشد» («حلقه» is the current loop here).
**U12** g:43 «نباید آخرین حفاظت باشد»: last or only? → «نباید تنها حفاظت باشد»; second sentence: «اگر هر دو کانال برنامه یکسانی اجرا کنند، خطای آن برنامه علت مشترک است.»
**U13** i:41 «کابلی که … جریان خطرناک نپذیرد» → «کابلی که حتی وقتی وصل نیست، جریان القایی بزرگ در آن برقرار نشود». i:49 «هشدار بی‌دلیل، خود نوعی خرابی است» → «خود یک عیب طرح است». i:55 «طرح دستگاه هم می‌گذاشت سیم بشکند و میز فرمان خبردار نشود» → «طرح دستگاه هم به گونه‌ای بود که شکستن سیم به میز فرمان گزارش نمی‌شد».
**U14** i:53. «چشمه» without adjective reads "spring"; the first sentence has no verb. → «در ۱۶ نوامبر ۱۹۹۲، در شهر ایندیانا در ایالت پنسیلوانیا، بیماری با یک چشمه پرتوزای کوچک ایریدیم پرتودرمانی می‌شد. سیم نگه‌دارنده چشمه شکست و …» (use «یک بیمار», not «بیماری»).
**U15** j:20, j:63, j:64. «برای نادانسته‌ها سهم بگذاریم» → «سهمی برای علت‌های مشترک ناشناخته»؛ «جست‌وجوی مشترک‌ها» → «جست‌وجوی علت‌های مشترک»؛ «لب هدف» → «فقط کمی کمتر از هدف».
**U16** z:14 to z:18, z:64, z:68, z:71. «فروکش» → «فرو نشستن انرژی»؛ «۵۰ به ۲ W» → «از $50$ به $2\ \mathrm W$»؛ «پالسی کمی بلندتر از حد» (height or length) → «پالسی که مدتش کمی بیشتر از حد است», same in z:90; «(۱) ۱۹.» → «(۱) ۱۹ ژول بر کیلوگرم.»؛ «(۱) حفاظت، خود طرح، اطلاعات.» → «(۱) قفل: اقدام حفاظتی؛ کابل نوری: خود طرح؛ برچسب: اطلاعات.»
**U17** m:3. «فرمانی که باید چند میلی‌ثانیه روشن باشد» (a command is not on) → «پالسی که باید پس از چند میلی‌ثانیه تمام شود، ولی تقویت‌کننده آن را ادامه می‌دهد». n:38 «حسگر دوم شش برابر کمک کرد» → «با حسگر دوم، دسترس‌ناپذیری یک‌ششم شد».

## WISH

**S1** z:89 tells the reader to open the loop and measure. Begin: «این کار فقط برای فرد آموزش‌دیده است: …». Same in f:51.
**S2** k:24 «متن آن را نداشتیم و عددی از آن نمی‌آوریم» belongs in the data section (z:141). f:50 prints 2.45 and 12 ms, Ch 31 prints ۲٫۴ and ۱۱: use the same rounding.

## Terms settled for volume 9 (chapters 62 to 66) and chapter 70

One meaning each. "Elsewhere" = counted in the finished chapters 24, 31, 35, 37, 38, 39, 41 and seen in the old texts of 63 to 66 and 70.

| Concept | Write | Meaning in one line | Never / elsewhere |
|---|---|---|---|
| hazard | خطر | source of possible harm; exists also when all works | «مخاطره» (64). Everyday «در خطر بودن» of a person is allowed |
| hazardous situation | موقعیت خطرناک | somebody or something is exposed to a hazard | «وضعیت خطرناک» (65), «حالت خطرناک» (66) |
| sequence of events | توالی رویدادها | from hazard to hazardous situation | «توالی» alone is the MRI sequence |
| harm | آسیب | injury or damage; for a component «آسیب دیدن قطعه» | «صدمه» only inside the definition |
| risk | ریسک | probability of harm together with its severity | never for "probability of failure", never for «خطر» |
| probability | احتمال | a number between 0 and 1; say per day, per morning or per year | not «شانس», not «ریسک» |
| failure rate | نرخ خرابی | per unit of time, for a part still working | «نرخ شکست» (64); other rates in time: «آهنگ», except «نرخ» of SAR and gradient |
| unavailability | دسترس‌ناپذیری | share of the TIME during which a part is unresponsive | «در دسترس نبودن» for terms; 70 has «دسترس‌پذیری» = 1 minus it |
| failure | خرابی | a part no longer does its work (an event, afterwards a state) | «شکست» (64) only for breaking of a material |
| failure mode | حالت خرابی | one of the ways in which a part fails | «حالات خرابی» (65, 70) |
| defect | عیب | what is wrong in the part, the design or the code until it is repaired (as in 39) | not for the event; «معیوب» = has a defect |
| error | خطا | wrong value, command, calculation or human action; «درخت خطا» is a fixed name | not for a failed part; not «دو گونه خطا» of a channel (k:5: «دو گونه رفتار نادرست») |
| single fault condition | وضعیت تک‌خرابی | state with one failure or one abnormal condition | «شرط تک‌خرابی» (62), «تک‌خطا» (64), «تک‌خطاپذیری» (63) |
| hidden failure | خرابی نهفته | not noticed until need or test | «ساکت» is no term |
| unresponsive | بی‌پاسخ | a channel that would not stop when needed | «مرده», «ساکت», «کور» |
| spurious trip | توقف بی‌دلیل | stop without need | «توقف کاذب» |
| common cause | علت مشترک؛ خرابی با علت مشترک | one cause disables several parts | «بخش مشترک» |
| beta factor | سهم مشترک ($\beta$) | share of common-cause failures among all failures of one channel | «کسر مشترک» |
| independent (events) | مستقل | one does not change the probability of the other | «نامربوط» |
| separate (circuits) | جدا | no shared part known; does not prove independence | «مستقل» for circuits only with what they do not share (38, h) |
| stop channel | کانال توقف، then «کانال» with its name (کانال توان، کانال زمان) | sensor, decision and way to the stop | at the first use in a chapter with receivers: «کانال توقف», because «کانال» is also a receive channel |
| monitor | ناظر؛ پایش توان | the circuit that watches (38) | in 62 f:3, f:22 keep «ناظر» for the console of 38 |
| interlock | اینترلاک | ONE condition whose absence stops or prevents an action (38) | not the whole circuit |
| stop chain | زنجیره توقف | the whole wired series | «خط توقف» only for its wire |
| permission loop | حلقه اجازه | stop chain in which flowing current is the permission | «حلقه اینترلاک» |
| safe state | حالت امن | chosen in advance for one part, against one stated hazard; no claim about the machine | «حالت ایمن» (63 to 66) |
| fail-safe | ایمن در خرابی | stated failures lead to the safe state | «حالت‌ایمن» (65), «ایمن‌به‌خطا» (64) |
| safe | «ایمن» only in fixed terms (ایمن در خرابی) and in denials | a predicate is a promise: name the hazard that became smaller | «میدان ایمن» (66), «آستانه ایمن» (70) |
| safety | ایمنی | the subject; ایمنی در خود طرح, ایمنی کارکردی | «امنیت» is security against attack |
| protective measure / protection | اقدام حفاظتی / حفاظت | | «سد», «لایه» only if it is said what they share |
| gain off / trip | قطع بهره / قطع خودکار | 35 | «بلنکینگ» |
| deadline | مهلت | last moment (41); with «مجاز» only if a calculation supports it | time until a limit: «زمان رسیدن به حد» |
| connected / disconnected | وصل / قطع | of current, contact, gain | «باز / بسته» |
| emergency magnet button | دکمه خاموش کردن اضطراری میدان | 24 | «توقف اضطراری» alone (does not say what stops) |

Agreement with the finished chapters: «حالت امن», «زنجیره توقف», «ایمن در خرابی», «زمان‌سنج نگهبان» agree with 38; «قطع بهره» agrees with 35; differences: the second definition of «اینترلاک» (M18), «حالت پایه» (W10), the bypass (W6).

## Glossary

- Change: minimal cut set → «مجموعه رویدادهایی که برای رویداد بالای درخت خطا کافی است و هیچ عضو اضافی ندارد.»; single fault condition → fa «وضعیت تک‌خرابی»; beta factor → fa «سهم مشترک»; failure mode and effects analysis → fa «تحلیل حالت‌های خرابی و آثار آن‌ها»; fault tree analysis (row 294, now the same Persian as "fault tree") → «تحلیل درخت خطا», «تحلیل از بالا به پایین ترکیب رویدادهایی که به رویداد ناخواسته می‌رسند.»; fault injection → «ساختن عمدی یک خرابی معین، پس از کنار گذاشتن خطر خود آزمایش، برای دیدن پاسخ دستگاه.»
- risk management: «کنترل خطرها» → «فرایند شناسایی خطرها و برآورد، داوری و کنترل ریسک آن‌ها، که پس از فروش هم ادامه دارد.» (What is controlled is the risk.)
- functional safety: «تضمین اینکه …» is a promise → «بخشی از ایمنی که به کار درست حفاظت‌های فعال وابسته است.» hierarchy of controls: «کاهش خطر» → «کاهش ریسک». emergency stop: «سازوکار قطع فوری سامانه» → say what is cut; it does not switch off the main field.
- unavailability: «از کار افتاده» → «بی‌پاسخ». alarm fatigue is good.
- New: hazard analysis, «تحلیل خطر», «یافتن خطرها و توالی رویدادهایی که از آن‌ها به موقعیت خطرناک می‌رسد.», 62; permission loop, «حلقه اجازه», «زنجیره توقفی که جریان برقرار در آن اجازه وصل بهره است.», 62; spurious trip, «توقف بی‌دلیل», «توقفی که بدون نیاز رخ می‌دهد.», 62.

## Print

(Page numbers are those of the image files.)

- p08: the images show the old title with (ISO 14971); the new title was not seen in print.
- p08: the table of the log is on the next page, so the sentence «دفتر ۵۰۰ صبح چنین است:» ends in white space. p19/p20: figure `saw` stands between steps 1 and 2 of a two-step derivation; put it before the list.
- p38, summary table: «منبع مشترک: 99.95 / درصد» breaks before the unit; it also does not say per cent of what → «منبع مشترک: ۹۹٫۹۵ درصد رویداد بالا», in a wider column.
- p24: rows with one to three lines run into each other (tables f, g, b): a little space between rows. Labels inside figure `times` are the smallest in the chapter (`\scriptsize`); check them against the 8 pt rule.
- p28: «$5.5\times10^{-7}$ و $1.1\times10^{-3}$» in running text: set as a display, or add «از یک در دو میلیون تا یک در هزار».
- p39, p40: solutions with inline formulas stretch the lines (z:67, z:77, z:85).
- p18: «pulse, supply», «own A», p23 «pulse limit», «watchdog»: English words as row names in a Persian lesson. Use a small table with Persian row names instead of an equation.
- Correct everywhere: signs, powers, ranges, colons, order of labels in the trees, digits in tables.

## New recurring faults for all writers

1. «رد شدن» means pass, be rejected and exceed: «معیار را برآورده می‌کند / نمی‌کند».
2. «شرط» is a requirement; "condition" as a state is «وضعیت».
3. «نامربوط» is "irrelevant": statistical independence is «مستقل»; circuits are «جدا».
4. "Minimal" is not "smallest".
5. A word of the opening question is defined by what it means, not by the lamp that shows it.
6. "N times better" beside an upper limit: give the fraction of the limit.
7. Two equal numbers with different meanings in one figure need two captions.
8. A rule for how to bypass a protection is read as permission to do so.
9. A statement about a probability after n clean trials names its confidence.
10. A label with a duration on a time axis is read as the position on the axis.

## For `picture-words.yml`

«دندانه اره» → میانگین میان دو آزمون؛ «(?:آزمون|کانال).{0,25}می‌خرد» → کم می‌کند؛ «حد پر (?:می‌شود|شده)|پر شدن حد» → رسیدن به حد؛ «لب هدف» → کمی کمتر از هدف؛ «زمان‌سنج راضی» → درخواست توقف نمی‌دهد؛ «کانال(?:‌های)? نامربوط|خرابی(?:‌های)? نامربوط» → مستقل؛ «شرط تک‌خرابی|تک‌خطا» → وضعیت تک‌خرابی؛ «حالت ایمن» → حالت امن؛ «حلقه اینترلاک» → حلقه اجازه؛ «پالایه» → فیلتر. Run each on the whole book first.

## Not checked

The sources (no web), so also whether the wording of the ISO definitions and of the 1992 event is faithful; the numbers, except those used in a corrected sentence; the programs. The web edition was not looked at. Chapters 63 to 66 and 70 are still first drafts: words there were searched, not read. I did not read `ch62-review-student.md`.
