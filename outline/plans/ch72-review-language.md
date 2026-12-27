# Chapter 72, language review

Counts: WRONG 10, MISLEADING 19, UNCLEAR 23, WISH 4 (56 rows).
Read: every sentence of the source (state 17:37), the words of the 13 figures, the 17 glossary rows, the program output; the print as contact sheets of all pages, with image pages 09, 21, 29, 30, 35, 37 enlarged.
Place = letter of the file in `chapters/72/` and line (`c:41` = `_72-c-shared.qmd`, line 41); `main` = `72-spares-logistics-decommission.qmd`; `z` = closing. "Expert" = the corrected text contains a fact that the expert must confirm. Corrected texts use the tables of 67 to 71, 75 and 76.

## The nine questions in short

1. **Terms.** Very close to the tables. «موجودی», «زمان تحویل», «سفارش آخر», «پایان ساخت», «سرویس‌کار», «سفر», «دفتر تعمیر» are clean; the log has one name everywhere. Departures: «کمبود» is defined as a state and used as a number of hours (M1); «کنار گذاشتن» has three meanings (M2); «قفسه» is a second name of «انبار» (U1); «سرویس مجاز» stands beside «سرویس‌کار مجاز» (M13); «بهره پول» (U9), «پیر می‌شود» (U6), «سال کار» for «سال-دستگاه» (U5), «تکمیلی:» without «درس» (heading table).
2. **Answers given away.** The map and the captions give nothing away. Two sentences do, in lessons a and c (M9), and the heading of e answers the question of its scene.
3. **Opening question.** Word for word the same in opening and summary; all three parts are answered. But "how many hours" has two answers, 1077 and 1040, and the bold one leaves out the way to the machine (M3). The summary row "what is the first part worth" prints the wrong quantity (W6).
4. **Key ideas alone.** Sound: b, c, d, e. False: a (W1), f (W3). A condition or word is missing: g (M11), h (U10), i and k (M12), j (M4).
5. **Probability.** One chance is turned into "often" (W2), one key idea too (W3), one observation is read as a proof (M7). "On average" is missing in the opening of a and in the answer (M3, U2). Percentages without their whole: j:31, j:43, z:13 (U12).
6. **Safety.** The main warnings are good and name who may act. Six places describe where they must forbid or can be read as permission: M12, M13, M14, M15, W8, U14.
7. **Title.** It says what the chapter teaches. Keep it. If a change is wanted, name the store, because half of the lessons are about it: «انبار قطعه یدکی، سفر سرویس‌کار و پایان عمر دستگاه».
8. **Persons.** Professions as in `story.md`, no gendered words, no praise. Not clear: whose machines, purchase and money these are. The text says «هشت دستگاه ما», «خرید ما», «پول ما» (M5).
9. **Glossary.** 13 of 17 rows are sound; the end of this file has the changes and the table for 77.

## WRONG

**W1 (WRONG)** a:39, key idea. Now: «فقط وقتی زمان تحویل و سهم کار همه قطعه‌ها برابر باشد، پرخرابی‌ترین قطعه مهم‌ترین است.» Problem: "only if" is false. The part that fails most can also win when the delivery times differ (fan with 100 instead of 30 hours: 400 against 336). «مهم‌ترین» also ignores the price, which the lesson has just used. a:21 has the correct «اگر». Corrected: «اگر قطعه‌ای در انبار نگه داشته نشود، ساعت‌های انتظار آن در سال به طور میانگین برابر است با حاصل‌ضرب سه عدد: تعداد خرابی در سال، زمان تحویل، و سهمی از کار که متوقف می‌شود. پس قطعه‌ای که بیشتر خراب می‌شود، لزوماً بیشترین انتظار را نمی‌آورد.»

**W2 (WRONG)** d:7. Now: «این احتمال ۳۷ درصد است. پس قطعه‌ای که هر چهار سال یک بار خراب می‌شود هم اغلب چنین دفتری می‌سازد.» Problem: 37 per cent is not «اغلب»; in most cases the log would show at least one failure. Corrected: «برای $d=0.25$ این احتمال ۳۷ درصد است. پس قطعه‌ای هم که به طور میانگین هر چهار سال یک بار خراب می‌شود، در بیش از یک‌سوم موردها چنین دفتری می‌سازد.»

**W3 (WRONG)** f:40, key idea. Now: «خرید به اندازه میانگین تقاضا اغلب کافی نیست». Problem: the lesson itself prints 65 per cent ENOUGH for three boards. For a known rate and means of 1, 2, 3, 6 I get 26, 32, 35, 39 per cent not enough: never "often". Corrected: «در سفارش آخر، همه سال‌های باقی‌مانده جای زمان تحویل را می‌گیرند. خرید به اندازه میانگین تقاضا کم است: حتی با نرخ معلوم، در حدود یک‌سوم موردها کافی نیست. اگر نرخ از چند خرابی به دست آمده باشد، برای همان اطمینان تعداد بیشتری لازم است.»

**W4 (WRONG)** f:30 with table f:21 to f:28. Now: «عددها به هم نزدیک‌اند، پس شرط‌ها تصمیم را تعیین می‌کنند.» Problem: 48, 75 and 80 are not close. And the 75 rests on three adapters, which is the mean demand: the lesson has just shown that this is enough in only 65 per cent. Six adapters make it 90. Corrected caption: «… ۹۰ واحد یعنی ۶۰ واحد هزینه یک‌باره طراحی و آزمون، و شش رابط ۵ واحدی.», table «90», and f:30: «شش برد ارزان‌ترین راه است، ولی شرط آن از همه نامطمئن‌تر است: نرخ از فقط دو خرابی به دست آمده است.» The ledger and the program (`adapter 60 + 3 x 5`) follow.

**W5 (WRONG)** f:32 against j. Now: «پول این سفارش از ۴۵ واحد انبار جداست. ولی یک برد از همین سفارش برای قفسه امسال کافی است.» Problem: if so, the board must not be bought again with the 45 units, but the answer buys it (8 units). And if the maker stops, the delivery time of 672 hours, on which its 330 hours rest, no longer exists. The reader who takes f literally gets another purchase. Corrected, simplest: «این نامه مسئله‌ای جداگانه است و در خرید ۴۵ واحدی نیامده است: آنجا فرض می‌کنیم برد هنوز ساخته می‌شود و پس از ۶۷۲ ساعت می‌رسد. اگر مرکزها سفارش آخر را بدهند، یکی از همان بردها در انبار است و ۸ واحد پول برد آزاد می‌شود.» f:3 then begins: «فرض کنید نامه‌ای از سازنده برسد: …»

**W6 (WRONG)** z:9, summary table. Now: «قطعه اول چقدر می‌ارزد؟ … برد: $336$ ساعت». Problem: 336 is the waiting WITHOUT a part ($H_0$). The first board saves 330 (figure `answer`, d:13). Corrected row: «بدون قطعه چند ساعت انتظار؟ | خرابی در سال، ضرب در زمان تحویل و سهم کار متوقف‌شده | برد: $336$ ساعت؛ نخستین برد $330$ ساعت آن را حذف می‌کند».

**W7 (WRONG)** e:39. Now: «قطعه خرابی که از دستگاه بیرون آمده است هرگز به قفسه سالم‌ها برنمی‌گردد.» Problem: contradicts lesson c and the glossary: a repairable part "is repaired and returns to the store". Corrected: «قطعه‌ای که خراب از دستگاه بیرون آمده است نباید کنار قطعه‌های سالم گذاشته شود: برچسب قرمز می‌گیرد و جای جدا دارد. قطعه تعمیرپذیر فقط پس از تعمیر و آزمون سازنده، با برگه تازه، به موجودی برمی‌گردد.»

**W8 (WRONG)** i:46 with answer z:73. Now: a hospital gives the machine to a university; which of the five goes with it? «سندها و محدودیت‌ها؛ داده بیماران هرگز.» Problem: the magnet with its field, the helium and the parts go too. The answer leaves out exactly the dangerous ones. Corrected answer: «همه، جز داده بیماران. آهنربا، قطعه‌ها و بقیه دستگاه با خطرهای خود می‌روند؛ پس گواهی سرویس مجاز سازنده، سندها و محدودیت‌های شناخته‌شده باید همراه آن‌ها باشد. حافظه‌ها پیش از تحویل پاک‌سازی می‌شوند.»

**W9 (WRONG)** n:42. Now: «کار یک بار، سپس قطعه همیشه خریدنی.» Problem: no verb, and a promise that the lesson f refutes: production of the second generation will end too. Corrected: «این کار یک بار انجام می‌شود و پس از آن می‌توان برد نسل دوم را خرید، تا روزی که ساخت آن هم پایان یابد.»

**W10 (WRONG)** g:18, figure `visit`. The lower way has one arrow only: first journey → wrong part → second journey → repair. It says that whoever leaves at once ALWAYS needs a second journey. The text says 30 per cent do not. The upper way has the opposite gap: no arrow for its 20 per cent. Corrected: in both rows two arrows from «سفر نخست»: «قطعه درست، ۸۰٪» / «قطعه نادرست، ۲۰٪» above, «قطعه درست، ۳۰٪» / «قطعه نادرست، ۷۰٪» below. Caption: «دو راه پاسخ به یک درخواست. خواندن از دور یک ساعت می‌گیرد، ولی سفر دوم را کمتر لازم می‌کند. احتمال‌ها فرض‌اند.»

## MISLEADING

**M1** «کمبود». Defined in b:44 as a state (needed and not in stock), then used as hours: c:7, c:9, c:10 («کمبود ۶٫۴ ساعت در سال می‌ماند»), c:26, c:29, c:31, c:42, c:43, z:61, figure `pool`; and for scarce helium, k:17. Corrected: hours are always «ساعت‌های انتظار باقی‌مانده» (first use c:7: «ساعت‌هایی را حساب می‌کنیم که با وجود انبار هنوز باقی می‌ماند»); figure: «انتظار باقی‌مانده: ۱٫۶ ساعت در سال»; k:17: «کم‌یاب شدن هلیوم در ۲۰۲۶».

**M2** «کنار گذاشتن». 70 has it for excluding a suspect, 76 for taking a machine out of use, 71 now writes «از کار بیرون گذاشته می‌شود» for a coil or cable. Here: machine (right), suspect coil or cable (a:23, s:35), and the BYPASSING of a protection (main:33). Corrected a:23, s:35: «همان لحظه از کار با انسان بیرون گذاشته می‌شود»; main:33: «نبودن قطعه نیز هرگز دلیل از کار انداختن یا دور زدن مدار حفاظت، یا ادامه کار با سیم‌پیچ مشکوک، نیست.»

**M3** j:13, j:27, z:5. Two answers to one question. The bold 1077 leaves out 33 hours of travel, which every use of this very store costs. z:5 «با کم کردن راه انبار» can be read "by shortening the way to the store". «به طور میانگین» is missing in both. Corrected j:13, second half: «**قیمت ۴۴ واحد. انتظار هشت دستگاه به طور میانگین از ۱۳۰۱ به ۲۲۴ ساعت در سال می‌رسد: ۱۰۷۷ ساعت کمتر، پیش از حساب کردن راه انبار.**» z:5: «**… با ۴۴ واحد از ۴۵ واحد پول. با نرخ‌های شمرده‌شده، انتظار هشت دستگاه به طور میانگین ۱۰۷۷ ساعت در سال کمتر می‌شود. اگر ۴ ساعت راه از انبار تا مرکز را هم حساب کنیم، حدود ۱۰۴۰ ساعت.**»

**M4** j:51, key idea. Now: «دلیل آن دو چیز است: زمان تحویل … متفاوت است، و خرابی چنان کم است …». Problem: neither explains why the purchase beats the DEAREST part; that is the price, the third factor of the whole lesson. Corrected: «در این داستان، یک عدد از هر یک از پنج نوع قطعه بیش از خرید پرخرابی‌ترین قطعه‌ها و بسیار بیش از خرید گران‌ترین قطعه صرفه‌جویی می‌کند. سه چیز این را تعیین می‌کند: انتظاری که نبودن هر قطعه می‌آورد، قیمت آن، و اینکه قطعه دوم به‌ندرت لازم می‌شود. اگر دستگاه‌ها بسیار بیشتر یا زمان‌های تحویل بسیار طولانی‌تر باشند، قطعه دوم و سوم هم ممکن است به فهرست بیاید.»

**M5** Whose machines? main:3, a:35, b:36, b:42, c:31, f:30, h:32, j:47. The head of service of four hospitals brings a log to the mechanical engineer of the project; then «هشت دستگاه ما», «خرید ما», «ماژول خراب ما را», «پول ما», and Zohre crosses out parts and proposes orders. A reader concludes that the group runs and repairs clinical machines. Corrected main:3, after the third sentence: «خرید، انبار و تعمیر کار مرکزها و سرویس مجاز آن‌هاست. از گروه فقط خواسته‌اند حساب را وارسی کند.» Then «این هشت دستگاه», «خرید مرکزها», «پول مرکزها»; c:31 «ماژول خراب مرکز را»; b:36 «زهره پیشنهاد می‌کند پمپ دوم خریده نشود.»

**M6** d:17. Now: «پس برد جلوتر از ماژول گرادیان می‌ماند.» Problem: the LOW end of the board is compared with the counted rate of the gradient module, not with its high end. With the program's interval (up to 2.19 a year) the module gives $310/40=7.7$ hours per unit, more than the 5 of the board. Corrected: «ماژول گرادیان با نرخ شمرده‌شده فقط ۲٫۷ ساعت با هر واحد می‌دهد. ترتیب فقط وقتی وارونه می‌شود که نرخ برد نزدیک پایین بازه خود و نرخ ماژول گرادیان هم‌زمان نزدیک بالای بازه خود باشد (۵ در برابر ۷٫۷). در @sec-ch72-j-answer با هزار نرخ تصادفی می‌سنجیم چنین حالتی چند بار پیش می‌آید.» Expert.

**M7** f:30. Now: «اگر در دو سال اول سه برد مصرف شود، نرخ بیش از چیزی است که فرض کرده‌ایم و هنوز زمان برای راه سوم هست.» Problem: an observation read as a proof. With the assumed rate, three or more in two years happen in 8 per cent of cases. "Still time" is a promise too: only if the maker agrees. Corrected: «اگر در دو سال اول سه برد مصرف شود، احتمالاً نرخ بیش از ۰٫۵ است: با نرخ ۰٫۵ چنین چیزی فقط در ۸ درصد موردها پیش می‌آید. در این حالت باید راه سوم را آغاز کرد. برای همین باید از امسال معلوم باشد که سازنده آن را می‌پذیرد یا نه.»

**M8** c:16 against j. Lesson c ends «قطعه ارزان را نزدیک دستگاه بگذارید», with the fan as the example. The answer buys ONE fan for the shared store and says nothing. Eight fans cost 8 units and do not fit beside the RF module (51 of 45). Add to j:11: «در @sec-ch72-c-shared گفتیم جای فن کنار دستگاه است. فن برای هر هشت دستگاه ۸ واحد می‌خواهد و با ماژول [RF]{.ltr} در ۴۵ واحد جا نمی‌شود. اگر مرکزها فعلاً فقط چهار قطعه ارزان را بخرند، با ۲۶ واحد می‌توانند کنار هر دستگاه یک فن بگذارند.»

**M9** Answers given early. a:27 «هر دو جای خود را روی قفسه دارند» buys fan and board in the first lesson; c:31 «خرید این فصل بر چنین قراردادی تکیه دارد: زمان تحویل ماژول ۱۴۴ ساعت می‌ماند» tells that the RF module is bought, the least certain part of the answer. Corrected a:27: «فن کم انتظار می‌آورد، ولی بسیار ارزان است. پس برای مقایسه، هم ساعت لازم است و هم قیمت.» c:31: «زمان ۱۴۴ ساعت ماژول در @tbl-ch72-parts بر چنین قراردادی تکیه دارد.»

**M10** j:11. Now: «برنامه همراه کتاب همه ترکیب‌ها تا سه عدد از هر نوع را آزمود و همین پاسخ را داد.» Problem: the program's best purchase has TWO fans (45 units, 1078 hours); the bold answer has one (44). Corrected: «برنامه همراه کتاب همه ترکیب‌ها تا سه عدد از هر نوع را حساب کرد. بهترین آن‌ها همین پنج قطعه با یک فن دوم است، که کمتر از یک ساعت می‌افزاید. آن را نمی‌خریم.»

**M11** g:40, key idea; g:20. «سفر دوم معمولاً از نبودن قطعه … می‌آید»: «معمولاً» is a claim about the world, but z:125 says no data were found. The rule also assumes that the second journey always suffices and that the part is in stock; answer g2 shows that a missing part costs 144 hours all the same. «یک ساعت خواندن پنج ساعت می‌ارزد» names no quantity. Corrected g:20: «یک ساعت خواندن، میانگین زمان تا پایان سفرها را ۵ ساعت کم می‌کند.» Key idea: «اگر سرویس‌کار قطعه درست را همراه نداشته باشد، سفر دوم لازم می‌شود. خواندن از دور پیش از حرکت وقتی سودمند است که احتمال همراه داشتن قطعه درست را بیش از نسبت زمان خواندن به زمان سفر بالا ببرد. این حساب برای قطعه‌ای است که در انبار هست.»

**M12** Key ideas i:39 and k:40, and i:23: habit instead of duty. «مالک کار سرویس مجاز را انجام نمی‌دهد»، «آهنربای دائمی و هلیوم را فرستنده آموزش‌دیده … می‌فرستد»، «مرکز مطمئن می‌شود». Corrected i:39, last sentence: «مالک نباید کار سرویس مجاز سازنده را خود انجام دهد یا به شرکت حمل بسپارد. تا مدرک انجام آن را ندیده است، نباید گام بعد را آغاز کند.» k:40: «آهنربای دائمی و هلیوم را فقط فرستنده آموزش‌دیده باید بفرستد: با اعلام محتوا و طبق مقررات همان راه حمل. …» i:23: «پیش از پاک کردن، مرکز باید مطمئن شود …».

**M13** i:11, i:15, i:17: who, and until when.
- «سرویس مجاز» (firm) and «سرویس‌کار مجاز» (person) alternate without a word. Once, in i:11: «گروه سرویس مجاز سازنده (در ادامه: سرویس مجاز)».
- i:11 «همان گروه تصمیم می‌گیرد کدام، چون لوله باید سالم باشد و اتاق خالی»: the reason does not belong to the decision. Corrected: «کدام یک، تصمیم همان گروه است. پیش از آن باید سالم بودن لوله تخلیه گاز را وارسی کند و مطمئن شود کسی در اتاق نیست.»
- i:15 «تا آن روز، اتاق همان قاعده‌های ورود را دارد که دستگاه روشن داشت»: "a switched-on machine" suggests that the rules hang on the mains, which the lesson refutes; "until that day" frees the room afterwards. Corrected: «تا وقتی مالک این گواهی را نگرفته است، همه قاعده‌های ورود به اتاق آهنربا باید مثل روزهای کار دستگاه اجرا شود. گواهی هم فقط همین چهار چیز را نشان می‌دهد، نه بی‌خطر بودن همه کارهای بعدی را.»
- i:17 «نیرویی تا حدود ۶۰۰ نیوتن میان حلقه‌ها، ناگهانی. این کار با همان قید و همان گروهی انجام می‌شود که آن را بسته بود»: no verb, and it reads as permission. Corrected: «میان حلقه‌ها نیرویی تا حدود ۶۰۰ نیوتن هست و حلقه ممکن است ناگهان حرکت کند. هیچ‌کس نباید آهنربا را بدون همان قیدها و بدون کسانی که برای این کار آموزش دیده‌اند باز کند.»

**M14** g:34. Now: «هیچ حرکت، پالس یا روشن کردنی از دور انجام نمی‌شود، مگر رویه سازنده آن را پیش‌بینی کرده باشد و شخص مسئول در محل حضور داشته باشد.» Problem: describes; and "is present" does not say that this person has looked whether somebody is in or at the machine, which is the reason the paragraph gives. Corrected: «هیچ‌کس نباید از دور تخت را حرکت دهد، پالس بفرستد یا بخشی را روشن کند، مگر سه شرط با هم برقرار باشد: رویه سازنده آن را پیش‌بینی کرده باشد، شخص مسئول در محل باشد، و او همان لحظه دیده باشد که کسی در دستگاه یا کنار آن نیست.» Expert.

**M15** k:7. Now: «آرایه کامل … در همین فاصله بسیار پایین‌تر از حد است.» Problem: the last sentence of the paragraph, read as: the finished magnet may fly. Also «پس به حد نمی‌رسد مگر در ۱۳ متری» is read both ways, and «اگر هم‌جهت بسته شوند» sounds like a way of packing. Corrected: «اگر گشتاور همه مکعب‌ها یک جهت داشته باشد، میدان آن‌ها در ۴٫۶ متری ۲۳ برابر این حد است. میدان دوقطبی با توان سوم فاصله کم می‌شود، پس فقط در فاصله‌های بیش از ۱۳ متر از این مقدار کمتر است (@fig-ch72-air). میدان آرایه کامل در ۴٫۶ متری بسیار کمتر از حد حساب می‌شود، ولی این عدد اجازه حمل نیست: بسته را فرستنده آموزش‌دیده باید اندازه بگیرد و اعلام کند.» Expert.

**M16** b:55. Now: «با $\mu=0.03$ موجودی **صفر** هم خواسته ۹۵ درصد را برآورده می‌کند، در حالی که هر خرابی چند هفته انتظار می‌آورد.» Problem: "some weeks" belongs to the board, not to $\mu=0.03$ (the pump: ten days). Corrected: «… در حالی که بدون موجودی هر خرابی یک زمان تحویل کامل انتظار می‌آورد: ده روز برای پمپ، چهار هفته برای برد.»

**M17** z:32 (exercise 3) against d and z:12. The exercise and its answer use 5 per cent on one side: $3.0/20$. The lesson and the summary give 0 failures in 4 years «تا $0.92$», which is $3.7/4$ (2.5 per cent on each side). A reader who applies the exercise to the controller gets 0.75 and thinks one is wrong. Add to z:85: «بازه ۹۵ درصدی این فصل در هر طرف ۲٫۵ درصد بیرون می‌گذارد. برای همین در @fig-ch72-few سر بالای بازه $3.7/4=0.92$ است، نه $3.0/4=0.75$.»

**M18** s:75. Now: «اگر پس از سه خرابی کابل، جست‌وجو با ترتیب تازه هنوز ۱۲ ساعت باشد، «چ» کار نکرده است.» Problem: lesson d has just warned of conclusions from few cases. Corrected: «اگر در سه خرابی پیاپی کابل، جست‌وجو هنوز حدود ۱۲ ساعت بماند، دلیلی نداریم که «چ» کمک کرده باشد؛ باید بپرسیم آیا ترتیب آزمون‌ها واقعاً اجرا شده است.»

**M19** z:148. Now: «ساعت‌ها نه ارزش یک بیمار اورژانسی را نشان می‌دهند و نه راه فرستادن او به مرکز دیگر را.» Problem: "the value of an emergency patient". Corrected: «این ساعت‌ها نشان نمی‌دهند که نبودن دستگاه برای یک بیمار اورژانسی چه پیامدی دارد، یا مرکز دیگری او را می‌پذیرد یا نه.»

## UNCLEAR

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| U1 | b:12, c:5, c:29, z:11 and others (31 lines with «قفسه») | «چهار قفسه یا یک قفسه؟»، «قفسه مشترک؟»، «قفسه ۱۹ درصد سال خالی است» | second name for «انبار» and for «موجودی». «روی قفسه» for a part that lies there is good | c:5 «چهار انبار یا یک انبار؟»; z:11 «انبار مشترک؟»; c:29 «موجودی به طور میانگین در ۱۹ درصد سال صفر است» |
| U2 | a:3 | «فن در سال چهار بار خراب می‌شود» | one fan? The four belong to eight machines, and are a mean | «در این هشت دستگاه، با هم، به طور میانگین چهار فن در سال خراب می‌شود و فن تازه ۳۰ ساعت بعد می‌رسد. برد کنترل به طور میانگین هر دو سال یک بار …» |
| U3 | main:33 | «کمی احتمال و زیادی هزینه هم چنین اجازه‌ای نمی‌دهند» | read "a little probability and too much cost"; in the safety box | «احتمال کم خطر یا هزینه زیاد انتظار هم چنین اجازه‌ای نمی‌دهد.» |
| U4 | main:33, f:36 | «دستگاه بالینی» | in this book the name of the 3 T machine on paper (`story.md`) | «دستگاهی که با آن از بیماران تصویر می‌گیرند» |
| U5 | d:23, d:24 | heading «بازه را چگونه کوتاه کنیم؟»؛ «ماشین‌های بیشتر بشمارید»؛ «۳۲ سال کار»؛ «نرخ محل شما اگر روشن بیشتر است» | an interval becomes narrow; one name for the machine; term of 75; garden path | «چگونه بازه باریک‌تر می‌شود؟»؛ «خرابی دستگاه‌های بیشتری را بشمارید»؛ «۳۲ سال-دستگاه»؛ «اگر نرخ محل شما آشکارا بیشتر است» |
| U6 | e:7 | «ولی پیر می‌شود … خازن الکترولیتی با ماندن تغییر می‌کند» | «پیر» is ruled out in 68; "changes" says nothing | «ولی با گذشت زمان تغییر می‌کند … خازن الکترولیتی که مدت‌ها بی‌ولتاژ مانده است ممکن است هنگام روشن شدن جریان نشتی زیادی بکشد» (expert) |
| U7 | e:3 | «آیا برد دستگاه باز هم خراب شد، یا برد روی قفسه از پیش خراب بود؟» | whose board failed "again"? | «آیا چیزی در دستگاه برد تازه را هم خراب کرد، یا این برد از پیش، در انبار، خراب شده بود؟» |
| U8 | e:19, e:31, e:33 | «یا کی تعویض می‌کند»؛ «تا کی قابل استفاده است؟»؛ «از کی نمی‌دانیم سالم است؟» | «کی» is who and when; the third is a riddle | «و چه زمانی آن را تعویض می‌کند»؛ «تا چه تاریخی …»؛ «آخرین بار چه زمانی و با چه نتیجه‌ای آزموده شد؟» |
| U9 | h:21 | «این حساب بهره پول … را ندارد» | 76: «بهره» is only gain | «این حساب نرخ سود پول و قیمت فروش دستگاه کهنه را در نظر نمی‌گیرد» |
| U10 | h:38, key idea | «سال‌هایی که تعمیر می‌خرد، اغلب به پایان پشتیبانی … محدود است» | picture word in a key idea; «اغلب» has no source | «مدتی که دستگاه پس از تعمیر کار می‌کند ممکن است به پایان پشتیبانی سازنده یا به قطعه‌ای دیگر محدود باشد، نه به قطعه‌ای که اکنون تعویض می‌شود. نقص ایمنی با این حساب سنجیده نمی‌شود.» |
| U11 | h:3, i:27, j:47 | «سیم‌پیچ گرادیان» failed; «ماژول گرادیان» of the same machine is sound | read as one thing: j then gives a failed part to the store | j:47: «ماژول گرادیان (تقویت‌کننده آن، نه سیم‌پیچ خراب) و سیم‌پیچ گیرنده آن را» |
| U12 | j:31, j:43, z:13 | «ماژول در ۶۶ درصد.»؛ «و در ۹۵ درصد موردها کمتر از ۱۹ درصد.»؛ «۸۳ درصد صرفه‌جویی»؛ «$9$ درصد خراب» | of what? verbs missing; "less than 19" is read as the saving | «ماژول در ۶۶ درصد موردها در بهترین خرید بود. … صرفه‌جویی خرید پیشنهادی به طور میانگین ۳ درصد کمتر از بهترین خرید همان مورد بود؛ در ۹۵ درصد موردها این اختلاف کمتر از ۱۹ درصد بود.»؛ «۸۳ درصد آن ۱۰۷۷ ساعت»؛ «هنگام نیاز ۹ درصد خراب» |
| U13 | c:10, z:61 | «گاهی دو مرکز آن را با هم می‌خواهند»؛ «یک مرکز دو بار پشت سر هم خراب شود» | not at the same moment, and not only two centres; a centre does not fail | «چون گاهی پیش از رسیدن برد جانشین، برد دیگری هم لازم می‌شود»؛ «انتظار فقط وقتی پیش می‌آید که در یک مرکز، کمتر از چهار هفته پس از خرابی نخست، برد دیگری خراب شود» |
| U14 | s:34, a:23 | «آزمون دوباره و آزمون زنجیره توقف کوتاه نمی‌شود، هر چقدر هم …» | description instead of prohibition | «هیچ پیشنهادی نباید آزمون دوباره یا آزمون زنجیره توقف را کوتاه کند، هر چقدر هم ساعت کم کند» |
| U15 | s:21 to s:28, s:69 to s:75 | names «ب» and «پ», «ت» and «ث», «ج», «چ» and «ح» | differ only by dots; «با ج به جای چ» decides task 4 | numbers ۱ to ۸, or the short name each time: «با دفتر تعمیر به جای ترتیب آزمون‌ها» |
| U16 | b:36 | «هفتاد بار کمتر از پمپ اول می‌ارزد» | «بار» counts events; "N times less" | «صرفه‌جویی پمپ دوم حدود یک‌هفتادم پمپ اول است، با همان قیمت» |
| U17 | c:29 | «با تقریباً مربع این میانگین بزرگ می‌شود» | shape; adverb before its noun | «این ساعت‌ها تقریباً با توان دوم آن میانگین متناسب است» |
| U18 | c:14 | «قطعه گران، کم‌خرابی و دیررس» | «دیررس» is said of fruit | «قطعه‌ای که گران است، کم خراب می‌شود و دیر می‌رسد» |
| U19 | g:24 | «بیمار در دستگاه، بوی سوختگی، هشدار اکسیژن یا میدان.» | no verb; "alarm of the field"? | «آیا یک بیمار در دستگاه مانده است؟ آیا بوی سوختگی می‌آید؟ آیا هشدار اکسیژن روشن است؟ اگر پاسخ یکی از این‌ها مثبت است، …» |
| U20 | g:30 | «این حداکثر یک‌سوم موردهاست» | "at most" of what? A journey can be needless in other cases too | «این دو گروه با هم حدود یک‌سوم خرابی‌های آن یک دستگاه بود. همه آن‌ها هم از دور حل نمی‌شوند.» |
| U21 | k:15, k:17 | «هلیوم مایع با ظرف خود گازی می‌سازد»؛ «ذخیره سرمای کمتری دارد»؛ «۱٫۷ بار» | the vessel makes no gas; cold is no quantity; «بار» for pressure | «هلیوم مایع در ظرف خود پیوسته تبخیر می‌شود و گاز آن باید بیرون برود»؛ «چون هلیوم کمتری دارد که گرما بگیرد»؛ «حدود ۱۷۴ کیلوپاسکال بالاتر از فشار جو» |
| U22 | k:26, k:29, k:34, k:36 | «همان»؛ «متن خوانده شد؛ …»؛ «فقط میان شرکت‌ها عرضه شده»؛ «ما فقط شرح عمومی آن را خوانده‌ایم» | cell without a name; notes on reading belong to z:123 ff.; "business to business" word by word | «اتحادیه اروپا، پیشنهاد تازه»؛ «مصوب ۱۳۸۹؛ ویرایش بعدی را بپرسید»؛ «فقط به شرکت‌ها و نهادها فروخته می‌شود، نه به خانه‌ها»؛ move the last to the data section |
| U23 | i:23 | «پاک‌سازی عمیق‌تر» as the second degree of «پاک‌سازی» | explains the word by itself; three degrees stay unnamed | «سه درجه دارد: بازنویسی با فرمان‌های معمولی ([Clear]{.ltr})، پاک کردنی که با ابزار آزمایشگاهی هم برنمی‌گردد ([Purge]{.ltr})، و نابود کردن حافظه ([Destroy]{.ltr})» (names from memory: expert) |

## WISH

**S1** «عمر انبار» is read "the life of the store" (f:23, f:24, f:46, z:13). The table of 71 settled it; «عمر قطعه در انبار» would be clear at once. For the coordinator.
**S2** h:21 «پرسش مدیر»: the manager made a statement. «پس گفته مدیر به پرسشی تبدیل می‌شود: …».
**S3** e:37, caption: «پرسشی بی‌پاسخ برای شب خرابی» is a nickname. «برگه قطعه انبار: هر خانه و پرسشی که پاسخ می‌دهد.» e:23 «دستگاه هفتم»: «یکی از آن دو دستگاه دیگر».
**S4** z:150: «دستگاهی داریم که کار می‌کند» → «دیدیم دستگاهی که کار می‌کند چگونه نگه‌داری می‌شود و چگونه با سند کنار می‌رود.» (The group owns no such machine.)

## Headings, read alone in order

| Place | Now | Fault | Proposal |
|---|---|---|---|
| a, inner | بدون هیچ قطعه‌ای | of what? | انتظار، اگر هیچ قطعه‌ای در انبار نباشد |
| b, inner | ساعت‌ها | names no subject | قطعه دوم چند ساعت صرفه‌جویی می‌کند؟ |
| c, inner | قطعه‌ای که برمی‌گردد | riddle | قطعه تعمیرپذیر: زمان رفت، تعمیر و برگشت |
| d | وقتی خرابی‌های کمی شمرده‌ایم | clause without its result | نرخ خرابی از شمارش کم: یک بازه، نه یک عدد |
| e | قطعه روی قفسه هم می‌تواند خراب باشد | answers the question of its scene | آیا قطعه انبار سالم و سازگار است؟ |
| g | یک سفر یا دو سفر؟ | does not name its subject | پیش از سفر سرویس‌کار: حرکت یا خواندن از دور؟ |
| h | چه زمانی دیگر تعمیر نمی‌ارزد؟ | «دیگر تعمیر» = "another repair" | تعمیر یا دستگاه تازه؟ |
| k | تکمیلی: … | settled form | درس تکمیلی: حمل قطعه‌ها و قانون پسماند |

The other headings are good. The map follows the new names.

## Glossary (rows with first_chapter 72)

Sound (13): stock, delivery time, demand, shortage (after M1), reorder point, safety stock, shared stock, shelf life, end of production, last order, decommissioning, refurbishment, WEEE.

- `Poisson distribution`: first_chapter 72 is wrong. Chapter 75 also prints it in bold with the English name and refers to chapter 6, and I found no «پواسون» in chapter 6 at all. Coordinator: either chapter 6 teaches it (then neither 72 nor 75 is bold), or 72 is first and both references to `@sec-ch06` go. Definition: «توزیع احتمال تعداد رویدادها در مدتی معین، وقتی رویدادها مستقل‌اند و با نرخ ثابت رخ می‌دهند.»
- `repairable part`: «قطعه‌ای که پس از خرابی تعمیر و آزموده می‌شود و به موجودی برمی‌گردد.»
- `magnetized material`: «نام بسته یا کالایی با میدان مغناطیسی قوی در مقررات حمل هوایی، مانند آهنربا؛ شماره آن UN 2807 است.» (Now: "the name of the magnet".)
- `media sanitization`: «کاری که بازیابی داده از حافظه را، حتی با کوششی به اندازه تعیین‌شده، ناممکن می‌کند؛ پاک کردن معمولی پرونده‌ها کافی نیست.» The same wording in i:23.

## Terms for chapter 77 (only what 49, 75 and 76 leave open)

77 was read in part (d to i, studio, beginning of the end), not reviewed.

| Concept | Write | Meaning in one line | Never / remark |
|---|---|---|---|
| exam of one patient | نوبت تصویربرداری (76) | one visit | «آزمون» (77 d: «۳۱ آزمون»): there it is also the test of the group and the test data |
| test of the group | آزمون لکه پنهان | hidden spot, one of four places | «آزمایش» |
| lesion; spot | ضایعه؛ لکه | in a patient; in a phantom or simulation | one for the other |
| comparison partner | روش مقایسه؛ «رقیب» only if introduced once as this | what the claim is compared with | |
| blinded | بدون دانستن روش | reader does not know which method made the image | «آزمون کور» alone; «بی‌خبر» |
| share of patients found | حساسیت آزمون (glossary) | found patients divided by all patients | «سهم بیماران درست‌تشخیص‌داده‌شده» as a second name |
| share of healthy persons found healthy | ویژگی آزمون (glossary) | | as above |
| step from first result to daily use | گام | five in 77 g | مرحله |
| "helium-free" | «بدون هلیوم» only as a quotation; else «آهنربای کم‌هلیوم» (72) | a few litres in a closed circuit | |
| effectiveness | اثربخشی (75) | | «کارایی» (77 g:9) |
| design studio | استودیوی طراحی | 8 volumes use it | «کارگاه طراحی» (77, volumes 5 and 6): coordinator |

## Print (page = number of the image)

- p37: answers run together. Exercises 72.1, 72.3, 72.5, 72.7 and self-test 72.6 begin with a formula or a number directly after the bold label («تمرین 72.7. 0.04/0.24 = 0.17»): begin with words. Three answers of a self-test in one block, as noted for 70 and 71.
- p09, p10, p22: lines with formulas in the text are stretched ($d=16/4=4$ and $H_0=…$ on p09): a display.
- p30, table `law`: citations torn over two lines and mirrored («(European / Commission 2026»): one line of sources below the table. No space between the rows, so a second line looks like a new row (also tables p17, p19, p35).
- p29: «(U.S. Department / of Transportation 2026a» is torn in the same way; a shorter sentence with the citation at its end helps.
- p09, figure `area`: the red rectangle covers the foot of the blue one, so the areas cannot be compared; the labels «مساحت باریک و بلند» describe a shape: «فن: ۴ خرابی × ۳۰ ساعت».
- p15 and p23 begin with a self-test box separated from its lesson.
- Digits after cross-references: no fault found on the enlarged pages.

## New recurring faults, for all writers

1. «اغلب» beside a printed probability below 50 per cent. Compare every «اغلب», «معمولاً», «بیشتر» with the number.
2. "Only if A, B" written where the text proved "if A, B".
3. The low end of one interval compared with the MIDDLE of another.
4. A supplementary story (last order) changes a datum of the main puzzle (delivery time, money): say whether it holds there.
5. A term defined as a state and then given in hours.
6. A remedy computed with the mean, directly after the lesson that the mean is not enough.
7. Advice of a lesson (cheap part beside the machine) that the final answer does not follow: say why.
8. The summary table prints the loss under the question "what is saved?".
9. "Our machines" in a story about hospitals.
10. A field below a limit is not a permission to ship.
11. A figure of two ways needs all branches whose probabilities the text uses.

## For `picture-words.yml`

«دیررس» → دیر می‌رسد. «کم‌خرابی» as an adjective → کم خراب می‌شود. «ذخیره سرما» → هلیومی که گرما می‌گیرد. «سال‌هایی که تعمیر می‌خرد» → مدت کار پس از تعمیر. «می‌رباید» (k:7) → جذب می‌کند. «حد هواپیما» (figure `air`) → حد مقررات حمل هوایی. Run each on the whole book first.

## Not checked

- No source was opened (no web): NIST degrees, 49 CFR, EU, UK and Iranian texts, Red Pitaya and the Hong Kong case are taken as printed.
- I recalculated by hand most printed numbers and with a short script the probabilities in W3, M6 and M7; the 1000 random rates, the 50,000 simulated years and the row values of table `robust` were only compared with the program output.
- Quotations from 26, 62, 65, 67, 68, 70 and 71 were not compared with those chapters.
- Most pages were seen only on the contact sheets; the web edition not at all. No other review of this chapter was read.
