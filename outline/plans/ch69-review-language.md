# Chapter 69, language review

Counts: WRONG 14, MISLEADING 20, UNCLEAR 14, WISH 4 (52 rows). Read: every sentence, the words of the 12 `.tex` files, print p08 to p44 (printed page = image minus 1).
Place = letter of the file in `chapters/69/` and line (`j:14` = `_69-j-answer.qmd`, line 14; `m` = main file). Numbers in corrected texts come from the chapter, from `companion/ch69/expected/`, or from a calculation shown in the row.

## The nine questions in short

1. **Words.** Six collisions: «خوانش» (one value and the whole quantity), «راه‌انداز» (settled as driver circuit), «حد اقدام» (68 has «مرز اقدام», and the definition contradicts the text), «هشدار بی‌دلیل / نادرست», «سکوت», «شانس». Table below.
2. **Same question?** Yes, word for word in m:16 and z:3. But the answer has a fourth class («ساعت خرابی، نه علت آن») that the question does not offer (M1). Early hints: e:55 (W8), the axis of figures `scene` and `record` (M2), d:57 (W1). The heading of lesson c answers its own guess box (M3). Map, goals and captions are otherwise clean.
3. **«علت», «ثابت شد».** The experiment shows: setting → slope. It does not show: swing → layer → transistor. The answer and the summary state the whole chain as proved (W6, W7). «ثابت» for ± results: M4. The oven: W5.
4. **Units.** «±» is never explained (U1); displayed slopes carry K instead of K per week (W10); three slopes have no unit (U2); kelvin as a difference is not explained (U3).
5. **Invented readings.** Well named in m:18, c:3, n:4, z data. Missing in the captions of the "measured" result (S1).
6. **Safety.** M15 (warning box), M16 (change of a setting), U13 (old cable). Publications: M17 (Kuhnert), W9 (Keaveney), U11 (Card). GE: fair, one phrase (U12).
7. **Key ideas.** b, c, d, g good. a, e, f, i, j need a condition or a word: M5 to M9.
8. **Title.** A trend cannot belong to one reading. Proposal below.
9. **Formulas.** There is no `\text{}` in the chapter, so no colon on the wrong side. Torn or stretched lines: list under "Print".

## WRONG

**W1** m:3, m:5, d:57, i:9, i:24 (paragraph «خرابی‌های ما تصادفی نبودند»). Now: «هر بار سرویس‌کار مجاز آن را تعویض کرد، دستگاه دوباره کار کرد، و ۹ تا ۱۲ هفته بعد ماژول تازه هم خراب شد … پیش از این سه خرابی، یک ماژول ۶۲ هفته بی‌خرابی کار کرده بود.» Problem: read this way there are three new modules that failed, and one older module besides. In the program and in figure `record` the module of the 62 weeks IS the first one that failed: it lived 71 weeks. Only two new modules have failed, after 12.4 and 12.0 weeks; none after 9. The 9 weeks are counted from the new version, not from an exchange. The numbering «ماژول دوم»، «ماژول چهارم» cannot be followed otherwise. How I know: `history()` in `signs.py`, `a_story.txt`; the solid line of module 1 starts at 22.4 K, not at 20 K. Corrected:
- m:3: «… ماژول نخست ۷۱ هفته کار کرد و سپس خراب شد. سرویس‌کار مجاز آن را تعویض کرد و دستگاه دوباره کار کرد. ولی ماژول دوم و ماژول سوم هر کدام فقط حدود ۱۲ هفته کار کردند. ماژول چهارم پنج هفته است که کار می‌کند.»
- m:5, second sentence: «در ۶۲ هفته اول این پرونده هیچ خرابی رخ نداده بود.»
- d:57: «ماژول نخست در آن ۶۲ هفته بی‌خرابی چه شیبی داشت؟ گرم شدن آن فقط از ۲۰ به ۲۲٫۶ کلوین رسید: ۰٫۰۴ کلوین در هفته. شیب ماژول چهارم حدود ۳۰ برابر این مقدار است.» (removes also «با نسخه پیشین», a hint, and the trap «۳۰ بار تندتر».)
- i:9: «ماژول‌های تازه پس از حدود ۱۲ هفته خراب می‌شدند. اگر ۱۲ هفته بی‌خرابی بگذرد، آیا نشان داده‌ایم که اقدام ما اثر کرده است؟»
- i, paragraph: «خرابی‌های ما با نرخ ثابت رخ ندادند؛ هر سه از فرسودگی بودند، ۹ تا ۱۲ هفته پس از آغاز شیب تند.»

**W2** e:3, glossary `action limit`. Now, text: «پیش از رسیدن به آن، ماژول باید تعویض شده باشد.» Glossary: «مقداری … که رسیدن به آن کار از پیش تعیین‌شده‌ای را آغاز می‌کند.» Problem: opposite meanings: in the text the value must never be reached, in the glossary reaching it starts the work (so also g:19, z:66 and all of chapter 68). Corrected e:3, second and third sentence: «گروه یک **حد اقدام** ([action limit]{.ltr}) در ۳۰ کلوین می‌گذارد: اگر گرم شدن به آن برسد، دستگاه متوقف و ماژول تعویض می‌شود. برای اینکه این توقف ناگهانی نباشد، تعویض را برای پیش از آن روز برنامه‌ریزی می‌کنیم.» The glossary definition can then stay.

**W3** heading e, e:64, e:72, z:66, map (figure and m:34). Now: «تاریخ خرابی یک بازه است»، «سازنده‌ای می‌گوید: «خرابی در هفته ۸٫۷ رخ می‌دهد.»». Problem: weeks 8.0 to 9.6 are the date of the LIMIT. The failure comes about 12 weeks after installation in this story (e:3 itself: 3.5 to 4.3 weeks later). The self-test asks for two missing things and passes over the main error of the sentence. Corrected: heading «تاریخ رسیدن به حد اقدام: یک بازه، نه یک روز»; map figure «تاریخ رسیدن به حد،\\با بازه»; m:34: «… می‌پرسد **چه زمانی** باید ماژول را تعویض کرد»; e:72: «برنامه‌ای می‌نویسد: «گرم شدن در هفته ۸٫۷ به حد اقدام می‌رسد.» دو چیز را که در این جمله کم است نام ببرید.»

**W4** e:61, last sentence. Now: «ولی ماژول پنجم هم دوازده هفته بعد به همین جا می‌رسد.» Problem: «همین جا» is the point of exchange, reached after about 8 weeks (`d_date.txt`: 8.06); 12 weeks is the failure. Corrected: «ولی اگر چیزی عوض نشود، ماژول پنجم هم حدود ۸ هفته پس از نصب به همین حد می‌رسد.»

**W5** j:35, j:26, z:5. Now: «اثر کوچک کوره، تا حدود ۰٫۷ کلوین در هفته، کنار گذاشته نشده است»؛ «کوره همسایه هم‌زمان بود». Problem: 0.7 is 60 per cent of the slope 1.17; it is not «کوچک». The bold answer drops the limit completely, although lesson g teaches that "no effect was seen" is not "no effect". Corrected j:35: «اثری از کوره تا حدود ۰٫۷ کلوین در هفته کنار گذاشته نشده است. این بیش از نیمی از شیب ماژول چهارم است؛ آزمایش فقط نشان داد که کوره به‌تنهایی آن شیب را نمی‌سازد.» z:5: «کوره همسایه هم‌زمان بود: اثری از آن دیده نشد، و به‌تنهایی برای ساختن این روند کافی نیست.»

**W6** h:38. Now: «در زنجیر نخست، پیوند ۳ به ۴ با آزمایش سنجیده شد.» Problem: link 3 to 4 is "swing ← output off"; it was calculated (`tbl-ch69-swing`), not measured. The experiment measured "setting → slope of the reading", as table `links` says correctly. Corrected: «در زنجیر نخست، آزمایش نشان داد که با برداشتن پاسخ ۴، بالا رفتن خوانش صبح هم متوقف می‌شود.»

**W7** h:3, j:14, j:16, z:5. Now: «آزمایش نشان داد قطع خروجی میان دو اسکن، فرسودگی را می‌سازد»؛ «این تنظیم نوسان دما را از ۶ به ۲۰ کلوین رساند، نوسان لایه تماس را فرسوده کرد و ترانزیستور داغ شد و سوخت»؛ «آنچه لایه را فرسوده می‌کرد نوسان بود، نه میانگین». Problem: table `links` calls two of these links «محتمل» and «فقط در نوسان بزرگ‌تر». The answer raises them to facts. Corrected:
- h:3: «آزمایش نشان داد که قطع خروجی میان دو اسکن، گرم شدن را هفته به هفته زیاد می‌کند. …»
- j:14, after the bold sentence: «این را آزمایش نشان داد: با این تنظیم خوانش بالا می‌رود و بدون آن نه. توضیح محتمل این است: نوسان دما، که طبق محاسبه از ۶ به ۲۰ کلوین رسیده، لایه تماس را فرسوده کرده و ترانزیستور به همین دلیل داغ شده و سوخته است.»
- j:16: «… و آنچه به احتمال زیاد لایه را فرسوده می‌کرد نوسان بود، نه میانگین.»
- z:5: «… که خروجی ماژول را میان دو اسکن قطع می‌کند. توضیح محتمل، نوسان دماست که از ۶ به ۲۰ کلوین می‌رسد.»

**W8** e:55. Now: «دلیل ساده است: فرسودگی تندتر می‌شود. لایه بدتر، نوسان دمای بزرگ‌تری می‌سازد و نوسان بزرگ‌تر، لایه را تندتر خراب می‌کند.» Problem: a cause is given as known where only a curved record was seen; and it is the discovery of lesson h (swing, not mean), four lessons too early. Corrected: «خط هر دو بار دیر گفته است، چون روند این ماژول‌ها خط راست نیست: گرم شدن هر هفته کمی بیشتر از هفته پیش زیاد می‌شود. چرای آن را هنوز نمی‌دانیم.»

**W9** c:46. Now: «در پنجمی، خرابی گاه‌به‌گاه بود و آرایه تعویض نشد … هشدار بی‌دلیل حدود یک در ۹۰۰ بود … ۱۸ هشدار نادرست». Problem: the fifth array had an intermittent failure, so its alarm was not «بی‌دلیل»; two sentences later it is counted as such. «نادرست» is a second word for the same thing. Corrected: «در پنجمی، خرابی گاه‌به‌گاه گزارش شد و آرایه تعویض نشد. حتی اگر این پنجمی را بی‌دلیل بشماریم، چهار هشدار از پنج هشدار درست بود. در ۸۹۲ آزمون با فقط چهار خرابی، چنین نتیجه‌ای تنها وقتی ممکن است که هشدار بی‌دلیل بسیار کم باشد: اینجا حداکثر یک در ۸۸۸ آزمون سالم. با ۲ درصد هشدار بی‌دلیل، کنار آن ۴ هشدار درست، ۱۸ هشدار بی‌دلیل هم می‌آمد.»

**W10** d:40, d:52, i:31, n:15. Now: $b=…=1.17\ \mathrm K$، $s_b=…=0.07\ \mathrm K$، $b=0.08\pm0.10\ \mathrm K$; the words "in each week" follow outside. Problem: the slope is not a temperature; a formula is read alone. Corrected: delete `\ \mathrm{K}` in the three displays, and put the unit in the sentence BEFORE: d: «شیب، نسبت دو جمع است و یکای آن کلوین در هفته است:»؛ i: «چهار هفته پس از اقدام، شیب بر حسب کلوین در هفته چنین است:». Then i:34 begins: «پیش از اقدام، شیب ۱٫۱۷ بود.» n: «شیب، بر حسب لیتر در دقیقه در هر هفته:».

**W11** i:46, i:48, z:74. Now: «شیب تازه صفر نیست؛ معلوم نیست.» … «اقدام اصلاحی فرسودگی را متوقف کرد». Problem: the first sentence asserts that the slope is not zero; the second, two lines later, that it is. Neither was shown. Corrected i:46: «نمی‌گوییم شیب تازه صفر است. می‌گوییم با دو برابر عدم قطعیت از ۰٫۲۸ کلوین در هفته بیشتر نیست.» i:48: «اقدام اصلاحی روند را چنان کند کرد که در چهار هفته دیده نمی‌شود؛ لایه‌ای را که فرسوده شده نو نکرد.» z:74: «… فرسوده می‌ماند؛ فقط دیگر تند بدتر نمی‌شود.»

**W12** i:34. Now: «تفاوت، بیش از ده برابر عدم قطعیت است.» Problem: the difference of two uncertain slopes has the uncertainty of both: $\sqrt{0.07^2+0.10^2}=0.12$; $1.09/0.12=9$. Corrected: «تفاوت دو شیب حدود ۱٫۱ کلوین در هفته است، یعنی حدود ۹ برابر عدم قطعیت این تفاوت (۰٫۱۲).» Next sentence, which compares a slope with failures: «برای این پرسش که آیا روند متوقف شده است، چهار هفته سنجش گویاتر از ۳۶ هفته بدون خرابی است.»

**W13** a:16. Now: «نیلوفر حق دارد که تا روز خرابی چیزی در تصویر ندیده است.» Problem: in the opening مریم says that the pictures have not changed; نیلوفر speaks of the warm afternoon. Corrected: «مریم حق دارد که در تصویرها هیچ فرقی ندیده است.»

**W14** f:19, f:39 and the word «راه‌انداز». (a) «راه‌انداز» is the glossary word for the driver circuit of a transistor (chapter 35), and here it stands beside a burnt transistor. Use «عامل آغازگر». (b) The heading of the third question and the table column ask "when it was absent, was the result absent?", and for the afternoon the answer is «نه: ۶۲ هفته بی‌خرابی». But the afternoon was never absent; it was present without a result. Corrected:
- f:19: «**۳. آیا نتیجه با بودن و نبودن آن می‌آید و می‌رود؟** بعدازظهر در آن ۶۲ هفته هم هر روز بود، بدون هیچ خرابی. … به چنین چیزی **عامل آغازگر** می‌گوییم، نه علت.»
- f:35, column: «شیب فقط با بودن آن بود؟» Rows: گرمای اتاق «نه: شیب در ۱۹ درجه هم بود»؛ بعدازظهر «نه: در ۶۲ هفته بود، بدون شیب»؛ کوره and نسخه تازه «بله»; ترانزیستور «—».

## MISLEADING

**M1** m:16, z:3, j:7 to j:10. The question offers three classes, the answer uses four. Also «ثابت کرد» for a result with ±. Corrected question, both places: «**هر یک از این چهار چیز چه نقشی در خرابی‌ها دارد: علت است، نتیجه است، یا فقط هم‌زمان رخ داده است؟ و آیا می‌توان پیش از خرابی چهارم این را با آزمایش نشان داد؟**» In the answer add one line under the table: «بعدازظهر در هیچ‌یک از سه دسته پرسش ما نمی‌گنجد: ساعت خرابی را تعیین می‌کند، نه خود آن را.»

**M2** Figures `scene`, `record`, `fifth`: axis «هفته، از روز نصب نسخه تازه». Problem: on the first page time is counted from the culprit, although the oven began in the same week. Corrected for `scene` and `record`: «هفته، از هفته آغاز نسخه تازه و کوره». (`fifth` comes after the answer: keep.)

**M3** heading c. Now: «خرابی کم‌شمار است، پس بیشتر هشدارها بی‌دلیل‌اند». Problem: it answers the guess box below («یا کمتر از نصف؟»), and as a general law it is contradicted in the same lesson (four of five right). Corrected: «ارزش یک هشدار، وقتی خرابی کم رخ می‌دهد».

**M4** «ثابت شد / ثابت کرد» with a ±: j:18 to j:20, z:5, i:9, g:9. Corrected j:20: «بله: گروه به جای خرابی، شیب را سنجید و نشان داد …». z:5: «بله، پیش از خرابی چهارم نشان داده شد: …». Keep «ثابت نمی‌کند» in denials (m:22, k:34): there it is exact.

**M5** Key idea a:61, also a:45 and z:11. Now: «… نشان می‌دهد چقدر از ذخیره حلقه مانده است.» Problem: in the main case the temperature rise is not the reserve of the control loop; it is the heat path of the module. «ذخیره» is bold in a:35 and never defined. Corrected a:35: «خوانش نشان دهد چقدر از **ذخیره** دستگاه مانده است، یعنی چقدر دیگر می‌تواند بدتر شود و هنوز کار کند؛ …». Key idea: «… خوانش مفید برای پایش در شرایط یکسان سنجیده می‌شود و نشان می‌دهد چقدر از ذخیره دستگاه مانده است.» a:45: «… و خوانشی که ذخیره دستگاه را نشان می‌دهد.» z:11: «ذخیره دستگاه را …».

**M6** Key idea f:50. Now: «علت باید … اندازه کافی داشته باشد، و با نبودنش نتیجه هم نباشد.» Problem: false when two causes can each produce the result; h:60 says that a failure usually has more than one. Corrected: «نامزد علت باید پیش از نتیجه رخ داده باشد، برای ساختن آن کافی باشد، و نتیجه با بودن و نبودن آن بیاید و برود، مگر آنکه چیز دیگری هم همان نتیجه را بسازد. …»

**M7** Key idea e:64. Now: «پیش‌بینی خرابی یک بازه است و با دور شدن از داده‌ها پهن می‌شود.» Corrected: «تاریخ رسیدن به حد اقدام یک بازه است و هر چه از داده‌ها دورتر باشد، پهن‌تر است. روز سفارش از زودترین سر بازه به دست می‌آید، پس از کم کردن دو زمان: دیرکردی که همین روش در موارد گذشته داشته، و زمان رسیدن قطعه و سرویس‌کار.» (Now «پس از کم کردن خطایی … و زمانی که قطعه در راه است» can be read as "after shortening".)

**M8** Key idea i:60. Now: «باید سه برابر میانگین … صبر کرد تا شانس به ۵ درصد برسد … همین پرسش را در چند هفته پاسخ می‌دهد.» Problem: the chance of what? And the reading answers a different question. Corrected: «چند هفته بی‌خرابی، اثر یک اقدام را نشان نمی‌دهد. با نرخ ثابت، پس از سه برابر میانگین فاصله خرابی‌ها، احتمال اینکه یک اقدام بی‌اثر هم بی‌خرابی مانده باشد به ۵ درصد می‌رسد. اگر خوانشی پیش از خرابی تغییر می‌کند، شیب آن در چند هفته نشان می‌دهد که فرسودگی کند شده است یا نه.»

**M9** Key idea j:40. Now: «پایش، خرابی را از رویدادی ناگهانی به کمیتی تبدیل می‌کند که می‌توان آن را سنجید.» Problem: a promise for all failures; z «دامنه» denies it. Corrected: «برای خرابی‌ای که آرام می‌آید، می‌توان کمیتی یافت که پیش از آن تغییر می‌کند. روند این کمیت زمان تعویض را می‌دهد، در آزمایشی کوتاه علت را از تغییر هم‌زمان جدا می‌کند، و نشان می‌دهد اقدام اصلاحی اثر کرده است یا نه. خرابی ناگهانی چنین نشانه‌ای ندارد.»

**M10** j:7. Now: «هادی: ترانزیستور ضعیف است | نتیجه». Problem: weakness is not the result, burning is; and the weakness was never tested. Also j:3 «حالا برای هر کدام یک عدد داریم»: this row has no number; column «حرف» reads "letter". Corrected: columns «نظر | داوری | داوری بر چه تکیه دارد»; row «هادی: ترانزیستور | سوختن آن نتیجه است؛ ضعیف بودنش آزموده نشد | خوانش هفته‌ها پیش از سوختن بالا می‌رفت»; j:3: «به پرسش آغاز فصل برمی‌گردیم. حالا برای هر نظر مدرکی داریم:» («میز نخستین» does not occur in the opening).

**M11** h:55, h:51 against m:5. Opening: the report has «یک جمله». Caption of table `links`: «گزارش‌های سازنده وضعیت لایه را هم ثبت کرده‌اند.» Problem: a deciding clue appears for the first time in a caption, seven lessons later, and contradicts the opening. Corrected m:5: «گزارش سازنده هر سه بار دو جمله دارد: «ترانزیستور خروجی سوخته است. خمیر میان بدنه و گرماگیر یکنواخت نیست.» گروه تاکنون فقط به جمله اول توجه کرده است.» Then delete the sentence in the caption. If the clue is not wanted so early: row 2 becomes «شیب، راه گرمای بدتر | توان ثابت و گرم شدن بیشتر | محاسبه‌شده؛ خود لایه دیده نشده».

**M12** h:28 and figure `chain`. Now: «علت ریشه‌ای علتی است که برداشتن آن مانع تکرار خرابی می‌شود. در این زنجیر، پاسخ‌های ۴ و ۵ چنین‌اند.» Problem: a better test of new versions (answer 5) does not stop THIS failure as long as answer 4 stands. Corrected: «در این زنجیر پاسخ ۴ چنین است. پاسخ ۵ عامل زمینه‌ساز است: فرسودگی را نساخت، ولی اجازه داد تنظیم نادرست بی‌آزمون بماند. برداشتن آن از خرابی‌های مشابه با نسخه‌های بعدی جلوگیری می‌کند.» Caption: «آنچه به خرابی رسید. آبی: زنجیر فرسودگی. سبز: عامل‌های زمینه‌ساز، که لایه را فرسوده نکردند ولی مانع دیده شدن آن شدند.» (now «گذاشت خرابی ناگهانی باشد» is a garden path); the arrow from «آزمون نسخه تازه» also dashed. The term «علت ریشه‌ای» stands in the title but not in the answer: j:14 «**علت ریشه‌ای، یک تنظیم در نسخه تازه است: …**», z:5 likewise.

**M13** j:31. Now: «تعویض از روی تقویم، مثلاً هر ۸ هفته، خرابی را پنهان می‌کرد». Problem: it would PREVENT the failure; it hides the cause. Corrected: «… از خرابی جلوگیری می‌کرد، ولی علت را پنهان می‌کرد و سالی شش یا هفت ماژول می‌خواست.»

**M14** z:7. Now: «این عددها به داستان ساختگی فصل تعلق دارند؛ روش به هر دستگاهی.» Problem: contradicts the scope section. Corrected: «این عددها ساختگی‌اند. روش برای خرابی‌هایی به کار می‌آید که آرام می‌آیند و خوانشی پیش از آن‌ها تغییر می‌کند.»

**M15** m:22, warning box. Now: «هیچ خوانش و هیچ حدی در این فصل اجازه باز کردن، دوباره روشن کردن یا ادامه کار دستگاهی را نمی‌دهد که هشدار داده یا ایستاده است. در آن حالت فقط رویه سازنده و سرویس‌کار مجاز تصمیم می‌گیرند». Problem: known fault («اجازه نمی‌دهد» reads "prevents"); long separation; it speaks only of a machine that has given an alarm, so that opening a silent one seems open; a procedure decides nothing. Corrected: «خوانش عادی نشان نمی‌دهد که کابینت، مخزن یا ماژول بی‌خطر است. هیچ عددی در این فصل مجوز کار نیست. هیچ‌کس نباید کابینت یا ماژولی را باز کند، مگر کسی که برای همان دستگاه آموزش دیده و مجاز است، با رویه سازنده. دستگاهی که هشدار داده یا متوقف شده است نباید دوباره روشن شود تا سرویس‌کار مجاز آن را طبق همان رویه بررسی کند (@sec-ch62).»

**M16** g:59, i:3, g:19. The group changes a setting of the software of a machine by itself and lets a module wear on purpose. A reader takes this as a step to copy. Add to g:19: «این آزمایش روی دستگاهی انجام می‌شود که فقط از فانتوم تصویر می‌گیرد، و سازنده ماژول با هر دو تنظیم موافقت کرده است. روی دستگاهی که از انسان تصویر می‌گیرد، نسخه یا تنظیم را فقط سازنده یا سرویس‌کار مجاز عوض می‌کند.»

**M17** k:24 (Kuhnert). Now: «از هر ۱۰۰ هشدار مدل اول در آن داده، ۵۹ هشدار درست است.» Problem: the paper itself gives 90; the reader learns this only in the data section, 100 lines later. In the lesson our figure stands as the result of the paper. Corrected: «با شمارش @sec-ch69-c-rare و نرخ‌های همین جدول، از هر ۱۰۰ هشدار مدل اول ۵۹ هشدار درست است. این محاسبه ماست؛ خود مقاله ۹۰ را گزارش می‌کند و دلیل تفاوت را نمی‌دانیم (@sec-ch69-data). …»

**M18** c:12 to c:14, table `trade`, c:38. Now «۱۰ هفته در آستانه خرابی», «هفته نزدیک خرابی», «۱ خرابی دیده‌نشده», «از هر ده خرابی هشت تا». Problem: weeks and failures are counted as one thing; «نزدیک» is never defined, yet the definition of the false alarm hangs on it. Corrected c:12: «فرض کنید در ۱۰۰۰ هفته کار ماژول‌ها ۱۰ خرابی رخ دهد. هفته پیش از هر خرابی را «هفته نزدیک خرابی» می‌نامیم: ۱۰ هفته از ۱۰۰۰ هفته.» b:13: «این‌ها **هشدار بی‌دلیل** ([false alarm]{.ltr}) هستند: ماژول سالم است و خرابی در پیش نیست.»

**M19** n:28. Now: «دمای هر کدام روزبه‌روز ۱ کلوین پراکنده است». Problem: «روزبه‌روز» reads "more and more each day". Corrected: «انحراف معیار دمای هر کدام، از روزی به روز دیگر، ۱ کلوین است، چون هوای اتاق عوض می‌شود.»

**M20** b:25. Now: «میانگین پنج خوانش مستقل، $\sqrt5$ بار کمتر پراکنده است». Problem: "N times less" is not an operation. Corrected: «پراکندگی میانگین پنج خوانش مستقل برابر است با پراکندگی یک خوانش تقسیم بر $\sqrt5$:»

## UNCLEAR

**U1** d:55, first «±». Add: «عددی که پس از $\pm$ می‌آید عدم قطعیت است: یک انحراف معیار. برای تصمیم، دو برابر آن را در نظر می‌گیریم.» From here on the text uses one, two and "times" side by side.
**U2** g:59, j:27, z:7: slopes without a unit → «کلوین در هفته» each time. After table `test` one sentence for the negative slopes: «شیب‌های منفی کوچک به معنای بهتر شدن لایه نیستند؛ از عدم قطعیت خود کوچک‌ترند.»
**U3** a:20, first temperature difference: «اختلاف دما را بر حسب کلوین می‌نویسیم؛ یک کلوین اختلاف همان یک درجه سلسیوس اختلاف است.» «گرم شدن» is then the NAME of this difference; h:16 «بدنه و گرماگیر با گرم شدن به یک اندازه بزرگ نمی‌شوند» → «وقتی دما بالا می‌رود، بدنه و گرماگیر به یک اندازه بزرگ نمی‌شوند».
**U4** g:18. «دوره‌های ۱ و ۴» before the periods exist. Put the plan first: «ترتیب چهار دوره چنین است: ۱. نسخه تازه، کوره خاموش؛ ۲. نسخه پیشین، کوره روشن؛ ۳. نسخه پیشین، کوره خاموش؛ ۴. نسخه تازه، کوره روشن.»
**U5** c:38. «زهره آن را هشدار خوب می‌نامید»: only in a self-test of the lesson before → «هشداری که هیچ‌گاه بی‌دلیل نیست خوب به نظر می‌رسد. ولی این هشدار از هر ده خرابی هشت خرابی را نشان نمی‌دهد …».
**U6** c:56. «هشدار بدون هیچ خطای بی‌دلیل» → «چرا هشداری که هیچ‌گاه بی‌دلیل نیست می‌تواند گران باشد؟»
**U7** b:19, caption of `limit`: the two coloured areas are not named; label «دیده نمی‌شود» has no subject. Label → «خرابی دیده‌نشده». Caption → «سطح سمت راست حد: هشدار بی‌دلیل. سطح سمت چپ حد: خرابی دیده‌نشده. جابه‌جا کردن حد یکی را کوچک و دیگری را بزرگ می‌کند.»
**U8** e:59. With the printed numbers $7.3-0.9=6.4$; the text has 6.3 (program 6.36, which also rounds to 6.4) → «۶٫۴».
**U9** h:36 to h:38. «گروه پول کولر را می‌دهد و خرابی چهارم هم رخ می‌دهد» told as an event, but the fourth failure never happens → «اگر گروه این زنجیر را می‌پذیرفت، پول کولر را می‌داد و خرابی چهارم هم رخ می‌داد.»
**U10** i:46, g:59: did the neighbour's oven run after the correction? If yes, one sentence would close W5 much better («کوره در این چهار هفته مانند پیش روشن بود»). The text and the program are silent: coordinator.
**U11** h:40 (Card). «نقد می‌کند: پیچیدگی رویداد را بیش از حد ساده می‌کند»: who simplifies, the article or the method? And only the abstract was read. → «به نوشته خلاصه مقاله‌ای در [BMJ Quality & Safety]{.ltr}، این روش در بررسی رویدادهای پزشکی، رویداد پیچیده را بیش از حد ساده می‌کند [@card2017whys].»
**U12** k:32 (GE). «۲۲۸ دستگاه با سرویس عادی و ۳۴ مرکز آزمایشی» compares machines with centres; say that it is the wording of the page. «یعنی بیشترین مقدار، نه میانگین» → «چنین «تا»یی معمولاً بیشترین مقدار است، نه میانگین».
**U13** z:114. «هر بار یکی را برگردانید» tells the reader to put the suspect cable back → «بار دیگر، هر بار فقط یک کار انجام شود. کابل کنارگذاشته را به دستگاه برنگردانید؛ آن را بیرون از دستگاه بیازمایید.»
**U14** j:47. «آیا علت این فصل را به آنجا ببرید؟» reads "carry the cause there" → «آیا می‌توان نتیجه گرفت که علت آنجا هم همین تنظیم است؟»

## WISH

**S1** Captions of `experiment`, `fifth`, tables `test`, `answer`: add «(داده ساختگی)». They look like measured results and are copied alone.
**S2** «سکوت» for a time without failure (10 uses, also headings n and z:157) is a picture word → «دوره بی‌خرابی»; «سکوت بدون بهبود» → «احتمال بی‌خرابی ماندن بدون بهبود».
**S3** g:55 «مهم‌ترین نامزد، جای محفوظ‌تر را گرفته است» → «پس ترتیبی را که در برابر چنین تغییری مقاوم است، به مهم‌ترین نامزد داده‌ایم.»
**S4** c:3 «ولی شکل آن آشناست» is a hint against makers in general → «این جمله ساختگی است.»

Settled words not kept: «کویل» (b:40, z:45 twice) → «سیم‌پیچ»; «آلومینیم» (z:177) → «آلومینیوم»; «راه فصل» (m:36) → «مسیر درس‌ها، از راست به چپ»; «در راه است» for a part (e:59, e:71, n:22, k:41) → «… طول می‌کشد تا برسد».

## Title and headings

Title now: «پایش وضعیت و علت ریشه‌ای: از روند یک خوانش تا جلوگیری از خرابی بعدی». One reading has no trend. Proposal: **«پایش وضعیت و علت ریشه‌ای: از روند یک کمیت تا جلوگیری از خرابی بعدی»**. The second half is good: it promises prevention, not certainty.

| Lesson | Judgement | Proposal |
|---|---|---|
| a | good question, wrong noun | کدام کمیت پیش از خرابی تغییر می‌کند؟ |
| b | «تغییر کوچک» hangs loose | حد هشدار: هشدار بی‌دلیل یا خرابی دیده‌نشده |
| b, sub «دو راه برای خطا» | reads "two ways to err" as advice | دو خطای ممکن |
| c | M3 | ارزش یک هشدار، وقتی خرابی کم رخ می‌دهد |
| d | five means, not readings | شیب روند: خطی از میان پنج میانگین |
| e | W3 | تاریخ رسیدن به حد اقدام: یک بازه، نه یک روز |
| f | good | keep; «شانس» → «هم‌خوانی اتفاقی» |
| g, h, k | good | keep; k: «مدل‌های یادگیری ماشین و پایش در سال ۲۰۲۶» |
| i | a question with "not" | آیا اقدام اصلاحی اثر کرد؟ |
| i, sub «راه نخست: صبر» | | راه نخست: شمردن هفته‌های بی‌خرابی |
| j | good | پاسخ: علت ریشه‌ای، نتیجه و آنچه فقط هم‌زمان بود |

## Terms (adds to the table of volume 10; binding for 69 to 72)

| Concept | Write | Meaning in one line | Never / remark |
|---|---|---|---|
| monitored quantity | کمیت؛ کمیت ثبت‌شده | what is recorded: voltage, temperature rise | «خوانش» for it. Places: «۴۰ خوانش» (b, f), «۳۲ خوانش» (z), «هزاران خوانش» (k), table `early` |
| reading | خوانش | ONE value at one time; «خوانش صبح» is the value of a morning | In MRI chapters «خوانش» is the readout: in 70 and 71 say «مقدار خوانده‌شده» where a sequence is near |
| trend | روند | slow change in one sense, seen against the scatter | for a random rise and fall |
| slope | شیب | trend per unit of time, always with its unit and uncertainty | «سرعت روند» |
| drift | رانش | slow change of a FIELD, a frequency or an instrument (20, 27, 57) | for the wear of a part: «روند» |
| scatter | پراکندگی | standard deviation from one reading to the next | نوسان |
| swing | نوسان دما | highest minus lowest temperature in ONE cycle of scan and pause | for scatter or trend |
| warning, alarm (message) | هشدار؛ verb «هشدار می‌دهد» | the program says that a limit is passed | «صدا می‌کند»، «روشن می‌شود»، آلارم |
| alarm (sound) | آژیر | loud sound for people | |
| false alarm | هشدار بی‌دلیل | alarm while the part is sound and no failure lies ahead | نادرست، کاذب; «مثبت کاذب» stays for images and tests of patients |
| missed failure | خرابی دیده‌نشده | failure without an alarm before it | منفی کاذب |
| alarm limit | حد هشدار | value above which a reading differs from the sound state; from scatter and cost | |
| action limit | **حد اقدام** | value at which prescribed work is done; chosen by the group | «مرز اقدام» (68: g:21, n:18, z:17, figure `heater`): change there, the glossary has «حد اقدام». Not a safety limit |
| safety limit | حد ایمنی | set by designer and maker; monitoring does not move it | |
| date, interval | تاریخ رسیدن به حد؛ بازه تاریخ | early end, middle, late end | «تاریخ خرابی» for it |
| band | نوار | drawn region of two uncertainties around the line | بازه |
| remaining life | زمان باقی‌مانده تا حد اقدام | always as an interval | «عمر باقی‌مانده»: it promises a time until failure |
| prediction | پیش‌بینی | statement about the future with an interval, tested on past cases; also what is written before an experiment | |
| candidate | نامزد | a change that may be the cause and is not yet tested | مظنون |
| cause | علت | without it the result does not come, tested or marked «محتمل» | for a change that only began in the same week |
| root cause | علت ریشه‌ای | cause whose removal prevents the return (67) | |
| contributing condition | **عامل زمینه‌ساز** | did not make the damage, but let it happen or go unseen | «شرط» (= requirement, 62) |
| trigger | **عامل آغازگر** | fixes the moment at which a worn part fails | «راه‌انداز» (= driver circuit, 35) |
| result | نتیجه | follows from the cause; the outcome of a test is «نتیجه آزمایش» in full | |
| coincidence in time | هم‌زمان | began or happened together; says nothing on effect | تصادفی |
| agreement by chance | هم‌خوانی اتفاقی | columns that agree without connection | «شانس» as a noun alone: «احتمال …» of what |
| confounding | هم‌زمانی گمراه‌کننده | two changes always together, so that the data cannot separate them | only for changes in the same period; no second name |
| time without failure | دوره بی‌خرابی | | سکوت |
| effect of an action | اثر | difference with and without, with ± | «ثابت شد» |

## Glossary

- `false alarm` → «هشداری که داده می‌شود در حالی که بخش سالم است و خرابی در پیش نیست.» (now «پشت آن خرابی نزدیکی نیست»: "behind it", "near" in place?)
- `trend` → «تغییر آهسته و یک‌سویه یک کمیت، بزرگ‌تر از آنچه پراکندگی خوانش‌ها توضیح می‌دهد.»
- `condition monitoring` → «سنجش تکراری یک کمیت دستگاه در شرایط یکسان، برای دیدن تغییری که پیش از خرابی رخ می‌دهد.» (the condition is half of the lesson)
- `action limit` → «مقداری از یک کمیت که با رسیدن به آن، کار از پیش تعیین‌شده‌ای انجام می‌شود؛ حد ایمنی نیست.»
- `five whys` → add «پاسخ‌ها تا آزموده نشوند حدس‌اند.»
- `root cause`, `confounding`: good.
- New, first_chapter 69: `alarm limit`, «حد هشدار»: «مقداری که خوانش فراتر از آن هشدار می‌سازد؛ از پراکندگی خوانش‌ها و بهای دو خطا به دست می‌آید.» `contributing condition`, «عامل زمینه‌ساز»: «عاملی که خرابی را نمی‌سازد، ولی رخ دادن یا دیده نشدن آن را ممکن می‌کند.» `trigger`, «عامل آغازگر»: «عاملی که لحظه خرابی بخش فرسوده را تعیین می‌کند، نه فرسودگی آن را.» `missed failure`, «خرابی دیده‌نشده»: «خرابی‌ای که پیش از آن هشداری داده نشده است.»

## Print (printed page)

1. **p. 7 and p. 10, figures `scene`, `readings`.** «دمای اتاق (°C)» prints «(C°)»: degree sign and letter have changed places (seen enlarged). Put the unit in one left-to-right piece, e.g. `\babelsublr{°C}` or `$^\circ$C` in math. A search finds `(°C)` in only these two files.
2. **Torn or stretched lines with formulas:**
   - p. 18, self-test 2: «در x = 0.5, 2.5, 4.5, 6.5, 8.5، S و s_b چقدر می‌شد؟»: the list runs into $S$ → «اگر پنج سنجش در هفته‌های ۰٫۵، ۲٫۵، ۴٫۵، ۶٫۵ و ۸٫۵ انجام می‌شد، $S$ چقدر بود و $s_b$ چقدر؟»
   - p. 21, «$8.0-0.7=7.3$» squeezed at the end of the line → display.
   - p. 38, answer 69.6: «هفته / $7.3-3=4.3$» torn → «هفته ۴٫۳، یعنی $7.3-3$».
   - p. 39, exercise 69.3: two long products in one line, no space round the signs → display.
   - p. 40, derivation 2, step 3, and p. 41, derivation 4, step 2: formula at the edge, last word alone on a line → display.
   - p. 26, «چرا این ترتیب؟»: «$0+0.3$ … $0.1+0.2$ می‌گیرند» → small table with four periods.
3. `n:18` «با @eq-ch69-band، ۰٫۵۷»: prints in the right order today; the pattern is a known risk → «… با @eq-ch69-band برابر ۰٫۵۷ لیتر در دقیقه است».
4. p. 10: figure `readings` stands alone on a page, after the text that explains it. The guess box of p. 9 («ولتاژ … چه تغییری می‌کند؟») is answered on the same page, before the figure.
5. p. 20: the caption of table `dates` calls week 6 «یک هفته بعد»; good, but in the table «هفته ۵» is the END of week 5, in table `means` the middle is 4.5. Say once: «هفته ۵ یعنی پایان هفته پنجم.»
6. pp. 38, 39: answers of three questions run on in one block (the same remark as for 58 and 59).
7. `?@sec-…` is normal in a draft. Signs and units in tables and displayed equations: correct.

## New recurring faults, for all writers

- One reading has no trend: a value is «خوانش», what is recorded is «کمیت».
- The count of parts in a scene (which module is the first?) is checked against the program that makes the figure; a time "after the exchange" is not a time "after the new version".
- The date of a limit is not the date of the failure: name which one, also in headings and self-tests.
- A limit has one rule: reaching it starts the work, or it must never be reached. Text, glossary and neighbouring chapter say the same.
- The answer claims for each link of a chain only what the table of evidence says of that link.
- "No effect was seen" keeps its upper limit in the answer and the summary; compare that limit with the whole before you call it small.
- A difference of two uncertain numbers has the uncertainty of both.
- «X صفر نیست؛ معلوم نیست» asserts that X is not zero.
- The question "was it absent when the result was absent?" cannot be answered by a case in which it was present.
- The axis of the first figure is not counted from the culprit.
- A heading must not answer the guess box under it.
- If our calculation from a paper differs from the value the paper prints, both stand in the same paragraph.
- An alarm on a part with an intermittent failure is not false.
- A slope in a displayed formula has the unit of a slope.
- An invented result in the form of a measurement says «ساختگی» in its own caption.

## For `picture-words.yml`

Run each on the whole book first. «هشدار(?:های)? نادرست|هشدار(?:های)? کاذب» → هشدار بی‌دلیل (24, 43, 60, 65: check by hand); «مرز اقدام» → حد اقدام; «عمر باقی‌مانده» → زمان باقی‌مانده تا حد اقدام; «سکوت (?:پس از|بدون|یک)» → دوره بی‌خرابی; «هشدار(?:ی)? .{0,20}صدا (?:می‌|ن)» → هشدار می‌دهد; «تاریخ خرابی» → تاریخ رسیدن به حد اقدام; «روند یک خوانش» → روند یک کمیت; «مدل(?:‌های)? آموخته» → مدل یادگیری ماشین; «روزبه‌روز .{0,20}پراکنده» → از روزی به روز دیگر; «آلومینیم» → آلومینیوم; «شانس به .{0,10}درصد» → احتمال … به … درصد.
Not as a pattern: «راه‌انداز» (correct for the circuit), «ثابت شد».

## Not checked

- No source was opened (no web). W9, M17, U11 and U12 rest on what the chapter and the handover say of Keaveney, Kuhnert, Card and GE. The expert should confirm above all what the fifth array of Keaveney was.
- I calculated only the numbers used in corrected sentences and read the rest in `companion/ch69/expected/`; I did not run the program. i:46 «حدود ۱۷ هفته»: with the printed numbers $5/0.28=17.9$; the expert should look.
- M11, M16 and U10 add facts to the story (second sentence of the report, consent of the maker, state of the oven): the coordinator decides.
- M15 and U13 change safety sentences: the expert should confirm them.
- Print was read in reduced pages; doubtful places were enlarged, not every line. The web edition was not looked at. Chapters 70 to 72 were searched for a few words only. No other review of this chapter was read.
