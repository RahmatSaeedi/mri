# Chapter 54, language review

Counts: **WRONG 13, MISLEADING 21, UNCLEAR 19, WISH 3** (56 rows). Letters a to z are the files `chapters/54/_54-x-*.qmd`; "m" is the main file;
the number after the colon is the line. `figure X` is `diagrams/ch54-X.tex`. Page numbers are those of the image files.
Corrected texts already use the table of words below.

The chapter is well built and mostly honest about its limits. The main faults: (1) «در» for "door" is read "in" again and again, five times with a
wrong sentence as the result; (2) three safety sentences can be read against the safe behaviour (W1, W2, W3); (3) shield has three names
(«محافظ», «حفاظ», «پوشش») and «محافظ» has three meanings; (4) «موج پایدار» is a poor name for the main object of the chapter.

## The six questions

**1. The words.**

| Word | State in the chapter | Ruling proposed |
|---|---|---|
| اتاق محافظ | defined at m:22, but as the shell, not the room (W8); used in 34, 36, 45. The title says «حفاظ‌دار», the text usually «اتاق مسی» | keep; the metal around it is «پوسته» |
| حفاظ | b:35, h:19 (twice), h:55, z:190, title. No settled word of the finished chapters | delete: «پوسته» (room), «پوشش» (coil, body, board, cable) |
| محافظ | the room; the screen of a cable (g:55, g:68, z:69); the bench box (h:19); the housing of the filter (glossary) | only in «اتاق محافظ». Cable: «پوشش کابل», as in Ch 52 f:38 |
| پوشش | gradient (b:33) and magnet (i:20), as settled; body (h:19); plastic of a wire (e:47) | plastic = «عایق» (settled, W7); the others keep |
| تضعیف | ratio without / with wall; but f:31 also two waves that cancel | f:31 → «یکدیگر را در یک نقطه تقویت می‌کنند و در نقطه‌ای دیگر کاهش می‌دهند» |
| افت | does not occur for the shield; pressure only (j:40) | good |
| عبور | verb, but also a countable thing: «هر عبور تازه», «همه عبورها» (g:55, g:57, j:52) | U8 |
| نشت | the inner current (c:18), the field (c:80), helium (j:36) | «میدان نشتی»؛ «نشت هلیوم»; W9 |
| گذرگاه, اتصال سراسری, موج‌بر | do not occur | good; do not introduce them. «لوله» and «دورتادور» do the work, and 52 has «دورتادور» too |
| فیلتر | one meaning; «فیلتر سه‌قطعه‌ای» is never introduced | U7 |
| اتصال زمین | protective earth (b:35), and the 5 cm lead to the wall (g:44) | first: «اتصال زمین حفاظتی» (52); second: «سیم اتصال به دیوار» |
| سیم | wire of the thermometer; «سیم زمین»; bars of a mesh | keep, with its adjective |
| لوله | wall pipe and «لوله تخلیه گاز», always with its name | good |
| زیر بسامد قطع | e:15 «بسیار پایین‌تر از $f_c$», key idea the same | good |

**2. Decibels.** «۸۵ دسی‌بل کمتر» and «افت ۸۵ دسی‌بل» do not occur. Mostly «تضعیف N دسی‌بل», which is clear. Not clear: M1 to M6, W4, W5.
Also "N بار کوچک‌تر" (m:3, m:15, m:22, b:7, b:19, z:59): see M1.

**3. Answer and question.** Partly. The question asks "why" and "how much is left"; the bold answer (g:13) gives only the number, without its condition (M7).

**4. Safety.** W1, W2, W3, M8 to M14. Fire is not treated at all, except the word «آتش‌نشانی» (W10).

**5. Title.** Not good: «حفاظ‌دار» is used nowhere in the text, «RF» is needless, «حفاظ مغناطیسی» is only a few lines of a supplementary lesson (and the glossary has «پوشش مغناطیسی»
for the electrons of a molecule), «مکان‌یابی» reads as "localisation". Proposal: **«اتاق محافظ در برابر موج رادیویی، و محل نصب دستگاه»**. `outline/chapters.yml` must follow;
old texts of 57, 64, 68 and 76 say «اتاق حفاظ‌دار».

**6. Print.** See "Print".

## WRONG

**W1** j:47, table. Now: «خروجی فشار مستقل از در کجاست؟ | فشار پیش از خروج افراد باید کم شود». Problem: read "people leave only after the pressure has fallen", that is: wait in the gas. Ch 24 i says: everybody out at once. Corrected reason: «تا فشار نتواند در را بسته نگه دارد؛ هیچ‌کس نباید برای کم شدن فشار در اتاق منتظر بماند».

**W2** h:19, last sentence. Now: «این همان قاعده دیوار است: رسانا باید در محل عبور به پوسته وصل باشد.» Problem: the conductor of this paragraph is the human body, so the rule says "the body must be connected to the shell"; the box two lines below forbids it. h:47 «نخست راه ورود را ببندید» repeats it, since the way in is the body. Corrected: «این عددها با قاعده دیوار سازگارند: رسانایی که در محل عبور به پوسته وصل شود، مزاحم کمتری به درون می‌برد. برای بدن انسان این قاعده دستور کار نیست؛ هشدار زیر را بخوانید.» h:47: «ترتیب کار: نخست کابل‌ها و جعبه را درست کنید، سپس مزاحم باقی‌مانده را کم کنید.»

**W3** h:3. Now: «مریم دست خود را نزدیک سیم‌پیچ می‌برد و نوفه چند برابر می‌شود.» Problem: `outline/story.md` keeps the bench machine for phantoms and fruit, and the box of Ch 52 h is titled «برد این فصل نباید به بدن انسان نزدیک شود». Here a person of the story does it, without a word of warning. Corrected: «مریم یک لوله پلاستیکی بلند پر از آب نمک را در سیم‌پیچ می‌گذارد، طوری که نیمی از آن بیرون می‌ماند. نوفه چند برابر می‌شود.» Then before h:19: «در بدن انسان هم همین رخ می‌دهد؛ این را پژوهشگرانی در لیدن سنجیدند [@lena2026body]، نه گروه ما.» (Expert: is "several times" plausible for such a tube?)

**W4** a:48, caption of `need`. Now: «فاصله فرستنده داستان تا مقدار مجاز ۸۵ دسی‌بل است». Problem: the distance of the sender is 5 km, printed in the same figure. «فاصله» is a length (rule after Ch 8). Corrected: «میدان فرستنده داستان ۸۵ دسی‌بل بیشتر از میدان مجاز است؛». Same in f:19 «با ۶ دسی‌بل فاصله از نوفه» → «اگر بخواهیم خوانش دست‌کم ۶ دسی‌بل بالاتر از نوفه باشد»; g:23 «فاصله تا ۸۵ دسی‌بل» → «کمبود نسبت به ۸۵ دسی‌بل»; z:67 «فاصله مرجع تا نوفه» → «اختلاف خوانش مرجع و نوفه».

**W5** h:7, a:18. Now: «نوفه آن در ۲۰ کیلوهرتز با میدان ۴٫۵ میکروولت بر متر برابر می‌شود»؛ «نوفه زنجیره در ۲۰۰ کیلوهرتز». Problem: read as the frequency 20 kHz, and a noise is no field. Corrected h:7: «نوفه آن در پهنای باند ۲۰ کیلوهرتز، برابر ولتاژی است که میدانی ۴٫۵ میکروولت بر متر در سیم‌پیچ می‌سازد.» a:18: «نوفه زنجیره در پهنای باند ۲۰۰ کیلوهرتز». a:58: «نوفه خود سیم‌پیچ برابر ولتاژی است که میدانی ۱۰٫۳ میکروولت بر متر می‌سازد.»

**W6** i:28. Now: «فولاد متحرک را هیچ شیمی جبران نمی‌کند.» Problem: «شیمی» is chemistry. Corrected: «اثر فولاد متحرک را با شیم‌بندی نمی‌توان جبران کرد.» The sentence before it, «همین قاعده برای میلگرد و تیرآهن کف نیز هست», has no rule to refer to: «میلگرد و تیرآهن کف هم همین اثر را دارند.»

**W7** e:47, e:49. Now: «پوشش پلاستیکی سیم»؛ «سیم لازم نیست فلز باشد». Problem: the settled word for the insulation of a wire is «عایق», never «پوشش»; a wire is metal, meant is the conductor. Corrected: «عایق پلاستیکی سیم کمکی نمی‌کند: سیم با لوله تماس ندارد و همین نبودن تماس مشکل را می‌سازد.»؛ «رسانا لازم نیست فلز باشد.»

**W8** m:22. Now: «پوسته رسانای پیوسته به دور اتاق را **اتاق محافظ** … یا قفس فارادی می‌نامند.» Problem: the shell is called a room; the glossary says «اتاقی با پوسته». Next sentence: «در همان فاصله» has no "from what". Corrected: «اتاقی را که پوسته‌ای رسانا و پیوسته دارد **اتاق محافظ** ([RF shielded room]{.ltr}) می‌نامند؛ به پوسته آن قفس فارادی هم می‌گویند. **تضعیف اتاق** ([shielding attenuation]{.ltr}) از مقایسه دو میدان به دست می‌آید: میدان بدون دیوار و میدان پشت دیوار، هر دو در یک فاصله از فرستنده. نسبت اولی به دومی را بر حسب دسی‌بل می‌نویسیم. تضعیف ۲۰ دسی‌بل یعنی میدان پشت دیوار یک‌دهم میدان بدون دیوار است.»

**W9** «در» (door) read as "in" or «در اثر» ("because of"). The five worst:
- j:56 «جهت در یکی از انتخاب‌هاست» → «اینکه در به کدام سو باز شود، فقط یکی از انتخاب‌هاست»
- d:23 «کنده شدن نوار پایین در تقریباً همه تضعیف را» → «اگر نوار تماس پایین لنگه کنده شود، از ۱۰۳ دسی‌بل فقط ۲۴ می‌ماند.»
- d:54 «در اتاق در ظاهر خوب بسته می‌شود» → «لنگه در به‌ظاهر خوب بسته می‌شود»; end: «نخست کدام بخش لنگه را بازدید می‌کنید؟»
- j:20 «نیرو در وسط در اثر می‌کند» → «نیروی فشار را در وسط لنگه گرفته‌ایم و فاصله دستگیره تا لولا دو برابر فاصله وسط لنگه تا لولاست.»
- n:38 «در اتاق داستان، در ۹۵ دسی‌بل، پنجره ۱۰۰ و خازن یک کابل ۶۰ دسی‌بل می‌دهد» → «در اتاقی، تضعیف درها ۹۵، پنجره ۱۰۰ و کابلی با خازن ۶۰ دسی‌بل است.»

Also d:19 «نوار زیر در نیست» → «بدون نوار پایین لنگه»; d:29 «نوار تماس زیر هر دو در نبود» → «نوار تماس پایین هر دو لنگه کنده یا جابه‌جا شده بود»; d:29 «تضعیف در با گذشت سال‌ها»، f:47, z:67 «فرسودن در» → «تضعیف درها»، «فرسودن نوار تماس»; g:51 «مثلاً در» → «مثلاً درز لنگه»; heading j:1 → «درس تکمیلی: افراد، فشار و هلیوم»; j:10 → «فشاری که در را بسته نگه می‌دارد».

**W10** g:55. Now: «برق، چراغ، زنگ، آتش‌نشانی و شلنگ آب نیز مشمول همین قاعده‌اند.» Problem: «آتش‌نشانی» is the fire brigade. Corrected: «سیم‌های برق، چراغ، زنگ و اعلام حریق، و هر لوله‌ای که در آن آب هست، نیز مشمول همین قاعده‌اند. هیچ وسیله اعلام یا خاموش کردن آتش نباید برای کم کردن مزاحم قطع یا جابه‌جا شود.» (The rule before it speaks only of screen or filter: say what holds for a water pipe.)

**W11** e:49. Now: «از لوله هوا فقط چیزهای نارسانا می‌توانند بگذرند: هوا، شلنگ گاز، و فیبر نوری بی‌فلز.» Problem: two lines earlier pure water, a non-conductor, spoils the pipe, so the rule is false; it also reads as permission against the box m:17. Corrected: «پس در لوله هوا نباید رسانا یا آب باشد. هوا و فیبر نوری بی‌فلز تضعیف لوله را از میان نمی‌برند؛ ولی هر چیز تازه‌ای که از دیوار بگذرد به تأیید سازنده نیاز دارد.» Same line: «طول موج را حدود ۹ برابر کوتاه می‌کند» → «طول موج را به حدود یک‌نهم می‌رساند».

**W12** f:29. Now: «۸۸ حالت هست، و در هر مگاهرتز نزدیک آن حدود دو حالت». Problem: "mode" is settled as «مد» (after Ch 5); here it is never introduced. Corrected: «هر موج ایستاده با بسامد خود یک **مد** اتاق است. تا ۱۲۷٫۷ مگاهرتز ۸۸ مد هست، و نزدیک این بسامد در هر مگاهرتز حدود دو مد.»

**W13** Settled words not followed: figure `map` «پژواک‌ها» → «بازتاب‌ها» («پژواک» is forbidden, and echo is «اکو»); z:142 «جذر» → «ریشه دوم»; a:12 «نوار زیپی», bold, without a reference → «آرتیفکت زیپی (@sec-ch45)», not bold; d:33 «مقاومت القایی $X$» and g:35 «۳۹ اهم مقاومت» → «واکنش القایی $X$»، «امپدانس راه جریان تا دیوار ۳۹ اهم می‌شود، نه ۱٫۲۵»; table rows «سطر» (a:75, d:23, g:51 twice, i:16, i:41) → «ردیف»; z:179 «۶۰ تصویر ساختگی» → «۶۰ تصویر شبیه‌سازی‌شده».

## MISLEADING

**M1** m:3, m:15, m:22, b:7, b:19, z:59. Now: «صد هزار بار کوچک‌تر»، «میلیون‌ها بار کوچک‌تر». Problem: listed traps («بار» counts events; "N times smaller" is no operation), and it stands in the opening question. m:3 also compares «پشت دیوار» with «بیرون», not with the same place without a wall. Corrected m:3: «در آزمون پذیرش، تضعیف دیوار برای موج ۱۲۸ مگاهرتزی ۱۰۰ دسی‌بل بود؛ یعنی میدان پشت دیوار یک‌صدهزارم میدانی بود که بدون دیوار در همان فاصله اندازه گرفته شد.» m:15: «میدانی که از خود مس می‌گذرد کمتر از یک‌میلیونیم مقدار مجاز است.» b:19: «حدود یک‌چهل‌میلیونیم مقدار مجاز». b:7: «میدان درون رسانا در هر عمق پوستی به $1/e$ مقدار خود می‌رسد».

**M2** c:62, d:23, d:52. Now: «پنجاه برابر شدن پهنا ۷ دسی‌بل اثر دارد»؛ «۱۱ دسی‌بل می‌برد». Problem: no direction, and the printed rows give 97 − 91 = 6 and 103 − 91 = 12. Corrected c:62: «اگر پهنا ۵۰ برابر شود، تضعیف حدود ۷ دسی‌بل کم می‌شود؛ اگر طول دو برابر شود، حدود ۱۷ دسی‌بل. عددهای جدول گرد شده‌اند و شکاف‌ها بیضی فرض شده‌اند.» d:23: «خم شدن ده زبانه پشت سر هم تضعیف را حدود ۱۱ دسی‌بل کم می‌کند» (add «عددها گرد شده‌اند»). d:52: «چرا … تضعیف را فقط ۱۰ دسی‌بل کم می‌کند، نه ۱۸ دسی‌بل؟»

**M3** b:23. Now: «… ۲۷ دسی‌بل کمتر تضعیف می‌دهد. برای ۰٫۱ میلی‌متر مس هنوز ۹۷ دسی‌بل می‌ماند.» Problem: the only number the reader has for 0.1 mm is 236, and 236 − 27 is 209. The start value (124 dB at 2.129 MHz, my calculation and the figure) is missing. Corrected: «در این بسامد، ۰٫۱ میلی‌متر مس موج فرستنده دور را ۱۲۴ دسی‌بل تضعیف می‌کند. برای منبع نزدیک، تضعیف ۲۷ دسی‌بل کمتر است: ۹۷ دسی‌بل.»

**M4** g:35, g:39, g:61, z:3. Now: «فقط ۱۴ دسی‌بل بهتر از هیچ»؛ «تقریباً بی‌اثر»؛ «چند سانتی‌متر سیم اتصال آن را بی‌اثر می‌کند». Problem: 14 dB is one fifth of the field, not "no effect"; the key idea contradicts the table. Corrected g:35: «تضعیف ۳۰ دسی‌بل می‌شود: فقط ۱۴ دسی‌بل بیشتر از سیم بدون خازن، و ۵۵ دسی‌بل کمتر از مقدار لازم.» Caption: «خازن با سیم اتصال ۵ سانتی‌متری تضعیف را فقط به ۳۰ دسی‌بل می‌رساند. با اتصال دورتادور، همان خازن به ۶۰ می‌رسد. از پنج حالت، فقط فیلتر سه‌قطعه‌ای و حذف رسانا بیش از ۸۵ دسی‌بل می‌دهند.» Key idea: «… با چند سانتی‌متر سیم اتصال، بخش بزرگی از تضعیف فیلتر از دست می‌رود.»

**M5** f:33, f:43. Now: «یک خوانش در یک محل می‌تواند ده دسی‌بل خوش‌بین باشد.»؛ «نخستین مزاحم در اتاقی با ۵۰ دسی‌بل پیدا شد». Problem: "optimistic" without a direction; "the first" reads as first in time. Corrected: «**خوانش یک محل می‌تواند تضعیف را ده دسی‌بل بیشتر از بدترین محل اتاق نشان دهد.**»؛ «در ۱۱ اتاق کهنه، در هیچ اتاقی با تضعیف بیشتر از ۵۰ دسی‌بل مزاحمی دیده نشد؛ برخی اتاق‌ها با ۳۰ دسی‌بل هم بدون مزاحم کار می‌کردند. این مشاهده‌ها حد پذیرش نمی‌سازند.» (Expert: confirm in the source.)

**M6** z:57. Now: «میدان مجاز $1/\sqrt2$ برابر می‌شود: ۳ دسی‌بل سخت‌تر». Corrected: «… پس تضعیف لازم ۳ دسی‌بل بیشتر می‌شود.» Same family, figure `answer`: the axis «تضعیف باقی‌مانده» for 192 dB, where nothing was lost → «تضعیف».

**M7** g:13. Now: «پاسخ: از ۱۰۰ دسی‌بل، ۱۶ دسی‌بل می‌ماند.» Problem: no "why", no condition. Corrected: «**پاسخ:** سیم با دیوار تماس ندارد؛ پس جریانی که موج بیرون در آن می‌سازد از لوله می‌گذرد و درون اتاق دوباره میدان می‌سازد. در مدل ما، برای این سیم و در ۱ متری آن، از تضعیف ۱۰۰ دسی‌بلی فقط ۱۶ دسی‌بل می‌ماند.» Same first clause in z:3. Table g:41: «حکم | نه» → «کمتر از میدان مجاز؟».

**M8** j:12. Now: «لوله تخلیه گاز در حالت درست همه هلیوم را به بیرون می‌برد.» Problem: a guarantee; Ch 24: «کسی که در اتاق است نمی‌تواند از سالم بودن آن مطمئن باشد». Corrected: «لوله تخلیه گاز برای بیرون بردن هلیوم ساخته شده است. کسی که در اتاق است نمی‌تواند از سالم بودن آن مطمئن باشد. اگر لوله بشکند یا بسته باشد، …»

**M9** j:36, j:56. Now: «هشدار اکسیژن‌سنج زمان زیادی نمی‌دهد»; the lesson never says what a person does. Problem: "not much time" is read "some time". Corrected, after j:36: «هیچ‌یک از این عددها زمان مجاز ماندن در اتاق نیست. با هر کوئنچ، هر گمان کوئنچ و هر هشدار اکسیژن همه باید بی‌درنگ بیرون بروند (@sec-ch24-i-helium).» j:56, end: «این‌ها لازم‌اند، ولی کافی نیستند.»

**M10** j:34. Now: «۱۸٫۸ درصد» and «۱۹٫۵ …، مقداری که راهنمای بریتانیا برای هشدار اکسیژن‌سنج مناسب می‌داند». Problem: «مناسب» beside an oxygen value; whether 18.8 is bad is left open. Corrected, added: «۱۸٫۸ درصد کمتر از این مرز هشدار است. بالاتر بودن میانگین از ۱۹٫۵ هم بی‌خطر بودن اتاق را ثابت نمی‌کند.»

**M11** j:24, j:67, z:75. Now: «پس همان لوله‌های باریک … را می‌خواهند»؛ «چرا خروجی فشار اتاق باید از لوله‌های باریک ساخته شود؟» Problem: reads as an instruction to put narrow pipes into a pressure outlet; that they resist the gas is not said. «باید در برابر یخ و گرد باز بمانند» reads "open towards ice". Corrected: «خروجی فشار و هواکش هم سوراخ‌هایی در پوسته‌اند و باید جلوی موج را بگیرند، بی‌آنکه جلوی گاز را بگیرند. لوله‌های باریک @sec-ch54-e-pipe موج را ضعیف می‌کنند، ولی در برابر جریان گاز هم مقاومت دارند. اندازه آن‌ها را فقط سازنده تعیین می‌کند؛ یخ و گرد نباید آن‌ها را ببندد.» Question: «چرا نمی‌توان برای خروجی فشار فقط یک سوراخ گشاد در پوسته باز کرد؟»

**M12** j:40. Now: «دهانه باید ۳ متر … دور باشد.» Problem: a distance is read as safe beyond it; Ch 24 forbids going near the outlet and names flames. Add: «این فاصله به معنای بی‌خطر بودن بیرون از آن نیست: گاز دهانه بسیار سرد است و هیچ‌کس نباید به آن نزدیک شود (@sec-ch24-i-helium).»

**M13** m:17, g:51, g:57. Now: «بدون نظر سازنده»؛ «اگر سازنده دستگاه اجازه دهد، دماسنجی مستقل با باتری». Problem: «نظر» is an opinion; the battery thermometer is called «بهترین پاسخ» though a battery can be drawn to the magnet, and the box m:17 also names the safety officer. Corrected m:17: «بدون تأیید سازنده و مسئول ایمنی». g:57: «اگر سازنده دستگاه و مسئول ایمنی تأیید کنند، دماسنجی که برای این اتاق پذیرفته شده است جای آن را می‌گیرد. باتری و قطعه‌های فولادی به آهنربا جذب می‌شوند؛ پس هر دماسنج باتری‌داری مناسب نیست.»

**M14** h:23. Now: «بدن را خودسرانه به زمین وصل نکنید … فقط در پژوهشی … مجاز است.» Problem: «خودسرانه» forbids only those without permission, and «مجاز» is a verdict. Corrected heading: «هیچ‌کس نباید بدن را به زمین یا به جعبه وصل کند». Text: «… راه جریان برق از بدن می‌شود و می‌تواند مرگبار باشد. مقاله بالا گزارش یک پژوهش است، نه روش کار. …»

**M15** «موج پایدار» (a, z, figure `need`, 7 places), later «موج باریک». Problem: «پایدار» is "stable" (listed trap); in the story the wave goes on and off; and it stands next to «موج ایستاده» in lesson f. Never defined. Corrected, a:12: «موجی را که بسامد آن ثابت است **موج تک‌بسامد** می‌نامیم.» Then this word everywhere, also for «موج باریک».

**M16** a:16, a:34, n:20. «میدان مجاز»، «بزرگ‌ترین درز مجاز». Problem: «مجاز» is a verdict; the limit is the group's own. Add at a:14: «این مرز را خودمان برگزیده‌ایم؛ حد هیچ استانداردی نیست. میدان متناظر با آن را در این فصل **میدان مجاز** می‌نامیم.» n:20: «بلندترین درز برای تضعیف ۸۵ دسی‌بل».

**M17** d:27, f:31, f:47, h:19. «گروه» is the team of the book. f:47 «گروه در روش خود بررسی می‌کرد که هیچ کابلی از لوله‌های دیوار نگذرد» says that our group checked the pipes, which destroys the story. Corrected: «پژوهشگران بریتانیایی پیش از هر آزمون وارسی می‌کردند که هیچ کابلی از لوله‌های دیوار نگذشته باشد.»

**M18** f:37. Now: «در وضعیت غیرفعال است … طرح بازنگری آن در فوریه ۲۰۲۵ تصویب شده و تا پایان ۲۰۲۶ ویرایش تازه‌ای در آن صفحه نیست». Problem: reads as if the revision itself were approved; «تا پایان ۲۰۲۶» is a deadline, and the page was read on 24 December. Corrected: «ویرایش ۲۰۰۶ از ۳۰ مارس ۲۰۲۳ در فهرست استانداردهای غیرفعال است، یعنی دیگر به‌روز نمی‌شود [@ieee299_2006]. در فوریه ۲۰۲۵ آغاز کار بازنگری تصویب شد [@ieee_p299_2025]؛ در دسامبر ۲۰۲۶ ویرایش تازه‌ای در آن صفحه نبود.» The notes «ما فقط صفحه‌ها را باز کردیم» (here) and «ویرایش ۲۰۰۷ … را باز کردیم» (a:58) go to the data table.

**M19** d:23, d:43. Now: «شکستن یک زبانه … دیده نمی‌شود»؛ «دو فلز متفاوت در رطوبت خورده می‌شوند». Problem: reads "invisible to the eye"; and usually one of the two metals corrodes. Corrected: «شکستن یک زبانه از ۲۰۰ زبانه تضعیف را تقریباً تغییر نمی‌دهد.»؛ «اگر دو فلز متفاوت در هوای مرطوب با هم تماس داشته باشند، یکی از آن‌ها زودتر خورده می‌شود.»

**M20** n:36 to n:48. Title «دو راه ورود با هم», but three are added (door, window, cable). → «سه راه ورود با هم». n:14 «لوله‌های باریک همان مساحت را در ۵ سانتی‌متر می‌بندند» (reads: the air is shut off) → «لوله‌های باریک با همان مساحت باز، به فقط ۵ سانتی‌متر طول نیاز دارند.»

**M21** i:51, i:57 «در حالت عادی» ("normally"; and «حالت کاری عادی» is the SAR mode of Ch 37) → «وقتی میدان برقرار است»؛ i:57: «چرا اندازه‌گیری میدان راهرو پیش از هر کوئنچ برای نقشه دسترسی کافی نیست؟» j:22 «دری که رو به داخل باز می‌شود با این فشار شاید باز نشود» is weaker than Ch 24 → «بسیاری از افراد نمی‌توانند دری را که رو به داخل باز می‌شود با این فشار باز کنند».

## UNCLEAR

**U1** b:27, b:35, the two quoted beliefs. «قفس میدان آهنربا را نگه می‌دارد» reads "the cage of the magnet's field"; «اتصال به زمین حفاظ را می‌سازد» reads "connection to the earth of the shield". → «قفس فارادی نمی‌گذارد میدان آهنربا بیرون برود.»؛ «پوسته فقط وقتی کار می‌کند که به زمین وصل باشد.» In b:35 then «اتصال زمین حفاظتی برای ایمنی برق لازم است و نباید برداشته شود».
**U2** b:9. «جریانی با مقاومت $R_s$ می‌راند»؛ «جریان ورق میدان مغناطیسی را از دو سو تأمین می‌کند». → «میدان $E$ در ورق جریانی می‌سازد. مقاومت یک مربع از ورق، با هر ضلعی، $R_s=1/\sigma t$ است. جریان ورق برابر است با اختلاف میدان مغناطیسی دو سوی آن.»
**U3** b:33. «میدان گرادیان‌ها در کیلوهرتز بیشتر باز می‌گردد» (more or mostly?). → «بخش بزرگ‌تر میدان متغیر گرادیان‌ها، با بسامد کیلوهرتز، از دیوار باز می‌گردد».
**U4** One symbol, several meanings, without a warning: in lesson d $s$ is the distance of the contacts (line 9) and the width of a strip (line 33); $p$ is mesh pitch, mode number and overpressure; $c$ is the speed of light and the oxygen content (j:31); $a$ and $b$ are a sphere, a wire, the sides of the room, a pipe and an ellipse. At least: strip width $w$, oxygen $x_{\mathrm{O_2}}$, overpressure $\Delta p$ (as in Ch 24).
**U5** d:33. «پنجره باید نور را عبور دهد و جریان را هم.» → «نور باید از پنجره بگذرد، ولی جریان دیوار هم باید در سطح آن ادامه یابد.» d:39 «آنچه را از اولی گذشته باز ضعیف می‌کند» («باز» = open) → «میدانی را که از لایه اول گذشته است دوباره ضعیف می‌کند».
**U6** Figure `current` and its caption. «هیچ خط جریانی با این گام»؛ «هر خط ۱ واحد … نیم واحد»: unit of what? → label: «جریان کوچک‌تر از آن است که خطی رسم شود»; caption: «میان دو خط همسایه در سمت بیرون دو برابر سمت درون جریان می‌گذرد.»
**U7** g:39, g:46, z:3. «فیلتر سه‌قطعه‌ای» is met first in a caption; the row «۱ نانوفاراد، ۱ میکروهانری، ۱ نانوفاراد» names no parts. Add after g:37: «**فیلتر سه‌قطعه‌ای** دو خازن دارد که هر دو دورتادور به دیوار وصل‌اند، و میان آن‌ها القاگری در مسیر سیم.» Row: «فیلتر سه‌قطعه‌ای: خازن ۱ نانوفاراد، القاگر ۱ میکروهانری، خازن ۱ نانوفاراد».
**U8** g:55, g:57, j:52. «هر عبور تازه از دیوار»؛ «همه عبورها»؛ «عبوری که …». → «هر سیم، کابل یا لوله تازه‌ای که از دیوار بگذرد»؛ «همه کابل‌ها و لوله‌ها را از یک صفحه فلزی می‌گذرانند: …».
**U9** g:19. «در این راه هیچ مقداری از مس قرار ندارد». → «جریان سیم از درون مس نمی‌گذرد؛ پس ضخامت مس در پاسخ وارد نمی‌شود.»
**U10** g:23. «بازتاب‌ها می‌توانند نتیجه را ده دسی‌بل یا بیشتر … ببرند. حکم عوض نمی‌شود، چون … حداقل ۲۱»: "or more" has no upper end, so the conclusion does not follow for the best case. → «در داستان، تضعیف ۶۹ دسی‌بل کمتر از مقدار لازم است و بازتاب‌ها حکم را عوض نمی‌کنند. در بهترین حالت آزموده، کمبود ۲۱ دسی‌بل است و آنجا اطمینان کمتر است.»
**U11** f:56. «گیرنده چیزی بالاتر از نوفه خود نشان نمی‌دهد. چه نتیجه‌ای …» → «پشت دیوار، خوانش گیرنده با نوفه خود آن برابر است. درباره تضعیف دیوار چه می‌توان گفت؟»
**U12** Headings that do not name their subject. a:10 «… رقابت می‌کند» → «موج تک‌بسامد را با نوفه یک پیکسل مقایسه می‌کنیم»; f:21 «اتاق خودش جعبه‌ای برای موج است» → «موج‌های ایستاده در اتاق»; g:53 «قاعده دیوار» → «قاعده عبور رساناها از دیوار»; h:13 «بدن همان سیم در لوله است» → «بدن، رسانایی که از تونل می‌گذرد»; i:5 «آنچه از آهنربا بیرون می‌رود» → «میدان آهنربا بیرون از اتاق»; i:30 → «آنچه میدان آهنربا را تغییر می‌دهد»; j:38 → «دهانه لوله تخلیه گاز».
**U13** «می‌بیند» of instruments: f:19, f:47, h:28, h:43, h:55, z:48. → «نشان می‌دهد»، «ثبت می‌کند». h:43: «مزاحم باید در گیرنده مرجع، نسبت به نوفه آن، بسیار قوی باشد.» (The present caption, "stronger than the coil", does not agree with the row $u=10$, $v=10$.)
**U14** h:11. «به حدود ۱۰۰ می‌رسید»: no unit, and the data table says 110. → «به حدود ۱۱۰ میلی‌ولت بر متر می‌رسید». h:47 «ضریب‌ها را در طول تصویر بازمی‌یابد» → «ضریب‌ها را هنگام ثبت تصویر پیوسته از نو حساب می‌کند»; h:65 «میدانی که خود آهنربا می‌فرستد» → «می‌سازد».
**U15** h:17. «بخش بیرونی میدان را می‌گیرد» reads "takes the outer part of the field". → «بخشی از بدن که بیرون از جعبه است، مانند آنتن عمل می‌کند و پتانسیل همه بدن را نسبت به جعبه به نوسان درمی‌آورد. بخشی که درون جعبه است این نوسان را با میدان الکتریکی به سیم‌پیچ می‌رساند.»
**U16** i:24, i:26. «برای تصویر، ورق روی کاغذ به چهار شرط پذیرفتنی بود»: a sheet on paper. «فولاد خوب … بدتر»: good for what? → «از نظر کیفیت تصویر، محاسبه نشان داد که ورق فولادی با چهار شرط پذیرفتنی است: …»؛ «فولادی با نفوذپذیری زیاد … کم» (expert: the property of Ch 28).
**U17** j:46, j:50, j:51. «از درون، بدون کلید و با فشار اتاق، راه خروج چیست؟» → «کسی که در اتاق است، بدون کلید و وقتی فشار اتاق زیاد شده، چگونه بیرون می‌رود؟»؛ «تخت و کپسول مجاز این اتاق» → «تخت و کپسول گازی که برای این اتاق پذیرفته شده‌اند»؛ «اتاق بیرون بردن بیمار پیش از احیا کجاست؟» → «بیمار را برای احیا بی‌درنگ به کدام محل بیرون از اتاق آهنربا می‌برند؟»
**U18** j:36. «نشت آهسته را ولی اکسیژن‌سنج می‌تواند پیش از احساس کردن نشان دهد، چون …». → «ولی اکسیژن‌سنج می‌تواند نشت آهسته هلیوم را نشان دهد، پیش از آنکه کسی چیزی احساس کند. بدن انسان کمبود اکسیژن را هشدار نمی‌دهد.» j:28, j:36 «گاز ۲۰ درجه» → «۲۰ درجه سلسیوس».
**U19** m:27, m:29. «چرا طول یک شکاف مهم است و مساحت آن نه، و در، پنجره و لوله …»: the «نه» runs on. → «توضیح دهید چرا طول شکاف مهم‌تر از مساحت آن است، و همین استدلال را برای درز لنگه، پنجره و لوله هوا به کار ببرید؛». m:29 «نیازهای ایمنی اتاق را بررسی کنید» promises a skill that box j:7 denies → «پرسش‌های ایمنی اتاق را بشناسید».

## WISH

**S1** m:9 «هیچ جای آن سوراخ نشده است»: the wall has a pipe, named two sentences later. → «و کسی سوراخ تازه‌ای در آن نساخته است».
**S2** a:14 «نوفه‌های مستقل با توان جمع می‌شوند» → «توان نوفه‌های مستقل با هم جمع می‌شود»; a:46 «ایستگاه‌های هواپیما» → «فرستنده‌های درون هواپیما»; e:59 «برای نور شفاف است» → «چرا نور از همان لوله می‌گذرد؟»
**S3** c:72 «شکاف ۱ میلی‌متری بلندتر از …» → «شکافی به پهنای ۱ میلی‌متر، اگر بلندتر از حدود ۱۴ سانتی‌متر باشد، …». z:183 «درست درآمدند» → «با مقدارهای شناخته‌شده سازگار بودند».

## Glossary

- `RF shielded room`: drop «؛ قفس فارادی» (it is the shell) or write «پوسته آن را قفس فارادی هم می‌نامند».
- `shielding attenuation`: → «نسبت میدان بدون دیوار به میدان پشت دیوار، در یک فاصله از فرستنده و بر حسب دسی‌بل.»
- `feed-through filter`: «محافظ آن» → «بدنه آن». `penetration panel`: «می‌گذرند از فیلترها و لوله‌های آن» is good; keep.
- `magnetic polarizability of an aperture`: the text (c:37) also says that the factor 2 of the wall is written separately; add «بدون عامل ۲ بازتاب دیوار».
- `reference receiver`: «فقط مزاحم را می‌گیرد» is the aim, not a fact (h:45) → «گیرنده دومی که طوری گذاشته می‌شود که مزاحم را بگیرد و سیگنال جسم را تا حد ممکن نگیرد، …».
- `zipper artifact` (row 1062, Ch 45): «کدگذاری فاز» → «کدگذاری فازی».
- New: single-frequency interference, «موج تک‌بسامد», «موج مزاحمی با بسامد ثابت که همه توان آن در یک ستون تصویر می‌افتد.», 54; room mode, «مد اتاق», «موج ایستاده‌ای که میان دیوارهای رسانای اتاق در بسامدی معین برقرار می‌شود.», 54.

## Print

- p37, summary table, row of the mesh: «فاصله سیم‌ها $\ll\lambda$» prints with $\lambda$ next to the Persian words, so from right to left it reads "spacing, lambda, ≪": the relation turns round. Write «$p\ll\lambda$، که $p$ فاصله سیم‌هاست».
- p23, f:19: «$-109$ و در ۱ کیلوهرتز $-129\ \mathrm{dBm}$» breaks after −109, which has no unit. Give both the unit, or a small table (band 100 and 1 kHz; noise; largest attenuation 97 and 117).
- Directions: outside is on the right in figures `test` and `bench`, but on the left in `pipe`; `test` does not say «بیرون» and «درون» at all. Put outside on one side in all three, preferably the right, and label `test`.
- p31, plan of the room: the corridor of the text («راهرو در راستای محور») is not drawn or named; the numbers on the lines have no unit; the labels are the smallest of the chapter (`\footnotesize`). Add «راهرو» and «میلی‌تسلا». Table below: «4.56 و 3.00» are two quantities in one cell → two columns.
- p13, figure `sheet`: the limit and the curve of 127.7 MHz are both dashed; make one of them solid. p18, figure `slot`: the label «راه دوم، برای هر طول» lies on the grid line of 100.
- p39: the answers of the example steps and of exercise 4 are stretched («$71+100=171$»); display them. p38 and p39 are formula lists without verbs; exercises 1 to 4 need one sentence each.
- p15 has a figure alone with half a page of white; p33 and p29 end early. A page question for the final build.
- p33: the table of the door forces follows on the next page, after «برای ۲ متر مربع:».
- Correct: order of the pictures in `current` and `test` (captions begin with «راست:»), signs, powers, Persian subscripts, digits in tables, colons.

## New recurring faults for all writers

1. In a chapter with doors, «در» before or after a noun reads "in", and «در اثر» "because of": «لنگه»، «درها»، or another order.
2. «فاصله» in decibels beside a sender reads as its distance: «N دسی‌بل بیشتر از».
3. A rule for wires, printed after a paragraph on the body, applies to the body: say that it does not.
4. A reason in a safety table is read as an order of actions («پیش از خروج … باید کم شود»).
5. «شیمی» for "a shim" is chemistry. «موج پایدار» is not a wave of constant frequency.
6. A relation sign directly after a Persian word prints reversed: both sides stand in the formula.
7. Noise «در ۲۰ کیلوهرتز» reads as the frequency: «در پهنای باند».

## For `picture-words.yml`

«موج پایدار» → موج تک‌بسامد؛ «نوار زیپی» → آرتیفکت زیپی؛ «اتاق حفاظ‌دار» → اتاق محافظ؛ «محافظ (?:بافته|کابل)» → پوشش کابل؛ «هیچ شیمی» → شیم‌بندی؛ «خوانش خوش‌بین» → تضعیف را بیشتر از بدترین محل نشان می‌دهد؛ «قاعده دیوار» → قاعده عبور رساناها از دیوار؛ «مقاومت القایی» → واکنش القایی. Run each on the whole book first.

## Not checked

The sources (no web): so whether M5, M17 and M18 say exactly what the papers and pages say. The numbers, except: attenuation of 0.1 mm at both frequencies, the four rows of the slot table, 59 dB, one fifth.
The programs and the web edition. Chapters 55 to 77 are still first drafts: words there were counted, not read. The other two reviews were not read. Pages p01 to p07 and p44 were not looked at.
