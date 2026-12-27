# Chapter 57, language review

**Counts:** 11 WRONG, 25 MISLEADING, 18 UNCLEAR, 4 WISH, 58 rows; then settled words, the term table of volume 8, glossary, 12 print faults.

Places: `main:NN` = `chapters/57-test-engineering-equipment.qmd`; `a:NN` … `z:NN` = the lesson file `_57-a-word.qmd` … and its line; "p. N" = printed page. The main file, all 14 lesson files, the words of the 12 figures and print pages 7 to 42 were read.

## The six questions in short

1. **One meaning each?** No, five conflicts. «تردید» (13) and «عدم قطعیت» (31) name one quantity (M1); «عدم قطعیت» is defined as a width and used as a standard deviation (M2); «خطای یکسان» and «خطای مشترک» stand side by side without a word on the difference (M3); «صافی» (21) is «فیلتر» in the whole book (T1); «حد» is limit of error, demand and acceptance limit (T table). «پراب», «رانش», «رواداری», «حاشیه پذیرش», «نوفه», «کف نوفه» agree with 6, 27, 36, 51. Table of volume 8 below.
2. **Same words in answer and question?** Not quite. "Both are right" is exact only if each number has its own name. The opening says that BOTH methods divide by the noise of ONE image (W1); the answer says that 51 does not. As printed it sounds like an evasion, and the demand is called fulfilled for a purpose that nobody asked about (W2). The verdict itself («نه») is clear, but stands in the third paragraph.
3. **Simulated, calculated, assumed, quoted?** Good in the opening, data and scope. Unclear in lessons a, b, d, e, f: «در تمرین هادی … دیده می‌شود» reads as practice at a bench (M4). The selection of the series is told only on p. 40 (M5). No standard is quoted that was not opened: IEC 62464-1 is named with "catalogue page only", NEMA without number. One value looks like a quoted safety limit: 41 °C (W9).
4. **Title:** «اندازه‌گیری دستگاه» can be read "measuring BY the device" and is close to «دستگاه اندازه‌گیری». Proposal: **«اندازه‌گیری و عدم قطعیت: ابزارها، فانتوم و تصمیم»**. Headings: M19.
5. **Safety box:** no permission in its first line, but two sentences read as one (M6, M7), and an instruction of lesson f contradicts it (M8).
6. **Print:** signs and units are right on every page. Faults: last section.

## WRONG

**W1** main:28. Now: «نسبت سیگنال به نوفه در هر دو روش، میانگین سیگنال تقسیم بر انحراف معیار نوفه یک تصویر است.» Problem: false for Niloofar's method; the whole answer (j:54) is that 51 is not the noise of one image. A reader who believes this line cannot accept the answer. Paste: «هر دو روش میانگین سیگنال را بر یک انحراف معیار تقسیم می‌کنند. مریم آن را از پیکسل‌های تفاضل دو تصویر به دست می‌آورد و بر $\sqrt2$ تقسیم می‌کند؛ نیلوفر آن را از ۱۰۰ مقدار یک پیکسل به دست می‌آورد. هر دو، نتیجه را «نسبت سیگنال به نوفه» نامیده‌اند.»

**W2** j:51–56. Now: «هر دو درست‌اند، هر کدام برای کمیتی دیگر … ۹۹: … برای دیدن جزئیات در یک تصویر خواسته برآورده شده است … پس پاسخ برگه «نه» است.» Problem: the sheet has one demand, for following a specimen in time; there is no demand for details in one image, so none is fulfilled. The two quantities get no names. Paste:
«**خواسته «دست‌کم ۸۰» برآورده نشده است.** گروه می‌خواهد جسم را در طول زمان دنبال کند و برای این کار عدد ۵۱ مهم است.
هر دو محاسبه درست‌اند، ولی دو کمیت را می‌سنجند:
- **۹۹، نسبت سیگنال به نوفه درون یک تصویر:** میانگین سیگنال تقسیم بر انحراف معیار نوفه همان تصویر. اگر خواسته درباره یک تصویر بود، برآورده می‌شد، چون ۹۹ از حد پذیرش ۸۶ بیشتر است.
- **۵۱، نسبت سیگنال به نوسان از تصویر به تصویر:** میانگین یک پیکسل تقسیم بر انحراف معیار همان پیکسل در سری. از حد پذیرش ۹۲ کمتر است؛ از خود ۸۰ هم کمتر است.
برگه خواسته‌ها هم کامل نبود: ننوشته بود کدام یک از این دو نسبت را می‌خواهد.»
Use the two names in z:5, l:9, l:32, in the axis or labels of @fig-ch57-scene only after the answer, and in chapters 58 to 60.

**W3** d:47 (key idea). Now: «اسیلوسکوپ در بیرون از پهنای باند، نرخ یا پله خود خطا نمی‌دهد؛ شکلی تمیز و نادرست می‌دهد.» Problem: «خطا نمی‌دهد» says "makes no error", the opposite. Paste: «اگر بسامد، مدت پنجره یا ارتفاع موج با پهنای باند، نرخ نمونه‌برداری یا پله اسیلوسکوپ سازگار نباشد، اسیلوسکوپ هشدار نمی‌دهد: شکلی تمیز ولی نادرست نشان می‌دهد. پیش از خواندن، هر سه را بررسی کنید.»

**W4** e:33. Now: «با اتصال کوتاه ۱۰ نانوهانری، تشدید به حدود ۵۲۰ مگاهرتز می‌رود.» Problem: «اتصال کوتاه» is short circuit; ten lines later the safety box warns of exactly that («اتصال کوتاه می‌سازد»). Paste: «اگر سیم زمین کوتاه‌تر شود و القاوری آن به ۱۰ نانوهانری برسد، بسامد تشدید حدود ۵۲۰ مگاهرتز می‌شود.»

**W5** d:43 (twice). Now: «موجک ۲۰ میلی‌ولتی». Problem: «موجک» is wavelet; the glossary word for ripple is «تموج» (chapter 31, 46 uses). Paste: «تموج ۲۰ میلی‌ولتی روی ولتاژ ۸ ولت دیده نمی‌شود. تموج را باید جدا و با مقیاس کوچک دید، یا با مبدلی که بیت بیشتری دارد.»

**W6** h:35. Now: «**بار الکتریکی سیم‌پیچ.**» Problem: this is electric charge; meant is the loading of the coil by the body. Paste: «**اثر جسم بر سیم‌پیچ.** آب خالص، برخلاف جسم رسانا، تقریباً نوفه‌ای به سیم‌پیچ اضافه نمی‌کند.» (this also removes «مانند … نمی‌سازد», which reads "like a conducting body it makes no noise").

**W7** j:11 (table). Now: «نه پیکسل دیگر: ۴۲ تا ۵۵». Problem: «نه» reads "no, another pixel". Paste: «۹ پیکسل دیگر: ۴۲ تا ۵۵».

**W8** g:37 (key idea) and g:25. Now: «ارتفاع خط به پهنای صافی بستگی ندارد»؛ «پهنا را ده برابر کنید: خط می‌ماند، نوفه ۱۰ دسی‌بل بالا می‌آید». Problem: the table above it disproves both: the displayed line goes from −109.8 to −108.5 to −103.0. Also «ارتفاع» on a decibel axis is not proportional to the width; the power is. Paste (key idea): «توان یک خط باریک به پهنای فیلتر بستگی ندارد؛ توان نوفه با آن متناسب است. آنچه نمایش داده می‌شود جمع این دو است. توان نوفه را باید از میانگین توان به دست آورد، نه از میانگین دسی‌بل.» Paste (g:25): «اگر نمی‌دانید قله‌ای خط است یا نوفه، پهنا را ده برابر کنید: نوفه ۱۰ دسی‌بل بالا می‌آید. خطی که پس از این تغییر هنوز دست‌کم ۱۰ دسی‌بل بالاتر از کف نوفه باشد، کمتر از نیم دسی‌بل تغییر می‌کند.»

**W9** c:53. Now: «گرمای سطحی باید حداکثر ۴۱ درجه سلسیوس باشد». Problem: «گرمای سطحی» is "superficial heat"; meant is the temperature of a surface. 41 °C without a word on its origin is read as a safety limit that the book gives. Paste: «در یک تمرین فرضی، دمای یک سطح باید حداکثر ۵۰ درجه سلسیوس باشد (این عدد حد ایمنی نیست) و عدم قطعیت دماسنج، با ضریب پوشش ۲، ۰٫۵ درجه است. حد پذیرش چقدر است؟» Answer z:73: «۴۹٫۵ درجه سلسیوس».

**W10** main:5. Now: «برنامه ۱۰۰ تصویر یکسان می‌سازد». Problem: identical images would have no noise and no puzzle. And «مانند کنسولی که …، همه مرحله‌های آماده‌سازی هم …» has no subject for the comparison. Paste: «برنامه ۱۰۰ تصویر با تنظیم‌های یکسان می‌سازد، هر کدام ۶۴ در ۶۴ پیکسل. برنامه کنسولی را شبیه‌سازی می‌کند که پیش از هر تصویر همه مرحله‌های آماده‌سازی، از جمله تنظیم بهره گیرنده، را تکرار می‌کند.»

**W11** d:29. Now: «هر ۶۴ خوانش یک مسیر». Problem: "every 64 readouts" (known fault of chapter 13). Paste: «پالس و همه ۶۴ خوانش یک مسیر». The sentence before it: «بیشترین نرخ نمونه‌برداری برابر است با تعداد نمونه‌های حافظه تقسیم بر مدت پنجره.»

## MISLEADING

**M1** 13 places (main:20, b:13, b:69, b:74, f:50, j:47, l:11, l:20, l:22, l:36, l:41, m:50, figure map). «تردید» beside «عدم قطعیت». It is a state of mind, and «هر تردید باید به تردیدی در نتیجه تبدیل شود» is a riddle. Write «عدم قطعیت» everywhere; «تردید مجاز» → «عدم قطعیت پذیرفتنی»; b:13: «پیش از جمع کردن، عدم قطعیت هر ورودی را به سهم آن در عدم قطعیت نتیجه تبدیل می‌کنیم.»؛ main:20: «عدم قطعیت نتیجه مریم، به سبب تعداد محدود داده‌ها، فقط حدود ۳٫۵ درصد و عدم قطعیت نتیجه نیلوفر حدود ۷ درصد است.»

**M2** b:36, glossary. «پهنای مقدارهایی که …» is the definition, but u, 2.6 %, 3.5 % and 7.1 % are standard deviations, and c:53, l:32 use k = 2. Paste: «**عدم قطعیت اندازه‌گیری** ([measurement uncertainty]{.ltr}) عددی است که نشان می‌دهد مقدارهایی که با دانسته‌های ما می‌توان به کمیت نسبت داد، چقدر پراکنده‌اند. در این کتاب، اگر ضریبی ننویسیم، عدم قطعیت همان انحراف معیار است. اینجا ۲٫۶ درصد است.» Add once: «خطا، اختلاف نتیجه با مقدار درست است و معمولاً آن را نمی‌دانیم؛ عدم قطعیت را می‌توان حساب کرد.» The chapter never separates the two.

**M3** a:10, b:48–69, i, j:60. «خطای یکسان» (a) becomes «خطای مشترک» (b) and «ضریب مشترک» (i, j) without a bridge, though j:35 says «مانند معادله ۵۷٫۱». Paste in b:56: «خطای یکسان در همه خواندن‌های **یک** کمیت یک مقدار دارد. اگر یک علت در **چند** کمیت خطا بسازد، آن را **خطای مشترک** می‌نامیم؛ اثر آن بر نتیجه به علامت حساسیت‌ها بستگی دارد.» This agrees with chapter 6 (shared by readings) and 51 (same in all parts).

**M4** a:3, b:3, d:3, e:3, f:3. «در تمرین هادی، فرستنده به مقاومت ۵۰ اهمی وصل است و اسیلوسکوپ … نشان می‌دهد» reads as an event at a bench. Paste once, at the end of main:42: «در درس‌های این فصل، «تمرین» یعنی مسئله‌ای روی کاغذ: عددهایی که ابزار «نشان می‌دهد» فرض یا محاسبه‌اند و هیچ‌کدام اندازه‌گیری نیستند.» d:3: «اولی در محاسبه ۱٫۰۰ ولت و دومی ۰٫۶۲ ولت نشان داده می‌شود.» f:3: «فرض کنید در گزارشی نوشته‌اند: …».

**M5** main:3, z:179. The series is the one of 200 nearest to the medians, told only on p. 40. Paste after «برنامه ساخته است»: «از ۲۰۰ سری، سری‌ای را نشان می‌دهیم که نتیجه‌هایش به میانه همه سری‌ها نزدیک‌تر است.» z:179 now «سری نزدیک به میانه چهار نتیجه نشان داده شده است» → «سری‌ای نشان داده شده است که چهار نتیجه آن به میانه‌های ۲۰۰ سری نزدیک‌ترین است». And j:60 must carry the 87 per cent: «در شبیه‌سازی ما، ۸۷ درصد سری‌ها پس از این اصلاح از حد پذیرش ۹۲ بیشتر بودند.»

**M6** e:40 (safety). Now: «تمرین این درس با توان بسیار کم است.» Reads: with low power you may connect the probe. Paste: «این درس محاسبه‌ای روی کاغذ است و دستور وصل کردن پراب به سیم‌پیچ نیست، حتی با توان کم.»

**M7** e:41 (safety). Now: «فقط فرد آموزش‌دیده همان دستگاه باید به آن نزدیک شود.» «باید» makes it a duty and a permission. Paste: «تقویت‌کننده گرادیان و بانک خازن آن حتی پس از خاموش شدن کشنده‌اند. هیچ‌کس نباید به استناد این کتاب به آن‌ها نزدیک شود یا آن‌ها را باز کند؛ این کار آموزش و مجوز جدا می‌خواهد (@sec-ch31).»

**M8** f:18 against e:42. «سیم‌پیچ را بردارید و انتهای کابل را باز بگذارید» stands one page after the ban on an open cable. Paste after it: «این آزمون فقط برای موج بسیار ضعیف تحلیلگر شبکه است. تقویت‌کننده فرستنده هرگز نباید به کابل باز وصل باشد.»

**M9** e:39 (safety). «نقطه ولتاژدار» → «نقطه برق‌دار» (chapter 64); «زمین حفاظتی ابزار را هم هرگز نباید قطع کرد» → «رسانای حفاظتی ابزار هرگز نباید قطع شود» (chapter 64). e:42 «کابل و پراب می‌توانند بسوزانند» has no object → «تماس با کابل یا پراب می‌تواند بدن را بسوزاند».

**M10** j:24–25. The second prediction, 1.7 %, is written "before looking", but nothing shows where it comes from; it equals the result. Paste: «اگر همه پیکسل‌های یک تصویر با هم تغییر کنند، میانگین‌گیری این بخش را کم نمی‌کند. نوفه درون تصویر را مریم سنجیده است: ۱ تقسیم بر ۹۹، یعنی ۱٫۰۱ درصد. آنچه می‌ماند $\sqrt{1.96^2-1.01^2}=1.68$ درصد است.»

**M11** j:47. Now: «**دو عدد دیگر با هم مخالف نیستند.**» Reads "two OTHER numbers". Paste: «**پس ۹۹ و ۵۱ با یکدیگر تناقض ندارند.**»

**M12** j:66. «سری را با بهره ثابت تکرار کنید … علت پیدا شده است». The cause in this story is a factor put in by the program (z:200), and the machine does not exist. Paste: «در داستان ما ضریب مشترک را برنامه گذاشته است. اگر دستگاه ساخته‌شده چنین نوسانی نشان دهد، نخستین گمان بهره گیرنده است … سری را با بهره ثابت تکرار می‌کنیم. اگر نوسان میانگین ۴۰۰ پیکسل به حدود ۰٫۰۵ درصد رسید، تنظیم بهره علت بوده است.»

**M13** j:24, j:66, l:18. Two values for "independent": 0.10 % and 0.05 %, once with «نزدیک به پیش‌بینی». Say why in j:66: «پیش‌بینی ۰٫۱۰ درصد همه نوسان ۱٫۹۶ درصدی پیکسل را مستقل می‌گرفت؛ بدون ضریب مشترک، نوسان پیکسل فقط ۱ درصد است و یک‌بیستم آن ۰٫۰۵ درصد می‌شود.»

**M14** c:56. «با حد ۸۶، نتیجه ۹۹ به‌راحتی پذیرفته می‌شود و ۵۱ به‌روشنی نه.» The limit for 51 is 92 (own answer z:73). Paste: «۹۹ از حد پذیرش خود، ۸۶، بسیار بیشتر است و ۵۱ از حد پذیرش خود، ۹۲، بسیار کمتر.»

**M15** l:26 against f:32–50. Calibration is «مقایسه ابزار با مرجع» in l, but in f it finds D, T, S and corrects the reading; in chapter 41 it finds a number. Paste in f:32, before the table: «**کالیبراسیون** یعنی یافتن رابطه میان عددی که ابزار نشان می‌دهد و مقدار معلوم یک مرجع. اصلاح عدد با این رابطه گام بعدی است.» and use the same sentence in l:26. f:48 «بدون کالیبراسیون» → «بدون این اصلاح».

**M16** j:12, z:64. «رانش یکنواخت». «یکنواخت» is only "the same everywhere" (and the bottle is «یکنواخت»). → «رانش با آهنگ ثابت»؛ z:64 «رانشی با آهنگ ثابت بگذارید که در طول ۱۰۰ تصویر …».

**M17** m:30. «میانگین بیشتر وقتی خوب است که …» reads "the average is mostly good when". → «میانگین‌گیری از خواندن‌های بیشتر فقط وقتی نتیجه را بهتر می‌کند که کمیت در آن مدت ثابت بماند.»

**M18** m:56. «تصمیم نادرستی را پیشنهاد می‌کرد»: nobody knows the right decision; the lesson has just said so. → «عدد ۰٫۰۸ بدون اصلاح کابل کمتر از حد به نظر می‌رسید و خواسته به‌نادرست برآورده‌شده اعلام می‌شد.»

**M19** headings that do not name their subject (standard, section 4, rule 7). a: «کمیت مورد اندازه‌گیری: مقاومت سیم‌پیچ چند اهم است؟»؛ c: «حد پذیرش: آیا ۸۲ دست‌کم ۸۰ است؟»؛ d: «اسیلوسکوپ: آیا موج نمایش‌داده‌شده همان موج مدار است؟»؛ e: «اثر پراب بر مدار»؛ f: «ضریب بازتاب و صفحه مرجع»؛ g: «تحلیلگر طیف: چرا کف نوفه با پهنای فیلتر تغییر می‌کند؟» («پیچ تنظیم» is a screw)؛ h: «فانتوم: ماده، میدان، دما و زمان»؛ i: «روش تفاضل چه تغییری را نشان نمی‌دهد؟»؛ j: «پاسخ: ۹۹ یا ۵۱؟». Small headings: «یونی که میدان را حس می‌کند» → «واهلش‌افزایی به میدان بستگی دارد»؛ «کابل بد، سیم‌پیچ را خوب نشان می‌دهد» → «اتلاف کابل ضریب بازتاب را کوچک نشان می‌دهد»؛ «پول را کجا خرج کنیم؟» → «کدام سهم را نخست کم کنیم؟»؛ «دما، دو علامت» → «اثر دما بر $T_1$»؛ «آنچه مقصر نیست» → «علت‌هایی که کنار گذاشته می‌شوند»؛ «پراب خود را تار می‌کند» → «افت سیگنال پراب در گرادیان».

**M20** «نمونه» has four meanings: specimen (main:3, j, k, l), sample of the signal (d:27–39), prototype (h:9), example (l:32). Rule since chapter 4: in a chapter with sampling only the second. Specimen → «جسم»; l:32 → «دما و نمک در این سطر فقط مثال‌اند». «جسم» is then taken from the calibration pieces of f:32–55 and l:43: «سه جسم معلوم» → «سه قطعه معلوم», «جسم چهارمی» → «قطعه چهارمی».

**M21** «صفحه» has four meanings: screen (d, e:33, z:40), reference plane (f), geometric plane (z:89), web page (z:183–184). Screen → «صفحه نمایش» every time; d:43 «اگر صفحه ۱۰ ولت باشد» → «اگر کل ارتفاع صفحه نمایش ۱۰ ولت باشد»; caption f:20 «یک سیم‌پیچ، دو صفحه، دو عدد» → «یک سیم‌پیچ، دو صفحه مرجع و دو مقدار ضریب بازتاب. هر مقدار فقط برای صفحه خود درست است.»

**M22** k:3. «۱٫۳ درصد کمتر از خواسته»: «خواسته» is the demand of the sheet in this chapter. → «کمتر از مقدار فرمان». «نمونه چه دید؟» → «میدان در محل جسم چقدر بود؟»؛ «تقویت‌کننده چه کرد؟» → «جریان سیم‌پیچ چقدر بود؟».

**M23** h:43 (key idea). «فانتوم نیمی از اندازه‌گیری است» is a figure of speech with a number. → «نتیجه اندازه‌گیری به فانتوم هم بستگی دارد: ماده، میدان، دما و مدت آرام ماندن آن را کنار نتیجه بنویسید.»

**M24** c:42. «رواداری چهار برابر عدم قطعیت ابزار باشد»: exactly four, and chapter 51 taught that «رواداری» is the full width. → «رواداری دست‌کم چهار برابر عدم قطعیت ابزار باشد … در هر متن ببینید کل رواداری را گرفته‌اند یا نصف آن را، و عدم قطعیت را با کدام ضریب پوشش (@sec-ch51-h-measure).»

**M25** a:39 (key idea) and a:33, b:46, k:25, z:89. «پاسخ دقیق»، «دقیق‌تر»، «دقت کمتر»، «نادقیق‌تر»: once small scatter, once small error, once small limit. a:39: «تکرار فقط بخش مستقل خطا را کم می‌کند. اگر کمیت دیگری را بسنجید، میانگین هزار خواندن هم پاسخ پرسش شما نیست.»؛ b:46: «مقاومتی با حد خطای یک‌دهم»؛ k:25: «سیگنال کمتری دارد و فاز آن پراکنده‌تر خوانده می‌شود»؛ z:89 likewise.

## UNCLEAR

**U1** a:12. «میانگین خیلی زود آرام می‌شود، ولی در محل نادرست» → «میانگین خیلی زود ثابت می‌شود، ولی به مقداری غیر از مقاومت سیم‌پیچ می‌رسد».

**U2** a:16–29, z:18. The quantity is «ریشه میانگین مجذور خطا» in the text and caption, «خطای معمول» in the header and table 57.13, and has the letter $u$, which from b on is the uncertainty. One name: «ریشه میانگین مجذور خطا»; symbol $e$ here, $u$ from b on.

**U3** a:33. «اولی مقاومت سیم‌پیچ و راه رسیدن به آن را می‌سنجد» → «اندازه‌گیری دوسیمه مقاومت سیم‌پیچ، سیم‌های رابط و اتصال‌ها را با هم می‌سنجد و اندازه‌گیری چهارسیمه فقط مقاومت سیم‌پیچ را».

**U4** a:49. «را همیشه نمی‌توان … حذف کرد» can mean "never". → «گاهی نمی‌توان خطای یکسان را با سیم‌بندی دیگری حذف کرد و فقط حدی برای آن می‌دانیم.»

**U5** b:20. «ضریب عمودی» is not explained → «ضریب ولتاژ اسیلوسکوپ، یعنی ولت به ازای هر خانه صفحه نمایش، حداکثر ۲ درصد خطا دارد».

**U6** b:42. «این بازه حدود ۹۵ درصد احتمال دارد» → «مقدار درست با احتمال حدود ۹۵ درصد در این بازه است».

**U7** d:37–39. «موج … کجا دیده می‌شود (مگاهرتز)» → «بسامد نمایش‌داده‌شده (مگاهرتز)»؛ «به بسامد نادرستی تا خورده است» → «در بسامد نادرستی دیده می‌شود؛ این همان آلیاسینگ است». Also d:54 and z:75: «تاخوردگی» → «آلیاسینگ» («تاخوردگی تصویر» only in an image).

**U8** e:3. «پراب برمی‌گردد» (returns) → «پراب را برمی‌داریم»؛ «چه کسی تشدید را جابه‌جا کرد؟» → «چه چیزی بسامد تشدید را تغییر داد؟»

**U9** e:48 (key idea). «دو برابرش کنید و به صفر برگردید» is a riddle alone. → «اگر نمی‌توان اثر ابزار را حذف کرد، یک بار با یک پراب و یک بار با دو پراب یکسان بسنجید و نتیجه را تا ظرفیت اضافه‌شده صفر برون‌یابی کنید.» Same in e:29.

**U10** e:29. «حلقه کاوشگر دور» → «دو حلقه کاوشگر که از سیم‌پیچ دورند». «کاوشگر» stays the word of chapters 32 and 33 for the loops; «پراب» for oscilloscope and field.

**U11** g:33. «۰٫۵۲ دسی‌بل در جهت مخالف» → «به همین دلیل توان نوفه ۰٫۵۲ دسی‌بل بیشتر خوانده می‌شود، برخلاف خطای میانگین دسی‌بل که آن را کم می‌کرد». «عدد روی دکمه» → «پهنایی که روی ابزار تنظیم شده است».

**U12** h:3, h:9. «$T_1$ هر دو آنجا حدود ۳۰۰»: «آنجا» is the factory → «در ۳ تسلا». «اولی حدود ۳۳۰ است» → «$T_1$ فانتوم نیکل حدود ۳۳۰ میلی‌ثانیه و $T_1$ فانتوم منگنز حدود ۱۱۰ میلی‌ثانیه است». Column «۳ تسلا (نمونه اولیه)»: say in the caption what the prototype is.

**U13** h:32. «زمان ایستادن» → «مدت آرام گرفتن»؛ «هنوز می‌چرخد … کندترین چرخش آرام پس از ۱۰۹ ثانیه» → «هنوز جریان دارد … سرعت کندترین بخش این جریان پس از ۱۰۹ ثانیه به $1/e$ مقدار آغازین … می‌رسد»؛ «جابه‌جایی آب» → «همرفت» (also z:187).

**U14** i:22–28, z:171. $n$ is the noise of a pixel (57.14) and the number of pixels (57.15); the derivation has $\bar n_t$ and $\sigma/\sqrt n$ in one line. Noise → $\varepsilon$. Also $S$: signal (i, j) and an error of the analyser (f). One sentence, or $D$, $R$, $M_s$ in f.

**U15** j:20, z:191. «مریم در **فضا** می‌شمارد و نیلوفر در **زمان**»: nobody counts. → «مریم انحراف معیار را روی پیکسل‌های یک ناحیه حساب می‌کند و نیلوفر روی مقدارهای یک پیکسل در زمان».

**U16** j:9–14. «اتفاق»، «خوش‌اقبال»، «گمان»، «ممکن نیست» → «علت پیشنهادی»؛ «پراکندگی تصادفی»؛ «انتخاب یک جفت استثنایی»؛ temperature: «دمای آب باید میان تصویرها ۵ درجه سلسیوس کم و زیاد می‌شد» with result «کنار می‌رود».

**U17** k:11–25. «دو سوی قطره … می‌چرخند» → «مغناطش دو سوی قطره با بسامدهای متفاوت حرکت تقدیمی دارد»؛ «قطره کوچک‌تر دیرتر تار می‌شود» → «سیگنال قطره کوچک‌تر در $k$ بزرگ‌تری از میان می‌رود»؛ «دوباره تحریک شوند» → «دوباره برانگیخته شوند».

**U18** m:8. «رانش داشته باشد، با اندازه حداکثر ۱٫۱۴ هرتز بر ثانیه» → «بسامد شاید رانش داشته باشد، با آهنگ حداکثر ۱٫۱۴ هرتز بر ثانیه و علامت نامعلوم».

## WISH

**V1** m:44: «**خودتان** حساب کنید؛ نتیجه ۱٫۰۷ …» gives the result in the same line. Move it to z.
**V2** main:3: «متخصص تصویربرداری» → «کارشناس تصویربرداری» (`outline/story.md`).
**V3** z:77: 12 pF is not «هم‌اندازه» with 16.6 pF → «از مرتبه ظرفیت مدار است».
**V4** z:182–187: name also the sources read only as abstracts (Ogura, Vannesjo, Dietrich 2007 and 2016); now only two are.

## Settled words not followed

- **T1** «صافی» (21, also table 57.13, glossary row `resolution bandwidth`) → **«فیلتر»** (decisions: "فیلتر (not صافی)").
- «تلفات» (11, also figure plane) → «اتلاف کابل» (chapters 5, 31 to 35).
- «ضریب پخش» (h:28) → «ضریب دیفیوژن»؛ «تصویر پخش» (h:34) → «تصویر دیفیوژن»؛ «پخش گرما» (z:187) → «ضریب دیفیوژن گرما».
- «هم‌احتمال» → «با احتمال یکسان» is the wording of chapter 36 («به یک اندازه محتمل‌اند»).
- «درجه» for a temperature → «درجه سلسیوس» (h:28, h:32, j:14), because j:66 has angles.
- «شانس پذیرش» (c:32) → «احتمال پذیرش».

## Terms of volume 8 (binding for chapters 58 to 61)

| English | Write | One meaning | Not |
|---|---|---|---|
| measurand | کمیت مورد اندازه‌گیری | what is wanted, with place and conditions | «پرسش» as a term |
| error | خطا | result minus true value; mostly unknown | for a warning of a device: «پیام خطا»، «هشدار» |
| uncertainty | عدم قطعیت | calculated; without a factor = one standard deviation; otherwise «با $k=2$» | تردید |
| coverage factor | ضریب پوشش | $k$; say once that it is not $k$-space | |
| limit of error | حد خطا | $\pm a$ of an instrument, from the maker (51) | دقت ابزار |
| same error | خطای یکسان | one value in all readings of one quantity, or in all parts (51) | |
| common error | خطای مشترک | one cause in several quantities; added with signs (6) | |
| systematic error | خطای منظم | any pattern; «خطای یکسان» is its simplest kind (27, 51) | سامانمند |
| scatter | پراکندگی | standard deviation of independent readings | نوسان |
| fluctuation | نوسان | change of a quantity from image to image or in time, as a standard deviation | for ripple: «تموج» |
| drift | رانش | slow change in one direction (20, 27) | نوسان |
| noise | نوفه | random part of the signal; within one image | for the fluctuation of gain |
| SNR of one image | نسبت سیگنال به نوفه درون یک تصویر | mean / noise of the same image (6) | «نسبت» alone when both occur |
| signal to fluctuation | نسبت سیگنال به نوسان از تصویر به تصویر | mean of a pixel / its standard deviation in the series | نسبت سیگنال به نوفه زمانی |
| repeatability | تکرارپذیری | as defined in 17: same device, same method, short time; its measure is the scatter | in the everyday sense |
| reproducibility | بازتولیدپذیری | other device, place or team (17) | تجدیدپذیری |
| trueness | درستی | closeness of the MEAN to the true value (17) | |
| precision, accuracy | not used as a term | say «پراکندگی», «حد خطا» or «عدم قطعیت» | «دقت»، «دقیق» for instruments. Exceptions: «دقت ساده / مضاعف», «مرتبه دقت»; title of 59 has «دقت هندسی» → «اعوجاج هندسی» |
| requirement | خواسته | the value in the sheet | for a commanded gradient: «مقدار فرمان» |
| tolerance | رواداری | FULL width (51); half of it: «حد نقشه» | for an uncertainty |
| acceptance limit | حد پذیرش | the number with which the reading is compared | معیار قبول/رد (titles of 58) |
| guard band | حاشیه پذیرش | distance between «خواسته» and «حد پذیرش» | حاشیه alone |
| false acceptance / rejection | پذیرش نادرست / رد نادرست | «رد شدن» never as a verb: «برآورده نمی‌کند» (62) | |
| decision rule | قاعده تصمیم | written before the data | |
| calibration | کالیبراسیون | finding the relation between reading and known value | for correction («اصلاح») and adjustment («تنظیم») |
| traceability | زنجیره ردیابی | chain of calibrations. Chapter 61 needs another word for tracing tests to requirements: «ردیابی خواسته‌ها» | one word for both |
| reference plane | صفحه مرجع | place where Γ is reported | «صفحه» alone |
| known piece | قطعه معلوم | short, open, 50 ohm | جسم معلوم |
| probe | پراب | of the oscilloscope or «پراب میدان», with its name at the first use in a lesson | پروب؛ «کاوشگر» only for the loops of 32, 33 |
| phantom | فانتوم | test object with known properties | «بطری» after the opening |
| reading | خواندن؛ «عدد خوانده‌شده» | of an instrument. «خوانش» in volume 8 only the readout of a sequence | |
| resolution bandwidth | پهنای باند تفکیک | width of the FILTER of the analyser | پهنای صافی |
| screen | صفحه نمایش | | صفحه |

## Glossary changes

- `measurement uncertainty`: «عددی که پراکندگی مقدارهایی را بیان می‌کند که با دانسته‌های ما می‌توان به کمیت مورد اندازه‌گیری نسبت داد؛ بدون ضریب پوشش، برابر یک انحراف معیار.»
- `resolution bandwidth`: «پهنای فیلتری که تحلیلگر طیف توان را در آن می‌خواند.»
- `rise time`: add «در اسیلوسکوپ یا مدار»; chapter 15 has «بالاروی» for the gradient.
- `guard band`: «فاصله خواسته و حد پذیرش.»
- `metrological traceability`: the chain is «زنجیره ردیابی»; add «اندازه‌شناختی», to keep it apart from chapter 61.
- New rows: acceptance limit «حد پذیرش», calibration «کالیبراسیون» (first_chapter 57), false acceptance / rejection, ripple exists («تموج جریان»).

## Print (printed page)

Signs, minus values, dBm and Persian decimals are in the right order on all pages that I enlarged or read.

1. p. 38, answer 57.1: the line is torn apart («$0.02/\sqrt3$  =  0.0115»). Set both roots as a display.
2. p. 36, table 57.13: the last four rows touch; the foot of $\log_{10}$ runs into the row below. Write $10\log_{10}B$ rows with more height or fewer rows.
3. p. 29, figure 57.12: the caption begins with «چپ:»; the rule is «راست:» first. Turn the caption round. «نوار آبی» in a chapter on water → «نوار کم‌رنگ».
4. p. 8, figure 57.2: grey small text is 7.7 pt; tick labels of figure 57.12 are 7.9 pt. The rule is 8 pt.
5. Figure 57.10 (h): «میدان را به هم می‌زند» is on the list of picture words → «میدان اطراف را تغییر می‌دهد». Its caption does not say what is seen → «فانتوم با لوله مرجع. حباب هوا میدان اطراف را تغییر می‌دهد و دما در خود آب خوانده می‌شود.» The scene calls the tube «لوله کوچک»: one name, «لوله مرجع», from h on.
6. Captions that say too little: 57.11 → «میانگین تصویر ۲ به اندازه ۳۰ واحد بیشتر است، ولی این اختلاف در انحراف معیار تفاضل دیده نمی‌شود.» (place the figure after the guess box); 57.6 «هر دو خوب‌اند» → «هر دو اسیلوسکوپ دامنه را تقریباً درست نشان می‌دهند؛ در بسامد بالینی خطای یکی ۳۸ درصد و خطای دیگری ۳ درصد است».
7. Figure 57.4: the bar «روی هم» has the colour of its parts and reads as a fourth source. Another fill.
8. Figure 57.7: «بی پراب» → «بدون پراب (محاسبه)».
9. Table 57.5: 100000, 1000000, 10000000 cannot be told apart at a glance → header «حافظه (میلیون نمونه)», 0.1, 1, 10.
10. Broken blocks: formula 57.10 stands after figure 57.8, away from «عدد خام چنین است:» (pp. 20–21); formula 57.12 likewise (pp. 22–23). Large white areas on pp. 9, 31 and 34.
11. Dense: p. 25 (the list of h, 11 lines without a break), p. 30 (the paragraph «آنچه هنوز نمی‌دانیم», ten numbers), pp. 37–38 (answers).
12. z:117 «$1/2a$» → «$1/(2a)$».

## New recurring faults, for all writers

- «خطا نمی‌دهد» of an instrument reads "makes no error": «هشدار نمی‌دهد».
- «اتصال کوتاه» is only a short circuit; a short lead is «اتصال کوتاه‌تر» with its length or inductance.
- "Both are right" needs two names. If the opening defines the quantity once for both, the answer contradicts it.
- A demand is fulfilled or not for the purpose for which it was written, never for another one.
- «تمرین» with a person and an instrument reads as practice at the bench: «مسئله‌ای روی کاغذ».
- «بار سیم‌پیچ» (loading) is not «بار الکتریکی».
- A prediction written "before looking" shows where its number comes from.
- A test in one lesson (open cable) that a safety box forbids for another device needs one sentence that separates them.
- "100 equal images": the settings are equal, not the images.

## For `picture-words.yml`

«موجک» for ripple → تموج؛ «پیچ تنظیم» → تنظیم؛ «مقصر» → علت؛ «خوش‌اقبال» → استثنایی؛ «یون میدان را حس می‌کند» → واهلش‌افزایی به میدان بستگی دارد؛ «در فضا می‌شمارد» → انحراف معیار روی پیکسل‌ها؛ «پراب تار می‌شود» → سیگنال پراب افت می‌کند؛ «صافی» → فیلتر؛ «تردید مجاز» → عدم قطعیت پذیرفتنی.

## Not checked

- The physics and the numbers, except the few recalculated here: 27.7/0.7, 1.68 %, 10 log 1.1 = 0.4 dB.
- The sources themselves (no web). I only compared the citations with the notes in `references/refs.bib`. The note of `martin2023phantom` names 6.5, 64 and 550 mT; the 3 T column of table 57.8 is not mentioned there: for the expert.
- Printed page 43 (end of the references).
- Chapters 58 to 61 are not written; the term table follows their titles in `outline/chapters.yml`.
