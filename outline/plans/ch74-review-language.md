# Chapter 74, language review

Counts: WRONG 11, MISLEADING 27, UNCLEAR 14, WISH 4 (56 rows).
Read: every sentence of the source, the words of the 9 `.tex` files, the glossary rows of chapter 74, `companion/ch74/expected/`; print pages p08 to p41.
Place = letter of the file in `chapters/74/` and line (`g:43` = `_74-g-chance.qmd`, line 43); `main` = `74-clinical-protocols-interpretation.qmd`; `z` = closing.
"Expert" = the corrected text contains a fact that the expert must confirm.

## The nine questions in short

1. **Words.** «ضایعه» and «لکه» need a division (table below). «نشانه» has four meanings (M12), «سهم» three (U3), «جدا» is sound. «پاسخ مثبت» is «نتیجه مثبت» in chapter 6 and in the glossary (M11).
2. **The question.** Same quantity in opening, answer and summary; the rule in lesson a does not say what the answer counts (W4). The map is clean. **Lesson e gives the answer away twice** (W5): figure `budget`, third bar, and table `order` with question 3.
3. **Sentences to take home.** W1, W2, W6, W7, M1, M2, M3, M5, M6. Good as they stand: main:31 (warning box), z:15, z:157, m:16, j:33.
4. **Assumed and simulated.** The opening says it; captions of `signs`, `answer`, `order`, `small`, `reveal` do not (M8).
5. **Verbs.** W7, M4, M7, M9, M10. Good: g:38 («رد نمی‌کند»), j:18 («نشان نداد … چون آن را نمی‌سنجید»), c:41 («تاریخ دقیق … نمی‌دهد»).
6. **Persons.** Nine places with «کاوه», text below (W8). Two of the four allowed people have a wrong profession (W3).
7. **Key ideas.** a, d, e, f and h need a change (M13 to M16); b, c, g, i, j keep their condition (g only «نتیجه» for «پاسخ»).
8. **Title and headings.** See below.
9. **Symbols and tables.** No reversed symbol found. Print faults below.

## WRONG

**W1** b:41 (title of the warning box). Now: «روشن یعنی بیمار نیست». Problem: the first reading is "bright means: not ill", that is, a bright spot is harmless. The box wants the opposite of a promise. Corrected: «روشن بودن یک ناحیه به تنهایی نه نشانه بیماری است و نه نشانه سلامت».
And b:42 «هم‌رنگ زمینه» → «هم‌روشنایی با زمینه»; «ایسکمی تازه در ستون وزن $T_2^*$ دیده نمی‌شود» → «در مدل ما ایسکمی تازه در ستون وزن $T_2^*$ دیده نمی‌شود».

**W2** d:35. Now: «اگر آهن را خودمان تزریق کنیم». Problem: "if we inject the iron ourselves". Corrected heading: «ذره‌های اکسید آهن به جای عامل کنتراست معمول». In d:37: «به کار بردن آن در MRI خارج از برچسب دارو است.» → «کاربرد آن در MRI در برچسب تأییدشده دارو نیست.» «عارضه شدید، خطرناک یا کشنده گزارش نشد» → «عارضه‌ای که شدید، تهدیدکننده زندگی یا کشنده باشد گزارش نشد» (expert: the grades of the source). The last three sentences are good; keep them.

**W3** main:13, g:3. `story.md`: هادی is «مهندس الکترونیک», زهره is «مهندس مکانیک». Corrected: «هادی، مهندس الکترونیک، می‌گوید:»; «زهره، مهندس مکانیک گروه، گزارشی خوانده است:».

**W4** a:34. Now: «اگر هر دو رقیب همچنان در دست‌کم یکی از تصویرهای باقی‌مانده جدا باشند». Problems: «هر دو رقیب» is "both rivals", not "any two rivals"; and the rule speaks of rivals only, while the answer (table `answer`) loses «$H$ با $F$» and «$H$ با $B$», pairs with healthy tissue. By the printed rule these losses do not count. Corrected:
«> چهار علت رقیب و بافت سالم را دو به دو با هم می‌سنجیم. اگر با حذف یک سری دست‌کم یک جفت در هیچ یک از تصویرهای باقی‌مانده جدا نباشد، آن سری لازم است. اگر پس از حذف آن هر جفت هنوز در دست‌کم یکی از تصویرهای باقی‌مانده جدا باشد، آن سری برای **این پرسش** لازم نیست.»
And i:3: «یعنی دو رقیب می‌توانند یکسان دیده شوند» → «یعنی آن جفت ممکن است طبق معیار ما از هم جدا نشود».

**W5** The answer stands in lesson e, four lessons before «سری‌ای که حذف شد».
(1) `diagrams/ch74-budget.tex`, third bar: «بی سری $T_2$: ۳۱۶ ثانیه». Remove the bar here and print it in lesson i. Caption e:29 → «زمان چهار سری. بالا: ۳۷۲ ثانیه، بیشتر از مرز ۳۳۰ ثانیه. پایین: همه سری‌ها ۱۱ درصد کوتاه‌تر شده‌اند و در مرز جا می‌گیرند. زمان از راست به چپ پیش می‌رود.» e:31 «ردیف وسط، پیشنهاد هادی است و کار می‌کند.» → «ردیف پایین پیشنهاد هادی است و جا می‌گیرد.»; «۵۶ ثانیه آن را می‌توان» → «زمان آن را می‌توان».
(2) Table `order` e:47 shows that the T2 series adds nothing, question 3 e:64 asks for it, and e:67 underlines it. Print only the columns «سری اول» and «سری دوم» (2, 4 and 7, 9) with the orders cut after two series: «وزن $T_2$، سپس FLAIR» and «دیفیوژن، سپس وزن $T_2^*$». Question 3: «۳. بیمار در ثانیه ۲۰۰ دیگر نمی‌تواند ادامه دهد. با هر یک از دو ترتیب، چند جفت جدا شده است؟» Answer (z:61): «(۳) ۴ جفت با ترتیب اول و ۹ جفت با ترتیب دوم.» (the two series end at 182 and 190 s, `b_needed.txt`). Bridge: «همه این حساب‌ها برای لکه‌ای بزرگ بود. لکه کوچک‌تر از وکسل چه می‌شود؟» The full table belongs in lesson i.

**W6** i:66. Now: «اگر کاوه بگوید «خون‌ریزی را با CT رد کرده‌ایم»، کدام سری دیگر برای این پرسش لازم نیست؟» Problem: read alone, question and answer («وزن $T_2^*$») permit leaving out the blood-sensitive series after a CT; lesson d has just said that this image also shows other bleeding. Corrected: «۱. در مدل این فصل، علت $B$ را از فهرست رقیب‌ها برمی‌داریم. کدام سری دیگر برای جدا کردن جفت‌های باقی‌مانده لازم نیست؟» Answer z:69: «(۱) در این مدل، وزن $T_2^*$، چون بدون $B$ جفتی نمی‌ماند که فقط این سری آن را جدا کند. این نتیجه اجازه حذف این سری در بیمار نیست: خون‌ریزی‌های دیگری هم هست که در فهرست ما نیستند.»

**W7** c:45. Now: «ولی کسی که اثر درمان را از تغییر ۵ درصدی یک ضایعه نتیجه می‌گیرد، نوسان اندازه‌گیری را خوانده است.» Problem: claims that the change IS noise. The answer to question 3 of the same lesson says correctly that this cannot be said either. Corrected: «تغییر ۵ درصدی یک ضایعه از این حد کوچک‌تر است. از آن به تنهایی نه می‌توان نتیجه گرفت که درمان اثر کرده است و نه اینکه اثر نکرده است.» Same line: «این مشکل را ندارد» → «بسیار بزرگ‌تر از این حد است»; «اختلاف $F$ و $W$ در این درس ۱۶۷ درصد است» → «$D$ در $W$ ۱۶۷ درصد بیشتر از $D$ در $F$ است».

**W8** «کاوه», the radiologist: a fifth name. Nine places:

| Place | Replacement |
|---|---|
| main:3 | «رادیولوژیست، یعنی پزشکی که تصویرها را می‌خواند و گزارش می‌نویسد، می‌پرسد: «این لکه از کدام علت است؟»» |
| main:15 | «رادیولوژیست می‌گوید: «لکه در هر چهار تصویر دیده می‌شود. پرسش من این نبود.»» |
| main:17 | «**کدام سری را می‌شود حذف کرد بی‌آنکه پاسخ پرسش رادیولوژیست از دست برود، و این را چگونه پیش از خوابیدن بیمار روی تخت می‌فهمیم؟**» |
| a:3 (twice) | see W9 |
| d:3 | «رادیولوژیست دو ردیف $F$ و $B$ را در @tbl-ch74-signs کنار هم می‌گذارد. در چهار ستون نخست، اختلاف آن‌ها حداکثر چند درصد است.» |
| f:3 | «رادیولوژیست می‌پرسد: «اگر در تصویر لکه‌ای دیده نشود، وجود لکه‌های بزرگ‌تر از چه اندازه‌ای نامحتمل است؟»» (now «تا چه اندازه‌ای مطمئن باشم که نیست؟» is "how sure" and "up to which size") |
| g:5 | «رادیولوژیست پژوهشی منتشرشده را نشان می‌دهد.» |
| i:66 | see W6 |

**W9** main:3 against a:3. The first page says that the physician wrote the question «این لکه از کدام علت است؟». Lesson a says that the sheet reads only «MRI سر», and the same physician must be asked for the question. Also, the one who fills in the sheet and the radiologist are two persons in a:40. Corrected a:3: «پیش از این پرسش، روی برگه درخواست فقط نوشته بودند: «MRI سر.» نیلوفر برگه را به رادیولوژیست نشان داد و پرسید: «این تصویربرداری باید به چه پرسشی پاسخ دهد؟» پاسخ این بود: «لکه‌ای در ماده سفید دیده شده است. می‌خواهم بدانم خون کافی به بافت نمی‌رسد، آب میان سلول‌ها زیاد شده، خون از رگ بیرون آمده یا فضایی پر از مایع آنجاست.»»

**W10** j:16. Now: «به تفاوت این دو سر هم توجه کنید». Problem: «سر» is "head" in the whole chapter; a prostate stands beside it. The two things compared are two questions. Corrected: «این پرسش با پرسش سر فرق دارد: در پروتکل پروستات تصویر با وزن $T_2$ **می‌ماند**.»
And j:7 «که پیش‌تر نمونه‌برداری نشده بودند»: «نمونه‌برداری» is sampling in this book → «که پیش‌تر از پروستات آن‌ها نمونه بافت گرفته نشده بود».

**W11** z:11. Now: «۱۶ درصد بیماران … در تصویر دیفیوژن ضایعه نداشتند». Not seen is not absent; this is the very point of the row. Corrected: «در تصویر دیفیوژن ۱۶ درصد بیماران با سکته مغزی ایسکمیک، ضایعه‌ای دیده نشد». Header z:5 → «باور نادرست | آنچه دیدیم» (five false sentences must be called false; the last one is dangerous when read alone). Row z:7 compares the ratio of signal to noise with the ratio of contrast to noise → «بهترین تصویر بیشترین نسبت کنتراست به نوفه را دارد».

## MISLEADING

**M1** g:22. "One of ten" can calm a person who holds a positive result. Add after «آزمون بد نیست.»: «نتیجه مثبت را هم نباید نادیده گرفت: احتمال سرطان در این گروه از ۱٫۶ به ۱۰ درصد رسیده است و بررسی بیشتر با پزشک است.»

**M2** g:51. «تصویربرداری از فرد بی‌نشانه، بی پرسش روشن، همیشه به سود او نیست» stands in the lesson whose main example is a screening study of women without symptoms: read as advice against screening. Corrected: «به همین دلیل تصویربرداری از فرد بدون علامت، وقتی پرسش روشنی در کار نیست، همیشه به سود او نیست. برنامه‌های غربالگری موضوع دیگری‌اند: برای گروه و پرسش معینی طراحی و آزموده می‌شوند، و شرکت در آن‌ها را باید با پزشک در میان گذاشت.» In the same line «در مغز ۷٫۲ درصد سکته مغزی قدیمی» → «در مغز ۷٫۲ درصد افراد، اثر سکته مغزی قدیمی بدون علامت».

**M3** d:17. «اکوی گرادیانی … می‌تواند به خوبی CT باشد»: a general sentence that lets a reader replace CT. Corrected: «در این پژوهش، اکوی گرادیانی خون‌ریزی تازه را با دقتی نزدیک به [CT]{.ltr} نشان داد. اینکه برای یک بیمار کدام روش و با چه شتابی لازم است، تصمیم پزشک است.» (expert: wording of the result.) Heading d:15 → «اکوی گرادیانی در بیماران».

**M4** g:40. A model with an assumed range does not show what happens in patients. → «در مدل ما هم چنین حالتی ممکن است.» And «کم شده باشد» → «اگر بازه $D$ ایسکمی به جای ۰٫۵۵ تا ۰٫۶۲ ادامه یابد».

**M5** j:5. "Was dropped" says that practice has changed, and a patient may refuse the injection. The study compared two readings. Heading → «پروستات: پروتکل بدون تزریق در برابر پروتکل کامل». Add after j:16: «این نتیجه برای یک گروه است. درباره تزریق در یک بیمار، پزشک تصمیم می‌گیرد.» «سرطان مهم» → «سرطانی که از نظر بالینی مهم است».

**M6** i:55 and i:53. The question "were three enough" is not answered by a study in which some patients also had a T1 series, and which (as described here) did not compare with the full protocol. → «پس با چنین پروتکلی بسیاری از موارد این سه گروه پیدا شد، ولی نه همه. این پژوهش، آن‌طور که در چکیده آمده است، سه سری را با پروتکل کامل مقایسه نکرد.» (expert) «برنامه ۹۴ درصد» → «برنامه رایانه‌ای ۹۴ درصد». «نتیجه آن اجازه کنار گذاشتن پروتکل کامل بیمارستان نیست» is good.

**M7** f:48. Now: «پس در این پروتکل، نوفه لکه‌های ۲ تا ۳ میلی‌متری را پنهان نمی‌کند.» Shown only for $W$ in FLAIR (ratios 13 and 33). In the diffusion image fresh ischemia of 2 mm has 5.1 (`d_small.txt`), just at the limit. → «پس در FLAIR این پروتکل، نوفه لکه‌های $W$ با قطر ۲ تا ۳ میلی‌متر را پنهان نمی‌کند. در تصویر دیفیوژن وضع فرق دارد: نسبت ایده‌آل ایسکمی تازه با قطر ۲ میلی‌متر ۵٫۱ است، یعنی درست در مرز.»

**M8** Captions without «مدل» or «فرضی»; each is read alone:
- b:28 → «سیگنال محاسبه‌شده یک نمونه فرضی از هر علت، نسبت به ماده سفید سالم، در ۳ تسلا. …»
- i:13 → «نتیجه حذف هر سری در مدل این فصل، با بازه‌های فرضی @tbl-ch74-tissue. …»
- e:49 → «تعداد جفت‌های جداشده از ده جفت در مدل، پس از هر سری. …»
- f:18 → «محاسبه برای لکه $W$ در FLAIR، با مرکز روی مرز دو برش. …»
- i:33 → «سر شبیه‌سازی‌شده صفحه اول. راست: تصویر دیفیوژن. چپ: نقشه ضریب دیفیوژن از همان سری. لکه در هر دو روشن است، پس ضریب دیفیوژن آن بیشتر از ماده سفید است.»
- e:42: after «۰٫۵۵ است» add «این بازه‌ها فرض آموزشی‌اند (@tbl-ch74-tissue)»; units: «از ۷۰ تا ۱۰۰ میلی‌ثانیه و $D$ آن از ۰٫۳۵ تا ۰٫۵۵ در واحد $10^{-3}\,\mathrm{mm^2/s}$».

**M9** i:35. «پس خون هم نیست … پس حفره مایع نیست» reads as a recipe for one's own images, and "water between the cells" is not yet a cause of illness. → «پس در این مدل ایسکمی تازه نیست. در تصویر با وزن $T_2^*$ تاریک نیست، پس خون تازه مدل ما هم نیست. در FLAIR روشن است، پس فضای پر از مایع نیست. از چهار علت فهرست فقط آب بیشتر میان سلول‌ها می‌ماند.» Add at the end: «در بیمار کار اینجا تمام نمی‌شود: آب میان سلول‌ها در بیماری‌های گوناگون زیاد می‌شود و علت ممکن است بیرون از این فهرست باشد.»

**M10** i:24. «خون تازه بدترین حالت ما با ایسکمی یکی است»: "the blood is the worst case". → «بدون آن، خون تازه در بدترین حالت مدل ما از ایسکمی تازه جدا نمی‌شود.» i:25: «نیمه‌پر» names 50 per cent (the sample has 76) → «بدون آن، بافتی با آب بیشتر میان سلول‌ها از وکسلی که بخش بزرگی از آن مایع است جدا نمی‌شود». «یکی است» for "not separated" also in i:23.

**M11** «پاسخ مثبت / منفی» (lesson g, m:4 to m:18, fig. `prior`, z). Chapter 6 and the glossary (PPV, NPV) have «نتیجه مثبت / منفی», and «پاسخ» is in this chapter the answer to the physician's question. Replace everywhere: «نتیجه مثبت»، «نتیجه منفی»; figure: «پس از نتیجه مثبت»، «پس از نتیجه منفی». «احتمال پیش از آزمون» → «احتمال پیشین» (chapter 6, bold there), also in the figure «۲۰ درصد پیشین» → «احتمال پیشین ۲۰ درصد: ۶۴ درصد». g:30 «پاسخ مثبت ۶۴ درصد احتمال می‌سازد» → «احتمال بیماری پس از نتیجه مثبت ۶۴ درصد است».

**M12** «نشانه» is the letter of a rival (a:11, a:18, i:13), a clue to the weighting (b:36), a symptom («بی‌نشانه»، «نشانه‌های خفیف»; d:17, g:5, g:38, g:44, g:51, g:64, z:65) and a finding in one series (g:49). → letter: «نماد»; clue: «راهنما»; symptom: «علامت»، «بدون علامت»; finding: «یافته». g:49: «اگر یک نشانه در هر یک از سری‌ها را «مثبت» بشماریم» → «اگر دیدن چنین چیزی حتی در یک سری را نتیجه مثبت بشماریم».

**M13** Key idea a a:44. "Needed" without its condition. → «پروتکل از پرسش آغاز می‌شود: کدام علت‌ها باید از هم جدا شوند، لکه چقدر است و کجاست. یک سری برای این پرسش لازم است اگر بدون آن دست‌کم دو حالت از فهرست در هیچ تصویر دیگری از هم جدا نشوند. با فهرستی دیگر، سری‌های لازم هم فرق می‌کنند.»

**M14** Key idea d d:41. «این تصویر خون را نشان می‌دهد»: a dark spot is not always blood (question 2 of the lesson: calcium, air). → «در بدترین حالت این مدل، خون تازه در همه تصویرها مانند ایسکمی تازه است، جز در تصویری که به $T_2^*$ حساس است. لکه تاریک در این تصویر می‌تواند خون باشد، ولی علت‌های دیگری هم دارد و زمان خون‌ریزی را نشان نمی‌دهد.»

**M15** Key idea e e:55. "Time can be given to a new rival"; «گران». → «با زمان بیشتر می‌توان نوفه را کم کرد، پیکسل را کوچک‌تر کرد، ناحیه بزرگ‌تری را پوشاند یا سری دیگری ثبت کرد. از این میان، کوچک کردن پیکسل با همان نوفه بیشترین زمان را می‌خواهد: نصف کردن ضلع پیکسل ۱۶ برابر زمان خوانش. سری‌ای که بیشترین جفت‌ها را جدا می‌کند معمولاً نخست می‌آید، چون ممکن است سری آخر کامل نشود.»

**M16** Key ideas f and h. f:58: «لکه کوچک‌تر از برش در وکسل رقیق می‌شود» → «سیگنال لکه‌ای که از ضخامت برش کوچک‌تر است با سیگنال بافت سالم همان وکسل میانگین می‌شود. اگر همین کاهش اختلاف حد را تعیین کند، وکسل کوچک‌تر لازم است؛ زمان بیشتر با همان وکسل کمک نمی‌کند.» h:59: «هر جمله پزشک به کمیتی ترجمه می‌شود» is not a fact but a task → «خواسته پزشک را باید به کمیتی ترجمه کرد که مهندس بتواند آن را اندازه بگیرد.»

**M17** «تصویر سالم» (main:24, g:34, g:38, g:43, z:11): an image is not healthy, and «تصویر سالم بیماری را …» runs into one phrase, "healthy image of illness". → «تصویر بدون ضایعه». Box title g:43: «ندیدن ضایعه در تصویر، بیماری را رد نمی‌کند». Heading g:34: «اگر ضایعه‌ای دیده نشود». main:24: «چرا ندیدن ضایعه بیماری را رد نمی‌کند و دیدن لکه روشن آن را ثابت نمی‌کند؛».

**M18** main:30. Binding form: «این فصل برای تشخیص بیماری نیست». b:32 → «پیدا کردن لکه و جدا کردن علت‌های آن دو کار متفاوت‌اند.» b:10 «نمی‌شود از هم تشخیص داد» → «نمی‌شود از هم جدا کرد». z:125 «نه مرز تشخیص» → «نه مرز تشخیص بیماری».

**M19** main:22 and the caption b:12: "one spot has three causes", all at once. → «چرا لکه‌هایی با سه علت متفاوت می‌توانند به یک اندازه روشن باشند؛». Caption: «سه لکه شبیه‌سازی‌شده با سه علت، در سه نوع تصویر. ستون راست هر سه را تقریباً به یک اندازه روشن نشان می‌دهد. ستون وسط ردیف دوم را از دو ردیف دیگر جدا می‌کند و ستون چپ ردیف سوم را. در هر ستون مقیاس خاکستری یکی است.»

**M20** h:7. «در ۱٫۵ تسلا نصف می‌شود و $T_2^*$ به ۱۸ میلی‌ثانیه می‌رسد»: what is halved is unsaid, and beside it a time grows. → «آهنگ این بخش از واهلش در ۱٫۵ تسلا نصف می‌شود و $T_2^*$ از ۱۰ به ۱۸ میلی‌ثانیه می‌رسد.» «زودتر ناپدید می‌شوند» reads as time → «لکه‌های کوچک، که سیگنالشان با بافت سالم میانگین می‌شود، در این حالت سخت‌تر پیدا می‌شوند».

**M21** h:19: «جابه‌جایی» is in this lesson the shift in the image → «پس آنچه به دستگاه دیگر منتقل می‌شود **پرسش و معیار جدا شدن** است». h:23 «همگنی» → «یکنواختی میدان». h:31: «میدان باید تا ۱۳ هرتز یکنواخت باشد … ۲۵۰ هرتز یا ۲٫۰ قسمت در میلیون کافی است» → «خطای میدان باید کمتر از ۱۳ هرتز باشد، یعنی ۰٫۱۰ قسمت در میلیون. … در خوانش سطر به سطر با پهنای باند ۲۵۰ هرتز بر پیکسل، خطای میدان تا ۲۵۰ هرتز، یعنی ۲٫۰ قسمت در میلیون، همین جابه‌جایی را می‌سازد.»

**M22** h:13, h:14 and the header «آنچه باید کرد»: orders for a hospital scanner. → header «پیشنهاد برای آزمودن»; «می‌توان پهنای باند را کم کرد» → «پهنای باند کمتر شاید ممکن باشد؛ جابه‌جایی کنار هوا را هم بسنجید».

**M23** i:47. Hadi said on page 1 «هیچ کدام را حذف نکنید», so not the whole sentence was right; and «آن ۵۰ ثانیه … چیزی نمی‌خرید». → «پیشنهاد هادی هم در مدل کار می‌کند: اگر همه سری‌ها ۱۱ درصد کوتاه‌تر شوند، هر ده جفت جدا می‌ماند. ولی سری $T_2$ که در آن حالت ۵۰ ثانیه می‌گیرد، برای این پرسش جفت تازه‌ای جدا نمی‌کند. با حذف آن ۱۴ ثانیه هم ذخیره می‌ماند. نیلوفر دیفیوژن را نخست می‌گذارد تا اگر شخص زودتر خسته شد، این سری ثبت شده باشد.»

**M24** i:51. «در ناحیه پشتی و پایینی مغز، تصویر وزن $T_2$ برمی‌گردد»: an image comes back in a place of the brain. → «برای یافتن ضایعه در ناحیه پشتی و پایینی مغز، تصویر با وزن $T_2$ لازم می‌شود:». i:57: «که در ۶۲ بیمار آزموده شد» is good.

**M25** f:34 to f:40. «هرچند برای یک نقطه از پیش معلوم ۲ یا ۳ کافی بود»: enough for what? A 2.3 per cent chance of a false spot. → «برای یک جای از پیش معلوم، احتمال لکه دروغین با آستانه ۲ حدود ۲ درصد و با آستانه ۳ حدود یک در هزار است؛ آنجا آستانه کوچک‌تری هم می‌تواند بس باشد.» (Normal tail, one side; own calculation: 228 and 13 of 10,000.) «لکه دروغین» → «مثبت کاذب» at least once: «لکه دروغین، یعنی مثبت کاذب».

**M26** f:50. Lower bound of what? And «ناظر» is «بیننده» in the table of volume 8. → «قطر واقعی کوچک‌ترین لکه‌ای که پیدا می‌شود از این عددها بزرگ‌تر است، چون سه شرط ساده گذاشته‌ایم: بیننده ایده‌آل، جای معلوم و زمینه یکنواخت.» f:46 «بالای هر خط از نوفه جداست» → «لکه‌ای که نقطه آن بالای خط است، از نوفه جدا می‌شود. محاسبه برای مدل این فصل است.»

**M27** j:35 and the cell j:28: «زخم» is a wound; the scar of the heart is meant. → «بافت اسکار ([scar]{.ltr})، یعنی بافتی که پس از آسیب جای ماهیچه را گرفته است، عامل کنتراست بیشتری نگه می‌دارد. $T_1$ آن کوتاه‌تر است و در تصویر روشن می‌ماند.»; cell: «حرکت دیواره، اسکار ماهیچه». j:39 «تصویرهای تندتر … برای شش خواننده» → «تصویرهایی که سریع‌تر ثبت شده بودند … برای شش رادیولوژیست» (expert: readers of the study).

## UNCLEAR

**U1** «تصویر وزن $T_2$» (23 times) against «تصویر با وزن $T_2$» in chapter 16 (14 times): «وزن $T_2$» alone reads as a genitive, "the weight of $T_2$". → «تصویر با وزن $T_2$», «سری با وزن $T_2$»; heads of tables and labels of figures may keep «وزن $T_2$».
**U2** «گرفته می‌شود» for images beside «بافت آب بیشتری گرفته», «وکسل را گرفته»: c:7, e:51, i:47 → «ثبت می‌شود»، «ثبت شوند»، «ثبت کرده است».
**U3** «سهم» in c:13 and c:15 to c:35 is a factor of a product, not a share. → «عامل»: «$S_0$ عاملی است که به مقدار آب و $T_1$ بستگی دارد»، «نسبت عامل $T_2$». Heading c:5 → «دو عامل در روشنایی تصویر دیفیوژن» («ضریب» is $D$ here). In f:11, f:28, f:54 → «کسری از حجم وکسل که لکه گرفته است».
**U4** «بخش» is the compartment (term of 73) and a numbered section in print («بخش 74.4»). «سه بخش هر پرسش» (a:20, a:22, a:49, i:73, z:53) → «سه جزء هر پرسش».
**U5** c:13 «$b$ قدرت وزن دیفیوژن» → «$b$ عددی است که شدت وزن‌دهی دیفیوژن را نشان می‌دهد (@sec-ch12)».
**U6** c:39 «میانگین آن … $1.35$ بود … $0.70$ است» without unit → add «در واحد $10^{-3}\,\mathrm{mm^2/s}$». «ایسکمی تازه از این نوع است» → «در ایسکمی تازه، نخست این نوع ادم دیده می‌شود» (expert). In c:41 «از سمت سالم» → «از همان ناحیه در نیمه دیگر مغز».
**U7** Names of three maps: «نقشه دیفیوژن» (bold), «نقشه $D$», «نقشه ضریب دیفیوژن». → bold once «**نقشه ضریب دیفیوژن**» and in short «نقشه $D$», also in the figures `spots` and `reveal`.
**U8** «سطر» for a row of a table: d:3, d:33, e:23, h:45, i:45, z:13, z:125 → «ردیف». «سطر» is a line of k-space here (h:31).
**U9** e:9, f:54: «جذر» → «ریشه دوم» (decisions).
**U10** main:9 «شخص», two lines later «بیمار», in fact a simulated head. → «در این تمرین فرض می‌کنیم بیمار فقط ۳۳۰ ثانیه می‌تواند بی‌حرکت بماند.» main:11: «۷۶ برابر نوفه» → «۷۶ برابر انحراف معیار نوفه یک پیکسل».
**U11** main:3, main:5: «برنامه تصویربرداری» before «پروتکل» is defined, and «چهار تصویربرداری» for four series («تصویربرداری» is the act). → «می‌خواهد فهرستی از تصویرهای لازم برای این سر در ۳ تسلا بنویسد»; «نیلوفر چهار گروه تصویر پیشنهاد می‌کند. هر گروه را یک **سری** … می‌نامیم».
**U12** g:5 «MRI کوتاه‌شده» is used here, «پروتکل کوتاه‌شده» defined three lessons later. Define it here: «با **پروتکل کوتاه‌شده** ([abbreviated protocol]{.ltr}) MRI، یعنی پروتکلی با سری‌های کمتر، بررسی شدند»; in j:18 without bold.
**U13** Unknown names: «توموسنتز دیجیتال» (j:18) → add «(تصویربرداری لایه‌به‌لایه پستان با پرتو ایکس)»; «پرفیوژن» (i:57) → «و تصویر خون‌رسانی بافت»; «آنوریسم» (g:51) → «آنوریسم، یعنی گشاد شدن موضعی سرخرگ،»; «مت‌هموگلوبین» (d) → one clause: «شکلی از هموگلوبین که آهن آن اکسید شده است».
**U14** z:40 «آیا از حد تغییر ۸ درصدی می‌گذرد؟», z:82 «از حد نمی‌گذرد»: banned for limits → «آیا این خطا از حد تغییر ۸ درصدی بیشتر است؟»; «از حد کمتر است، ولی نیمی از آن است».

## WISH

**H1** Money words for time: «می‌خرد»، «می‌خرند»، «بهای»، «رایگان»، «گران‌تر» (main:23, e:1, e:5, e:23, e:25, f:52, j:18, map). Once as a comparison is fine; not in a heading, a key idea, a caption or the map. Map: «دقیقه‌ها چه می‌خرند؟» → «زمان بیشتر چه چیزی را بهتر می‌کند؟».
**H2** i:68 «نجات نداد» → «چرا با وجود نسبت کنتراست به نوفه ۷۶، تصویر با وزن $T_2$ حذف شد؟»
**H3** Persian and Latin digits alternate inside sentences (b:18, c:11, c:39, f:7, f:48). Prose: Persian digits.
**H4** z:15 is one of the best sentences of the chapter; print it in the summary as a separate paragraph (as now) and do not move it.

## Title and headings

Title: «نیاز رادیولوژیست» is first read "the need FOR a radiologist". Proposal: **«پروتکل‌های بالینی، مبانی تفسیر تصویر و خواسته‌های رادیولوژیست از دستگاه»**. «رادیولوژیست» stays: 43, 47, 49 and 61 use it, readers look it up, and it is shorter than «پزشک رادیولوژی». One word in the chapter: «رادیولوژیست» for the one who reads the images, «پزشک» for the one who asks. The first use explains it (W8). `outline/chapters.yml` follows.

| Place | Now | Proposal |
|---|---|---|
| a:1 | پرسش پزشک چگونه به فهرست تصویرها می‌رسد؟ | از پرسش پزشک تا فهرست سری‌ها |
| b:1 | یک لکه روشن، سه علت | سه علت با یک روشنایی |
| b:34 | نخست بفهمید کدام تصویر را می‌بینید | شناختن وزن تصویر |
| c:25 | نقشه، $T_2$ را حذف می‌کند | چگونه اثر $T_2$ حذف می‌شود |
| d:15, d:35 | see M3, W2 | |
| e:1 | یک دقیقه چه می‌خرد؟ | زمان بیشتر چه چیزی را بهتر می‌کند؟ |
| e:40 | ترتیب، بیمه پروتکل است | ترتیب سری‌ها |
| f:32 | پنج از کجا می‌آید؟ | چرا آستانه نزدیک ۵ انحراف معیار است؟ |
| f:42 | چه کسی حد را تعیین می‌کند، نوفه یا معیار ۱۰ درصد؟ | نوفه حد را تعیین می‌کند یا معیار ۱۰ درصد؟ («چه کسی» asks for a person) |
| f:52 | نصف کردن قطر چه بهایی دارد؟ | زمان لازم برای لکه‌ای با نصف قطر |
| h:21 | میلی‌متر، هرتز، درصد | خطای میدان و جابه‌جایی مرز |
| i:29 | لکه صفحه اول | علت لکه صفحه اول |
| i:37 | این پاسخ چقدر محکم است؟ | پاسخ با فرض‌های دیگر |
| j:5 | see M5 | |
| j:20 | نقشه کوتاه اندام‌ها | پرسش‌ها و سری‌های پایه در شش اندام («نقشه» is the map of $D$) |

Keep: «چرا لکه‌ای با دیفیوژن زیاد در تصویر دیفیوژن روشن است؟», «خون تازه در کدام تصویر پیدا می‌شود؟», «کوچک‌ترین لکه‌ای که دیده می‌شود», «از لکه تا احتمال بیماری», «از خواسته پزشک تا عدد دستگاه», «سری‌ای که حذف شد», «سری بیشتر، اطمینان بیشتر؟». None names the answer.

## Additions to the term table of volume 11 (binding for 75 to 77)

| Concept | Write | One meaning | Never |
|---|---|---|---|
| protocol | پروتکل (بالینی) | list, settings and order of the series for one question | برنامه تصویربرداری |
| series | سری | all slices of one sequence with one setting | «تصویربرداری» for one series |
| sequence | توالی | pulses and gradients in time | for a series |
| weighted image | تصویر با وزن $T_2$ | | تصویر وزن $T_2$ in a sentence |
| map | نقشه ضریب دیفیوژن، نقشه $D$ | each pixel is the quantity itself | «نقشه» for an overview |
| lesion | ضایعه | changed tissue in a PATIENT, or in a published study | in the model |
| spot | لکه | a region of other brightness in an image, or the object put into the model | as a diagnosis |
| tumour, mass | تومور: name of the disease; توده: a space-taking region of unknown kind | | توده for لکه |
| cause; rival cause | علت؛ علت رقیب، رقیب | an entry of the list of the question | |
| symbol $F, W, B, P$ | نماد | | نشانه |
| symptom | علامت؛ بدون علامت | what the person feels or shows | نشانه، بی‌نشانه |
| finding | یافته | what is seen in the image, before its meaning | تشخیص |
| detect | پیدا کردن (59) | | تشخیص |
| separate | جدا کردن، جدا شدن | two causes differ by the criterion in at least one image | تشخیص دادن از هم |
| margin | حاشیه جدایی | difference divided by the limit; below 1 not separated | «حاشیه» alone (temperature, voltage, time, acceptance have theirs) |
| diagnosis | تشخیص بیماری (59) | work of the physician | تشخیص alone; «تشخیص افتراقی» is the fixed name of the list |
| test result | نتیجه مثبت، نتیجه منفی (6) | | پاسخ مثبت |
| answer | پاسخ | answer to the question, or the reader's | for a test result |
| report | گزارش | text of the radiologist | for a publication: پژوهش، مقاله، سند |
| prior probability; prevalence | احتمال پیشین (6)؛ شیوع | probability before the test; share of a group | احتمال پیش از آزمون |
| image without a finding | تصویر بدون ضایعه | | تصویر سالم |
| radiologist; referring physician | رادیولوژیست؛ پزشک | | a name; پزشک رادیولوژی |
| technologist | کارشناس تصویربرداری | | اپراتور |
| ideal observer | بیننده ایده‌آل | | ناظر |
| false spot | لکه دروغین = مثبت کاذب | | |
| tissue sample | نمونه بافت | | نمونه‌برداری (sampling) |
| scar | بافت اسکار | | زخم |
| table row | ردیف | «سطر» is a line of $k$-space or of an image | |
| square root | ریشه دوم | | جذر |

## Glossary (12 rows, first_chapter 74)

- `clinical protocol`: the settings are missing → «فهرست سری‌ها، تنظیم‌ها و ترتیب آن‌ها برای پاسخ به یک پرسش بالینی معین در یک نوبت تصویربرداری.»
- `imaging series`: good.
- `differential diagnosis`: good; «نشانه‌های بیمار» → «علامت‌های بیمار».
- `ischemia`: → «حالتی که در آن خونی که به بافت می‌رسد کمتر از نیاز آن است.»
- `cytotoxic edema`: → «متورم شدن سلول‌ها چون آب از فضای میان سلول‌ها به درون آن‌ها می‌رود؛ ضریب دیفیوژن آب در آن کم می‌شود.»
- `vasogenic edema`: → «زیاد شدن آب میان سلول‌ها چون مایع از رگ‌ها نشت می‌کند؛ ضریب دیفیوژن آب در آن زیاد می‌شود.»
- `T2 shine-through`: → «روشن دیده شدن بافت در تصویر دیفیوژن به علت $T_2$ طولانی، حتی وقتی ضریب دیفیوژن آن کم نشده است.»
- `negative predictive value`, `prevalence`: good. The text g:36 has «سهم پاسخ‌های منفی درست» without its whole → «نسبت تعداد نتیجه‌های منفی درست به تعداد همه نتیجه‌های منفی».
- `incidental finding`: → «یافته‌ای در تصویر که به پرسش آن نوبت تصویربرداری مربوط نیست.» (nobody "expected" it: not needed, and «کسی» is vague)
- `abbreviated protocol`: the definition contains the trial → «پروتکلی با سری‌های کمتر از پروتکل کامل برای یک پرسش معین؛ پیش از استفاده باید در همان گروه بیماران با پروتکل کامل یا روش مرجع مقایسه شود.»
- `biparametric MRI`: → «پروتکل پروستات با دو گروه تصویر، با وزن $T_2$ و دیفیوژن، بدون تزریق عامل کنتراست.»
- New: `separation margin`, «حاشیه جدایی», 74: «اختلاف سیگنال یا ضریب دیفیوژن دو بافت تقسیم بر کمترین اختلاف پذیرفته برای جدا شدن؛ کمتر از ۱ یعنی جدا نمی‌شوند.»
- New: `ideal observer ratio`, «نسبت ایده‌آل», 74: «بزرگ‌ترین نسبت سیگنال به نوفه‌ای که با جمع وزن‌دار وکسل‌های یک لکه با شکل و جای معلوم به دست می‌آید.»
- New: `radiotherapy`, «پرتودرمانی», 74 (bold in h:49, no row): «درمان با پرتو یونیزه‌کننده که به ناحیه‌ای تعیین‌شده در بدن تابانده می‌شود.» In h:49 the bold term has neither English name nor meaning: «**پرتودرمانی** ([radiotherapy]{.ltr}) درمان با پرتو یونیزه‌کننده است. در آن، هدف پرتو را روی تصویر مشخص می‌کنند.» («تصویر نقشه هدف است» can be read "image of the target map".)

## Print (printed page)

No reversed symbol, no wrong sign, no overprint found in the lines with $T_2$, $b$, $D$ and [ADC]{.ltr}. The references `?@sec-…` are normal in a draft.

- p. 11: figure `spots` alone on the page, more than half of it empty; the text that says «دو ستون دیگر را بپوشانید» stands on p. 10. Put the figure directly after the guess box.
- p. 9 (tables `rivals`, `questions`), p. 27 (`demands`), p. 32 (`organs`): cells of two and three lines without space between rows; one cannot see where a row ends. Thin rules or more space (same fault as in 73). In `organs`, «وزن $T_1$ و $T_2$، STIR» needs a check after the change of U1.
- p. 12, table `signs`: the head «دیفیوژن، $b=1000$» takes two lines and touches «نقشه $D$». Write «دیفیوژن» in the head and $b=1000\ \mathrm{s/mm^2}$ in the caption.
- p. 14, figure `shine`: the label «ماده سفید سالم» stands across the grid line and far from its circle, which lies on the axis. Move the axis start to 60 ms.
- p. 21, figure `detail`: the label «FLAIR، پیکسل ۱ میلی‌متر» lies on the grid line of 1 per cent, far below the blue curve; the axis down to 0.1 is empty. Start at 0.5 and put the label at the curve. The label «۱۰ درصد» does not say what it is: «معیار ۱۰ درصد».
- p. 24, figure `prior`: axis «احتمال پیشین», text «احتمال پیش از آزمون» (M11).
- pp. 38, 39: the short program is cut by the page break. Keep it together.
- pp. 35, 36: answers of all lessons run on in blocks of three; each answer on its own line (same remark as 58, 59).
- p. 7: «در این فصل یاد می‌گیرید:» is the last line, its list on p. 8.
- Tables `tissue` and `demands`: Latin digits in one, Persian in the other.

## New recurring faults for all writers

1. "Bright means ill" is denied so that it reads "bright means not ill": a denied equation needs both sides («نه نشانه بیماری است و نه نشانه سلامت»).
2. A figure or table that compares options in an early lesson contains the winner of the last one: look at every option printed before the answer.
3. A rule printed in the first lesson names the same objects that the final table counts (here: rivals only, but the table also counts healthy tissue).
4. «هر دو X» is "both X"; "any two X" is «هر جفت از …».
5. A change below the limit of repeatability is neither an effect nor "only noise".
6. "Not seen in the image" is never written as "did not have".
7. «سر» in a chapter with heads is only the head; «زخم» is a wound, not a scar; «نمونه‌برداری» is sampling, not a biopsy; «خواننده» is a singer.
8. A heading with «خودمان» and a drug or an injection reads as an instruction.
9. A self-test question that removes a series, a test or a drug names the model, not a patient.
10. A low predictive value is followed by "a positive result still has to be followed up".
11. A heading "X was dropped" for a trial says that practice changed: name the comparison.

## Word patterns for `picture-words.yml`

Run each on the whole book first.
- «تصویر سالم» → تصویر بدون ضایعه
- «پاسخ (?:مثبت|منفی)» → نتیجه مثبت / منفی
- «بی[‌ ]نشانه» → بدون علامت
- «تصویر(?:های)? وزن \$T» → تصویر با وزن
- «چه می‌خر(?:د|ند)» → چه چیزی را بهتر می‌کند
- «بیمه پروتکل» → ترتیب سری‌ها
- «زخم ماهیچه» → بافت اسکار
- «ناظر ایده‌آل» → بیننده ایده‌آل
- «جذر» → ریشه دوم
- «چه کسی حد» → چه چیزی حد
- «هر دو رقیب» → هر جفت از رقیب‌ها (trap)
- «تصویرهای تندتر» → تصویرهایی که سریع‌تر ثبت شده‌اند

## Not checked

- No source was opened (no web): the content of all citations, above all M3 (gradient echo against CT), M5, M6 (whether the study compared with the full protocol), W2 (grades of adverse events), M27 (readers).
- Numbers were only compared with `companion/ch74/expected/`; no program was run. The two tail probabilities in M25 follow from the printed counts.
- Chapters 43, 47, 49 and 61 were searched for one word only. The web edition and the reference list were not read.
- The numbers of the headings in the table above were taken from the source; if lines move, search the text.
