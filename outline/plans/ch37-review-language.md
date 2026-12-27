# Chapter 37, language review

Counts: WRONG 12, MISLEADING 27, UNCLEAR 15, WISH 3 (57 rows). Read: every sentence of the 15 files, the words of the 13 `.tex` files, print p08 to p44.
Place = letter of the file in `chapters/37/` and line (`j:25` = `_37-j-answer.qmd`, line 25; `m` = main file; `z` = closing; `n` = examples; `s` = studio). **[S]** = a safety sentence: rule on it first.
The corrected texts already use the terms of the table below.

**Title.** The heading of `m` still says «ایمنی RF، محاسبه SAR و شبیه‌سازی الکترومغناطیسی سیم‌پیچ»; `outline/chapters.yml` already has «ایمنی RF: از توان پالس تا گرم شدن بافت». Neither names openEMS any more. Take the title of `chapters.yml` for both: it is the way of the chapter (watts, SAR, kelvin) and has the form of 27, 29, 36 and 38. The present heading is wrong in its last part: the BODY is simulated, not the coil. Second choice, if SAR must be found by a reader who looks it up: «ایمنی RF: از توان پالس تا SAR و گرم شدن بافت».

## WRONG

**W1 [S]** i:44, j:31. Now: «هر وسیله بدون شرط MR»؛ «وسیله بدون شرط». Problem: "a device without conditions" is what an MR Safe device is: the label with conditions is the MR Conditional one. The row forbids the harmless device and, read the other way, "no condition is written on it" becomes a permission. Corrected i:44: «وسیله پایش و الکترود | هر وسیله‌ای که برچسب [MR Safe]{.ltr} یا [MR Conditional]{.ltr} ندارد، یا شرط‌های برچسب آن برقرار نیست | فقط وسیله برچسب‌دار، و درست با شرط‌های نوشته‌شده سازنده». j:31: «وسیله‌ای که برچسب MR ندارد». (Expert: check the wording against the guideline.)

**W2 [S]** j:32. Now: «میانگین‌ها را در حدشان نگه دارید». Problem: "keep the averages AT their limit". Corrected: «سپس هیچ یک از میانگین‌ها نباید از حد خود بیشتر شود: کل بدن، سر، بخش در معرض میدان؛ هم در ۱۰ ثانیه و هم در ۶ دقیقه.»

**W3 [S]** e:47 (key idea). Now: «تماسی دو در دو سانتی‌متری داغ‌ترین ده گرم را پنج برابر گرم‌تر می‌کند». Problem: five is the ratio of SAR; the rise of temperature is 3.7 times larger (f:55). The key idea says the opposite of the next lesson. Corrected: «در مدل ما، با یک عدد برای کل بدن، تماسی به ابعاد ۲ در ۲ سانتی‌متر بیشترین SAR ده‌گرمی را پنج برابر می‌کند. میانگین کل بدن حالت دست‌ها را نشان نمی‌دهد.»

**W4** m:3. Now: «این عدد نرخ جذب ویژه است: توان رادیوفرکانسی که بدن جذب می‌کند، تقسیم بر جرم **کل بدن**». Problem: the bold definition of the term defines only ONE of its averages; "SAR in ten grams" and the axis of @fig-ch37-chain are then impossible. Corrected: «**نرخ جذب ویژه** ([specific absorption rate, SAR]{.ltr}) توان رادیوفرکانسی جذب‌شده در بخشی از بافت، تقسیم بر جرم همان بخش است. عدد کنسول، SAR **کل بدن** است: توانی که همه بدن جذب می‌کند، تقسیم بر جرم کل بدن.»

**W5** g:49 (key idea). Now: «سهم بدن، جرم و شکل بدن از مدل می‌آید». Problem: the mass is typed in by the staff; g:27 depends on exactly that. Corrected: «دستگاه توان را اندازه می‌گیرد و SAR را حساب می‌کند. وزن را کارکنان وارد می‌کنند، و سهم بدن از مدل یا مقدار ازپیش‌تعیین‌شده سازنده است. حالت دست و پا، کابل فراموش‌شده و تماس پوست در این حساب نیست؛ کسی که بیمار را آماده می‌کند باید آن‌ها را ببیند و برطرف کند.»

**W6** s:52. Now: «پیش از ساخت، گرمای هر درگاه را در فانتومی … اندازه بگیرید». Problem: before it is built there is no port to measure. Corrected: «اگر نمونه‌ای ساخته شود، پیش از هر کاربرد دیگر باید گرم شدن فانتومی با شکل نامتقارن را با دماسنج نوری اندازه گرفت: با درگاه ۱، با درگاه ۲، و با هر دو درگاه در دو فاز مخالف. … اگر نتیجه با مدل نخواند، مدل رد می‌شود. این آزمون هم نمونه را برای انسان مناسب نمی‌کند.»

**W7** b:52 (key idea). Now: «میانگین کوچک‌تر همیشه می‌تواند جایی را پنهان کند که بسیار داغ‌تر است». Problem: "smaller average" is a lower number, or an average over less mass; the second reading is false (it is the LARGE mass that hides). Corrected: «هر حد فقط درباره میانگین خودش است: کل بدن، سر، بخش در معرض میدان. میانگین روی جرم بزرگ می‌تواند جای کوچکی را پنهان کند که SAR آن بسیار بیشتر است.»

**W8** j:44, h:60. Now: «بیمار سومی کنسول را به ۱٫۰ وات بر کیلوگرم می‌رساند»؛ «نه برای بیماری با بدن یا حالت دیگر». Problem: the patient does something to the console; «بیماری» is an illness. Corrected: «در اسکن بیمار سوم، کنسول ۱٫۰ وات بر کیلوگرم نشان می‌دهد، ولی دست او روی ران است. آیا SAR موضعی او از اسکن نخست کمتر است؟»؛ «نه برای یک بیمار با بدن یا حالت دیگر».

**W9** d:51, z:61. Now: «خطا همه جای بدن را به یک نسبت بزرگ می‌کند؛ **شکل** گرما درست است». Problem: the error enlarges the body; and what was tested is a round cylinder at one distance, not the body and not a contact of two cells. Corrected: «در این استوانه، خطا SAR همه نقطه‌ها را تقریباً به یک نسبت بزرگ می‌کند؛ **توزیع** SAR درست است (@fig-ch37-slice). … این آزمون درباره استوانه است. برای تماسی که فقط دو خانه پهنا دارد، چنین آزمونی نداریم.» z:61 (1): «در آزمون استوانه، خطا مقدار را به یک نسبت بزرگ کرد؛ مقیاس کردن به ۲٫۰ چنین خطایی را حذف می‌کند، ولی خطای توزیع را نه.»

**W10** e:35. Now: «عدد به بافت کمی، و به سطح تماس بسیار وابسته است … در همه ردیف‌ها». Problem: «بافت کمی» reads "little tissue"; the value rises from 116 to 177, that is 50 %, not "a little" (only the ratio changes little); the last row has no contact. Corrected: «**نسبت** دو حالت با تغییر بافت کم تغییر می‌کند، ولی خود مقدار با بافت ماهیچه حدود ۵۰ درصد بیشتر می‌شود. سطح تماس هر دو را بسیار تغییر می‌دهد. پس «پنج برابر» ثابت طبیعت نیست. در هر سه مدلی که با تماس حساب شد، عدد کنسول یکی بود و بیشترین SAR ده‌گرمی یکی نبود.»

**W11** f:3. Now: «بافت را وات آسیب نمی‌زند». Problem: «آسیب زدن» takes «به». Corrected: «آنچه به بافت آسیب می‌زند دماست، نه خود عدد وات بر کیلوگرم.»

**W12** h:86. Now: «چیزهایی هستند که در هیچ مدل بدنی نیستند: کابل‌ها». Problem: false; models with cables and implants exist. Corrected: «در مدل بدن ما هیچ کابلی نیست. کابل چه می‌کند؟»

## MISLEADING

**M1 [S]** 24 places, in the opening question, tables, captions and key ideas. Now: «داغ‌ترین ده گرم». Problem: "hottest" is a temperature. The quantity is the largest SAR averaged over 10 g, and f:53 teaches that the two do not go together. The question of the chapter mixes them in one sentence. Corrected: term «بیشترین SAR ده‌گرمی», defined at b:11: «**بیشترین SAR ده‌گرمی** ([peak SAR averaged over 10 g]{.ltr}): SAR را در همه مکعب‌های ده گرمی بافت حساب می‌کنیم و بزرگ‌ترین مقدار را برمی‌گزینیم.» Question (m): «**بیشترین SAR در ده گرم بافت، در اسکن دوم چند برابر اسکن نخست است؟ دمای آن نقطه در ۱۵ دقیقه چند درجه بالا می‌رود؟ و چرا کنسول این اختلاف را نشان نمی‌دهد؟**» Also «داغ‌ترین خانه» (reads "hottest house") → «بیشترین SAR در یک خانه شبکه». «داغ‌ترین نقطه» stays in lesson f only, for temperature.

**M2 [S]** j:25. Now: «با توان نصف، افزایش دما هم نصف می‌شود: ۹ کلوین، از ۳۴ به ۴۳ …». Problem: Hadi asks "may we?" and gets a calculation, no "no"; a tired reader takes a quarter of the power. Corrected, first words: «نیلوفر می‌گوید: «نه. با هیچ توانی اسکن را با این تماس آغاز نمی‌کنم.» حساب هم نشان می‌دهد چرا توان کمتر چاره نیست: با توان نصف …» End: «توان باز هم کمتر، همین پرسش را با عددی دیگر تکرار می‌کند؛ اندازه واقعی تماس را کسی نمی‌داند.»

**M3 [S]** f:3, f:51, j:16. Now: «آسیب بافت می‌تواند از ۴۳ درجه سلسیوس آغاز شود»؛ «در حدود ۵ دقیقه به ۴۳ می‌رسد». Problem: 43 reads as the border of safety and 5 minutes as a time allowed. `outline/facts/standards-safety.md` (line 73) has the limits that the guideline gives for local tissue: head 38, trunk 39, limbs 40 °C, in both modes. The chapter does not print them, although it answers in degrees; the armpit of the "good" scan (+5 K) reaches 39 from 34 and 42 from 37. Corrected f:3, add: «۴۳ درجه مرز بی‌خطر بودن نیست. همان راهنما برای دمای موضعی بافت حدهای کمتری می‌نویسد: سر ۳۸، تنه ۳۹ و اندام‌ها ۴۰ درجه سلسیوس [@mhra2026mri].» f:51, add: «این ۵ دقیقه مهلت نیست: مدل ما لایه پوست ندارد، و در شبیه‌سازی دیگری نقطه تماس پس از حدود یک دقیقه به ۵۲ درجه سلسیوس رسید [@tang2021contact].» j:21, last sentence: «… ۵ کلوین گرم شد؛ از ۳۴ درجه سلسیوس به ۳۹، یعنی خود حد دمای تنه.»

**M4 [S]** b:37. Now: «دستگاه به کاربر خبر می‌دهد، ولی اسکن را قطع نمی‌کند. با ۲ وات بر کیلوگرم، این مقدار یک ساعت است.» Problem: read as "one hour is allowed" and "the message does not matter". Corrected: «… دستگاه به کاربر خبر می‌دهد. خود دستگاه اسکن را قطع نمی‌کند؛ پس تصمیم با کارکنان است و خبر را نباید نادیده گرفت. SAR ثابت ۲ وات بر کیلوگرم پس از یک ساعت به این مقدار می‌رسد. این یک ساعت مدت مجاز نیست.»

**M5 [S]** f:13. Now: «به همین سبب ۱۰ ثانیه با دو برابر حد، بافت را چندان گرم نمی‌کند: ۰٫۰۱۲ کلوین. آنچه اهمیت دارد دقیقه‌هاست.» Problem: true for the whole-body mean only. At the contact of the model the same ten seconds give $232\times10/3421=0.7$ kelvin, sixty times more. Corrected: «ده ثانیه با ۴ وات بر کیلوگرم **میانگین** بدن را فقط $4\times10/3421=0.012$ کلوین گرم می‌کند. در نقطه تماس مدل، همان ده ثانیه حدود ۰٫۷ کلوین است. پس این حساب درباره میانگین بدن است، نه نقطه تماس.»

**M6 [S]** f:57. Now: «آسیب بافت پس از ۲۵ دقیقه، و بدون تنظیم دما پس از ۴ دقیقه، منتفی نیست»؛ «در بدنی بدون این تنظیم ۶۰». Problem: double negation; reads as "harmless before 25 (or 4) minutes"; 60 without unit. Corrected: «… ۴۲٫۸ درجه سلسیوس شد و در بدنی بدون این تنظیم ۶۰ درجه سلسیوس. به گفته نویسندگان، در چنین اسکنی آسیب بافت پس از ۲۵ دقیقه ممکن است، و بدون تنظیم دما پس از ۴ دقیقه [@murbach2014damage]. این‌ها نتیجه یک شبیه‌سازی‌اند و هیچ‌کدام مدت مجاز نیست.»

**M7 [S]** i:13, i:15, i:56 (key idea), i:63. Now: «اگر سر سیم به پوست برسد …»؛ «سری که به پوست می‌رسد می‌سوزاند». Problem: a tired reader concludes that an insulated cable, or one that does not touch, is harmless; i:33 (insulated wire also resonates) does not repair it. Corrected key idea: «رسانای دراز نزدیک طول تشدید، میدان الکتریکی را در دو انتهای خود متمرکز می‌کند. بافتی که با انتهای آن تماس دارد یا نزدیک آن است ممکن است بسوزد. طول تشدید به محیط وابسته است؛ پس نه از طول کابل، نه از روکش آن و نه از یک آزمون موفق نمی‌توان نتیجه گرفت که خطری نیست.»

**M8 [S]** i:33. Now: «کوتاه کردن یا جابه‌جا کردن کابل روش ایمن‌سازی نیست.» Problem: table i:43, ten lines below, asks exactly for moving the cable away from the body. Corrected: «کوتاه کردن کابل، یا عوض کردن مسیر آن برای دور شدن از تشدید، روش ایمن‌سازی نیست. کابل باید همان گونه چیده شود که سازنده آن نوشته است: بدون حلقه و با فاصله از پوست.»

**M9 [S]** i:45. Now: «گرما یا سوزن‌سوزن موضعی | صبر کردن تا پایان اسکن | بیمار از پیش بداند که باید فوری خبر دهد». Problem: it does not say what the TECHNICIAN does when the report comes. Corrected third cell: «بیمار از پیش بداند که باید فوری خبر دهد؛ با خبر او اسکن باید فوری متوقف و محل بررسی شود». (Expert: is this in the guideline? If not, print it as our sentence below the table.) i:41, second cell, omits the contact of the chapter: «تماس دست با ران یا تنه، دست با دست، ران با ران، ساق با ساق».

**M10 [S]** i:50 heading. Now: «بیمار همیشه خبر نمی‌دهد». Problem: reads "the patient never reports". Corrected: «شکایت نکردن بیمار، نبودن سوختگی را نشان نمی‌دهد». Text, end: «پس نبود شکایت نباید دلیل ادامه دادن یا درستی چیدمان شمرده شود.»

**M11 [S]** j:27 to j:35. Now: «این ترتیب عمومی است: ۱. نخست علت موضعی را بردارید …»؛ «آن را از میان می‌برد». Problem: the chapter says that it is no clinical instruction (m:29) and then prints three imperatives as a general procedure without a word that they are not enough; it stays open whether the scan then starts. Corrected: «ترتیب فکر کردن در این فصل چنین است؛ دستورعمل کار نیست و کامل هم نیست: …». After item 3: «برآورده شدن هر سه بند هم بی‌خطر بودن اسکن را ثابت نمی‌کند.» j:27, end: «تماس را **حساب نمی‌کند**؛ آن را برطرف می‌کند. آغاز اسکن سپس تابع دستورعمل بخش است.»

**M12 [S]** j:39 (key idea). Now: «عدد کنسول گرم شدن کل بدن را محدود می‌کند … سوختگی موضعی را محدود نمی‌کند. تماس و کابل باید پیش از اسکن برطرف شوند». Problem: a number limits nothing; an ECG cable is not removed. Corrected: «پایش SAR کل بدن گرم شدن کل بدن را محدود می‌کند و برای همین کار لازم است، ولی از سوختگی موضعی جلوگیری نمی‌کند. تماس پوست با پوست و کابل اضافی باید پیش از اسکن برطرف شوند، و کابل لازم باید طبق دستور سازنده چیده شود. توان کمتر جای این کار را نمی‌گیرد.»

**M13 [S]** s:75. Now: «اگر اندازه‌گیری فانتوم با $\mathbf Q$ مدل نخواند، به راندن ربعی با $T_R$ دست‌کم ۶٫۰ ثانیه برمی‌گردیم.» Problem: 6.0 s comes from the same model that has just failed, and s:69 says that quadrature needs 16.6 kW with the lower efficiency. Corrected: «اگر اندازه‌گیری فانتوم با $\mathbf Q$ مدل نخواند، هیچ راندنی را به کار نمی‌بریم تا مدل اصلاح شود؛ $T_R$ جدول هم از همان مدل است.»

**M14 [S]** s:7 to s:14. Now: «راندن پیش‌فرض شکم»؛ «پروتکل هدف، شکم …». Problem: "driving of the belly"; a default for people, while only the last lines say "not for people". Corrected: «فرض کنید گروه باید **روی کاغذ** تصمیم بگیرد که راندن پیش‌فرض برای تصویر شکم چه باشد. هیچ نتیجه این تمرین مجوز به کار بردن روی انسان نیست.» s:77 «پاسخ دیگری که پذیرفتنی است» → «پاسخ‌های دیگری که در این تمرین نمره می‌گیرند».

**M15 [S]** h:12, h:46, s:71. Now: «درگاه ۲ تقریباً هیچ جریانی از تماس نمی‌گذراند»؛ «راندن «فقط درگاه ۲» تماس را در مدل بی‌اثر می‌کند». Problem: reads as an electronic remedy for contact; the condition stands only in the answer of the studio. Corrected h:12, add: «این فقط برای حلقه‌ای است که درست در همین صفحه باشد. بازوی خمیده یا دو ساق روی هم صفحه دیگری دارند؛ پس انتخاب درگاه جای برطرف کردن تماس را نمی‌گیرد.»

**M16 [S]** h:46. Now: ««توان کمتر همیشه گرمای موضعی کمتر است» نادرست است». Problem: with an unchanged drive it is true. Corrected: «با یک راندن ثابت، توان کمتر SAR موضعی را به همان نسبت کم می‌کند. ولی میان دو راندن متفاوت این حکم نادرست است: …». For the same reason h:76: «توان کل **به‌تنهایی** بیشترین SAR ده‌گرمی را تعیین نمی‌کند».

**M17 [S]** h:66. Now: «ضریب ایمنی ۱٫۴ اختلاف میان افراد را می‌پوشاند». Problem: a promise for "persons" from six models. Corrected: «در شبیه‌سازی شش مدل سر در ۷ تسلا، ضریب ۱٫۴ اختلاف میان همان شش مدل را در بر گرفت [@degreef2013intersubject].»

**M18 [S]** g:41 to g:45. Now: «اگر میانگین از حد بیشتر شود … پالس را قطع می‌کند». Problem: describes every scanner and promises; nothing says that this does not stop a contact burn. Corrected: «پایشگر SAR باید سه کار بکند: … اگر میانگین از حد بیشتر شد، یا اگر خود اندازه‌گیری از کار افتاد، پالس را قطع کند.» Add: «چنین پایشگری از سوختگی در تماس یا کابل جلوگیری نمی‌کند.» g:45: «پایشگری که خراب شده است و خرابی خود را نشان نمی‌دهد، از نبودن پایشگر بدتر است، چون به آن اعتماد می‌کنند. نمونه‌ای پژوهشی، با زمان‌سنج نگهبان (@sec-ch38)، ساخته و در آزمایشگاه آزموده شده است.»

**M19 [S]** g:29. Now: «سازنده مقداری محتاطانه از پیش می‌گذارد … دید SAR کل بدن دستگاه تا ۲٫۲ برابر بیش از …». Problem: "cautious" is stated as a fact and withdrawn three lines later; "the whole-body SAR of the device". Corrected: «سازنده مقداری را از پیش تعیین می‌کند که قرار است محتاطانه باشد … SAR کل بدنی که دستگاه **نشان می‌داد** تا ۲٫۲ برابر مقداری بود که پژوهشگران از توان اندازه‌گیری‌شده یافتند».

**M20 [S]** k:19, k:23. Now: «تماس با آن خطر برق‌گرفتگی و سوختگی است»؛ «عایق الکتریکی، … آزموده نشده‌اند». Problem: the first describes and does not forbid; the second reads "once tested, it may be used". Corrected k:19: «هنگام روشن بودن فرستنده، هیچ‌کس نباید به سیم‌پیچ یا خازن‌های آن دست بزند.» k:23, last sentence: «عایق الکتریکی، … آزموده نشده‌اند، و ارزیابی اخلاقی و مجوز وجود ندارد. آزمودن این بخش‌ها در آزمایشگاه گروه هم این حکم را عوض نمی‌کند.»

**M21** Whole chapter (c:37, e:53, f:28, h:1, h:42, s:11 …). Now: «گرما» for W/kg («گرمای تماس ۸۳»، «گرمای ده گرمی»), for energy, and for what is felt; «کم‌گرماست»، «کم‌گرماتر»، «گرم‌تر» for drives. Problem: three quantities, one word, in a chapter whose lesson is that they differ. Corrected rule: W/kg is always «SAR»; watts «توان جذب‌شده»; joules «انرژی جذب‌شده»; kelvins «افزایش دما»; «گرما» only where heat flows (blood, conduction). h:1: «با یک SAR کل بدن، دو SAR موضعی»؛ h:72: «هم می‌توان یکنواختی را بیشتر و SAR موضعی را کمتر کرد، هم هر دو را بیشتر»؛ drive name «کمترین گرما» → «کمترین SAR موضعی».

**M22** b:18 to b:36. Now: header «عادی | کنترل‌شده سطح یک»؛ «حالت عادی»؛ «سطح یک». Chapter 14 and 15 write «حالت کاری عادی» (settled after chapter 15: «حالت عادی» reads "normally"). «حالت کاری» has a glossary row but is never explained here before the table. Corrected b:20, add: «هر دستگاه در یکی از چند **حالت کاری** کار می‌کند؛ هر حالت حدهای خود را دارد.» Header: «حالت کاری عادی | حالت کاری کنترل‌شده سطح یک». Everywhere «حالت کاری عادی»، «حالت کاری سطح یک». b:36, end: «این کاهش به معنای مجاز بودن حالت کاری عادی در هر دمایی نیست.»

**M23** «سر» in a chapter with heads and a head limit: m:23, a:49, i:7, i:13, i:15, i:25, i:56, z:65. Now: «در سر کابل»، «بار در سرها جمع می‌شود»، «گرما در سری پدید می‌آید»، «سیم راست، ۲۲۰ سانتی‌متر، سر سیم». Corrected: always «انتها»: «بار الکتریکی در دو انتهای سیم جمع می‌شود»؛ «سیم راست ۲۲۰ سانتی‌متری، در انتهای سیم»؛ «در دو انتهای سیم‌پیچ». (h:66 «مدل سر» stays.)

**M24** g:13 against m:3, e:14. Now: the protocol of chapter 14 (1.82 µT) gives ۱٫۱ W/kg here and ۲٫۰ there. The reader has both numbers for "the same protocol" and no word about it. Corrected g:13, add: «در مدل بدن این فصل تقریباً همین $B_1$ به ۲٫۰ وات بر کیلوگرم رسید. اختلاف از سهم بدن، جرم و شکل است؛ و این درست همان چیزی است که دستگاه اندازه نمی‌گیرد.» (Expert: is this the whole cause?)

**M25** d:35 against z:166. Now: «مدل ما این مشکل را ندارد: پوشش فلزی سیم‌پیچ خود دیواری واقعی است.» The end of the chapter says that the metal tube of the model is as long as the body, which no real tube is. Corrected: «در سطح مقطع، پوشش فلزی سیم‌پیچ خود دیواری واقعی است. در راستای محور چنین نیست: پوشش مدل از پوشش واقعی درازتر است (@sec-ch37-tools).»

**M26** d:49. Now: «وقتی پوشش را در هر دو حساب ۱۴ سانتی‌متر دور کردیم». Problem: moved BY 14 or to a distance OF 14? (The program: 14 instead of 2.) Corrected: «وقتی در هر دو حساب فاصله سیم‌پیچ تا پوشش را از ۲ به ۱۴ سانتی‌متر رساندیم».

**M27** z:143 against 14/_14-i-sar.qmd:42. Chapter 14 prints 0.7 and 1.3 degrees as the values of the IEC; here the reader is told that the guideline contradicts itself. The fact sheet (line 72) settles it: the TABLE is cited; 0.5 and 1 are the ICNIRP values. Corrected: «برای افزایش دمای کل بدن، جدول راهنما ۰٫۷ و ۱٫۳ درجه را به استاندارد IEC و ۰٫۵ و ۱ درجه را به توصیه ICNIRP نسبت می‌دهد (@sec-ch14).»

## UNCLEAR

**U1** a:10. Heading «میدان مغناطیسی گرم نمی‌کند، میدان الکتریکی گرم می‌کند», read alone, declares $B_1$ harmless. → «گرما از میدان الکتریکی است که $B_1$ القا می‌کند».
**U2** a:49. «پاسخ دقیق در لبه ۰٫۶۹ مقدار …» is the field; for SAR it is the square. Add: «پس SAR لبه حدود نصف ۱۵٫۸ است.» First sentence: «این حساب در سه جا کافی نیست.»
**U3** c:18, c:42, z:9, i:13. «مقاومت این جمع شدن»، «جایی تنگ»، «جای تنگ»، «همان تنگی». → «مقاومت باریک شدن مسیر جریان»؛ key idea: «اگر جریان معینی از سطح مقطع کوچک‌تری بگذرد، SAR آنجا با وارون مربع سطح مقطع متناسب است.»؛ table: «سطح مقطع کوچک».
**U4** c:5, c:7, c:49, h:12, z:64. «مدار»، «مسیر»، «حلقه بازو و تنه»، «مدار جریان» for one thing, beside «حلقه سیم» in i. Chapter 33 has «حلقه بدن». → «**حلقه بدن**» introduced at c:7: «این مسیر بسته را حلقه بدن می‌نامیم.»
**U5** c:36. «این حساب، تماس بزرگ را بی‌خطر نمی‌کند» → «این حساب نشان نمی‌دهد که تماس بزرگ بی‌خطر است». c:31: the text gives 12 W/kg for 16 cm², table e gives 30. Add: «مدل بدن برای همین سطح ۳۰ می‌دهد.» c:33: 0.0087 has no name: «جرم مکعب ۰٫۰۰۸۷ کیلوگرم است».
**U6** d:41. «توان، برنامه به دقیق» is no phrase. → «نسبت توان برنامه به توان دقیق»؛ «نسبت مربع میدان برنامه به مقدار دقیق». The printed 1.21 / 1.21 = 1.01 fails the reader's test: print three decimals or 1.00. d:53 «بیش از اندازه است» → «بیشتر از پاسخ دقیق است».
**U7** d:64, z:50. «همکاری توان … می‌خواهد»: "cooperation". → «یکی از همکاران». z:60 (3) «بازده فرستادن اندازه‌گیری‌شده را به کار ببرید»: the coil is on paper → «این عدد کافی نیست؛ بازده فرستادن باید پس از ساخت اندازه‌گیری شود».
**U8** e:18. «داغ‌ترین ده گرم در هر ستون از جلو به پشت». → «هر نقطه نقشه، بیشترین SAR ده‌گرمی را در راستای جلو به پشت بدن نشان می‌دهد. …». e:41 «بیشترین گرما بیشتر در گردن» → «بیشترین SAR در بیشتر حالت‌ها در گردن». e:43 «گردن … داغ نشد، چون»: was the cause tested by moving the coil? Otherwise «مرکز سیم‌پیچ در مدل ما روی شکم است».
**U9** f:30, f:32, f:53. Headings «و گرما به اطراف می‌رود»، «وات و درجه همیشه هم‌نظر نیستند»; «در طول زیر هم‌اندازه می‌شوند». → «رسانش گرما به بافت اطراف»؛ «نسبت SAR و نسبت افزایش دما برابر نیست»؛ «طولی که در آن اثر خون و رسانش گرما هم‌اندازه است چنین است:».
**U10** g:15 and figure `watts`. «سهم بدن و جرم را به آن می‌دهند»: to what? The arrow from «بدن» to «کنسول» shows a measurement on the body, and «اندازه می‌گیرد»، «نمی‌بیند» have no subject. → «کنسول فقط توان کنار تقویت‌کننده را اندازه می‌گیرد. سهم بدن و جرم به آن داده می‌شود و بقیه حساب است.» Labels: «کنسول اینجا اندازه می‌گیرد: …»؛ «در حساب کنسول نیست: …»؛ last arrow dashed, «محاسبه».
**U11** g:33. «نه توان رفت را تغییری می‌دهد که بتوان شناخت، نه وزن را»; the paragraph begins with a fragment. → «بیشترین SAR ده‌گرمی در این عدد نیست. … تماس دست با ران وزن را تغییر نمی‌دهد و توان را آن قدر کم تغییر می‌دهد که نمی‌توان علت را شناخت: در مدل ما فقط ۲ درصد.» j:17 «هیچ ورودی آن حالت دست را نمی‌داند» → «حالت دست در هیچ یک از ورودی‌های آن نیست».
**U12** h:36, h:42. Columns «کل بدن»، «تماس» without unit, beside a last column with another one. → «SAR کل بدن (وات بر کیلوگرم برای یک آمپر مربع)»، «SAR تماس (همان یکا)»، «SAR تماس (وات بر کیلوگرم)، وقتی کل بدن 2.0 است». s:29: first two columns belong to the main model: «مدل اصلی، بدون تماس».
**U13** h:64. «اگر بپذیریم که نتیجه بیش از واقع باشد، ولی نه بیش از ۵ درصد بزرگ‌ترین مقدار ویژه مدل» → «این ماتریس‌ها SAR را کمی بیشتر از مقدار مدل می‌دهند. اگر این بیش‌برآورد را تا ۵ درصد بزرگ‌ترین مقدار ویژه بپذیریم، …». h:83 «بیمار با تماس را حفظ می‌کنند؟» → «برای بیماری که دستش به ران رسیده هم حد بالا می‌دهند؟» (with «یک بیمار که …»).
**U14** n:5, n:9, n:13. «کدام حد زودتر برقرار نمی‌ماند؟» → «اگر توان زیاد شود، کدام میانگین زودتر به حد خود می‌رسد؟» Title «مکث، تماس را سرد می‌کند؟»: the example is about a large spot in muscle, not a contact → «پس از مکث چقدر از افزایش دما می‌ماند؟». z:69 «کل بدن با ۷۹ درصد زودتر.» has no verb. z:42: heat capacity, conductivity without units.
**U15** z:12. «نقطه بزرگ‌تر از ۱٫۴ سانتی‌متر» → «نقطه بسیار بزرگ‌تر از ۱٫۴ سانتی‌متر». i:27 «دمای سیم مسی» → «افزایش دمای سیم مسی». i:13 «این اندازه کابل‌های پایش بیمار است» → «طول کابل‌هایی مانند کابل نوار قلب از همین مرتبه است» («پایش» is SAR in this chapter); it has no source.

## WISH

**S1** z:141 «فقط خلاصه مقاله خوانده شده است»: goes into the table, in three words («خلاصه مقاله»), as settled after chapter 18.
**S2** g:37 «نگهبانی که قطع می‌کند» → «پایش SAR و قطع پالس» («نگهبان» is only the watchdog timer). d:33 «لبه شبکه»، a:24 «یک عدد» are fine.
**S3** f:42 table and j:5: add one row «دمای آغازین ۳۴، دمای پس از ۱۵ دقیقه (درجه سلسیوس): ۳۹ و ۵۲»; it shows that the first scan is not "the safe one".

## One word each

| Meaning | Write | Not, and why |
|---|---|---|
| SAR | نرخ جذب ویژه، SAR | «گرما» (M21) |
| whole body / partial body / local | SAR کل بدن / SAR بخش در معرض میدان / SAR موضعی | chapter 14 has «بخشی از بدن» in its table: bring it to «بخش در معرض میدان» |
| peak, averaged over 10 g | بیشترین SAR ده‌گرمی | «داغ‌ترین ده گرم» (M1); chapter 33 «بیشترین گرمای نقطه‌ای» is the value at a point, no average: leave, but say so |
| absorbed power / energy | توان جذب‌شده / انرژی جذب‌شده در هر کیلوگرم | no «دز»: the chapter rightly has none (chapters 35 and 38 neither); keep it so, and keep it for thermal dose if 63 needs it |
| temperature rise | افزایش دما (کلوین)؛ دما (درجه سلسیوس) | good in f; not «گرم‌تر» with a factor |
| exposure | در معرض میدان بودن؛ مدت اسکن | not «پرتوگیری» |
| limit / threshold | «حد» = a rule; «آستانه» = where an effect begins | the chapter never uses «آستانه»: right, because 43 °C is no threshold below which nothing happens |
| burn | سوختگی | chapter 33 has once «سوختگی رادیویی»: reads as radiation burn → «سوختگی RF» |
| contact | تماس؛ «نقطه تماس» for the place | «باز کردن تماس» (c:48) → «برطرف کردن تماس» |
| loop through the body | حلقه بدن | U4; wire: «حلقه کابل» |
| phantom | فانتوم | «گوی آزمون» stands once in the book (31, j-sheet) → «فانتوم». Clash with other phantoms: none |
| operating mode | حالت کاری عادی / حالت کاری کنترل‌شده سطح یک | M22 |
| monitor | پایشگر SAR (device), پایش SAR (act) | chapter 38 «پایش توان» is the circuit that measures power: compatible; «ناظر» there is the general word; «زمان‌سنج نگهبان» only the watchdog |
| protective trip | قطع خودکار (amplifier, 35); «قطع پالس» (SAR) | |
| heat conduction | رسانش گرما | «هدایت» here only; chapters 8 and 21 have «رسانش گرما», 35 «هدایت» for current |
| sequence | توالی | «سکانس» 6 times here, once in 33; chapters 12 to 18 and 38 always «توالی» |
| steady state | حالت پایا، دمای پایا | «دمای پایدار» f:67, «نوسان پایدار» d:12, «حالت پایدار» z:99 |
| person in the scanner | بیمار | m:3 to j:44 «بیمار», j:27 «داوطلب»: choose one for the two scans |

## Glossary

- Row 37 **specific absorption rate**: «قید گرمایش» is a riddle → «توان RF جذب‌شده در بخشی از بافت، تقسیم بر جرم همان بخش؛ باید گفت میانگین روی چه جرمی است.»
- **operating mode** has no first_chapter and Latin inside → «هر یک از رده‌های کار دستگاه که حدهای خود را برای SAR و خروجی گرادیان دارد: عادی، کنترل‌شده سطح یک، کنترل‌شده سطح دو.»
- **MR conditional** «ایمپلنت مشروط … ایمن است»: a label of any device, and "safe" is a promise → fa «دارای شرط MR», «وسیله‌ای که فقط با شرط‌های نوشته‌شده سازنده می‌توان آن را به محیط MRI برد؛ بیرون از آن شرط‌ها خطر دارد.» Decide it now: chapters 53, 63 and 66 need it (W1).
- **bioheat equation**: «و هدایت گرما و گرمایی که خون می‌برد» → «گرمای جذب‌شده، رسانش گرما و گرمایی که خون می‌برد». **virtual observation point**: «گرمای موضعی» → «SAR موضعی».

```csv
peak ten-gram SAR,بیشترین SAR ده‌گرمی,,بزرگ‌ترین مقدار SAR در میان همه بخش‌های ده گرمی بافت.,37
whole-body SAR,SAR کل بدن,,توان جذب‌شده در همه بدن تقسیم بر جرم کل بدن؛ جای بیشترین جذب را نشان نمی‌دهد.,37
exposed partial body,بخش در معرض میدان,,بخشی از بدن که ۹۵ درصد توان جذب‌شده را می‌گیرد.,37
body loop,حلقه بدن,,مسیر بسته جریان از اندام‌ها و تنه که با تماس پوست با پوست کامل می‌شود.,33
local transmit coil,سیم‌پیچ فرستنده موضعی,,سیم‌پیچی که کنار یک ناحیه بدن قرار می‌گیرد و خودش می‌فرستد؛ حدهای SAR ده‌گرمی برای آن داده شده‌اند.,37
SAR monitor,پایشگر SAR,,بخشی که SAR را از توان اندازه‌گیری‌شده حساب می‌کند و باید پالس را قطع کند اگر از حد بیشتر شد یا خودش از کار افتاد.,37
```

## Print

(Page numbers are those of the image files, unless «printed» is written.)

- **The split box: yes.** The self-test of lesson h begins at the foot of printed page 27 and its third question stands alone at the top of page 28 (image files p28 and p29). It is the question about contact. About two lines and the frame are missing. Cheapest cure: @fig-ch37-sweep from `width=70%` to `58%` (about two lines) and question 3 on one line (U13). This holds only until the text above changes. Lasting cure: `theme/heading-box.lua` asks for room (`\bookneedspace`) only when a box follows a HEADING; let it do the same before every `callout-tip` of up to four questions and every `callout-warning`, with the height of the box (about 9 lines). The rule after chapter 27 (a warning is not split) then holds by itself.
- p34, n:7: the first two lines of the solution of example 1 are torn apart («$110/70\quad=\quad1.6$»), and so are z:64 and z:69 on p39: set these sums as displays.
- p30, table i:39: the table of the guideline runs rows into each other (two-line cells, no space); it is the table a technician uses. Add space or thin rules.
- p22: the table «تماس، جریان خون …» and the figure name the curves differently («خون ×۳» / «جریان خون سه برابر»): one name.
- p26: the matrix with three displays and the table that uses them stand on two pages; the line «حالا سه راندن را …» ends p26 alone.
- p37/p38: the summary table is broken after four rows.
- p08: the left caption of the scene is on one line, the right one on two.
- `$0.07i$ لگن` (h:26) prints in the right order. Signs, ranges and units are correct everywhere else.

## NEW recurring faults for all writers

1. A superlative of temperature («داغ‌ترین») for the place of the largest POWER. Name the quantity.
2. «بدون شرط» of a device reads "unconditionally safe". Name the label.
3. «در حدشان نگه دارید» = keep AT the limit. «نباید از حد بیشتر شود».
4. A time to reach a damage or a dose ("after 5 minutes", "one hour") is read as time allowed: the next sentence says that it is not.
5. A question «may we …?» about people is answered with «نه» first and with the calculation afterwards.
6. A small number for the whole-body mean stands beside the same number for the worst place.
7. A fallback decision must not rest on the model whose failure triggers it.
8. «همیشه … نمی‌…» in Persian can mean "never": «گاهی … نمی‌…» or rebuild.

## For `picture-words.yml`

«داغ‌ترین ده گرم» → بیشترین SAR ده‌گرمی؛ «داغ‌ترین خانه» → بیشترین SAR در یک خانه شبکه؛ «گرمای ده گرمی» → SAR ده‌گرمی؛ «کم‌گرما» → با SAR کمتر؛ «جای تنگ|جایی تنگ» → سطح مقطع کوچک؛ «وسیله بدون شرط|بدون شرط MR» → وسیله بدون برچسب MR؛ «سر (?:سیم|کابل)» → انتهای سیم؛ «سکانس» → توالی؛ «سوختگی رادیویی» → سوختگی RF؛ «گوی آزمون» → فانتوم؛ «هم‌نظر نیستند» → برابر نیست؛ «هدایت گرما» → رسانش گرما. Run each on the whole book first («سر سیم» may hit «سراسر»).

## Not checked

No source was opened (no web): whether the guideline says what tables b, i and the lists say, in particular W1, M9 and the three local temperatures of M3, which I took from `outline/facts/standards-safety.md`. The physics and the programs, except values compared with `companion/ch37/expected/`: they agree with the text. Chapter 63 is still a first draft: its words were counted, not read. The web edition.
