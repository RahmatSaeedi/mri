# Chapter 73, language review

Counts: WRONG 12, MISLEADING 30, UNCLEAR 14, WISH 4 (60 rows).
Read: every sentence of the source, the words of the 12 `.tex` files, the glossary rows of chapter 73; print: all pages p08 to p43 as overview sheets, 14 of them at full size.
Place = letter of the file in `chapters/73/` and line (`j:43` = `_73-j-answer.qmd`, line 43); `main` = `73-anatomy-physiology-clinical.qmd`; `z` = closing.
"Expert" = the corrected text contains a fact that the expert must confirm.

## The eight questions in short

1. **Medical words.** Mostly correct and usual. Wrong or off: «اکوی گرادیانی متوازن», «وارونی» (W8), «ضربان‌سنج» for the ECG (M20), «مچ» for the ankle (M11), «معاینه» for a scan (M15), «واحد در میلیون» (U1). «یک نفس» and «آرام» each have three meanings (M5, M16). Ligament and cerebrospinal fluid do not occur in the chapter (U14). Term table below.
2. **Puzzle.** The question is not quite the same in the three places, and the opening gives half the answer away (M1). "26 times" is ambiguous, and the printed picture shows about 19 times (W1).
3. **Calculated ankle.** Clear on the first page, then lost: figure 73.11, the summary and all "measurements" of the answer do not say it (M2). The tendon specimens are called «در آزمایشگاه»; that they are specimens outside the body appears only in h:19 and z:157 (M3).
4. **Diagnosis, advice, permission.** W2 is the most serious: a person lies in a scanner that "is off". Then M4, M6, M13, M17, M18, M23, M24. Good as they stand: main:29, j:53, k:3, z:163.
5. **Angles.** One symbol has two meanings (W5). One wording is proposed there.
6. **Title and headings.** Keep the title. Eight headings to change: see below.
7. **Key ideas.** 5 of 11 need a change: a (W4), b (M7), d (M14), f (M27), g (M10). e and i need a small one (U11, U12). c, h, j and k keep their condition (j has an idiom, U13).
8. **Lists of anatomy.** See below.

## WRONG

**W1** main:7, main:5, z:3. Now: «۲۶ برابر روشن‌تر شده است». Problem: (1) "26 times brighter" can be read as 27 times. (2) 26 is the ratio of the calculated signals without noise. In the printed pictures noise lifts the dark piece: `expected/a_scene.txt` gives 0.302 and 0.016, about 19 times. (3) «روشنایی» is the pixel value, «سیگنال» what the tissue gives. Corrected main:7: «در تصویر دوم، سیگنال تکه‌ای از آن، که پیکان نشان می‌دهد، ۲۶ برابر سیگنال همان تکه در تصویر نخست است. این نسبت را بدون نوفه حساب کرده‌ایم. در خود تصویرها نوفه تکه تاریک را کمی روشن‌تر نشان می‌دهد و نسبت روشنایی کمتر است.» Then always «سیگنال تکه ۲۶ برابر شد». z:3: «سیگنال این تکه تاندون در محاسبه ۲۶ برابر شد، بی‌آنکه آب یا خون آن عوض شود.»

**W2** i:3. Now: «نیلوفر از زهره می‌خواهد روی تخت بیمار دراز بکشد. دستگاه خاموش است.» Problem: the field of a superconducting magnet is always on (chapters 20 and 63). The sentence teaches the most dangerous error of the subject and reads as permission to lie in the scanner without screening. Corrected: «در بخش تصویربرداری بیمارستان، نیلوفر از زهره می‌خواهد روی تخت بیمار دراز بکشد. تصویری گرفته نمی‌شود، ولی میدان آهنربا مثل همیشه برقرار است. به همین دلیل زهره هم پیش از ورود، مانند هر بیمار، غربالگری شده است (@sec-ch63).»

**W3** h:17. Now: «$T_1$ با میدان بلند و $T_2^*$ کوتاه می‌شود.» Problem: read as "T1 with a long field"; the subject of the first half has no verb. Corrected: «هر چه میدان قوی‌تر باشد، $T_1$ بلندتر و $T_2^*$ کوتاه‌تر است.» Same word d:29: «میدان بلند و یکنواخت» → «میدان قوی و یکنواخت».

**W4** a:42 (key idea). Now: «روشنایی حاصل‌ضرب مقدار پروتون و سهمی است که در لحظه خوانش باقی مانده است.» Problem: leaves out the recovery after the last pulse ($T_R$, $T_1$), which the next sentence needs, and the sensitivity of the coil, which is one of the suspects of the puzzle. Corrected: «سیگنال یک بافت در اکوی اسپینی با حاصل‌ضرب سه عامل متناسب است: مقدار پروتون، سهمی از مغناطش طولی که پیش از پالس بازیابی شده، و سهمی از مغناطش عرضی که تا لحظه خوانش مانده است. حساسیت سیم‌پیچ گیرنده هم در آن ضرب می‌شود. برای برآورد مقدار آب باید $T_E$ آن‌قدر کوتاه و $T_R$ آن‌قدر بلند باشد که اثر واهلش ناچیز شود، یا این اثر را جداگانه اندازه بگیریم.»

**W5** g:17 against g:21, g:25. $\theta$ is the angle of the line between two protons with the field; five lines later the same $\theta$ is the angle of the fibre. The derivation (z:102) already uses $\vartheta$ for the first. Corrected g:17: «میدانی که یکی در جای دیگری می‌سازد به $3\cos^2\vartheta-1$ وابسته است (@sec-ch08). $\vartheta$ زاویه خط میان دو پروتون با میدان است.» Last sentence: «آنچه می‌ماند به زاویه خود رشته با میدان بستگی دارد. از اینجا به بعد این زاویه را $\theta$ می‌نامیم.» **One wording for the whole chapter:** «زاویه رشته با میدان», «زاویه رگ با میدان». Change: «زاویه رشته» → «زاویه رشته با میدان» (j:19, j:31); g:62 «اثر زاویه» → «اثر زاویه رشته با میدان»; g:65 «یک بافت در یک نفر با زاویه عوض شد» → «$T_2^*$ یک بافت در یک نفر با زاویه رشته با میدان تغییر می‌کند.»; j:43 as in W7; j:62 «علت «زاویه»» → «علت «زاویه رشته با میدان»»; z:55 «رگ ممکن است نزدیک ۵۴٫۷ درجه با میدان باشد» → «زاویه رگ با میدان شاید نزدیک ۵۴٫۷ درجه باشد».

**W6** g:19. Now: «واهلش با مربع این میانگین متناسب است:», followed by an equation with a constant term. Problem: the equation says otherwise; only one part of the rate is proportional. Corrected: «آهنگ واهلش دو بخش دارد: بخشی که به جهت رشته بستگی ندارد، و بخشی که با $(3\cos^2\theta-1)^2$ متناسب است:». Then g:25 begins «$R_{\text{iso}}$ بخش نخست و $R_{\text{an}}$ اندازه بخش دوم برای رشته موازی با میدان است.» ($R_{\text{an}}$ is defined nowhere now.)

**W7** j:43. Now: «نسبت سیگنال‌ها در ۱۰ میلی‌ثانیه از ۰٫۰۲ به ۰٫۵۲، یعنی ۲۶ برابر، است.» Problem: the signal goes from 0.02 to 0.52, not the ratio. This is the answer sentence. «با خم شدن مچ» is the wrist. Corrected paragraph: «**آنچه عوض شده زاویه رشته‌های تاندون با میدان است.** در تصویر نخست، زاویه رشته‌های این تکه با میدان ۱۸ درجه و $T_2^*$ آن ۲٫۵ میلی‌ثانیه بود. در وضع دوم پا، این زاویه ۵۵ درجه و $T_2^*$ برابر ۱۵ میلی‌ثانیه است. به همین دلیل سیگنال در زمان اکوی ۱۰ میلی‌ثانیه از ۰٫۰۲ به ۰٫۵۲ رسید، یعنی ۲۶ برابر شد. مریم در این محاسبه نه آب تازه‌ای افزوده و نه آسیبی در تاندون فرض کرده است.»

**W8** Terms that are not the book's. f:20 «اکوی گرادیانی متوازن», z:31 «توالی متوازن»: glossary and chapter 16 «توالی متعادل» (bSSFP). f:20 is also a garden path («قلب، اکوی گرادیانی متوازن، جایی که …»). Corrected f:20: «توالی متعادل ([bSSFP]{.ltr}، @sec-ch16) در تصویربرداری از شکم و قلب بسیار به کار می‌رود. در این توالی، هر جا خطای بسامد به $1/(2T_R)$ برسد نوار تاریک پدید می‌آید.» k:40 «وارونی با زمان کوتاه» → «پالس وارونگی با زمان وارونگی کوتاه ([STIR]{.ltr}، @sec-ch16)».

**W9** b:11 (caption) and `ch73-compartments.tex:12`. Now: «$T_1$ و $T_2$ اندازه‌گیری‌شده میانگین دو جعبه راست‌اند.» Problem: b:21 says the opposite: rates are averaged, not times. Corrected: «بخش‌های یک بافت و تبادل میان آن‌ها. تبادل میان آب آزاد و آب کنار مولکول بزرگ تند است؛ پس آهنگ‌های $1/T_1$ و $1/T_2$ اندازه‌گیری‌شده میانگین آهنگ‌های این دو بخش‌اند. پروتون‌های خود مولکول بزرگ در تصویر معمولی سیگنال ندارند و اثر آن‌ها با انتقال مغناطش دیده می‌شود.» Label: «تبادل تند: میانگین آهنگ‌ها».

**W10** a:3. Now: «چربی، استخوان، تاندون و خون همه از گونه پیوندی‌اند، ولی در تصویر هیچ شباهتی به هم ندارند.» Problem: tendon and cortical bone are both black in the figure two pages earlier. Corrected: «چربی، استخوان، تاندون و خون همه از گونه پیوندی‌اند. ولی چربی در بیشتر تصویرها روشن است و تاندون و لایه بیرونی استخوان تاریک‌اند.»

**W11** d:19. Now: «حرکت $1$ میلی‌متر بر ثانیه فاز را ۶٫۴ رادیان، یک دور کامل، می‌چرخاند … اهمیت حرکت را پس توالی تعیین می‌کند، نه فقط میلی‌متر آن.» Problem: a whole turn is no change of phase (known fault after chapter 36), so the example proves nothing; the last sentence has its words in the wrong order. Corrected: «ولی در توالی دیفیوژن، سرعت ۱ میلی‌متر بر ثانیه فاز را ۶٫۴ رادیان تغییر می‌دهد (@sec-ch17). سرعت در همه نقطه‌های مغز یکی نیست، پس فازها هم یکسان تغییر نمی‌کنند و سیگنال از دست می‌رود. پس اینکه حرکت چقدر اهمیت دارد هم به اندازه آن بستگی دارد و هم به توالی.» (Expert.)

**W12** k:23. Now: «فلز چندصد برابر آن است.» Problem: the metal is not a multiple of an error; and the table gives 8.1 to 77.4 kHz against 100 Hz, about 80 to 770 times. Corrected: «خطای سینوس‌ها در سر حدود ۱۰۰ هرتز بود. در جدول بالا، خطا روی سطح فلز حدود ۸۰ تا ۷۷۰ برابر آن است.»

## MISLEADING

**M1** main:9 to main:15. The opening gives half the answer away. Maryam says «من در محاسبه فقط یکی از این‌ها را عوض کرده‌ام», while the reader sees in the figure, and reads in main:9, that the position of the foot has changed. So everything else is excluded before the first lesson. It also contradicts main:9, where position, breathing and coil have all changed. The question «چه چیزی عوض شده است» (a thing changed) differs from the summary (a signal changed). Corrected main:13: «مریم می‌گوید: «وضع پا را در تصویر می‌بینی. ولی شاید در محاسبه آب، اکسیژن یا بهره سیم‌پیچ را هم عوض کرده باشم. سه اندازه‌گیری دیگر داری.»» main:15: «**سیگنال این تکه تاندون به چه علتی ۲۶ برابر شده است، و کدام سه اندازه‌گیری آن علت را از علت‌های دیگر جدا می‌کند؟**» z:3, after the text of W1: «علت، تغییر زاویه رشته‌های تاندون با میدان از ۱۸ به ۵۵ درجه بود. نیلوفر دو علت را با محاسبه کنار گذاشت و سه علت دیگر را با سه اندازه‌گیری شبیه‌سازی‌شده از هم جدا کرد.»

**M2** main:9, main:13, j:3, j:39, j:41, z:3. «اندازه‌گیری» for pictures that the program calculates. Corrected: add at the end of main:3: «در این تمرین، «اندازه‌گیری» یعنی تصویری که برنامه مریم با تنظیم خواسته‌شده حساب می‌کند.» Caption j:39: «سه اندازه‌گیری شبیه‌سازی‌شده که نیلوفر خواست. در زمان اکوی ۰٫۱ میلی‌ثانیه سیگنال تاندون یکدست است. در زمان اکوی ۱۰ میلی‌ثانیه، تکه روشن با بازگشت پا به وضع نخست ناپدید می‌شود و در وضع دوم دوباره در همان جا دیده می‌شود. روشنایی تصویر ۱ با مقیاس دیگری نمایش داده شده است.» i:54 «صاحب مچ پای تمرین مریم فقط عدد است و خسته نمی‌شود» (makes it Maryam's ankle and a person a number) → «مچ پای تمرین از عددها ساخته شده است و خسته نمی‌شود. ولی پرسش نیلوفر هنوز پاسخ نگرفته است.»

**M3** g:29, g:41, g:47, h:19. «در پنج تاندون آشیل انسان، در آزمایشگاه» does not say that these are donated specimens; the reader takes them for five volunteers, and «برای شخص دیگر» strengthens it. Corrected g:29: «این رابطه را روی نمونه‌هایی آزموده‌اند که پس از مرگ اهداکنندگان، بیرون از بدن زنده و در ۳ تسلا اندازه گرفته شده‌اند. در پنج نمونه مچ پا (گروه الف)، $T_2^*$ تاندون آشیل در زاویه صفر ۱٫۹۴ و در ۵۵ درجه ۱۵٫۲۵ میلی‌ثانیه بود [@du2009achilles]. در پنج نمونه دیگر (گروه ب)، این دو عدد ۲٫۹ و ۳۵٫۸ میلی‌ثانیه بود [@wu2020tendon]. عددهای دو گروه فرق دارند، ولی در هر دو $T_2^*$ در ۵۵ درجه چند برابر آن در زاویه صفر است.» This also introduces «گروه الف» and «گروه ب», which are now used in g:43 without definition. h:19: «داده‌های تاندون درس پیش هم از نمونه‌های بیرون از بدن‌اند.» Never «جسد» in the running text. Expert: `refs.bib` says "five ankle specimens" and "five tendons"; confirm that both are post-mortem donations before "پس از مرگ اهداکنندگان" is printed, otherwise «بیرون از بدن» alone.

**M4** h:3. Now: «نخستین داوطلب سالم با یک ناحیه قرمز از دستگاه بیرون می‌آید.» Problem: read as a red patch on the skin, a burn. Corrected: «آن را روی نقشه $T_1$ یک داوطلب سالم آزمایش می‌کند. یک ناحیه نقشه قرمز می‌شود و هادی نگران می‌شود.» h:7 «۶۰ درصد آدم‌های سالم دست‌کم یک ناحیه قرمز دارند» → «در نقشه ۶۰ درصد آدم‌های سالم دست‌کم یک ناحیه قرمز می‌شود».

**M5** «یک نفس» has three meanings: one breathing cycle of 4 s (`ch73-organs.tex:18`, f:32, f:40), one breath-hold (z:9, m:36, title of m:26), and an amount of air (z:140). In the summary «تصویر کامل در یک نفس» asks for an image in 4 s. Corrected: figure label «یک دوره تنفس»; f:32 «چند وکسل در هر دوره تنفس»; f:40 «در هر دوره تنفس»; z:9 «تصویر کامل در یک بار نگه داشتن نفس»; m:36 «در یک بار نگه داشتن نفس», «در دو بار نگه داشتن نفس». The verb everywhere «نفس خود را نگه داشتن», not «نفس نگه داشتن».

**M6** f:47. Now: «بیماری که ترسیده و نفسش گرفته، تصویر خوبی نمی‌دهد.» Problem: «نفسش گرفته» is shortness of breath, a symptom that needs help; the sentence cares about the picture. Corrected: «نیلوفر می‌گوید: «آن وقت از او نمی‌خواهم و روشی انتخاب می‌کنم که در آن آزاد نفس بکشد. اگر بیمار به سختی نفس می‌کشد، تصویر را کنار می‌گذارم و کمک می‌خواهم.»»

**M7** b:55 (key idea), b:29, z:14. (1) «کنار مولکول‌های بزرگ کند و جهت‌دار می‌چرخد» is read "beside large slow molecules". (2) The share was assumed (b:33 says it cannot be known), but the key idea states it as a result. (3) "Almost all" was calculated for $T_2$; for $T_1$ the same numbers ($0.1\times5.9$ of $0.8$) give about three quarters. Corrected b:55: «در مدل دو بخشی، $T_2$ ماهیچه را بیشتر آبی تعیین می‌کند که کنار مولکول‌های بزرگ است. این آب آهسته‌تر و در راستایی ترجیحی می‌چرخد و پیوسته با آب آزاد جا عوض می‌کند. سهم این آب از کل آب را از $T_1$ و $T_2$ به‌تنهایی نمی‌توان به دست آورد.» b:29: «با این فرض، یک‌دهم آب تقریباً همه آهنگ واهلش عرضی را می‌سازد.» z:14: «واهلش عرضی را بیشتر آب کنار مولکول‌های بزرگ تعیین می‌کند.»

**M8** f:20, z:81, k:52. Now: «نوار در ۱٫۵ تسلا تا ۸ میلی‌متری دیواره و در ۳ تسلا تا ۱۵ میلی‌متری آن می‌رسد.» Problem: can be read "comes as near as 8 mm to the wall", which makes 3 T the better field. Corrected: «ناحیه‌ای که نوار تاریک در آن ممکن است، از دیواره آغاز می‌شود. در ۱٫۵ تسلا ۸ میلی‌متر و در ۳ تسلا ۱۵ میلی‌متر از دیواره دور می‌شود.» z:81: «… یعنی تا فاصله ۷٫۸ میلی‌متر از دیواره. با $T_R=7$ میلی‌ثانیه، نوار نخست در ۷۱ هرتز است و ناحیه نوارها تا فاصله ۱۲٫۴ میلی‌متر از دیواره گسترش دارد.» k:52: «این بافت، در راستای میدان، از سطح فلز تا فاصله ۷ میلی‌متر از آن قرار دارد. پزشک اغلب به همین ناحیه نیاز دارد.»

**M9** g:7, z:10. Now: «در ۱۱۹ نفر سالم، غضروف بالای ساق پا در زنان …». Problem: the joint is not named; «غضروف ساق پا» does not exist for a reader; the summary drops "women". Corrected: «در پژوهشی با ۱۱۹ فرد سالم، ضخامت غضروف زانو روی سطح بالایی درشت‌نی، استخوان بزرگ ساق پا، در زنان به طور متوسط ۱٫۴۵ و در مردان ۱٫۷۱ میلی‌متر بود [@beattie2008cartilage].» z:10: «غضروف زانو ۱٫۴۵ تا ۱٫۷۱ میلی‌متر». Expert: 1.71 is taken from the figure; confirm that it is the value of the men.

**M10** g:53 (key idea). Now: «واهلش آب … در ۵۴٫۷ درجه کمترین است. … چرخاندن همان بافت در میدان، $T_2^*$ آن را چندین برابر می‌کند.» Problem: the reader does not know whether the time or the rate is smallest; any rotation seems to do it, although 0 to 15 degrees does almost nothing; "the tissue" includes muscle. Corrected: «در تاندون، آهنگ واهلش عرضی به زاویه رشته‌ها با میدان بستگی دارد و در ۵۴٫۷ درجه کمترین مقدار را دارد؛ $T_2^*$ در این زاویه بلندترین است. اگر رشته‌ها از راستای میدان به این زاویه برسند، $T_2^*$ چندین برابر می‌شود، بی‌آنکه مقدار آب تغییر کند.»

**M11** «مچ» and «پای خم». «مچ» alone is the wrist: g:49, j:43, z:141, z:153, z:157. «پای خم» (`ch73-answer.tex:6,12`, j:28, j:39, j:47) is a bent leg or knee, and the first position is not a straight foot either. Corrected: always «مچ پا»; the two states are «وضع نخست پا» and «وضع دوم پا», defined in main:9: «تصویر نخست را در **وضع نخست پا** و تصویر دوم را در **وضع دوم پا** می‌بینیم.» Labels: «۱. وضع دوم پا، زمان اکو ۰٫۱ میلی‌ثانیه»؛ «۲. وضع نخست پا، زمان اکو ۱۰ میلی‌ثانیه»؛ «۳. دوباره وضع دوم پا، زمان اکو ۱۰ میلی‌ثانیه». j:21: «۱. زمان اکوی ۰٫۱ میلی‌ثانیه در وضع دوم پا؛ نتیجه را با همان اندازه‌گیری در وضع نخست مقایسه می‌کند که مریم در آغاز داده بود. در این زمان کوتاه، واهلش سیگنال را فقط اندکی کم کرده است.» («فقط مقدار آب دیده می‌شود» is false: the coil also acts, as the table says with 26.)

**M12** g:39, g:41. Now: «این نشان می‌دهد که شکل وابستگی به زاویه برای این پنج تاندون درست است.» Problem: the test was made with $T_{1\rho}$; the answer of the chapter uses the rule for $T_2^*$. The text does not say so. Corrected: «رابطه‌ای که از دو زاویه به دست آمد، $T_{1\rho}$ را در سه زاویه دیگر با اختلاف حداکثر ۷ درصد پیش‌بینی کرد (@fig-ch73-fibre). پس شکل وابستگی به زاویه برای $T_{1\rho}$ این پنج نمونه آزموده شده است. برای $T_2^*$ همین شکل را فرض می‌کنیم. ثابت‌ها از نمونه‌ای به نمونه دیگر فرق دارند.» Caption g:39: «$T_{1\rho}$ در سه زاویه‌ای که در ساختن رابطه به کار نرفته‌اند. اختلاف حداکثر ۷ درصد است.»

**M13** k:40, k:54, m:50. "A lower field helps" in a lesson on implants is read as "a lower field is safer for this patient". Add at the end of k:54: «این جمله فقط درباره کیفیت تصویر است. میدان ضعیف‌تر ایمپلنت را ایمن نمی‌کند، و هیچ‌کس نباید به این دلیل بدون بررسی شرط‌های MR ایمپلنت خود وارد اتاق آهنربا شود (@sec-ch63).» k:3 «باید پیش از آن پاسخ گرفته باشد» → «پیش از ورود، شخص مسئول ایمنی باید به آن پاسخ داده باشد».

**M14** d:33 (key idea). Now: «دستگاه برتری خود را در پایداری چنددقیقه‌ای و یکنواختی میدان نشان می‌دهد، نه در سرعت.» Problem: contradicts d:19 and d:27 of the same lesson (diffusion and echo-planar imaging need fast, strong gradients). Corrected: «در مغز اختلاف بافت‌ها کوچک و لایه‌ها نازک‌اند. برای تصویر سه‌بعدی چنددقیقه‌ای، پایداری دستگاه و یکنواختی میدان مهم‌تر از سرعت است. در دیفیوژن و خوانش اکوپلنار، گرادیان تند هم لازم است.» z:7: «میدان یکنواخت، پایداری در چند دقیقه».

**M15** i:7, i:13, i:15, i:38, i:49, z:144. «معاینه» is what a physician does with the hands. «بیمار … می‌تواند معاینه را متوقف کند» then reads as refusing the doctor. Corrected: «نوبت تصویربرداری» for the visit, «تصویربرداری» for the act: i:7 «هر نوبت تصویربرداری معمولاً میان ۱۵ دقیقه و یک ساعت طول می‌کشد»; «در ۱۹٫۸ درصد از ۱۹۲ نوبت تصویربرداری …»; i:38 «می‌تواند تصویربرداری را هر لحظه متوقف کند». Chapters 43 and 74 use «معاینه» too: ruling of the coordinator needed.

**M16** «آرام» has three meanings: without movement, calm, slow. i:7 «بیمار باید آرام بماند» reads as an order to be calm, in the lesson on fear. Corrected: without movement «بی‌حرکت»: i:7 «بیمار باید بی‌حرکت بماند»; i:38 «آسان‌تر بی‌حرکت می‌ماند»; d:29 «اندام بی‌حرکت»; f:63 «بافت می‌تواند بی‌حرکت باشد»; z:85 «تمرین بی‌حرکت ماندن»; m:36 «پنجره کم‌حرکت هر ضربان». z:68 «شیب آرام‌تر گرادیان» → «بالاروی طولانی‌تر گرادیان». Heart: the full term «دوره آرامش قلب» also in `ch73-beat.tex:11`, `ch73-organs.tex:14` and z:8; «آرامش ۶۶ تا ۳۳۳ میلی‌ثانیه» reads as peace of mind.

**M17** b:51. Now: «در سکته مغزی، این ضریب در بافتی که خون به آن نمی‌رسد کم می‌شود.» Problem: a stroke can also be a haemorrhage; the sentence can be read backwards as a sign for diagnosis. Corrected: «در سکته مغزی ایسکمیک، خون به بخشی از مغز نمی‌رسد و این ضریب در آن بخش کم می‌شود (@sec-ch17). ضریب دیفیوژن به علت‌های دیگر هم کم می‌شود، پس کم بودن آن به‌تنهایی سکته را نشان نمی‌دهد.» (Expert.)

**M18** c:44. Now: «این ترتیب ساعت نیست. … از روشنایی یک لکه نمی‌توان تاریخ خون‌ریزی را خواند.» Problem: «ساعت» is a listed trap; the last sentence is too strong, because the cited stages are used for a rough estimate. Corrected: «ولی زمان این مرحله‌ها ثابت نیست. سرعت هر مرحله به اکسیژن، دما، اندازه و جای خون بستگی دارد، و میدان و توالی هم روشنایی را عوض می‌کنند. پس روشنایی یک لکه در یک تصویر، زمان خون‌ریزی را معلوم نمی‌کند. برآورد آن کار پزشک رادیولوژی است.»

**M19** e:11. Now: «پنجره ثابتی که برای یکی مناسب است برای دیگری سه بار حرکت را در خود دارد.» Problem: "contains the movement three times" has no meaning. Corrected: «بلندترین دوره پنج برابر کوتاه‌ترین است. پنجره‌ای که در یک نفر کاملاً در دوره آرامش قلب قرار می‌گیرد، در نفر دیگر زمانی را هم در بر می‌گیرد که قلب حرکت می‌کند.»

**M20** e:27 (heading), e:31, e:37. «ضربان‌سنج» is a wrist-worn heart-rate meter; the text is about the electrocardiogram. «موج R» is in the figure at e:9 and is defined nowhere. Corrected heading: «ضخامت دیواره قلب و نوار قلب در میدان» (or two headings). In e:7 add: «**موج R** قله بلند نوار قلب است که کمی پیش از انقباض بطن‌ها دیده می‌شود. دستگاه زمان هر ضربان را از آن می‌شمارد.» e:31: «پس دستگاه باید لحظه موج R را درست تشخیص دهد.» e:37 last sentence: «پس نوار قلبی که درون آهنربا ثبت می‌شود فقط برای هم‌زمان‌سازی است. نباید از آن برای تشخیص بیماری قلبی استفاده کرد.»

**M21** main:5, j:39 against the picture. In the second picture the whole foot part of the tendon is visibly grey, not only the piece at the arrow; no sentence explains it, so it is taken for a new finding (fault after chapter 45). At 75 degrees the rule gives $T_2^*\approx7$ ms and a signal of about 0.25 (own calculation; expert to confirm). Add after main:7: «بخش پایین‌تر تاندون هم کمی روشن‌تر شده است. علت آن را در پایان فصل می‌بینیم.» and at the end of the paragraph in W7: «در بخش پایین‌تر تاندون، زاویه رشته‌ها با میدان ۷۵ درجه است و سیگنال حدود ۰٫۲۵ می‌شود. به همین دلیل آن بخش خاکستری است.»

**M22** g:15. Now: «آب کنار این رشته‌ها می‌چرخد، ولی نه به همه سو یکسان. رشته راستایی را بر آن تحمیل می‌کند.» Problem: read as water flowing round the fibres. Corrected: «مولکول‌های آب کنار این رشته‌ها هم پیوسته می‌چرخند، ولی همه جهت‌ها برایشان یکسان نیست: راستاهایی که با راستای رشته ارتباط دارند بیشتر رخ می‌دهند.»

**M23** z:46, z:84, z:85. "Design a 20-minute programme for the knee of a six-year-old" is read as a real order. Add to the exercise: «این طرح فقط روی کاغذ است و اجازه تصویربرداری نیست.» In the answer: «همراه در کنار کودک پس از غربالگری ایمنی» → «کودک و همراه او هر دو پیش از ورود غربالگری می‌شوند (@sec-ch63).» «باید … داشته باشید» → «هدف این است که پس از ۸ دقیقه دست‌کم دو توالی کامل …».

**M24** i:19, i:32, i:33. (1) «نیاز به دارو را از ۴۱ به ۲۰ درصد رساند» describes one group over time; it was two groups. → «در گروهی که با ماکت دستگاه و بازی آماده شد، ۲۰ درصد کودکان به دارو نیاز داشتند و در گروه دیگر ۴۱ درصد [@bharti2016play]. تصمیم درباره دارو همیشه با پزشک است.» (Expert: which group is which.) (2) «سیم و قطعه‌هایی سازگار با میدان» → «سیم و قطعه‌هایی که برای محیط MR ساخته و آزموده شده‌اند». (3) Header «آنچه بیمار حس می‌کند» above «زمان نامعلوم» and «نفس نگه داشتن» → «دشواری بیمار».

**M25** m:28, m:36, title m:26. «بیماری ۱۲ ثانیه نفس نگه می‌دارد» reads first "an illness". → «یک بیمار می‌تواند ۱۲ ثانیه نفس خود را نگه دارد.» «دست‌کم $\sqrt2$ برابر کم می‌شود» → «نسبت سیگنال به نوفه حداکثر $1/\sqrt2$ مقدار پیشین است». «خطر جابه‌جایی … را می‌پذیریم» → «ولی ممکن است قلب در این دو بار در یک جا نباشد». Title: «تصویر قلب با ۹۰ ضربان در دقیقه و ۱۲ ثانیه نگه داشتن نفس».

**M26** m:20, m:52. «ده درصد آب، در اکوی بلند ۲۸ درصد روشنایی می‌سازد» = the water makes 28 per cent of the brightness. → «۱۰ درصد آب افزوده، سیگنال را در $T_E=60$ میلی‌ثانیه ۲۸ درصد زیاد می‌کند.» «تنظیم جابه‌جایی را ۲٫۶ برابر کم کرد» → «این تنظیم جابه‌جایی را از ۸٫۷ به ۳٫۳ میلی‌متر رساند، ولی ۳٫۳ میلی‌متر هنوز از ضخامت برش بیشتر است.»

**M27** f:51 (key idea). Now: «خطای هوا را هم به همان نسبت بزرگ می‌کند. بهترین میدان برای یک اندام، بهترین برای همه نیست.» Problem: the air makes no error of its own; the last sentence was not shown. Corrected: «در شکم سه دشواری با هم رخ می‌دهد: حرکت چندمیلی‌متری، مرز هوا و بافت، و چربی. میدان قوی‌تر سیگنال بیشتری می‌دهد، ولی خطای بسامد کنار هوا هم با میدان متناسب است. اینکه کدام میدان مناسب‌تر است به توالی، زمان اکو و بیمار بستگی دارد.»

**M28** e:21, f:38, f:45. "The patient must hold the breath", "ten to twenty seconds, several times": demands on a person. e:21 → «اگر همه سطرها در یک بار نگه داشتن نفس ثبت شوند، بیمار باید ۱۴ ثانیه نفس خود را نگه دارد. همه بیماران نمی‌توانند.» f:38 → «اگر بتواند، ده تا بیست ثانیه، چند بار». f:45 «کمتر بیماری می‌تواند» («کمتر بیماری» is also "less illness") → «بسیاری از بیماران نمی‌توانند نفس خود را این مدت نگه دارند.»

**M29** k:36 and @fig-ch73-metal. «جمع کردن ۲۵ نوار بسامد بیشتر شبکه را …» is first read "more frequency". The fourth picture has a hole clearly larger than the ball; the caption is silent. Corrected end: «با جمع کردن ۲۵ نوار بسامد، بخش بزرگ شبکه در جای درست دیده می‌شود. ناحیه سیاه در این تصویر از خود گوی بزرگ‌تر است، چون بافت چسبیده به فلز بیرون از این نوارها مانده و سیگنال ندارد.» k:34 «جایی که نقطه‌ها از هم دور می‌شوند سیگنال نیست» → «… سیگنال کم است».

**M30** z:58 (answer 3 of the brain), z:70. «نه؛ جهت رشته‌ها … عوض شده و اختلافی تا حدود ۱۱ درصد از همین می‌آید.» states a cause that was not tested; a real fault of 5 per cent is dismissed. Corrected: «نه بی‌درنگ. زاویه رشته‌ها با میدان عوض شده است و در داده‌های این درس چنین تغییری تا ۱۱ درصد اختلاف ساخته بود. نخست تصویر را با سر در همان وضع پیشین تکرار کنید. اگر اختلاف ماند، دستگاه را بررسی کنید.»

## UNCLEAR

**U1** c:12, k:21, z:133 «واحد در میلیون» → «قسمت در میلیون» (decisions, volume 1). c:12 «کسری از حجم خون است که گویچه سرخ دارد» → «کسری از حجم خون است که گویچه‌های سرخ می‌گیرند».
**U2** g:43 «گروه الف از دو و گروه ب از دو سطر متن است» has no meaning. → «زمان واهلش تاندون بر حسب زاویه رشته با میدان. هر سه منحنی از @eq-ch73-angle به دست آمده‌اند و ثابت‌های آن‌ها از داده‌های زاویه صفر و ۵۵ درجه است. دایره‌ها داده‌های $T_{1\rho}$ گروه ب‌اند: داده‌های پر در ساختن منحنی به کار رفته‌اند و داده‌های خالی نه.»
**U3** b:31, b:39. «آنچه این تصویر ثابت نمی‌کند»: in a chapter on images «تصویر» is an MR image. → «آنچه این مدل ثابت نمی‌کند».
**U4** b:43. «به طور متوسط» for a root mean square. → «ریشه میانگین مربع جابه‌جایی آب آزاد در یک راستا، در ۵۰ میلی‌ثانیه، چنین است:». b:49 «غشای سلول‌ها راه را می‌بندند» (singular subject, plural verb) → «غشاهای سلول‌ها راه مولکول‌ها را می‌بندند یا طولانی‌تر می‌کنند».
**U5** «بخش» is the defined term (compartment) and also: phases of the heartbeat (e:5 to e:9, e:46), parts of the tendon, of the network, of the rate, and «بخش 73.6» in print. → heartbeat «مرحله», tendon «تکه» or «قسمت»; b:1 title «بخش‌های آب در یک بافت».
**U6** «رشته» is the tendon itself (main:7), collagen, nerve fibre and muscle. → main:7 «نواری محکم از بافت»; always «رشته‌های کلاژن», «رشته‌های عصبی». c:5 «سیاهرگی از کنار رشته‌ای عصبی می‌گذرد» plays no role in the question: delete.
**U7** d:13 «کنتراست را $T_1$ می‌سازد: ۸۴۰ در برابر ۱۳۳۰»: which is which? → «$T_1$ ماده سفید در ۳ تسلا ۸۴۰ و $T_1$ ماده خاکستری ۱۳۳۰ میلی‌ثانیه است.»
**U8** d:25 «هسته‌های عمقی», «گلوبوس پالیدوس», «تالاموس»: «هسته» is the atomic nucleus in this book; the names are unknown. → «توده‌هایی از ماده خاکستری در عمق مغز، که در کالبدشناسی هسته نام دارند (نه هسته اتم)، … در گلوبوس پالیدوس بیشترین و در تالاموس، که هر دو از این توده‌ها هستند، کمترین بود».
**U9** g:9 «چربی … ۴۳۴ هرتز از آب فاصله دارد … چربی جابه‌جا می‌شود» → «بسامد چربی در ۳ تسلا ۴۳۴ هرتز کمتر از بسامد آب است. … سیگنال چربی در تصویر … جابه‌جا دیده می‌شود». Caption g:11 the same: «سیگنال چربی».
**U10** j:15 «با ثابت مردان» → «با ثابتی که در داوطلبان مرد به دست آمده است»; j:15 «کمتر از یک‌دهم نیاز است» → «کمتر از یک‌دهم تغییر لازم است»; j:41 «نسبت ۱٫۰۲ است», table 1.03: add «(با نوفه؛ پیش‌بینی ۱٫۰۳ بود)»; j:41 «سطر سوم جدول» → «ردیف «زاویه رشته با میدان»».
**U11** e:41 (key idea) «نه تنها سرعت گرادیان» → «زمان کل به تعداد ضربان‌ها بستگی دارد. گرادیان تندتر فقط وقتی کمک می‌کند که تعداد ضربان‌های لازم را کم کند.»; «به همان جا برگردد» → «در همان لحظه از هر ضربان، در همان وضع باشد».
**U12** h:21 «این اختلاف از آدم‌ها نیست؛ بیشتر از توالی و مدلی است که …» denies and then weakens. → «تفاوت آدم‌ها فقط بخشی از این اختلاف است. بخش بزرگ‌تر آن از تفاوت توالی‌ها و مدل‌هایی است که عدد را از سیگنال به دست می‌آورند.» i:42 (key idea) «ولی قطعه دستگاه نیست» → «حال بیمار بر کیفیت داده اثر دارد، ولی بیمار قطعه‌ای از دستگاه نیست و خواسته او بر تصویر مقدم است. …».
**U13** j:57 (key idea) «آن‌هایی را کنار بگذارید که اندازه‌شان نمی‌رسد» → «علت‌هایی را کنار بگذارید که بیشترین اثر ممکنشان بسیار کوچک‌تر از تغییر دیده‌شده است». z:35 «زنگ خطر می‌گیرند» → «دست‌کم یک مثبت کاذب دارند». z:72 «بسامد آنجا غلط است» → «بسامد آنجا خطا دارد».
**U14** Chapter 74 already uses «رباط» without explanation, and cerebrospinal fluid is missing from the brain. Add in g:15: «**رباط** ([ligament]{.ltr}) هم بافتی پر از رشته‌های کلاژن است، ولی استخوان را به استخوان وصل می‌کند.» In d:13: «دور مغز و درون حفره‌های آن **مایع مغزی-نخاعی** است که $T_1$ و $T_2$ بلندتری از هر دو بافت دارد (@sec-ch16).»

## WISH

**H1** a:24 «فقط توالی پرسش دیگری از بافت پرسیده است» → «فقط $T_R$ و $T_E$ توالی عوض شده است».
**H2** «خاموش شدن» for a signal (a, b:41, d:7, z:52, z:70): allowed once as a comparison, then «افت می‌کند».
**H3** Digits: Persian and Latin alternate inside a sentence (d:9, d:19, g:49, m:18). Prose: Persian digits.
**H4** d:45 «سطر قلب خالی از چند دقیقه است» → «در ردیف قلب، هیچ زمانی به چند دقیقه نمی‌رسد».

## Title and headings

Title: **keep.** It names the subject, promises tissue to image, and the chapter does that. `outline/chapters.yml` (n: 73) still has the old title with slashes: change it.

| Place | Now | Proposal |
|---|---|---|
| b:1 | بخش‌های یک بافت | بخش‌های آب در یک بافت |
| b:31 | آنچه این تصویر ثابت نمی‌کند | آنچه این مدل ثابت نمی‌کند |
| b:39 | دو پنجره دیگر به همان بخش‌ها | انتقال مغناطش و دیفیوژن |
| c:34 | خون اثر دیگری هم دارد | $T_2$ خون و اثر حرکت خون |
| e:27 | اندازه و ضربان‌سنج | ضخامت دیواره قلب و نوار قلب در میدان |
| f:24 | سیگنالی که زودتر می‌رود | $T_2^*$ کوتاه کبد |
| i:1 | کسی که روی تخت است | بیمار روی تخت: زمان، ترس و راحتی |
| j:1 | پاسخ: سه اندازه‌گیری | پاسخ: علت روشن شدن تاندون |

«شکم: آیا میدان قوی‌تر بهتر است؟» and «آیا میانگین یک آستانه است؟» are good questions; keep.

## Lists of anatomy

- a:3 (four kinds of tissue): prose is right, one sentence.
- d:23 to d:27 (iron, fibres, air): three items with 40 words and citations each. Three short paragraphs with bold beginnings, or a table «علت، آنچه دیده شده، اثر در تصویر».
- c:40 to c:44 (haemorrhage): stays prose. A table of five stages with brightnesses would invite dating a bleed; do not add one.
- h:13 to h:21 (age, field, temperature, method): end with a table «علت، اندازه تغییر $T_1$»: 30, 190, 22 per degree, 699 to 1735.
- The four organs: the summary table is the right place. Its column «عدد» mixes a thickness, a time and a movement: header «یک عدد نمونه», and say in each cell what it is.

## Term table, binding for chapters 74 to 77

| Concept | Write | Never |
|---|---|---|
| tendon; ligament | تاندون؛ رباط | زردپی، لیگامان |
| cartilage; meniscus | غضروف؛ منیسک | |
| cortical bone; bone marrow | استخوان متراکم؛ مغز استخوان | «مغز» alone for marrow |
| muscle | ماهیچه | عضله |
| fat | چربی | |
| cerebrospinal fluid | مایع مغزی-نخاعی | مایع نخاعی |
| grey, white matter; cortex | ماده خاکستری، ماده سفید؛ قشر مغز | |
| artery; vein | سرخرگ؛ سیاهرگ. Fixed terms keep «شریانی، وریدی» (تزریق وریدی، تابع ورودی شریانی) | mixing both in one paragraph |
| red cell | گویچه سرخ | گلبول |
| haemorrhage | خون‌ریزی | خونریزی |
| ischemic stroke | سکته مغزی ایسکمیک | «سکته» alone |
| lung | شش | ریه (chapter 74 has «ریه»: change) |
| heartbeat; pulse of the sequence | ضربان؛ پالس | «پالس قلب» |
| ECG; R wave | نوار قلب؛ موج R | ضربان‌سنج |
| cardiac triggering; respiratory gating | هم‌زمان‌سازی با ضربان قلب؛ دریچه‌گذاری تنفسی | گیتینگ (6 uses in 74) |
| breath-hold; breathing cycle | نگه داشتن نفس؛ دوره تنفس | «یک نفس»، «حبس نفس» |
| ankle; wrist | مچ پا؛ مچ دست | «مچ» |
| angle | زاویه رشته (رگ) با میدان | «زاویه» alone |
| specimen from a donor | نمونه بیرون از بدن؛ نمونه اهدایی | جسد، «تاندون انسان در آزمایشگاه» |
| visit; act | نوبت تصویربرداری؛ تصویربرداری | معاینه (ruling needed) |
| without movement | بی‌حرکت | آرام |
| compartment | بخش، only for this | «بخش» for a phase or a piece |
| bSSFP; inversion | توالی متعادل؛ وارونگی | متوازن؛ وارونی |
| false positive; normal distribution | مثبت کاذب؛ توزیع نرمال (used in 17, 60, 61, 67, 72; «گاوسی» in 6, 12, 36, 38, 51) | زنگ خطر |

## Glossary

- tissue: «واحد کنتراست تصویر» is wrong. → «مجموعه‌ای از سلول‌های هم‌کارکرد و ماده میان آن‌ها.»
- extracellular water → «آب بیرون سلول‌ها: آب میان سلول‌ها و آب پلاسمای خون.»
- tendon: «رشته‌ای از …» → «نواری محکم از رشته‌های موازی کلاژن که ماهیچه را به استخوان وصل می‌کند.»
- cartilage: «بافت لغزنده و نازکی» holds for joints only → «بافت محکم و کشسان بدون رگ؛ غضروف مفصلی لایه نازک و لغزنده‌ای روی سر استخوان است.»
- magic angle → «زاویه ۵۴٫۷ درجه میان رشته و میدان اصلی، که در آن $3\cos^2\theta-1$ صفر است و بخش جهت‌دار واهلش دوقطبی از میان می‌رود.»
- ultrashort echo time: the term is a time, the definition a readout → «زمان اکوی کمتر از حدود یک‌دهم میلی‌ثانیه، و نام روشی که با آن سیگنال بافت‌های با $T_2$ بسیار کوتاه را ثبت می‌کند.»
- systole, diastole: name the chambers → «بخشی از دوره قلب که بطن‌ها در آن منقبض می‌شوند و خون را بیرون می‌رانند.»؛ «بخشی از دوره قلب که بطن‌ها در آن شل و از خون پر می‌شوند.»
- rest period → «بازه‌ای از هر ضربان که سرخرگ‌های قلب در آن کمترین حرکت را دارند؛ طول آن از فردی به فرد دیگر فرق دارد.»
- cerebrospinal fluid: «پرسیگنال در $T_2$» → «مایع پیرامون مغز و نخاع و درون حفره‌های مغز، با $T_1$ و $T_2$ بلند.»
- New: ligament «رباط» («نواری از رشته‌های کلاژن که استخوان را به استخوان وصل می‌کند.», 73); R wave «موج R» («قله بلند نوار قلب، کمی پیش از انقباض بطن‌ها؛ لحظه مرجع هم‌زمان‌سازی.», 73); breath-hold «نگه داشتن نفس» («ثبت داده در مدتی که شخص نفس خود را نگه داشته است.», 73).

## Print (page = number of the image)

- p28: the lesson "answer" starts at the foot of a page after half a line of space and is cut after its first paragraph; better on a new page.
- p29, table `predict`: column 1 is a ratio, columns 2 and 3 are signals; only column 1 says so. Headers: «۱. نسبت سیگنال دو وضع، زمان اکو ۰٫۱», «۲. سیگنال، وضع نخست», «۳. سیگنال، وضع دوم».
- p28, table `person`, and p21, table `breath`: cells of two lines without space between rows; «کوچک‌تر», «توالی», «صورت رگه» read as new rows. Thin rules or more space.
- p21, figure `air`: the curve labels «۱٫۵» and «۰٫۵۵» lack the unit, and «۰٫۵۵» is crossed by the dashed line of the dark band. Table 73.2 caption «خطای میدان» above a column in hertz → «خطای بسامد».
- p23, figure `joint`: it stands after the words that explain it, separated by the start of the next topic.
- p33: figure `metal` alone on a page, a third of it empty.
- p39: two empty cells in the column «مقدار» (breath and air bubble; ankle and ball). Write the values: «۰٫۵ لیتر؛ شعاع ۲۰ میلی‌متر», «قطر گوی ۲۸ میلی‌متر». «همان» → the reference.
- p37: the answers print «بخش 73.6», the same word as the chapter's term «بخش» (see U5).

## New recurring faults for all writers

1. A scanner with a superconducting magnet is never «خاموش» when a person lies in it: "no pictures are being taken, the field is on".
2. The person in a scene says "I changed only one thing" while the picture shows which: the puzzle is over.
3. A ratio quoted for a picture is checked in the picture: noise changes it.
4. "The person came out of the scanner with a red region": a mark on a map is said of the map, not of the person.
5. A rule tested with one quantity ($T_{1\rho}$) and used for another ($T_2^*$) says so.
6. «تا N میلی‌متری X می‌رسد» can mean "comes as near as" and "reaches as far as": «تا فاصله N میلی‌متر از X گسترش دارد».
7. Specimens from donors are named as such at the first number, with respect, not only in the data section.
8. «یک نفس», «آرام», «معاینه», «مچ» have a second meaning in a chapter with patients.
9. "Averages" in a caption: of times or of rates?
10. An image improvement near an implant (lower field) is followed by "this does not make the implant safe".

## Word patterns for `picture-words.yml`

Run each on the whole book first.
- «گرادیانی متوازن|توالی متوازن» → توالی متعادل
- «وارونی با زمان» → وارونگی
- «ضربان‌سنج» → نوار قلب
- «واحد در میلیون» → قسمت در میلیون
- «میدان بلند» → میدان قوی
- «گیتینگ» → هم‌زمان‌سازی / دریچه‌گذاری
- «زنگ خطر می‌گیر» → مثبت کاذب
- «در یک نفس» → در یک بار نگه داشتن نفس
- «برابر روشن‌تر» → «سیگنال … برابر می‌شود»
- «پای خم» → وضع دوم پا

## Not checked

No source was opened (no web): the content of all citations, the post-mortem origin of the specimens (M3), the cartilage value of men (M9), the groups of the children's trial (M24), W11 and M17. Numbers were compared only with `companion/ch73/expected/` and by simple ratios; M21 is a hand calculation. 22 pages were seen only as small overview images. The web edition and the reference list were not checked.
