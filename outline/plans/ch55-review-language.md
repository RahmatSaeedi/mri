# Chapter 55, language review

Read: main file, all 12 parts, the words in `diagrams/ch55-*.tex`, the print p08 to p42. Files are named by their letter (`b:38` = `chapters/55/_55-b-order.qmd` line 38; `main` = the chapter file; `z` = closing).
Counts: **WRONG 8, MISLEADING 17, UNCLEAR 22, WISH 6** (53 rows). `check_terms.py 55` and `lint_chapter.py 55` report nothing.

Short answers to the special questions:

1. **Words: mostly one meaning each.** «نوفه», «فانتوم», «هارمونیک», «مقاومت آزمون», «خط ناخواسته» agree with chapters 36, 40, 42, 52. «بار مجازی» and «زنگ زدن» do not occur («نوسان سیم‌پیچ», as in chapter 35). Conflicts: «قله» (three meanings, M5), «سیگنال» (U1), «محل» (M6), «مبدل» against chapter 52 (M7), «گام / قدم» (S1), «خطا / عیب» (U3). Table below.
2. **Simulated: said, but too quietly** (a caption and four table captions; the plain sentence «هیچ دستگاهی روشن نشده است» stands only in the tools section): M1. No person is near the machine as patient, also in the happy end; but one instruction puts a hand into the bore during the pulse (W1), and the last safety sentence describes instead of forbidding (M2).
3. **Answer against question: same quantity, nearly the same words** (S2). **Rivals: not all excluded.** Water, holder, coil ringing and reference leakage are; the radio station and the converter itself are not, and "record starts too late" is not (W2, M3). Table below. The clue that decides the end, the range of 48.9 to 51.1 mT, is not in the text of chapter 26 (W3).
4. **Title:** «قطعه» is one manufactured object in volume 7; the chapter itself says «بخش». «سامانه‌ای که کار می‌کند» promises more than the scope section allows. Better: **«اولین سیگنال: از بخش‌های آزموده تا اولین تصویر فانتوم»**. Headings: table below.
5. **"Switch on":** no naked order from the authors, but five places lack their condition: W1, M2, M4, U4, U5.
6. **Detective words:** «مظنون» and «ردپا» do not occur. «مشکوک» does, 19 times, as a noun for parts, for faults and for causes: decoration, and in headings, a table header and two key ideas (M8).
7. **Print:** last section. Signs and units are in the right order everywhere.

## WRONG

**W1** d:29. Now: «حلقه را می‌چرخانیم و بزرگ‌ترین مقدار را می‌خوانیم». Problem: read as written, a hand turns the loop in the bore while pulses run. The warning box of lesson b forbids exactly this («هیچ‌کس نباید هنگام پالس … دست … را در تونل … ببرد»). The same order returns in the answer of exercise 2 («اول حلقه را بچرخانید»). Corrected: «پالس‌ها را متوقف می‌کنیم، جهت حلقه را عوض می‌کنیم، از دستگاه دور می‌شویم و دوباره پالس می‌فرستیم. این کار را با چند جهت تکرار می‌کنیم و بزرگ‌ترین مقدار را نگه می‌داریم.» Exercise 2: «اول، با پالس قطع‌شده، جهت حلقه را عوض کنید و دوباره بسنجید.»

**W2** i:28. Now: «کابل دماسنج موج منبع را تا درون سیم‌پیچ می‌برد». Problem: stated as proved, but the chapter's own rule («فقط علت ادعاشده را عوض کنید») is not applied to this claim: nobody changes the converter alone. What is shown is that the frequency equals 5 × 425.28 kHz and that the peak leaves with the cable. A cable in the bore can also bring in a radio station, so rival 6 is still open; and z says that the path is assumed. Add one test, after the writer has checked in chapter 52 what the converter feeds: «این دو نشانه هنوز ایستگاه رادیویی را حذف نمی‌کنند: کابل می‌تواند مانند آنتن موج آن را هم بگیرد. پس فقط مبدل کلیدزنی را خاموش می‌کنند: قله می‌رود. روشن می‌کنند: برمی‌گردد. منشأ قله همین مبدل است.» The model must contain this case before it is printed.

**W3** c:33. Now: «برای پسماند مغناطیسی یک سری تولید، ۱٫۳۲ تا ۱٫۳۸ تسلا گرفت». Problem: the printed chapter 26 gives only 1.35 T. The range and the 48.9 to 51.1 mT stand in its program output (`companion/ch26/expected/d_design.txt`, `handover.json`), not in the text. The reader who follows the reference does not find the fact on which 47 kHz and the whole answer rest. Either chapter 26 gets the sentence, or here: «پسماند مغناطیسی مکعب‌ها از یک سری تولید به سری دیگر فرق می‌کند. فرض می‌کنیم میان ۱٫۳۲ و ۱٫۳۸ تسلا باشد. میدان مرکز با پسماند متناسب است (@sec-ch26)، پس میان ۴۸٫۹ و ۵۱٫۱ میلی‌تسلا خواهد بود.» The same in the data table of z (source: «فرض، با برنامه @sec-ch26»).

**W4** b:32. Now: «در برگه صحنه اولی نبود». Problem: the sheet of the scene prints the inhomogeneity only. The temperature, the size of the sphere and the direction of the field are missing too, so "the first was missing" is false. Corrected: «در برگه صحنه فقط ناهمگنی نوشته شده بود؛ چهار عدد دیگر نبود. درس بعد نشان می‌دهد نبودن اولی، میدان میانگین، چه نتیجه‌ای دارد.»

**W5** e:60. Now: «قله‌ای که با تغییر فاز یا ولتاژ پالس هیچ تغییری نکند سیگنال آب نیست». Problem: key idea; it does not cover the peak of the scene, whose phase does change from record to record (332, 355, 221 degrees). What excludes water is that the change does not follow the pattern. Corrected: «اگر فاز قله الگوی فاز پالس را دنبال نکند، یا قله با ولتاژ صفر پالس هم بماند، قله سیگنال آب نیست.» The caption of @fig-ch55-sources has the same fault: «خانه رنگی یعنی قله از این تغییر پیروی می‌کند: با آن جابه‌جا یا کوچک می‌شود یا، در ردیف اول، فازش به همان اندازه می‌چرخد.»

**W6** z:154. Now: «یک درجه گرم شدن هوا در نیم ساعت». Problem: this is a slow rise; 0.33 degree and 0.85 kHz follow only if the air rose by one degree at once, half an hour ago ($1-e^{-1800/4470}=0.33$). The scene (main, «هوای آزمایشگاه نیم ساعت است ۱ درجه گرم‌تر شده») leaves both readings open. Corrected in main: «نیم ساعت پیش دمای هوای آزمایشگاه ۱ درجه سلسیوس بالا رفت و از آن زمان ثابت مانده است»; in z: «بالا رفتن ناگهانی دمای هوا به اندازه ۱ درجه سلسیوس، نیم ساعت پیش از اولین ثبت؛ دمای آغازین آهنربا ۲۰ درجه سلسیوس».

**W7** j:28. Now: «کیلوهرتز بسامد لارمور دیده می‌شود». Problem: says "+7 kilohertz of Larmor frequency". Corrected: «در طیف نوفه آن دو قله دیده می‌شود، یکی ۲۴ کیلوهرتز پایین‌تر و دیگری ۷ کیلوهرتز بالاتر از بسامد لارمور؛ نویسندگان منشأ هر دو را تقویت‌کننده گرادیان می‌دانند.»

**W8** b:24. Now: «هر ردیف فقط به ردیف‌های بالای خود تکیه می‌کند». Problem: the row «گیرنده: ارتفاع نوفه» stands above the row «سیم‌پیچ», but lesson d says that the expected height comes from the noise of the coil and proves that the receiver is connected to it. Corrected, row «گیرنده»: «ارتفاع نوفه با مقاومت $50\ \Omega$ در ورودی»; row «سیم‌پیچ، بدون آب»: «ارتفاع نوفه با سیم‌پیچ؛ ولتاژ حلقه آزمون هنگام پالس». The box of @fig-ch55-order likewise.

## MISLEADING

**M1** main:3. Now: «شب اول است. همه بخش‌های دستگاه رومیزی». Problem: nothing on the first page outside a caption says that the night is calculated; chapters 40 and 42 say it in the running text or name a simulated console. Add before the question: «این شب داستانی آموزشی است: هیچ دستگاهی روشن نشده و همه ثبت‌ها، عددهای خوانده‌شده و تصویر پایان فصل را برنامه فصل ساخته است.» In lesson i, before the first picture: «سپس، در شبیه‌سازی، …».

**M2** i:79. Now: «آن شب کسی دستش را در تونل نمی‌گذارد». Problem: describes one night; the reader may conclude that other nights are different. It also names the hand only. Corrected: «تصویر خوب چیزی را درباره ایمنی انسان ثابت نمی‌کند. هیچ انسانی، حتی فقط با دست، نباید در این دستگاه قرار گیرد. فانتوم بعدی یک پرتقال است.»

**M3** i:46. Now: «از میان مشکوک‌ها فقط بسامد می‌ماند». Problem: lesson d says that the noise tells nothing about the instant at which the record starts, and lesson f allows several faults together. A record that starts far too late also gives silence and is not excluded. Corrected: «زمان شروع ثبت را آزمون خروجی به ورودی کنسول پیش‌تر درست نشان داده بود (@sec-ch40). اگر فقط یک عیب وجود داشته باشد، تنها توضیح باقی‌مانده بسامد نادرست است.»

**M4** h:17. Now: «ولتاژ پالس را زیاد می‌کنیم و هر بار اندازه سیگنال را می‌خوانیم». Problem: increase without an end; the second maximum needs nine times the power. Corrected: «از ولتاژ کم شروع می‌کنیم، آن را پله‌پله زیاد می‌کنیم و هر بار اندازه سیگنال را می‌خوانیم. حد بالای ولتاژ را از پیش در کنسول تنظیم کرده‌ایم و پس از گذشتن از اولین بیشینه ادامه نمی‌دهیم.» (The word «پله‌پله» collides with the step of the converter; «اندک‌اندک» is also possible.) The figure up to 270 degrees is a calculation; say so in the sentence before it.

**M5** h:28. Now: «ولتاژ قله را بر ۳ تقسیم کنید و دوباره ثبت کنید». Problem: in lesson a «قله ۱۱۳ میلی‌ولت» is the peak of a voltage in time, elsewhere «قله» is a line of the spectrum, here the maximum of a curve. «ولتاژ قله» therefore reads as "peak voltage". Use «بیشینه» for the curve in the whole of lesson h, its figure, its key idea, the summary table and the answers: «ولتاژی را که در آن سیگنال بیشینه شد بر ۳ تقسیم کنید …»; labels «بیشینه اول»، «بیشینه دوم، نزدیک ۲۷۰ درجه»; heading «زاویه چرخش: بیشینه اول و بیشینه دوم».

**M6** g:30. Now: «تعداد محل» (table header; also «سیم‌پیچ در هر محل», «در چهار محل می‌گردند», example 1, exercise 3, summary). Problem: «محل» is a place in the bore («محل فانتوم», «محل آب») and a place of a fault; «سیم‌پیچ را در هر محل دوباره تنظیم کرده‌اند» reads as if the coil were moved. Lessons i and j already have the right word. Corrected: «مرکز ثبت» or «بسامد مرکزی»: «تعداد بسامد مرکزی»، «ثبت در هر بسامد مرکزی»، «در چهار بسامد مرکزی جست‌وجو می‌کنند». Lesson f keeps «محل عیب».

**M7** e:15. Now: «کلیدهای منبع با آهنگ ثابتی کار می‌کنند». Problem: chapter 52 taught this object as «مبدل کلیدزنی» and calls it «مبدل»; here it is «منبع تغذیه» and «منبع», while «مبدل» is the analog-to-digital converter. Nothing connects the two, and «منبع» is also a noise source (z, exercise 7) and a signal source (j). Corrected: «**خط ناخواسته مبدل کلیدزنی.** منبع تغذیه ما یک مبدل کلیدزنی است: جریان را با آهنگی ثابت قطع و وصل می‌کند و هارمونیک‌های آن آهنگ ممکن است نزدیک بسامد ما باشند (@sec-ch52). در این فصل آن را «منبع تغذیه» می‌نامیم؛ «مبدل» به تنهایی همیشه مبدل آنالوگ به دیجیتال است.» Label «منبع: $-2.5$» in the answer figure → «منبع تغذیه: $-2.5$».

**M8** f:10. Now: «بزرگی کمبود، مشکوک‌ها را حذف می‌کند» (and 18 more places). Problem: «مشکوک» is an adjective ("suspicious"); as a noun it is a joke word, and chapter 38 uses «مظنون» for the same. The table with the header «مشکوک» mixes a fault («بسامد نادرست»), a part («پیش‌تقویت‌کننده») and an event («پالسی نمی‌رسد»). Once, as a comparison, is fine. Then «عیب ممکن» for a fault, «منشأ ممکن» for a peak. Heading: «مقدار سیگنال باقی‌مانده کدام عیب‌ها را حذف می‌کند؟»; table header «عیب ممکن», rows «بسامد مرجع نادرست»، «کابل گیرنده قطع»، «پالس به فانتوم نمی‌رسد»، «پیش‌تقویت‌کننده خراب»; key idea of b: «… عیب را نخست در بخش تازه و رابط آن جست‌وجو کنید.»

**M9** e:60. Now: «بیرون بردن فانتوم به تنهایی این‌ها را جدا می‌کند». Problem: key idea; «به تنهایی» can mean "this test alone is enough", which the lesson denies, and it was a removal of the phantom that misled Nilufar. Corrected: «برای جدا کردن این‌ها فقط فانتوم را بیرون ببرید و همه کابل‌ها و نگه‌دارنده را در جای خود نگه دارید.»

**M10** e:50. Now: «هیچ آزمونی از شش آزمون دیگر به اندازه «فقط فانتوم» آب را تنها نمی‌گذارد». Problem: "leaves the water alone"; garden path in bold. Corrected: «**فقط در ردیف «فقط فانتوم» یک خانه رنگی هست، خانه آب**، به شرط آنکه واقعاً فقط فانتوم بیرون برود.»

**M11** main:3. Now: «ناهمگنی ۶۶۰ میلیونیم، حد پذیرش ۱۶۰۰» (also c, twice, one a heading). Problem: three departures. `decisions.md`: deviations are «قسمت در میلیون» in prose, «میلیونیم» only a plain fraction. Chapters 20, 26 and 27 give a peak-to-peak value; the word is missing in the whole chapter. The 660 of chapter 27 is a simulated median. Corrected: «انحراف قله‌به‌قله ۶۶۰ قسمت در میلیون، حد پذیرش ۱۶۰۰». Heading in c: «انحراف قله‌به‌قله درباره چه چیزی است؟». First use of «ناهمگنی»: «ناهمگنی، یعنی انحراف قله‌به‌قله میدان در کره».

**M12** f:61. Now: «نخست بپرسید سیگنال چند برابر کم است» (key idea; also «کمبود چند برابر است؟» in the summary, «کمبود سیگنال بیش از ۳۸۰ برابر است» in i). Problem: "N times less" is not a defined operation (standard, section 4). Corrected: «نخست بپرسید چه کسری از سیگنال مورد انتظار مانده است: عیبی که سیگنال را نصف می‌کند، ناپدید شدن آن را توضیح نمی‌دهد.» In i: «سیگنال کمتر از یک‌سیصدوهشتادم مقدار مورد انتظار است.» Summary: «کمتر از یک‌سیصدوهشتادم».

**M13** f:18. Now: «با ۱٫۴ درصد خطای میدان، ارتفاع خط ۰٫۰۲ است» (and the row «میدان ۱٫۴ درصد کمتر» of the figure). Problem: this is the answer of the chapter, printed three lessons early and with exactly its number. Corrected: use another value of the range, for example «میدان ۲ درصد کمتر», calculated by the program, or the edge of the assumed range. The text after it follows.

**M14** i:83. Now: «چون میدان میانگین واقعی آهنربا ۱٫۴ درصد با مقدار اسمی اختلاف داشت». Problem: key idea without the direction, so "lower" does not follow. Corrected: «چون میدان میانگین آهنربا ۱٫۴ درصد کمتر از مقدار اسمی بود و این عدد از برگه آهنربا به کنسول نرسیده بود».

**M15** z:68. Now: «تقریباً هیچ. این بسامد نزدیک دومین صفر پالس است و از ۱۹۰۰ کمتر از ۱۰ می‌ماند». Problem: the chapter defines "seen" as five times the noise, and its table says that a record with the 90 degree pulse sees 250 mL within 13 kHz on both sides. "Almost nothing" and "seen" are both claimed. Corrected, after the writer has read the value: «سیگنالی بسیار ضعیف: این بسامد نزدیک دومین صفر پالس است و از ۱۹۰۰ کمتر از ۱۰ می‌ماند، یعنی فقط اندکی بالاتر از مرز دیدن. با فانتوم کوچک‌تر دیده نمی‌شد.»

**M16** h:53. Now: «زهره برای همین لوله‌ای خالی و دربسته را نزدیک یک انتهای فانتوم نصب کرده است». Problem: the phantom of the scene is «بطری ۲۵۰ میلی‌لیتری آب» with a thermometer; the tube appears eight lessons later. Corrected in main: «بطری ۲۵۰ میلی‌لیتری آب که لوله‌ای خالی و دربسته نزدیک یک انتهای آن است».

**M17** a:50. Now: «یا بخش بزرگی از سیگنال در راه از دست رفته است». Problem: key idea; the third case, the one of the chapter, is that the water was hardly excited. Corrected: «یا از آب نیست، یا آب درست برانگیخته نشده، یا بخش بزرگی از سیگنال در راه گیرنده از دست رفته است».

## UNCLEAR

**U1** c:16. Now: «نبودن سیگنال یعنی توقف»; also the heading «نوفه اولین سیگنال است» in d. In this chapter «سیگنال» is what the water gives. Volume 9 has the word for the first. → «قطع جریان اجازه یعنی توقف»; heading → «ارتفاع نوفه گیرنده چه چیزی را نشان می‌دهد؟»

**U2** d:47. Now: «نوفه با ارتفاع درست نشان می‌دهد گیرنده زنده و به سیم‌پیچ وصل است». «زنده» five times, also in tables and this key idea; in the table of chapter 64 it is forbidden (live = «برق‌دار»). → «گیرنده کار می‌کند و به سیم‌پیچ وصل است». Table: «کار کردن گیرنده، بهره»; h: «هر دو نیمه زنجیره کار می‌کنند».

**U3** b:26. Now: «خطای همه بخش‌های دیگر خطرناک‌تر می‌شود»; «خطای هر بخش ممکن است از منبع باشد»; f «آزمایش‌ها» beside «آزمون‌ها». Volume 9: a failed part is «خرابی», a defect «عیب», a wrong value «خطا». → «خرابی همه بخش‌های دیگر خطرناک‌تر می‌شود»; «عیبی که در هر بخش دیده می‌شود ممکن است از منبع باشد»; «۳۰ درصد آزمون‌ها».

**U4** c:16. Now: «کشیدن هر کابل». As a test of the stop chain, without its condition. → «جدا کردن هر کابل، با تقویت‌کننده‌های خاموش». Also d, self-test 3 («کابل سیم‌پیچ را که می‌کشید») → «با فرستنده خاموش، کابل سیم‌پیچ را جدا می‌کنید و نوفه عوض نمی‌شود.» Otherwise it breaks the rule "no transmitter without coil".

**U5** f:53. Now: «نخست باید حلقه را در حالت بی‌خطر و با توان کم باز کرد». «بی‌خطر» is a promise, about a gradient amplifier. → «نخست باید حلقه بازخورد را، فقط به دست فرد آموزش‌دیده و با توان محدود، باز کرد». Also b, first sentence: «ساده‌ترین برنامه این است: همه چیز را وصل کنید، روشن کنید» → «ساده‌ترین برنامه، که نباید اجرا شود، این است که همه چیز را وصل و با هم روشن کنیم.»

**U6** main:5. Now: «همه خوشحال می‌شوند، و دلیل هم دارند», and below the figure «مریم راضی نیست». Everybody includes Maryam. → «بقیه خوشحال می‌شوند، و دلیل هم دارند».

**U7** main:12. Now: «قله ۲۵ برابر نوفه است». It is never said what «نوفه» is as a number (standard deviation, in which domain); the words «انحراف معیار» do not occur in the chapter. → in a: «در این فصل «ارتفاع نوفه» انحراف معیار آن است: در مبدل بر حسب پله و در طیف در نقطه‌هایی که قله‌ای ندارند.» (The writer checks: one component or magnitude.)

**U8** i:71. Now: «پالس ۹۰ درجه و سیم‌پیچ فقط ۱ درصد سیگنال را می‌گذاشتند و فیلتر گیرنده از این مقدار یک‌هزارم». Second half has no verb; «می‌گذاشتند» = "put". → «در اختلاف ۳۰٫۶ کیلوهرتز، پس از اثر پالس ۹۰ درجه و سیم‌پیچ فقط ۱ درصد سیگنال می‌ماند و فیلتر گیرنده این مقدار را هم در یک‌هزارم ضرب می‌کند.»

**U9** i:67. Now: «آهنربا ۰٫۳۳ درجه گرم‌تر از ۲۰ درجه بود». The starting temperature was never given. Add to the scene (W6) and write: «آهنربا که در آغاز ۲۰ درجه سلسیوس بود، ۰٫۳۳ درجه گرم‌تر شده بود».

**U10** h:37. Now: «یا نشتی و واپاشی ناقص از پالس دوم». A decay is not incomplete; the pulse is. → «یا سیگنالی است که خود پالس دوم، چون همه جا دقیقاً ۱۸۰ درجه نیست، ساخته است؟»

**U11** h:43. Now: «پس اختلاف، اکو بودن را نشان می‌دهد و مقدار ثابت، تأخیر را». No second verb; «ثابت» reads "proved". → «پس جابه‌جایی ۲ میلی‌ثانیه‌ای نشان می‌دهد که این قله اکو است، و ۰٫۱۵ میلی‌ثانیه‌ای که در هر دو ثبت یکسان است تأخیر گیرنده را نشان می‌دهد.»

**U12** h:72. Now: «همه مرحله‌های میانی را رد کرده‌اید»; f «اگر هنوز رد می‌شود». «رد کردن / رد شدن» = skip, reject, pass (chapter 62). → «هیچ یک از مرحله‌های میانی را انجام نداده‌اید»; «اگر نتیجه هنوز خوب نیست».

**U13** f:61. Now: «سپس، با یک عیب پایدار». Trap «پایدار». → «سپس، اگر فقط یک عیب هست و همیشه ظاهر می‌شود …».

**U14** f:30. Now: «مقدار آگاهی آن چنین است». «آگاهی» is awareness. → «میانگین اطلاعاتی که آزمون می‌دهد چنین است». «با شش منشأ هم‌احتمال» → «اگر احتمال هر شش منشأ برابر باشد».

**U15** f:20. Now: «هر پرسش، نصف مشکوک‌ها» (heading). No verb, riddle. → «عیب‌یابی با نصف کردن».

**U16** f:7. Now: «چند برابر می‌شود؟ آیا ممکن است دیده نشود؟». "How many times": the noise or the old value? → «ارتفاع خط آب که باید ۱۹۰۰ برابر نوفه باشد، حالا چند برابر نوفه است؟»

**U17** g:47. Now: «پهنای جست‌وجو از نادانسته‌های آهنربا می‌آید» (key idea). «از … می‌آید» hides the relation; the magnet has no unknowns, we have. → «پهنای جست‌وجو برابر است با بیشترین اختلاف ممکن میدان با مقدار اسمی، بر حسب بسامد. فاصله دو ثبت پیاپی را پالس، فیلتر و سیم‌پیچ تعیین می‌کنند.» «بالاتر از مرز دیدن می‌ایستاد» → «از مرز دیدن بزرگ‌تر می‌شد».

**U18** g:18. Now: «در بسامدهای دور از خود اثر کمی دارد». "Far from itself". → «بر اسپین‌هایی که بسامدشان از بسامد پالس دور است اثر کمی دارد».

**U19** c:47. Now: «ممکن است هیچ‌گاه یکدیگر را نبینند»; heading «کنسول تا کجا می‌شنود؟»; table «گوش دادن در بسامد نادرست»; «حلقه آزمون میدان پالس را می‌بیند». Parts that hear and see, in headings and tables. → «ممکن است سیگنال هیچ‌گاه دیده نشود»; «گستره بسامدی که در یک ثبت دیده می‌شود»; «ثبت در بسامد نادرست»; «ولتاژ حلقه آزمون هنگام پالس».

**U20** main:7. Now: «هوای آزمایشگاه نیم ساعت است ۱ درجه گرم‌تر شده»; also e, figure of the sources, c self-test 3, g, example 1. «درجه» of temperature beside 90 and 270 degrees of phase and flip. → «درجه سلسیوس» at each first use in a lesson and in the figure («آهنربا ۱ درجه سلسیوس گرم شود»).

**U21** n:16. Now: «از حدس ما درباره آهنربا محافظت می‌کند». Protects our guess? → «و اگر میدان آهنربا کمی بیرون از گستره فرض‌شده باشد، باز هم آب پیدا می‌شود.» Same example: «تا ۱٫۵ درصد … نامعلوم است» (listed trap) → «عدم قطعیت میدان میانگین آن ۱٫۵ درصد و عدم قطعیت دمای آن ۳ درجه سلسیوس است».

**U22** e:33. Now: «با ریشه تعداد ثبت‌ها کم می‌شود». Listed fault. → «در میانگین $N$ ثبت، اندازه آن مانند نوفه با $1/\sqrt N$ متناسب است».

## WISH

**S1** g:14. Now: «##### اندازه قدم», table «گام», key idea «قدم», summary «گام», and «گام شما», «حساب این گام». One word for the spacing: «فاصله دو بسامد مرکزی» at the first use, then «گام بسامد».

**S2** z:3. Now: «کدام یک آزمون آن را نشان می‌دهد». Drops the condition of the opening question. → «کدام یک آزمون، که می‌شد پیش از روشن کردن انتخابش کرد، پاسخ را نشان می‌دهد»; and in the answer: «مریم می‌توانست این آزمون را پیش از شب اول در برنامه بنویسد.»

**S3** g:20. Now: «فیلتر رقمی تا ۱۴ کیلوهرتز». The book has «دیجیتال». → «فیلتر دیجیتال».

**S4** i:77. Now: «سپس اسپین‌اکوی» (also z, data table). Glossary and chapter 19: «اکوی اسپینی». → «سپس توالی اکوی اسپینی @sec-ch19 را اجرا می‌کنند».

**S5** Noise figure, label «بهره فرستنده روشن مانده», and c:12. Now: «خاموش در خوانش». Volume 5: gain is «وصل» or «قطع». → «بهره فرستنده قطع نشده»; «قطع در خوانش».

**S6** j:26. Now: «نیویورک». The citation stands between the name and its full stop; in print «نیویورک (CAI2R 2023).» Put it at the end of the paragraph, as in the two others.

## Rivals and the clue that excludes them (question 3)

| Rival | Excluded by | Had the reader the clue? |
|---|---|---|
| water makes the peak | phase table | yes |
| protons of the holder, ringing of the coil | the same table (they follow the pulse) | yes, but the answer does not say it: add «همین آزمون پروتون‌های نگه‌دارنده و نوسان سیم‌پیچ را هم حذف می‌کند.» |
| leaked reference | reference moved by 500 Hz | yes |
| radio station | nothing | **no** (W2) |
| the converter as cause | coincidence of one number | **not tested** (W2) |
| warming of the magnet | 0.85 against 2.47 kHz | yes, if W6 is corrected |
| no pulse at the phantom | loop, 40 mV | yes |
| cable, preamplifier | noise, 0.60 step | yes |
| small faults | fraction of the signal | yes |
| record starts too late; two faults | nothing | **no** (M3) |
| wrong frequency | sheet without mean field, then found | yes, if W3 is corrected |

## Headings

| Place | Now | Write |
|---|---|---|
| title | اولین سیگنال: از قطعه‌های سالم تا سامانه‌ای که کار می‌کند | اولین سیگنال: از بخش‌های آزموده تا اولین تصویر فانتوم |
| a | سیگنال باید چقدر بزرگ باشد؟ | سیگنال فانتوم باید چند برابر نوفه باشد؟ |
| b | چه چیزی را اول وصل کنیم؟ | راه‌اندازی مرحله‌ای: ترتیب وصل کردن بخش‌ها |
| c | دو قطعه سالم چگونه با هم ناسازگار می‌شوند؟ | رابط‌ها: چرا دو بخش سالم با هم کار نمی‌کنند؟ |
| d | بدون آب چه می‌شود فهمید؟ | آزمون فرستنده و گیرنده بدون فانتوم |
| e | این قله را چه چیزی ساخته است؟ | منشأ یک قله: آب، سیم‌پیچ یا موج ناخواسته؟ |
| e, inner | هر آزمون چه کسانی را جدا می‌کند؟ | هر آزمون کدام منشأها را جدا می‌کند؟ |
| f | کدام آزمون را اول انجام دهیم؟ | عیب‌یابی: کدام آزمون اول؟ |
| g | کجا و چگونه دنبال بسامد آب بگردیم؟ | جست‌وجوی بسامد آب |
| h | از قله تا تصویر چه چیزی ثابت می‌شود؟ | good |
| h, inner | یک خط پیش از یک تصویر | نیم‌رخ یک‌بعدی پیش از تصویر |
| i | آب کجا بود؟ | منشأ قله شب اول و بسامد آب |
| j | … و چند شب اول منتشرشده | … و گزارش‌های منتشرشده از راه‌اندازی اسکنرها |
| summary table | قله از کیست؟ | منشأ قله چیست؟ |
| map caption | هنگام سکوت | وقتی سیگنال دیده نمی‌شود |

If the title changes: `outline/chapters.yml` still has the older one («یکپارچه‌سازی سامانه: …»), and chapters 56, 58, 59, 67, 76 and appendix E name chapter 55 by «اولین سیگنال», which stays right.

## Words of this chapter

| Concept | Write | One meaning | Not / to change |
|---|---|---|---|
| signal | سیگنال | what the excited protons give | U1 |
| line in a spectrum | قله؛ of the water «خط آب» | | maximum of the voltage curve: «بیشینه»; peak voltage: «دامنه» or «قله ولتاژ» with its noun |
| noise, interference, unwanted line | نوفه، مزاحم، خط ناخواسته | random / from outside / narrow line of our own circuits | good, as in 36, 52, 54 |
| ADC / switching converter | مبدل / منبع تغذیه (مبدل کلیدزنی) | | M7 |
| dummy load | مقاومت آزمون | as in 40, 42 and the glossary | **chapter 62 has «بار آزمون» (4)**: change there |
| pickup loop | حلقه آزمون | | c table and 42 «حلقه کوچک»: say once that it is the same |
| leakage of the transmitter / of the reference | نشت فرستنده به گیرنده / موج مرجع نشت‌کرده | | never «نشت» alone |
| ringing | نوسان سیم‌پیچ | as in 35 | زنگ زدن |
| defect, failure, error | عیب، خرابی، خطا | volume 9 table | U3 |
| possible cause | عیب ممکن، منشأ ممکن | | مشکوک؛ in 38 «مظنون» (3) |
| part of the machine | بخش | subsystem | قطعه (title, heading c, b) |
| centre of a record | بسامد مرکزی | | محل |
| magnet's sheet | برگه آهنربا | say once: «برگه نتیجه آزمون پذیرش» | neither «برگه داده» nor «برگه مشخصات» |

## Glossary changes

- `phase cycling`: «و موج مستقل از پالس نه» has no verb → «… همان الگو را دنبال می‌کند، ولی موجی که پالس نساخته است آن را دنبال نمی‌کند.»
- `bring-up`: → «وصل و آزمودن بخش‌ها یکی پس از دیگری، به ترتیبی که هر مرحله فقط بر بخش‌های آزموده تکیه کند.»
- `pickup loop`: «بدون هیچ جسمی» → «بدون فانتوم»; add «جهت آن باید تنظیم شود».
- `half-split method`: good.

## Print faults

Printed page numbers (image number minus 1).

- p. 29: the table of phases runs from record 1 on the right to 8 on the left, the figure on p. 18 from left to right. Turn the table (records in rows) or remove the repetition.
- p. 8, 10, 25, 28: a lesson starts with two or three lines at the foot of the page; p. 17: item 1 of the six sources is alone at the foot; p. 39: the command block is separated from its sentence; p. 40: «وارسی با راهی دیگر.» stands alone at the foot.
- p. 16, 20, 24 and 29: about 15 to 20 per cent empty before a figure, box or table.
- p. 12 and 13: the self-test box of lesson b is split, question 3 alone on the next page.
- p. 36 and 37: the answers are the densest pages: up to three answers in one paragraph with formulas inside. One line per answer.
- p. 12: the safety box is one paragraph of many rules. Make it a list; it is the most important box of the chapter.
- p. 13, table 55.2: «نشت $4.9$، حد $79\ \mathrm{mW}$»: the first number has no unit → «نشت $4.9\ \mathrm{mW}$؛ حد $79\ \mathrm{mW}$».
- p. 39, data table: three quantities in one cell («287 µs، 4.9 mW، 20 µs»): one row each.
- p. 35, summary table: Latin digits in Persian phrases («3 از 6 منشأ، بعد 1 از 3») → Persian digits.
- Figure 55.1 shows a peak of about 24, the text says 25, table 55.9 says 23 for another record: one half sentence («از ثبتی به ثبت دیگر اندکی فرق می‌کند»).
- Captions with «راست / چپ» and «بالا / پایین» (55.3, 55.13) agree with the print. No reversed sign or unit was found.

## New recurring faults, for all writers

1. "Turn it until the reading is largest" is an order to put a hand where the pulse is: say that the pulse is off while something is moved.
2. A chapter that teaches "change only the claimed cause" must do so for its own culprit too.
3. A value that a program of another chapter prints is not "in that chapter": look for it in the text before citing it.
4. A key idea on a test is applied to the numbers of the scene (here "no change at all" against a phase that changes at random).
5. «محل» for a frequency reads as a place in the machine.
6. "One degree warmer for half an hour" is a step or a ramp: say which.
7. A table of faults must not contain the answer of the chapter with its exact number.
8. «به تنهایی» after an act: "only this object" or "this act is enough"?

**For `picture-words.yml`** (run on the whole book first): «مشکوک‌ها» → «عیب‌های ممکن؛ منشأهای ممکن»; «گیرنده زنده|زنده بودن گیرنده|نیمه زنده» → «گیرنده کار می‌کند»; «سکوت کامل|هنگام سکوت» → «ناپدید شدن سیگنال»; «کنسول … می‌شنود» → «در یک ثبت دیده می‌شود»; «قله از کیست» → «منشأ قله»; «بار آزمون» → «مقاومت آزمون».

## Not checked

- No source was opened; the three reports of lesson j were read only as Persian sentences. The claim that a line in the first image "shows that the data are real" should be checked by the expert.
- Numbers were not recalculated, except the warming (W6), the 1.4 kHz, the times of the four faults (6.2 and 11 minutes) and the 60 thousand records; these are right. The value at 6.6 kHz (M15) was read from the figure.
- Chapters 38, 40, 41, 42, 44, 52, 54 and 62 were searched for words and read in part, not in full. The web edition was not looked at.
- W2, W8, M13 and M15 need the program before the new sentence is printed.
