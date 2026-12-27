# Chapter 51, language review

Read: main file, all 14 parts, the words in `diagrams/ch51-*.tex`, the 21 glossary rows, print p08 to p46. Place = letter of the file in `chapters/51/` and line (`c:42` = `_51-c-chain.qmd`, line 42; `m` = examples, `z` = closing, `main` = chapter file).
Counts: **WRONG 10, MISLEADING 20, UNCLEAR 15, WISH 6** (51 rows). `check_terms.py 51`: 0 in key sentences; 1 term reported as never introduced (see "Glossary").

## The six questions in short

1. **Words.** Clean: «انطباق», «لقی» (as in ch. 26), «زبری», «قالب» (coil former only), «نگه‌دارنده», «قطعه», «ریزسنج», «کولیس», «اندازه اسمی». «تداخل» occurs only inside «انطباق تداخلی», so it does not collide with ch. 6. «جمع‌شدگی» does not occur; «انقباض» is the word, as in ch. 10 and 23. «عدم قطعیت» occurs once, correctly. Not clean: «حد» (M7), «انحراف / خطا» (M8), the names of the common error (M9), «دقیق‌تر» (W4), «تکرارپذیر» (M10), «مبنا» (U1), «رشته» (U2). Conflicts with the book: «جذر», «توزیع طبیعی», «پرینت», «نیوتون», «محافظ» (table below).
2. **Answer: right quantity, but the bold sentence in the lesson does not name it** (M2). «ضخامت» and «طول کل» are kept apart well. **That the sets are simulated is said only in the data section and, half, in i:62** (M1). That every set A was forced to the right length is said nowhere in the lessons (W1).
3. **Comparisons:** W5, M4, M5, M11, M12.
4. **Hazards:** no sentence gives permission outright. Four gaps: M13 to M16. The largest: the chapter lets people measure 3126 strong magnets with steel instruments, after forbidding a steel wrench near them. Cutting fluid is never mentioned.
5. **Title: change it.** «GD&T» is needless Latin for this reader and is explained only in lesson d; measuring, one lesson of eight, is missing. Proposal: «ساخت دقیق قطعه: رواداری، ماشین‌کاری، چاپ سه‌بعدی و اندازه‌گیری» (also in `outline/chapters.yml`).
6. **Print:** signs, plus/minus and right/left are correct. No drawing shows a tolerance frame at all (U3). See "Print".

## WRONG

**W1** c:42, i:62, i:73. Now: «سری الف زهره کمی بهتر از معمول است: طول آن فقط ۰٫۰۱ میلی‌متر خطا دارد.» Problem: it is no luck. `holders.py`, `scattered()`, subtracts the mean from every set A, so all 2000 have the right length (the 0.01 is rounding). For free scatter the usual error is 0.50 mm. Therefore table i:28 gives 0.5 mm for "random" and table i:73 gives 0 for "random", without a word. Corrected c:42: «بخش یکسان و بخش تصادفی خطای طول. ستون آخر برای خطاهای مستقل است. سری الف را زهره چنان ساخته است که طول کل آن درست باشد؛ به همین دلیل خطای طول آن ۰٫۰۱ میلی‌متر است و نه حدود ۰٫۵۰.» i:62, after the first sentence: «در همه سری‌های نوع الف، طول کل درست گرفته شده است.» i:73, row: «تصادفی با طول کل درست، میانه».

**W2** l:24. Now: «محموله‌ای که از دو کارگاه آمده است می‌تواند $C_{pk}$ خوبی داشته باشد و بدترین میدان @tbl-ch51-patterns را بسازد.» Problem: that batch has $m=0$ and $\sigma\approx0.10$, so $C_{pk}\approx0.83$ (0.25/0.30), the value that two paragraphs above means "the process must be changed". It is not good. Corrected: «محموله‌ای که نیمی از آن ۰٫۱ میلی‌متر ضخیم‌تر و نیمی ۰٫۱ میلی‌متر نازک‌تر است، همان $C_p$ و $C_{pk}$ سری الف را دارد، ولی انحراف میدان با آن می‌تواند سه برابر شود (@tbl-ch51-patterns).» (5160 against 1680.)

**W3** l:30 against d:19, d:37. Now: «رواداری موقعیت ۰٫۱۰ میلی‌متر است.» Problem: the same four holes have 0.28 in the table of the drawing. With the smallest hole, 10.20, and a rod of 10.00, a zone of 0.28 does not even assemble with certainty. Two values for one requirement. The writer decides which one is the drawing. If 0.10 with MMC is the final form: «در @tbl-ch51-gdt برای این سوراخ‌ها محدوده ثابت ۰٫۲۸ میلی‌متر نوشتیم. روش دقیق‌تر این است که محدوده به اندازه خود سوراخ وابسته باشد. قطر میله ۱۰٫۰۰ میلی‌متر است و سوراخ میان ۱۰٫۲۰ و ۱۰٫۴۰. برای کوچک‌ترین سوراخ، رواداری موقعیت را ۰٫۱۰ میلی‌متر می‌گیریم.» and d:39 gets the hole size for which 0.28 holds.

**W4** b:50 (key idea), z:9 (summary). Now: «دقیق‌تر کردن یک خطای کوچک». Problem: an error is not made more precise; literally it means "to know the error better", which is something else in this chapter (m:42 «دانستن مقدار»). Corrected b:50: «اگر خطاهای بزرگ‌تری هم وجود داشته باشند، کم کردن یک خطای کوچک تقریباً هیچ اثری بر نتیجه ندارد.» z:9: «کم کردن یک خطای کوچک، در کنار خطاهای بزرگ، تقریباً بی‌اثر است.»

**W5** z:5, i:82. Now: «برتری نوع ب به ۱۱ درصد می‌رسد»؛ «اختلاف از سه برابر به ۱۱ درصد می‌رسد». Problem: the first is read "rises to 11 per cent"; the advantage shrinks. The second compares a multiple with a percentage, and 11 per cent of what is not said. Corrected z:5: «اگر همه خطاهای دیگر آهنربا هم باشند، بیشتر این برتری از میان می‌رود: میانه انحراف با نوع ب فقط ۱۱ درصد کمتر از نوع الف است.» i:82: «بدون خطاهای دیگر، انحراف با نوع ب حدود یک‌سوم نوع الف بود؛ اکنون فقط ۱۱ درصد کمتر از آن است.»

**W6** i:64. Now: «ولی کارگاه سری ب را انتخاب می‌کند.» Problem: garden path, and it is the final decision: read "the workshop chooses series B". Zohreh chooses the workshop. Nothing has been made either. Corrected: «اگر دو کارگاه این دو سری را پیشنهاد کنند، زهره سری ب را با همین ضخامت نمی‌پذیرد، چون در قاب جا نمی‌شود. ولی سفارش را به سازنده سری ب می‌دهد، چون این سازنده با تغییر یک عدد، یعنی لایه اول پرینت، می‌تواند ضخامت را به ۲۲٫۰۰ برساند.»

**W7** i:52. Now: «حلقه‌های سری الف حداکثر ۰٫۶ میلی‌متر خطا دارند، ولی این خطا در دو سوی مرکز متفاوت است.» Problem: in series B it differs too: −1.2 on one side, +1.2 on the other (upper figure). The difference that matters is lost. Corrected: «در سری ب، حلقه‌های دو سو به یک اندازه از مرکز دور شده‌اند: آهنربا کمی کشیده شده است. در سری الف، حلقه‌های یک سو تا ۰٫۶ میلی‌متر به مرکز نزدیک شده‌اند، ولی حلقه‌های سوی دیگر تقریباً در جای خود مانده‌اند.»

**W8** k:39. Now: «قالب سیم‌پیچ‌های محافظ … کدام رواداری را باید نگران بود؟» Problem: the term is «سیم‌پیچ پوششی» (decisions, ch. 22); «محافظ» is a protective device in volumes 4 and 9. The question is no Persian sentence. Corrected: «قالب سیم‌پیچ‌های اصلی از یک ماده و قالب سیم‌پیچ‌های پوششی از ماده دیگری است. پس از سرد شدن، درستی کدام فاصله را باید بررسی کرد؟»

**W9** i:9. Now: «همه حلقه‌هایی که پس از آن‌اند کمی دورتر می‌روند». Problem: "after it" is true for one side only. The place is counted from the middle ring (caption, z:138 to 141): for a holder on the negative side the rings before it move, for number 0 both sides move by half. Corrected: «حلقه‌هایی که از حلقه میانی دورتر از این نگه‌دارنده‌اند، به بیرون جابه‌جا می‌شوند و $D$ تغییر می‌کند.»

**W10** e:30. Now: «از @tbl-ch51-decide می‌دانیم که خطای محل، حتی ۰٫۱ یا ۰٫۲ میلی‌متر، اثر کوچکی دارد.» Problem: "the error of place" of what? The first row of that table says that the place of the RING matters most, with 0.2 mm. Corrected: «می‌دانیم که خطای محل **هر مکعب در حفره خود**، حتی ۰٫۱ یا ۰٫۲ میلی‌متر، اثر کوچکی دارد (@tbl-ch51-decide)؛ این با خطای محل کل حلقه فرق دارد.»

## MISLEADING

**M1** main:3 to 10. Now: «او در یک تمرین روی کاغذ دو سری نگه‌دارنده را مقایسه می‌کند», then lengths of 549.99 and 552.47. Problem: read as two delivered, measured sets; the simulation and the selection near the median appear on p. 31 and p. 43. Book rule: a story with simulated and selected data says both in the opening. Corrected: «او در یک تمرین روی کاغذ دو سری نگه‌دارنده را مقایسه می‌کند که ضخامت‌هایشان را برنامه ساخته است؛ هیچ‌کدام ساخته یا اندازه‌گیری نشده‌اند. از هر نوع ۲۰۰۰ سری ساخته شد و زهره سری‌ای را برداشت که نتیجه آن نزدیک به میانه است.» The caption main:8 begins: «داده شبیه‌سازی‌شده:».

**M2** i:60. Now: «با سری ب انحراف کوچک‌تر است: حدود ۵۷۰ … در برابر ۱۶۹۰». Problem: the answer drops «قله‌به‌قله», the field, the sphere, one unit and the condition; the chapter has three other «انحراف». Corrected: «**با سری ب انحراف قله‌به‌قله میدان در کره ۲۰ سانتی‌متری کوچک‌تر است: حدود ۵۷۰ [ppm]{.ltr}، در برابر حدود ۱۶۹۰ [ppm]{.ltr} با سری الف.** این عددها محاسبه‌اند و فقط خطای ضخامت را دارند.»

**M3** a:33 against a:42. Now, guess box: «هر مکعب ۰٫۱ میلی‌متر در سویی تصادفی جابه‌جا شود»; table: «انحراف معیار در هر راستا 0.1». Problem: two different errors; with 0.1 in each of three directions the usual displacement is $0.1\sqrt3=0.17$. The answer is not for the case that was asked. Corrected a:33: «یکم: هر مکعب به صورت تصادفی جابه‌جا شود، با انحراف معیار ۰٫۱ میلی‌متر در هر یک از سه راستا.»

**M4** h:13 against h:28 and the axis of @fig-ch51-judge. Now: «ابزار باید ده برابر دقیق‌تر از رواداری باشد», then the ratio is formed with «حد نقشه», half of the tolerance. Problem: by the definition in a:5 the tolerance is 0.50, so the rule gives 0.05 and the calculation tests 0.025. «ده برابر دقیق‌تر» is no operation either. Corrected: «قاعده‌ای قدیمی می‌گوید: حد خطای ابزار باید حداکثر یک‌دهم رواداری باشد.» and before h:15: «ما حد خطای ابزار را با **نصف** رواداری، یعنی با حد نقشه، مقایسه می‌کنیم؛ این سخت‌گیرانه‌تر است و نسبت مجاز را نصف می‌کند.» (Whether the source means the full width was not checked.)

**M5** b:44, table b:38 to 41. Now: «نصف کردن خطا: ۲۰ درصد کمتر». Less of what? Caption: «تصمیم برای هر اندازه، با دلیل آن. درصدها تغییر میانه انحراف قله‌به‌قله میدان‌اند، نسبت به مقدار ۳۳۹۰ [ppm]{.ltr} پیش از تغییر، و فقط برای فرض‌های همین درس درست‌اند.»

**M6** i:29, i:31. Row «بدترین ترکیب علامت‌ها | 2.5 | 2770». Problem: two different combinations in one row. For length the worst is all signs equal; the combination that gives 2770 ppm gives far less length error. Caption: «در سطر آخر، بدترین ترکیب برای طول و بدترین ترکیب برای $D$ دو ترکیب متفاوت‌اند. خطای یکسان بیشترین خطای طول و کمترین تغییر $D$ را در این جدول می‌سازد.»

**M7** «حد». In a:5 a limit is a size (21.75, 22.25: «هر حد ۰٫۲۵ میلی‌متر با اندازه اسمی اختلاف دارد»); from c:17 on it is the deviation ±0.25; h:17 «حد نقشه نصف رواداری است». Add in a:5: «حدهای اندازه ۲۱٫۷۵ و ۲۲٫۲۵ میلی‌مترند. عدد $\pm0.25$، یعنی بیشترین اختلاف پذیرفته با اندازه اسمی، را در این فصل **حد نقشه** می‌نامیم؛ رواداری دو برابر آن است.» Main:8 «حدهای نقشه» then fits.

**M8** «انحراف» (56 times) is the deviation of a thickness (main:8, main:10, g:5, g:45), the peak-to-peak deviation of the field (b, d, i, k, often without its name) and the standard deviation. Main:10 has the first and main:14 the second. Rule for the chapter: part «خطای ضخامت»، «خطای اندازه»; «انحراف» alone only for the field; «انحراف معیار» always complete. Main:8: «خطای ضخامت هر نگه‌دارنده نسبت به ۲۲٫۰۰ میلی‌متر», same for the axis in `ch51-scene.tex`; g:5 header «قطعه منهای فایل (میلی‌متر)»; first use in each lesson «انحراف قله‌به‌قله میدان».

**M9** One quantity $m$ has seven names: «بخش یکسان», «بخش منظم», «خطای یکسان», «خطای منظم», «خطای الگودار» (i:66), «فاصله میانگین از وسط», «فاصله مرکز» (l). «مرکز» is also the centre of the sphere and of the magnet. And «خطای منظم» is wider (ch. 26: the turn of the cubes). Write «خطای یکسان» for $m$ everywhere, and in c:31: «خطای یکسان ساده‌ترین نوع خطای منظم است؛ خطای منظم می‌تواند الگوی دیگری هم داشته باشد.» i:66: «آیا خطای منظم همیشه کم‌ضرر است؟» l:5: «پراکندگی و میانگین، جدا از هم»; l:13: «شاخص $C_{pk}$ فاصله میانگین از اندازه اسمی را هم حساب می‌کند»; l:52: «پراکندگی یک محموله و اختلاف میانگین آن با اندازه اسمی را جداگانه گزارش کنید. اختلاف میانگین را می‌توان با یک تنظیم اصلاح کرد؛ …».

**M10** l:22. Now: «فرایند تکرارپذیر است». Problem: ch. 17 defines «تکرارپذیری» for repeated MEASUREMENTS. Corrected: «پراکندگی فرایند کم است و فقط باید میانگین آن را جابه‌جا کرد.»

**M11** h:44, key idea; h:28. Now: «نسبت یک‌دهم سهم تصمیم‌های نادرست را به حدود یک درصد می‌رساند.» Share of what, and for which process? Corrected: «در مثال ما، که ۴٫۵ درصد قطعه‌ها بیرون از حد بودند، با نسبت یک‌دهم حدود یک درصد **همه** قطعه‌ها نادرست پذیرفته یا کنار گذاشته می‌شوند.»

**M12** j:26, j:30, j:38. Now: «زبری ۲ میکرومتر»، «زبری حداکثر حدود ۰٫۸ میکرومتر». Problem: $R_a$ or $R_q$? The lesson has just defined two numbers. The table and z:153 say $R_q$. Write «$R_q$ برابر ۲ میکرومتر» in j:26 and j:38, «$R_q$ حداکثر حدود ۰٫۸ میکرومتر» in j:30.

**M13** h:28, m:48, m:52, l:42. Now: «باید ریزسنج برداشت» for a magnetised cube; the example checks 3126 of them. Problem: ordinary calipers and micrometers are steel. f:38 forbids bringing a strong magnet near a steel wrench, and no sentence reconciles the two; the attraction also disturbs the reading. Add in h:28: «کولیس و ریزسنج معمولی فولادی‌اند و مکعب آهنربا آن‌ها را به شدت می‌کشد. مکعب مغناطیده را نباید با آن‌ها اندازه گرفت؛ اندازه مکعب را سازنده پیش از مغناطش، یا فردی آموزش‌دیده با ابزار غیرمغناطیسی، تعیین می‌کند.» m:46: «این مثال فقط محاسبه است؛ روش کار با مکعب‌ها نیست.» (That instruments are steel is from memory.)

**M14** e:36, l:42, m:52. Now: «همیشه پیش از چسب زدن آزمایش کنید: آیا مکعبی با بزرگ‌ترین اندازه، وارد کوچک‌ترین حفره می‌شود؟» Problem: an instruction to push a strong magnet into pockets and pull it out again, without a hazard, one bullet after "a released cube is thrown". Corrected: «پیش از نصب مکعب‌ها، اندازه حفره را با قطعه‌ای **غیرمغناطیسی** به ضلع ۱۲٫۰۵ میلی‌متر بیازمایید.» l:42: «و ورود همان قطعه آزمون غیرمغناطیسی به چند حفره». After the list e:36: «این سه نکته روش نصب مکعب‌ها نیست. نصب، خطر پرتاب و له شدن دست دارد و فقط کار فرد آموزش‌دیده است.»

**M15** f:37 to 41, warning box. (a) «کسی که … آموزش ندیده است نباید با آن کار کند» forbids only the untrained and is read as permission for all others. (b) The rotating tool, the hot sharp chips, the eyes and the cutting fluid are absent, though the lesson is about milling. (c) «هیچ‌کس نباید … در کارگاه گروه» is read "elsewhere it is allowed". (d) «دست … له می‌شود» describes. Corrected second paragraph: «هیچ‌کس در گروه نباید مکعب آهنربا را سوراخ کند، ببرد یا بساید، نه در کارگاه گروه و نه در جای دیگر: ماده شکننده است، تکه‌ها پرتاب می‌شوند و گرد آن آتش می‌گیرد [@allstar2024ndfebsds]. ابزار چرخان لباس، مو و دستکش را می‌گیرد، براده داغ و تیز به چشم می‌پرد و مایع خنک‌کننده برای پوست و ریه زیان دارد. با دستگاه برش فقط فرد آموزش‌دیده، با وسیله حفاظتی و دستور همان کارگاه، کار می‌کند؛ آموزش هم خطر را از میان نمی‌برد. این فهرست کامل نیست.» First paragraph: «و می‌تواند دست را میان دو قطعه له کند». Heading: «خطر ابزار چرخان، پرتاب مکعب و براده».

**M16** f:34, f:43, g:71. (a) f:34 names a washing in acid, does not say what was found, and f:43 then orders «شستشو»: the reader can take acid for the recommended step. Add: «شستشو با اسید کار آزمایشگاه مجهز است و توصیه این فصل نیست.», and in f:43 «شستشو با روشی که سازنده ماده می‌پذیرد». The result of the paper is missing before the conclusion «لزوماً همان ویژگی را ندارد»: one sentence with the finding is needed (the bib note does not give it). (b) g:71 «در اتاق بدون تهویه نباید پرینت کرد» is read backwards. Add: «تهویه مقدار این ذره‌ها را کم می‌کند، ولی به معنای بی‌خطر بودن نیست.» The hot nozzle is also missing.

**M17** c:7. Now: «جمله «خطاها یکدیگر را خنثی می‌کنند» **حتی** برای این سه قطعه هم درست نیست». "Even for three" suggests that it is less true for more parts; with four parts the sum is zero in 38 per cent of cases (z:94). Corrected: «برای این سه قطعه، خطاها یکدیگر را کاملاً خنثی نمی‌کنند؛ در شش حالت فقط **بخشی** از یکدیگر را خنثی می‌کنند.»

**M18** i:17, i:23, i:39. $s_i$ is "sensitivity", a ratio (a:25), so its unit is ppm per mm; the table prints sums of $s_i$ in ppm, for 0.1 mm. Header: «جمع حساسیت‌ها ($\mathrm{ppm}$ به ازای ۰٫۱ میلی‌متر)»; same words in the caption i:11 and in i:17: «$s_i$ حساسیت، بر حسب [ppm]{.ltr} به ازای ۰٫۱ میلی‌متر، و $e_i$ خطای نگه‌دارنده $i$ بر حسب همان ۰٫۱ میلی‌متر».

**M19** z:149. Now: «در فهرست یک ناشر معتبر بود». Read: "in the list of a reputable publisher". Corrected: «در فهرست یکی از ناشران استاندارد، ویرایش جاری بود».

**M20** z:12, summary. Now: «نقشه از سطح تکیه آغاز می‌شود. حفره راه می‌دهد و سطح مبنا محل را تعیین می‌کند.» Two picture phrases in sentences that are read alone. Corrected: «اندازه‌ها را در نقشه از سطح تکیه بشمارید. حفره فقط باید چنان بزرگ باشد که مکعب وارد شود؛ محل و زاویه مکعب را سطح‌های مبنا تعیین می‌کنند.» e:28 «حفره فقط باید چنان بزرگ باشد که مکعب **وارد شود**».

## UNCLEAR

**U1** z:135 «مبنا را مرکز حلقه میانی می‌گیریم» (origin of a count) and l:42 «تختی روی صفحه مبنا» (surface plate): two more meanings of the defined term. → «محل‌ها را از مرکز حلقه میانی می‌شماریم»؛ «تختی، روی یک صفحه صاف مرجع».

**U2** g:20, g:24. «رشته» is the filament that is fed and the line of plastic that is laid down; g:63 «ضعیف‌تر از خود رشته» is open. → keep «رشته» for the filament and call the other «**خط پلاستیک**»: «دوم، پهنای خط پلاستیک. نازل، لبه قطعه را با خطی از پلاستیک به پهنای معین می‌سازد.»; also in g:45, g:81.

**U3** d:31. The frame of a requirement is described («قابی … که سه چیز می‌گوید») but never shown, and «قاب» is also the frame of the magnet (main:6). One example must be drawn, for the holes, with the three cells named, and called «کادر رواداری». «نمادهای این خواسته‌ها را روی هم GD&T می‌نامند» → «مجموعه این نمادها و قاعده‌هایشان را اندازه‌گذاری و رواداری هندسی می‌نامند؛ کوتاه‌شده انگلیسی آن [GD&T]{.ltr} است.»

**U4** d:11, d:27, f:27, glossary "datum". «شکل» stands for a feature (hole, slot, face): «محل بقیه شکل‌ها»، «حد اندازه یک شکل، پوش بیرونی آن را هم محدود می‌کند». → define in d:11 «سوراخ، شیار و سطح را **عارضه**های قطعه می‌نامیم», or write «سوراخ‌ها و سطح‌ها» each time. d:27: «حد اندازه، شکل کلی را هم محدود می‌کند: صفحه‌ای که در بیشترین ضخامت مجاز است باید کاملاً تخت باشد» (expert to confirm).

**U5** d:13. «شانه‌ای شیاردار»: "shoulder" or "comb"? → «هر نگه‌دارنده باید در شیار جداگانه خود، روی یک ریل سراسری، بنشیند».

**U6** f:11, f:19, f:47, z:79. «سوراخ آزادکننده» is a literal translation, stands in the key idea and is never defined. → f:19: «راه حل، سوراخی کوچک در گوشه است که کمان را برمی‌دارد. آن را **سوراخ گوشه** ([corner relief]{.ltr}) می‌نامیم.» and this name everywhere, also in `ch51-corner.tex`.

**U7** g:47. «حفره ۱۲٫۱۲ را ۱۲٫۲۵ می‌نویسیم»: the number 12.12 falls from the sky (test part 12.20, drawing 12.10 to 12.17). → «برای حفره، عددی میان دو حد ۱۲٫۱۰ و ۱۲٫۱۷، مثلاً ۱۲٫۱۲، را هدف می‌گیریم؛ در فایل ۱۲٫۲۵ می‌شود.»

**U8** Main figure «شماره حلقه», figure `signs` and table i:39 «شماره نگه‌دارنده». The bars are thicknesses of holders. → `ch51-scene.tex`: «شماره نگه‌دارنده، از یک دهانه تونل تا دهانه دیگر». i:7 «در سوی حلقه‌های مثبت» → «در سوی حلقه‌های با شماره مثبت».

**U9** h:15 to h:26. «قطعه خوب / بد» is not defined, and l:3 asks whether the workshop is «خوب». → h:15: «قطعه درون حد را «خوب» و قطعه بیرون از حد را «بد» می‌نامیم.» «ابزار ضعیف» (h:50) → «ابزاری با حد خطای بزرگ».

**U10** h:49, j:43. «اختلاف گام نمایش و حد خطا چیست؟» asks for a subtraction (0.02 − 0.01). → «گام نمایش با حد خطا چه فرقی دارد؟»؛ «$R_a$ با $R_q$ چه فرقی دارد؟»

**U11** a:19. «همان ۰٫۱ میلی‌متر، سهم بزرگ‌تری از فاصله است» → «همان ۰٫۱ میلی‌متر کسر بزرگ‌تری از این فاصله کوتاه‌تر است» (as in z:68).

**U12** z:84. «جمع صفر برای یکی، برای دیگری صفر نیست.» → «خطاهایی که اثرشان بر طول روی هم صفر است، می‌توانند بر میدان اثر بزرگی داشته باشند.»

**U13** e:5. «قطعه درونی همیشه بزرگ‌تر است»: than what? → «در انطباق تداخلی، قطعه درونی پیش از سوار شدن همیشه از جای خود بزرگ‌تر است». e:50 «مکعب به هر دو دیواره می‌چسبد», after a list on glue → «مکعب به هر دو دیواره تکیه می‌کند».

**U14** Headings that are riddles when read in the contents: b:32 «جمله‌ای که نقشه را عوض می‌کند» → «تصمیم برای هر اندازه»; d:5 «از کجا؟» → «مبنا: اندازه از کجا شمرده شود؟»; d:15 «در چه محدوده‌ای؟» → «موقعیت: محور سوراخ در چه محدوده‌ای باشد؟»; d:21 «چقدر تخت؟» → «تختی»; i:15 «همان فرمول، نتیجه دیگر» → «جمع علامت‌دار حساسیت‌ها»; f:32 «آهن از ابزار به قطعه می‌رسد» → «ذره‌های آهن ابزار در قطعه».

**U15** m:16, m:42, m:50. «سهم هر نگه‌دارنده ۰٫۰۰۳ میلی‌متر است» → «خطای ابزار در ضخامت میانگین ۰٫۰۰۳ میلی‌متر است». «برای شیار، دقت لازم و برای قطر، دانستن مقدار لازم است» → «پس پهنای شیار باید درست ساخته شود؛ قطر فقط باید اندازه گرفته و معلوم باشد.» «برای ریزسنج از برنامه بخوانید»: a reader with paper cannot; print the row 0.02 in @tbl-ch51-judge.

## WISH

**S1** j:9 «جریان آن را نمی‌بیند» → «زبری بر مسیر جریان تقریباً اثر ندارد». l:13 «فقط پراکندگی را می‌بیند», l:24 «نمی‌بینند» → «فقط به پراکندگی بستگی دارد»، «چیزی درباره … نشان نمی‌دهند».
**S2** l:24 «انحراف معیار ۲۵ قطعه خودش حدود ۱۴ درصد خطا دارد» → «انحراف معیاری که از ۲۵ قطعه برآورد شود حدود ۱۴ درصد عدم قطعیت دارد».
**S3** k:7 «کشیده شدن یکنواخت» → «کشیده شدن متناسب» («یکنواخت» is for the field). h:15 «یکنواخت پخش می‌کنیم» → «فرض می‌کنیم خطای ابزار توزیع یکنواخت دارد».
**S4** g:63 «قطعه‌های پهن و تخت بیشتر در خطرند» → «بیشتر تاب برمی‌دارند». m:20 «برای طول خطرناک می‌کند» → «برای طول زیان‌بار می‌کند». «خطر» stays for hazards.
**S5** j:26 «تقریباً هیچ سودی ندارد» → «مقاومت را تقریباً تغییر نمی‌دهد».
**S6** c:3 «هر دو حالت به یک اندازه ممکن‌اند» → «احتمال هر دو حالت یک‌دوم است». i:78 «نه «…» قاعده‌ای همیشگی است و نه «…»» → «هیچ‌یک از این دو جمله همیشه درست نیست: «خطای منظم بدتر است»، «خطای تصادفی بدتر است».»

## Words: conflicts with the rest of the book

| Now | Write | Why |
|---|---|---|
| جذر میانگین مجذور (9) | ریشه میانگین مجذور | decisions: «ریشه دوم (not جذر)»; ch. 6 writes «ریشه میانگین مجذور» |
| توزیع طبیعی (l:13), «پراکندگی قطعه‌ها طبیعی باشد» (h:15) | توزیع گاوسی | glossary, ch. 6, 12, 36, 38; «طبیعی» reads "natural" |
| نیوتون (e:35) | نیوتن | more than 100 uses; ch. 52 has the same slip once |
| پرینت، پرینتر، پرینت‌شده (30) | چاپ سه‌بعدی، چاپگر، چاپی | ch. 50 has «قالب چاپی», «تیر چاپی»; no other rewritten chapter has «پرینت». **Ruling needed**, one word for the whole book; the corrected texts above keep the present word |
| سیم‌پیچ محافظ (k:39) | سیم‌پیچ پوششی | W8 |
| بسامد رادیویی (j:7) | رادیوفرکانس | decisions |
| fused filament: «فیلامنت» (g:20) | keep, once | never used again; harmless |

New words of volume 7, one meaning each: رواداری = full width; حد نقشه = half of it, with ±; حد خطا = of an instrument; خطای یکسان = $m$; لقی = pocket minus cube (ch. 26); مبنا = datum only; قالب = coil former only; حد پذیرش = accept / reject (ch. 50; h:30 is right).

## Glossary

- `micrometer gauge`: the text prints «([micrometer]{.ltr})»; the checker therefore does not find it. Write «([micrometer gauge]{.ltr})» in h:9, or rename the row.
- `datum`: «محل بقیه شکل‌ها» → «محل سوراخ‌ها و سطح‌های دیگر» (U4).
- `nominal size`: «انحراف‌ها» → «خطای اندازه از آن شمرده می‌شود» (M8).
- `surface roughness`: only $R_a$ is covered → «… که با میانگین یا ریشه میانگین مجذور انحراف از خط میانی بیان می‌شود».
- `process capability index`: true for $C_{pk}$ only; the text gives the name to both. Bold in l:7: «شاخص‌های توانایی فرایند».
- `position tolerance`: right for a zone given as a diameter; add «در این کتاب».
- New rows if accepted: corner relief (U6), feature control frame «کادر رواداری» (U3).
- `peak-to-peak deviation` divides by the field at the CENTRE (also ch. 20); main:16, ch. 26 and the program divide by the MEAN field. The numbers hardly differ, but one definition is needed: coordinator.

## Print

Printed page = image number minus 1.

- Signs in tables 51.5 and 51.8 and all ± are on the right side; ranges such as «$-12$ تا $-8$» read correctly from the right; captions 51.6 and 51.8 (right/left) and 51.12 (top/bottom) agree with the pictures.
- p. 34, table 51.11: last row «۵۵ تا ۳۰۲» in Persian digits below Latin ones.
- p. 21, figure 51.8: the gap is labelled «فاصله», the formula calls it $d$: write $d$.
- p. 28 and 30: a fifth or more of the page is empty before table 51.7 and around figure 51.12; p. 14 the same before table 51.3.
- p. 26, figure 51.10: the axis says «نصف رواداری», the caption «حد نقشه»: one word (M7). The curve has visible corners: more points.
- p. 14, equation 51.6: "length error" is English inside the formula and no sentence translates it: put $\Delta L_{\text{sum}}$, or say it before the formula.
- p. 18, 26: a Latin citation broken over two lines prints its bracket and full stop out of order. Not special to this chapter.

## New recurring faults, for all writers

1. A story set that was constrained (total forced to be right) is not "a little better than usual": say what was forced.
2. A tolerance (full width) and a limit (±, half) differ by two: every rule "one tenth of" says of which.
3. An error is made smaller, not «دقیق‌تر».
4. An advantage that shrinks does not «می‌رسد به»: say "only 11 per cent is left", and of what.
5. A step that measures or tries a part asks what the part is: a strong magnet does not go near steel instruments.
6. One requirement of one part has one value in the whole chapter (0.28 and 0.10).
7. "The workshop series B chooses": object without «را» and subject side by side; name the person first.

**For `picture-words.yml`** (run on the whole book first): «دقیق‌تر کردن (?:یک )?خطا» → «کم کردن خطا»; «حفره راه می‌دهد» → «مکعب وارد حفره می‌شود»; «سوراخ آزادکننده» → the chosen term; «توزیع طبیعی» → «توزیع گاوسی»; «جذر میانگین» → «ریشه میانگین»; «سیم‌پیچ‌?(?:های)? محافظ» → «سیم‌پیچ پوششی»; «نیوتون» → «نیوتن».

## Not checked

- No source was opened: M4 (what the ten-to-one rule divides), M16 (finding of the paper), U4 (American rule) rest on the text and the bib notes.
- Numbers were not recalculated, except those named here (W2, W3, W5, M3, z:94). For W1 `holders.py` was read, not run.
- The safety additions in M13 to M15 are from memory and need the expert.
- Other chapters were searched for words, not read. The last page of references and the web edition were not looked at.
