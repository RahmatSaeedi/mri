# Chapter 30, review of the Persian editor

**Counts:** 15 WRONG, 23 MISLEADING, 15 UNCLEAR, 2 WISH; 55 rows. Then: special questions, terms, lesson h, headings, glossary, print faults, new recurring
faults, nicknames, what was not checked.

`main` is `chapters/30-gradient-coil-fabrication.qmd`; `a:12` is line 12 of `chapters/30/_30-a-balance.qmd`, and so on for `b` to `m`, `z`. Text after
«Corrected» is ready to paste; where it is part of a sentence, the rest and its references stay. "Data" means `diagrams/data/ch30-*.csv` or a printed table.

**General judgement.** Sentences are short and mostly clear, the model is called a model, the last page answers the first. The faults form five families:
(1) «قطار بلندتر» and «قطاری که کمتر برمی‌گردد»: the two phrases that carry the puzzle can both be read wrongly; (2) times, bands and duty ratios called «مجاز»;
(3) one word for two things («لوله», «فاصله», «سختی»); (4) the insulation numbers: a table with two different quantities in one column, and a key idea that its last
row disproves; (5) settled words not used («پایدار», «ضریب دی‌الکتریک», «عمق نفوذ», «گرادیان‌اکو»).

## WRONG

**1 (WRONG)** main:5, main:7 (opening question), h:23, z:3. Now: «چون گرادیان آن کمتر برمی‌گردد»؛ «چرا قطاری که کمتر برمی‌گردد بلندتر است». Problem: line 3 gives both trains 64 lines, so
the gradient reverses equally often in both; it reverses less often **per second**. «قطاری که برمی‌گردد» also reads as a train that returns. Corrected main:5: «چون گرادیان آن
در هر ثانیه کمتر برمی‌گردد». Question: «**وقتی جمع نیروها صفر است، چه چیزی می‌لرزد؟ چرا صدای قطاری که گرادیان آن در هر ثانیه کمتر برمی‌گردد بلندتر است، و چند دسی‌بل؟ آیا لوله سخت‌تر این
مشکل را حل می‌کند؟**» z:3: «در مدل، صدای قطاری که گرادیان آن در هر ثانیه کمتر برمی‌گردد حدود ۹ دسی‌بل بلندتر شد.»

**2 (WRONG)** b:27–33 (table 30.1). Now: header «ولتاژ آغاز تخلیه جزئی», caption «ولتاژ قله …»; rows 1 and 2 in «کیلوولت بر میلی‌متر», row 3 in «کیلوولت». Problem: two different quantities
under one name. Row 3 is over 2 mm, that is 0.95 to 2.25 kV/mm; a reader compares 1.9 with 1.4 and finds the resins better. Corrected header: «میدان الکتریکی میانگین در آغاز تخلیه ($\mathrm{kV/mm}$)»;
cells `1.4 و 1.7`, `2.1 و 2.65`, `0.95 تا 2.25`; row 3 «هشت رزین، فاصله ۲ میلی‌متر (۱٫۹ تا ۴٫۵ کیلوولت)»; caption «: میدان میانگین، از مقدار قله ولتاژ تقسیم بر فاصله؛ خوانده‌شده از نمودار دو
گزارش.» The expert must confirm that rows 1 and 2 are already divided by the gap.

**3 (WRONG)** b:47 (key idea), z:74 (answer 3). Now: «در نمونه‌های آزمایش‌شده و بدون پوشش، این کار از حدود ۱٫۴ کیلوولت بر میلی‌متر آغاز شد. فاصله لایه‌ها را باید با این مقدار سنجید»؛ «زیر ۱٫۴ است، ولی حاشیه
کم است». Problem: the weakest resin of the same table began at 0.95 kV/mm. The key idea gives a threshold that is too high, and the answer passes 1.2 kV/mm. Corrected key idea: «در عایق سیم‌پیچ
گرادیان، تخلیه جزئی در حفره هوا در ولتاژی کمتر از ولتاژ شکست کامل عایق آغاز می‌شود. در نمونه‌های بدون پوشش، این آغاز بسته به رزین میان حدود ۱ و ۲٫۳ کیلوولت بر میلی‌متر بود. فاصله لایه‌ها را باید با
آزمایش همان رزین انتخاب کرد.» Answer: «… ۱٫۲ کیلوولت بر میلی‌متر. این مقدار از دو نمونه ردیف نخست کمتر، ولی از ضعیف‌ترین رزین ردیف آخر بیشتر است. پس بدون آزمایش رزین کافی نیست.»

**4 (WRONG)** a:18. Now: «در ۸ سانتی‌متر میانی نیز علامت فشار عوض می‌شود». Problem: data: the pressure is zero at −8 and +8 cm; the zone is 16 cm wide. Also the figure shows that the very middle is pushed
the OTHER way, while the text says «وسط به یک سو». Corrected: «دو ناحیه نزدیک وسط، در حدود ۸ تا ۳۳ سانتی‌متری دو طرف صفحه میانی، به یک سو و ناحیه‌های نزدیک دو انتها به سوی دیگر رانده می‌شوند. در نوار باریک وسط، تا ۸
سانتی‌متر در هر طرف، علامت فشار برعکس است، چون لایه پوششی آنجا نیروی بیشتری دارد.»

**5 (WRONG)** a:3. Now: «جمع نیروها صفر است و با این حال هر نقطه آن جابه‌جا شده است.» Problem: the two ends are held and do not move; the sentence before says that the ruler does not leave its place.
Corrected: «جمع نیروها صفر است و با این حال وسط خط‌کش نسبت به دو سر آن جابه‌جا شده است.»

**6 (WRONG)** g:42. Now: «مقطع‌هایش روی هم می‌لغزند». Problem: cross-sections of a solid tube do not slide on each other; this describes a delaminated tube, which the chapter treats as a fault. Meant is shear
deformation. Corrected: «لوله ما باریک نیست: قطر آن بیش از نصف طول آن است. در چنین لوله‌ای تغییرشکل برشی دیواره ناچیز نیست، ولی فرمول تیر باریک آن را در نظر نمی‌گیرد.»

**7 (WRONG)** f:14. Now: «ولتاژی که صدها بار در ثانیه وارونه می‌شود»؛ «از یک نظر … فرق دارد. رزین آن هم باید … هم … و هم». Problem: a:26 gives 960 full periods, about 1900 reversals. "One respect" is followed by
three. «آن هم» reads "its resin too". Corrected: «رزین هر دو نوع سیم‌پیچ باید نیرو را برساند. رزین سیم‌پیچ گرادیان دو وظیفه دیگر هم دارد: باید گرمای زیادی را عبور دهد، و زیر ولتاژی که بیش از هزار بار در ثانیه
وارونه می‌شود تخلیه جزئی نداشته باشد. در @sec-ch23 حفره می‌توانست آغاز ترک باشد؛ اینجا در حفره تخلیه جزئی هم رخ می‌دهد.»

**8 (WRONG)** f:43 (key idea). Now: «آزمونی که عیب آن پس از رزین تعمیرشدنی نیست، باید پیش از رزین انجام شود.» Problem: a test has no defect; and the chapter's own case breaks the rule: a void cannot be repaired
and can only be found AFTER the resin. Corrected: «هر آزمون عیب‌های معینی را پیدا می‌کند و عیب‌های دیگر را نشان نمی‌دهد. عیبی را که پیش از رزین دیده می‌شود، باید پیش از رزین پیدا کرد، چون پس از آن تعمیرش بسیار دشوار است.»

**9 (WRONG)** z:5. Now: «گرمای لایه درونی نمی‌توانست از سه لایه رزین بگذرد.» Problem: it did pass, with a rise of 136 K. Corrected: «عایق ۱ و ۰٫۵ میلی‌متری برای ۲٫۱ کیلوولت کافی نبود. گرمای لایه درونی هم باید از سه فاصله رزین
می‌گذشت و این لایه را در برآورد ما بیش از ۱۰۰ کلوین گرم‌تر از آب می‌کرد.»

**10 (WRONG)** h:52 (question 2). Now: «چرا نتیجه همه مدها از نتیجه یک مد تنها کوچک‌تر شد؟» Problem: no result is named; the answer (z:86) says that train 0.52 became LOUDER. Smaller is only the RATIO. Corrected: «چرا نسبت
سرعت دیواره در دو قطار، وقتی همه مدها را حساب می‌کنیم، از نسبت آن با یک مد کوچک‌تر است؟»

**11 (WRONG)** z:112 (answer 9). Now: «مس ۵ میلی‌متری گرمای لایه اصلی را ۲۰ درصد و افت رزین را نصف می‌کند». Problem: the verb «کم می‌کند» is lost: "makes the heat 20 per cent". And the drop is less than half, because
the heat falls too. Corrected: «مس ۵ میلی‌متری گرمای لایه اصلی را ۲۰ درصد کم می‌کند و فاصله رزین نصف می‌شود. پس افت رزین از ۹۰ به حدود ۳۶ کلوین می‌رسد، ولی میدان الکتریکی عایق دو برابر، یعنی ۲٫۱ کیلوولت بر میلی‌متر، می‌شود.»

**12 (WRONG)** f:26 (table), f:34, z:172. Now: «گرمای متناوب بیش از فرض»؛ «مقاومت متناوب». Problem: neither heat nor resistance alternates; the current does. Corrected: «گرمای بیش از فرض در جریان متناوب»؛ «مقاومت در جریان متناوب».

**13 (WRONG)** j:12, j:14 (table). Now: «اسپین‌اکوی سریع»، «گرادیان‌اکو»، «خوانش ناوبر»؛ «68.4، برابر صدای زمینه 68.3». Problem: three words against the glossary (اکوی اسپینی توربو، اکوی گرادیانی، اکوی راهنما); 68.4 is not
«برابر» 68.3. Corrected: «تا 14 (اکوی اسپینی توربو) و 17 (اکوی گرادیانی)»؛ «68.4، با صدای زمینه 68.3»؛ «خوانش اکوی راهنما در تصویربرداری شکم».

**14 (WRONG)** e:35, m:4, z:132 (heading). Now: «دمای پایدار». Problem: a trap of the standard: «پایدار» is stable; steady state is «پایا» (glossary, ch. 5, ch. 25), and z:134 itself writes «حالت پایا». Corrected: «دمای پایا» in
all three; e:35 «دمای پایا وجود ندارد و دمای مس تا خراب شدن سیم‌پیچ بالا می‌رود».

**15 (WRONG)** b:17, z:74, z:138. Now: «ضریب دی‌الکتریک»؛ «تحمل هوا»؛ «عمق نفوذ $\delta$». Problem: the glossary has «گذردهی نسبی» (ch. 8), «استحکام دی‌الکتریک», «عمق پوستی» (decisions). Corrected b:17: «میدان الکتریکی درون حفره
نازک حدود ۴ برابر میدان در رزین کنار آن است، چون گذردهی نسبی رزین حدود ۴ و گذردهی نسبی هوا ۱ است. استحکام دی‌الکتریک هوا هم کمتر از رزین است.» z:138: «عمق پوستی $\delta$».

## MISLEADING: safety, permission, promise

**16 (MISLEADING)** main:12 («زمان مجاز گرادیان کامل»), z:16 («زمان گرادیان کامل … 11»), z:30 («زمان گرادیان کامل را به مدار قطع خودکار بدهید»), e:3. Problem: 11 s reads as a permitted time and as the setting of the
trip. It holds only for a start at 20 °C, for the main layer, and for a limit of 90 °C that no sentence justifies. From the chapter's own working temperature of 81 °C the same formula leaves about 1.3 s; exercise 5 gives 8.4 s for
the shielding layer. Corrected main:12: «زمان گرم شدن مس را در گرادیان کامل». Table: «زمان گرم شدن لایه اصلی از ۲۰ تا ۹۰ درجه در گرادیان کامل، بدون آب ($\mathrm{s}$)». Add after e:12: «این ۱۱ ثانیه زمان مجاز نیست. اگر مس از پیش ۸۱
درجه باشد، با همین رابطه فقط حدود ۱٫۳ ثانیه تا ۹۰ درجه می‌ماند، و لایه پوششی نازک‌تر زودتر گرم می‌شود. پس قطع خودکار باید از دمای آغاز و داغ‌ترین لایه حساب کند.» z:30: «قطع خودکار را برای داغ‌ترین لایه و بدترین دمای آغاز تعیین کنید.»

**17 (MISLEADING)** k:19. Now: «مس در ده ثانیه فقط ۱ کلوین گرم می‌شود، پس خود سیم‌پیچ در خطر نیست.» Problem: a promise from ten seconds. At the printed 0.10 K/s ten minutes without cooling give 60 K. Corrected: «مس در ده ثانیه حدود ۱ کلوین گرم می‌شود. ولی
اگر جریان چند دقیقه روشن بماند، دما ده‌ها کلوین بالا می‌رود؛ پس این سیم‌پیچ هم به دماسنج و قطع خودکار نیاز دارد. در کار عادی گروه، حد را آهنربا تعیین می‌کند.»

**18 (MISLEADING)** k:11, k:17 (table), k:34. Now: «سهم زمانی مجاز ($\%$)»: 5, 15, 13. Problem: verdict «مجاز»; «سهم» without its whole; the term is «نسبت زمان روشن» (ch. 31, 35; used in f:34). Each value holds for one coil ALONE; read
together the three permit three times the heat. Corrected header: «نسبت زمان روشن برای ۳٫۶ وات ($\%$)»; caption: «: سه سیم‌پیچ رومیزی. در ستون آخر فرض شده است که فقط همان سیم‌پیچ روشن است؛ اگر هر سه کار کنند، جمع گرمای آن‌ها نباید از ۳٫۶ وات
بیشتر شود.» k:34: «نسبت زمان روشن گرادیان را محدود می‌کند».

**19 (MISLEADING)** f:36–38 (warning box). Now: heading «این آزمون‌ها خطرناک‌اند»؛ «این کارها محفظه بسته، قطع خودکار، تخلیه بار و فرد آموزش‌دیده می‌خواهد». Problem: the heading does not name the danger; there is no «نباید»; a shopping list reads as
sufficient; «محفظه» is the vacuum vessel in this chapter. Corrected heading: «خطر مرگ: ولتاژ زیاد و بار الکتریکی باقی‌مانده». Text: «آزمون عایق و آزمون ضربه با چند کیلوولت انجام می‌شود و بار الکتریکی باقی‌مانده پس از قطع منبع هم کشنده است. لوله آب زیر
فشار می‌تواند بترکد. **هیچ‌کس نباید این آزمون‌ها را تنها، بدون آموزش یا بدون سرپرست باتجربه انجام دهد، و هیچ‌کس نباید پیش از تخلیه کامل بار الکتریکی به سیم‌پیچ دست بزند.** حصار، قطع خودکار و اتصال به زمین هم لازم است. این فهرست کامل نیست.»

**20 (MISLEADING)** main:18. Now: «چنین کاری آموزش و سرپرست باتجربه می‌خواهد.» Problem: reads as "with these two it may be done". Corrected: «این کارها را نباید بدون آموزش و سرپرست باتجربه انجام داد. این فهرست کامل نیست و رعایت آن هم سیم‌پیچ را برای انسان
مناسب نمی‌کند.»

**21 (MISLEADING)** d:46. Now: «نشت آب در این جا هم زیر ولتاژ است. سامانه باید …». Problem: a deadly situation in half a clause, with a duty for the system only; «یون بسیار کمی» is no quantity. Corrected: «رسانندگی الکتریکی آب باید بسیار کم باشد. آبی که از این
مدار نشت کند می‌تواند زیر ولتاژ باشد و لمس آن کشنده است؛ هیچ‌کس نباید به آب نشت‌کرده یا شیلنگ‌ها دست بزند. سامانه باید …»

**22 (MISLEADING)** i:65–71 (limits). Now: «بالای ۸۰ … در اختیار بیمار باشد و بالای ۸۵ همیشه به کار رود». Problem: read backwards as "below 80 nothing is needed"; the chapter's own numbers are «حدود ۱۰ دسی‌بل» uncertain. Chapter 15 closes this gap,
chapter 30 does not. Add: «این عددها نشان نمی‌دهند که صدای کمتر از آن‌ها برای هر فرد بی‌زیان است. اگر صدای یک توالی اندازه‌گیری نشده است، باید فرض کرد از ۸۵ [dB(A)]{.ltr} بیشتر است.» i:65: «حدهای زیر سه چیز متفاوت را می‌گویند: صدایی که با محافظ به گوش
بیمار می‌رسد، صدایی که از آن به بعد محافظ لازم است، و مواجهه روزانه کارکنان.» (Now «حد زیر» stands for the whole list and is true for its first item only.)

**23 (MISLEADING)** k:30. Now: «لوله سیم‌پیچ را فقط پس از آموزش و با ابزار غیرمغناطیسی وارد آهنربا کنید»؛ «این دستگاه برای نمونه است». Problem: an instruction with a condition is a permission; «برای نمونه» reads "for example". Corrected: «هیچ‌کس نباید بدون آموزش یا با
ابزار آهنی به آهنربا نزدیک شود: آهنربای دائمی خاموش نمی‌شود و ابزار آهنی را با نیروی زیاد می‌کشد (@sec-ch26). این دستگاه فقط برای تصویربرداری از جسم‌های بی‌جان است؛ هیچ انسان یا جانور زنده‌ای نباید درون آن قرار گیرد.»

**24 (MISLEADING)** m:10. Now: «بالاترین دمای گذار شیشه‌ای … حدود ۱۳۸ درجه بود؛ حاشیه بسیار کم است.» Problem: compares with the BEST of eight resins only; the worst softens at 49. Corrected: «دمای گذار شیشه‌ای هشت رزین میان حدود ۴۹ و ۱۳۸ درجه بود.
پس ۱۲۵ درجه حتی برای بهترین آن‌ها فقط ۱۳ کلوین فاصله می‌گذارد و برای ضعیف‌ترین آن‌ها بسیار بیش از حد است.»

**25 (MISLEADING)** m:24. Now: «۰٫۵۲ و ۰٫۷۲ مجاز به شمار می‌آیند. این قاعده هارمونیک‌ها … را نمی‌بیند.» Problem: verdict; a rule does not see. Corrected: «فاصله ۰٫۶۰ درون یک باند ممنوع است و ۰٫۵۲ و ۰٫۷۲ بیرون این باندها هستند. این قاعده هارمونیک‌ها و سیم‌پیچ‌های
دیگر را در نظر نمی‌گیرد. پس بیرون بودن از باندها مجوز اجرا روی دستگاه واقعی نیست.»

**26 (MISLEADING)** j:26. Now: «این محدودیت در اصل برای حفاظت از سخت‌افزار است.» Problem: right, but it leaves "accepted by the software = not loud" open. Add: «پذیرفته شدن یک فاصله به این معنا نیست که صدای آن کم است یا محافظ گوش لازم نیست.»

## MISLEADING: other

**27 (MISLEADING)** main:5, h:35, h:54, i:55, i:57, j:32–36, j:55, z:3, z:86. Now: «قطار دوم را بلندتر می‌دهد»؛ «قطار آرام‌تر»؛ «قطار اول بلند می‌شود». Problem: a «قطار بلندتر» is a LONGER train, and here the second train is also longer
(38 against 33 ms). «آرام» is also "slow". Give the property to the sound: «صدای قطار دوم بلندتر است». main:5: «ولی در مدلی که در این فصل می‌سازیم، صدای قطار دوم بلندتر است.» Caption i:55: «اختلاف مثبت یعنی صدای قطار ۰٫۶۰ میلی‌ثانیه بلندتر است.»
Bold sentence j:35: «پس در مدل ما صدای قطار ۰٫۶۰ میلی‌ثانیه **حدود ۹ دسی‌بل بلندتر** است.» «آرام‌تر» → «کم‌صداتر».

**28 (MISLEADING)** whole chapter: «لوله» is the gradient coil (a, g, h, i, j) and the water pipe (c, d, f, z:152); «دیواره لوله» likewise (d:34, d:42 against i:13). d:21 «همه آب از یک لوله باریک نمی‌گذرد» follows a lesson on «لوله». Write «لوله آب» in every
heading, table, caption and key idea of c, d, f, and «لوله سیم‌پیچ» at the first use in each of g to j. d:54: «طول، قطر و تعداد مدارهای لوله آب، همراه با دبی، افت فشار را تعیین می‌کنند.» «لوله اصلی» in d:46 → «لوله اصلی آب».

**29 (MISLEADING)** c:34 (table), c:26, c:44, e:61, z:9, h:16, h:45. «فاصله» is the insulation gap, the echo spacing, a distance, and a difference of frequencies. Header «فاصله‌ها تا آب» reads "distances to the water"; it counts the resin gaps. Corrected c:34:
«تعداد فاصله‌های رزین تا آب»; heading h:16 → «اختلاف بسامد با تشدید»; h:45: «اختلاف بسامد پایه و هارمونیک‌های آن با بسامد مدهای برانگیخته هم تعیین‌کننده است» (decisions, after ch. 8: a difference of values is «اختلاف»); e:61 «اکنون فاصله عایق‌ها، ضخامت مس، …».

**30 (MISLEADING)** h:31 with h:23. Now: «نسبت ۲٫۹ است، نه ۷٫۶، چون مدهای دیگر …». Problem: 7.6 is a ratio of displacements, 2.9 a ratio of SPEEDS. For one mode the speeds have the ratio $7.6\times833/962=6.6$; the other modes explain only the way from 6.6 to 2.9.
Corrected: «با یک مد، نسبت جابه‌جایی‌ها ۷٫۶ و نسبت سرعت‌ها ۶٫۶ بود، چون سرعت برابر است با جابه‌جایی ضربدر بسامد زاویه‌ای. با همه مدها، نسبت سرعت‌ها ۲٫۹ است، چون مدهای دیگر در قطار اول سهم بیشتری از حرکت دیواره دارند.»

**31 (MISLEADING)** c:7 (guess) against c:20–28. Now: «سیم‌پیچ $x$ … مانند دو سیم‌پیچ دیگر گرم می‌شود». Problem: the guess is asked for three heated coils, the answer is calculated with ONLY $x$ switched on; that stands in the caption alone. Corrected c:7: «فرض کنید فقط سیم‌پیچ $x$،
درونی‌ترین لایه، روشن است. دمای آن بیشتر به کدام بستگی دارد: به سرعت آب، یا به رزینی که میان آن و آب است؟» Or keep the question and add at c:26: «اینجا فقط سیم‌پیچ $x$ روشن است؛ گرمای $y$ و $z$ این دما را بالاتر هم می‌برد.»

**32 (MISLEADING)** a:11 with a:10. Now: «نوار مسی» (the strip) and in the next step «نوار میانی لایه اصلی» (a zone of the coil). Problem: one word, two things in two lines. «هر نیمه لوله» is not defined either, and a:22 then speaks of two opposite walls; in g:9 and z:84 the
reader cannot know which halves are meant. Corrected: «صفحه میانی، لوله را در طول آن به دو نیمه تقسیم می‌کند. در سیم‌پیچ $x$، بر ناحیه میانی لایه اصلی در هر نیمه ۸۷٫۵ کیلونیوتن نیرو به یک سو وارد می‌شود.» g:9: «نیروی آن دو نیمه طولی لوله را …».

**33 (MISLEADING)** «سختی» for Young's modulus: g:11 (caption), g:36 (caption), i:55, j:36, j:40, z:211. Now: «با سختی فرضی ۱۵ گیگاپاسکال»؛ «یک‌سوم سختی بیشتر». Stiffness of the tube also depends on its shape (chapter 23 uses «سختی» for $Et$). Where a value in GPa stands, write
«مدول یانگ». g:36: «: بسامد دو مد خمشی برای چند مدول یانگ.» j:36: «اگر مدول یانگ یک‌سوم بیشتر شود، بسامد این مد به ۹۴۹ هرتز می‌رسد …».

**34 (MISLEADING)** b:21, f:52 (question 3). Now: «در داده تصویر نقطه‌های بسیار روشن است»؛ «در تصویرهای یک دستگاه … نقطه‌های بسیار روشن پراکنده». Problem: a short radio pulse makes a bright point in the DATA ($k$-space); in the image it makes stripes over the whole picture (old text of
ch. 45, line 543). «داده تصویر» leaves it open, the question says "in the images". Corrected b:21: «در داده فضای $k$، نقطه‌هایی بسیار روشن و در تصویر، راه‌راه می‌سازد». f:52: «در داده خام یک دستگاه، هنگام گرادیان‌های شدید، نقطه‌های بسیار روشن پراکنده دیده می‌شود …».
The expert has to say what the cited page shows.

**35 (MISLEADING)** h:54 (question 3) and z:86. Now: «کدام قطار ما بلندتر می‌شود؟» Problem: the question promises one train; the answer says that it cannot be told. Corrected: «بسامد مدها زیاد می‌شود یا کم؟ آیا از همین‌جا می‌توان گفت صدای کدام قطار بلندتر می‌شود؟»

**36 (MISLEADING)** i:41, i:75 (key idea). Now: «پس فشار ما می‌تواند سه برابر، یعنی ۱۰ دسی‌بل، در هر دو سو خطا داشته باشد»؛ «ممکن است حدود ۱۰ دسی‌بل کمتر یا بیشتر از واقعیت باشد». Problem: «پس» presents an own guess as a result of one measurement and as a bound. Corrected: «ما خطای
تراز مطلق را دست‌کم ۱۰ دسی‌بل در هر دو سو فرض می‌کنیم؛ این کران، اندازه‌گیری یا اثبات نشده است.» Key idea: «خطای تراز مطلق در چنین برآوردی می‌تواند ۱۰ دسی‌بل یا بیشتر باشد.»

**37 (MISLEADING)** z:3, z:98 (the corrected sentence of exercise 2). Now: «سیم‌پیچ در تعادل است، ولی نیروهای آن لوله را خم می‌کنند». Problem: a tube whose parts accelerate is not in equilibrium; only the SUM of the magnetic forces is zero. Corrected: «جمع نیروهای مغناطیسی وارد بر
سیم‌پیچ صفر است، ولی این نیروها در جاهای مختلف لوله وارد می‌شوند، آن را خم می‌کنند و چون با زمان تغییر می‌کنند، آن را می‌لرزانند.»

**38 (MISLEADING)** k:7, j:13, h:23. Now: «پنج‌هزار بار کمتر»؛ «تا 47 برابر کمتر»؛ «۷٫۶ برابر بیشتر». Trap of the standard (a fraction). Corrected: «حدود یک‌پنج‌هزارم این نیرو در دستگاه بالینی»؛ «انرژی صدا تا یک‌چهل‌وهفتم»؛ «جابه‌جایی این مد در قطار دوم ۷٫۶ برابر جابه‌جایی آن در
قطار اول است».

## UNCLEAR

**39 (UNCLEAR)** d:7. Now: «سهم آن‌ها را ۲۰ درصد فرض می‌کنیم». Of what? 25 results only if it is 20 per cent of the heat of $x$. Corrected: «گرمای آن دو را روی هم ۲۰ درصد گرمای سیم‌پیچ $x$ فرض می‌کنیم و به **۲۵ کیلووات** می‌رسیم.»

**40 (UNCLEAR)** e:20–31, d:50. $\theta_0$ is 42 and 127, but lesson c printed 45 and 136, and d gave 76 °C where the table now gives 81. No sentence says why. Add under e:26: «$\theta_0$ با مقاومت مس در ۳۰ درجه و بدون ضریب ۱٫۱۵ حساب شده است: $45.3\times1.5\times0.6\times1.04=42$ کلوین. به
این ترتیب ۸۱ درجه جای برآورد ۷۶ درجه درس قبل را می‌گیرد.» (127 follows in the same way from 136.) First sentence: «اگر مقاومت مس برابر مقدار آن در دمای آب می‌ماند، افزایش دما $\theta_0$ بود.»

**41 (UNCLEAR)** d:48 (heading). Now: «داغ‌ترین نقطه، با همه جمله‌ها». "With all the sentences". Corrected: «دمای داغ‌ترین نقطه: جمع چهار بخش».

**42 (UNCLEAR)** e:5 (heading). Now: «مس تنها» ("only copper", "lonely copper"). Corrected: «گرم شدن مس بدون خنک‌سازی». e:8: «گرمای هر متر مکعب … مگاوات است» → «توان گرمایی در هر متر مکعب مس … مگاوات است».

**43 (UNCLEAR)** g:3. Now: «صدای آن همیشه یک زیری معین دارد، هرچند ضربه زیری ندارد … بسامدهای خودش». «زیری» also reads "the one below". Corrected: «صدای آن همیشه زیروبمی معینی دارد، هرچند خود ضربه چنین نیست. لیوان پس از ضربه با بسامدهای طبیعی خود می‌لرزد. اگر با چکشی
کوچک به سیم‌پیچ گرادیان ضربه بزنیم و لرزش آن را ثبت کنیم، بسامدهای طبیعی آن دیده می‌شود. این کار **آزمون چکش** ([impact hammer test]{.ltr}) نام دارد و با آزمون ضربه، که پالس ولتاژ به سیم‌پیچ می‌دهد (@sec-ch23)، فرق دارد.»

**44 (UNCLEAR)** g:7, z:84 (answer 1). Now: «این شکل مد ارتعاش نام دارد: نوسانی آزاد که …». The mode is first a shape, then an oscillation; chapter 5 defines it as a pattern. Corrected: «**مد ارتعاش** … الگوی جابه‌جایی لوله در یک نوسان آزاد است که در آن همه نقطه‌ها با یک بسامد نوسان
می‌کنند؛ شکل الگو ثابت می‌ماند و فقط اندازه آن تغییر می‌کند.» And «لوله هر تکه‌اش هم جرم است» → «هر تکه لوله هم جرم دارد و هم مانند فنر عمل می‌کند».

**45 (UNCLEAR)** g:48 (key idea). Now: «شکل آن‌ها با توزیع نیرو سازگار است. در شکل ثابت، …». «سازگار» is no criterion; «شکل» is the mode, then the tube. Corrected: «نیرو فقط مدهایی را برمی‌انگیزد که کار کل آن روی جابه‌جایی مد صفر نباشد. اگر ابعاد لوله تغییر نکند، بسامد همه مدها با
$\sqrt{E/\rho}$ متناسب است.»

**46 (UNCLEAR)** h:25, h:37, e:41 (heading), z:55. Now: «جای خالی میان دو قله را پر می‌کنند»؛ «مدها پایین می‌آیند»؛ «سختی و جرم نیرو را عوض نمی‌کنند» (garden path: "the mass of the force")؛ «میدان اصلی هم کمی جابه‌جا می‌شود»؛ «مد … به کجا می‌رود». A frequency «تغییر می‌کند». Corrected: «پاسخ را
میان دو قله بیشتر می‌کنند»؛ «بسامد مدها کم می‌شود»؛ «تغییر سختی یا جرم، نیرو را تغییر نمی‌دهد»؛ «بسامد مرکزی هم کمی تغییر می‌کند»؛ «بسامد مد ۸۸۶ هرتزی چقدر می‌شود».

**47 (UNCLEAR)** e:45. Now: «جریان گردابی آن اندکی بیشتر می‌ماند.» "A little more remains" or "longer"? Corrected: «میدان جریان‌های گردابی ناشی از آن، پس از خاموش شدن گرادیان هم مدت کوتاهی می‌ماند.»

**48 (UNCLEAR)** f:27, z:78. Now: «مدار بسته» for a blocked water circuit. Beside electric circuits it is a closed, working circuit. Corrected: «مدار آب گرفته»؛ «ناحیه مداری که گرفته است دیگر خنک نمی‌شود».

**49 (UNCLEAR)** f:10, f:12. Now: «هر متر سیم رابط تنها، …»؛ «دمای پخت باید به رزین دمای گذار شیشه‌ای بالاتر از دمای کار بدهد». Corrected: «سیم رابطی که سیم برگشت کنار آن نیست، در هر متر عمود بر میدان ۳۶۰۰ نیوتن نیرو دارد»؛ «رزین باید در دمایی پخته شود که دمای گذار شیشه‌ای
آن از دمای کار بیشتر شود».

**50 (UNCLEAR)** b:39, b:43. Now: «جای این فاصله باید از جایی بیاید»؛ «طرح ما این جا را هنوز ندارد» (reads "does not have this here"). Corrected: «برای این فاصله باید جا باز کرد»؛ «در طرح ما هنوز جایی برای این سیم‌ها در نظر گرفته نشده است».

**51 (UNCLEAR)** b:13, b:17, b:41, b:54, b:56. «میدان» alone is the electric field, two lines from «میدان گرادیان», in a book where the word means $B_0$. Write «میدان الکتریکی» at each first use in a paragraph and in both questions.

**52 (UNCLEAR)** c:30. «داغ‌ترین نقطه» is printed in bold with its English name at the END of the lesson, after the title, without a definition; the sentence says that a measurement hides it. Move it to c:3: «جایی از سیم‌پیچ که دمای آن از همه بیشتر است **داغ‌ترین نقطه** … نام دارد.»
c:30: «… که دمای میانگین را می‌دهد، دمای داغ‌ترین نقطه را نشان نمی‌دهد.» c:26: «نزدیک بودن آب به لایه $z$ کمکی به لایه $x$ نمی‌کند» → «نزدیک بودن آب به لایه $z$، افت دما در دو فاصله دیگر را کم نمی‌کند».

**53 (UNCLEAR)** i:23–29, i:31–35, i:45, i:82. (a) $v$ in the level is the effective speed: «سرعت مؤثر دیواره $v=0.0272$». (b) A-weighting ADDS decibels: «ضریب» → «تصحیح ($\mathrm{dB}$)». (c) «به این ضریب کمتر وابسته» has no owner → «به خطای تراز مطلق کمتر وابسته».
(d) «کمتر از گوش بیمار نشان دهد» → «کمتر از صدای کنار گوش بیمار نشان دهد».

## WISH

**54 (WISH)** z:20–28 (table). Relations are printed without a left side, and «بسامد مدها: $\sqrt{E/\rho}$» is no equality. Write $\Delta T=qd/k$, $Q=P/(\rho_wc_w\Delta T_w)$, $\theta=\theta_0/(1-\alpha\theta_0)$, $f\propto\sqrt{E/\rho}$, $p=\rho_ac_av$.

**55 (WISH)** z:30. The method is a paragraph of seven commands. Make it a numbered list; chapter 29 and the rule after chapter 16 ask for a method in steps.

## Special questions

**Title.** `outline/chapters.yml` («… نوفه صوتی و نیروها») is not good: «نوفه» is noise in a signal, and the glossary word for acoustic noise is «صدای گرادیان». The chapter prints another title («نیروها و صدا»), so the two disagree. The forces are the subject of chapter 29; here vibration is
taught. Proposal for both places: **«ساخت سیم‌پیچ گرادیان: عایق، خنک‌سازی، لرزش و صدا»**.

**The picture word.** `check_terms.py` reports z:130, «رسانایی گرمایی فاصله». Harmless: it is a conductance in W/K ($kA/d$), and the decision after chapter 5 reserves «رسانایی» for exactly this. Do not change the word; add its unit: «رسانایی گرمایی فاصله (بر حسب وات بر کلوین)», and give the row
`ok: "وات بر کلوین"`.

**«آزمون ضربه» and «آزمون چکش».** Both stay. «آزمون ضربه» is the electrical impulse test (ch. 23, glossary; also «پاسخ ضربه» in ch. 4). «آزمون چکش» is the mechanical test. It is now used once (z:55) and never introduced: introduce it in g:3 (row 43) and name it in the last row of table 30.5:
«آزمون چکش: پاسخ لرزش در بسامدهای مختلف».

| Concept | One word | State in the chapter |
|---|---|---|
| mode | «مد»، «مد ارتعاش»، «مد خمشی» | good; agrees with ch. 5 |
| vibration | «لرزش» in prose; «ارتعاش» only in «مد ارتعاش» | good; ch. 5, 15, 25, 29 use «لرزش» |
| natural frequency | «بسامد طبیعی» | «بسامدهای خودش/خود آن» (g:3), «بسامد مد» is fine |
| resonance | «تشدید»; heading and first use «تشدید مکانیکی» | no clash found: nuclei do not occur in the chapter; f:27 already writes it |
| stiffness / Young's modulus | «سختی» (N/m, or in general) / «مدول یانگ» (GPa) | mixed, row 33 |
| damping | «میرایی»، «نسبت میرایی» for $\zeta$ | table i:47 needs «نسبت میرایی» |
| bending | «خمش»، «خم شدن» | good |
| echo spacing | «فاصله اکوها»; for one value «فاصله اکوی ۰٫۵۲ میلی‌ثانیه» | good; never «فاصله» alone |
| impregnation | «آغشتن در خلأ» | good; b:17 «پر کردن رزین» → «آغشتن» |
| resin | «رزین»، first «رزین اپوکسی» | good |
| partial discharge | «تخلیه جزئی»; charge: «تخلیه بار الکتریکی» | b:43 «تخلیه داشت», b:59 «تخلیه را» → «تخلیه جزئی» |
| hot spot | «داغ‌ترین نقطه» | good; same as ch. 24; definition missing, row 52 |
| layer | «لایه» copper; resin is a «فاصله رزین», not «لایه رزین» | c:52, z:5 say «لایه رزین» |
| insulation | «عایق»; «پوشش» only for shielding and coatings | good; c:48 «لایه $z$ و پوشش آن» → «لایه $z$ و لایه پوششی آن» |
| void | «حفره» | ch. 23 has «حباب»; keep «حفره» |
| sound level | «تراز فشار صدا», short «تراز صدا» after one sentence that says so | sentence missing |
| cooling | «خنک‌سازی» (ch. 15, 29, 35) | title and z:116 «خنک‌کاری» |
| duty cycle | «نسبت زمان روشن» (ch. 31, 35) | row 18 |

**Lesson h, numbers that can go.** (1) h:14: both amplitudes; a reader who knows a maximum of 18.64 is surprised by 22.8, and only the 1 per cent matters: «گرادیان ذوزنقه‌ای هارمونیک‌های فرد هم دارد، ولی ضعیف‌ترند. دامنه بسامد پایه در دو قطار فقط حدود ۱ درصد فرق دارد (@sec-ch30-derivations).»
(2) h:20–21: the four squares, two roots and two ratios go into a table of three columns (قطار، نسبت بسامدها، بزرگ‌نمایی): 0.60 → 1.013 → 20; 0.52 → 1.170 → 2.7; one denominator stays as a worked line, the other is the reader's. (3) h:25: 890 and 1230 (elsewhere 886 and 1231): «مدهای بالاتر».
(4) h:41: only "from 25 to 10". (5) h:35: 949 and 962 stay, they are the argument. (6) $x$ as the ratio of frequencies clashes with the coil $x$, which stands in every lesson: write «نسبت بسامدها» in words.

**Headings.** a «جمع صفر، لوله خمیده» → «جمع نیروها صفر است، ولی لوله خم می‌شود». b:15 «حفره پیش از عایق جرقه می‌زند» → «تخلیه جزئی در حفره هوا». f «ساختن و آزمودن» → «مرحله‌های ساخت سیم‌پیچ و آزمون‌ها». f:16 «هر آزمون، یک عیب» (the table lists several) → «هر آزمون چه عیبی را پیدا می‌کند».
g → «لوله سیم‌پیچ با چه بسامدهایی می‌لرزد؟». h → «نیروی برابر، دو بسامد: نقش تشدید». The answers in z:72–92 repeat the short names; change them with the headings.

**Captions.** 30.4 does not give the result of the left picture: add «و لایه $x$ حدود ۴۵ کلوین گرم‌تر از آب است». 30.6: say what to see and give the amplitude (the curve shows about 113 dB at 962 Hz, the text 115): «با ۱۵ گیگاپاسکال، قطار ۰٫۶۰ و با ۲۰ گیگاپاسکال، قطار ۰٫۵۲ میلی‌ثانیه نزدیک یک قله
است.» 30.7: add the conclusion «هیچ روشی همه زنجیره را حذف نمی‌کند». Table 30.3: «: سرعت، افت فشار و اختلاف دمای دیواره و آب برای …»; its headers: «تعداد مدارهای موازی», «اختلاف دمای دیواره و آب».

## Glossary

- NEW `impact hammer test`, «آزمون چکش»: «ضربه کوتاه چکشی مجهز به نیروسنج به جسم و ثبت لرزش آن، برای یافتن بسامدهای طبیعی و میرایی.», first_chapter 30.
- `vibration mode`: → «الگوی جابه‌جایی جسم در نوسانی آزاد که همه نقطه‌های آن با یک بسامد نوسان می‌کنند.» (now «شکلی از نوسان»).
- `A-weighting`: «ضریبی» → «تصحیحی وابسته به بسامد، بر حسب دسی‌بل، که به تراز صدا افزوده می‌شود و حساسیت کمتر گوش به صدای بم را وارد می‌کند.»
- `partial discharge`: «تخلیه موضعی الکتریکی» → «تخلیه الکتریکی موضعی … بی‌آنکه دو رسانا به هم وصل شوند.»
- `protective trip` (ch. 35) speaks only of the RF pulse; widen: «قطع پالس یا جریان به فرمان مدار حفاظت خود تقویت‌کننده، …».
- `sound pressure level`: add «بر حسب دسی‌بل».
- «باند ممنوع» needs no row, but j:24–28 must define it: «بازه‌ای از بسامد که نرم‌افزار، گرادیان متناوب را در آن نمی‌پذیرد».

## Print faults

- p. 29 (table 30.9): «پوشش RF» beside the citation prints as «(Boulant et RF پوشش»: the Latin word lands inside the citation. Put the citation into its own column or write «پوشش رادیوفرکانس».
- p. 28: more than half of the page is empty before table 30.9; p. 13: a third is empty before table 30.2. Move a paragraph.
- p. 9 and 10: the self-test box of lesson a is split over two pages.
- Table 30.9 mixes Latin digits (column 3) and Persian digits (column 4). Table 30.1 likewise.
- p. 24: the peak at 1230 Hz rises above the axis limit of 130 dB; set `ymax=135`.
- p. 19 and 20: table 30.5 is split; «ردیف هفتم» (f:34) must be counted over the page break: name the row («ردیف مقاومت در بسامدهای کار»).
- g:21 uses $k$ for the spring, c for the thermal conductivity: one clause («اینجا $k$ سختی فنر است»).
- z:207: «گزارش [Wang et al. 2005] … بیشتر از ما است» compares a frequency with persons: «… از بسامدهای برنامه ما بیشتر است». z:206 «جواب بسته» → «جواب دقیق».

## New recurring faults, for all writers

1. An adjective of the SOUND is given to the sequence («قطار بلندتر», «توالی آرام»): «بلند» is long, «آرام» is slow. Name the sound.
2. "Reverses less" is a count; if the count is equal, it is a rate: «در هر ثانیه».
3. A heating time from cold is not a permitted time: state the starting temperature, the layer and the limit, and give the time from the working temperature.
4. A duty ratio per axis holds for one axis alone: say so in the caption.
5. A ratio of displacements is not compared with a ratio of speeds.
6. A table column has one quantity: «کیلوولت» and «کیلوولت بر میلی‌متر» never stand below each other.
7. «دمای پایدار» → «دمای پایا». «مقاومت متناوب» → «مقاومت در جریان متناوب».
8. A key idea on a threshold is tested against EVERY row of the lesson's table.

**For `picture-words.yml`:** «دمای پایدار» → «دمای پایا»؛ «(?:گرمای|مقاومت) متناوب» → «… در جریان متناوب»؛ «قطار (?:بلندتر|آرام‌تر)» → «قطاری با صدای بلندتر / کمتر»؛ «گرادیان‌اکو» → «اکوی گرادیانی»؛ «ناوبر» → «اکوی راهنما»؛ «سهم زمانی» → «نسبت زمان روشن»؛ «ضریب دی‌الکتریک» → «گذردهی
نسبی»؛ «عمق نفوذ» → «عمق پوستی»؛ «نوفه صوتی» → «صدای گرادیان»؛ «جای خالی میان» (دو قله) → «پاسخ میان دو قله». Run each on the whole book first. The trap «N برابر کمتر» does not find Latin digits nor «بار»: add `[0-9]+` and «هزار بار کمتر».

## Not checked

- No source was opened: rows 2, 3 and 34 rest on the printed text and on the notes in `references/refs.bib`. The physics and the design numbers were not recalculated, except the few sums named in rows 7, 11, 16, 17, 30, 40.
- Page 41 and 42 (reference list) were not read. References to other chapters print as `?@sec-…`; not counted.
- Chapters 31, 45, 54, 63 were searched for words only; 45, 54 and 63 are still the old text.
