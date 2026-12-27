# Chapter 70, language review

Counts: WRONG 13, MISLEADING 22, UNCLEAR 16, WISH 4 (55 rows). Read: every sentence of the source, the words of the 9 `.tex` files, print images p07 to p42 (printed page = image minus 1).
Place = letter of the file in `chapters/70/` and line (`j:53` = `_70-j-answer.qmd`, line 53; `m` = main file). Numbers in corrected texts come from the chapter, from `companion/ch70/`, or from a calculation shown in the row.

## The eight questions in short

1. **Words.** «مظنون», «وزن» are never defined (U1, M1). «شکایت» is still used after the lesson has replaced it (M2). «خوانش» has three meanings (M3). «شرط» and «سکوت» break the tables of volumes 9 and 10 (M4). «دفتر» is also the maker's manual (M5). «گشتن», «می‌آموزد» have a second meaning in headings (U2, U3). «رویداد»: only «حادثه» is wrong (U4). «تعویض», «دفتر خرابی», «پیش‌بینی»: one meaning each, good.
2. **Same question?** Yes, word for word in m:14 and z:3. The answer itself (j:71) does not repeat it and gives no mean time (M6). Early hints: the example 6 : 4 (M7), headings d and e (table of headings below).
3. **Verbs and probabilities.** «ثابت نمی‌کند» is used well (g:59). Too strong: W5, W6, M8, M9, M10, M11. Hadi's «بیشتر وقت‌ها» is 6 of 20 (W1).
4. **Instructions to touch.** W2, W3, W4, M12, M13, M14.
5. **Key ideas.** a, b, k, l good. c, d, e, f, g, h, j lose a condition: M15, M16, W7, W8, M13, W9, M17.
6. **Title.** Right and understandable; keep. It promises "to the failed part", which the chapter does. (Two of the ten suspects, another phantom and outside interference, are not failed parts: U1 settles it in the text.)
7. **Persons, tone.** Professions agree with `story.md`. No praise. Court words: «متهم» 2, «محکوم» 3, «تبرئه» 2, «مقصر» 3 and «دروغ» 1 (M18).
8. **Glossary, terms.** See below.

## WRONG

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| W1 | m:9 | «در دفتر خرابی، بیشتر وقت‌ها همان خراب بوده است.» | 6 of 20 is 30 per cent, not "most of the time" (table a). | «در دفتر خرابی، نام آن بیش از هر بخش دیگری آمده است.» |
| W2 | b:9 | «کسی را در اتاق نگه ندارید و کسی را برای نگاه کردن به درون نفرستید.» | First sign of the list: a person IN the machine feels heat or pain. Read as printed, nobody may go in to that person; the answer z:58 says «شخص بیرون می‌آید». | «هیچ‌کس برای پیدا کردن علت وارد اتاق نمی‌شود یا در آن نمی‌ماند. اگر کسی در دستگاه است، کمک به او و بیرون آوردنش بر هر کار دیگری مقدم است و طبق رویه اضطراری مرکز انجام می‌شود:» |
| W3 | k:31 | «همان توالی با گرادیان ضعیف‌تر» as a test for «جرقه از اتصال شل» | Asks for a repeated scan with a suspected spark in a power circuit. b:9 to b:12 forbid exactly this. | Test cell: «جای نمونه خراب در داده خام ذخیره‌شده.» Below the table: «اگر جرقه محتمل است، اسکن را تکرار نکنید: آزمون با گرادیان فقط کار سرویس‌کار مجاز است.» |
| W4 | j:53 | «برای باز کردن یک دوشاخه کافی است؛ برای بستن پرونده نه.» | A probability gives permission to open a connector. What permits it is rule 3 of lesson b. | «این احتمال برای انتخاب گام بعدی کافی است، ولی برای نوشتن علت در دفتر خرابی کافی نیست. دست زدن به دوشاخه را احتمال مجاز نمی‌کند؛ قاعده سوم @sec-ch70-b-safe تعیین می‌کند.» |
| W5 | a:9 | «در هر دو تصویر امروز هست؛ پس خرابی گذرا نبوده است.» | Two pictures do not exclude an intermittent failure; lesson h needs 14. | «در هر دو تصویر امروز هست؛ پس فقط به یک تصویر مربوط نیست. دو تصویر برای رد کردن خرابی گهگاهی کافی نیست (@sec-ch70-h-rare).» |
| W6 | c:26 | «آیا خرابی گذرا بود؟ وقتی این پاسخ را داریم، تکرار بعدی چیزی نمی‌افزاید.» | Same contradiction with lesson h: with an intermittent failure each repeat adds something. | «**نخستین** تکرار به پرسش دیگری پاسخ می‌دهد: آیا خرابی فقط در یک تصویر بود؟ اگر خرابی در هر تکرار دیده شود، تکرار بعدی میان این چهار مظنون فرقی نمی‌گذارد. خرابی گهگاهی حساب دیگری دارد (@sec-ch70-h-rare).» |
| W7 | e:47, also e:11 | «اگر پاسخ معمول باشد، باید پیش از آن نقطه گشت؛ وگرنه پس از آن.» | False for the opening. The noisy preamplifier stands AFTER the point and gives a normal answer: of the 14 normal answers in figure `ten`, 6 are this preamplifier. e:15 says so, the key idea does not. | «در وسط زنجیره ورودی معلومی بدهید: سیگنالی با اندازه ثبت‌شده، یا پرونده خامی که روزی تصویر خوب داده است. اگر خروجی کمتر از معمول باشد، خرابی پس از آن نقطه است. اگر معمول باشد، بخش‌های پس از آن نقطه اندازه سیگنال را کم نکرده‌اند؛ ممکن است هنوز نوفه بسازند. بهتر شدن تصویر با تغییر برنامه نشان نمی‌دهد که خرابی در برنامه بوده است.» In e:11 after «درست گذر می‌دهند»: «چون تصویر تاریک است و سیگنال نرسیده، باید در نیمه اول جست‌وجو کرد:» |
| W8 | f:52 | «وزن هر مظنون را در احتمال همان پاسخ ضرب کنید … پاسخ معمول وزن را کم می‌کند، ولی به صفر نمی‌رساند.» | The condition of the probability is missing, and the second sentence is false for the pulse: a normal answer raises its share from 67 to 95 per cent (f:24). | «پس از هر پاسخ، وزن هر مظنون را در احتمال آمدن همین پاسخ، اگر همان مظنون خراب باشد، ضرب کنید و سهم‌ها را از نو حساب کنید. پاسخی که برای یک مظنون کم‌احتمال است سهم آن را کم می‌کند، ولی آن را حذف نمی‌کند. یک ردیف برای علت ناشناخته نگه دارید.» |
| W9 | h:49 | «اگر پاسخ‌ها با هیچ ستونی نخواندند، فرض یک خرابی را کنار بگذارید.» | h:33 gives three explanations; the key idea keeps one. | «اگر پاسخ‌ها با هیچ ستونی نخواندند، سه چیز ممکن است: دو خرابی، علتی بیرون از فهرست، یا آزمونی که نادرست انجام شده است.» |
| W10 | d:19 | «یک دقیقه بها دارد و گاهی چهارده دقیقه یا بیشتر صرفه‌جویی می‌کند.» | Counted from the two orders: pulse (4 cases) 16 against 15 min; phantom (1 case) 1 against 16; the other 3 are equal. The saving is always 15. | «دلیل: از هشت مورد، نگاه نخست در چهار مورد یک دقیقه بیشتر می‌برد، در یک مورد ۱۵ دقیقه کمتر، و در سه مورد فرقی ندارد.» |
| W11 | f:59 with z:66 | «وزن‌ها پس از آن پاسخ چه تغییری می‌کنند؟» … «هیچ.» | By the rule of the lesson all weights are multiplied by 0.7; the SHARES stay. | Question: «سهم مظنون‌ها پس از آن پاسخ چه تغییری می‌کند؟» Answer: «هیچ؛ همه وزن‌ها در ۰٫۷ ضرب می‌شوند و نسبت آن‌ها همان می‌ماند.» |
| W12 | j:69 | «و نه مظنون دیگر همان ۱۴ بار» | «نه» reads "and not another suspect" (trap list), and 14 is the total, not the count of each. | «و ۹ مظنون دیگر روی هم همان ۱۴ بار» |
| W13 | j:67 | «هر دو یک کار می‌کنند: سیگنال و نوفه را از هم جدا می‌کنند.» | Recording noise alone gives no signal. | «هر دو به یک پرسش پاسخ می‌دهند: آیا نوفه زیاد شده است؟» |

## MISLEADING

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| M1 | d:31, f:3, f:11 | «وزن» | First used in a:44, calculated with in d and f, never defined. A reader takes it for probability, or for kilograms. | c:32, after the counts: «تعداد دفعه‌هایی را که دفتر خرابی به یک مظنون نسبت داده است، **وزن** آن مظنون می‌نامیم. سهم آن برابر است با وزن آن تقسیم بر مجموع وزن مظنون‌های مانده.» |
| M2 | a:44, j:24 (caption) | «خود شکایت هیچ‌یک …»، «ده مظنون یک شکایت می‌سازند» | Lesson a has just turned the complaint into a «نشانه خرابی». | a:44 «پس این نشانه خرابی به‌تنهایی هیچ‌یک از آن‌ها را کنار نمی‌گذارد.» Caption: «ده مظنون یک نشانه خرابی می‌سازند، ولی سیگنال و نوفه آن‌ها یکی نیست. مربع سبز هفته پیش است.» |
| M3 | m:36, k:62 | «روند یک خوانش»؛ «کدام خوانش می‌گوید …» | Table of 69: one value has no trend. In this chapter «خوانش» is the readout of a sequence (e:33, k:52, n:6). | «روند یک کمیت پیش از خرابی …»؛ «کدام مقدار خوانده‌شده نشان می‌دهد کدام ورودی رخ داده است؟» |
| M4 | h:13; h:21, h:55, n:50 | «قاعده سکوت»؛ «**شرط**ها» | Settled: «دوره بی‌خرابی» (69); «شرط» is a requirement, a condition is «وضعیت» (62). | «همان قاعده دوره بی‌خرابی در @sec-ch69-i-proof برقرار است.»؛ «سپس جدول پیش‌بینی را برای وضعیت‌های کار دستگاه می‌نویسیم، نه فقط برای بخش‌ها.» and «وضعیت» in the other places. «شرط آن این است» (e:35) stays. |
| M5 | l:30, l:34, l:36 | «دفترهای راهنما»، «دفتر راهنما» | «دفتر» is the log of failures. | «کتابچه‌های راهنما»، «کتابچه راهنما» |
| M6 | j:71 | «**پاسخ:** نخست سیگنال و نوفه را …» | Does not say "mean" or "shortest time", which the question asks. | «**پاسخ:** برای آنکه بخش خراب، به طور میانگین، در کمترین زمان پیدا شود، نخست سیگنال و نوفه را جدا از هم از دو پرونده موجود می‌خوانیم. با عددهای این داستان، میانگین زمان تا ماندن یک مظنون ۱۵ دقیقه است.» Then the present last two sentences. |
| M7 | g:24 | «۶ بار خود ماژول و ۴ بار اتصال آن» | Exactly the counts of preamplifier (6) and cable connection (4) in table a, two lessons before the answer. The reader sees who is meant. | Take other numbers, e.g. «۷ بار خود ماژول و ۳ بار اتصال آن»: $7/(7+3\times0.8)=0.74$; with the old part back $7/(7+3\times0.8\times0.2)=0.94$; self-test 1: 0.70. Change also g:30 (about one in four), z:14 and z:68. If 6 : 4 stays, say openly in j:59 that it was the same pair. |
| M8 | h:7, h:13, z:15 | «چند تصویر خوب لازم است تا بگوییم خرابی رفته است؟ … چهارده تصویر.»؛ summary «14 تصویر خوب» | Reads as a proof, and as a number for every failure. | h:13: «چهارده تصویر. اگر خرابی مانده بود، احتمال چنین رشته‌ای فقط ۴٫۴ درصد بود. این رفتن خرابی را ثابت نمی‌کند؛ ماندن آن را کم‌احتمال می‌کند.» Summary: «$14$ تصویر خوب، اگر پیش‌تر یکی از هر پنج تصویر خراب بود (حد ۵ درصد)». Self-test h:54: «چند تصویر خوب پشت سر هم لازم است تا احتمال آن، بدون تعمیر، کمتر از ۵ درصد باشد؟» |
| M9 | j:47 to j:53 | «سهم اتصال چنین است: 0.99»؛ «و با ردیف … ۰٫۸۷» | A layman reads 99 per cent certain. The number compares only two suspects and rests on two assumed probabilities. | «اگر علت حتماً یکی از این دو مظنون باشد، سهم اتصال ۰٫۹۹ است. اگر علت ناشناخته را هم، با وزن ۱ و احتمال ۰٫۵، در حساب بیاوریم، ۰٫۸۷ می‌شود. هر دو عدد به احتمال‌هایی بستگی دارند که فرض کرده‌ایم.» In z:13: «$0.99$ بدون علت ناشناخته؛ $0.87$ با آن». |
| M10 | g:36, g:44 | «بسیار بیشتر می‌شود»؛ «ماژول پیشین در این مثال سالم است» | From 0.65 to 0.90 is the result, and "sound" follows only from the assumption that a failed module always shows the failure. | Caption: «اگر خرابی همراه ماژول پیشین برگردد، احتمال خراب بودن آن در مثال ما از ۰٫۶۵ به ۰٫۹۰ می‌رسد. اگر برنگردد، اتصال، برق، تنظیم یا زمان نشانه خرابی را از میان برده است.» g:44: «اگر برنگشت، در این مثال ماژول پیشین سالم است، چون فرض کردیم ماژول خراب همیشه خرابی را نشان می‌دهد. خرابی گهگاهی این فرض را برآورده نمی‌کند.» |
| M11 | l:24 | «نمونه‌ای دارد که درس @sec-ch70-g-swap را تأیید می‌کند» | One case confirms nothing, and it is about a wrong adjustment, not about an exchange. | «همان گزارش نمونه‌ای دارد از خرابی‌ای که خود سرویس ساخته بود: …» |
| M12 | b:49 | «حالا محل بی‌خطر است» | A promise, made to a reader who stands beside a machine. | «فرض کنید هیچ‌یک از این نشانه‌ها دیده نشده و وضع دستگاه ثبت شده است.» |
| M13 | g:32 (heading), g:34, g:59, z:14 | «ماژول پیشین را دوباره وصل کنید»؛ «اگر بی‌خطر است، ماژول پیشین را برگردانید» | An order in a heading; the prohibition comes 12 lines later. «اگر بی‌خطر است» leaves the judgement to the reader. | Heading: «آزمون برگشت: خرابی با کدام ماژول می‌آید؟» Put the warning box directly under it. g:34: «راه جدا کردن این دو ساده است و معمولاً فراموش می‌شود: ماژول پیشین، با همان دقت، دوباره وصل می‌شود.» Key idea, last sentence: «اگر ماژول پیشین هیچ نشانه‌ای از داغ شدن، سوختن، رطوبت یا قطع حفاظت ندارد و رویه اجازه می‌دهد، برگرداندن آن نشان می‌دهد خرابی همراه آن می‌آید یا نه.» Summary: «برگرداندن ماژول پیشین، فقط با شرط‌های @sec-ch70-g-swap». |
| M14 | g:53 | «یک بار فقط دوشاخه را بیرون بیاورید و جا بزنید و آزمون را تکرار کنید. در مدار توان این کار فقط در رویه سازنده جا دارد. اگر خرابی رفت، …» | An order to the reader; «اگر خرابی رفت» attaches to the power circuit; and b:31 has forbidden moving a cable because it hides the failure. One sentence must separate the two. | «در مدار کم‌توان گیرنده دستگاه رومیزی، هادی پس از خاموش و جدا کردن فرستنده، پیش از تعویض یک بار فقط دوشاخه را بیرون می‌آورد و جا می‌زند و آزمون تکرار می‌شود. اگر خرابی برود، اتصال مظنون اصلی است و هنوز ماژول تازه لازم نیست. فرق این کار با تکان دادن کابل (@sec-ch70-b-safe) این است که داده پیش از آن ثبت شده، فقط یک چیز عوض شده و نتیجه با عدد سنجیده می‌شود. در مدار توان، این کار فقط در رویه سازنده جا دارد.» |
| M15 | c:40 | «اگر همه یک پاسخ را پیش‌بینی می‌کنند، آزمون را انجام ندهید.» | Read alone it cancels re-tests and safety tests. «همه» of whom? | «اگر همه مظنون‌های باقی‌مانده یک پاسخ را پیش‌بینی می‌کنند، آن آزمون به یافتن بخش خراب کمکی نمی‌کند. آزمون‌های ایمنی و آزمون دوباره دلیل دیگری دارند.» |
| M16 | d:57 | «آزمون بعدی آن است که پاسخ‌هایش در هر دقیقه مظنون‌ها را بیشتر تقسیم کنند.» | Loses both limits of d:51 to d:53: only permitted tests, and a rule that is not always the best. | «میان آزمون‌های مجاز، معمولاً آزمونی را نخست انجام دهید که $H$ آن تقسیم بر زمانش بیشتر است. این قاعده همیشه بهترین ترتیب را نمی‌دهد. آزمونی یک‌دقیقه‌ای …» |
| M17 | j:75 | «… نیمی از خبر را پنهان می‌کند. نخست هر کمیت را جدا بخوانید.» | «نیمی از خبر» is a picture with a number; the order "first" is true only because the files were there and cost 2 minutes. | «نسبت دو کمیت نشان نمی‌دهد کدام یک عوض شده است. اگر داده هر دو موجود است، هر کمیت را جدا بخوانید. آزمون نخست لازم نیست بخش خراب را به‌تنهایی نشان دهد؛ کافی است مظنون‌ها را در زمان کم خوب تقسیم کند.» |
| M18 | a:13, a:55, d:19, f:24, h:3, h:31, h:49, j:75, z:5, z:43 | «متهم»، «محکوم»، «مقصر»، «تبرئه»، «دروغ» | Court words, four of them in key ideas, self-tests and the summary. They also bring back "the guilty part" for a cable. | a:13 «ولی هنوز علت شمرده نمی‌شوند»؛ a:55 «چرا این ثابت نمی‌کند که نرم‌افزار علت است؟»؛ d:19 «با آنکه فانتوم فقط یک بار از هشت بار علت بوده است»؛ f:24 «پاسخ معمول کابل را حذف نمی‌کند؛ سهم آن را کم می‌کند.»؛ h:3 «هیچ آزمونی نادرست نبود»؛ h:31 «سالم بود»؛ h:49 «سالم بودن مظنون را نشان نمی‌دهد»؛ z:5 «هیچ مظنونی را به‌تنهایی مشخص نمی‌کند» and «به احتمال زیاد ماژول سالمی به کارخانه می‌رفت»؛ z:43 «کابل خراب نبود». |
| M19 | a:11, a:13 | «دایره فانتوم در همان جا … است.» / «فانتوم را کسی جابه‌جا کرده است.» | Contradiction inside one lesson, and the clue is not in the opening. What is needed is: somebody handled it, so it may be another one. | a:13: «نرم‌افزار تازه نصب شده است. فانتوم را هم کسی از دستگاه بیرون آورده و دوباره گذاشته است؛ شاید فانتوم دیگری باشد.» In m:7 add: «در این هفته فانتوم یک بار از دستگاه بیرون آمده است.» |
| M20 | b:25 | «پذیرش بیمار تا پایان آزمون دوباره متوقف می‌ماند.» | The end of a test is not a passed test. | «پذیرش بیمار متوقف می‌ماند تا آزمون دوباره همه حدهای پذیرش را برآورده کند و مسئول دستگاه آن را ثبت کند.» h:45, last sentence: «دستگاه تا پایان تعمیر و برآورده شدن آزمون دوباره به کار گرفته نمی‌شود.» |
| M21 | k:15, k:21 | «خواندن وضع آب و برق ساختمان؛ هم‌زمان خبر دادن به مرکز خدمات»؛ «این نشانه جست‌وجو را پایان می‌دهد» | Calling comes second in the row although helium is being lost; the second sentence stops a search but starts nothing. | «نخست خبر دادن به مرکز خدمات؛ سپس خواندن وضع آب و برق ساختمان»؛ «با این نشانه جست‌وجو پایان می‌یابد و رویه اضطراری @sec-ch65 آغاز می‌شود.» |
| M22 | j:47, figure `minutes`, z:5 | «روی هم **۱۸ دقیقه**»؛ «تا ماندن یک مظنون» | The question says «پیدا شود». The time of the confirmation (20 min for the cable, more for A-B-A) is in no number. | After j:47: «این زمان تا ماندن یک مظنون است؛ زمان تأیید در آن نیست، در هیچ‌یک از ترتیب‌های @fig-ch70-minutes هم نیست.» |

## UNCLEAR

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| U1 | a:3 | «بخش‌های مظنون» | The main word of the chapter has no definition; two of the ten are not parts. | «**مظنون** بخشی از زنجیره یا عاملی بیرون از آن است که اگر فقط همان خراب یا نادرست باشد، نشانه خرابی را می‌سازد، و هنوز هیچ آزمونی آن را کنار نگذاشته است.» |
| U2 | b:1, a:58, figure `map`, h:1, h:37, z:16 | «چه وقت نباید گشت؟»، «دست بکشیم» | In a table of contents «گشت» is also "turn", "become", "patrol". | «چه وقت نباید عیب‌یابی کرد؟»؛ «چه وقت جست‌وجو را پایان دهیم؟» |
| U3 | c:1, b:49, z:10, z:62, z:68 | «یک آزمون چه می‌آموزد؟»، «تعویض هیچ چیز نیاموخته است» | «آموختن» is learn and teach; a test does neither. | «یک آزمون کدام مظنون‌ها را از هم جدا می‌کند؟»؛ «این تعویض میان دو مظنون فرقی نگذاشته است.» |
| U4 | m:32 | «چه چیزهایی می‌توانند این حادثه را بسازند؟ اینجا حادثه رخ داده است» | A picture with more noise is no accident; 62 says «رویداد ناخواسته». | «چه چیزهایی می‌توانند این رویداد ناخواسته را بسازند؟ اینجا رویداد رخ داده است و باید شاخه‌ای را پیدا کنیم که به آن رسیده است.» |
| U5 | m:3 | «یک عدد چاپ می‌کند. امروز این عدد …» | The most important quantity of the chapter is named only in the caption. | «… و نسبت سیگنال به نوفه تصویر را چاپ می‌کند. امروز این نسبت نصف هفته پیش است» |
| U6 | b:27 | «خاموش بودن دستگاه هم خازن را خالی و جدا بودن از برق را ثابت نمی‌کند» | Garden path: "being off … makes the capacitor empty". A safety sentence. | «خاموش بودن دستگاه نه خالی بودن خازن را ثابت می‌کند و نه جدا بودن از برق را» |
| U7 | c:18, figure `dark` | «سیگنال معلوم، ضعیف، در سیم‌پیچ» with the answer «**ضعیف**» | One word for the size of the input and for the bad answer. In c:16 «هست / نیست» has no subject. | «سیگنال معلوم کوچک در سیم‌پیچ»؛ c:16: «فانتوم هست / **فانتوم نیست**» |
| U8 | c:32, d:25, d:39, d:62, z:23, z:141, z:147 and others | «نوار»، «تکه»، «می‌بُرد» | Fine as a comparison in lesson c; later in questions, a rule, a table head and a derivation they stand for the term. z:23 itself changes to «گروه». | After c:36 «مظنون‌ها را به گروه‌های … تقسیم می‌کند»؛ «سهم گروه‌ها»؛ column «گروه‌ها»؛ exercise 1: «۳۲ مظنون هم‌وزن را به دو گروه ۱۶تایی تقسیم می‌کند». |
| U9 | g:24 to g:30 | «پس از تعویضی که کمک کرده است:» 0.65؛ «و دستگاهی که رفته، اتصال بد خود را هنوز دارد» | The ratio has no name. No machine has gone anywhere, and the connection works at this moment. | «پس از تعویضی که نشانه خرابی را برده است، احتمال خراب بودن خود ماژول چنین است:»؛ «در این حالت عیب اتصال در دستگاه مانده است و ممکن است دوباره خرابی بسازد.» |
| U10 | j:32, figure `ten` | «نوار را به ۶، ۱۲ و ۲ می‌بُرد» | Which answer is which? The colours have no key either. | «خواندن سیگنال و نوفه بیست خرابی را سه گروه می‌کند: در ۶ مورد سیگنال کم شده است، در ۱۲ مورد نوفه زیاد شده است و در ۲ مورد هر دو بسیار کم شده‌اند.» Caption: add «رنگ‌ها فقط گروه‌ها را از هم جدا می‌کنند.» |
| U11 | j:67, z:72, figure `ten` | «هر دو تقویت‌کننده خاموش» | Which two? The chapter has four amplifiers. | «با تقویت‌کننده گرادیان و تقویت‌کننده فرستنده خاموش» |
| U12 | j:57 | «کابل میان کلید فرستنده و گیرنده و پیش‌تقویت‌کننده»؛ the sentence «پیش از هر جابه‌جایی …» after the three exchanges | Three nouns after «میان»; the safety condition comes after the act. | «هادی پیش از هر جابه‌جایی فرستنده را خاموش و جدا می‌کند. سپس **فقط** کابلی را که از کلید فرستنده و گیرنده به پیش‌تقویت‌کننده می‌رود با کابلی سالم عوض می‌کند.» and delete the later sentence. |
| U13 | k:16, k:40, k:54 | «هر درجه ۲۵۵۵ هرتز؛ بسامد مرجع با ساعتی جدا»؛ «بدون پالس می‌ماند؟ با ۵۰ اهم می‌رود؟»؛ «ساعت، میدان، گرادیان» | Telegraph style; «ساعت» hour or clock. | «دمای آهنربا (با هر درجه سلسیوس گرم‌تر، حدود ۲۵۵۵ هرتز کمتر)؛ مقایسه بسامد مرجع با مرجعی دیگر»؛ «آیا خط بدون پالس هم هست؟ آیا با مقاومت ۵۰ اهم به جای سیم‌پیچ ناپدید می‌شود؟ …»؛ «ساعت کنسول» |
| U14 | n:30, n:34, n:48 | «گرادیان … می‌ایستد»؛ «با حسگر سیم‌پیچ خراب»؛ «برنامه‌ای برای او بنویسید» | A gradient does not stop; is the sensor or the coil failed?; «برنامه» is software here. | «قطع خودکار دما در اسکن طولانی»؛ «اگر حسگر دمای سیم‌پیچ خراب باشد»؛ «طرحی برای این دو ساعت بنویسید» |
| U15 | l:36 | «خرابی‌هایی با علت **تأییدشده**، که مدل پیش از تعمیر ترتیب آزمون‌ها را بگوید» | The clause has no link to its noun. | «آزمون لازم چیز دیگری است: مدل باید پیش از تعمیر، برای خرابی‌هایی که علتشان بعداً تأیید می‌شود، ترتیب آزمون‌ها را پیشنهاد کند. سپس باید زمان، تعداد سفرها و تعداد قطعه‌های سالم تعویض‌شده را با کار سرویس‌کاری بدون آن دستیار مقایسه کرد.» |
| U16 | z:84, z:60, z:157, z:174 | «پس از مظنون ۳ و سپس ۲، مظنون ۵»؛ «کسی را کنار نمی‌گذارد»؛ «آزمون پایداری»؛ «بدون حافظه نوشته شد» | Weights used as names; a person; stability; "without memory". | «پس از آزمودن مظنون با وزن ۳ و سپس مظنون با وزن ۲، مظنون با وزن ۵ …»؛ «هیچ مظنونی را»؛ «حساسیت به عددهای فرضی»؛ «که نتیجه‌های میانی را ذخیره نمی‌کند» |

## WISH

- **S1** m:11: Zohreh's proposal is the only one without a time, and the reader is asked to compare times. Add the time assumed by the story or «زمان آن را نمی‌دانیم».
- **S2** n:24 «کاری است که بیشتر کاربران نخست می‌کنند»: no source. → «سطر سوم کاری است که شاید نخست به ذهن برسد.»
- **S3** Settled words: l:11, l:15 «رادیویی» → «سیم‌پیچ‌های RF», «ماژول RF»; k:55 «تضاد» → «کنتراست»; l:22 «شایع‌ترین علت توقف» → «بیشترین علت ازکارافتادگی» («توقف» is the safety stop); l:34 «تعمیرکاران» → «سرویس‌کاران»; l:28 «دستیارهای آموخته» → «دستیارهای مبتنی بر مدل زبانی»; l:40 «آمار داوری‌شده» → «آماری در مقاله داوری‌شده»; k:62 «رویداد بالایی» → «رویداد بالا»; k:1 and k:3 «نشانه» → «نشانه خرابی» (k:30 has «فانتوم نشانه‌دار»).
- **S4** d:51 «سر دستگاه» → «کنار دستگاه»; d:53 «با هیچ $H$ی» → «با هیچ مقداری از $H$»; a:21 «چه کسی متوجه شد» → «کدام حسگر متوجه شد»; e:43 «می‌گوید برنامه می‌تواند» → «فقط نشان می‌دهد که برنامه می‌تواند».

## Headings, read alone in order

Nothing names the cable. But d and e together tell the attentive reader "not the most probable one; use the stored data", which is the answer.

| Lesson | Now | Judgement | Proposal |
|---|---|---|---|
| a, f | | good | keep |
| b | چه وقت نباید گشت؟ | U2 | چه وقت نباید عیب‌یابی کرد؟ |
| c | … یک آزمون چه می‌آموزد؟ | U3 | جدول پیش‌بینی: یک آزمون کدام مظنون‌ها را جدا می‌کند؟ |
| d | دقیقه‌ها: محتمل‌ترین مظنون همیشه نخست نیست | gives away that Hadi is wrong; «همیشه نخست نیست» can also be read "is never first" | احتمال و زمان: ترتیب آزمون‌ها |
| e | وسط زنجیره: سیگنال معلوم و داده ذخیره‌شده | «داده ذخیره‌شده» is the winning test | آزمودن نیمی از زنجیره با ورودی معلوم; also in figure `map` |
| e:5 | از بیرون چیزی معلوم وارد کنید | an order | سیگنال معلوم به جای فانتوم |
| g | تعویض به جای آزمون، و دام آن | good; but «دام» is a picture | تعویض به جای آزمون: چقدر می‌توان به آن اعتماد کرد؟ |
| g:32 | ماژول پیشین را دوباره وصل کنید | M13 | آزمون برگشت: خرابی با کدام ماژول می‌آید؟ |
| h | … و وقت دست کشیدن | U2 | خرابی گهگاهی، دو خرابی هم‌زمان و پایان جست‌وجو |
| j | پاسخ: دو دقیقه، بدون دست زدن به دستگاه | solves the puzzle in the table of contents (in 2 minutes, untouched) | پاسخ: کدام آزمون نخست؟ |
| k | درس تکمیلی: نشانه‌ها در زیرسامانه‌های دیگر | S3 | درس تکمیلی: نشانه‌های خرابی در زیرسامانه‌های دیگر |

Boxes, captions of the opening and the map caption: clean. The sentence «روشنایی آن را چنان تنظیم می‌کند …» (m:3) is the fair clue; it must stay.

## Terms: additions to the table of volume 10 (binding for 71 and 72)

| Concept | Write | Meaning in one line | Never / remark |
|---|---|---|---|
| complaint | شکایت | words of the user, not yet precise | for the precise symptom |
| symptom | نشانه خرابی | what differs from the sound state; not the cause | «علامت» (title of old 71 «علامت←علت←درمان» → «نشانه خرابی، علت، تعمیر»), «نشانه» alone beside a phantom |
| suspect | مظنون | a part, or an outside factor, that alone could make the symptom and is not yet excluded | «متهم», «مقصر». 38 (i:5, i:7) uses it for possible causes of a phase jump, with «گناه» → «علت‌های ممکن»: change there. «نامزد» (69) is a CHANGE that may be the cause |
| failed part | بخش خراب | what the search ends with, after confirmation | «بخش معیوب» (glossary row of 55) |
| defect; failure; cause | عیب؛ خرابی؛ علت | what is wrong inside; the lost function; why it came | as in 62, 67, 69 |
| to exclude a suspect | کنار گذاشتن مظنون | its prediction contradicts the answer, and the answer is taken as certain | «رد کردن», «تبرئه», «خط زدن». For a coil taken out of use: «از کار بیرون گذاشتن» |
| test (of the search) | آزمون | an act whose possible answers were written before | for the exchange: «آزمون با تعویض» |
| answer of a test | پاسخ | what came | «نتیجه» (69: follows from the cause) |
| normal / weak answer | معمول / ضعیف | against the value of the acceptance day | «سالم» for a value: «مقدار روز پذیرش» |
| weight | وزن | count of a suspect in the log, or an assumed number; needs no sum of 1 | احتمال |
| share | سهم | weight over the sum of the weights; the probability, if the list is complete | «سهم» without «از مظنون‌های مانده» at first use |
| value of a test | ارزش آزمون، $H$ | mean number of halvings | «دقت آزمون» |
| known signal | سیگنال معلوم | input of recorded size | |
| unknown cause | علت ناشناخته | row for what nobody thought of | |
| exchange; put the old part back | تعویض؛ برگرداندن ماژول پیشین | | «جایگزینی», «سواپ» |
| reseat a connector | بیرون آوردن و جا زدن دوباره دوشاخه | an act of its own, recorded separately | |
| confirmed cause | علت تأییدشده | the failure went and came with the part | «علت قطعی» |
| intermittent failure | خرابی گهگاهی | present in part of the time | «گذرا» only for something that happened once |
| state in which a failure appears | وضعیت | scan, temperature, time of day | شرط |
| no fault found | عیبی پیدا نشد | result of an examination, no proof of a sound part | «بدون یافتن عیب» (glossary, l:26): two names for one thing |
| log of failures | دفتر خرابی | as in 67 | the maker's book: «کتابچه راهنما» |
| time limit of the search | مهلت جست‌وجو | written before the start | «حد» alone (h:39) |

## Glossary

Corrected definitions:

- `symptom of a fault` → «آنچه دیده، شنیده، بوییده یا اندازه گرفته می‌شود و با حالت سالم فرق دارد؛ خود علت نیست.» (smell is one of the signs of lesson b; add it in a:15 too)
- `fault finding` → «کم کردن فهرست مظنون‌ها با آزمون تا یک مظنون بماند، و سپس تأیید آن.» (one that is left is not yet confirmed, j:55)
- `prediction table` → «جدولی که پیش از آزمون نوشته می‌شود و نشان می‌دهد اگر فقط یک مظنون معین خراب باشد، هر آزمون چه پاسخی می‌دهد.» (now the table itself writes)
- `substitution test` → add «رفتن نشانه به‌تنهایی خراب بودن بخش پیشین را ثابت نمی‌کند.»
- `intermittent fault`: good.
- `no fault found` → fa «عیبی پیدا نشد»; «نتیجه بررسی‌ای که در آن عیبی در بخش گزارش‌شده پیدا نمی‌شود؛ سالم بودن آن را ثابت نمی‌کند.»
- `half-split method` (55) → «انتخاب آزمونی که مجموع احتمال خرابی را در دو طرف خود تا حد ممکن برابر کند؛ سپس تکرار آن در طرفی که خراب است.» («معیوب», table of 67)

New rows:

```csv
en,fa,abbr,notes,first_chapter
suspect (fault finding),مظنون,,بخش یا عاملی که اگر فقط همان خراب یا نادرست باشد نشانه خرابی را می‌سازد و هنوز با آزمون کنار گذاشته نشده است.,70
weight of a suspect,وزن مظنون,,تعداد دفعه‌هایی که دفتر خرابی یک مظنون را علت تأییدشده نوشته است، یا عددی فرضی به جای آن؛ سهم مظنون از تقسیم آن بر مجموع وزن‌ها به دست می‌آید.,70
value of a test,ارزش آزمون,,میانگین تعداد نصف کردن‌های فهرست مظنون‌ها که پاسخ یک آزمون با آن برابر است.,70
known signal test,آزمون سیگنال معلوم,,دادن سیگنالی با اندازه ثبت‌شده به میانه زنجیره و مقایسه خروجی با مقدار روز پذیرش؛ نوفه را جداگانه باید سنجید.,70
confirmed cause,علت تأییدشده,,علتی که با رفت و برگشت خرابی همراه همان بخش یا با آزمونی جداگانه تأیید شده است.,70
failure log,دفتر خرابی,,دفتری که برای هر خرابی نشانه، آزمون‌ها، پاسخ‌ها، علت تأییدشده و زمان‌ها را نگه می‌دارد.,67
```

«suspect», «weight», «known signal» then need their bold first use with the English name in a:3, c:32 and e:11.

## Print (page = number of the image)

- p27: figure `ten` stands alone on a page with a third of it empty, one page after its first sentence and in the middle of the search. p08, p09, p12, p15, p24, p30: a quarter or more of the page is empty, mostly because a table moved on; p09 and p12 end with a colon or a question and no table.
- p21/p22: figure `swap` is cited on p21 but stands after the formula on p22: put it directly after g:34.
- p23: `**شرط**ها` prints correctly joined, but bold only in half of a word. It goes with M4.
- p18/p19: «ضرب کنید:» ends a page and the table begins the next.
- p26: labels «۵، ۶، ۷، ۸ و ۱۰» of figure `plane` stand outside the frame at the right; readable.
- p38, p39: answers of three questions run on in one block (same remark as for 58, 59, 69).
- p39, exercise 70.7: two long sums stretch the lines → displays. p40, derivation 2, third item: four formulas in one item → display.
- p36, summary table: the last cell and that of «کجای زنجیره؟» are empty → «پنج دقیقه برای پرونده خام» and «همیشه پیش از آزمون». Signs, units and numbers: none on the wrong side.
- `?@sec-…` is normal in a draft.

## New recurring faults, for all writers

1. "Most of the time" for the most frequent of many: 6 of 20 is not «بیشتر وقت‌ها».
2. A key idea of the kind "normal answer: look before this point" is tested on the failures of the opening scene (here: more noise, equal size).
3. A probability never permits an act on hardware; the safety rule does.
4. "Send nobody in" names the person who already lies in the machine.
5. A table of tests is read against the chapter's own list of forbidden repeats (spark, heat).
6. A lesson that says «گذرا نبوده است» after two trials is compared with the lesson that calculates how many trials are needed.
7. The numbers of a "general" example must not be those of two suspects of the story.
8. A share between listed suspects is printed with the sentence «اگر علت یکی از این‌ها باشد».
9. A product with $q$ changes every weight; what stays equal is the share.
10. A saving "14 minutes or more" is counted case by case.
11. «می‌آموزد» (learns, teaches) and «گشت» (turned, searched) do not stand in a heading.
12. A time "to the last suspect" is not the time to the confirmed part: say which one the question means.
13. Court words («متهم», «محکوم», «تبرئه», «مقصر») are nicknames for technical statements.

## For `picture-words.yml`

«تبرئه (?:نمی‌)?کند» → کنار نمی‌گذارد؛ سهم آن را کم می‌کند. «محکوم (?:نمی‌)?کند|متهم» → علت است / نیست. «مقصر» → علت؛ خراب. «آزمون(?:ی)? دروغ» → پاسخ نادرست. «قاعده سکوت» → قاعده دوره بی‌خرابی. «نیمی از خبر» → یکی از دو کمیت. Run each on the whole book first.

## Not checked

- Sources of lesson l and numbers taken from other chapters (15, 26, 30, 36): only the wording. The physics of the ten rows of table `ten`.
- Whether chapters 25, 34, 35 and 58 say what the rows of lesson k say; W3 and M21 rest on the chapter's own box.
- Numbers recalculated by hand: d (both orders), f, g, h, j:32, j:41 to j:53, exercises 1, 2, 5, 6, 7. Not recalculated: the 400 random sets and the means of figure `minutes`; there I only compared the text with `companion/ch70/expected/d_robust.txt`.
- The numbers proposed in M7 are calculated here only, not with the program.
- The page images were written again at 16:45 while I was reading; the source had not changed since 16:40, so I did not look at all pages a second time.
