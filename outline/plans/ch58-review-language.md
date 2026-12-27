# Chapter 58, language review

**Counts:** 9 WRONG, 22 MISLEADING, 16 UNCLEAR, 4 WISH, 51 rows; then headings, term table for 59 to 61, glossary, print, recurring faults, word patterns.

Places: `main:NN` = `chapters/58-subsystem-test-plans.qmd`; `a:NN` … `z:NN` = lesson file `_58-a-demand.qmd` … and its line; "p. N" = printed page. Read: the main file, all 13 lesson files, the words of the 11 figures, the page images of printed pages 7 to 39.

## The seven questions in short

1. **One meaning each?** «پذیرش نادرست», «رد نادرست», «خطای یکسان», «خطای مشترک», «کالیبراسیون» and «عدم قطعیت»: yes. «رواداری» and «حاشیه پذیرش» hardly occur; no conflict. Not clean: «حد» (share of the budget AND acceptance limit, M6), «نوفه» for the scatter of a probe (U5), «برنامه» (test plan AND software, M3), «لوله» (water tube AND bore, M2), «سطر» (row of a sequence AND of a table, U1), «معیوب» against "does not meet the demand" (M7). Words: table below.
2. **Same question?** Nearly. The summary drops "why did it not show the fault"; the bold answer drops it too (M5). The answer is given away on page 8: the last box of the map says «پاسخ: آزمون گرادیان» (M1).
3. **Hadi's fault an exercise?** Yes in main:3 and i:72. But lessons c to g tell acts at a bench (probe, oscilloscope, five hours of waiting) on a machine "not yet built" (M4), and i:88 turns the exercise into a duty on the real machine (W6).
4. **Orders:** four places read as permissions or have no actor: W4, W5, W7, M8. The stop line of the sheet is incomplete (M9).
5. **Title:** «آزمون شکست می‌خورد» is said of a test, not of a part; "a test in which the faulty part fails" is heard as "the test failed". Proposal: **«آزمون زیرسامانه‌ها: حد پذیرش، شرط و ابزار آزمون»**. Headings: own section.
6. **Key ideas:** eight of eleven lose a condition or say too much: b (W3), c (W2), h (W8), a, g, i, j, d (M10 to M13, M22). The wording of f: U13. Double negatives: z:47, z:94 (M14).
7. **Tables:** digits follow the decisions. Units missing or in the wrong place: 58.1, 58.3, 58.5 (print section).

## WRONG

**W1** f:18. Now: «پس «یک در هزار» با هزار سطر حتماً دیده نمی‌شود.» Problem: reads "is certainly NOT seen"; the line before says that it is seen in 63 per cent. Paste: «پس هزار سطر برای دیدن خرابی «یک در هزار» کافی نیست: این خرابی با احتمال ۳۷ درصد پنهان می‌ماند.»

**W2** c:54 (key idea) and z:11. Now: «کمیت بهتر هر دو را کم می‌کند.» Problem: the table above disproves it. At the same limit, resistance has MORE false rejections than efficiency: 33 against 14, 9 against 6, 2 against 1. What is true: a limit exists at which both are small. Paste (c:54): «حد فقط دو گروهی را از هم جدا می‌کند که کمیت آزمون جدا کرده باشد. تنگ‌تر کردن حد، پذیرش نادرست را کم و رد نادرست را زیاد می‌کند. با کمیت مناسب می‌توان حدی یافت که هر دو کم باشند.» z:11: «حد تنگ‌تر رد نادرست را زیاد می‌کند؛ با کمیت مناسب می‌توان حدی یافت که رد نادرست و پذیرش نادرست هر دو کم باشند.» Add in c:40: «برای مقایسه، در حد ۱ درصد رد نادرست دو کمیت ۱ و ۲ درصد است، ولی پذیرش نادرست از ۵۳ به ۳٫۸ درصد می‌رسد.»

**W3** b:63 (key idea). Now: «جمع بدترین حالت برای علت‌های نوشته‌شده تضمین است؛ ریشه جمع مجذورها فقط احتمال است». Problem: a sum is no guarantee unless it is at most the demand; a root of squares is a length in mm, not a probability. Paste: «بودجه خطا، خواسته را به حد هر بخش تبدیل می‌کند. اگر هر خطا درون حد خود باشد و جمع همه حدها از خواسته بیشتر نباشد، علت‌های نوشته‌شده در بودجه نمی‌توانند خواسته را نقض کنند. ریشه جمع مجذورها چنین تضمینی نمی‌دهد: فقط برای خطاهای مستقل، اندازه معمول مجموع را برآورد می‌کند.»

**W4** main:43 (safety). Now: «کار با تقویت‌کننده‌ها، ولتاژ زیاد و آهنربا فقط با ترتیب خاموش کردن، تخلیه و آموزش @sec-ch31، … ممکن است.» Problem: «آموزش @sec-ch31» is "the training of chapter 31": whoever has read the chapters may work. Chapter 31 forbids exactly this. The next sentences describe («جابه‌جا نمی‌شود») and do not forbid. Paste:
«آزمون‌های این فصل روی کاغذ و در برنامه‌اند. هیچ‌کس نباید به استناد این کتاب به تقویت‌کننده، ولتاژ زیاد یا آهنربا نزدیک شود یا آن‌ها را باز کند. این کار آموزش عملی، مجوز و دستورکار همان دستگاه را می‌خواهد و خواندن فصل‌ها جای آن را نمی‌گیرد؛ خطرها در @sec-ch31، @sec-ch35، @sec-ch62، @sec-ch63 و @sec-ch64 آمده‌اند. هنگام پالس نباید چیزی را در تونل آهنربا جابه‌جا کرد یا کابلی را جدا کرد. دستگاه رومیزی فقط برای فانتوم است. هیچ نتیجه‌ای در آزمون‌ها، حتی اگر همه پذیرفته شوند، اجازه گذاشتن انسان در آن نیست.»

**W5** e:40 (safety). Now: «سیم‌پیچ، خازن‌ها و سر کابل باز را هنگام پالس لمس نکنید و پراب معمولی به آن‌ها وصل نکنید. تقویت‌کننده همیشه به بار مناسب وصل است.» Problem: read backwards it allows touching between two pulses and connecting a "special" probe; the last sentence describes. Paste: «ولتاژ ۵۳۰ ولت، حتی وقتی توان پالس کمتر از یک وات است، بدن را می‌سوزاند. تا وقتی تقویت‌کننده روشن است، حتی میان دو پالس، هیچ‌کس نباید به سیم‌پیچ، خازن‌ها یا انتهای کابل دست بزند یا پرابی به آن‌ها وصل کند. خروجی تقویت‌کننده نباید باز بماند: پیش از روشن شدن باید به مقاومت ۵۰ اهمی با توان مجاز کافی یا به سیم‌پیچ تطبیق‌شده وصل باشد. این فهرست کامل نیست (@sec-ch35، @sec-ch64).»

**W6** i:88. Now: «پس برای هر آزمون، پیش از اعتماد به آن، باید دست‌کم یک خرابی ساختگی اجرا کرد.» Problem: directly after «در دستگاه واقعی» this is an order to damage the real machine in every test, also of the magnet. «ساختگی» is "faked"; a fault is not «اجرا» (chapter 18; glossary "fault injection"). Paste: «پس پیش از اعتماد به یک آزمون باید دید که دست‌کم یک خرابی معلوم را نشان می‌دهد. نخستین جای این کار شبیه‌سازی است، مانند همین فصل. ساختن عمدی خرابی در دستگاه واقعی، **تزریق خرابی**، فقط پس از ارزیابی خطر همان آزمایش و با شرط‌های @sec-ch62 ممکن است؛ برای بسیاری از خرابی‌های آهنربا و ولتاژ زیاد نباید آن را انجام داد.»

**W7** k:3 (safety). Now: «آن را به کسی بدهید که قطعه را نمی‌شناسد و خودتان ساکت بمانید.» Problem: under a heading "sheet that two people CARRY OUT" this puts an untrained person at a magnet or an amplifier, and tells the expert to say nothing. Paste: «کیفیت برگه را روی کاغذ بیازمایید: همکاری که در طراحی نبوده است برگه را می‌خواند و بدون دست زدن به دستگاه می‌گوید در هر گام چه می‌کند. هر جا بپرسد یا کار دیگری بگوید، جمله‌ای کم یا مبهم است. اجرای آزمون فقط کار کسی است که برای همان دستگاه آموزش دیده است.»

**W8** h:40 (key idea). Now: «ابزاری که درون قطعه است، خطای همان قطعه را در نتیجه تکرار می‌کند.» Problem: false both ways. The lesson says «جدا بودن جعبه کافی نیست», and self-test 3 names faults that the inner monitor does show. Paste: «ابزاری که در **علت** یک خرابی با قطعه شریک است، آن خرابی را نشان نمی‌دهد، چه درون جعبه باشد چه بیرون آن. دست‌کم یک خواندن باید با ابزاری باشد که آن علت در آن اثر ندارد.»

**W9** e:15. Now: «دست‌کم ۹۸ درصد مغناطش در جهت مخالف قرار گیرد.» Problem: a component is not a share (recurring fault 6 of chapter 11). Paste: «پس از پالس، مؤلفه طولی مغناطش باید علامت مخالف و دست‌کم ۹۸ درصد اندازه آغازین را داشته باشد.» Same line: «گروه ۵ درصد را به تقویت‌کننده می‌دهد و باقی را به …» → «گروه ۵ درصد خطا را برای تقویت‌کننده می‌پذیرد و بقیه را برای ناهمگنی میدان سیم‌پیچ نگه می‌دارد.»

## MISLEADING

**M1** `ch58-map.tex`, main:37. The last box «پاسخ / آزمون گرادیان» answers the first half of the question on the page after it is asked. Box → «پاسخ» with «کدام آزمون؟» and «چه تغییری؟». The caption may stay. The row of the opening table («از خروجی پایش تقویت‌کننده») is a fair clue: keep it.

**M2** main:16, c:3, i:22, i:56, i:72, axis of `ch58-scene.tex`. «لوله‌ها در راستای لوله آهنربا»: tube and bore are one word in one sentence; the settled word is «تونل آهنربا». → «لوله‌ها در راستای محور تونل آهنربا ۱۶۰ میلی‌متر از هم فاصله دارند»؛ «محور لوله» → «محور تونل»؛ «گرادیان در راستای لوله» → «گرادیان در راستای تونل»؛ axis: «جای نوشته‌شده در تصویر، در راستای تونل ($\mathrm{mm}$)».

**M3** main:3. «برنامه آزمون آن آماده است … **خود این برنامه** را بیازماید … را برنامه ساخته است»: plan, plan, software. → «دستگاه رومیزی هنوز ساخته نشده است، ولی **طرح آزمون** آن آماده است. گروه می‌خواهد پیش از ساخت، خود این طرح را بیازماید. هادی، مهندس الکترونیک، با موافقت گروه یک خرابی در **مدل رایانه‌ای** دستگاه می‌گذارد: فقط یکی، و به کسی نمی‌گوید کدام است. همه نتیجه‌ها و تصویرهای این داستان محاسبه‌اند و هیچ‌کدام اندازه‌گیری نیست.» From there «برنامه» is only software. k:3 «شش گام برنامه اندازه‌گیری» → «شش گام طرح اندازه‌گیری».

**M4** c:3, c:35, d:3, e:3, f:3, g:3. «هنگام ساخت، عایق میان دو دور آسیب می‌بیند», «زهره پرابی را … می‌گذارد», «هادی ۱۰۰ سطر را با اسیلوسکوپ ثبت می‌کند», «پنج ساعت صبر می‌کند»: events at a bench, for a machine that does not exist. Paste at the end of main:35: «در درس‌های فصل، وقتی کسی «می‌خواند» یا «می‌سنجد»، مسئله‌ای روی کاغذ حل می‌کند: عددها فرض یا محاسبه‌اند.» And c:3: «**فرض کنید** هنگام ساخت، عایق میان دو دور آسیب ببیند و یک دور **اتصال کوتاه** شود.»

**M5** i:70 and z:3 to z:5. The opening asks three things: which test, why it did not show the fault, what must change. Answer and summary leave out "why". Paste (i:70): «**آزمون گرادیان باید خرابی را نشان می‌داد. نشان نداد، چون در دقیقه اول، پیش از گرم شدن تقویت‌کننده، انجام شد و چون خروجی پایش به همان مقاومتی وابسته است که خراب شده بود. باید هم شرط و هم ابزار عوض شود: خواندن پس از کار پیوسته، با ابزاری بیرون از تقویت‌کننده. حد پذیرش همان ۰٫۶ درصد می‌ماند. تنها تنگ‌تر کردن حد یا تکرار بیشتر، این خرابی را نشان نمی‌دهد.**» z:3: «… کدام آزمون باید خرابی را نشان می‌داد، چرا نشان نداد، و چه چیزی در آن باید عوض شود: حد، تعداد تکرار، شرط یا ابزار؟» z:5: «به همان مقاومت نگاه می‌کند» → «ولتاژ دو سر همان مقاومت است».

**M6** b:12, b:14, d:3, d:19, e:25, i:47, k:11, k:20. Two numbers have the name «حد»: 300 ppm (from the budget) and 251 ppm (acceptance). «حد خطا» in b:12 is in volume 8 the ±a of an instrument. Term: **«حد بخش»** for the first, «حد پذیرش» for the second, never «حد» alone where both occur. b:12: «سهم هر علت بر حسب میلی‌متر است. اگر آن را به کمیتی تبدیل کنیم که در آزمون سنجیده می‌شود، **حد بخش** به دست می‌آید.» Header b:14: «حد بخش». d:3: «حد بخش آهنربا ۳۰۰ ppm است» («سهم» is 1.5 mm). d:21: «از حد بخش کم می‌کنیم تا حد پذیرش به دست آید». i:47: «حد بخش گرادیان ۱ درصد است.» k:20: «از حد پذیرش، ۲۵۱، بیشتر و از حد بخش، ۳۰۰، کمتر است.»

**M7** c:20, i:66, glossary. «معیوب» has a definite fault; "does not meet the demand" is something else: a part with a small fault may meet it (i:66 says so). The glossary defines false acceptance with the demand and false rejection with «سالم». Paste in c:20: «در این درس «معیوب» یعنی سیم‌پیچی که یک دور اتصال کوتاه دارد و «سالم» یعنی سیم‌پیچی بدون آن.» Glossary below. The same line, «بازده آن بیش از حد کم باشد», is the idiom "too low": → «اگر کاهش بازده یک سیم‌پیچ از حد بیشتر باشد، آن را نمی‌پذیریم.»

**M8** i:59, i:66, h:34 (safety). «نصب و جدا کردن مقاومت فقط با تقویت‌کننده خاموش، تخلیه‌شده و قفل‌شده»: no actor, order wrong, no check of the voltage; «کسی به آن دست نمی‌زند» describes. Chapter 31: isolate, lock, discharge, measure the voltage, two persons, maker's instruction. Paste (i:59): «فقط سرویس‌کار آموزش‌دیده همان دستگاه، با دستورکار سازنده: قطع برق، قفل کردن، تخلیه، سنجش نبود ولتاژ؛ سپس نصب مقاومت (@sec-ch31). برای جدا کردن آن همین ترتیب تکرار شود». i:66: «تا وقتی تقویت‌کننده روشن است هیچ‌کس نباید به مقاومت بیرونی، سیم‌های آن یا ولت‌متر دست بزند.»

**M9** k:13 (safety). «قطع حفاظت» can be read "the protection is disconnected"; the list says nothing on what to do, by whom, and looks complete. Second column → «چه چیزی آزمون را فوراً پایان می‌دهد و چه کسی چه می‌کند»; third → «بو، دود، صدا یا دمای نامنتظر، قطع خودکار؛ هر کس حاضر است می‌تواند با دکمه توقف پایان دهد؛ این فهرست کامل نیست».

**M10** a:42 (key idea). Holds for one demand only (example 58.1 shows the opposite for another). → «… خطایی که در آن کمیت حذف می‌شود، **برای همین خواسته** حد تنگ نمی‌خواهد، حتی اگر بزرگ باشد. برای خواسته‌ای دیگر شاید همان خطا مهم‌ترین باشد.»

**M11** g:38 (key idea). «نشانه تغییر کند است، نه پایان تغییر»: after five hours close readings ARE the end. → «نزدیک بودن چند خواندن ثابت نمی‌کند که تغییر پایان یافته است؛ شاید تغییر فقط کند باشد. آخرین تغییر را با ثابت زمانی همان بخش بسنجید و مدت انتظار را با عدد بنویسید.»

**M12** i:78 (key idea). «شرط یا ابزار را عوض کنید» forgets the quantity, the subject of lesson c. → «پیش از نوشتن حد، بنویسید قطعه سالم و قطعه معیوب چه عددی نشان می‌دهند. اگر این دو عدد به‌اندازه کافی فرق نمی‌کنند، کمیت، شرط یا ابزار را عوض کنید؛ تنگ‌تر کردن حد کمکی نمی‌کند.»

**M13** j:38 (key idea). «آزمون را در همان شرط انجام ندهید» gives no order what to do, and the new test itself keeps a reading in the first minute. → «برای هر آزمون بپرسید قطعه معیوب در کدام شرط سالم به نظر می‌رسد. دست‌کم یک خواندن را در شرطی انجام دهید که عدد قطعه معیوب در آن با عدد قطعه سالم فرق دارد.»

**M14** z:47, z:94. «آیا نشان داده‌ایم که خواسته را برآورده نمی‌کند؟» and «نشان نداده‌ایم که … برآورده نمی‌کند». → z:47: «آیا قطعه پذیرفته می‌شود؟ آیا با این اندازه‌گیری معلوم است که قطعه خواسته را نقض می‌کند؟» z:94: «۴٫۲ از حد پذیرش ۳٫۶ بیشتر است، پس قطعه پذیرفته نمی‌شود. ولی از حد بخش ۵ کمتر است: شاید قطعه خواسته را برآورده کند؛ این اندازه‌گیری برای دانستن آن کافی نیست.»

**M15** main:18 (caption). «۵ میلی‌متر کمتر از دقیقه اول» compares with the first minute; the demand (4 mm) compares with 160. The reader gets 5 against 4; the error is 5.9. → «فاصله دو لوله در تصویر شبیه‌سازی‌شده. پس از چهار اسکن، فاصله ۵٫۹ میلی‌متر کمتر از ۱۶۰ است؛ خواسته حداکثر ۴ میلی‌متر بود.»

**M16** d:31. «سر گرم همان جایی باشد» is read «سرگرم», "busy". Also «سر» → «انتها» for a magnet. → «فرض کنید یک انتهای آهنربا نزدیک خروجی هوای گرم تقویت‌کننده باشد … پس از یک ساعت کار، دمای آن انتها ۱ درجه سلسیوس بیشتر است. … بدترین حالت این است که انتهای گرم‌تر همان جایی باشد که میدان آن از پیش کمتر بود.» Also b:55 and d:37.

**M17** i:26, i:37, z:5, z:100. «خروجی پایش گرم», «مقاومت بیرونی سرد»: the outside resistor is always at room temperature; the AMPLIFIER is cold or warm. «سرد» and «گرم» are never defined. Paste in i:26: «در این فصل «سرد» یعنی دقیقه اول، وقتی گرماگیر هنوز هم‌دمای اتاق است، و «گرم» یعنی پس از چهار اسکن پشت سر هم.» i:37: «اگر گروه فقط شرط را عوض می‌کرد، خروجی پایش پس از چهار اسکن هم ۱۰٫۰۰ نشان می‌داد. اگر فقط ابزار را عوض می‌کرد، مقاومت بیرونی در دقیقه اول ۰٫۲ درصد خطا نشان می‌داد و قطعه پذیرفته می‌شد. پس هر یک از این دو تغییر، به‌تنهایی، گروه را به این نتیجه نادرست می‌رساند که گرادیان خطایی ندارد.»

**M18** i:3, i:5, i:20, i:22. «مقصر» and «بی‌گناه» are on the list since chapter 57 (→ «علت»). i:20: «پس آهنربا علت این تغییر نیست.» i:22, last: «**علت، کم شدن گرادیان در راستای تونل است.** این گرادیان با گرم شدن دستگاه کم می‌شود.» Same line, «در دستگاه شبیه‌سازی‌شده فقط محور لوله خراب است، پس آن محور دیگر درست می‌ماند»: the reader is told the hidden fault as the reason. → «در تصویر شبیه‌سازی‌شده، فاصله در محور دیگر درست می‌ماند؛ پس ساعت علت نیست.»

**M19** i:22. «فانتوم را ۹۰ درجه می‌چرخانیم …؛ البته با دستگاه خاموش و خارج از پالس»: an order with an afterthought; "off" also cools the amplifier, so the test would lose the warm state. → «**در شبیه‌سازی، فانتوم را ۹۰ درجه چرخیده می‌گیریم** و با محور گرادیان دیگری می‌خوانیم.»

**M20** f:3. «خطای زمان گیرنده … حداکثر ۱٫۵۹ میکروثانیه **است**» states a property of the machine; it is a limit. → «… **نباید** از ۱٫۵۹ میکروثانیه بیشتر باشد». f:12 «هر ۱۰۰ سطر» = "every 100" → «همه ۱۰۰ سطر».

**M21** f:22. «در چهار اسکن داستان ما ۱۲۸۰ خط در هر اسکن خوانده می‌شود، پس آزمون از یک روز کار دستگاه بسیار کوتاه‌تر است»: four scans or one? And chapter 16 reads 1280 rows SIX times in 9.6 minutes, that is 7680. → «در هر اسکن داستان ما ۷۶۸۰ سطر اجرا می‌شود (۱۲۸۰ سطر، هر کدام شش بار). پس ۳۰۰۰ سطر کمتر از نصف یک اسکن، حدود ۴ دقیقه، طول می‌کشد.» For the expert to confirm.

**M22** d:41 (key idea). «رانش یکنواخت»: «یکنواخت» is only "the same everywhere". → «اختلاف دو جا را با ترتیب الف، ب، الف و بازه‌های زمانی برابر بسنجید تا رانشی که آهنگ ثابت دارد حذف شود. آزمون را وقتی هم انجام دهید که دستگاه به دمای کار رسیده است، نه فقط صبح.»

## UNCLEAR

**U1** «سطر» is the row of the sequence (f, main) and of the tables (a:48, b:23, b:55, i:64, j:12, j:34, j:44, k:16). Since chapter 38: table → «ردیف». f:22 «خط», f:34 «خط فضای $k$», z:74 «خط‌ها» → «سطر».

**U2** c:3. «جریان دیگر از آن دور نمی‌گذرد» can be "the other current", and two lines later a current IS induced in it. → «جریان تقویت‌کننده از آن دور نمی‌گذرد. ولی آن دور حلقه‌ای بسته است و هر تغییر گرادیان در آن جریانی القا می‌کند.»

**U3** h:3. «آینه، دقیق، به شکلی نادرست ساخته شده بود». → «آینه را با خطایی بسیار کوچک، ولی به شکلی نادرست ساخته بودند.»

**U4** h:9 and everywhere. «مقاومت جریان» reads "resistance of the current". → «مقاومت سنجش جریان». «خروجی پایش» stands in the opening table and is explained only in h:9. Paste under the table (main:15): «خروجی پایش، ولتاژی است که خود تقویت‌کننده برای نشان دادن جریانش بیرون می‌دهد.»

**U5** d:21 «نوفه هر خواندن ۲۰ ppm», k:11 «دوباره با نوفه کمتر». In volume 8 «نوفه» is the noise of the signal. → «پراکندگی هر خواندن ۲۰ ppm است»؛ «دوباره، با نصف عدم قطعیت» (as in k:20).

**U6** h:34. «ابزار مستقل باید در علت خرابی شریک نباشد»: «باید … نباشد», and «مستقل» is statistical in b. → «ابزاری را **مستقل** می‌نامیم که علت خرابی در آن اثر ندارد. جدا بودن جعبه برای این کافی نیست.»

**U7** h:19, h:11, i:43. The monitor «با اطمینان بیشتری خطا را پنهان می‌کند», the loop «نگاه می‌کند»: instruments have no confidence and no eyes. → «هر چه حلقه بهتر کار کند، خروجی پایش به فرمان نزدیک‌تر است و خرابی کمتر دیده می‌شود.» Caption: «حلقه فرمان و خروجی پایش هر دو ولتاژ یک مقاومت را به کار می‌برند. مقاومت بیرونی و ولت‌متر جدا به آن مقاومت وابسته نیستند.»

**U8** a:36. «میدانی که خواسته نخست را برآورده می‌کند، ممکن است دومی را برآورده نکند.» Which is first? → «میدانی که خواسته آن فصل را برآورده می‌کند، شاید خواسته فاصله ۱۶۰ میلی‌متری را برآورده نکند.»

**U9** a:23. «نمونه‌ها را با ساعت خود برمی‌دارد» reads "removes". → «با ساعت خود نمونه می‌گیرد». a:52 «چند میلی‌متر می‌ارزد» → «چند میلی‌متر اثر دارد».

**U10** b:3 «درون خواسته باشد» → «خواسته را برآورده کند». b:41 «از ۲٫۲۸ تا ۴ جا مانده است … آیا این کار بی‌خطر است؟» (danger to whom?) → «۲٫۲۸ از ۴ بسیار کمتر است … آیا در این صورت هم خواسته برآورده می‌شود؟»

**U11** e:32 (caption). «نسبت $r$ یکی ۹٫۳ درصد کم است» → «بهره دو تقویت‌کننده در ۱ میلی‌وات یکسان است. نسبت $r$ برای تقویت‌کننده معیوب ۹٫۳ درصد کمتر از ۱ است و آن را نمی‌پذیریم.»

**U12** e:36. «میدان سیم‌پیچ را حلقه‌ای کوچک نشان می‌دهد» (object first; also no actor). → «حلقه کوچکی که پیش از روشن شدن تقویت‌کننده نصب شده است، میدان سیم‌پیچ را هنگام پالس نشان می‌دهد.»

**U13** f:38, f:42. «سخت‌ترین توالی مجاز»: hard for whom, allowed by whom? → «توالی‌ای که کوتاه‌ترین سطرها و بیشترین داده دریافتی را دارد و قرار است در دستگاه به کار رود». Key idea: «… و آزمون را با پرکارترین توالی‌ای اجرا کنید که قرار است به کار رود.» f:18 «آزمون‌ها را با موفقیت می‌گذراند» → «در ۹۰ درصد آزمون‌ها پذیرفته می‌شود»؛ «شانس» → «احتمال».

**U14** m:26. «اتصالی ضعیف» is read as «اتصالی», the everyday word for a short circuit. → «یک اتصال شل در کابل فرستنده، به طور میانگین در یک پالس از هر ۴۰۰ پالس جرقه می‌زند.» Add at the end of m:36: «این مسئله روی کاغذ است: دستگاهی را که در آن جرقه دیده یا شنیده شده باید خاموش کرد، نه اینکه آزمون را ادامه داد.»

**U15** k:35, z:84. «۶۰ ppm اختلاف می‌بیند»: the result, or the difference between two persons? → «نتیجه نفر دوم ۶۰ ppm با نتیجه نفر نخست فرق دارد.» z:84: «۶۰ ppm نزدیک به رانش دو دقیقه، ۶۴ ppm، است.»

**U16** j:34. «پنج شرط همین فصل‌اند: دما، سطح، تعداد، زمان یا ابزار مشترک»: the instrument is not a condition in this chapter, and the order of readings is missing. → «در بیشتر ردیف‌ها، خرابی به یکی از دلیل‌های همین فصل پنهان می‌ماند: دما، ترتیب خواندن، سطح خروجی، تعداد رویداد، مدت انتظار، یا ابزاری که در علت خرابی شریک است.»

## WISH

**V1** z:148. «چهار تابع زیر همه خرابی داستان‌اند» reads "all four are faults". → «خرابی داستان در همین چهار تابع نوشته شده است. خروجی تابع سوم، پایش، برای قطعه سالم و معیوب یکی است.»
**V2** m:44. «۳۰٫۵ درجه نهایی» is a rise, not a temperature → «افزایش دمای نهایی، ۳۰٫۵ درجه».
**V3** z:20. «اندازه معمول مجموع» → «متناسب با اندازه معمول مجموع», as in b:33.
**V4** i:47. The reader looks for a changed limit; the opening already had 0.6. Add: «این همان حد پذیرش جدول آغاز فصل است؛ حد عوض نشده است.»

## Headings

| Place | Now | Write |
|---|---|---|
| title | … در آن شکست می‌خورد | آزمون زیرسامانه‌ها: حد پذیرش، شرط و ابزار آزمون |
| a | از خواسته تصویر به یک بخش دستگاه | حساسیت: هر خطا فاصله را چقدر عوض می‌کند؟ |
| a, small | تصویر، جا را از بسامد می‌خواند / حساسیت، پیش از حد | خطای میدان و جابه‌جایی در تصویر / مقایسه حساسیت‌ها |
| b | بودجه خطا: ۴ میلی‌متر برای چند نفر | بودجه خطا: تقسیم ۴ میلی‌متر میان علت‌ها |
| b, small | همه پذیرفته، کل ناپذیرفته | همه بخش‌ها پذیرفته می‌شوند، ولی دستگاه نه |
| c | جای حد: میان قطعه سالم و معیوب | کمیت آزمون: قطعه سالم و معیوب در چه چیزی فرق دارند؟ |
| c, small | دو گروه / کمیت را عوض کنید | پراکندگی بازده در دو گروه / کمیت مناسب‌تر: مقاومت هر دسته |
| d | آزمون آهنربا: دما و ترتیب خواندن | keep |
| d, small | شرطی که قطعه را معیوب نشان می‌دهد (reads "makes a good part look faulty") | خرابی‌ای که فقط پس از گرم شدن دیده می‌شود |
| e | آزمون فرستنده: سطح کار | آزمون فرستنده: سطح خروجی هنگام کار |
| e, small | خروجی سقف دارد / خواسته | بیشترین خروجی و فشردگی بهره / خواسته: زاویه پالس وارونگی |
| f | آزمون زمان‌بندی: تعداد رویداد | آزمون زمان‌بندی: چند سطر لازم است؟ |
| f, small | شمردن / بیشترین، نه میانگین / … را بیدار می‌کند | احتمال ندیدن خرابی کمیاب / بیشترین دیرکرد را ثبت کنید / توالی‌ای که خرابی در آن رخ می‌دهد |
| g | «صبر کنید تا پایدار شود» | مدت انتظار: چه زمانی دما به حالت پایا نزدیک است؟ |
| g, small | کند، نه پایدار | تغییر کند با حالت پایا یکی نیست |
| h | ابزاری که همان خرابی را دارد | ابزار آزمون: علت مشترک با قطعه |
| h, small | تقویت‌کننده‌ای که خودش را می‌سنجد | خروجی پایش چه چیزی را نشان می‌دهد؟ |
| i | پاسخ: کدام آزمون باید آن را نشان می‌داد؟ | پاسخ: کدام آزمون باید خرابی را نشان می‌داد؟ |
| i, small | مقصر را تصویر محدود می‌کند / چهار خواندن | جدا کردن علت‌ها با دو اسکن / دو شرط و دو ابزار |
| j | آزمون‌های دیگر در یک نگاه | keep |
| k | برگه‌ای که دو نفر یکسان اجرا می‌کنند | درس تکمیلی: برگه آزمون |
| main:42 | این فصل اجازه کار نیست | keep |

Without the prefix, h «ابزار آزمون: علت مشترک با قطعه» does not give the answer away; do not put «گرادیان» into any heading before i.

## Additions to the term table of volume 8 (binding for 59 to 61)

| English | Write | One meaning | Not |
|---|---|---|---|
| test plan | طرح آزمون | which tests, in which order | برنامه (software only) |
| test sheet, procedure | برگه آزمون | the written steps of ONE test | |
| test condition | شرط آزمون | what must hold while reading: temperature, order, level, count, wait | for the state of a device: «وضعیت»؛ «حالت کاری» is a term of the standard (37) |
| condition of use | شرط کار | values of the test condition during imaging | شرایط واقعی |
| limit of a part | حد بخش | share of the budget, converted to the tested quantity | حد خطا، «حد» alone |
| acceptance limit | حد پذیرش | «حد بخش» minus the guard band | معیار قبول/رد |
| error budget, share | بودجه خطا، سهم | share in the unit of the DEMAND (mm) | |
| fault; faulty, good part | خرابی؛ معیوب، سالم | a definite defect; not the same as "does not meet the demand" | عیب، مقصر |
| a faulty part is not accepted | آزمون قطعه معیوب را نمی‌پذیرد؛ عدد قطعه معیوب از حد پذیرش بیشتر است | | قطعه شکست می‌خورد؛ قطعه رد می‌شود |
| the test shows the fault | خرابی را نشان می‌دهد / نشان نمی‌دهد | | می‌گیرد، می‌بیند، بیدار می‌کند |
| hidden fault | خرابی پنهان | exists, but the test gives the number of a good part | |
| deliberate fault | خرابی عمدی؛ «تزریق خرابی» for the method (62) | | خرابی ساختگی |
| built-in monitor | خروجی پایش | signal by which a device reports on itself | ابزار داخلی |
| independent instrument | ابزار مستقل | the cause of the fault does not act on it; define once | «جدا» is only "separate box" |
| current-sense resistor | مقاومت سنجش جریان | | مقاومت جریان |
| cold, warm | سرد، گرم | of the DEVICE, with a definition (first minute; after four scans) | of an instrument that keeps its temperature |
| steady state | حالت پایا | with the remaining change as a number | پایدار (only in quotes, as the vague word) |
| output level | سطح خروجی؛ «سطح کار» after its definition | | «سطح» alone in a list |
| load | مقاومت ۵۰ اهمی؛ «بار آزمون» (62) | name what is connected | بار مناسب |
| row | سطر: of the sequence; ردیف: of a table | | خط |
| bore | تونل آهنربا، محور تونل | | لوله |
| requirement tracing (61) | ردیابی خواسته‌ها | | زنجیره ردیابی; «الزامات» |

Titles in `chapters.yml` that still break the table: 58 («معیار قبول/رد»), 59 («آزمون سطح‑سامانه» → «آزمون کل دستگاه»; «دقت هندسی» → «اعوجاج هندسی»), 61 («الزامات» → «خواسته‌ها»).

## Glossary

- `false acceptance`: «پذیرفتن قطعه‌ای که خواسته را برآورده نمی‌کند.»
- `false rejection`: «نپذیرفتن قطعه‌ای که خواسته را برآورده می‌کند.» (now «سالم»; the pair must use one criterion)
- `error budget`: «تقسیم خطای مجاز یک خواسته میان علت‌های آن؛ هر سهم پس از تبدیل به کمیت آزمون، حد یک بخش می‌شود.»
- `temperature coefficient`: «تغییر نسبی یک کمیت، مانند مقاومت، به ازای یک درجه تغییر دما.»
- New: `monitor output`, «خروجی پایش»: «سیگنالی که خود دستگاه برای نشان دادن یکی از کمیت‌هایش، مانند جریان، بیرون می‌دهد.» first_chapter 58.
- New: `part limit`, «حد بخش»: «بیشترین خطایی که بودجه خطا برای یک بخش می‌پذیرد؛ حد پذیرش به اندازه حاشیه پذیرش از آن کمتر است.» first_chapter 58.

## Print (printed page)

1. p. 7, table 58.1: units stand in brackets at the end of long texts and break onto a line of their own («(ppm)»). Give them a column «یکا», before «حد پذیرش».
2. p. 11, table 58.3: «$15\ \mathrm{\mu T}$، یعنی ۳۰۰ ppm» mixes both kinds of digits in one cell → «۱۵ میکروتسلا، یعنی ۳۰۰ ppm». The header «سهم $a_i$ (mm)» breaks into three lines: wider column.
3. p. 14, table 58.5: the four result columns have no unit, only the caption says per cent → «بازده: رد نادرست (درصد)» etc.
4. p. 14, figure 58.5: the two dashed limits differ (−0.75 and −1 per cent) and the caption does not say so → add «خط‌چین: حد ۰٫۷۵ درصد (راست) و ۱ درصد (چپ).»
5. pp. 29, 30, tables 58.12 to 58.14: rows of two and three lines touch each other; one cannot see where a row ends. Space or thin rules between the rows. «رانش آهنربای بسته» → «رانش آهنربا در حالت پایدار بسته» («آهنربای بسته» is the cylinder, chapter 20); «۰٫۱ ppm در ساعت» → «حداکثر ۰٫۱ ppm در ساعت».
6. p. 10, figure 58.3: the order (everywhere, gradient, one place) differs from the list on p. 9 (everywhere, one place, gradient). Same order; «کمتر» twice → «$158.4$» and «$159.5$», the numbers of the text.
7. p. 28, equation 58.11: per cent only behind the result → «$1\,\% - 2\times0.2\,\% = 0.6\,\%$».
8. p. 35: twelve blocks of answers without a break; each answer on its own line.
9. White areas at the foot of pp. 14, 20, 22, 24, 33.

Signs, minus values and Persian decimals are in the right order on the pages that I looked at.

## New recurring faults, for all writers

- «حتماً دیده نمی‌شود» reads "certainly not": «کافی نیست», «ممکن است دیده نشود».
- A chapter on tests: a PART does not «شکست می‌خورد» and is not «رد می‌شود»; the test does not accept it.
- A key idea "the better quantity lowers both errors" is tested against every row of the table at the same limit.
- «آموزش @sec-…» makes reading a chapter a training. «هنگام پالس دست نزنید» allows it between two pulses.
- A sheet is tried out by reading it, never by handing a device to a person who does not know it.
- "Cold" and "warm" belong to the part that changes its temperature, not to the instrument beside it.
- «سر گرم» is read «سرگرم»; «اتصالی» is a short circuit; «بیش از حد کم» is "too low".
- The map figure is part of the text: it must not name the answer of the opening puzzle.
- The caption of the opening figure compares with the value from which the demand is counted.
- A root of squares is a size, not a probability; a sum of limits guarantees only if it is at most the demand.
- An instrument misses a fault because it shares the CAUSE, not because it sits inside the box («درون قطعه»).

## For `picture-words.yml`

«قطعه.{0,20}شکست می‌خور» → پذیرفته نمی‌شود؛ «بی‌گناه» → علت نیست؛ «مقصر» → علت (10 files: look at each)؛ «خرابی ساختگی» → خرابی عمدی؛ «خرابی را بیدار» → خرابی در آن رخ می‌دهد؛ «لوله آهنربا|محور لوله» → تونل آهنربا، محور تونل؛ «سر گرم» → انتهای گرم‌تر؛ «سقف (?:خروجی|دارد)» → بیشترین خروجی؛ «میلی‌متر می‌ارزد» → اثر دارد؛ «ناپذیرفته» → پذیرفته نشده؛ «مقاومت جریان» → مقاومت سنجش جریان (chapters 23, 24, 30, 57 contain the string: check by hand).

## Not checked

- The physics and the numbers, except: 5.9 mm; 7.4 degrees in g:19; 364 s in m:46; 1.01 % in m:44; the false rejections of table 58.5 as printed; 480 × 16 = 7680 rows from chapter 16.
- The sources (no web): Hubble report, data sheets, Gunter 2009, JCGM 106, ILAC-G8. For the expert: does ILAC-G8 call the zone between the two limits the guard band (k:20)?
- Chapters 59 to 61 are not rewritten; the table follows their titles in `outline/chapters.yml`.
