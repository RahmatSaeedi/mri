# Chapter 47: language review

Read: the main file, all 14 lesson files, the words in `diagrams/ch47-*.tex`, contact sheets of all printed pages, 15 pages at reading size. Compared with `companion/ch47/expected/`, `learned.py`, `net.py`, `test_ch47.py` where a sentence depends on what the program did, and with the term tables of 44, 46 and 59. Places: letter of the file and line (`j:36` = `_47-j-answer.qmd` line 36; `main` = chapter file; `z` = closing).

**Counts:** WRONG 9, MISLEADING 20, UNCLEAR 18, WISH 6 (53 rows). Then: the eight special questions, terms (binding for 48, 49, 72, 75, 77), glossary csv, print, recurring faults, word patterns.

Numbers in the corrected texts are printed ones or come from `expected/`; where a new run is needed it is said.

## WRONG

**W1** j:36, with j:34, z:7. Now: «اگر به جای تصویر $D$ نقشه درست پرتقال را بگذاریم، عددهای ۴ و ۹ به ۲۴ و ۱۴ می‌رسند، و ۳۳۲ … ۲۲۰ می‌شود. نشانه خوبی است، نه حکم.» Problem: the fourth number of the comparison is left out. In `expected/j_answer.txt` the 86 becomes **18** (C, true orange, as deep as in the story). So for $C$ it is then 24 of 400 with a pip against 18 of 400 without: no evidence in either direction. «هر دو تصویر … به یک سو اشاره می‌کنند» depends on the assumed object; only $D$ keeps its direction (14 against 261). Paste, for the paragraph from «پس هر دو تصویر»:
«با این جسم آزمون، عمق در هر دو تصویر با نبودن دانه سازگارتر است. ولی این شاهد محکم نیست. هر دو عمق از یک پرونده آمده‌اند و مستقل نیستند، و جسم آزمون فرضی است. پس از پایان کار، نیلوفر همین آزمون را با نقشه درست پرتقال تکرار کرد. در $D$ نتیجه همان ماند: عمق $-0.016$ یا کمتر، با دانه در ۱۴ پرونده و بدون دانه در ۲۶۱ پرونده. در $C$ شاهد از میان رفت: عمق $0.124$ یا کمتر با دانه در ۲۴ پرونده، و $0.124$ یا بیشتر بدون دانه در ۱۸ پرونده. پس این پرونده به تنهایی پرسش را با اطمینان جواب نمی‌دهد.»
Delete the bold «احتمالاً دانه‌ای نیست». z:7: see M20.

**W2** j:40 to j:51, j:59, z:7. Now: table 47.16 with «جسم: نقشه پرتقال», then «آزمونی که بدون دیدن پرتقال جواب را معلوم کرد». Problem: the lesson begins «مریم و هادی نقشه پرتقال را ندارند», and the bold question asks for a test without seeing the orange. The test that decides (48 lines) uses Niloofar's map (`mm.data(f)` in `j_answer`). The answer contradicts the question. Correction: let the program run the table for the object that Maryam has (picture $D$ of the 12-spoke file, as in table 47.15); caption «… جسم: تصویر $D$ پرونده ۱۲ خطی، بدون دانه و با دانه افزوده.» If the table stays as it is, paste in j:40: «این جدول را نیلوفر حساب کرده است، چون نقشه پرتقال را دارد. مریم فقط دو سطر آخر را لازم دارد: با ۴۸ خط، عمق $A$ با دانه و بدون دانه حدود هفت انحراف معیار فاصله دارد»; and j:59 must not say «بدون دیدن پرتقال» of this part.

**W3** h:52. Now: «ولی نشان می‌دهد دو شرط بالا **لازم**‌اند و کافی نیستند.» Problem: (1) one failed training cannot show that a condition is necessary; (2) it does not show «کافی نیستند» either, because condition 1 was not fulfilled: the four sets record 1726 of 2304 directions (75 per cent, h:39). A quarter is never recorded. Paste: «این نتیجه مقاله‌ها را رد نمی‌کند. آنجا شبکه عصبی بزرگ‌تر، چند گیرنده و نمونه‌های بیشتری در کار است. در آزمایش ما شرط اول هم کامل برقرار نبود: ۲۵ درصد راستاها در هیچ پرونده‌ای ثبت نشده بود. پس فقط می‌گوییم این شبکه عصبی کوچک با این پرونده‌ها موفق نشد. دو شرط بالا هم وعده موفقیت نیستند؛ مفید بودن روش را باید آزمود، …»

**W4** d:52 (key idea) against d:19 and table 47.5. Now: «هر لایه جمع وزن‌دار همسایه‌هاست و سپس صفر کردن حاصل‌های منفی.» Problem: the last layer has no zeroing (`net.py`: "except in the last layer"), and the second layer of the hand example (times $-0.5$, added to the row) has none either. With zeroing the network could only brighten. Paste d:52: «هر لایه، جز لایه آخر، دو کار انجام می‌دهد: جمع وزن‌دار همسایه‌ها و سپس صفر کردن حاصل‌های منفی. لایه آخر فقط جمع وزن‌دار است. آموزش هزاران وزن را با همان روش «حدس، خطا، شیب، تغییر» تنظیم می‌کند. پس از آموزش، وزن‌ها ثابت‌اند و هر پرونده تازه با همان وزن‌ها حساب می‌شود.» Add to d:19: «در لایه آخر حاصل منفی صفر نمی‌شود، چون تغییر تصویر باید بتواند منفی هم باشد.»

**W5** f:12. Now: «هر بار فقط یک چیز را عوض کردیم.» Problem: the last row changes two things (contrast and noise). Paste: «در هر ردیف فقط یک چیز عوض شده است، جز ردیف آخر که در آن کنتراست و نوفه با هم عوض شده‌اند.»

**W6** i:50. Now: «همان درصد، اگر نمونه‌برداری کامل بود | 5٪». Problem: «نمونه‌برداری کامل» in this book is a full measurement of $k$-space (101 lines). Meant is: if the 40 pictures were drawn from the right distribution ($2/41$). Paste: «همان درصد، اگر توزیع ۴۰ تصویر درست بود».

**W7** i:56. Now: «عیب از خود ایده نیست. وقتی به جای $G$ حذف‌گری گذاشتیم که توزیع تصویرها را دقیق می‌داند، همین برنامه میانگین و پراکندگی درست را داد.» Problem: read as a test with oranges. The test (`test_several_pictures…`) uses independent Gaussian pixels, not oranges. It checks the program, not the method for pictures; «$G$ … ناقص یاد گرفته است» is a probable cause, not a shown one. Paste: «آیا خود برنامه غلط است؟ آن را با مسئله‌ای ساده آزمودیم که جواب آن از رابطه‌ای بسته معلوم است: پیکسل‌هایی مستقل با توزیع گاوسی. آنجا میانگین و پراکندگی درست بود. پس علت محتمل، خود $G$ است: شبکه عصبی کوچکی که توزیع پرتقال‌ها را ناقص تقریب می‌زند. این را با شبکه عصبی بزرگ‌تر نیازموده‌ایم.»

**W8** z:135. Now: «شرط دوم در مرحله ۳ پنهان است: جمع فقط روی نمونه‌هایی است که **گاهی** کنار گذاشته شده‌اند.» Problem: this is the FIRST condition of h:32; the second (noise) is the one used openly in step 3. Paste: «شرط اول درس @sec-ch47-h-hidden هم اینجا دیده می‌شود: میانگین فقط روی نمونه‌هایی گرفته می‌شود که در بعضی پرونده‌ها ثبت و کنار گذاشته شده‌اند.»

**W9** j:57, z:74 (1). Now: «اگر دانه‌ای بود، همان تصویر را می‌داد و غلط بود»؛ «$D$ در هر دو حالت همان تصویر را می‌دهد». Problem: j:34 has just used the fact that $D$ does NOT give the same picture (depth $-0.020$ without, $+0.004$ with a pip). Paste j:57: «اگر دانه‌ای بود، $D$ باز هم آن را نشان نمی‌داد.» z:74: «(۱) $D$ در هیچ پرونده‌ای دانه موجود را نشان نداد. پس ندیدن دانه در آن، چه درست باشد چه نه، چیزی را معلوم نمی‌کند.»

## MISLEADING

**M1** «لایه» has two meanings: c:33 (heading), c:48 «شبکه‌ای که هر لایه آن یک دور است», and in d «چهار لایه» inside each round. The reader of d:34 must think that four layers are four rounds (there are four of both). The definition came from the table of 46; I replace it. Paste c:33: «شبکه بازشده: چهار دور پشت سر هم»; c:48: «به چنین برنامه‌ای **شبکه بازشده** ([unrolled network]{.ltr}) می‌گویند: محاسبه‌ای با تعداد ثابتی دور، که وزن‌های گام شبکه عصبی و عددهای گام داده آن برای تصویر آخر آموزش دیده‌اند.» d:34: «شبکه عصبی $\mathcal N$ چهار لایه دارد. این چهار لایه در هر یک از چهار دور یک بار اجرا می‌شوند.»

**M2** «الگو» has three meanings: pattern of a singular direction (b:10 to b:15), set of weights of a layer (d:34, d:59, z ex. 4), pattern of the spokes (f:51, z:16). Keep b. d:34: «هر لایه، جز آخری، به جای یک گروه وزن ۱۶ گروه وزن دارد و ۱۶ تصویر میانی می‌سازد. هر گروه را یک **هسته کانولوشن** می‌نامند.» d:59: «اگر به جای ۱۶ هسته ۳۲ هسته در هر لایه باشد …»; f:51, z:16: «آرایش خط‌ها».

**M3** f:46, table 47.8 and j:7. «باقی‌مانده ده برابر نوفه است» for a ratio of SQUARES: 10.6 means 3.3 times in size. Chapter 46 now has a name for it: «نسبت باقی‌مانده به نوفه» (46, lesson c). Use it in f:35, f:37, h, i:39, j:7, z:58. Paste f:46: «در ردیف آخر، نسبت باقی‌مانده به نوفه ۱۰٫۶ است، یعنی اندازه باقی‌مانده بیش از سه برابر نوفه است.» i:39: «نسبت باقی‌مانده به نوفه آن‌ها $1.04$ تا $1.10$ است.»

**M4** «نمونه» has four meanings: value in $k$-space; example (main:5 «تصویرهای نمونه»، «پرتقال نمونه»); one of several pictures (i:22, z ex. 6, figure 47.8 «نمونه ۱»، «پراکندگی ۴۰ نمونه»); one of a list (l:35). In a chapter about recorded samples only the first may stay. main:5: «برنامه‌ای که عددهای درون آن با تصویرهای آموزش تنظیم شده‌اند»، «۳۰۰۰ پرتقال برای آموزش»; i:22: «برنامه‌ای که به جای میانگین، یکی از تصویرهای ممکن را تصادفی و با احتمال درست انتخاب کند»; figure labels «تصویر ۱»، «تصویر ۲»، «پراکندگی ۴۰ تصویر»; ex. 6: «از ۱۰ تصویر تصادفی، احتمال اینکه همه یکی باشند چقدر است؟»

**M5** «تصویر کامل» has two meanings: the picture from complete data (a, e, h) and, as row label in figure 47.7, the WHOLE picture of $C$ and $D$ against its unrecorded part. $C$ is then labelled «complete». Label: «کل تصویر». For the first meaning the word of 46 is «تصویر مرجع»; h:1, main:19, main:28 and the map have a third and fourth name («بدون مرجع»، «بی مرجع کامل»). Define once in a:5: «سه **تصویر مرجع** ([ground truth]{.ltr}) داریم، یعنی تصویرهایی از داده کامل»; then «تصویر مرجع» everywhere.

**M6** b:39 (heading). Now: «دانه هنوز در داده هست». Read alone, in a chapter whose question is whether there is a pip, this is the answer «yes». Paste: «داده درباره یک دانه چه می‌گوید؟». b:15 and caption 47.4 must say that this is not the orange of the scene (the program put a pip into another segment): «برای این شکل، نیلوفر پرتقالی دیگر کشیده است که دانه‌ای در پره پایین دارد. این پرتقال، پرتقال پرونده نیست.» Same person, same angle: without this sentence the reader sees the solution on page 11.

**M7** j:13. Now: «پس دیدن دانه در $C$ تقریباً هیچ معنایی ندارد.» Half a page later the depth of the same dot is used as evidence. Paste: «پس اینکه در $C$ نقطه‌ای شبیه دانه دیده می‌شود، به تنهایی نشانه بودن دانه نیست: $C$ بدون دانه هم در بیشتر پرونده‌ها چنین نقطه‌ای می‌سازد.»

**M8** main:3, main:9, z:183. «نوفه انتخاب نشده است» promises that nothing was selected. Selected were: the place of the circle (deepest dot of $C$), the depth of the pip and the training of $C$, so that the two differ (z:183). And $C$ has a second dot of the same printed depth in another segment ($0.12$, `g_missing.txt`) and a third ($0.08$); z:183 calls them «کم‌رنگ‌تر», the reader sees them in figure 47.1 and is told nothing. Paste after main:3: «پرتقال، داده و نوفه شبیه‌سازی‌شده‌اند. نوفه، نخستین نوفه تصادفی است. ولی پرتقال‌های آموزش را چنان برگزیده‌ایم که اختلاف دو برنامه روشن باشد، و دایره روی تیره‌ترین نقطه $C$ گذاشته شده است.» After main:9: «در پره‌های دیگر $C$ هم نقطه‌های تیره هست. پرسش ما درباره پره درون دایره است.» z:183: «نقطه‌ای با عمق تقریباً برابر ($0.12$) و نقطه‌ای کم‌عمق‌تر ($0.08$) هم در پره‌های دیگر $C$ هست.»

**M9** g:47 (key idea). Now: «اگر جسم همان ساختار را داشته باشد، تصویر بهتر می‌شود. اگر نداشته باشد، جزء کاذب پدید می‌آید یا جزء موجود کم‌رنگ می‌شود.» Two laws without condition. Table 47.6: $C$ draws false pips in 304, not in 1000, of 1000 segments; table 47.10 shows a spot that no network was trained with and that is kept to 0.69. Paste: «شبکه عصبی بخش ثبت‌نشده را از روی ساختارهای تصویرهای آموزش می‌سازد. اگر جسم همان ساختار را داشته باشد، خطای تصویر معمولاً کمتر می‌شود. اگر نداشته باشد، **ممکن است** جزء کاذب پدید آید یا کنتراست جزء موجود کم شود. نمونه‌های همین پرونده این حالت‌ها را در بخش ثبت‌نشده از هم جدا نمی‌کنند.»

**M10** g:42. Now: «برنامه ساده $A$ … لکه کوچک را از همه بهتر نشان داد.» In the table $C$ has the larger depth ratio (0.48 against 0.45); $A$ is best only in the count, because its scatter is smaller. Paste: «برنامه $A$، که خطای کل آن بیش از دو برابر $D$ است، لکه کوچک را در پرونده‌های بیشتری نشان داد: ۱۹۴ از ۲۰۰، در برابر ۱۴۳ برای $D$. در $B$ و $D$ فقط حدود یک‌چهارم عمق لکه مانده است.» End: «شبکه‌های عصبی این فصل هم همین رفتار را دارند.» (now «شبکه عصبی از این قاعده بیرون نیست»: a verdict on all networks).

**M11** a:43, d:27, g:12, g:14, g:25, z:148 and «ندیده» in e, f, g, h, j. A network as a person: see special question 3 for the ruling and all replacements. The worst: a:43 «عدد $w$ چیزی درباره این جسم نمی‌داند. فقط می‌داند که …» → «عدد $w$ به این جسم بستگی ندارد. فقط نتیجه سه تصویر آموزش است، که در آن‌ها پیکسل اول روشن‌تر بود.» («معمولاً» is false: it was brighter in all three.) g:14 «شبکه عصبی یاد گرفته است که کنار چنین سایه‌ای، چنین لبه تیزی می‌آید» → «وزن‌ها چنان تنظیم شده‌اند که از چنین سایه محوی، لبه تیز پرده ساخته شود.»

**M12** «کشیدن» is done by people (the map: main:3, e:19 «پرتقال‌هایی کشیده بود») and by programs («$C$ دانه می‌کشد»، «دانه را کشیدیم»), in one paragraph (e:19 to e:26); it is also a picture word in two tables, a question and a key idea. Rule: a person draws a «نقشه»; of a program: «در تصویر $C$ دانه هست» with the definition of e:26. Paste e:26: «می‌گوییم در تصویر دانه هست، اگر عمق در محل آن بیشتر از $0.07$ باشد. این حدود نصف عمق دانه در تصویر مرجع است ($0.139$؛ کمتر از $0.20$، چون دانه و پیکسل تقریباً هم‌اندازه‌اند). شمارش را برنامه انجام می‌دهد، نه بیننده.» Headers e: «دانه موجود، نشان داده شد»، «دانه کاذب»; j table: «دانه در $C$»، «دانه در $D$»; headings j:9 «۲. اگر دانه‌ای نباشد، آیا $C$ باز هم دانه نشان می‌دهد؟»; key idea j:63: see question 6.

**M13** g:42, g:47, e:42, i:22, j:34, j:36, z:183. «کم‌رنگ», «پررنگ» for a DARK dot in a grey picture (fault known since ch. 15): «کم‌رنگ» can be darker or lighter. Say the depth. e:42 «عمق بیش از نیمی از دانه‌ها در $M$ از حد ما کمتر است»; i:22 «به همین دلیل عمق دانه مشکوک در تصویر چنین برنامه‌ای چیزی میان صفر و مقدار درست است»; j:34 «دانه موجود، عمق را در $C$ بیشتر می‌کند»; d:27 «نقطه $0.6$ را تیره‌تر کرد»; j:36 is replaced by W1.

**M14** h:37 (heading) «پرتقال: این بار نشد»: names no subject and hints at a verdict on the method. Paste: «آزمایش با پرتقال: شبکه عصبی $S$ موفق نشد». h:50 «$S$ درباره بخش ثبت‌نشده تقریباً هیچ یاد نگرفت» → «$S$ خطای بخش ثبت‌نشده را تقریباً کم نکرد: ۱۲٫۶ درصد، در برابر ۱۲٫۷ درصد برای صفر گذاشتن آن.» «خطای آن‌ها در هدف آموزش گم می‌شود» → «خطای آن‌ها در هدف آموزش سهم ناچیزی دارد».

**M15** i:22. Now: «سه بار از چهار بار ردیف اول و یک بار ردیف دوم را می‌دهد. از چهار تصویر می‌فهمیم که اختلاف معلوم نیست.» True only on average; four draws are all equal in 32 per cent of cases ($0.75^4+0.25^4$), and exercise 6 teaches just this. Paste: «به طور میانگین سه بار از چهار بار ردیف اول و یک بار ردیف دوم را می‌دهد. اگر تصویرها با هم فرق داشته باشند، می‌فهمیم که داده اختلاف را معلوم نکرده است.» Heading i:5 «دو پیکسل، دو تصویر ممکن».

**M16** i:43. Now: «این خبر درستی است: جای آن پرده‌ها از این داده معلوم نشده است.» «خبر» is a nickname; the place of the membranes is fixed by the angle, uncertain is their signal in the picture. Paste: «پراکندگی در بعضی پرده‌ها بزرگ است. این هشدار درستی است: داده این پرونده همراه با $G$، سیگنال آن‌ها را معلوم نکرده است.» And after i:54 say what the reader looks for: in none of the 40 pictures is there a pip in the circle (`i_several.txt`), and why that means nothing: «در هیچ یک از ۴۰ تصویر، درون دایره دانه نیست. این هم جواب نیست: آزمون بالا نشان داد که $G$ بیشتر دانه‌های موجود را هم نشان نمی‌دهد.»

**M17** b:56. Now: «پس بخش ثبت‌نشده را باید شبکه عصبی بسازد.» «Must» is false and a promise: programs $A$ and $B$ fill it too (with almost nothing, or smooth). Paste: «بخش ثبت‌نشده باید از انتظاری پیش از اندازه‌گیری بیاید: از جریمه، یا از تصویرهای آموزش. در شبکه عصبی، داده و این انتظار چگونه با هم ترکیب می‌شوند؟»

**M18** f:27, f:5. «روی دستگاه رومیزی $9.9$ درصد»، «$E$ در داده خودش»: read as a measurement on the machine. Paste: «$E$ در داده‌ای مانند داده آموزش خود $3.8$ درصد خطا دارد و در داده شبیه‌سازی‌شده دستگاه رومیزی $9.9$ درصد.» f:5 «قوی‌تر» → «با نسبت سیگنال به نوفه بیشتر». f:31, z:66 «لبه‌ها کوتاه‌ترند» (length?) → «اختلاف سیگنال در لبه‌ها کمتر است».

**M19** k:42 (key idea), k:10. «شبکه‌های عصبی‌ای را که در شرط آزمون خود هم‌ارز روش معمول بودند»: of five reports ONE says this, for the finding of the listed abnormalities. Paste: «در این پنج گزارش، هم جزء کاذب دیده شده است و هم از دست رفتن جزء موجود. در یکی از آن‌ها، یافتن ناهنجاری‌های زانو با شبکه عصبی هم‌ارز روش معمول بود. نتیجه هر گزارش فقط برای همان شبکه عصبی، پروتکل و جزء است. خطای کل و زیبایی تصویر جای شمردن جزءهای کوچک را نمی‌گیرد.» k:19 «دو خطا هست» → «دو نوع خطا ممکن است».

**M20** z:5, z:7 (summary). «شبکه عصبی بقیه را با ساختارهای آموزش خود پر می‌کند. این کار تصویر … را بسیار بهتر می‌کند» is said of all networks; the numbers are of ours. «$D$ دانه موجود را در هیچ پرونده‌ای نشان نداد» holds for this place only (table 47.6: 129 of 1000 are shown). Paste z:7: «پاسخ: در آن پره دانه‌ای نیست. دیدن یا ندیدن نقطه در $C$ و $D$ آن را معلوم نکرد: در آزمون، $C$ بدون دانه هم در ۳۳۲ پرونده از ۴۰۰ پرونده در همان محل دانه نشان می‌داد، و $D$ دانه موجود را در هیچ یک از ۴۰۰ پرونده نشان نداد. عمق نقطه فقط شاهد ضعیفی بود. پرونده ۴۸ خطی، با برنامه‌ای که با دانه یا بی‌دانه آموزش ندیده است، پرسش را جواب داد.» z:5: «شبکه‌های عصبی این فصل بقیه را …».

## UNCLEAR

**U1** main:3, i:26 «برداشته‌ایم»: "removed" (fault known). In M8's text it is gone. **«شبیه دانه»**, main:9: what a pip is is never said for the picture: «نقطه تیره‌ای به اندازه یک دانه پرتقال».

**U2** g:7, e:26, b:28 use «عمق» without its meaning in this chapter. b:23: «**عمق** یک لکه یا دانه، اختلاف سیگنال آن با پره اطراف است، نه فاصله از سطح (@sec-ch46). سیگنال پره ۱ است.»

**U3** c:35, d:42. «پنج عدد $m$» for four rounds: the first belongs to a data step before round 1, which the text never mentions; $\mathbf x_0$ is undefined. c:35: «پیش از دور اول یک گام داده با $\mathbf z=0$ انجام می‌شود و $\mathbf x_0$ را می‌دهد. پس پنج عدد $m$ داریم: $m_0$ تا $m_4$.»

**U4** f:19 «خط‌ها نیم گام چرخیده». «گام» is already the training step and the data step. → «خط‌ها ۷٫۵ درجه چرخیده» ($180/12/2$).

**U5** f:57. «داده بهتر، برتری $B$ بر $D$ را از میان نمی‌برد» needs two readings. → «در کدام ردیف نوفه کمتر است، ولی $D$ باز هم خطای بیشتری از $B$ دارد؟»

**U6** h:7, h:15. «هر دو پیکسل با نوفه ثبت شده است», but the table takes the recorded $x_1$ as true (true $x_2$ = half of RECORDED $x_1$). → «نوفه پیکسل اول را ناچیز می‌گیریم.»

**U7** h:23. «چون» joins two different things. → «خطاهای $+0.1$ و $-0.1$ تقریباً یکدیگر را خنثی کردند. از $x_1$ نمی‌توان نوفه $x_2$ را پیش‌بینی کرد، پس آموزش به سوی آن کشیده نمی‌شود.»

**U8** i:32. «به اندازه‌ای که داده و حدس هنوز نامعلوم گذاشته‌اند». → «اندازه این نوفه با عدم قطعیتی برابر است که پس از ترکیب داده و حدس باقی می‌ماند.»

**U9** i:54. «تصویرها درباره آن ۵۲ دانه تقریباً با هم موافق بودند و با هم اشتباه می‌کردند.» → «یعنی ۵۲ دانه از ۵۴ دانه در بیشتر تصویرها دیده نشد. توافق ۱۶ تصویر با هم، نشانه درستی آن‌ها نبود.»

**U10** j:34. «در $D$ هم عمق $-0.016$ با دانه فقط در ۹ پرونده دیده شد»: exactly this value? → «عمق $-0.016$ یا کمتر». Four counts in running text belong in a table of two rows (with a pip, without), with the side of each count.

**U11** j:42 to j:51. The first row of $A$ (12 spokes) separates the two cases as well (0.062 apart, scatter 0.016), and the reader asks what $A$ showed in the first file. It is $-0.014$ (`j_answer.txt`), between the two. Paste: «در پرونده ۱۲ خطی عمق $A$ برابر $-0.014$ بود، میان این دو حالت. پس $A$ هم با ۱۲ خط جواب روشنی نمی‌داد.» And z:74 (3) cites «$A$ با ۴۸ خط دانه کاذب نساخت», a count that no table prints: add the column «دانه کاذب در $A$، از 100» (0, 0, 0, 0).

**U12** j:53. «نمونه‌ها درباره دانه حرف می‌زنند»; «دانه را رد کند». → «با آنکه اکنون بخش بزرگ‌تری از سیگنال دانه ثبت شده است»; «چون آنجا نمونه‌ها این بخش را وارسی نمی‌کنند.»

**U13** g:18 to g:25. Parts of a depth can have opposite signs ($D$; and the true orange, `g_missing.txt`: $-0.044$ and $+0.054$), so «چه سهمی» and «۹۰ درصد» are not shares of a whole. → «از عمق $0.124$، مقدار $0.111$ در بخش ثبت‌نشده است.» After the answer, a third row for the orange would teach more than the percentage.

**U14** g:25. «شبکه عصبی آن را از پرتقال‌هایی آموخته که همه دانه داشتند. نوفه و جای خط‌ها فقط بر این اثر دارند که …» «فقط» is not shown. → «نوفه و جای خط‌ها هم اثر دارند: در پره‌های مختلف عمق نقطه یکی نیست.»

**U15** e:38 «فقط نیم درصد بیشتر از $D$» → «$6.4$ در برابر $5.9$ درصد»; f:31, f:46 the same form is good.

**U16** n:36. «چند برش از همان نفر یک برش آزمون است؟» garden path. → «یک برش آزمون را در نظر بگیرید. به طور میانگین چند برش آموزش از همان نفر است؟»

**U17** z:196, z:212. «`gather` نه همسایه»: «نه» is read «not», and a pixel has eight neighbours. → «`gather` هر پیکسل و ۸ همسایه آن را کنار هم می‌گذارد». «جمع روی شبکه‌ای ریز» beside neural networks → «جمع روی نقطه‌های نزدیک به هم درون پرتقال».

**U18** l:33 «کاهش تا ۱۲ برابر», k:7 «کاهش ۴ و ۸ برابر», h:35 «کاهش ۴ برابر»: reduction of what? Write once «ثبت یک‌چهارم خط‌ها»; l:33 «ثبت تا یک‌دوازدهم داده». «مجوز» is the licence of the code (l:14, z:78) and the clearance of a product (l:39): → l:39 «مجوز فروش».

## WISH

**H1** e: overfitting is shown with $F$ but not named. After e:15: «به این رفتار **بیش‌برازش** ([overfitting]{.ltr}) می‌گویند: خطا روی داده آموزش کمتر از خطا روی جسم‌های تازه است.» Here $6.2$ against $7.5$.
**H2** «بی دانه» (7 times, j and z) and «بی‌دانه» (14): one form, «بی‌دانه»; figure 47.9 «جسم بی‌دانه»; i:12 «بی اختلاف» → «بدون اختلاف».
**H3** g:12 «مهم‌ترین تصویر این فصل است» → «ردیف پایین … را با دقت ببینید: هیچ نمونه‌ای آن را وارسی نمی‌کند.»
**H4** j:26 «سطر دوم غافلگیرکننده است» → delete.
**H5** z:60 «دورهای میانی آزادند هر چه به آن کمک کند انجام دهند» → «تصویرهای میانی لازم نیست خودشان درست باشند.»
**H6** l:22 «دلیل ساده بود» → «دلیل این بود».

## The eight special questions

1. **One word, one meaning.** Not yet: لایه (M1), الگو (M2), نمونه (M4), تصویر کامل (M5), کشیدن (M12), مجوز (U18), گام (U4). Good and consistent: داده آموزش / تنظیم / آزمون, هدف آموزش, وزن, دانه, پره, پرده, گام داده, پراکندگی, سازگاری با داده. «جزء کاذب» is used in 47-g, k, z; in e and j it is «دانه کاذب», which is right (a special case), if e:26 or g:25 says once: «دانه کاذب نوعی جزء کاذب است.» It is bold only in g:25, four lessons after the first «کاذب» in e:23: move the definition to e:23 or say «دانه‌ای که در جسم نیست» there. Loss, epoch, inference, model are not used: good, keep it so. The prior appears as «انتظار» (j) and «احتمال پیشین» (z): both fine.
2. **Same question?** Opening, heading of j, summary: yes, word for word. The second half («بدون دیدن پرتقال») is not kept (W2). Given away: heading b:39 and figure 47.4 (M6). Figures 47.7 and 47.8 hide the place well. The map text gives the lesson of a to g in full before the reader has guessed («هیچ‌کدام درست نیست …»); keep the two wrong beliefs and end: «در این فصل هر دو را می‌آزماییم.» The heading of j does not give the answer.
3. **A person?** Ruling:

| Word | Verdict | Write |
|---|---|---|
| می‌داند، نمی‌داند | misleads: suggests knowledge of the object | «به … بستگی ندارد»؛ «وزن‌ها … را تعیین می‌کنند» |
| می‌بیند، ندیده است | misleads in g, f, j («$D$ هرگز دانه ندیده بود») | «در داده آموزش $D$ دانه نبود»؛ «با … آموزش ندیده است» (idiom, allowed) |
| ناحیه بزرگ‌تری را ببیند (d:34) | picture | «تا هر پیکسل خروجی به ناحیه بزرگ‌تری از تصویر بستگی داشته باشد» |
| یاد گرفته، آموخته | allowed only for weights after training, with what was minimized | «برای … آموزش دیده است» |
| انتظار شبکه عصبی | allowed once, defined: «انتظار یعنی ساختارهای تصویرهای آموزش» | |
| پیشنهاد $\mathbf z$ | exact enough: it is defined by an equation | keep |
| شبکه عصبی گفته بود (c:31, c:63) | picture | «همان می‌ماند که در $\mathbf z$ بود» |
| شیب … را می‌داند (z:148) | picture | «شیب لگاریتم احتمال تصویرها را می‌توان از خروجی آن حساب کرد» |
| فکر می‌کند، باور دارد، اختراع می‌کند | do not occur | keep out |

4. **Promise or condemnation.** Promise: b:56 (M17), k:42 (M19), i:56 «شبکه عصبی بزرگ‌تر می‌تواند بهتر باشد» is fair with its next clause. Condemnation: j:13 (M7), g:42 end (M10), g:47 (M9), h:37 (M14). Simulated files said of patients: none; g:55 («برای نمایش به پزشک …») jumps from an orange to a physician: «برای نمایش تصویر». The last sentence of the chapter (z:220) is right.
5. **Negative results.** $S$: not limited enough (W3, M14). $G$: cause stated as known (W7). $F$: fine. $C$ with 96 spokes: fine, cause tested. Everywhere «شبکه عصبی» as a subject without a letter should be «شبکه‌های عصبی این فصل» when a number of ours follows.
6. **Key ideas with their condition?**

| Lesson | Verdict |
|---|---|
| a | good |
| b | last sentence: «جزء کوچک در هر دو» holds for 12 spokes: «با ۱۲ خط، …» |
| c | good; «همان‌طور که شبکه عصبی گفته است» → «همان‌طور که در پیشنهاد شبکه عصبی بود» |
| d | false (W4) |
| e | good |
| f | good |
| g | two laws (M9) |
| h | «می‌توان … آموزش داد» beside our failure: «می‌توان بخشی از نمونه‌ها را کنار گذاشت و شبکه عصبی را با پیش‌بینی آن‌ها آموزش داد. هر چیزی که باید پیش‌بینی شود باید در بعضی پرونده‌ها ثبت شده باشد، و نوفه باید میانگین صفر داشته باشد و مستقل باشد. این دو شرط موفقیت را تضمین نمی‌کنند؛ نتیجه را باید جدا آزمود.» |
| i | good |
| j | «انتظار», «خبری از جسم», «کشیده می‌شود»: paste «جزئی که بیشتر آن در بخش ثبت‌نشده است، ممکن است از تصویرهای آموزش آمده باشد و نه از جسم. دو چیز را بشمارید: بدون آن جزء، در چند پرونده جزء کاذب دیده می‌شود؛ و با آن جزء، در چند پرونده دیده نمی‌شود. اگر این دو شمارش دو حالت را از هم جدا نکنند، اندازه‌گیری بیشتر لازم است.» |
| k | M19 |
| l | good |

7. **Title and headings.** Title: keep; it is true for the whole chapter. Headings:

| Place | Now | Proposal |
|---|---|---|
| c:1 | یک دور: گام شبکه عصبی و گام داده | keep |
| c:33 | شبکه‌ای که هر لایه آن یک دور است | شبکه بازشده: چهار دور پشت سر هم |
| b:39 | دانه هنوز در داده هست | داده درباره یک دانه چه می‌گوید؟ |
| d:1 | درون شبکه عصبی: جمع همسایه‌ها و صفر کردن | درون شبکه عصبی: لایه‌ها و وزن‌ها |
| f:1 | اگر چیزی جز جسم عوض شود | اگر نوفه، خط‌ها یا کنتراست عوض شود |
| f:33 | آیا باقی‌مانده هشدار می‌دهد؟ | keep |
| g:29 | جزئی که هیچ‌کدام ندیده‌اند | لکه‌ای که در هیچ داده آموزشی نبود |
| h:1 | آموزش بدون تصویر کامل | آموزش بدون تصویر مرجع |
| h:37 | پرتقال: این بار نشد | آزمایش با پرتقال: شبکه عصبی $S$ موفق نشد |
| i:24 | از نوفه تا تصویر | مدل انتشار: از نوفه تا تصویر |
| l:16 | سه دام | سه خطای رایج در داده آموزش و آزمون |
| k:23 | چند گزارش هر دو سنجه را داشت؟ | چند مطالعه هم خطای عددی و هم نظر خواننده را گزارش کرد؟ |

8. **Print:** below.

## Terms: extension of the table of volume 6 (binding for 48, 49, 72, 75, 77)

| Concept | Write | Not |
|---|---|---|
| neural network | شبکه عصبی, in full also in the plural | شبکه، شبکه آموخته |
| unrolled network | شبکه بازشده (definition of M1; replaces «هر لایه آن یک دور است» of ch. 46) | |
| layer; round | لایه: inside the network؛ دور: network step + data step | one for the other |
| weight; constant | وزن (the constant is counted as a weight)؛ in 49 «وزن‌های شبکه عصبی» at first use | پارامتر |
| convolution kernel | هسته کانولوشن, first time in full | الگو، فیلتر، کرنل |
| training; training step | آموزش؛ گام آموزش | یادگیری for the act |
| loss | هدف آموزش | تابع زیان، تابع هزینه (49, 72) |
| learning rate | ضریب گام آموزش | نرخ یادگیری |
| epoch | «یک گذر از همه داده آموزش» | دوره (= period)، دور (= round) |
| training / validation / test data | داده آموزش / داده تنظیم / داده آزمون | اعتبارسنجی for this set; «صحه‌گذاری» is ch. 61 |
| overfitting | بیش‌برازش | |
| ground truth | تصویر مرجع | برچسب مرجع، حقیقت، تصویر کامل |
| hallucination | جزء کاذب؛ the event: «ساختن جزء کاذب» | توهم، توهم‌زایی (49, 60, 61, 70) |
| lost detail | جزء ازدست‌رفته؛ منفی کاذب in a test | |
| recorded / unrecorded part | بخش ثبت‌شده / بخش ثبت‌نشده | گم‌شده، پنهان |
| data consistency; data step | سازگاری با داده؛ گام داده | وفاداری |
| residual over noise | نسبت باقی‌مانده به نوفه (46) | «N برابر نوفه» |
| prior | دانش پیشین؛ احتمال پیشین؛ «انتظار» only after a definition | پیشین alone |
| sample | نمونه = recorded value only | نمونه for an example or a random picture |
| random picture from a distribution | تصویر تصادفی | نمونه |
| spread; uncertainty; error | پراکندگی (of several pictures)؛ عدم قطعیت (of a result)؛ خطا (against the reference) | one for the other |
| diffusion model; denoiser | مدل انتشار؛ حذف‌گر نوفه | مدل دیفیوژن، نوفه‌زدایی |
| inference | اجرای شبکه عصبی | استنتاج (= a logical conclusion; 70 uses it so) |
| model | only in «مدل انتشار»; else «شبکه عصبی» | مدل alone (z:72) |
| change of conditions (domain shift) | تغییر شرایط اندازه‌گیری | تغییر دامنه (دامنه = amplitude) |
| segment; membrane; pip | پره؛ پرده؛ دانه | «دانه‌بندی نوفه» of ch. 59 never stands beside «دانه» |
| automatic differentiation | مشتق‌گیری خودکار | |

**For chapter 49 (line 827):** it says that uncertainty is high exactly where false details are, and calls the map «سیستم هشدار خودکار». Lesson i shows the opposite case (52 of 54 pips missed in agreement). To be corrected when 49 is written.

## Glossary (paste through `tools/add_term.py`)

Changed rows: diffusion models, ground truth, inference, self-supervised, unrolled networks, variational network, automatic differentiation (all now without a chapter, or with words of no chapter). The rest is new.

```csv
en,fa,abbr,notes,first_chapter
neural network,شبکه عصبی,,محاسبه‌ای از چند لایه پشت سر هم که وزن‌های آن با داده آموزش تنظیم شده‌اند.,47
network layer,لایه شبکه عصبی,,یک مرحله از شبکه عصبی: جمع وزن‌دار ورودی‌ها به اضافه یک عدد ثابت، و معمولاً صفر کردن حاصل‌های منفی.,47
network weight,وزن شبکه عصبی,,عددی در یک لایه که آموزش آن را تعیین می‌کند و پس از آموزش ثابت می‌ماند.,47
training,آموزش شبکه عصبی,,تنظیم گام‌به‌گام وزن‌ها، چنان که خطا روی داده آموزش کم شود.,47
training objective,هدف آموزش,,عددی که آموزش آن را کم می‌کند؛ در این کتاب معمولاً میانگین مربع خطای تصویر.,47
training data,داده آموزش,,داده‌ای که وزن‌ها با آن تنظیم می‌شوند.,47
validation set,داده تنظیم,,داده‌ای جدا از داده آموزش که با آن درباره ساختار شبکه عصبی و مدت آموزش تصمیم می‌گیرند.,47
test data,داده آزمون,,داده‌ای که در آموزش و در هیچ تصمیمی به کار نرفته است و خطای نهایی با آن سنجیده می‌شود.,47
overfitting,بیش‌برازش,,وضعی که در آن خطا روی داده آموزش کمتر از خطا روی داده تازه از همان نوع است، چون وزن‌ها به جزئیات داده آموزش وابسته شده‌اند.,47
ground truth,تصویر مرجع,,تصویری که درست فرض می‌شود و نتیجه با آن مقایسه می‌شود؛ معمولاً از داده کامل ساخته شده است.,47
unrolled networks,شبکه بازشده,,محاسبه‌ای با تعداد ثابتی دور، هر دور یک گام شبکه عصبی و یک گام داده، که وزن‌های آن برای درستی تصویر آخر آموزش دیده‌اند.,47
data step,گام داده,,مرحله‌ای از بازسازی که تصویر را به داده ثبت‌شده نزدیک می‌کند؛ بخش ثبت‌نشده تصویر را تغییر نمی‌دهد.,47
variational network,شبکه تغییراتی,VarNet,شبکه بازشده‌ای که گام داده آن یک گام ساده با طول آموخته است و در هر دور وزن‌های جدا دارد.,47
self-supervised,آموزش خودنظارتی,SSDU,آموزش بدون تصویر مرجع: بخشی از نمونه‌های ثبت‌شده کنار گذاشته می‌شود و خطا با پیش‌بینی آن‌ها سنجیده می‌شود.,47
diffusion models,مدل انتشار,,روشی که از نوفه خالص شروع می‌کند و با حذف‌گر آموخته نوفه، گام‌به‌گام تصویری مانند تصویرهای آموزش می‌سازد؛ با گام داده برای بازسازی به کار می‌رود.,47
score function,تابع امتیاز,,شیب لگاریتم احتمال تصویر نوفه‌دار؛ از خروجی بهترین حذف‌گر نوفه به دست می‌آید.,47
automatic differentiation,مشتق‌گیری خودکار,,محاسبه مشتق خروجی یک برنامه نسبت به همه ورودی‌ها و وزن‌های آن، با به کار بردن قاعده زنجیره‌ای در هر مرحله محاسبه.,47
```

`inference`: fa «اجرای شبکه عصبی», note «به کار بردن شبکه عصبی با وزن‌های ثابت روی داده تازه.», first_chapter 48 or 49. `end-to-end training`: no chapter uses it; delete or give to 49. The words «آموزش آهنربا» (23) and «آموزش» of people (66) exist: in the glossary the full forms above keep them apart. New bold places are needed for: وزن (d:15 has it), داده آموزش and داده آزمون (e:7, e:9: add the English), تصویر مرجع (a:5), بیش‌برازش (H1), شبکه تغییراتی (c:50 bold), گام داده (c:3).

## Print

1. Figure 47.7 (p. 21): row label «تصویر کامل» (M5). Figure 47.8 (p. 26): «نمونه ۱»، «نمونه ۲» (M4); the first word «راست:» fits the picture.
2. Figure 47.9 (p. 29): the label «پرونده نیلوفر: $-0.016$» prints with the sign and number in the right order, but «بی دانه» (H2). The caption does not say what is seen and that each point is a class of width $0.02$: «هر نقطه، درصد پرونده‌ها در بازه‌ای به پهنای $0.02$ است. در $C$ دو منحنی روی هم می‌افتند، و پرونده نیلوفر در ناحیه مشترک است.» The figure stands alone on its page.
3. Table 47.14: «٪16» with a Latin number and a Persian sign, sign on the left; write «۱۶ درصد» or put the unit into the first column.
4. Numbered steps with formulas (p. 9, step 2 and 4; p. 40, «وارسی») are stretched over the line with wide gaps. One displayed equation each solves it.
5. Page 34: in the line of the FDA sources, name and citation are torn («(U.S. Food and Drug SmartSpeed Precise …»). Put the citation as a fourth column or one product per line.
6. Table 47.5 caption prints «$\mathcal N$..» (symbol followed by two points on p. 16); write «شبکه عصبی $\mathcal N$ در مجموع ۴۹۴۵ وزن دارد.»
7. Table 47.19: the product name and date break over three lines («AIR Recon DL، ۱۳ / اوت ۲۰۲۶»): date in its own column.
8. Boxes cut between pages: key idea e (18/19), self-test k (32/33) and l (34/35).
9. Digits: Persian and Latin digits stand side by side in one row (table 47.2 «۰٫۱۳» beside 84.5; table 47.7 «$0.75$»; captions «از ۲۰۰» with 194). One rule per table.
10. Tuples, signed numbers, $\pm$ and Latin letters in Persian lines are in the right order on the pages I viewed at reading size. `?@sec-…` is expected in a draft.

## New recurring faults for all writers

- If a test is repeated with another object, ALL its counts are printed again, not only those that change little.
- "Without seeing the object": check that no table of the answer used the true object.
- A failed experiment does not show that conditions are necessary; it shows that they are not sufficient only if they were fulfilled.
- A check of the program with a toy problem is not a check of the method on pictures.
- "Nothing was selected" is said only if place, size, training set and noise were all not selected.
- «نمونه» in a chapter on samples is never an example or a random picture; «نمونه‌برداری کامل» is a complete measurement.
- A key idea "every layer/step does X" is tested on the last one.
- A heading inside a detective story is read as the answer: read all headings alone, in order.
- An example figure that shows the object of the story with a change says that it is not the object of the story.
- A ratio of squares is not «N برابر نوفه».
- "N times out of M" for random draws needs «به طور میانگین».
- An answer cites only counts that a table prints.

## Word patterns for `picture-words.yml` (run on all chapters)

- {word: 'شبکه عصبی[^.؟،]{0,30}(?:می‌بیند|ندیده|می‌داند|باور دارد|فکر می‌کند)', term: 'در داده آموزش … نبود؛ وزن‌ها … را تعیین می‌کنند'} (only 47)
- {word: 'دانه (?:را )?(?:می‌کشد|کشید|بکشد)', term: 'در تصویر دانه هست / دانه نشان می‌دهد'} (only 47)
- {word: 'نه هست و نه نیست', term: 'عمق میان صفر و مقدار درست'} (only 47)
- {word: 'در هدف آموزش گم', term: 'سهم ناچیز در هدف آموزش'} (only 47)
- {word: 'برچسب مرجع', term: 'تصویر مرجع'} (no chapter)
- {word: 'توهم‌زایی|توهم ساختار', term: 'جزء کاذب'} (old text of 49, 60, 61, 70)
- trap: {word: 'بی (?:دانه|لکه|جزء)', term: 'بی‌دانه، بی‌لکه; «بدون جزء»'} (only 47)

## Not checked

- No source was opened; k and l are judged only as sentences. Counts of studies, dates and FDA texts are the expert's.
- I ran no program. The new table for 48 spokes (W2) and the column for $A$ (U11: zeros are in `j_answer.txt`) must come from it.
- I did not judge whether the counts at the end of `j_answer.txt` give a likelihood ratio; W1 says only what the counts show.
- Listings only seen in overview. Web edition not seen. The other two reviews were not opened.
