# Chapter 53, language review

Read: main file, all 13 parts, the words in `diagrams/ch53-*.tex`, pages p08 to p47 of the print. Files are named by their letter (`j:62` = `chapters/53/_53-j-answer.qmd` line 62; `main` = the chapter file; `z` = closing).
Counts: **WRONG 11, MISLEADING 17, UNCLEAR 17, WISH 6** (51 rows). `check_terms.py 53` reports 0 key sentences; none of the faults below is in its lists.

Short answers to the special questions:

1. **Words.** «سختی», «استحکام», «تنش», «پیش‌بار», «ضریب اطمینان», «بسامد طبیعی», «میرایی» have one meaning, as in 5, 23, 30 and 50. Not yet settled: «پایه» (five things, M1), «تخت / تخته» (M2), «سر» (head and end, M3), «تکان / حرکت / جابه‌جایی» (one quantity, U1), «خیز» for a compressed rubber (U2), «ازدیاد طول نسبی» for «کرنش» (U3), «تشدید» without its kind (M4). «میز» and «قاب» are clean.
2. **Answer against question: nearly.** The place of the head needs "mean during the pulse" and "along the gradient" (M5). The 36 µm is the amplitude of the DIFFERENCE, but the text calls it the amplitude of the wave (M6). «۱۵ و ۴۵ برابر» belong to 50 Hz, not to "this limit" of the question (M7).
3. **Comparisons:** M7, M8, M9, W8. «یک‌سی‌وسوم» itself is clear (stress against strength of the skin).
4. **Persons:** no sentence permits use of the table. But the final answer in bold reads as a promise (W1); one row speaks of a "defect in children" (W3); «صدا» can be read as hearing protection (M10); one more in M11.
5. **Title: not good.** The bore is not designed here, «ارتعاش» is «لرزش» in the whole text, and bolt and bench stand are missing. Proposal: «تخت بیمار و پایه آهنربا: نیرو، خمش و لرزش» (also `outline/chapters.yml:645`).
6. **Print:** right / middle / left of all captions agree with the pages. Faults in the last section.

## WRONG

**W1** j:62, the final answer, in bold. Now: «تخته محکم نمی‌شکند، ولی می‌لرزد.» Problem: "a strong board does not break" is a promise about something that carries a person; the chapter calculates only one stress. It is also a garden path («محکم» as adverb). Corrected: «**تنش محاسبه‌شده کم است، ولی تخته می‌لرزد.**»

**W2** j:69. Now: «پس میراگر هم راهی است، ولی کوتاه‌تر از راه سختی.» Problem: a shorter way is the easier, better one: the opposite is meant. Corrected: «پس افزودن میراگر هم اختلاف را کم می‌کند، ولی کمتر از افزایش سختی.»

**W3** j:70. Now: «در بررسی ۴۸۴ مجموعه داده کودکان، عیب در کودکان سبک‌تر بیشتر دیده شد». Problem: a defect in the children. Corrected: «در بررسی ۴۸۴ مجموعه داده از ۲۳۱ کودک، آرتیفکت ناشی از لرزش در تصویرهای کودکان سبک‌تر بیشتر دیده شد» (231 is from the note in `refs.bib`). Also g:34 «عیب گزارش‌شده» → «آرتیفکت گزارش‌شده».

**W4** e:27. Now: «@fig-ch53-rule را از چپ به راست بخوانید. از ۱۱ به ۵۰ هرتز رسیدن یعنی کم کردن خیز از ۲٫۶ میلی‌متر به کمتر از ۰٫۲ میلی‌متر.» Problem: the sag axis grows to the right, so going from 11 to 50 Hz is a move from right to left. And 0.2 stands beside «حدود یک‌دهم» in the caption: $2.64\times(10.9/50)^2=0.125$. Corrected: «در @fig-ch53-rule از راست به چپ بروید: خیز کم و بسامد زیاد می‌شود. برای رسیدن از ۱۱ به ۵۰ هرتز، خیز باید از ۲٫۶ به حدود ۰٫۱۳ میلی‌متر برسد.»

**W5** a:13. Now: «فهرست زهره سه ردیف دیگر هم دارد: بار نامساعد، یک خطا، و جابه‌جایی.» Problem: the table has four more rows, two of them faults; «جابه‌جایی» is displacement everywhere else. Corrected: «فهرست زهره چهار ردیف دیگر هم دارد: یک بار نامساعد، دو خطا و حمل آهنربا.»

**W6** j:46, caption. Now: «سه ردیف میانی هر دو را برآورده می‌کنند.» Problem: the table has six rows; the ones that meet both limits are the second to fourth. Corrected: «ردیف‌های ۲۵، ۳۵ و ۵۰ هر دو حد را برآورده می‌کنند.»

**W7** i:50, heading. Now: «تخت برعکس است» = "the bed is upside down". Corrected: «بسامد تخت دو حد دارد».

**W8** k:45, key idea. Now: «وزن معلوم سختی را می‌دهد و آزمون چکش سختی و جرم را با هم.» Problem: reads as if the hammer test gave both values; it gives only their ratio (self-test 3 depends on this). Corrected: «از خیز زیر وزن معلوم، سختی به دست می‌آید و از بسامد آزمون چکش، فقط نسبت سختی به جرم.»

**W9** f:32. Now: «فاز مشترک سر در اندازه تصویر بی‌اثر است.» Problem: «اندازه تصویر» is its size (listed fault). Corrected: «اگر فاز همه سر به یک اندازه تغییر کند، تصویر اندازه عوض نمی‌شود.»

**W10** d:22, heading. Now: «چرا تخته را توخالی یا سبک‌مغز می‌سازیم». Problem: «سبک‌مغز» is an insult (feeble-minded); the board is not hollow either. Corrected: «چرا میان دو رویه هسته‌ای سبک می‌گذاریم».

**W11** a:7, a:9, a:63, z:177, z:211 and `ch53-path.tex`. «پیچه», «پیچه‌های دو سر». Problem: chapter 22 never uses «پیچه»; settled are «سیم‌پیچ» and «سیم‌پیچ‌های انتهایی» (`decisions.md`: not «دو سر»). Corrected a:7: «نیروی میان سیم‌پیچ‌های آهنربا … سیم‌پیچ‌های انتهایی یکدیگر را به سوی هم می‌کشند». Also the heading a:5 «نیروی بزرگ‌تر به زمین نمی‌رسد» is false as a general sentence → «نیروی سیم‌پیچ‌ها درون جرم سرد بسته می‌شود».

## MISLEADING

**M1** «پایه» is (1) the two supports of the board, (2) the feet of the cryostat (a:3), (3) the foot under any machine (i), (4) the bench stand (g:28, k), (5) the foot of the dial gauge (k:36, z:89). k:36 has three of them in two sentences. Chapters 22, 23, 25 have «تکیه‌گاه» for (1), as a:3 and the path figure do. Proposal: «تکیه‌گاه» wherever the board or a beam rests on something, «پایه» for the stand and the feet. At least: main:3 «روی دو تکیه‌گاه است», the list in main, c:3 (already so), d table, g:43 «فاصله دو تکیه‌گاه», h:36 to h:46, j. k:36: «بسامد کمتر از انتظار می‌تواند نشانه نرمی پای میز آزمون باشد. اگر خیز را نسبت به خود سازه بسنجیم، این نرمی دیده نمی‌شود. پس نگه‌دارنده ساعت اندازه‌گیر را روی کف بگذارید، نه روی تیر.»

**M2** «تخت» (whole table) and «تخته» (board) differ by one letter and are never separated. The axis of `ch53-sense` says «بسامد طبیعی تخت», its caption «تخته»; j:15 «تخت سخت». Corrected, main:3 after the first sentence: «تخته صفحه‌ای است که شخص روی آن دراز می‌کشد؛ تخت، همه دستگاه زیر شخص است، با تکیه‌گاه‌ها، غلتک‌ها و ترمز.» Then in j and in the figure «تخته».

**M3** «سر» is the head in this chapter (listed rule), but also the end of something: main:3 «دو سر آن», d:3 «دو سر آن را روی دو کتاب», d:58 «یک سر گیردار، بار $F$ در سر آزاد», g:34 «تخته‌ای که دو سر آن روی پایه است و شخصی را …», j:31 «دو سر آن», m:13 «سر دیگر تخته», z:60 and z:105 «هر سر». Corrected: «انتها»: «یک انتها گیردار، بار $F$ در انتهای آزاد»; z:60 «سختی تکیه‌گاه هر انتها».

**M4** «تشدید». In main:31, e:35, g:34 it is mechanical, in an MRI book without its kind. e:35 → «در تختی واقعی **تشدید مکانیکی** دیدند، میان ۲۰ و ۲۵ هرتز (در این فصل «تشدید» همیشه مکانیکی است، نه تشدید مغناطیسی)». m:19, title of the example: «پنکه‌ای که پایه آن تشدید می‌کند» reads "a fan whose support intensifies" → «پنکه‌ای که از بسامد طبیعی پایه خود می‌گذرد».

**M5** main:11, f:12. The place of the head: which place, and in which direction? Only the mean place during each pulse, and only along the gradient, makes phase; the vertical sag of 7.6 mm must not be compared silently with it. Corrected, main, after the question: «جای سر در یک پالس یعنی میانگین جای آن در مدت پالس، در راستای گرادیان.» f:12: «اگر میانگین جای آن در پالس دوم، در راستای گرادیان، به اندازه $D$ با پالس نخست فرق داشته باشد». The same in j:62 and z:87 (summary table: «$D$ اختلاف میانگین جا در راستای گرادیان»).

**M6** f:40 to f:50, j:21, j:62. The 36 µm is the amplitude of the pattern of $D$ (the axis of the figure says so: difference of place), but the text calls it «دامنه موج» and «دامنه لرزش». A wave whose tissue swings by ±36 µm can give a $D$ up to twice that, or zero. The laser value of 500 µm beside it is a displacement, again another quantity. Corrected f:42: «اگر $D$ در طول موج سینوسی و با دامنه $A$ تغییر کند، در فاصله $a=2$ میلی‌متر حداکثر $2\pi Aa/\lambda$ عوض می‌شود»; f:50: «و حدود ۳۶ میکرومتر برای دامنه اختلاف جا در طول موج، در یک برانگیزش. حد دوم فقط مرتبه بزرگی را می‌دهد، چون فرض می‌کند دامنه این اختلاف در مغز با اختلاف جای سر برابر است.» After the laser value add: «این عدد خود جابه‌جایی است، نه اختلاف میانگین آن در دو پالس.» Heading f:40 → «دامنه مجاز اختلاف جا». Factor "twice" is my reasoning, for the expert to confirm.

**M7** j:62, g:41. «سختی … ۱۵ برابر … ۴۵ برابر»: stiffness of what, against what? Bending stiffness of the board, against Zohreh's first board on two supports. The question asks "how many times to reach this limit" (micrometres), the answer gives the factor for 50 Hz. Corrected j:62: «آنچه باید عوض شود سختی است. برای آنکه اختلاف جا کم بماند، بسامد طبیعی باید دست‌کم ۵۰ هرتز باشد. برای این هدف، سختی تخته و تکیه‌گاه آن با هم باید نسبت به طرح نخست ۱۵ برابر شود، اگر شخص ۷۵ کیلوگرم باشد، و ۴۵ برابر، اگر ۲۵۰ کیلوگرم باشد.»

**M8** e:27 against g:41. «بیش از ۲۰ برابر» and «۱۵ برابر» are both for 75 kg and 50 Hz. The reason (mass spread evenly; or head in the middle and legs outside) is never put beside the two numbers. Add in g:41: «در @sec-ch53-e-sag بیش از ۲۰ برابر به دست آمد، چون آنجا همه جرم شخص را روی دهانه پخش کرده بودیم.»

**M9** g:27. Now: «سیگنال به نوفه تا ۸۹ درصد کم شد». "By" or "to"? The same sentence was corrected in chapter 50 (M5 there). Corrected: «در بدترین حالت ۸۹ درصد سیگنال به نوفه از دست رفت، یعنی ۱۱ درصد آن ماند». After «گرم شدن دیده نشد» add: «این نتیجه فقط برای همان تخت و همان توالی‌ها است.»

**M10** i:52, j:35, j:48, table j:37, z:87, z:109. «جدا کردن شخص از این صدا», «انتقال لرزش صدا», «نوار ۴۰۰ صدا را تقویت می‌کند». The strip changes only the vibration that reaches the head through the board; read alone it promises less noise at the ear. Corrected: «لرزش سیم‌پیچ گرادیان» instead of «صدا» (column: «انتقال لرزش ۸۳۳ تا ۱۳۰۰ هرتز، بدترین»), and once in i:52: «این حد فقط درباره لرزشی است که از راه تخته می‌رسد. صدای هوا را کم نمی‌کند و جای محافظ گوش را نمی‌گیرد.»

**M11** m:10, m:13. «$26.6$ مگاپاسکال، کمتر از ۷۷» for a person sitting on the end is read as "allowed". Add to the result: «این مقایسه فقط درباره گسیختن رویه است و نشان نمی‌دهد که نشستن روی تخته بی‌خطر است.» Also «از جای بد بار» → «از جای نامساعد بار».

**M12** j:64. Now: «این پاسخ با هر چهار نشانه گزارش‌ها سازگار است. … نشانه چپ–راست، دلیل نوار مایل است.» The fourth clue is not explained: it is used as a reason for the design. And «تخت‌ها هم نشکسته بودند» was not said in the scene («بار خود را بی‌هیچ مشکلی تحمل می‌کرد»). Corrected: «این پاسخ با سه نشانه سازگار است. … آن تخت‌ها هم بار خود را تحمل می‌کردند. نشانه چهارم، راستای چپ–راست، را مدل ما توضیح نمی‌دهد؛ فقط به همین دلیل نوارها را مایل گذاشته‌ایم تا تخته را در راستای پهلو هم نگه دارند.»

**M13** j:16 against j:21. «به ۹ برابر جابه‌جایی پایه می‌رسد», then «بدترین نسبت به ۱۱٫۴ می‌رسد». The reader sees two maxima for one thing. Add in j:21: «این عدد از ۹ در منحنی بیشتر است، چون منحنی برای یک نوسانگر ساده است و وسط تخته بیش از میانگین تخته جابه‌جا می‌شود» (the writer confirms the cause with the program). The caption j:11 «در بلندترین بخش منحنی است» is false near 17 Hz, where the drawn curve falls to 0.4 → «در بخشی است که منحنی به بیشترین مقدار خود می‌رسد».

**M14** j:1, heading. Now: «تخته‌ای که سر را بی‌حرکت نگه می‌دارد». False (the head moves with the support, j:15) and it sounds like a head clamp. Corrected: «پاسخ: تخته روی نوار کشسان».

**M15** e:45, key idea; axis of `ch53-rule`; z:32. «خیز زیر وزن خود»: the board's own weight gives the empty board. Corrected: «خیز تخته زیر وزن خود و شخص، بسامد طبیعی را می‌دهد»; axis «خیز زیر وزن تخته و شخص».

**M16** j:62. Now: «جرم بیشتر وضع را بدتر می‌کند.» Too strong beside j:70 (lighter children more often affected) and z:8 («گاهی»). Corrected: «جرم بیشتر بسامد را پایین می‌آورد و از هدف دورتر می‌کند.»

**M17** Symbols with two or more meanings and no warning: $M$ = magnetization (b), bending moment (d), mass matrix (h:20), and both of the first two in the summary table z:17 and z:21; $T$ = torque (c:42) and transmissibility (i); $k$ = stiffness, k-space, wave number (z:128); $G$ = gradient and shear modulus (z:140); $S$ = N, but «سختی برشی» although a:25 defines «سختی» as force over displacement (so is «سختی خمشی», N m²). Add at d:20: «در این درس $M$ گشتاور خمشی است، نه مغناطش. سختی خمشی $EI$ ویژگی مقطع است و یکای آن نیوتن‌مترمربع است؛ سختی خود تخته به طول آن هم بستگی دارد.» At i:14: «$T$ در اینجا گشتاور آچار نیست.» Under the summary table: «$M$ در سطر نخست گشتاور خمشی و در سطر نیرو بر آهن مغناطش است.»

## UNCLEAR

**U1** main:15, j:3, j:5, j:57, j:58, z:3. «تکان», «حرکت» and «جابه‌جایی» of the support are one quantity. Use «جابه‌جایی»: j:3 «وقتی تکیه‌گاه جابه‌جا می‌شود», j:5 «از جابه‌جایی تکیه‌گاه تا فاز», j:58 «بیشترین جابه‌جایی تکیه‌گاه که هنوز در حد است». «تکان خوردن» stays for the water (k:34) and the gel.

**U2** i:28, i:30, i:42, z:85. «خیز لاستیک», «خیز فنر»: a compressed rubber has no «خیز» (glossary: beam or board). → «فشردگی لاستیک زیر وزن دستگاه», «کوتاه شدن فنر». i:28 «فشردگی لاستیک در @eq-ch53-rule همان $u$ است».

**U3** d:11. «ازدیاد طول نسبی» is «کرنش», taught in chapters 23 and 50. → «کرنش آن، یعنی ازدیاد طول نسبی، $y/R$ است.»

**U4** z:7, z:97 and g:7, g:47, j:27. «استحکام در خیز و بسامد نیست؛ مدول یانگ، شکل و پایه هست»: "strength is not in the sag". → «خیز و بسامد به استحکام بستگی ندارند؛ به مدول یانگ، شکل و تکیه‌گاه بستگی دارند». Same verb in the key idea g:47: «و به استحکام بستگی ندارد».

**U5** z:9 to z:11, table of beliefs: right-hand cells without verb. → z:9 «فقط لرزش‌هایی را کم می‌کند که بسامد آن‌ها بیش از $\sqrt2$ برابر بسامد طبیعی باشد»; z:10 «ضریب فقط درباره گسیختن همان قطعه زیر همان بار نوشته‌شده است»; z:11 «ریز کردن مش نشان نمی‌دهد که تکیه‌گاه یا بار نادرست وارد شده است».

**U6** f:23. «نسخه‌ای جابه‌جا از سر», «نسخه ۵ درصدی»: the term is «شبح» (ch. 13, 20), and 5 per cent of what? → «شبح سر با دامنه $\sin(\varphi/2)$ برابر دامنه تصویر اصلی ظاهر می‌شود. برای شبحی با دامنه ۵ درصد تصویر اصلی، …»

**U7** k:21 to k:26. Column «اگر نشد» mixes causes and actions, and «پایه لق پیش از هر آزمون» has no verb. Rename the column «اگر نتیجه دیگری بود»; row 1 «لقی را پیش از هر آزمون برطرف کنید»; row 6 «واهلش در قطعه پلاستیکی» → «واهلش تنش در قطعه پلاستیکی» («واهلش» alone is $T_1$, $T_2$). Row 5 «گام ۲ را تکرار کنید»: say that the magnet must be taken off first, or change the action.

**U8** k:40. «این فهرست کامل نیست.» There is no list in the box. → «این چند جمله برای انجام این کار کافی نیست.» Also «هدایت‌کننده» → «ریل راهنما».

**U9** d:25, d:30, k:7, m:15 «میلی‌متر به نمای ۴»: a unit nobody reads. → `$8100\ \mathrm{mm^4}$` and so on.

**U10** g:24, heading. «برندگان جدول، ممنوع‌های اتاق»: riddle; and carbon is not forbidden in the text. → «ماده‌های با مدول بزرگ، رسانا هستند».

**U11** g:33. «شکل نیرومندتر از ماده است»: in a chapter on strength. → «تغییر شکل مقطع بیش از تغییر ماده اثر دارد». Heading g:30 «شکل» → «شکل مقطع». g:34 «از یک تخت ضعیف نبوده است» → «ویژه یک تخت نبوده است» (one table supports only «شاید»).

**U12** b:10, heading. «میدان نمی‌کشد؛ تغییر میدان می‌کشد»: «تغییر» reads as change in time. → «نیرو از شیب میدان می‌آید، نه از خود میدان». b:42 «این عددها کمترین برآورد هستند» → «نیروی واقعی بر بسیاری از قطعه‌ها از این عددها بیشتر است».

**U13** c:23 «هر بار که شخصی دراز می‌کشد … بار بیرونی»; i:3 «هر دو بار «لرزه‌گیر» گذاشته بودند». «بار» is load here. → «هر دفعه». c:7 «قطعه‌های میان آن» → «قطعه‌های میان سر پیچ و مهره».

**U14** j:48. «نوار ۱۲ … نوار ۴۰۰»: bare numbers as names. → «نوار با سختی ۱۲ مگانیوتن بر متر مربع … با سختی ۴۰۰». j:54 «خمش سراسری ناچیز» in a row of ratios → «محاسبه نشد؛ خمش سراسری ناچیز است».

**U15** f:56. «لرزش‌های با بسامد کمتر از $1/\delta$ خطرناک‌ترند»: danger is a word of safety. → «اختلاف بزرگ‌تری می‌سازند».

**U16** main:33. «هیچ تخت، قاب یا پایه‌ای که بر پایه این فصل ساخته شود»: «پایه» twice, two meanings, in the most important sentence. → «هیچ تخت، قاب یا پایه‌ای که با محاسبه‌های این فصل ساخته شود نباید زیر یک انسان قرار گیرد.» Also z:217 «مبنای ساخت چیزی زیر یک انسان» → «مبنای ساخت چیزی باشد که انسان روی آن قرار می‌گیرد».

**U17** z:107. «۳ دهانه ۴۰ و ۴ دهانه ۶۰ هرتز می‌دهد»: numbers run into each other. → «با لغزش هسته، بسامد برای ۳ دهانه ۴۰ هرتز و برای ۴ دهانه ۶۰ هرتز است.»

## WISH

**S1** a:38, caption: «خود بند ۹٫۸ و اصلاحیه‌های بعدی آن را نتوانستیم بخوانیم» is a note on reading: move it to z:179; keep «ویرایش جاری ۳٫۲ است؛ طراح باید متن جاری را به کار ببرد».
**S2** g:47 «ماده بهتر» → «هیچ یک از ماده‌های جدول … را دو برابر نمی‌کند». g:3 «۳٫۶ برابر است» → «۳٫۶ برابر شیشه است».
**S3** i:48 «پس شرط به ظاهر ساده‌ای بر شتاب» → «پس یک حد ثابت برای شتاب، در بسامدهای مختلف جابه‌جایی‌های بسیار متفاوتی را می‌پذیرد».
**S4** m:33 «$\gamma G\delta$ را با نسبت $G\delta$ تصحیح کنید» → «در نسبت $G\delta$ جدید به قدیم ضرب کنید».
**S5** j:31 «در راستای بالا» → «در راستای قائم». f:10, heading → «فاز با اختلاف جای بافت متناسب است».
**S6** h:5 to h:34 «تکه», figure axis «تعداد اجزا»: one word, or say once «تکه‌ها همان اجزا هستند».

## Words settled here (addition to the table of chapter 50)

| Concept | Write | Not |
|---|---|---|
| patient table / board | تخت / تخته | تخت for the board |
| support of a beam or board | تکیه‌گاه | پایه |
| stand, foot of a machine | پایه | |
| vibration (what is felt or measured) | لرزش | ارتعاش, except the fixed term «مد ارتعاش» |
| free motion of a mass on a spring | نوسان | |
| change of place, in micrometres | جابه‌جایی | تکان، حرکت |
| transport of the magnet | حمل | جابه‌جایی |
| compression of rubber or spring | فشردگی | خیز |
| resonance of a structure | تشدید مکانیکی | «تشدید می‌کند» as a verb |
| safety factor | ضریب اطمینان | ضریب ایمنی: chapter 25 has it 5 times (b:64, c:33, e:50, z:27, z:48) |

## Glossary changes

- `fatigue`: «ترک خوردن قطعه پس از تکرار باری که یک بار آن بی‌خطر است» («بار» twice with two meanings, and «بی‌خطر»). → «رشد ترک در قطعه بر اثر تکرار تنشی که یک دفعه آن قطعه را نمی‌شکند.»
- `transmissibility`: «پایه آن» → «تکیه‌گاه آن», if M1 is accepted.
- `neutral layer` / «لایه خنثی»: taught in bold in d:7, no row. New: «لایه‌ای از تیر که در خمش طول آن تغییر نمی‌کند.», 53. The definition of `second moment of area` can then use it.

## Print faults

Printed page numbers (image number minus 1).

- p. 40: «تمرین 53.3. ۰٫۳ کمتر از …»: the label and the first number meet («53.3. ۰٫۳»). Begin z:99 with a word: «میدان ۰٫۳ تسلا کمتر از ۰٫۷۲ است، پس گلوله اشباع نشده است.»
- p. 18 and 19: the self-test box is split, question 3 stands alone on the next page.
- p. 33, table 53.11: the narrow last column breaks «خمش سراسری ناچیز» into three lines; give it more width.
- p. 43, table 53.15: «1.15، برشی» breaks after the comma: write `1.15` and put «برشی» in the caption.
- p. 20, figure 53.7: label «با ۲۵۰» has no unit → «تخته با ۲۵۰ کیلوگرم».
- p. 23, figure 53.8: axis «اختلاف جای دو پالس» (pulses have no place) → «اختلاف جای بافت در دو پالس»; labels «دامنه 36» and «اختلاف 7.3» have no unit.
- p. 29, figure 53.11: the lower curve has only «0.05» → «نسبت میرایی $0.05$».
- p. 41 and 42: lines with formulas are stretched (derivation 1, step 2; factor 1.13): set them as displays.
- p. 8 and p. 30 end with much empty space.
- No reversed sign was found; «$-80$ دسی‌بل» is right.

## New recurring faults, for all writers

1. "The strong board does not break" in an answer about something that carries a person is a promise: name the calculated quantity.
2. A remedy called «راه کوتاه‌تر» sounds better, not weaker.
3. «عیب در کودکان»: the artefact is in the image, never in the person.
4. Figures with an axis that grows to the right: check "read from the left" against the direction in which the text argues.
5. A factor («۱۵ برابر») names the quantity, the starting design and the goal.
6. "Middle rows" of a table: name the rows by their value.
7. A clue that only motivates the design is not a clue that the answer explains.
8. The amplitude of a motion and the amplitude of its difference between two moments are two quantities.

**For `picture-words.yml`** (run on the whole book first): «سبک‌مغز» → «با هسته سبک»; «پیچه(?:‌های)?» → «سیم‌پیچ»; «عیب در کودکان» → «آرتیفکت در تصویر کودکان»; «نسخه‌ای جابه‌جا» → «شبح»; «به نمای ۴ است» after a unit → $\mathrm{mm^4}$; «پایه … تشدید می‌کند» → «از بسامد طبیعی می‌گذرد»; «شکل نیرومندتر» → «اثر شکل مقطع بیشتر است».

## Not checked

- No source was opened; W3 and M9 rest on the notes in `references/refs.bib`.
- Physics and numbers were not recalculated, except the ratios in W4 and M8. M6 (factor two) and the cause in M13 need the expert or the writer.
- Other chapters were searched for words, not read. References to other chapters print as `?@sec-…`; not counted. The web edition was not seen. The reference list was only glanced at.
