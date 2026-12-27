# Chapter 29, review of the Persian editor

**Counts:** 11 WRONG, 25 MISLEADING, 16 UNCLEAR, 4 WISH; 56 rows. Then the table of terms, headings, glossary, print faults, new recurring faults, nicknames.

`main` is `chapters/29-gradient-coil-design.qmd`; `a:12` is line 12 of `chapters/29/_29-a-pair.qmd`, and so on for `b` to `m`, `z`. The text after
«Corrected» is ready to paste; where it is part of a sentence, the rest stays with its references. "Data" means that I read the number in
`diagrams/data/ch29-*.csv` or in a printed table. I did not recalculate the designs.

**General judgement.** The line of thought is good, most sentences are short and clear, and the group does not claim to have built anything. The faults form
six families: (1) sentences and labels on nerve stimulation that read as permission; (2) "the field lies along $B_0$", which the chapter itself disproves in
lesson b; (3) «کوتاه آمدن» of requirements, which in one question says the opposite; (4) «کناری» for "adjacent"; (5) two or three names for one thing
(«سپر RF», «نوسان کامل», «لایه درونی»); (6) bare number pairs («۴۵ و ۲۰۰») used as a name.

## WRONG

**1 (WRONG)** l:9, l:76 (question), z:101 (answer), also l:3. Now: «یک حلقه کامل دور تونل، میدانی در طول تونل می‌سازد که بر $B_0$ عمود است. پس جفت ماکسول اینجا به کار نمی‌آید.»؛ «میدان آن در طول تونل است … در بسامد تقریباً اثری ندارد». Problem: true only ON the axis. @eq-ch29-half of lesson b says that the same pair has $B_x=-\tfrac12Gx$, and across the bore that IS the component along $B_0$. The pair therefore makes a gradient along $B_0$ with half its efficiency. How I know: the chapter's own equation, and a Biot–Savart sum of mine (radius 0.14 m: 41.1 µT/m/A along the bore, −20.5 µT/m/A for $\partial B_b/\partial b$). The expert should confirm. Corrected l:9: «روی محور، میدان یک حلقه کامل در طول تونل است و بر $B_0$ عمود. ولی بیرون محور، طبق @eq-ch29-half، جفت ماکسول مؤلفه‌ای در راستای $B_0$ دارد که با $b$ تغییر می‌کند: $B_b=-\tfrac12Gb$. پس این جفت گرادیان طول تونل را نمی‌سازد. گرادیانی در راستای $B_0$ می‌سازد، با نصف کارایی. سیم‌های موازی محور، که در دستگاه بالینی فقط مدار را می‌بستند، اینجا میدانی عمود بر محور می‌سازند و مفیدند.» l:76: «۱. چرا جفت ماکسول در آهنربای هالباخ گرادیانی در طول تونل نمی‌سازد؟» z:101: «۱. مؤلفه‌ای از میدان آن که با $s$ تغییر می‌کند در طول تونل است و بر $B_0$ عمود؛ در بسامد تقریباً اثری ندارد. مؤلفه راستای $B_0$ آن با $b$ تغییر می‌کند، نه با $s$.» The reason for rejecting the pair must then be its efficiency or space, with a number.

**2 (WRONG)** h:77 (question). Now: «چرا گروه خطای خطی بودن را کوتاه آورد و نه میدان گردابی را؟» Problem: «کوتاه آوردن خطا» reads "made the error smaller". The group did the opposite: it accepted 6 instead of 5 per cent. Corrected: «چرا گروه خطای خطی بودن بزرگ‌تری را پذیرفت، ولی حد میدان گردابی را تغییر نداد؟»

**3 (WRONG)** h:23 (caption). Now: «شعاع و فاصله دو لایه از همه مؤثرترند». Problem: the figure above it disproves this. Data: 1 cm less between the layers +15 %, 1 cm more −10 %; but 20 cm shorter layers +36 %, sphere of 45 cm +23 %, error of 3 % +22 %. Corrected: «ولت‌آمپر سیم‌پیچ $x$ وقتی در هر ردیف فقط یک خواسته یا اندازه تغییر کند. کم کردن شعاع بیشترین کاهش را در میان طرح‌های دارای پوشش می‌دهد، و کوتاه کردن لایه‌ها بیشترین افزایش را. شعاع را اندازه بیمار تعیین می‌کند و طول را کرایوستات.»

**4 (WRONG)** f:3, f:13, f:42 (caption), f:69, z:89. Now: «بیست هزار آمپر در یک حلقه، ده هزار آمپر در جهت مخالف در حلقه کناری». Problem: data: +20.5 kA at 67.5 cm, **+1.6 kA** in the next loop, −10.1 kA two loops away. Figure 29.8 shows it to every reader. «حلقه‌های کناری» can also mean the loops at the edge (in the figure these are the large ones). Corrected f:3: «بیست هزار آمپر در آخرین حلقه و، دو حلقه آن‌طرف‌تر، ده هزار آمپر در جهت مخالف.» f:13: «جریان‌های بزرگ و مخالف در حلقه‌های نزدیک به هم، در کره تقریباً یکدیگر را خنثی می‌کنند.» f:42: «بدون جریمه، جریان حلقه‌ها بزرگ است و چند بار علامت عوض می‌کند. با جریمه، جریان هموار می‌شود و بیشینه آن به حدود یک‌یازدهم می‌رسد.» f:69: «چرا جواب بدون جریمه جریان‌های بزرگ و مخالف در حلقه‌های نزدیک به هم دارد؟» z:89: «میدان دو حلقه مجاور …». For wires (h:7, h:75): «دو سیم مجاور».

**5 (WRONG)** b:9 (caption), b:45 (key idea), j:59, z:3, z:81, z:107. Now: «میدان گرادیان $x$ در همه جا در راستای $B_0$ است و اندازه آن با $x$ تغییر می‌کند»؛ «میدان همه جا در راستای $B_0$ است و فقط اندازه آن …». Problem: two faults. (1) Lesson b proves that a second component across $B_0$ is unavoidable; the caption contradicts itself in its next sentence. (2) Not only the size changes: the sign does too (b:7 says so). Corrected b:9: «چپ: مؤلفه راستای $B_0$ که سیم‌پیچ گرادیان $x$ می‌سازد؛ مقدار و علامت آن با $x$ تغییر می‌کند. راست: میدان همراه در راستای $x$ که قانون‌های میدان آن را اجباری می‌کنند و با $z$ تغییر می‌کند.» b:45: «سیم‌پیچ گرادیان $x$ مؤلفه‌ای در راستای $B_0$ می‌سازد که مقدار و علامت آن با $x$ تغییر می‌کند؛ میدان همراه، عمود بر $B_0$، اجباری است. روی یک لوله …» j:59: «مؤلفه مفید میدان در راستای $B_0$ است و مقدار آن از $-x$ تا $+x$ از منفی به مثبت می‌رسد.» The same words in z:3, z:81, z:107.

**6 (WRONG)** k:42 (caption). Now: «این مقدارها توان دستگاه است». Problem: «توان» is power in watts, and the first row even contains a megavolt-ampere. Corrected: «: بیشترین مقدار اعلام‌شده برای هر محور. این‌ها بیشینه‌هایی است که سخت‌افزار می‌سازد، نه مقدارهایی که در هر توالی برای بیمار به کار می‌رود؛ حد تحریک عصب جداگانه بررسی می‌شود.»

**7 (WRONG)** h:52. Now: «تقویت‌کننده‌ای با **۱۲۰۰ آمپر و ۲۲۵۰ ولت** برای هر محور کافی است.» Problem: the table just above gives 1201 A for $y$, for cold copper; and h:66 says that resistance rises by 24 per cent when hot. «کافی» without a margin is a verdict. Corrected: «پس هر محور تقویت‌کننده‌ای با حدود **۱۲۰۰ آمپر و ۲۲۵۰ ولت** لازم دارد. این عددها حاشیه‌ای برای گرم شدن مس، سیم‌های رابط و اثر بسامد ندارند. مجموعه در فضای ۱۰ سانتی‌متری هم جا می‌شود، ولی فقط ۴ میلی‌متر تا دیواره تونل گرم باقی می‌ماند.» («۱۰ سانتی‌متر زهره» is ten centimetres of a person.)

**8 (WRONG)** main:3. Now: «زهره … حلقه میان این دو را برای سیم‌پیچ گرادیان کنار گذاشته است: ۱۰ سانتی‌متر در هر طرف.» Problem: figure 29.9 shows the RF coil and its shield in the same 10 cm; 65 mm remain for the gradient coil. «حلقه» is the loop of wire 52 times in this chapter. Corrected: «زهره، مهندس مکانیک گروه، روی نقشه فضای میان این دو را نشان می‌دهد: ۱۰ سانتی‌متر در هر طرف. سیم‌پیچ RF، پوشش آن و سیم‌پیچ گرادیان باید در همین فضا جا شوند.»

**9 (WRONG)** main:7 (opening question). Now: «چرا بهترین آرایش روی کاغذ، سیم‌هایی دارد که کسی نمی‌تواند بپیچد، و بیماری که پرش عضله حس می‌کند؟» Problem: the arrangement "has a patient"; «بیماری» reads "an illness". The twitch is not caused by the best arrangement on paper: j:63 gives another cause, and the CHOSEN coil has it. Corrected: «چرا نمی‌توان آرایشی را ساخت که روی کاغذ کمترین خطا را دارد؟ و چرا همین سیم‌پیچ می‌تواند باعث پرش ماهیچه بیمار شود؟» («پرش ماهیچه» as in chapter 15; also j:63.)

**10 (WRONG)** j:18, j:63. Now: «نزدیک شانه‌ها و شکم، میدان گرادیان … هنوز قوی است»؛ «در شانه‌ها و پهلوها میدان الکتریکی تا ۲٫۲ برابر آستانه می‌سازد». Problem: the model is a uniform elliptic cylinder: it has no shoulders, no abdomen and no place in the bore. Which part of a person lies 34 cm from the centre depends on what is imaged. Corrected j:18: «در فاصله ۳۴ تا ۳۶ سانتی‌متری مرکز، در راستای تونل، میدان گرادیان بیرون ناحیه خطی هنوز قوی است. اینکه کدام بخش بدن آنجا قرار می‌گیرد به ناحیه تصویربرداری بستگی دارد.» j:63: «چون برگشت کامل گرادیان با نرخ ۲۰۰ تسلا بر متر در ثانیه، در مدل ما و در پهلوهای استوانه، میدان الکتریکی را تا ۲٫۲ برابر آستانه میانگین می‌رساند.»

**11 (WRONG)** g:42 (table). Now: «بیشترین میدان شعاعی در سپر گرمایی، جریان پیوسته». Problem: on h:60 and in table 29.11 «پیوسته» means "running all the time". A reader takes «جریان پیوسته» for direct current. Meant is the sheet before it is cut into wires. Corrected: «بیشترین میدان شعاعی در سپر گرمایی، با جریان پخش‌شده». In h:42: «همان، پس از تبدیل به سیم». In e:42: «چند سیم جدا از هم، جریان پخش‌شده نیست.»

## MISLEADING: safety and nerve stimulation

**12 (MISLEADING)** m:34 (title of the example), m:38. Now: «**پالس مجاز از دید عصب.**» Problem: «مجاز» is a verdict, printed in bold for 80 per cent of an AVERAGE in a cylinder model, one axis alone; a nerve has no point of view. Corrected: «**مقایسه یک برگشت کوچک با حد ۸۰ درصد در مدل.**» Answer: «… نسبت ۰٫۸۰ است: درست روی حد، بدون هیچ حاشیه. این نتیجه مجوز نیست. مدل فقط یک محور دارد و آستانه آن میانگین افراد است؛ کسی می‌تواند در مقدار کمتر هم تحریک را حس کند.»

**13 (MISLEADING)** j:65. Now: «نوسان‌های کوتاه و کوچک می‌توانند نرخ ۲۰۰ داشته باشند. … نرم‌افزار دستگاه باید نرخ را پایین بیاورد: در سیم‌پیچ $y$ تا حدود یک‌چهارم.» Problem: permission without a number, and then a number that reads as sufficient. Corrected: «در این مدل، برگشت سیم‌پیچ $y$ با نرخ ۲۰۰ فقط وقتی از ۸۰ درصد آستانه کمتر می‌ماند که از $-9$ تا $+9$ میلی‌تسلا بر متر یا کوچک‌تر باشد. در برگشت کامل، نرخ همین سیم‌پیچ باید کمتر از یک‌چهارم ۲۰۰ باشد تا از این ۸۰ درصد بیشتر نشود. این عددها فقط برای یک محور و یک مدل است. حد واقعی دستگاه را آزمون طبق استاندارد تعیین می‌کند و نرم‌افزار دستگاه باید از گذشتن از آن جلوگیری کند.»

**14 (MISLEADING)** j:28. Now: «گروهی از افراد در مقدار کمتری هم تحریک را حس می‌کنند. در حالت کاری عادی، حد ۸۰ درصد آستانه است.» Problem: side by side, the second sentence reads as the cure for the first: below 80 per cent nobody feels anything. Add after it: «این حد هم تضمین نمی‌کند که هیچ‌کس تحریک را حس نکند.» Say «آستانه میانگین» here, in j:39–44 and in z:5.

**15 (MISLEADING)** j:42 (table row), j:44 (caption). Now: «بیشترین نرخ تغییر برای ۸۰ درصد آستانه»؛ «هر سه سیم‌پیچ … از آستانه مدل بیشترند». Problem: the row is read alone as a permitted slew rate; a coil is not larger than a threshold. Corrected row: «نرخی که در مدل، در برگشت کامل یک محور، به ۸۰ درصد آستانه میانگین می‌رسد». Caption: «: در برگشت کامل با نرخ ۲۰۰ تسلا بر متر در ثانیه، میدان الکتریکی هر سه سیم‌پیچ از آستانه میانگین مدل بیشتر است. هیچ یک از این عددها حد مجاز برای انسان نیست.»

**16 (MISLEADING)** j:46–49 (warning box). Now: heading «این عددها مجوز نیست»؛ «در شدت‌های بسیار بیشتر قلب نیز در خطر است». Problem: the heading does not name the danger; the prohibition stands fourth. Corrected heading: «خطر تحریک عصب و قلب؛ این محاسبه مجوز نیست». Text: «**هیچ‌کس نباید بر پایه این محاسبه گرادیان را روی انسان به کار گیرد.** تحریک عصب می‌تواند دردناک باشد، و تغییر بسیار شدیدتر میدان می‌تواند قلب را تحریک کند. مدل ما یک استوانه یکنواخت است و هر محور را جدا بررسی می‌کند؛ وقتی دو یا سه محور هم‌زمان تغییر کنند، میدان‌ها با هم جمع می‌شوند. این فهرست خطرها کامل نیست. حدها در @sec-ch37 و @sec-ch63 آمده است.»

**17 (MISLEADING)** main:20. Now: «هیچ محاسبه آن اجازه ساختن یا وصل کردن سیستم گرادیان برای انسان نیست. … آزمون‌ها و تأیید طبق استاندارد لازم است.» Problem: broken chain; no «نباید»; "tests are needed" sounds like a formality. Corrected: «این فصل یک تمرین طراحی روی کاغذ است و هیچ محاسبه آن مجوز ساخت نیست. **هیچ‌کس نباید سیم‌پیچ گرادیانی را که بر پایه این فصل ساخته شده است برای انسان به کار ببرد.** تغییر سریع گرادیان می‌تواند **تحریک عصب محیطی** (@sec-ch15) و درد ایجاد کند. جریان و ولتاژ این سیم‌پیچ‌ها نیز کشنده است.» (The chapter names 2 kV and 1200 A and never says that they kill.)

**18 (MISLEADING)** k:26 (heading of the box). Now: «مرز دانش: میدان همراه به سود بیمار». Problem: a promise of benefit to a patient, over a result that the box itself calls a calculation; also the added field is a uniform field, not the "companion field" as lesson b defines it. Corrected: «مرز دانش: محاسبه کمترین میدان الکتریکی در سر».

**19 (MISLEADING)** j:14. Now: «آستانه یک سیم‌پیچ بدن را با اختلاف حدود ۵ درصد … پیش‌بینی کردند». Problem: reads as "our model is right within 5 per cent", for a coil that nobody tested. Add: «این دقت برای همان سیم‌پیچ‌ها و میانگین همان داوطلبان است، نه برای سیم‌پیچ ما یا برای یک فرد.» And «آستانه تحریک داوطلبان در یک سیم‌پیچ بدن», because a coil has no threshold.

**20 (MISLEADING)** i:3. Now: «نیلوفر کنار دستگاه ۳ تسلای بیمارستان ایستاده است. هنگام اسکن صدایی مانند چکش می‌آید.» Problem: a professional stands beside the running scanner; six paragraphs later the text says that this noise harms hearing. Corrected: «نیلوفر در اتاق فرمان بیمارستان نشسته است. هنگام اسکن، از پشت در بسته هم صدایی مانند چکش می‌آید.»

**21 (MISLEADING)** i:33. Now: «قاعده محافظت از گوش در @sec-ch15 آمد.» Problem: the rule is only pointed at. Corrected: «صدای دستگاه می‌تواند به شنوایی آسیب بزند. هیچ‌کس نباید بدون محافظ گوش هنگام اسکن در اتاق دستگاه بماند، مگر آنکه صدای همان توالی اندازه‌گیری شده و کمتر از حد باشد (@sec-ch15).»

**22 (MISLEADING)** z:121 (answer 9). Now: «حد عصب هم با تقویت‌کننده قوی‌تر عوض نمی‌شود.» Problem: true, but the 105 mT/m printed two lines before is left standing as the result. Corrected: «این ۱۰۵ میلی‌تسلا بر متر فقط حد تقویت‌کننده است. حد تحریک عصب این سیم‌پیچ محاسبه نشده است و با تقویت‌کننده قوی‌تر بالا نمی‌رود.»

## MISLEADING: other

**23 (MISLEADING)** g:9. Now: «یک میلی‌ثانیه پس از پایان آن هنوز ۴۴ درصد گرادیان کم است.» Problem: also reads "44 per cent of gradient is little". Corrected: «یک میلی‌ثانیه پس از پایان افزایش، گرادیان هنوز ۴۴ درصد کمتر از مقدار خواسته‌شده است.» Same base in g:43: «کمبود گرادیان … (درصد گرادیان خواسته‌شده)».

**24 (MISLEADING)** g:47. Now: «پوشش بیشتر از خود گرادیان خرج دارد … بدون آن، دستگاه کار نمی‌کند.» Problem: garden path («پوشش بیشتر» = more shielding). Corrected: «ولت‌آمپری که پوشش می‌افزاید از ولت‌آمپر سیم‌پیچ بدون پوشش بیشتر است، چون فاصله دو لایه کم است. ولی بدون پوشش، گرادیان درون کره بسیار دیر به مقدار خواسته‌شده می‌رسد.»

**25 (MISLEADING)** g:24, g:49–51, z:28, z:175. Now: «میدان باقی‌مانده در مرکز» and, half a page later, the heading «باقی‌مانده» with «۱٫۳ درصد باقی‌مانده کوچک است، ولی کند». Problem: one word, two things: the wanted field that is left, and the unwanted eddy field that is left; and a "slow" residue. Corrected: table g:23 «میدان مرکز با پوشش، به درصد میدان بدون پوشش»؛ heading «میدان گردابی پس از پوشش»؛ g:51 «کمبود ۱٫۳ درصدی کوچک است، ولی آهسته از میان می‌رود: ثابت‌های زمانی بزرگ‌ترین جمله‌های آن ۵۸ و ۱۰۵ میلی‌ثانیه است.»

**26 (MISLEADING)** f:58. Now: «مجهول‌های آن‌ها ۱۰ موج سینوسی یا کسینوسی $p(z)$ در هر لایه است، نه حلقه.» Problem: the unknowns are not waves but ten numbers; $p(z)$ looks like the name of one wave. Corrected: «در این طرح‌ها $p(z)$ هر لایه جمع ۱۰ موج سینوسی یا کسینوسی است و مجهول‌ها دامنه این موج‌ها هستند، نه جریان حلقه‌ها.» Also «جواب آن یکتاست» → «اگر جوابی باشد، یکتاست».

**27 (MISLEADING)** f:54. Now: «این تغییر بهایی ندارد.» Problem: the error rises from 0 to 0.025 per cent in the same sentence. Corrected: «بهای این تغییر ناچیز است.»

**28 (MISLEADING)** h:56. Now: «سه عدد مستقل داریم. … پس طرح ما از هر دو ضعیف‌تر است.» Problem: the text gives two machines, not three numbers; «ضعیف‌تر» of a coil with the same gradient has no meaning, and the reader is not told whether a large $L/R$ is good. Corrected: «دو سیم‌پیچ واقعی برای مقایسه داریم. … نسبت $L/R$ آن ۵٫۱ میلی‌ثانیه است و نسبت ما ۳٫۵؛ یعنی برای همان انرژی میدان، سیم‌پیچ ما گرمای بیشتری تولید می‌کند. پس طرح ما به ولت‌آمپر بیشتری از دستگاه نخست نیاز دارد و گرمای بیشتری از سیم‌پیچ دوم می‌سازد.»

**29 (MISLEADING)** c:49. Now: «با شش سیم نمی‌توان همه جمله‌ها را حذف کرد. باید جای هر سیم آزاد باشد.» Problem: there are four saddles of six TURNS, not six wires; the second sentence reads "the place of every wire must stay empty". Corrected: «با چهار زین که همه دورهای هر کدام در یک جا جمع شده‌اند، نمی‌توان همه جمله‌ها را حذف کرد. باید بتوانیم جای هر دور را جدا انتخاب کنیم.»

**30 (MISLEADING)** i:37. Now: «میدان یکنواخت نیروی کل ندارد، ولی می‌تواند سیم‌پیچ را بچرخاند.» Problem: a field does not have a force; "can turn the coil" is a motion. Corrected: «نیروی کل میدان یکنواخت بر سیم‌پیچ صفر است، ولی گشتاور نیروی آن می‌تواند صفر نباشد.» Key idea i:41: add the condition «در میدان یکنواخت».

**31 (MISLEADING)** d:48. Now: «یک سازنده دو دستگاه خود را با یک تقویت‌کننده … می‌راند». Problem: one amplifier for two machines. Corrected: «یک سازنده در دو دستگاه خود یک نوع تقویت‌کننده به کار می‌برد: ۹۰۰ آمپر و ۲۲۵۰ ولت برای هر محور». Caption d:55: «با یک نوع تقویت‌کننده».

**32 (MISLEADING)** f:17. Now: «درس پیش از این، معیار را داد: ولت‌آمپر». Problem: it was not the lesson before (that is e) but d. Corrected: «معیار را در @sec-ch29-d-volts یافتیم: ولت‌آمپر».

**33 (MISLEADING)** l:57–63 (table and caption). Now: rows «یک سطر در هر نیم ثانیه», caption «سطر آخر ۲٫۵ میلی‌ثانیه با ۱۰ و ۴ میلی‌ثانیه با ۳٫۶۷ …». Problem: «سطر» is the line of $k$-space in the table and the row of the table in its caption; «با ۱۰» has no unit. Corrected: «: در ردیف آخر، هر نیم ثانیه یک سطر فضای $k$ ثبت می‌شود؛ گرادیان ۲٫۵ میلی‌ثانیه ۱۰ میلی‌تسلا بر متر و ۴ میلی‌ثانیه ۳٫۶۷ میلی‌تسلا بر متر است. …»

**34 (MISLEADING)** l:71 (key idea). Now: «گرمای میانگین گرادیان، نه بیشینه آن، حد اصلی است.» Problem: «بیشینه آن» can be the maximum of the heat; and l:55 rests on "all heat reaches the magnet". Corrected: «در محاسبه ما برای آهنربای دائمی، توان میانگین سیم‌پیچ زودتر از گرادیان بیشینه کار دستگاه را محدود می‌کند، چون گرما میدان را تغییر می‌دهد.»

**35 (MISLEADING)** k:1, k:35, k:46, k:51, m:4, z:99. Now: «سیم‌پیچ سر», «سیم‌پیچ بدن». Problem: in chapters 14, 32 to 35 «سیم‌پیچ سر» is an RF coil. This chapter has both kinds in one figure. Corrected: «سیم‌پیچ گرادیان سر»، «سیم‌پیچ گرادیان تمام‌بدن» in heading, caption, key idea, questions and table; the short form only inside a paragraph that has just used the long one.

**36 (MISLEADING)** e:42. Now: «نزدیک سیم‌ها میدان موج دارد.» Problem: suggests a wave in time, beside a lesson on "waves" of current. Corrected: «نزدیک سیم‌ها، میدان از سیمی به سیم بعد کم و زیاد می‌شود.»

## UNCLEAR

**37 (UNCLEAR)** j:3, j:65, h:3, l:34 (heading), l:65, m:4, m:12, d:18. Now: «دستگاه ۴۵ و ۲۰۰ دارد»؛ «آیا ۱۰ و ۳۰ شدنی است؟»؛ «برای ۴۵ و ۲۰۰، ۲٫۳۶ مگاولت‌آمپر». Problem: number pairs as nicknames; three numbers in a row cannot be parsed in print. Corrected: speech of Hadi may stay if the first use has units: «پس دستگاه ما ۴۵ میلی‌تسلا بر متر و ۲۰۰ تسلا بر متر در ثانیه دارد.» Heading: «آیا گرادیان و نرخ دستگاه رومیزی دست‌یافتنی است؟» m:4: «و برای ۴۵ میلی‌تسلا بر متر با نرخ ۲۰۰ تسلا بر متر در ثانیه به ۲٫۳۶ مگاولت‌آمپر نیاز دارد.»

**38 (UNCLEAR)** j:44, j:63, z:5, j:70. Now: «نوسان کامل»، «نوسان‌های بزرگ». Problem: never defined; chapter 15 calls it «برگشت» (43 times). Corrected: at j:32 «این **برگشت کامل** از $-45$ تا $+45$ میلی‌تسلا بر متر …», then «برگشت کامل» and «برگشت‌های بزرگ» everywhere.

**39 (UNCLEAR)** h:21, h:25, l:53 (heading), z:33. Now: «کدام خواسته باید کوتاه بیاید؟»؛ «آنچه باید کوتاه بیاید». Problem: a requirement that "gives in"; beside lengths it reads "must be short". Corrected: h:21 «از کدام خواسته می‌توان کاست؟»؛ l:53 «گرمای سیم‌پیچ و میدان آهنربا»؛ z:33 «بگویید کدام خواسته را کم می‌کنید و چرا».

**40 (UNCLEAR)** g:15, g:21, g:25, g:33, z:28, z:62. Now: «موجی بسیار بلندتر از شعاع»، «موج بلند». Problem: "tall wave". Corrected: «موجی با طول موج بسیار بزرگ‌تر از شعاع», then «موج با طول موج بزرگ»; row z:28 «پوشش، طول موج بزرگ».

**41 (UNCLEAR)** e:34 (caption) and the label in the figure. Now: «هر جا $\psi$ از یک نیم‌پله ۱۲۰۰ آمپری می‌گذرد». Problem: a half step of 1200 A is 600 or 1200? Corrected: «جریان پخش‌شده به نوارهای ۱۲۰۰ آمپری تقسیم می‌شود. در وسط هر نوار، جایی که $\psi$ برابر ۶۰۰، ۱۸۰۰، ۳۰۰۰ آمپر و مانند آن است، یک حلقه سیم با ۱۲۰۰ آمپر قرار می‌گیرد. هر جا شیب $\psi$ تندتر است، سیم‌ها به هم نزدیک‌ترند. …» Label: «نقطه سبز: وسط هر نوار ۱۲۰۰ آمپری».

**42 (UNCLEAR)** e:46 (key idea). Now: «با خط‌های هم‌مقدار و پله یکسان تقسیم کنیم». Problem: "lines of equal value and an equal step" of what? Corrected: «اگر خط‌های هم‌مقدار تابع جریان را با پله‌های یکسان رسم کنیم، هر خط جای یک سیم است و جریان همه سیم‌ها برابر همان پله است.»

**43 (UNCLEAR)** a:54–66. Now: heading «خطای خطی بودن», then «خطا ۳ درصد است». Problem: chapter 15 calls the phenomenon «ناخطی بودن گرادیان»; the percentage has no base until eight lines later. Corrected: «این انحراف همان ناخطی بودن گرادیان است (@sec-ch15). میدان در $z=20$ سانتی‌متر ۸٫۷۳ میلی‌تسلا است، نه ۹٫۰۰: ۳ درصد کمتر از مقدار خطی. … بزرگی آن را با یک عدد می‌سنجیم و **خطای خطی بودن** می‌نامیم: …»

**44 (UNCLEAR)** a:20. Now: «دو جمله با هم جمع می‌شوند». Problem: in @eq-ch29-pair there is a minus sign between them; the reader needs the reason. Corrected: «در مرکز، شیب دو جمله هم‌علامت است و با هم جمع می‌شود».

**45 (UNCLEAR)** d:36. Now: «سیم‌پیچ دوم هادی تقویت‌کننده کوچک‌تری نمی‌خواهد؛ فقط ولت و آمپر را جابه‌جا کرده است. … با هم‌ارزی انرژی $\tfrac12LI^2$». Problem: «سیم‌پیچ … هادی» (standing rule); "moves volts and amperes". Corrected: «پس سیم‌پیچ دوم به تقویت‌کننده کوچک‌تری نیاز ندارد: جریان نصف و ولتاژ دو برابر شده است. … چون انرژی میدان $\tfrac12LI^2$ است، $L/\eta^2$ دو برابر انرژی میدان در گرادیان یک تسلا بر متر است.»

**46 (UNCLEAR)** g:37. Now: «حد دوم ۲ درصد $GR$، درست پس از یک پله، است.» Problem: verb lost. Corrected: «حد دوم این است: درست پس از یک پله، میدان جریان‌های گردابی در کره از ۲ درصد $GR$ بیشتر نباشد.»

**47 (UNCLEAR)** i:23, i:13. Now: «این نیرو حدود ۹ تن است.» Problem: a force in tonnes, and in the next line «وسط لوله به یک سو». Corrected: «این نیرو با وزن جسمی به جرم حدود ۹ تن برابر است.»

**48 (UNCLEAR)** i:3, h:13 (bold), g:60. Now: «هر سیم آن نیرو می‌بیند»؛ «**برنامه سیم را نمی‌شناسد …**»؛ «به گرادیان آسیب می‌زند». Problem: wires that see, programs that know, harm to a gradient. Corrected: «ولی به هر سیم آن نیرو وارد می‌شود»؛ «**تا حد فاصله سیم‌ها را در مسئله ننویسیم، برنامه آن را رعایت نمی‌کند.**»؛ «چرا کمبود گرادیان بیشتر از سپر گرمایی است تا از دیواره فولادی؟»

**49 (UNCLEAR)** f:29, f:38 (heading), f:40, f:44, f:52, f:58. Now: «وزن» for $\beta$; «انتخاب وزن». Problem: weight in newtons stands in lesson i; chapters 3 and 6 say «ضریب جریمه», and `picture-words.yml` already lists «وزن جریمه». Corrected: «ضریب جریمه» everywhere; heading «انتخاب ضریب جریمه». (In chapter 3 the coefficient is $\beta^2$: «$\beta$ همان پارامتر @sec-ch03 است و ضریب جریمه $\beta^2$».)

**50 (UNCLEAR)** l:16, i:27. Now: «از یک سر تونل تا سر دیگر»؛ «دو سر آن». Problem: this chapter has heads. Corrected: «از یک انتهای تونل تا انتهای دیگر»؛ «دو انتهای آن».

**51 (UNCLEAR)** k:23. Now: «بسامد همه سر جابه‌جا می‌شود.» Problem: "frequency of all heads"; a number changes, it does not move (rule of chapter 3). Corrected: «بسامد سیگنال در سراسر سر تغییر می‌کند. این تغییر باید محاسبه و اصلاح شود.»

**52 (UNCLEAR)** f:3, f:45, h:3, h:41 and others. Now: «کره ۴۰ سانتی‌متری». Problem: radius or diameter? $R=0.20$ stands in z:213 only. Corrected at first use (a:66): «در کره تصویربرداری، به قطر ۴۰ سانتی‌متر ($R=0.20$ متر)». The colour name in k:9 is right.

## WISH

**53 (WISH)** main:5. Now: «و وقتی ساختیدش، بیمار چه حس می‌کند؟» The machine exists on paper only (`story.md`): «و اگر روزی چنین سیم‌پیچی ساخته شود، بیمار چه حس می‌کند؟»

**54 (WISH)** z:38, z:46: «برای یک آزمایش می‌سازیم» → «برای یک آزمایش طراحی می‌کنیم». Otherwise nobody winds or measures a paper coil. l:28–32 («می‌گذاریم»، «جا نمانده است») describe a machine in construction: add «روی کاغذ» once in l:30.

**55 (WISH)** h:3: «سپس هادی دو عدد دیگر را چاپ می‌کند.» The reader is not told which: «سپس هادی ولت‌آمپر و چگالی جریان را هم چاپ می‌کند.»

**56 (WISH)** h:66: «پس باید آب آن را ببرد.» → «پس آب باید این گرما را از سیم‌پیچ بگیرد و بیرون ببرد.»

## Table of terms

"Once, bold, English" is asked for the term in the BOOK. Searched: the finished chapters named in the task, by word count.

| Concept | Write | Not | Reason and search | Once, bold, with English? |
|---|---|---|---|---|
| gradient coil | سیم‌پیچ گرادیان | پیچه، کویل | chapters 1, 5, 7, 8, 13, 15, 20 to 27, 32, 33; no rival word | **No, nowhere in the book**, and no glossary row. Introduce in main:3 or a:3 |
| saddle coil | سیم‌پیچ زینی؛ «زین» for one of the four | – | chapter 33 uses «سیم‌پیچ زینی», «زوج زینی» | **No.** Introduce in c:5: «هر کدام یک **سیم‌پیچ زینی** ([saddle coil]{.ltr}) است و آن را کوتاه «زین» می‌نامیم» |
| stream function | تابع جریان | – | only here | Yes, e:18 |
| contour | خط هم‌مقدار تابع جریان | خط، کانتور | chapter 20: «خط هم‌اندازه میدان» is only for a field strength, so no clash. Now used once, in e:46, never introduced | **No.** Introduce in e:32: «این خط‌ها را **خط‌های هم‌مقدار** ([contour lines]{.ltr}) می‌نامیم» |
| turn / winding / loop | دور / سیم‌پیچ (object), پیچیدن (act) / حلقه | سیم for a turn; «حلقه» for the annular space | «دور» and «حلقه» in chapters 7, 22, 23, 32 have these meanings. «دور» is also "around" and "far" here: «کمان برگشت دور است» (c:5) → «کمان برگشت از مرکز فاصله زیادی دارد» | everyday words; no introduction needed |
| lobe of wires | دسته | چشم | here four per layer; used from e:36 on | fine, defined by the figure |
| wire pitch | فاصله سیم‌ها (centre to centre) | گام | chapter 23 has «گام سیم» once, chapter 21 «گام تاب»; «گام» is the time step elsewhere | **Say once "centre to centre"** (h:7); 2.3 mm = 0.8 copper + 1.5 gap needs it |
| active shielding / shield layer | پوشش فعال (method)؛ سیم‌پیچ پوششی (coil)؛ لایه پوششی (its layer) | سپر | decisions, chapters 8, 20, 22 | Yes, chapters 8 and 22. g:3 must recall it in half a sentence |
| thermal shield | سپر گرمایی | «سپر سرد» | chapters 8, 10, 25. «سپر سرد» g:9, «سپر گرمایی سرد» g:3, g:60: drop «سرد» or write «که سرد است» | Yes, chapter 10 |
| RF shield | **پوشش RF** | **سپر RF** (l:30, l:32, z:189, figure room) | glossary row «پوشش RF», chapter 33 throughout. In this chapter it stands beside «سپر گرمایی» | Yes, chapter 33 |
| residual field | میدان گردابی پس از پوشش | باقی‌مانده | «باقی‌مانده» is the residual of least squares (3) and the wanted field in g:24; row 25 | not a term |
| current density | چگالی جریان؛ here «چگالی جریان سطحی» (A/m) | – | chapters 1, 20, 21: A/m² | Chapter 1 yes; the **surface** density is not introduced: e:22 needs bold, English and «آمپر بر متر، نه آمپر بر متر مربع» |
| efficiency of a coil | کارایی گرادیان | بازده | chapter 33 «بازده فرستادن», chapter 25 «بازده» for a ratio. Keep both; at a:26 add «این نسبت درصد نیست» | Yes, a:26 |
| slew rate | نرخ تغییر گرادیان؛ short «نرخ» after a full use | سرعت | chapters 13 to 15 | Yes, chapter 13 |
| rise time | زمان افزایش | زمان بالاروی | chapter 8 «زمان افزایش»; chapter 15 «بالاروی» is the ramp itself. Here «ولتاژ در پایان افزایش» → «در پایان بالاروی» | **No** glossary row; the text needs it only once |
| duty cycle / mean power | توان میانگین؛ «چرخه کار» only for the time ratio | گرمای میانگین (z:66, l:71) | chapters 4, 22, 33, 35: «توان میانگین»; chapter 25: «چرخه کار» | duty cycle does not occur here: leave it to chapter 31 |
| volt-ampere | ولت‌آمپر | توان (z:121 «توان تقویت‌کننده ۲٫۷ مگاولت‌آمپر») | only here, 31 uses | **No.** Introduce at d:30: product of the peak voltage and peak current, not the heat |
| target field method | روش میدان هدف | میدان‑هدف | only here | Yes, f:7 |
| regularisation | منظم‌سازی؛ جریمه؛ ضریب جریمه | وزن | chapters 3, 6, 27 | Yes, chapter 3; row 49 |
| torque / force | گشتاور نیرو / نیرو | گشتاور alone | chapters 7, 8, 11, 22, 26. All 12 uses here are right | everyday; right |
| nerve stimulation | تحریک عصب محیطی, then «تحریک عصب» | – | chapter 15. The full term **never** occurs in chapter 29 | Yes, chapter 15; put the full term in main:20 and j:12 |
| threshold | آستانه تحریک؛ «آستانه میانگین» | حد (the limit is 80 per cent of it) | chapter 15 | main:24 and j:12 write «حد عصب» for both: «آستانه» or «حد» |
| rheobase | رئوباز | – | only here | Yes, j:28 |
| asymmetric coil | سیم‌پیچ گرادیان نامتقارن | – | only here; «متقارن» and «قرینه» both occur for the opposite (i:41 «قرینه», k:7 «متقارن») → «متقارن» for the coil, «قرینه» for two parts that mirror each other; noun «تقارن», not «قرینگی» (5 times, only in this chapter) | **Yes, k:11.** The tool is wrong, see below |
| linearity / non-linearity | خطی بودن / ناخطی بودن گرادیان؛ the number: خطای خطی بودن | غیرخطی | chapter 15 | Chapter 15 yes; row 43 |
| region of linearity | ناحیه خطی | کره خطی (d:46, m:18) | the finished chapters have «کره تصویربرداری» (23, 26) and «ناحیه تصویربرداری» (20). Here: «کره تصویربرداری» = the sphere on which the error is stated; «ناحیه خطی» = where the field is linear enough | **No.** Introduce in a:66 |
| Faraday's law | قانون فارادی | قانون فاراده (j:12) | «فارادی» 22 times in chapter 7, also 8, 13, 15, 33 and the glossary; «فاراده» only in 20, 21 and here | chapter 7 |
| main layer | لایه اصلی | لایه درونی (figures contours, density) | text uses «اصلی» only | – |

**Why `check_terms` flags «سیم‌پیچ گرادیان نامتقارن».** The chapter is right: k:11 has the term in bold with `[asymmetric gradient coil]{.ltr}`. The fault is in
`tools/check_terms.py`, function `taught()`. It looks for bold text with `\*\*(.+?)\*\*` in the raw file, code blocks included. The program in f:35 contains
`beta**2`, one lone `**`. From there on every pair is shifted by one, and the tool takes the text BETWEEN two bold words for the bold text. Tested: with the
code blocks removed, the term is found and the chapter has no finding at all. The shift also works the other way: «رئوباز» (after line f:35) passes only
because the word occurs somewhere in the unbolded text. So the tool can miss a real fault in every chapter that prints a Python power. Remedy, for the
coordinator: in `taught()`, first line, `raw = re.sub(r"```.*?```", " ", raw, flags=re.S)` (and inline code). Do not change the chapter for it.

**Bold a second time.** b:19 «میدان همراه» (introduced in chapter 7): no bold.

## Title and headings

| Place | Now | Proposal | Why |
|---|---|---|---|
| title (also `outline/chapters.yml`) | طراحی سیم‌پیچ گرادیان: روش میدان‑هدف/تابع‑جریان و پوشش فعال | **طراحی سیم‌پیچ گرادیان: از میدان خواسته‌شده تا آرایش سیم** | slash and two hyphens that the text never uses; three unknown terms. If the terms must stay: «طراحی سیم‌پیچ گرادیان: میدان هدف، تابع جریان و پوشش فعال» |
| b | شکل میدان: جهت $B_0$ و میدان همراه | جهت میدان گرادیان و میدان همراه | the lesson is not about the direction of $B_0$ |
| d | ولت، آمپر و شعاع | ولتاژ، جریان و شعاع سیم‌پیچ | units are not the subject |
| f | روش میدان هدف و جریمه انرژی | keep | |
| g | پوشش فعال | پوشش فعال و جریان گردابی کرایوستات | says against what; three other shields in the book |
| g, sub | فکر اصلی با یک موج | جریان پوششی برای یک طول موج | |
| h | طرحی که می‌توان ساخت | **حد فاصله سیم‌ها و طرح نهایی** | "a design that can be built" is a promise; z:233 says that the checks do not show it. Then the label z:93 «طرح نهایی» |
| h, sub | بهترین طرح روی کاغذ | طرح با کمترین خطا | |
| j | تحریک عصب و پاسخ پرسش | تحریک عصب و پاسخ پرسش فصل | |
| k | درس تکمیلی: سیم‌پیچ سر | درس تکمیلی: سیم‌پیچ گرادیان سر | row 35 |
| k, sub | سر در مرکز، شانه در راه؛ بهای قرینگی ازدست‌رفته | چرا سیم‌پیچ گرادیان سر نامتقارن است؛ گشتاور نیرو و میدان همراه بدون تقارن | riddles |
| l, sub | آیا ۱۰ و ۳۰ شدنی است؟ / آنچه باید کوتاه بیاید | rows 37, 39 | |

## Glossary (for the coordinator)

- New rows, first_chapter 29: gradient coil «سیم‌پیچ گرادیان» («سیم‌پیچی که مؤلفه‌ای از میدان در راستای $B_0$ می‌سازد و مقدار آن با مکان، تا حد ممکن خطی، تغییر می‌کند»); saddle coil «سیم‌پیچ زینی»; contour line of the stream function «خط هم‌مقدار تابع جریان»; surface current density «چگالی جریان سطحی» (A/m); volt-ampere «ولت‌آمپر»; region of linearity «ناحیه خطی».
- 879 stream function: «برابر جریانی است که از میان آن دو نقطه می‌گذرد»: right; add the unit, «یکا: آمپر».
- 881 Maxwell pair: «گرادیان محوری می‌سازند» → «گرادیانی در راستای محور می‌سازند و جمله مرتبه سوم خطای آن صفر است».
- 882 Golay coil: add the places, «در ۰٫۳۹ و ۲٫۵۷ برابر شعاع از صفحه میانی»; without them any four saddles would be a Golay coil.
- 885 rheobase: «کمترین میدان الکتریکی که … عصب را تحریک می‌کند» → «آستانه میدان الکتریکی برای تحریک عصب، وقتی تغییر گرادیان بسیار طولانی باشد؛ در این کتاب، میانگین افراد». "The least field" reads as safe below it.
- 46 gradient power amplifier: «راننده‌ٔ» has a forbidden ezafe mark: «منبع جریان پرتوانی که سیم‌پیچ گرادیان را می‌راند».
- 201 geometric distortion: «ناخطی‌بودن گرادیان یا خارج‌تشدید» → «ناخطی بودن گرادیان یا انحراف بسامد از تشدید».

## Print

- p24 (fig 29.9): labels «سپر ۳۸۰ RF» and «سیم‌پیچ ۳۶۰ RF»: the number stands between the two parts of the name. Write «پوشش RF، ۳۸۰» with RF inside `\lr`, and check it with `fig_words.py`.
- p20 (fig 29.7), p37 (fig 29.16), p14 (fig 29.4), p11 (fig 29.3): two pictures; the caption must begin with «راست:» (decision after volume 1). Fig 29.4 begins with «چپ:», 29.16 ends with «(راست)», 29.3 and 29.7 name no side.
- p27 (fig 29.10): red dashed line = the paper design, black dashed line = the limit; the label says «خط‌چین» for the limit only. Label: «خط‌چین سیاه».
- p39: «در @sec-ch26، ۱۲ وات گرما» puts two numbers side by side: «۱۲ وات گرما، طبق @sec-ch26، …». Same in m:4.
- p36 (table 29.9): «مگنوس پژوهشی» in Persian letters above «SIGNA MAGNUS» in Latin: write «[MAGNUS]{.ltr}، پژوهشی». «سر، ۴۲ سانتی‌متر» does not say of what: «سر، قطر داخلی …» if the source says so.
- p41 (table 29.13): the caption has no full stop. Table 29.12: the header «(تونل، $B_0$، بالا)» → «(طول تونل، راستای $B_0$، رو به بالا)».
- p28, z:191: «۲۰ درجه» → «۲۰ درجه سلسیوس»; h:66 and l:55 likewise.
- b:7 «پنل میدان گرادیان» → «چپ».

## New recurring faults for all writers

1. «کناری» is "adjacent" and "at the edge": «مجاور» or «آخرین».
2. «کوتاه آوردن / کوتاه آمدن» of an error or a requirement turns the meaning round: «خطای بزرگ‌تری را پذیرفت».
3. «پیوسته» is "without interruption in time" and "spread over a surface": one meaning in a chapter.
4. A caption that ranks causes («از همه مؤثرتر») is tested against the bars above it, and says what equal change is compared.
5. A pair of numbers («۴۵ و ۲۰۰») is not a name for a requirement.
6. "The field of X lies along $B_0$" is said of one COMPONENT; «اندازه» forgets the sign.
7. A model without organs may not say what happens in the shoulders.
8. A field that vanishes on the axis is not zero beside it: before «به کار نمی‌آید», test the statement off the axis.
9. Not «مجاز» in the title of an example; a percentage of an average threshold is no protection of an individual.

## Nicknames for `picture-words.yml`

| Nickname | Term |
|---|---|
| خواسته (?:باید )?کوتاه | از خواسته کاستن؛ خطای بزرگ‌تر را پذیرفتن |
| برنامه سیم را نمی‌شناسد | حد فاصله سیم‌ها در مسئله نوشته نشده است |
| سر در مرکز، شانه در راه | سیم‌پیچ گرادیان نامتقارن |
| از دید عصب | نسبت میدان الکتریکی به آستانه |
| سپر RF | پوشش RF |
| نوسان کامل | برگشت کامل از $-G$ تا $+G$ |
| موج بلند | موج با طول موج بزرگ |
| توان دستگاه (for its maxima) | بیشینه گرادیان و نرخ تغییر دستگاه |

## What I did not check

The designs, voltages, forces and fields of the body (expert). Sources were not opened; whether the maker's and the research values in table 29.9 are stated
rightly is open. Row 1 rests on an equation and a small sum of mine; the replacement needs the expert's word. The front matter (images 1 to 7) and the last image (p49, end
of the references) were not looked at. `check_terms` was run; I changed neither the tool nor any file but this one.
