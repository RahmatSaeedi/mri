# Chapter 63, language review

Counts: WRONG 13, MISLEADING 23, UNCLEAR 17, WISH 3 (56 rows). Read: every sentence, the words of the 10 `.tex` files, print p08 to p42.
Place = letter of the file in `chapters/63/` and its line (`j:29` = `_63-j-answer.qmd`, line 29; `m` = main file; `z` = closing).
"Check" = the corrected text needs a source or a number that the expert must confirm.

## The six questions in short

1. Words. Clean: «آسیب», «آستانه», «حالت کاری», «گشتاور نیرو», «ناحیه» for the four zones. Not clean: «خطر» as a statistical ratio (M12), «مقدار» for a dose of sound (M11), «گرفتن» of barriers (M15), «کور» (M15), «برچسب مشروط» beside «دارای شرط MR» (U13), «بطری» for a gas cylinder (W1), «گوش‌گیر/روگوشی» against «توپی/گوشی» of chapter 30 (U11), four names for the responsible doctor (U14). «غربالگری», «ایمپلنت» and «پرتابه» are never explained (U1).
2. People. Dangerous or wrong: W2, W3, W4, W5, M1, M2, M3. Respect: M16. Claustrophobia and tattoos do not occur in the chapter at all (S1). Pregnancy is careful, except for the name of the ratio (M12).
3. Answer. The words agree with the question, and «چند برابر» is always the pull. But "the bottle reaches the mouth" is the MIDDLE of the bottle (W6), and "human reaction time" is a mean of one study (M6).
4. Limits. Not always clear: the averaging time of SAR is missing (M8), the worker limit of 2 T has no duration (M9), the heart limit rests on one of two printed formulas and on one axis (M4, M5), the source of 80 and 85 dB(A) differs from chapter 30 (M10).
5. Title: see below.
6. Print: see below. No sign, power or colon on the wrong side.

**Title.** Now: standard numbers, SAR, Latin in the first line. Proposal: **«ایمنی بیمار: نیروی آهنربا، گرما، صدا و ایمپلنت»**. Every word is known to a school leaver, and the order is that of the chapter. The standards stay in the data section. `outline/chapters.yml` (n: 63) must change with it.

## WRONG

**W1** everywhere (m, a, b, j, z; figures `scene`, `axis`, `fall`). Now: «بطری فولادی گاز»، «بطری». Problem: a «بطری» is a bottle for drinks. The object is a gas cylinder: chapters 24, 53, 54, the old texts of 65 and 66, and this chapter itself (i:41 «کپسول اکسیژن») say «کپسول». The reader does not connect the scene with the accident it stands for. Corrected: «کپسول» everywhere, and once in m:3: «نیلوفر، کارشناس تصویربرداری، یک کپسول فولادی گاز را روی نقشه کشیده است. برای محاسبه، آن را لوله‌ای توخالی به طول ۶۵ سانتی‌متر و جرم نزدیک ۶ کیلوگرم می‌گیریم که روی محور آهنربا قرار دارد (@fig-ch63-scene).»

**W2** j:29. Now: «دکمه تخلیه آهنربا نیز کمکی نمی‌کند: میدان پس از فشردن آن ۲۳ ثانیه بعد به ۲۰ میلی‌تسلا می‌رسد». Problem: read as "the button is useless". Chapter 24 (j) says the button MUST be pressed when a person is pinned. The name is also wrong: settled «دکمه خاموش کردن اضطراری میدان»; «تخلیه» is gas or energy. Corrected: «دکمه خاموش کردن اضطراری میدان هم جلوی این حرکت را نمی‌گیرد: در مدل ما میدان مرکز ۲۳ ثانیه پس از فشردن دکمه به ۲۰ میلی‌تسلا می‌رسد (@sec-ch24). این دکمه برای پس از حادثه است: اگر کسی گیر افتاده و جان یا اندام او در خطر فوری است، باید آن را زد.»

**W3** d:32, paragraph after table `motion`. Now: «پس از نظر آهنگ تغییر، به ایمپلنت چیزی بیش از ورود با تخت نمی‌رساند. خطر کوئنچ برای آدم‌ها از گاز هلیوم است». Problem: a promise about implants. Chapter 24 (i) says of the same number: «این مقایسه درباره بیمارانی که ایمپلنت دارند چیزی نمی‌گوید». Also, gas is not the only danger: chapter 24 names objects that fall when the field drops. Corrected: «آهنگ آن از آهنگ هنگام حرکت تخت کمتر است. این مقایسه فقط درباره آهنگ تغییر میدان مرکز است و درباره کار یک ایمپلنت فعال حکمی نمی‌دهد. خطر اصلی کوئنچ برای آدم‌ها گاز هلیوم و کمبود اکسیژن است (@sec-ch65).»

**W4** z:71, answer j(3). Now: «راهنمای بریتانیا مرگی را نام می‌برد که در آن زنجیری در کار بود.» Problem: the question is about a chain that HOLDS a cylinder. In the case known to the project (`outline/facts/standards-safety.md`, section 11: Westbury, July 2025) a person wore a heavy metal chain round the neck and died. The case proves nothing about holding chains, and «در کار بود» is careless about a death. Corrected: «(۳) همه آن‌ها را: جسم فولادی را عمداً از در می‌گذراند و همه چیز را به یک زنجیر وابسته می‌کند. زنجیر فولادی خود نیز به سوی آهنربا کشیده می‌شود.» Delete the last sentence.

**W5** k:35, key idea. Now: «وقتی فرضی برقرار نیست، عدد حد عوض نمی‌شود؛ ارزش آن کم می‌شود.» Problem: false. Chapter 37 (b): above 25 °C the First Level limit falls by 0.25 W/kg per degree. Line k:11 of this lesson restricts a pregnant patient to the normal mode. Corrected: «هر حد فرض‌هایی درباره شخص و اتاق دارد. وقتی فرضی برقرار نیست، نباید فقط به عدد معمول تکیه کرد: گاهی حد کمتری لازم است و همیشه ارزیابی پزشک مسئول. جمله «اثری دیده نشده است» را با تعداد افراد پژوهش و بازه نتیجه بخوانید.»

**W6** m:11, j:3, j:23, j:51, z:5, figure `fall`. Now: «چقدر وقت می‌ماند تا به دهانه تونل برسد؟» … ۰٫۱۸ ثانیه. Problem: all distances are those of the MIDDLE. The front end is 0.325 m nearer. When the middle is at 1.225 m the front end is already at the mouth; `diagrams/data/ch63-fall.csv` gives 167 ms for that. A person at the mouth is hit by the front end. The conclusion holds, but the sentence is false as printed. Corrected question: «… از دست بلغزد، چقدر وقت می‌ماند تا وسط آن به دهانه تونل برسد؟»; j:23 add: «سر جلویی کپسول زودتر، پس از ۰٫۱۷ ثانیه، به دهانه می‌رسد.»; vertical axis of `fall`: «فاصله وسط کپسول از مرکز».

**W7** f:12. Now: «غشای یک سلول برای تحریک باید تا اندازه‌ای باردار شود.» Problem: «باردار» is "pregnant", in a chapter with a lesson on pregnancy («بیمار باردار», «بدن باردار»). Corrected: «سلول وقتی تحریک می‌شود که ولتاژ دو سوی غشای آن به اندازه معینی تغییر کند. میدان الکتریکی قوی این تغییر را زود می‌سازد؛ میدان ضعیف زمان بیشتری می‌خواهد. میدانی که از اندازه معینی ضعیف‌تر باشد، هر قدر هم بماند، سلول را تحریک نمی‌کند.»

**W8** figure `shape`. Now: «پر از $0.72$ T»، «پر از $0.04$ T». Problem: reads "full of 0.72 T"; meant is "saturated from 0.72 T on". Corrected labels: «گوی، $N=1/3$ \\ اشباع از $0.72\ \mathrm T$»؛ «میله، $N\approx0.02$ \\ اشباع از $0.04\ \mathrm T$». Caption: «راست: میله‌ای که در میدان می‌چرخد. وسط: میله هم‌راستا با میدان. چپ: گوی. گوی در میدانی بسیار قوی‌تر از میله به اشباع می‌رسد.»

**W9** c, caption of table `metals`. Now: «ماده فقط به ردیف اول پاسخ می‌دهد.» Problem: the table disproves it: row 2 differs from metal to metal, with the reason «رسانای ضعیف». Corrected: «: نوع فلز بیشتر در دو ردیف اول اثر دارد. در دو ردیف آخر، طول، حجم و جای جسم تعیین‌کننده‌اند و برای هیچ‌یک از سه فلز نمی‌توان گرم شدن را کنار گذاشت.»

**W10** a:45. Now: «هادی کشش را از روی میدان تخمین زده بود». Problem: Hadi did not. In the opening he only says that the pull grows slowly; it is Maryam who gives the 17. Corrected: «میدان فقط ۱۷ برابر شده بود. پس کسی که کشش را از روی میدان تخمین بزند، کمتر از نصف مقدار درست را به دست می‌آورد. آنچه بیشتر رشد می‌کند شیب است.»

**W11** k, table `contrast`, row «تصمیم اروپا». Now: «تعلیق از روی احتیاط بود، نه بر پایه آسیبی که دیده شده باشد در مغز». Problem: broken order; "a harm that may have been seen in the brain". Corrected: «تعلیق از روی احتیاط بود؛ آسیبی بر اثر ماندن گادولینیوم در مغز نشان داده نشده بود».

**W12** i, table `barriers`, last row. Now: «خطای مشترک همه، مانند شتاب». Problem: «شتاب» is acceleration in this chapter (a:30, j:7); here it means haste. Corrected: «خطایی که علت مشترک دارد، مانند عجله». First row: «دری که باز مانده» is not something that passes: «هر کس، اگر در باز مانده باشد؛ شخص غربالگری‌شده‌ای که جسمی تازه برداشته است».

**W13** z:87. Now: «در تغییرهای کوتاه، تحریک عصب هشداری دور از حد قلب است». Problem: read as "nerve stimulation is a warning that protects the heart", the claim that self-test f(3) refutes. Corrected: «در تغییرهای کوتاه، آستانه میانگین عصب بسیار کمتر از حد قلب است؛ در تغییرهای بلند این فاصله تقریباً از میان می‌رود. پس حس نکردن تحریک، نشانه رعایت حد قلب نیست.»

## MISLEADING

**M1** h:45. Now: «ایمپلنتی در شانه از نزدیک دیواره می‌گذرد و ایمپلنتی در ستون مهره از نزدیک محور.» Problem: the axis has 4.5 and the label allows 5, so the reader concludes: spine, yes. The lesson never answers its own question «آیا شرط برقرار است؟». Corrected: «پاسخ: از مقدار روی محور نمی‌توان چنین نتیجه‌ای گرفت. در ۲۰ سانتی‌متری محور، بیشینه ۵٫۴ و در ۳۵ سانتی‌متری ۸٫۸ تسلا بر متر است؛ هر دو از ۵ بیشترند. جای ایمپلنت در بدن و وضع بدن روی تخت تعیین می‌کند از کدام ناحیه بگذرد، و این را باید مسئول ایمنی با نقشه سازنده بسنجد. …»

**M2** h:37. Now: «سیمی که در ۱٫۵ تسلا به تشدید نزدیک است، در ۳ تسلا نیست و برعکس.» Problem: a rule without exception, read as "it does not heat at 3 T". A shift of the resonance does not mean little heating, and a longer wire can have another resonance. The next sentence has «و برعکس» again. Corrected: «نتیجه مهم این است: طولی که بیشترین گرما را می‌سازد در دو میدان یکی نیست. پس از نتیجه آزمون در یک میدان نمی‌توان درباره میدان دیگر حکم داد، نه از ۳ به ۱٫۵ تسلا و نه از ۱٫۵ به ۳.» Last sentence of the paragraph («بیشتر سازنده‌ها چیزی نگفته‌اند، چون نیازموده‌اند») has no source: delete it or cite one.

**M3** l:18. Now: «ولی این خطر دامنه کوتاهی دارد: در پنج سانتی‌متری تقریباً چیزی نمانده است.» Problem: read as "safe beyond 5 cm". The number holds for a small ball; lesson b shows that a long tool is pulled much earlier, and chapter 26 (g) gives 3 mT, the European action level for projectiles, to 20 cm outside the bore. Corrected: «کشش بر این گوی کوچک با دور شدن تند کم می‌شود: در پنج سانتی‌متری یک‌صدم وزن آن است. این فاصله مرز ایمن نیست: ابزار دراز در میدان ضعیف‌تری مغناطیده می‌شود و از فاصله دورتری کشیده می‌شود (@sec-ch63-b-shape).»

**M4** f:67, f:74, z:14. The key idea «به حدود سه‌دهم حد قلب می‌رسد» stands without the condition that decides it. With the formula printed in the only guide that was read, the hard stop EXCEEDS the limit (96 against 85). The box says so, the key idea and the summary do not. Corrected key idea: «در مدل ما، برای یک محور و با رابطه بدون ریشه، $dB/dt$ توقف سخت ۱٫۵ برابر آستانه میانگین عصب و حدود سه‌دهم حد قلب است. متن استاندارد باید این رابطه را تأیید کند؛ تا آن زمان این نتیجه برای طراحی کافی نیست.» Table z:14: «نقل‌شده؛ دو چاپ متفاوت دارد؛ بدون ایمپلنت».

**M5** f:63, f:74. Now: «این نتیجه به شعاع حساس نیست … اگر هر سه محور … ۰٫۴۵». Problem: the largest value (three axes together, which is what happens when the whole amplifier stops) is the last clause of a paragraph whose first sentence is reassuring, and it is missing in the key idea. Begin the paragraph: «بدترین حالت این طرح قطع هم‌زمان هر سه محور است: $dB/dt$ به ۱۶۱ تسلا بر ثانیه، یعنی ۰٫۴۵ حد قلب، می‌رسد. برای یک محور، …»

**M6** j:51, z:5. Now: «کمتر از زمان واکنش انسان به یک چراغ». Problem: 0.21 s is the mean of 1469 volunteers; many people are faster than 0.18 s. The point is that pressing a key is not yet an escape. Corrected: «این زمان کمتر از میانگین زمان لازم برای فشردن یک دکمه پس از روشن شدن چراغ است، و کنار رفتن یا هشدار دادن بسیار بیشتر طول می‌کشد.»

**M7** j:43. Now: «زمان به‌اندازه‌ای کوتاه است که این جزئیات نتیجه را عوض نمی‌کند». Problem: asserted, not tested (closed ends, valve, places off the axis). Corrected: «این جزئیات را حساب نکرده‌ایم و عددها با آن‌ها عوض می‌شود. نتیجه به عدد دقیق وابسته نیست: حتی اگر زمان دو برابر شود، برای کنار رفتن یا هشدار دادن کافی نیست.»

**M8** e, table `limits`. The time over which SAR is averaged is missing, and so is the kind of transmit coil; chapter 37 has both. The row of temperatures «38، 39، 40» must be matched by counting. Corrected caption, added: «مقدارهای SAR میانگین ۶ دقیقه برای سیم‌پیچ فرستنده حجمی‌اند. این حدها برای بیمارند، نه برای کارکنان یا همراه.» Three rows: «دمای موضعی سر» 38, «تنه» 39, «دست و پا» 40.

**M9** d, last subsection. Now: «ICNIRP برای کارکنان مقدار کل تغییر میدان را می‌سنجد و آن را کمتر از ۲ تسلا می‌خواهد. از این حد، کارکنان آموزش‌دیده‌ای که حرکت خود را کنترل می‌کنند می‌توانند بگذرند.» Problem: a change over which time? (From memory: any 3 s. Check.) The second sentence is a permission. Corrected: «… ICNIRP برای کارکنان، تغییر میدان در هر بازه [۳ ثانیه‌ای] را می‌سنجد و می‌خواهد کمتر از ۲ تسلا باشد. این سند برای کار کنترل‌شده کارکنان آموزش‌دیده شرط‌های جداگانه‌ای دارد؛ آن را باید مسئول ایمنی محل تعیین کند، نه خود شخص.»

**M10** g, table `sound`, rows 1 and 2. Now: source «ICNIRP (۲۰۰۴)». Chapter 30 (i) and the facts file give 80 and 85 dB(A) as advice of the British guide. One of the two chapters names the wrong owner. Check in the guide, then the same words in both. Also: 85 is met, not undercut, by the example (115 − 30 = 85), and chapter 30 allows an error of 10 dB. Add after the example: «این حساب نشان نمی‌دهد که محافظ کافی است: ۸۵ درست روی مرز است و تراز ۱۱۵ خود محاسبه‌ای با خطای بزرگ است.»

**M11** g:7, g:9, g:55, n:43. Now: «مقدار ۸۵ dB(A) در ۸ ساعت»، «همان مقدار»، «مقدار کدام بیشتر است؟» Problem: a dose is meant, but «مقدار ۸۵ dB(A)» reads as the level. Corrected: define once: «حاصل‌ضرب شدت صدا در زمان را **مواجهه با صدا** ([noise exposure]{.ltr}) می‌نامیم» (chapter 30 already has «مواجهه روزانه»). Then: «مواجهه ۸ ساعت با تراز ۸۵ dB(A) را مبنا بگیرید. با تراز ۹۹ همین مواجهه در ۱۹ دقیقه و با ۱۱۵ در نیم دقیقه به دست می‌آید. این زمان‌ها مدت مجاز نیستند.» Heading: «تراز و مواجهه».

**M12** k:9, table `contrast` (row «بارداری»), z:72. Now: «نسبت خطر مرده‌زایی یا مرگ نوزاد ۱٫۶۸ بود». Problem: «خطر» is the source of harm (table of volume 9). A ratio of probabilities is meant; in the contrast row the comparison group is missing, so "7 of 397" has no base. Corrected: «احتمال مرده‌زایی یا مرگ نوزاد در این گروه، پس از تصحیح برای تفاوت دو گروه، ۱٫۶۸ برابر گروه بدون MRI برآورد شد؛ بازه ۹۵ درصد از ۰٫۹۷ تا ۲٫۹۰ برابر است.» Contrast row: «در ۳۹۷ بارداری با گادولینیوم، ۷ مرده‌زایی یا مرگ نوزاد ثبت شد. احتمال، در مقایسه با بارداری‌های بدون MRI، ۳٫۷۰ برابر برآورد شد (بازه ۱٫۵۵ تا ۸٫۸۵).» Check "adjusted" in the abstract.

**M13** e:34, key idea. Now: «گذشتن از آن شرط‌های سخت‌تری می‌آورد». Problem: read as "every limit may be passed under stricter conditions"; f:31 says that the heart limit may never be passed, and the First Level limit neither. Corrected: «حد، کمیتی معین را برای گروهی معین و با فرض‌هایی معین محدود می‌کند. کمتر بودن از حد، نبود آسیب را ثابت نمی‌کند. هر عدد را با حالت کاری، بخش بدن، مدت میانگین‌گیری، سند و سال آن بخوانید.»

**M14** h:17, key idea h:57, glossary "MR conditional". Now: «نامعلوم، نه ایمن است و نه ناایمن»؛ «نه «خطرناک» و نه «ایمن»». Problem: "neither A nor B" asserts that both are false and tells nobody what to do. Corrected key idea: «[MR Conditional]{.ltr} جمله‌ای شرطی است: ایمنی فقط وقتی نشان داده شده که همه شرط‌ها با هم برقرار باشند. اگر یک شرط برقرار نباشد یا نوع ایمپلنت معلوم نباشد، برچسب چیزی را نشان نمی‌دهد و تا تصمیم گروه مسئول نباید وارد شد.»

**M15** i:1, i:18, i:22, i:45. Now: «هر مانع چه چیزی را می‌گیرد؟»، «مانع‌ها و کوری آن‌ها»، «به نوعی دیگر کور است». Problem: «می‌گیرد» is "takes, receives, catches"; «کور» is a nickname in a heading and a key idea, and a word for people. Corrected: heading «هر مانع جلوی کدام خطا را می‌گیرد؟»; subheading «آنچه هر مانع آشکار نمی‌کند»; columns «چه خطایی را آشکار می‌کند»، «چه چیزی را آشکار نمی‌کند»; key idea «هر مانع بعضی خطاها را آشکار می‌کند و بعضی را نه. چند مانع وقتی ارزش دارند که نوع خطای آن‌ها متفاوت باشد، و همه باید پیش از در ناحیه ۴ انجام شده باشند.»

**M16** Persons. d:47 and z:65 «شخصی گیج» (also "a stupid person"), d:21 «کسی که گیج است» → «شخصی که سرگیجه دارد». z:72 «تصمیم زیر نادانی است» → «تصمیم در نبود دانش کافی است». g:44 «کودک، نوزاد و بیمار بیهوش نمی‌توانند بگویند» (many children can) → «نوزاد، کودک خردسال و بیمار بیهوش شاید نتوانند خبر دهند که محافظ افتاده است». k:31 «بیمار بیهوش شکایت نمی‌کند» → «بیمار بیهوش نمی‌تواند خبر دهد».

**M17** d, last subsection. Now: «بیمار یک بار وارد می‌شود و سودی می‌برد.» Problem: a promise of benefit; many patients come repeatedly. Corrected: «برای بیمار، پزشک سود تصویر را در برابر ریسک آن می‌سنجد. کارکنان از این تصویر سودی نمی‌برند و بارها وارد اتاق می‌شوند.»

**M18** l:38 with z:73. Now: «کسی با ضربان‌ساز می‌خواهد از کنار میز بگذرد. از این جدول می‌توان پاسخ داد؟» — «نه؛ این جدول درباره کشش فولاد است.» Problem: the rule of chapter 26 (g) is missing: a person with an electronic implant must not enter the workshop. Corrected answer: «(۳) نه؛ این جدول درباره کشش بر فولاد است. قاعده @sec-ch26 برقرار است: کسی که ضربان‌ساز یا ایمپلنت الکترونیکی دیگری دارد نباید وارد کارگاه شود.»

**M19** i:16. Now: «این خط برای ضربان‌سازها و دستگاه‌های مشابه است.»؛ «در کنار آن به ۲٫۶ متر». Problem: reads as if beyond the line they were permitted. «در کنار آن» (of the axis? of the magnet?) has no direction. Corrected: «فاصله خط ۰٫۹ میلی‌تسلا از مرکز آهنربای کاغذی ما روی محور ۴٫۲ متر و در صفحه میانی ۲٫۶ متر است (@sec-ch22). این مرز از روی تحمل ضربان‌سازها و دستگاه‌های مشابه انتخاب شده است؛ بیرون بودن از آن، ایمن بودن یک ایمپلنت معین را نشان نمی‌دهد.»

**M20** a:60, l:3, b:19, z:85. Undefined operations: «بیش از چهل بار کمتر», «شصت برابر ضعیف‌تر», «سه برابر سخت‌تر مغناطیده شود». Corrected: a:60 «در ۲٫۵ متری، نسبت کشش به وزن برای گوی کمتر از یک‌چهلم همین نسبت برای کپسول است. آیا تفاوت جرم می‌تواند علت باشد؟»؛ l:3 «میدان مرکز آهنربای رومیزی گروه یک‌شصتم ۳ تسلاست. هادی می‌گوید: «پس خطرش هم یک‌شصتم است.»»؛ b:19 «اگر شیب آغاز منحنی مغناطش فولاد یک‌سوم شود، …»؛ z:85 «کشش بر میله ۱۹ برابر کشش بر قرص است».

**M21** c:29. Now: «اگر سینی را نگه دارید، نیرو صفر می‌شود. … این جسم پرتاب نمی‌شود». Problem: «نگه دارید» is "hold" (one always holds it); the second is a promise. Corrected: «اگر سینی را بی‌حرکت نگه دارید، این نیرو صفر می‌شود. … میدان ایستا چنین سینی‌ای را به سوی آهنربا پرتاب نمی‌کند، ولی «بی‌نیرو» هم نیست. دسته یا پیچ فولادی آن حساب دیگری دارد.»

**M22** f:61 against chapter 31 (i:17). Here the hard stop is 1.54 times the mean threshold, there 1.7 times. Both are right (rate of the field; electric field in the body model), but the reader sees two numbers for one event. Add: «(@sec-ch31 همین رویداد را با میدان الکتریکی مدل بدن سنجید و ۱٫۷ به دست آورد.)» In the same line «فاصله آن تا حد قلب حدود چهار برابر است» → «حد قلب حدود چهار برابر $dB/dt$ توقف سخت است».

**M23** e:30, i:39 against chapter 37 (i:3). Chapter 37: burns are 55 per cent of the American reports of 2008 to 2017; here «گرمایی» 59 per cent of the same years. Add in i:39: «این شمارش و شمارش @sec-ch37 دسته‌بندی متفاوتی دارند.» Also name the whole: «از این ۱۵۴۸ گزارش، ۵۹ درصد …؛ بقیه در دسته‌های دیگرند».

## UNCLEAR

**U1** «غربالگری» (i:10), «ایمپلنت» (m:29) and «پرتابه» (i:39) are used without a meaning. In everyday Persian «ایمپلنت» is a dental implant. In h:3: «**ایمپلنت** ([implant]{.ltr}) هر وسیله‌ای است که در بدن کاشته شده باشد، از پیچ استخوان تا ضربان‌ساز؛ نه فقط کاشت دندان.» In i:10: «**غربالگری** ([screening]{.ltr})، یعنی یافتن جسم، ایمپلنت یا وضعیتی که ورود را خطرناک می‌کند، پیش از ورود». In a:49: «جسمی که میدان آن را به سوی آهنربا پرتاب کند **پرتابه** ([projectile]{.ltr}) نام دارد.»
**U2** a:26, table `pull`, `answer`, `bench`, figure `axis`. «کشش بطری بر وزن» is read "the pull of the bottle on the weight". → name $a_w$ in the text, «**نسبت کشش به وزن**», and use it in all headers: «نسبت کشش به وزن، کپسول»، «نسبت کشش به وزن، گوی». In sentences «کشش بر کپسول», not «کشش بطری». At the first use (m:5): «نیروی کشش آهنربا بر کپسول».
**U3** a:53 «فولاد اشباع‌شده فقط شیب را می‌بیند» (nickname in a key idea; also e:25 «حد فقط همان کمیت را می‌بیند», c:58 «سینی … نیرو حس کرد»). → «نسبت کشش به وزن برای فولاد اشباع‌شده فقط به شیب بستگی دارد»؛ «حد فقط درباره همان کمیت است»؛ «بر سینی رسانا در حرکت نیرو وارد شد».
**U4** b:1 «چرا بطری زودتر از گوی کشیده می‌شود؟» and f:74 «عصب بسیار زودتر تحریک می‌شود»: «زودتر» is earlier in time. → «چرا کپسول از فاصله دورتری کشیده می‌شود؟»؛ «عصب با تغییر بسیار ضعیف‌تری تحریک می‌شود».
**U5** a:18, b:11 «سهم خود فولاد در میدان», «سهم فولاد $J=B/N$»: a share of what? The term exists (chapter 26). → «**قطبش مغناطیسی** فولاد، $J$، در اشباع به حدود ۲٫۱۵ تسلا می‌رسد (@sec-ch26)». In z:85 «مغناطش قرص … تسلا» → «قطبش قرص».
**U6** b:22 to b:28: the verb «است» stands after the displayed equation and is lost (print p13); «مگر آنکه مغناطش از محور میله جدا شود» is not understood. → «پس از اشباع، گشتاور نیرو از مقدار معینی بیشتر نمی‌شود، هر قدر هم میدان قوی شود. این مقدار تقریباً چنین است:»
**U7** a:47 caption «در هر نیم متر چند برابر می‌شود»: no direction, no number. → «در این بازه، با هر نیم متر نزدیک شدن، کشش بر کپسول شش تا هفت برابر می‌شود.»
**U8** e:18 «کل آزمایش در حالت بالاتر است» («آزمایش» is a test or an experiment; also n:35, z:47) → «تصویربرداری». e:18, f:61, f:67, f:74 «از حد/آستانه می‌گذرد» → «بیشتر است از» (standing rule).
**U9** f:33 «شعاعی که نامعلوم بود» (riddle) → «شعاع مؤثر برای حد قلب». j:1 «چقدر وقت هست؟» → «زمان رسیدن کپسول به دهانه تونل». j:27 «زمان انسان» → «زمان واکنش انسان». g:1 «چرا ۲۵ و ۲۰ دسی‌بل ۴۵ نمی‌شود؟» → «دو محافظ گوش با هم: چرا ۲۵ و ۲۰ دسی‌بل ۴۵ نمی‌شود؟». k:1 → «درس تکمیلی: بارداری، نوزاد، بیهوشی و عامل کنتراست». e:28 «گرمایش و سوختگی در یک بند» → «گرم شدن بدن و سوختگی موضعی».
**U10** j:47 «پشت در، مانعی نیست که از انسان سریع‌تر باشد» (a barrier faster than a person?) → «پس از ورود جسم، هیچ واکنش انسانی به اندازه کافی سریع نیست. تنها مانع مؤثر این است که جسم وارد نشود.» «نواحی» → «ناحیه‌ها».
**U11** g: «گوش‌گیر» and «روگوشی»; chapter 30: «توپی» and «گوشی». One pair for the book; «گوش‌گیر» and «روگوشی» are clearer («گوشی» is a telephone): change chapter 30. g:48 «ضعیف‌ترین مانع» («مانع» belongs to lesson i) → «صدا از هر دو راه به گوش درونی می‌رسد؛ راهی که صدا را کمتر ضعیف می‌کند تعیین‌کننده است.»
**U12** h:33 «میانگین مؤثر میدان RF» → «مقدار مؤثر» (chapters 14, 37), and say over which time: «در بازه ده‌ثانیه‌ای که بیشترین مقدار را دارد» (facts file, section 4). h:26 «$S$»: fine.
**U13** z:16 «برچسب مشروط» → «برچسب دارای شرط MR». h:9 to h:13: good; the English name stands first. Keep.
**U14** «رادیولوژیست مسئول» (m:17), «پزشک مسئول» (h, k), «پزشک مسئول MR» (h:53), «مسئول پزشکی» (z:89); «متخصص ایمنی MR» beside «مسئول ایمنی» of six other chapters. → «پزشک مسئول MR» and «متخصص ایمنی MR», each explained once in h:53.
**U15** Clauses without a verb: c:19 «سه درصد وزن.» → «یعنی سه درصد وزن.»؛ d:13 «راه رفتن با یک متر بر ثانیه ۴٫۵ تسلا بر ثانیه.» → «… ۴٫۵ تسلا بر ثانیه می‌سازد.»؛ e:26 «بدنی بدون ایمپلنت، …» → «فرض شده است که …»؛ k:31 «تعویق تا یافتن اطلاعات را» → «راهنمای بریتانیا توصیه می‌کند تصویر غیرفوری تا یافتن این اطلاعات به تعویق افتد.»؛ z:71 «(۲) هیچ.» → «(۲) تغییری نمی‌کند.»
**U16** i:35 «چند مانع مستقل احتمال را در هم ضرب می‌کنند» → «اگر خطای مانع‌ها مستقل باشد، احتمال گذشتن از همه برابر است با حاصل‌ضرب احتمال خطای هر کدام». «علت مشترک اغلب انسانی است» has no source → «ممکن است … باشد».
**U17** z:158 «سقوط» (the bottle moves horizontally; also label `fall`) → «حرکت کپسول به سوی آهنربا». m:35 «دستگاه رومیزی … که هرگز برای انسان به کار نمی‌رود» describes → «که نباید برای تصویربرداری از انسان به کار رود». c:55 answer z:64(3): add «هر حسی از این نوع را باید بی‌درنگ به کارکنان گفت؛ علت آن را گروه مسئول بررسی می‌کند.»

## WISH

**S1** Fear of closed spaces and tattoos are missing, though many readers will look for them. For lesson k, two sentences each, only after opening the guide (check): «**ترس از فضای بسته:** بعضی افراد درون تونل دچار ترس شدید می‌شوند. این واکنش شناخته‌شده است و کوتاهی شخص نیست؛ باید پیش از ورود درباره آن پرسید و بیمار باید بتواند در هر لحظه کارکنان را خبر کند.» «**خالکوبی:** بعضی رنگ‌ها ممکن است گرم شوند. بیمار باید پیش از تصویربرداری آن را بگوید و هر احساس گرما را فوراً خبر دهد (@sec-ch37).»
**S2** l:3 Maryam pulls a spanner off the cubes with both hands, in a chapter that asks for the opposite habit. Let it be reported, not done: «مریم یادآوری می‌کند که در کارگاه، آچار فولادی را از این آهنربا دور نگه می‌دارند، و دلیل آن را حساب می‌کند.»
**S3** m:17, warning box: the best sentence of the chapter. «هیچ عددی در این فصل اجازه نیست» → «هیچ عددی در این فصل مجوز نیست» (word of chapters 29, 31, 34).

## Terms (chapter 63), to be added to the table of volume 9

| Concept | Write | Never |
|---|---|---|
| gas cylinder | کپسول | بطری |
| translational force of the magnet | کشش (بر جسم)؛ نسبت کشش به وزن | «کشش جسم»؛ «کشش … بر وزن» |
| projectile; to be thrown | پرتابه؛ پرتاب شدن | |
| spatial field gradient | شیب مکانی میدان | «گرادیان» alone; chapter 53 has «شیب میدان», acceptable after one mention |
| screening | غربالگری؛ شخص غربالگری‌شده | «غربال‌شده» |
| zone | ناحیه ۱ تا ۴ | «منطقه» (old text of 66) |
| hazard zone of the static field | ناحیه خطر میدان ایستا (chapter 20) | not a synonym of zone 3 |
| MR Conditional | دارای شرط MR | مشروط |
| body gets warm / tissue damage | گرم شدن / سوختگی | «گرمایش» only as the name of the subject |
| noise exposure | مواجهه با صدا | مقدار |
| ratio of probabilities | نسبت احتمال … | نسبت خطر |
| emergency magnet button | دکمه خاموش کردن اضطراری میدان | دکمه تخلیه |
| earplugs / earmuffs | گوش‌گیر / روگوشی | توپی / گوشی |

«مجاز» does not occur as a verdict: good. «ایمن» occurs only in quotation or denial: good.

## Glossary

- MR conditional: «بیرون از آن شرط‌ها خطر دارد» contradicts the lesson → «وسیله‌ای که ایمنی آن در محیط MR فقط با شرط‌های نوشته‌شده سازنده نشان داده شده است؛ بیرون از آن شرط‌ها چیزی نشان داده نشده است.»
- MR Safe: fa is a definition, not a name, but it prevents the promise «ایمن»: keep.
- projectile field (row 266, «گرادیان فضایی»): delete; replaced by "spatial field gradient". New: projectile, «پرتابه», «جسمی که میدان ایستا آن را به سوی آهنربا پرتاب می‌کند.», 63.
- NSF: «سخت‌شدگی» (glossary), «سفت‌شدگی» (text): one word, «سفت‌شدگی». "با … پیوند دارد" is good.
- New: implant «ایمپلنت»; screening «غربالگری»; noise exposure «مواجهه با صدا»; MR zones «ناحیه‌های چهارگانه MR». All with first_chapter 63, texts as in U1 and M11.
- strength-duration curve: the axis of `strength` shows a rate of change of the field; add to the note «محرک می‌تواند میدان الکتریکی یا آهنگ تغییر میدان باشد».

## Print (page = number of the image)

- p10: @eq-ch63-saturated has English words «pull / weight» inside a Persian lesson. With U2: only $a_w$, defined in the sentence before.
- p12: figure `axis` alone on a page, half empty; the text that explains it is on p11. p32: two thirds of the page empty before table `contrast`. That table has cells of five lines with citations inside; five short paragraphs with bold beginnings would be read more easily.
- p31: headers «کشش بر وزن، 2.5 m» break into three lines. Use a common header «نسبت کشش به وزن در …» with narrower columns. The dash in the last column is not explained: «حساب نشده».
- p25, table `conditions`: last cell of the column «درس» is empty: write «این درس».
- p28, figure `zones`: caption «مانع‌ها پیش از پیکان سرخ‌اند», but one dashed arrow points AT the red arrow. → «چهار ناحیه، از راست به چپ. همه مانع‌ها باید پیش از ورود به ناحیه ۴ انجام شده باشند.»
- p26, figure `map3`: label «شرط برچسب نمونه», text «برچسبی خیالی»: use «شرط برچسب خیالی». Units: the curves «$35$ cm» need «از محور».
- p29: «میان ۲۰۰۸ تا ۲۰۱۷، ۱۵۶۸ گزارش»: two numbers meet. → «در سال‌های ۲۰۰۸ تا ۲۰۱۷ تعداد ۱۵۶۸ گزارش …».
- p36/p37: summary table split over two pages; cell «بهتر $+\,5$ dB» → «عدد محافظ بهتر، به‌علاوه ۵ دسی‌بل».
- p38: «(۱) ۴۴.»، «1. ۱۱.»: bare numbers. → «(۱) ۴۴ برابر وزن.»؛ «پاسخ: ۱۱ برابر وزنش.»
- p09: the warning box is whole and stands before the first lesson: good. Captions: «راست به چپ» → «راست: … وسط: … چپ: …» where there are pictures (settled form); for flow drawings «از راست به چپ» is right.

## New recurring faults for all writers

1. The object of an accident has the name used in the news and in the other chapters (کپسول, not بطری).
2. «باردار» is "pregnant": a membrane, a capacitor or a line is never «باردار» in a chapter about patients.
3. A remark that an emergency device is too slow must say when it still has to be used.
4. A distance or time "until it arrives" says which point of the body arrives.
5. A key idea keeps the condition that a «مرز دانش» box has just shown to be decisive.
6. "In the axis the condition holds" is read as permission for organs near the axis.
7. A real death is mentioned only if it is the same case as the one discussed.
8. «شتاب» is acceleration: haste is «عجله».

## For `picture-words.yml`

«پر از \$?[0-9]» → اشباع از؛ «مانع(?:‌ها)?.{0,20}کور» → آشکار نمی‌کند؛ «فقط شیب را می‌بیند|همان کمیت را می‌بیند» → بستگی دارد به؛ «دکمه تخلیه» → دکمه خاموش کردن اضطراری میدان؛ «نسبت خطر» → نسبت احتمال؛ «برچسب مشروط» → دارای شرط MR؛ «غشا.{0,30}باردار» → ولتاژ دو سوی غشا. Run each on the whole book first.

## Not checked

No source was opened (no web): the wording and ownership of all quoted limits, the 3 s of M9, "adjusted" in M12, the guide's text on tattoos and fear of closed spaces. The numbers were not recalculated, except simple ratios and the 167 ms of W6, read from the plot data. The last page of references was not looked at. The web edition was not looked at. I did not read any other review of this chapter.
