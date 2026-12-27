# Chapter 56, language review

Counts: 18 WRONG, 25 MISLEADING, 14 UNCLEAR, 3 WISH. Places are `file:heading` of `chapters/56/_56-X-*.qmd` (a, b, c …), "main" = the chapter file, "z" = closing.
Pages are the numbers of the images `p-pNN.png`. Pasted text keeps the present letters ب and پ; see M1.

## The eight questions in short

1. **Words of quality work.** Table below, binding for 61, 71, 72, 75. «محموله» stays the word for a batch.
2. **Same question?** No (W9). The opening asks about the other nine magnets; the answer and the summary give 91 rings, which includes magnet 7. "Open" and "replace" are mixed. The map and the headings give nothing away. **Lesson e does** (W5): it says that the coating of all cubes of delivery پ was changed, two lessons before "glue or cubes?".
3. **Which magnet, ring, delivery?** Mostly clear in the text. Weak points: ب and پ differ by two dots and carry the whole argument (M1); ring number and place in the magnet are both «حلقه N» (U1); magnet 3 is missing from the list in b (W4). Digits and Latin letters: no reversed pair found in print.
4. **Invented or fact?** Named well in main, g (caption), studio and z. Missing where the first strength (10 MPa) and the 2 MPa demand stand (W8). Law: no sentence certifies, but the repair book reads as compliance (M19), and three sentences say what the unread standard contains (W13).
5. **Permission?** The oven range contradicts chapter 26 (W1). The warning box can be read as "with tools and a supervisor, go ahead" (M11). The audit exercise tells one to pick up a magnet (M12). An exercise puts a steel bolt beside the magnet without a warning (M13).
6. **Key ideas.** a (W10), b (M23), c (W11), e (M2), f (M5) and j (W13) lose a condition or say something else. "No fault found = no fault" returns in «آهنربای سالم» (M3).
7. **Title and headings.** Table below.
8. **Studio.** Tasks 3, 4 and 5 are two tasks each or unclear; text for all six below. One datum is missing (W14).

## WRONG

**W1** d «لبه‌ها، نه وسط», figure `window`, guess box, c table `links`. The cubes are cured at 80 °C, allowed range 70 to 90 °C. Chapter 26 (b-grade) says that the finished magnet must never be warmer than 80 °C «در ساخت، انبار و حمل», and that during building the temperature «باید بسیار کمتر از ۸۰ درجه بماند». A reader would copy a cure that can demagnetise the cubes. Either lower the numbers (the expert should confirm them) or use a glue that cures cold. With invented numbers:
«زهره بازه‌ای پیشنهاد می‌کند: ۴۰ تا ۶۰ درجه سلسیوس، ۳ تا ۶ ساعت، با دماسنج روی خود حلقه. حد بالا را چسب تعیین نمی‌کند، مکعب تعیین می‌کند: هنگام ساخت، دما باید بسیار کمتر از ۸۰ درجه بماند (@sec-ch26). این عددها فرض آموزشی‌اند، نه دستور چسب‌کاری.»
Guess box and table `links`: «۵۰ درجه، چهار ساعت». Figure: axes 30 to 70 °C and 0 to 8 h, rectangle 40 to 60 and 3 to 6, point (50, 4). z «بازه پخت» stays in the list of assumptions.

**W2** a:3, first row of `stages`, z summary table row 1. Now: «فقط چسبشان ضعیف بود», «روز تحویل: ضعیف … شکستن یک نمونه چسب‌خورده». Lessons e and g say the opposite: fresh joints with پ hold 10 MPa, and breaking 300 fresh ones shows nothing. On the day of delivery the joint was strong, but it did not withstand moisture.
- a:3 → «مکعب‌ها آن روز سر جای خود بودند. عیب در اتصال چسب بود: هنوز نگه می‌داشت، ولی دوام نداشت. نقشه میدان جای مکعب را نشان می‌دهد، نه دوام چسب را.»
- row 1 → `| روز تحویل | محکم، ولی بی‌دوام | درست | شکستن نمونه پس از گرما و رطوبت |`
- z → «نقشه میدان روز تحویل درست بود؛ آزمون نهایی دوام چسب را نمی‌سنجد»

**W3** i «احتمال عیب …». Lesson d and this paragraph say that every session left its own numbered witness piece. Then the probability for magnet 3 is not "about 63 per cent": its own piece has been broken and its value is known. In `series.py` the 19 values stand in the order of the sessions (the text itself uses this order for the last four of ب). The last one, the session of ring 251, is **3.3 MPa: above the demand.** The same holds for the five sessions of magnet 8 (0.9, 0.4, 2.0, 0.9, 2.5). A careful reader asks at once why nobody looks at the number. Replace the paragraph «نوبت‌های مکعب پ»:

«**نوبت‌های مکعب پ.** از ۱۹ نمونه، ۱۲ نمونه کمتر از ۲ مگاپاسکال تحمل می‌کند: ۶۳ درصد، با بازه اطمینان ۳۸ تا ۸۴ درصد.

| آهنربا | نوبت‌ها با مکعب پ | نمونه شاهد کمتر از ۲ مگاپاسکال |
|---:|---:|---:|
| 3 | 1 | 0 |
| 7 | 3 | 3 |
| 8 | 5 | 3 |
| 9 | 5 | 2 |
| 10 | 5 | 4 |

: نمونه‌های شاهد مکعب پ. عددها ساختگی‌اند. {#tbl-ch56-witness}

نمونه نوبت حلقه ۲۵۱ در آهنربای ۳ برابر ۳٫۳ مگاپاسکال تحمل کرد: بیش از خواسته، ولی کمتر از نیم میانگین مکعب ب. آیا می‌توان این حلقه را نگه داشت؟ زهره آن را عوض می‌کند. یک نمونه درباره حدود ۱۲۵ مکعب حلقه چیز کمی نشان می‌دهد، همان علت در آن هست، و استحکام ممکن است با رطوبت باز هم کم شود.»

Delete the calculation $1-0.37^5$. If the coordinator prefers another value for ring 251, change the program, not only the sentence.

**W4** b, list after the guess. «**محموله پ** در آهنرباهای ۷ …، ۸، ۹ و ۱۰ است.» False: it is in magnet 3 as well; only the caption says "by the plan". → «**طبق برنامه ساخت**، محموله پ در آهنرباهای ۷ (از حلقه یازدهم به بعد)، ۸، ۹ و ۱۰ به کار رفته است.» and «چسب دوم، باز طبق برنامه ساخت، در همه حلقه‌های آهنرباهای ۷ تا ۱۰ و ده حلقه آخر آهنربای ۶ است.» Table caption → «محموله‌ها، طبق برنامه ساخت.»

**W5** e «عیب پراکنده و عیب همگانی», self-test 3. Two faults. (1) It tells the answer of lesson g. (2) «پوشش همه مکعب‌های این محموله عوض شده بود» contradicts the supplier in g: «پوشش همان است؛ فقط ماده شست‌وشوی پایانی عوض شد». Replace the paragraph:
«نمونه بیشتر همیشه کمک نمی‌کند. فرض کنید در کارخانه‌ای دستور شست‌وشوی قطعه‌ها عوض شود و همه قطعه‌های یک محموله در رطوبت ضعیف شوند. سه اتصال که پس از گرما و رطوبت شکسته شوند، ضعف را نشان می‌دهند. سیصد اتصال تازه آن را نشان نمی‌دهند. در داستان ما هنوز نمی‌دانیم عیب از کدام نوع است.»
Row 2 of `kinds`: «همگانی | دستوری که برای همه قطعه‌ها عوض شده». Self-test 3: «چرا سیصد اتصال تازه، ضعف در برابر رطوبت را نشان نمی‌دهد؟» z answer → «چون این ضعف فقط پس از گرما و رطوبت پدید می‌آید؛ آزمون اتصال تازه کمیت دیگری را می‌سنجد.»

**W6** z summary, h figure `change` and its caption, d/h «تغییر پوشش». g says «این هنوز فرض است»; the summary says «علت، شست‌وشوی تغییریافته … است». The experiment separates delivery from glue; it does not test the washing.
- z → «عیب با مکعب‌های محموله پ می‌آید، نه با چسب دوم؛ آزمایش این را نشان داد. شست‌وشوی تغییریافته محتمل‌ترین دلیل است و هنوز باید آزموده شود.»
- figure, box 1: «شست‌وشوی مکعب»; caption → «بررسی یک تغییر، از قطعه تا خواسته، آزمون و شماره آغاز. نمونه: شست‌وشوی مکعب.»

**W7** a table `stages`, row 2. «تغییر زیر نوفه». One cube changes the field by 44 to 82 ppm; the noise of the difference is 28. It is above the noise and below the limit of five times. → «تغییر کمتر از مرز ۱۴۱ قسمت در میلیون».

**W8** a, studio table `req`. The studio gives @sec-ch56-a-hidden as the source of "at least 2 MPa". Lesson a never mentions it; the number appears without a reason in c, g and i, and its reason only in z. Add in a after «بیش از صد برابر.»: «این استحکام‌ها و خواسته بعدی فرض آموزشی‌اند. گروه برای اتصال **دست‌کم ۲ مگاپاسکال** می‌خواهد، ۲۳ برابر تنش بالا، چون نیرو یکنواخت پخش نمی‌شود و ضربه و گرما هم هست. از این پس اتصالی را «ضعیف» می‌نامیم که کمتر از ۲ مگاپاسکال تحمل کند.»

**W9** main opening, map figure, i, z summary. «کدام **یک** از نه آهنربای دیگر» expects one; «چند حلقه؟» does not say of which magnets, nor opened or replaced. The answer (91) counts magnet 7 too.
- Question, the same in main and z: «**کدام آهنرباهای دیگر را باید باز کرد؟ در آن‌ها چند حلقه را باید عوض کرد؟ و کدام سطر نوشته این را در یک ساعت نشان می‌دهد؟**»
- z → «پاسخ: آهنرباهای ۳، ۸، ۹ و ۱۰. در آن‌ها ۷۶ حلقه عوض می‌شود: یکی در آهنربای ۳ و همه ۲۵ حلقه در هر یک از سه آهنربای دیگر. با ۱۵ حلقه آهنربای ۷، همه حلقه‌های عوض‌شده ۹۱ است، از ۲۵۰.»
- i, after the sum → «از ۲۵۰ حلقه، ۹۱ حلقه عوض می‌شود: ۱۵ حلقه در آهنربای ۷ و ۷۶ حلقه در چهار آهنربای دیگر.»

**W10** a key idea. «آزمون نهایی فقط عیبی را پیدا می‌کند که کمیت … را همان روز عوض کرده باشد» forgets the noise, the main point of the lesson. «یا از روی سابقه‌ها پیدا شود» contradicts i: «این سابقه علت را پیدا نکرد». → «آزمون نهایی فقط عیبی را نشان می‌دهد که همان روز کمیت مورد اندازه‌گیری را بیش از مرز تشخیص عوض کرده باشد. از عیبی که بعداً آشکار می‌شود باید پیش از ساخت پیشگیری کرد. سابقه‌ها بعداً نشان می‌دهند کدام دستگاه‌ها همان ماده و همان روش ساخت را دارند.»

**W11** c key idea. «کیفیت کاغذ بیشتر نیست» reads "the quality of the paper is no longer …". Also the box stops nothing by itself. → «کیفیت با کاغذ بیشتر به دست نمی‌آید. برگه خوب پیش از کار نشان می‌دهد چه چیزی باید نوشته شود؛ تا خانه‌ای خالی است، حلقه به میز بعد نمی‌رود؛ و هر عدد به نسخه نقشه ساخت و شماره محموله وصل است.»

**W12** main, goal 2. «به فرایندی اعتماد کنید که نتیجه آن را بعداً نمی‌توان آزمود» orders the reader to trust it. → «فرایندی را که نتیجه آن را بعداً نمی‌توان آزمود، پیش از ساخت بیازمایید؛»

**W13** i bridge, j key idea. «گروه ما استانداردی نخوانده بود و باز هم به این قاعده‌ها رسید» is untrue: c uses the US rule, d the GHTF guide. «استاندارد همین قاعده‌ها را می‌نویسد» and «استاندارد می‌گوید کدام پرسش‌ها …» state the content of a text that j says was not opened.
- i → «این قاعده‌ها را از یک خرابی آموختیم. برای سازنده‌ای که محصولش به بیمار می‌رسد، استاندارد و مقررات هم هست.»
- j → «استاندارد و گواهی درباره سامانه اداره کیفیت‌اند، نه درباره یک محصول یا یک محموله. هیچ‌کدام جای آزمون محصول را نمی‌گیرد.»
- caption `rest` → «بخش‌هایی که این فصل درس جداگانه‌ای برایشان ندارد. پرسش‌ها از ماست، نه از متن استاندارد.»

**W14** studio, data. The check and answer 1 need the frequency of the converter of machine 10 (425.28 kHz), but no table of the studio gives it. Row «مبدل تغذیه» → «قبلی $425.28\ \mathrm{kHz}$ بود. بسامد کلیدزنی جانشین‌ها: یکی $500\ \mathrm{kHz}\pm10\%$؛ دیگری $600\ \mathrm{kHz}\pm5\%$».

**W15** studio, other answers. «چاپگر دیگر پس از اصلاح میانگین: فقط اگر کابینت و زمان تحویل عقب بیفتند». Without the cabinet the sum is 35 − 3 + 10 = 42 h, still above 40. → «*چاپگر دیگر پس از اصلاح میانگین*: حتی بدون کابینت روی پایه ۴۲ ساعت می‌شود؛ فقط با بودجه بیشتر پذیرفتنی است.»

**W16** j table `rest`, row «قطعه نامنطبق», points to @sec-ch56-c-sheet, which says nothing about where a rejected part goes. → «–», and the question → «قطعه‌ای که خواسته را برآورده نمی‌کند کجا جدا گذاشته می‌شود و چه کسی درباره آن تصمیم می‌گیرد؟» («نگه‌داری» is maintenance.)

**W17** i heading «سطری که یک ساعت طول می‌کشد»: a line that takes an hour. → «سطری که پاسخ را در یک ساعت نشان می‌دهد».

**W18** d and e, physics of the sentence. «کارگاه هیچ‌گاه درست در ۸۰ درجه نیست»: the workshop is at 80 degrees. → «دمای حلقه در کوره هیچ‌گاه درست برابر مقدار دستور نیست.» «سه مکعب آن را … می‌شکستند», «سیصد مکعب را تازه می‌شکستند»: the joint is broken, not the magnet cube (a broken cube is a hazard of its own). → always «اتصال را می‌شکنند».

## MISLEADING

**M1** Whole chapter. The two deliveries on which everything depends are called ب and پ, equal but for two dots; in figure `cause` the labels «مکعب ب» and «مکعب پ» are 8 pt. ت and ث follow. → deliveries «الف، ج، د»; the new one «س»; for ث write «محموله بعدی». One mechanical pass over 9 files, 4 figures and the indices $m_{B1}, m_{P1}$ in z.

**M2** e key idea. $3/n$ holds for large $n$ and 95 per cent confidence; the table above it gives 53 for n = 4 (not 75) and 26 for n = 10 (not 30). → «صفر عیب در $n$ نمونه تصادفی نشان نمی‌دهد که عیبی نیست. با اطمینان ۹۵ درصد، سهم معیوب‌ها ممکن است تا حدود $3/n$ باشد (برای $n$ بیشتر از ۳۰). برای عیب پراکنده تعداد نمونه مهم است و برای عیب همگانی نوع آزمون.»

**M3** i table `lists` row 1, z table row 2. «پنج آهنربای سالم»: nobody opened them; what is known is that the cause is not in them. → i: «پنج آهنربا که این علت را ندارند هم باز می‌شوند»; z: «یک سطر درست نشان داد که پنج آهنربا این علت را ندارند و باز کردنشان لازم نیست». Last cell of `lists`, «–» → «با داده‌های امروز، هیچ».

**M4** i «سهم زیر خواسته کمتر از ۱۰ در میلیون است», n:effective «در مدل گاوسی ناچیز است». Four numbers say nothing about a tail; f says so itself. → «اگر توزیع گاوسی باشد، با اطمینان ۹۵ درصد کمتر از ۱۰ در میلیون زیر خواسته است. چهار عدد نمی‌توانند خود این «اگر» را بیازمایند (@sec-ch56-f-capability)؛ آنچه می‌دانیم این است که هر چهار عدد چهار برابر خواسته یا بیشترند.»

**M5** f key idea. «به احتمال زیاد» without its number and conditions. → «شاخص توانایی را همیشه با تعداد قطعه و کران پایین بنویسید. برآورد ۱٫۳۹ از ده قطعه، با اطمینان ۹۵ درصد، فقط نشان می‌دهد شاخص دست‌کم ۰٫۸۲ است؛ آن هم به شرط آنکه فرایند ثابت بماند و توزیع گاوسی باشد.»

**M6** g «حتی این هم فقط نشان می‌دهد که همین محموله خوب است». A few joints do not show even that. → «این آزمون هم فقط درباره همین محموله است، و با همان محدودیت چند نمونه.»

**M7** i. The witness pieces lay in the workshop, the magnets in other laboratories; d has just said that a witness counts only under the same conditions. Add: «نمونه‌ها در هوای کارگاه مانده‌اند و آهنرباها در آزمایشگاه‌های دیگر. رطوبت آنجا ممکن است بیشتر بوده باشد؛ پس محکم بودن نمونه شاهد سلامت آهنربا را اثبات نمی‌کند.»

**M8** i, g. «ضعیف» (below 2 MPa) is read as "the cube is loose". A joint of 1.3 MPa still holds 14 times the calculated stress. Add in i: «ضعیف یعنی کمتر از خواسته، نه جداشده. نمی‌دانیم در کدام حلقه‌ها مکعبی واقعاً جدا شده است.» Heading → «احتمال اتصال ضعیف در آهنربایی که باز نشده».

**M9** i, reasons for magnet 6. «تکرار نقشه میدان آن تغییری نشان نمی‌دهد» is offered as evidence although a teaches that one loose cube is not seen. → «و تکرار نقشه میدان آن تغییری بیش از ۱۴۱ قسمت در میلیون نشان نمی‌دهد. دلیل سوم به‌تنهایی کافی نبود، چون یک مکعب جداشده از این مرز نمی‌گذرد.»

**M10** Figure `answer`. Legend «باز شود / باز نشود» is an order about rings, while magnet 7 with its hatched rings is opened too. → «مکعب پ: حلقه عوض می‌شود»، «مکعب ب با چسب دوم: حلقه می‌ماند»؛ row label → «تعداد حلقه با مکعب پ». The caption's «حلقه‌های هاشوردار فقط چسب دوم دارند» → «حلقه‌های هاشوردار چسب دوم دارند، ولی مکعب ب».

**M11** main, warning. «هرچند» = "although all its records are complete"; the second sentence reads as a list of what one needs to go ahead. → «هیچ انسانی نباید در دستگاه رومیزی قرار گیرد، حتی اگر همه سابقه‌های آن کامل باشد. هیچ‌کس نباید از روی این کتاب آهنربایی را باز کند، حلقه‌ای را عوض کند یا مکعبی را بچسباند یا بشکند؛ این کارها آموزش عملی، ابزار ویژه و سرپرست باتجربه می‌خواهد. توضیح استانداردها و مقررات در این فصل مشاوره حقوقی نیست.» Repeat half a sentence in i after `lists`: «این تصمیم روی کاغذ است؛ عوض کردن حلقه در آهنربای کامل کار تیم آموزش‌دیده است (@sec-ch26).»

**M12** j, audit. «یک آهنربا را تصادفی برمی‌دارد» = picks up a 40 kg magnet. → «شماره یک آهنربا را تصادفی انتخاب می‌کند و می‌کوشد فقط با نوشته‌ها، در یک ساعت، از آن شماره به محموله‌ها و از یک محموله به همه آهنرباها برسد.»

**M13** z exr-5 (ت). The answer lets a steel bolt be fitted beside the magnet and found by the field map. → «(ت) باید پیش از نزدیک شدن به آهنربا پیدا شود، با آزمون ترازو (@sec-ch50)، چون آهنربا پیچ فولادی را به‌شدت می‌کشد. اگر از آن آزمون پنهان بماند، نقشه میدان ممکن است آن را نشان دهد.»

**M14** Studio, heading «خواسته‌ها از شما», directly below the table «خواسته‌ها» (requirements). → «کارهای شما».

**M15** n:effective and studio both speak of «محموله ت», once ten pieces with 8.6 and 0.7, once five with 8.4 and 0.8. → in the example «یک محموله آزمایشی» instead of «محموله ت» and «محموله‌های بعدی» instead of «محموله ث».

**M16** Studio, answer 3. «برای عیب همگانی کافی است» promises too much, and پ broke between 0.5 and 2.0 MPa, not "1 to 2". → «برای پیدا کردن همان عیبی که محموله پ داشت کافی است، چون اتصال‌های پ در همین آزمون بین ۰٫۵ و ۲ مگاپاسکال شکستند. عیب همگانی دیگری را که گرما و رطوبت آشکار نکند نشان نمی‌دهد.»

**M17** n:capacitor and b, first paragraph. One bad capacitor does not make its packet bad; e teaches the difference. Add to the question: «هر پاکت یک محموله است. فرض کنید عیب همگانی باشد، یعنی همه خازن‌های همان پاکت آن را داشته باشند.» In b: «فقط برد ۴ را باز می‌کنیم» → «نخست برد ۴ را باز می‌کنیم».

**M18** d, h, z. «اعلام کرد», «پرونده این اعلام», «پایگاه پرونده‌های اعلام» hide that these are recall records (`refs.bib`: "Device recall records"). → d: «در سال ۲۰۲۴ سازنده‌ای **فراخوان** داد: چسب درزگیر …»; «دوازده پرونده این فراخوان»; h: «در سال ۲۰۲۱ سازنده‌ای فراخوان داد، چون در آهنربای بعضی از دستگاه‌هایش …»; z: «فراخوان چسب درزگیر»، «فراخوان شیر اطمینان»، «پایگاه فراخوان‌های آمریکا». At the first: «فراخوان یعنی سازنده محصول تحویل‌شده را پس می‌گیرد یا در محل اصلاح می‌کند.»

**M19** j. «این همان دفتر تعمیر آهنربای ۳ است» can be read as "our book fulfils the rule". → «دفتر تعمیر آهنربای ۳ به همین پرسش‌ها پاسخ می‌دهد؛ این به معنای برآورده شدن مقررات نیست.» Also «قانون متن استاندارد را …» → «مقررات …» (a rule of an agency, not a law).

**M20** j, certificate. «سامانه‌ای برای اداره کیفیت دیده است» is too vague to be true or false. → «گواهی [ISO 13485]{.ltr} نشان می‌دهد ممیزی بیرونی، در روزهای ممیزی و در دامنه‌ای که روی گواهی نوشته شده، سامانه مدیریت کیفیت سازنده را ارزیابی کرده است.»

**M21** c table `links`. Column head «حلقه زنجیره» above the entry «حلقه ۱۶۴»: chain link and magnet ring in one table. → «گام». Caption «هر سطر باید شماره سطر بالایی را داشته باشد» → «ردیابی یک خواسته تا دستگاه شماره ۷. در هر نوشته باید شماره نوشته بالاتر آمده باشد.»

**M22** d «نمونه شاهد». «همان سرنوشت» is the banned word of the standard; «حرفی دارد», «شهادت می‌دهد» are pictures after the definition. → «نتیجه صحه‌گذاری برای روزهای بعد فقط وقتی معتبر است که فرایند همان بماند.» and «نمونه شاهد فقط وقتی به کار می‌آید که ماده، روش ساخت و شرایط نگه‌داشتن آن با محصول یکی باشد. نمونه‌ای که روی میز تمیزتری ساخته شود، چیزی درباره حلقه نشان نمی‌دهد.»

**M23** b key idea. «ردیابی» alone (57 and 61 have others), and the condition of the answer, repairs, is missing. → «**ردیابی محموله** یعنی هنگام به هم رسیدن قطعه‌ها، سطری نوشته شود که شماره هر محموله را کنار شماره دستگاه و جای قطعه در آن بیاورد. این سطر برای هر تعویض بعدی هم لازم است و باید از هر دو سو جست‌وجوپذیر باشد.»

**M24** z, answer 2 to g. «آزمون ورود معمول عیب را نمی‌دید»: the incoming test did not measure adhesion at all. → «نشان می‌دهد شکستن اتصال تازه این عیب را آشکار نمی‌کند، و ضعف از گرما و رطوبت می‌آید نه از ساخت بد نمونه‌ها.»

**M25** n:resin. «دستگاه کاغذی ۳ تسلا» = a machine made of paper; «پر می‌کنند» says it is built. → «سیم‌پیچ گرادیان دستگاه بالینی ۳ تسلا، که فقط روی کاغذ طراحی شده، قرار است در خلأ با رزین پر شود». «پس اولین پول را برای آن خرج کنید» → «پس نخست همین را بیازمایید». In the table, «نمونه شاهد» is not a test on the product → «مستقیم نمی‌توان؛ نمونه شاهد».

## UNCLEAR

**U1** Ring number and place share the form «حلقه نهم / حلقه ۵۹ / حلقه ۲۵۱». Say once in b: «شماره حلقه شماره کارگاه است و دیگر عوض نمی‌شود؛ «جا» از ۱ تا ۲۵ جای آن در آهنربا است.» Then i: «حلقه جای ۹ آن»، self-test: «پس حلقه جای ۹ سالم است».
**U2** b guess box: does the count include magnet 7? The answer never gives the numbers. → «این محموله مکعب به چند آهنربای دیگر رسیده است؟ و این محموله چسب؟» Answer: «طبق برنامه، مکعب پ به سه آهنربای دیگر و چسب دوم به چهار آهنربای دیگر رسیده است.»
**U3** b «ردیابی محموله». Add: «در این داستان هر خرید مکعب یک محموله است؛ در عمل یک تحویل ممکن است چند محموله داشته باشد.» «حلقه‌های پیش از آن روز پاک‌اند» → «مکعب پ ندارند».
**U4** a. «اختلاف دو نقشه … نوفه دارد», «مرز ۱۴۱ است» have no unit → «انحراف معیار نوفه اختلاف دو نقشه $\sqrt2\times20=28$ قسمت در میلیون است … مرز ۱۴۱ قسمت در میلیون است». «کره ۲۰ سانتی‌متری» → «کره‌ای به قطر ۲۰ سانتی‌متر».
**U5** a bridge. «آزمون دیگر آهنرباها» = "another test" → «آزمون نهایی نه آهنربای دیگر هم «پذیرفته» بوده است».
**U6** e. «یکی از این آزمون می‌گذرد» (garden path) → «حدود یک‌سوم محموله‌هایی که ۱۰ درصدشان معیوب است در این آزمون پذیرفته می‌شوند». «کران بالای ماست» can be read with «ماست» (yoghurt) → «کران بالای سهم معیوب‌هاست». Column head «… ممکن است تا … درصد باشد» → «کران بالای سهم معیوب‌ها (درصد)».
**U7** d. «پنج نمونه در درست همین شرایط» → «پنج نمونه را درست در همین شرایط». «آزمون ساعت نیست» → «این آزمون عمر اتصال را به دست نمی‌دهد». «وسط لوله», z «دمای لوله»: the coil is not a pipe → «عمق سیم‌پیچ»، «دمای خود سیم‌پیچ».
**U8** d table `iq`. Three Latin abbreviations without words → «وارسی نصب ([IQ]{.ltr})»، «آزمون در لبه‌های بازه ([OQ]{.ltr})»، «آزمون در کار روزانه ([PQ]{.ltr})»; «پایدار» → «همان نتیجه را می‌دهد».
**U9** f. When and for what are 250 holders ordered? → «این گفت‌وگو به پیش از ساخت ده آهنربا برمی‌گردد.» $\hat C_{pk}$ becomes $\hat C$ without a word → «از این پس $C$ را به جای $C_{pk}$ می‌نویسیم.»
**U10** g. «نه نسبت به رقیبش.» has no verb → «در برابر حدس رقیب، نه.» Glue is «اول/دوم» in the text, «۱/۲» in figures `cause` and `sheet` → «چسب اول»، «چسب دوم» everywhere. i «چسب بی‌تقصیر بود»، «آهنربای ۶ را پاک می‌کند»، «شکست آهنربای ۷» → «چسب علت نبود»، «آیا این برای باز نکردن آهنربای ۶ کافی است؟»، «خرابی آهنربای ۷».
**U11** h. «کنترل تغییر پنج خانه دارد» defines nothing → «**کنترل تغییر** ([change control]{.ltr}) یعنی هر تغییر پیش از اجرا بررسی و تأیید شود. برگه آن پنج خانه دارد:». Key idea: «ساکت است» → «چیزی نشان نمی‌دهد». [psi]{.ltr} is unknown to the reader → «شیر اطمینانی با فشار باز شدن ۲۹۰ کیلوپاسکال به جای ۲۶».
**U12** j table `files`. DHF, DMR, DHR are never written out → «پرونده تاریخچه طراحی»، «پرونده اصلی ساخت»، «پرونده تاریخچه ساخت» in the first column with the abbreviation. «رویداد نزدیک به حادثه» → «شبه‌حادثه» (term of 66).
**U13** Studio tables. «جمع دو خوانش ایستاده» → «جمع دو عدد ترازو با پیچ ایستاده (@sec-ch50)». «هیچ رسانای جداشده‌ای» → «هیچ رسانایی که به جعبه محافظ وصل نیست از تونل آن نمی‌گذرد»; «تونل خالی ۳۲ دسی‌بل می‌دهد … به ۱۶ رساند» → «تضعیف جعبه با تونل خالی ۳۲ دسی‌بل است؛ در اتاق ۳ تسلا یک سیم تضعیف را به ۱۶ دسی‌بل کم کرد». «همان نقشه‌ها، با کابینتی تازه» reads as if the cabinet were decided → «همان نقشه‌ها».
**U14** c. «سند» is bold without English and has no glossary row → «([document]{.ltr})». «سابقه نسخه تازه ندارد» beside rule 4 → «سابقه با نسخه تازه جایگزین نمی‌شود؛ اگر اشتباهی در آن باشد، تصحیح کنار نوشته قبلی می‌آید.»

## WISH

**S1** The answer of i hangs on a repair that the reader first meets in the answer table (magnet 3 stands in `lists` before «آهنربای ۳ از کجا آمد؟»). Put one clue in the opening: «یکی از آن‌ها هنگام حمل آسیب دید و در کارگاه تعمیر شد.» Then the reader can find it.
**S2** «نقشه» is drawing, field map and chapter map on two pages. Write «نقشه ساخت» for the drawing at each first use in a lesson.
**S3** z exr-3: «در هر محموله ۵ درصد قطعه معیوب است» contradicts the claim of the speaker as a fact → «فرض کنید در هر محموله …».

## The six tasks of the studio, ready to paste

1. «برای هر تغییر، خواسته‌ای را که به آن وابسته است پیدا کنید و با عدد نشان دهید برآورده می‌شود یا نه.»
2. «ساعت آزمون‌های مجموعه پیشنهادی خود را با آزمون نهایی جمع کنید و با ۴۰ ساعت مقایسه کنید.»
3. «کران بالای سهم معیوب‌های محموله ت را یک بار از شمارش پنج اتصال و کران پایین شاخص را یک بار از میانگین و انحراف معیار حساب کنید.»
4. «برای هر تغییر پذیرفته‌شده، آزمونی را که اشتباه بودن تصمیم را نشان می‌دهد و عیبی را که از آن آزمون پنهان می‌ماند بنویسید.»
5. «برای هر تغییر، پذیرفته یا نپذیرفته، یک سطر کنترل تغییر با شماره آغاز آن بنویسید.»
6. «تصمیم را در چهار جمله بنویسید و بگویید کدام نتیجه آزمون آن را عوض می‌کند.»

## Title and headings

The title is good to hear but promises machines while the chapter is about magnets, and «نقشه» is ambiguous. Proposal: **«مدیریت کیفیت: سابقه‌ها و ردیابی در ساخت ده آهنربا»**. No standard in the title: right.

| Lesson | Now | Proposal |
|---|---|---|
| a | آزمون نهایی چه چیزی را نمی‌بیند؟ | آزمون نهایی چه عیبی را نشان نمی‌دهد؟ |
| a, sub | عیب باید کمیت را عوض کند (reads as a duty of the fault) | اثر یک مکعب در برابر نوفه نقشه |
| b | از دستگاه به محموله و از محموله به دستگاه | ردیابی محموله: از دستگاه به محموله و برعکس |
| b, sub | آنجا که دو چیز به هم می‌رسند | سطری که هنگام چسباندن نوشته می‌شود |
| c | برگه‌ای که نبودن را نشان می‌دهد (riddle) | برگه همراه: سند، سابقه و خانه خالی |
| d | فرایندی که نتیجه‌اش را نمی‌توان آزمود | صحه‌گذاری فرایند: وقتی نتیجه را نمی‌توان آزمود |
| d, sub | لبه‌ها، نه وسط / نمونه باید همان خرابی را ببیند | آزمون در چهار گوشه بازه / آزمون پس از گرما و رطوبت |
| e | ده قطعه بی‌عیب چه می‌گویند؟ | صفر عیب در ده نمونه چه چیزی را نشان می‌دهد؟ |
| f | توانایی فرایند از روی چند قطعه | keep |
| g | علت ریشه‌ای در برابر حدس اول | keep |
| g, sub | یک «چرا»ی دیگر | از محموله تا علت آن |
| h | تغییر: چه چیزی را باید دوباره آزمود؟ | کنترل تغییر: چه چیزی را باید دوباره آزمود؟ |
| i | پاسخ: کدام آهنرباها باز می‌شوند؟ | keep; subs: W17, M8 |
| j | درس تکمیلی: استاندارد، گواهی و قانون | درس تکمیلی: استاندارد، گواهی و مقررات |
| map caption | راه فصل. | مسیر درس‌ها تا پرسش آغاز فصل. |

## Terms settled for quality work (binding for 56, 61, 71, 72, 75)

Counts in brackets: present uses in the unwritten drafts that must change.

| English | Write | One meaning | Not |
|---|---|---|---|
| quality management system | سامانه مدیریت کیفیت | rules, documents and records with which a group directs its quality | سیستم کیفیت |
| batch, lot | محموله | made under nearly the same conditions, with one number. Used in 26, 51, 55 | «دسته» (only «پردازش دسته‌ای», 48), «سری», «بهر». Ch 50 «گواهی بسته», «هر بسته» → «گواهی محموله», «هر محموله» |
| delivery | تحویل؛ «آنچه در یک خرید رسیده» | goods that arrive together; may hold several batches | «محموله» for it |
| packet, box | پاکت، جعبه | the container only | as a word for batch |
| serial number | شماره سریال | number of one finished device; for a ring «شماره حلقه» | شماره ساخت |
| document | سند | says what must be done; has versions | مدرک for it |
| record | سابقه | says what was done and with what result; is not replaced | «ثبت» as a noun, رکورد |
| traveller sheet | برگه همراه | goes with a part from bench to bench | |
| repair log | دفتر تعمیر | records of repairs; «دفتر خرابی» (67) lists failures | |
| lot traceability | ردیابی محموله | device to batch and batch to device | «ردیابی» alone |
| metrological traceability | زنجیره ردیابی | value to reference (57) | |
| requirement tracing | ردیابی خواسته‌ها | demand to test and record (61) | «الزامات» (61: 41, 75: 9) |
| requirement | خواسته | | الزام, نیازمندی |
| regulation | مقررات | binding rule of an authority | «قانون» (only an act of parliament), «استاندارد» |
| change control | کنترل تغییر | review and approval before the change, with the starting number | مدیریت تغییر |
| process validation | صحه‌گذاری فرایند | proof in advance that a process with given settings gives a part that meets the demand | |
| validation (device) | صحه‌گذاری | does the device meet the need of the user? | «اعتبارسنجی» (71: 9, 70: 3, 61: 2; stays only in «اعتبارسنجی متقابل») |
| verification (design) | راستی‌آزمایی | does the result meet the written demand? | «وارسی» (= check without a decision, 67), «تأیید» (= approval by a person) |
| test | آزمون | act with a result that is compared with a limit | |
| defect | عیب | what is wrong in the part, the method or the material (62) | خرابی, which is the event |
| latent defect | عیب نهفته | exists, but usual tests do not show it | «خرابی نهفته» here (62 keeps it for a failed channel) |
| scattered / common defect | عیب پراکنده / همگانی | in single parts / in all parts of a batch | |
| nonconformity | عدم انطباق؛ قطعه نامنطبق | a written demand is not met; the part need not have failed | معیوب as its synonym |
| weak joint | اتصال ضعیف | below the demand; not "detached" | |
| correction | تصحیح | removes the present defect | اصلاح (of a measured value, 57) |
| corrective action | اقدام اصلاحی | removes the cause, so that it does not return | for a repair |
| preventive action | اقدام پیشگیرانه | removes a cause before the first defect | |
| root cause | علت ریشه‌ای | cause whose removal prevents the return (67) | علت اصلی |
| supplier | تأمین‌کننده | delivers under an agreement | «فروشنده» only for a shop or a sales offer |
| incoming inspection | بازرسی ورودی | looking, counting and reading the certificate when goods arrive (67: «بازرسی») | |
| incoming test | آزمون ورود | measured value against a limit; part of the inspection | |
| batch certificate | گواهی محموله | the maker's values for this batch | گواهی for a sheet of typical values («برگه داده») |
| certificate of a system | گواهی سامانه مدیریت کیفیت | result of an audit by a body | «تأییدیه», «مجوز» |
| acceptance sampling; sampling plan | نمونه‌گیری پذیرش؛ طرح نمونه‌گیری | decision on a batch; the pair (n, c) | «قاعده» after the term is defined |
| specimen | نمونه | ONE piece broken or measured; a set is «گروه نمونه‌ها» | |
| witness specimen; retained sample | نمونه شاهد؛ نمونه نگه‌داشته | made beside the product in the same session; kept unused from a batch | one for the other |
| capability index | شاخص توانایی فرایند | as in 51, always with number of parts and lower bound | |
| audit | ممیزی؛ ممیز | comparison of work and records with documents, by somebody not responsible for the work | بازرسی (by an authority), بازدید |
| inspection by an authority | بازرسی | | |
| complaint | شکایت | report of a user that a delivered device does not do what it should | گزارش خرابی |
| near miss | شبه‌حادثه | as in 66 | رویداد نزدیک به حادثه |
| recall | فراخوان | the maker takes back or corrects on site what was delivered | «اعلام»; in 72 «فراخوان» for a service call (10) → «درخواست سرویس» |

## Glossary

- `batch` → «مقداری ماده یا قطعه که زیر شرایط تقریباً یکسان ساخته شده و یک شماره دارد؛ یک تحویل ممکن است چند محموله داشته باشد.»
- `lot traceability` → «دانستن اینکه هر دستگاه از کدام محموله‌ها ساخته یا تعمیر شده و هر محموله به کدام دستگاه‌ها رسیده است.» (now without repairs)
- `process validation`: «پیوسته» is a promise → «نشان دادن با آزمایش، پیش از ساخت، که یک فرایند در همه بازه تنظیم‌های پذیرفته‌شده قطعه‌ای می‌سازد که خواسته را برآورده می‌کند.»
- `witness specimen` → «قطعه‌ای که در همان نوبت کار، با همان ماده و همان روش محصول ساخته و نگه داشته می‌شود تا به جای محصول شکسته یا آزموده شود.»
- `quality management system`: «چارچوب مستند مدیریت کیفیت» is circular → «مجموعه قاعده‌ها، سندها و سابقه‌هایی که یک گروه با آن‌ها کیفیت کارش را اداره می‌کند.»
- `acceptance sampling` → add «قطعه معیوب در بقیه محموله ممکن است باقی بماند.»
- `corrective and preventive action` (row 285): «عدم‌انطباق» → «عدم انطباق».
- Good: `record`, `corrective action`, `change control`, `audit`.
- New, all 56: `document`, «سند», «نوشته‌ای که می‌گوید چه باید کرد؛ نسخه دارد و پیش از کار تأیید می‌شود.»; `latent defect`, «عیب نهفته», «عیبی که وجود دارد، ولی آزمون‌های معمول هنوز آن را نشان نمی‌دهند.»; `recall`, «فراخوان», «پس گرفتن محصول تحویل‌شده، یا اصلاح آن در محل، به دست سازنده.»; `nonconformity`, «عدم انطباق», «برآورده نشدن یک خواسته نوشته‌شده.»

## Print

- The known fault (digits after a Latin letter) was not found: ISO 13485, ISO 2859-1, 42 psi, 500 kHz ± 10 %, $m_{B1}$ and the lists of magnets print in the right order.
- p33: the last columns of both studio tables stand out into the left margin («(ساعت)»، «بخش 56.2»، the chapter references); nothing is cut off. Wider last column.
- p10 table `stages`: «روز تحویل» and «چند ماه بعد» break into two lines; wider first column. p09 ends with «پس سه مرحله داریم:» and a third of the page empty; also p11, p27, p30, p35.
- Ranges «1 – 80» in table `lots` print with 1 on the right and Latin digits, while the text has «۱ تا ۲۵». → «۱ تا ۸۰».
- Figure `sheet`: «ضخامت حلقه» has the limits of the HOLDER → «ضخامت نگه‌دارنده»; «عدد خوانده» → «نوشته کارگاه»; «عدد مورد انتظار» above «یک شماره» → «چه باید نوشته شود»; «۱۲۱» → «روز ۱۲۱». The caption says that the piece «هنوز گذاشته نشده»; an empty box shows only that nothing was written → «خانه خالی نشان می‌دهد درباره نمونه شاهد چیزی نوشته نشده است».
- Figure `cause`: circle and square explained in one line inside the plot; use a legend. Caption without conclusion → «پس از گرما و رطوبت فقط اتصال‌های مکعب پ ضعیف‌اند، با هر دو چسب. اتصال‌های تازه فرقی نشان نمی‌دهند. عددها ساختگی‌اند.»
- Captions `hidden`, `oc`, `change`, `map` name the picture, not the conclusion. `hidden` → «چرخش یک یا دو مکعب همسایه از مرز تشخیص نمی‌گذرد؛ شش مکعب از آن می‌گذرد. نقطه‌ها حساب شده‌اند.» `oc` → «هیچ یک از سه طرح نمونه‌گیری محموله خوب و بد را کامل جدا نمی‌کند.»
- z: eleven blocks of answers with three answers each run together; each answer on its own line. exr-1 mixes magnet numbers and counts («۴ (۲۰ حلقه)، ۵ (۲۵)») → small table.

## New recurring faults for all writers

1. A process temperature is checked against the limit of EVERY part in the oven, not only of the glue.
2. A lesson that teaches a general idea with the running case must not use the cause that a later lesson finds.
3. If every session left its own test piece, its value is read, not estimated from the share of the others.
4. "Weak on the day of delivery" and "strong but not durable" are two statements; only one agrees with the tests.
5. The question asks about the OTHER objects: the count in the answer must not include the first one.
6. "Healthy" for a thing that nobody opened: "does not contain this cause".
7. A hypothesis marked as one in its lesson stays one in the summary, in the figures and in their captions.
8. «هرچند» states a fact; the hypothetical case is «حتی اگر».
9. "Needs tools and an experienced supervisor" reads as a list of conditions for doing it: begin with the prohibition.
10. A standard whose text was not opened is described only by what its public page says; no "the standard asks".
11. Two objects that carry the argument do not get names that differ only by dots (ب/پ، ج/چ).
12. «برداشتن» a magnet for a paper exercise: say "choose its number".
13. A model answer uses only the data of the studio: look up each of its input numbers in the tables above it.
14. Below 1 in a million from four values: the normal distribution made the number, not the test.

## For `picture-words.yml`

Run each on the whole book first. «شهادت می‌دهد» → نشان می‌دهد؛ «همان سرنوشت» → همان شرایط؛ «آهنربا(?:ی \S+)? را پاک می‌کند|حلقه‌های .{0,20}پاک‌اند» → این علت را ندارد؛ «بی‌تقصیر» → علت نبود؛ «دستگاه کاغذی» → دستگاهی که فقط روی کاغذ طراحی شده؛ «گواهی .{0,40}ساکت است» → چیزی نشان نمی‌دهد؛ «کاغذبازی» allowed only in the table of wrong beliefs؛ «گواهی بسته» → گواهی محموله؛ «رویداد نزدیک به حادثه» → شبه‌حادثه.

## Not checked

- No source was opened (no web). M18 rests on the titles in `refs.bib`; the wording of the GHTF guide, the US rules and the FDA answers is for the expert.
- Numbers: read from the program output or recalculated only where a corrected sentence uses them (14 times, 42 h, 290 and 26 kPa, weak pieces per magnet). That the 19 values stand in the order of the sessions is my reading of `witnesses()`; the text assumes the same for ب.
- W1: the new cure numbers are placeholders. The conflict with chapter 26 was read in its text; the physics was not recalculated.
- Chapters 61, 71, 72, 75 were searched for words, not read; the counts are of matching lines. Cross-references print as `?@sec-…` in the draft. The web edition was not seen. The student review was not read.
