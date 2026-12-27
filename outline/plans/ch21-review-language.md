# Chapter 21, review of the Persian editor

**Counts:** 13 WRONG, 29 MISLEADING, 16 UNCLEAR, 2 WISH; 60 rows.

`main` is `chapters/21-superconductivity-engineering.qmd`; `a:14` is line 14 of `chapters/21/_21-a-zero.qmd`, and so on for `b` to `i`, `m`, `z`.
"p. 21" is the printed page. "Corrected" is ready to paste; where it is part of a sentence, the rest stays with its references.

**General judgement.** Calm, short, natural Persian; the ways in, Hadi's objection in h:3 and the closing decision work and should stay.
گردابه and گردابی are kept apart in every sentence but one (row 38). The faults come in five families: (1) electrical and energy sentences that say
something physically false (rows 1 to 9); (2) «رسانایی» and «ابررسانایی», which are quantities or phenomena but are used for "a conductor", "a
superconductor" (row 20); (3) one word for two things: «هسته», «رشته», «عادی», «سخت‌تر»; (4) «حاشیه دما» against the settled «حاشیه دمایی»; (5) ratios
and percentages without their whole.

## WRONG

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 1 | e:19; z:108 | «ولتاژ روی مس می‌افتد و همه جریان $I$ از آن ولتاژ می‌گذرد»؛ «همه جریان $I$ از این ولتاژ می‌گذرد» | A current does not pass through a voltage; «ولتاژ می‌افتد» is read "the voltage falls". This is the reason for the main formula of the lesson. | e:19: «مس و رشته‌ها در هر متر سیم موازی‌اند، پس ولتاژ هر دو یکسان است. این ولتاژ در هر متر $\rho(I-I_c)/A_{\text{Cu}}$ است. توان سیم برابر است با حاصل‌ضرب این ولتاژ در کل جریان $I$:» z:108: «ابررسانا و مس موازی‌اند و ولتاژ آن‌ها یکسان است. توان کل برابر است با این ولتاژ ضرب در کل جریان $I$، نه فقط ضرب در بخشی که از مس می‌گذرد.» |
| 2 | e:13 | «در عمل فقط بخشی از کار در سیم گرم می‌شود.» | Work does not become warm. | «در عمل فقط بخشی از این کار درون سیم به گرما تبدیل می‌شود.» |
| 3 | b:78 | «نیروی میخکوبی با گرم شدن و با میدان قوی‌تر کم می‌شود.» | Contradicts c:25: $J_cB$ is zero at zero field, grows up to 4.1 T and falls only after that. What always falls in the fit is $J_c$. | «چگالی جریان بحرانی با گرم شدن ماده و با قوی‌تر شدن میدان کم می‌شود. پس به رابطه‌ای نیاز داریم که $J_c$ را در هر میدان و دما بدهد.» |
| 4 | e:37, caption (p. 21) | «بالاتر از ۶٫۸ کلوین گرما از خنک‌سازی بیشتر است.» | The figure itself shows the lines crossing again near 7.9 K ($20.0/5.46+4.2=7.86$). Above that, cooling is larger. | «گرمای تولیدشده در مس و کمترین خنک‌سازی هلیوم، برای سیم ۳ تسلا که همه سطحش در هلیوم باشد. میان حدود ۶٫۸ و ۷٫۹ کلوین گرما از خنک‌سازی بیشتر است؛ پس شرط پایداری برودتی برقرار نیست.» |
| 5 | g:39 | «چنان به هم می‌پیوندد که مقاومتش اندازه‌گیری معمولی را به صفر می‌رساند» | Says that the resistance brings the measurement to zero. | «**اتصال ابررسانا** ([superconducting joint]{.ltr}) رشته‌های دو سیم را چنان به هم می‌پیوندد که اندازه‌گیری معمولی نمی‌تواند مقاومت اتصال را از صفر تشخیص دهد.» |
| 6 | g:41 | «برای اتصال لحیمی روی هم، ۱۰۰ نانواهم در هر سانتی‌متر مربع گزارش کرد» | «در هر» is "per": four square centimetres would then give 400 nΩ, but the text gets 25. The quantity is resistance times area. | «سازنده‌ای در سال ۲۰۲۵ برای دو نوار که روی هم لحیم شده‌اند، مقاومت ۱۰۰ نانواهم را برای سطح تماس یک سانتی‌متر مربع گزارش کرد. مقاومت با سطح تماس نسبت وارون دارد.» Then: «… سطح تماس ۴ سانتی‌متر مربع و مقاومت هر اتصال $100/4=25$ نانواهم می‌شود:» |
| 7 | e:67, key idea | «سیم فقط اگر خنک‌سازی از گرمای مس بیشتر باشد خودبه‌خود بازمی‌گردد» | e:61 says the opposite six lines earlier: a short zone also recovers, by conduction. «جریان اضافه» reads "extra current"; «بازمی‌گردد» has no destination. | «وقتی دما از دمای اشتراک جریان بالاتر برود، بخشی از جریان که از $I_c$ بیشتر است به مس می‌رود و گرما تولید می‌کند. ناحیه کوتاه با رسانش گرما دوباره ابررسانا می‌شود. ناحیه بلند فقط وقتی دوباره ابررسانا می‌شود که خنک‌سازی از گرمای مس بیشتر باشد، و سیم آهنربای بالینی با این شرط طراحی نشده است.» |
| 8 | a:29 | «قانون فاراده می‌گوید میدان الکتریکی روی یک مسیر بسته با آهنگ تغییر شار برابر است» | A field is not equal to a rate of flux; the integral is, and with a minus sign, as the equation below shows. | «قانون فاراده می‌گوید انتگرال میدان الکتریکی روی یک مسیر بسته برابر است با منفی آهنگ تغییر شار گذرنده از آن:» |
| 9 | a:35 | «حتی پس از قطع میدان بیرونی هم می‌ماند، چون جریانی القایی جای آن را می‌گیرد» | A current takes the place of a field; «آن» has two owners. | «حتی پس از قطع میدان بیرونی، شار درون ماده همان می‌ماند، چون جریان القایی در خود ماده آن را برقرار نگه می‌دارد (…)» |
| 10 | b:47 | «**چگالی جریان بحرانی** … جریانی است که در آن نیروی جریان به … می‌رسد» | A density defined as a current. In this chapter the difference between $J_c$ and $I_c$ is the subject. | «… چگالی جریانی است که در آن نیروی وارد بر گردابه‌ها در واحد حجم به بیشترین نیروی میخکوبی در واحد حجم، $F_p$، می‌رسد:» |
| 11 | f:44; z:18 | «شارژی درست است که بسیار کندتر از $\tau$ باشد»؛ «تغییر میدان بسیار کندتر از $\tau$» | $\tau$ is a time; nothing is slower than a time. | f:44: «این رابطه وقتی درست است که زمان شارژ بسیار بلندتر از $\tau$ باشد.» z:18: «زمان تغییر میدان بسیار بلندتر از $\tau$» |
| 12 | i:17 | «باید ۲۷ برابر مس به نوار افزود» | "Add 27 times" gives 28 times. $4.25/0.16=27$ is the ratio of the totals. | «برای رسیدن به همین مقدار، سطح مقطع مس نوار باید ۲۷ برابر شود.» |
| 13 | h:45, warning; h:64 | «سیم دمابالا سخت‌تر کوئنچ می‌کند»؛ «دیرتر کوئنچ می‌کند» | «سخت‌تر» is read "more violently", the reverse of what is meant, in a warning; «دیرتر» is "later". | h:45: «برای آغاز کوئنچ در سیم دمابالا انرژی بیشتری لازم است. ولی اگر کوئنچ آغاز شود، آشکار کردن و مهار آن دشوارتر است. حفاظت باید پیش از سیم‌پیچی طراحی شود.» h:64: «چرا آغاز کوئنچ در رسانای دارای حاشیه دمایی بزرگ به انرژی بیشتری نیاز دارد، ولی حفاظت آن دشوارتر است؟» |

## MISLEADING

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 14 | e:77 | «رشته و مس، سیم را در میدان ثابت ایمن می‌کنند.» | Read as a promise of safety, and false after $\alpha=1.25$ and a quench energy of 0.6 mJ. | «رشته نازک خطر پرش شار را کم می‌کند و مس گرمای ناحیه عادی را. تا اینجا میدان ثابت بود؛ هنگام شارژ میدان تغییر می‌کند.» |
| 15 | c:75 | «در این حالت طرح دیگر حد ۷۰ درصد را رعایت نمی‌کند.» | «طرح دیگر» is read "another design". | «در این حالت نسبت روی خط بار از حد ۷۰ درصد بیشتر است و طرح پذیرفته نمی‌شود.» |
| 16 | d:78 | «سیم‌سازی ابررسانایی با $J_c$ دو برابر … می‌سازد. قطر رشته چند برابر شود تا حد همان قدر رعایت شود؟» | «سیم‌سازی ابررسانایی» is "superconducting wire-making"; «تا حد» is "up to". | «ماده تازه‌ای $J_c$ دو برابر، ولی گرمای ویژه و دمای بحرانی یکسان دارد. بیشترین قطر رشته بدون پرش شار چند برابر می‌شود؟» Also d:3: «یک سازنده سیم دو نقشه می‌فرستد». |
| 17 | b:25; b:5 (headings) | «جریان گردابه‌ها را هل می‌دهد»؛ «میدان در بسته‌های برابر وارد می‌شود» | First three words are read "the flow of the vortices". Both headings are pictures; «بسته» is the closed circuit in this chapter. | b:25: «جریان الکتریکی به گردابه‌ها نیرو وارد می‌کند»؛ b:5: «میدان به شکل گردابه‌هایی با شار برابر وارد می‌شود» |
| 18 | b:33, caption | «جریان بر همه گردابه‌ها نیروی هم‌جهت وارد می‌کند. گردابه‌هایی که در محل نقص‌ها قرار دارند این نیرو را تحمل می‌کنند.» | «نیروی هم‌جهت» is read "in the direction of the current"; the figure shows it perpendicular. Only 4 of the 18 vortices sit on a defect: the reader asks why the others stay. | «جریان به همه گردابه‌ها نیرویی عمود بر خود وارد می‌کند. نقص‌ها گردابه‌های روی خود را نگه می‌دارند، و چون گردابه‌ها یکدیگر را می‌رانند، بقیه نیز در جای خود می‌مانند.» (The second reason is from my general knowledge; the expert should confirm it.) |
| 19 | b:27 | «پس سهم هر متر از یک گردابه چنین است» | A share of what? $f$ is never named as a force on a length. | «پس نیروی وارد بر هر متر از طول یک گردابه چنین است:» |
| 20 | b:27, e:51 (twice), h:64, i:65; h:25, d:78, f:81 | «رسانایی با چگالی جریان …»؛ «رسانایی با ۱۷۶ میلی‌متر مربع مس»؛ «چنین رسانایی»؛ «ارزان‌ترین رسانایی که»؛ «مانند ابررسانایی به پهنای ۴ میلی‌متر»؛ «هر سیم ابررسانایی» | `decisions.md` keeps «رسانایی» for conductance, and «ابررسانایی» is the phenomenon. | b:27: «اگر در رسانا چگالی جریان $J$ باشد، میدان $B$ به هر واحد حجم آن نیروی $JB$ وارد می‌کند.» e:51: «سیمی داشت که سطح مقطع مس آن ۱۷۶ میلی‌متر مربع بود»؛ «چنین سیمی». i:65: «بهترین انتخاب، ارزان‌ترین رسانا میان آن‌هایی است که همه خواسته‌ها را برآورده می‌کنند.» h:25: «مانند یک رشته ابررسانا به پهنای ۴ میلی‌متر رفتار می‌کند». f:81: «هر سیم ابررسانا» |
| 21 | d:3, 16, 45, 47, 64; f:30, 53; z:114; figure 21.5 | «هسته ۰٫۸۲ میلی‌متری»؛ «هسته یک‌تکه»؛ «یک هسته ضخیم» | «هسته» was defined two lessons earlier as the core of a vortex, and the book uses it for the nucleus. | Keep «هسته گردابه». For the wire: «ابررسانای یک‌تکه ۰٫۸۲ میلی‌متری»؛ f:53, z:114: «مانند یک ابررسانای یک‌تکه ضخیم»؛ figure: «ابررسانای یک‌تکه، ۸۲۰ میکرومتر». z:257: «بخش اصلی برنامه» |
| 22 | e:31, e:61, e:63, h:41; figures 21.3, 21.4 | «آلیاژ عادی»؛ «ناحیه عادی»؛ «حمل جریان در حالت عادی»؛ «هسته عادی گردابه» | The normal state is never defined, and e:63 uses the same phrase for "in ordinary operation", two lines after «ناحیه عادی». | a:16, new sentence: «بالاتر از این دما، ماده مانند فلزهای دیگر مقاومت دارد؛ می‌گوییم در **حالت عادی** ([normal state]{.ltr}) است.» e:31: «باید از خود آلیاژ بگذرد که در حالت عادی مقاومت ویژه‌ای بسیار بزرگ‌تر از مس سرد دارد». e:61: «بخشی از سیم را که در حالت عادی است ناحیه عادی می‌نامیم.» e:63: «نه برای کار روزانه، که در آن ابررسانا همه جریان را می‌برد» |
| 23 | c:56 | «این سنجه از $I/I_c$ سخت‌گیرانه‌تر است.» | Known fault: larger or smaller? | «این نسبت از $I/I_c$ بزرگ‌تر است؛ پس حاشیه واقعی جریان کمتر از آن است که $I/I_c$ نشان می‌دهد.» |
| 24 | c:71, title of the warning | «سه عدد که به جای هم به کار می‌روند» | Read as permission: three interchangeable numbers. | «سه سنجه حاشیه را با هم اشتباه نگیرید» |
| 25 | h:7; main:7; z:5 | «سیم ما با ۸ برابر مس $J_e=316$ دارد»؛ «پس نزدیک چهار برابر از اختلاف هادی فقط اختلاف مقدار مس است»؛ «بخش بزرگ آن اختلاف مقدار مس بود» | 316 is at 5.12 T, 1190 at 5 T, and the sheet says 330. Of the factor 1190/330 = 3.6, copper gives $9/2.65=3.4$. «چهار برابر از اختلاف» does not parse, and a factor 3.4 of 10 is not clearly "the large part". | h:7: «در ۵ تسلا، سیم ما با ۸ برابر مس $J_e=330$ دارد و سیم شتاب‌دهنده با ۱٫۶۵ برابر مس ۱۱۹۰ آمپر بر میلی‌متر مربع. پس ضریبی حدود ۳٫۴ از نسبت ده‌برابری دو برگه فقط نتیجه مس بیشتر سیم ما است.» z:5: «ولی ضریبی حدود ۳٫۴ از این نسبت ده‌برابری فقط نتیجه مس بیشتر سیم ما بود، …» |
| 26 | i:7, i:71; z:132 | «سیم‌پیچ را ده برابر نازک‌تر می‌سازیم»؛ «ده برابر نازک‌تر نمی‌کند» | Trap of section 4: "ten times thinner" is not an operation. | i:7: «با نوار، ضخامت سیم‌پیچ را به یک‌دهم می‌رسانیم.» i:71: «چرا با نواری که چگالی جریان آن ده برابر است، ضخامت سیم‌پیچ این آهنربا یک‌دهم نمی‌شود؟» |
| 27 | h:9 | «جریان بحرانی چند برابر کمتر می‌شود» | The same trap, and the number is in the figure (about 1190 against 4600 at 5 T). | «وقتی میدان عمود بر نوار است، جریان بحرانی بسیار کمتر است؛ در داده‌های این شکل و در ۵ تسلا، حدود یک‌چهارم مقدار آن در میدان موازی (@fig-ch21-je).» |
| 28 | h:41 | «گرمای ویژه فلز در ۲۰ کلوین بسیار بزرگ‌تر از ۴ کلوین است»؛ «دو مرتبه بزرگی یا بیشتر کندتر رشد می‌کند» | A heat compared with a temperature; "slower by two orders" is again a comparative with a factor. | «گرمای ویژه فلز در ۲۰ کلوین بسیار بزرگ‌تر از مقدار آن در ۴ کلوین است»؛ «ولی اگر ناحیه عادی پدید آید، سرعت رشد آن یک‌صدم یا کمتر است» |
| 29 | h:50; main:11 | «نایوبیوم–تیتانیوم رسانای تقریباً همه آهنرباهای بالینی است» | Clinical magnets with permanent magnets have no superconductor. | «نایوبیوم–تیتانیوم رسانای تقریباً همه آهنرباهای **ابررسانای** بالینی است»؛ main:11: «تقریباً همه آهنرباهای ابررسانای بیمارستانی» |
| 30 | h:50, 54; i:59; m:55 | «آهنربای انسانی ۱۱٫۷ تسلا» | A nickname: "human magnet". | At first use «آهنربای ۱۱٫۷ تسلا برای تصویربرداری از انسان»؛ then «آهنربای ۱۴ تسلا در هلند»؛ m:55: «برای آهنربای ۹٫۴ تسلا که از انسان تصویر می‌گیرد» |
| 31 | i:29; z:5 | «قیمت خود رسانا با شرط برابر»؛ «یک‌پنجم … و یک‌چهل‌وهفتم نوار است» | Table and summary are read alone: prices without year, field or temperature. | i:29: «قیمت خود رسانا با هزینه‌های سال ۲۰۲۱، در ۶ تسلا و ۴٫۲ کلوین و با ۷۰ درصد جریان بحرانی؛ بدون سیم‌پیچی، مس افزوده و کرایوستات.» z:5: «قیمت رسانا، با هزینه‌های سال ۲۰۲۱ و شرط برابر، …». Row i:42: «قیمت رسانا (۲۰۲۱)، نسبت به NbTi» |
| 32 | i:61 | «حتی با هدف ۱۰ دلار بر کیلوآمپر متر، رسانا ۶ برابر گران‌تر می‌ماند.» | Whose target, which conductor, compared with what? No source stands beside it. | «حتی اگر قیمت نوار به ۱۰ دلار بر کیلوآمپر متر برسد، حدود ۶ برابر قیمت نایوبیوم–تیتانیوم در @tbl-ch21-price است.» If somebody has set this target: name them and the year. |
| 33 | f:65 | «تغییر جریان در یک دقیقه گرمای کوپلاژ را ۶۰ برابر می‌کند. به همین دلیل نمی‌توان جریان آهنربا را به‌دلخواه سریع تغییر داد.» | «گرما» is energy here; the power grows 3600 times. And the voltage $L\,dI/dt$ (a:50) is another reason: about 740 V for one minute. | «ولی شارژ کامل در یک دقیقه انرژی کوپلاژ را ۶۰ برابر و توان آن را ۳۶۰۰ برابر می‌کند. این یکی از دلیل‌هایی است که جریان آهنربا را نمی‌توان به‌دلخواه سریع تغییر داد؛ دلیل دیگر ولتاژ $L\,dI/dt$ است.» |
| 34 | z:5 | «۵۰۰ آمپر آن روی خط بار ۶۷ درصد حد است و سیم ۱٫۸ کلوین حاشیه دارد. اتصال‌هایش مدار را می‌بندند» | "500 amperes of it"; per cent of which limit? All joints close a circuit, also soldered ones. | «در ۵٫۱ تسلا و ۴٫۲ کلوین، جریان کار ۵۰۰ آمپر ۶۷ درصد جریانی است که در آن خط بار به منحنی جریان بحرانی می‌رسد، و حاشیه دمایی ۱٫۸ کلوین است. مقاومت اتصال‌هایش چنان کم است که رانش میدان از حد کمتر می‌ماند.» |
| 35 | z:135 | «این مقدار در حد است، ولی فقط ۸ درصد جا می‌ماند.» | «در حد است» is "at the limit"; 8 per cent of what? | «این مقدار از حد کمتر است، ولی فقط به اندازه ۸ درصد حد.» |
| 36 | z:232; h:7 | «برازش رشته LHC»؛ «رشته‌سیم شتاب‌دهنده» | «رشته» is the filament of 60 µm; here the whole wire (strand) is meant. | «برازش سیم‌های [LHC]{.ltr}»؛ «سیم شتاب‌دهنده» |
| 37 | d:14 | «گردابه‌ها پشت نقص‌ها می‌مانند»؛ «هر جا گردابه‌ها حرکت کرده‌اند، در آستانه حرکت دوباره می‌ایستند» | Lesson b says AT the defects. The second sentence splits in two ways («حرکت دوباره» / «دوباره می‌ایستند»). | «نقص‌ها گردابه‌ها را نگه می‌دارند، پس تراکم آن‌ها از سطح به درون کم می‌شود.»؛ «گردابه‌هایی که حرکت کرده‌اند، جایی می‌ایستند که نیروی جریان درست برابر بیشترین نیروی میخکوبی است.» |
| 38 | f:67 | «مس نیز جریان گردابی خود را دارد» | The only place where گردابی meets گردابه: the reader thinks of vortices in the copper. | «در خود مس نیز جریان گردابی (@sec-ch08) القا می‌شود. این نام به گردابه‌های ابررسانا ربطی ندارد. در این شارژ آهسته، گرمای آن از هر دو اتلاف کوچک‌تر است.» |
| 39 | b:35 | «میدان الکتریکی $E=vB$ را در راستای جریان می‌دهد» | «راستا» has no sense; heat is produced because the field has the direction of the current. | «میدان الکتریکی $E=vB$ را هم‌جهت با جریان می‌دهد» |
| 40 | h:53; g:53; glossary | «با ۱۴ کیلومتر نوار REBCO و منبع دائم ساخته شده است» | "Built with a permanent source"; beside «آهنربای دائم» this misleads. | h:53: «با ۱۴ کیلومتر نوار [REBCO]{.ltr} ساخته شده است و منبع جریان آن همیشه وصل می‌ماند». Term: see the glossary list. |
| 41 | a:14, heading | «مقاومت ابررسانا کوچک نیست، در جریان ثابت صفر است» | First half read alone: "is not small". | «مقاومت ابررسانا در جریان ثابت صفر است، نه فقط بسیار کوچک» |
| 42 | h:58, key idea | «سیم NbTi با مس کم از نوار سال ۲۰۱۸ در میدان عمود عقب نمی‌ماند» | A race as a comparison, in a key idea; the quantity is missing. | «در ۵ تسلا و ۴٫۲ کلوین، چگالی جریان مهندسی سیم NbTi با مس کم تقریباً با مقدار نوار سال ۲۰۱۸ در میدان عمود برابر است.» |

## UNCLEAR

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 43 | c:58–72, d, e:13, 57, h:41, 64, i:38, m, z (15 uses) | «حاشیه دما» | Settled word (`decisions.md`, Ch 22, glossary): «حاشیه دمایی». The lesson also never says what the term means. | Everywhere «حاشیه دمایی». c:68: «اختلاف این دما و دمای کار را حاشیه دمایی می‌نامیم. برای سیم ما $6.04-4.2=1.8$ کلوین است.» |
| 44 | main:9, main:11; h:9 | «نوار ابررسانای دمابالا» | «دمابالا» stands in the title and the first table; h:9 has the bold name but gives only its layers. 20 K is not "high" for a new reader. | main, after the table: «ابررسانای دمابالا هم باید بسیار سرد باشد؛ «بالا» یعنی دمای بحرانی آن از ابررساناهای فلزی بسیار بالاتر است.» h:9: «**ابررسانای دمابالا** (…) ترکیبی مس‌اکسیدی با دمای بحرانی نزدیک یا بالاتر از ۷۷ کلوین، دمای جوش نیتروژن، است و ساختاری لایه‌ای دارد.» |
| 45 | d:8–10 | «کدام سیم زودتر گرم می‌شود و چرا؟» | The guess is never settled in words. | After the table: «**پاسخ حدس:** سیم یک‌تکه. اگر اندکی گرم شود، ورود شار ۸۸ برابر گرمای لازم را آزاد می‌کند و دما ناگهان بالا می‌رود.» |
| 46 | d:43, d:48 | «نسبت به گرمای لازم»؛ «رشته کمتر از نصف آن را» | «نسبت به» reads "compared with"; «آن» may be the 88-fold heat. | Header: «گرمای آزادشده تقسیم بر گرمای لازم». Caption: «… رشته ۶۰ میکرومتری کمتر از نصف گرمای آغازگر را آزاد می‌کند.» |
| 47 | d:50 | «شرط ایمن بودن بدون هیچ خنک‌سازی» | Safety word for a stability condition. | «شرط آنکه حتی بدون خنک‌سازی پرش شار رخ ندهد این است که …» |
| 48 | e:35, e:42 | «همه سطح سیم برهنه، ۹٫۱ میلی‌متر در محیط مقطع»؛ «$p$ محیط خیس‌شده است» | «محیط» is also "surroundings": "p is the wet environment". $T_0$ in the equation is not defined. | «فرض کنید سیم عایق ندارد و همه سطح آن در هلیوم جوشان است. محیط مقطع سیم ۹٫۱ میلی‌متر است.»؛ «$p$ طول محیط مقطع است که با هلیوم تماس دارد»؛ before the equation: «$T_0=4.2$ کلوین دمای هلیوم است.» |
| 49 | e:48–51 | $\alpha=1.25$ and then «در مقابل، …» | The conclusion is missing. | «چون $\alpha$ از ۱ بزرگ‌تر است، سیم ما پایداری برودتی ندارد.» |
| 50 | e:59 | «آهنربا را برای روزی آماده می‌کنند که حاشیه کافی نباشد» | A riddle. | «برای آهنربا سامانه حفاظت در برابر کوئنچ می‌سازند، چون ممکن است حاشیه روزی کافی نباشد (@sec-ch24).» |
| 51 | b:35–41 | Equation with $10^{-3}$ m/s, afterwards «سرعت فقط یک میلی‌متر بر ثانیه بود» | The assumed speed comes after its use; the voltage holds only if the vortices move in the whole wire. | Before: «برای مثال، سرعت یک میلی‌متر بر ثانیه را بگیرید:» After: «این مقدار کوچک به نظر می‌رسد. ولی اگر گردابه‌ها در همه ۷۶ کیلومتر سیم با این سرعت حرکت کنند، ولتاژ به ۳۹۰ ولت می‌رسد.» |
| 52 | h:13–15 | «در ۵ تسلای عمود»؛ «برگه روی میز بهترین نوار بود»؛ «میدان محوری ۵٫۰»؛ «میدان را موازی می‌بیند» | A perpendicular tesla; a sheet that is a tape; a listed trap; a tape that sees. | «در میدان عمود ۵ تسلا»؛ «عدد برگه روی میز از بهترین این نوارها بود»؛ «در سیم‌پیچ‌های دو سر آهنربا، مؤلفه محوری میدان ۵٫۰ و مؤلفه شعاعی حدود ۱ تسلا است. اگر پهنای نوار در راستای محور باشد، مؤلفه بزرگ‌تر میدان با سطح نوار موازی است.» |
| 53 | h:19, h:33, i:41, main:8 | «باید پخته شود»؛ «نزدیک ۱۰۰۰ کلوین می‌پزند»؛ «شعاع خمش پس از پخت»؛ «کرنش کششی ۰٫۲۵ درصد نسبت به بهترین حالت» | The workshop word is never tied to its term; the table lacks "smallest"; "0.25 per cent relative to the best state" can be read as a ratio. | h:19: «سپس نزدیک ۱۰۰۰ کلوین گرم می‌کنند تا ترکیب پدید آید. این عملیات گرمایی را در کارگاه «پخت» می‌نامند.»؛ «اگر سیم از کرنش بهینه ۰٫۲۵ درصد بیشتر کشیده شود، $J_c$ در ۱۲ تسلا ۱۳ درصد کمتر از بیشترین مقدار آن است.» Row: «کمترین شعاع خمش پس از پخت» |
| 54 | h:21 | «از ۵۷۰ در ۵ تسلا به ۹۲ در ۱۰ تسلا» | No quantity and no unit. | «$J_e$ آن از ۵۷۰ آمپر بر میلی‌متر مربع در ۵ تسلا به ۹۲ در ۱۰ تسلا می‌رسد.» |
| 55 | i:37–41 | «بله؛ ۰٫۶۷ خط بار»؛ «نزدیک»؛ «ممکن» | Cells that do not answer: 0.67 of what; «نزدیک» = near or almost? | «بله؛ نسبت روی خط بار ۰٫۶۷»؛ «حدود ۲ کیلومتر»؛ «با اتصال ابررسانا ممکن» |
| 56 | i:46 | «دو رسانای دیگر برای این آهنربا توانایی‌هایی دارند که به کار نمی‌آید» | First read as "have abilities for this magnet". | «توانایی‌های بیشتر دو رسانای دیگر در این آهنربا به کار نمی‌آید، ولی هزینه و خطر آن‌ها باقی می‌ماند.» |
| 57 | m:8, m:27, m:59 | «در ۴ تسلا و ۴٫۲ کلوین ۳۰۰ آمپر می‌برد»؛ «چون $10/13.5=0.74$ و $B_{c2}$ خود حد است» | «می‌برد» means the maximum in the opening table and the working current here; the load line needs the magnet's own field; 13.5 is not introduced. | m:8: «سیمی … در آهنربایی با جریان ۳۰۰ آمپر کار می‌کند. قوی‌ترین میدان در محل سیم، که خود آهنربا می‌سازد، ۴ تسلا است.» m:59: «میدان بحرانی بالا در ۱٫۹ کلوین ۱۳٫۵ تسلا است. حتی با ابررسانای بسیار زیاد، خط بار پیش از این میدان قطع می‌شود؛ پس نسبت از $10/13.5=0.74$ کمتر نمی‌شود.» |
| 58 | d:5; d:62 (captions) | Bold term with English name in a caption; «فقط پایین‌تر از حدود ۱٫۵ تسلا از این حد بزرگ‌تر است» | A term is introduced where its idea is built; two pictures begin with «راست:»; two «از» for two comparisons. | d:3: «… و در دومی ۱۸۸ **رشته** ([filament]{.ltr}) به قطر ۶۰ میکرومتر». d:5: «سطح مقطع سیم با مقیاس درست. راست: ابررسانای یک‌تکه. چپ: همان مقدار ابررسانا در ۱۸۸ رشته.» d:62: «… در میدان‌های کمتر از حدود ۱٫۵ تسلا، قطر ۶۰ میکرومتر از این حد بیشتر است.» |

## WISH

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 59 | z:237; i:9; g:57; z:245 | «خلوص RRR برابر ۱۰۰»؛ «مقاومت تسلیم»؛ «Bi-2212»؛ «فقط چکیده را خوانده‌ایم» | RRR is a ratio; «مقاومت» is electrical everywhere else; Bi-2212 is not introduced; notes on how a source was read do not belong in print (`writer-brief.md`). | «نسبت [RRR]{.ltr} برابر ۱۰۰»؛ «تنش تسلیم»؛ «سیم گرد از ابررسانای دمابالای [Bi-2212]{.ltr}»؛ move the note to the ledger |
| 60 | i:72; z:74 | «آهنربای کوچکی برای مچ دست»؛ «آهنربای مچ دست» | Read as a magnetic bracelet. | «آهنربای کوچکی برای تصویربرداری از مچ دست» |

## Glossary

Read: the 29 rows with first_chapter 21. Not named below = right and natural.

| Row | Now | Problem | Corrected |
|---|---|---|---|
| vortex | «رشته‌ای با هسته عادی …» | «رشته» is the filament (same chapter). | «لوله‌ای باریک از شار در ابررسانای نوع دو، با هسته‌ای که ابررسانا نیست و جریانی که دور آن می‌چرخد؛ شار آن یک کوانتوم شار است.» |
| persistent mode | «جریان گردان بدون افت آهنربای ابررسانا با سوییچ بسته.» | Broken chain; a mode defined as a current; the switch is not in this chapter. | «روش کار آهنربای ابررسانا که در آن جریان، پس از جدا شدن منبع، در مداری بسته و ابررسانا می‌ماند.» |
| cryostability | «طراحی رسانایی که پس از اخلال گرمایی موضعی …» | A property defined as a design; the text says every disturbance, not a local one. | «ویژگی سیمی که خنک‌سازی آن در همه دماها از گرمای مس بیشتر است و پس از هر اخلال گرمایی دوباره ابررسانا می‌شود.» |
| critical temperature | «… ماده در آن میدان ابررسانا نیست.» | «آن میدان» has no reference. | «دمایی که بالاتر از آن ماده ابررسانا نیست؛ با قوی‌تر شدن میدان کم می‌شود.» |
| superconductor | «رسانای بدون مقاومت الکتریکی زیر دمای بحرانی.» | Without steady current and critical surface it repeats the error of exercise 2. | «ماده‌ای که در زیر دما، میدان و چگالی جریان معینی، جریان ثابت را بدون مقاومت می‌برد.» |
| minimum quench energy | «… که ناحیه عادی را رشد می‌دهد.» | The heat makes the zone; the zone then grows by itself. | «کمترین گرمای ناگهانی و موضعی که ناحیه‌ای عادی می‌سازد که خودبه‌خود رشد می‌کند.» |
| stabilizer | «معمولا» | Spelling; the text has «معمولاً». | «معمولاً» |
| driven mode | «کار با منبع دائم» | «دائم» is "permanent" beside permanent magnets (row 40). | Proposal: «کار با منبع متصل»; definition: «کار آهنربایی که مدار آن بسته نیست و منبع جریان همیشه به آن وصل است.» |
| quench (no first_chapter) | «از‌دست‌رفتن ناگهانی ابررسانایی آهنربا و تبخیر سرماساز.» | e:61 defines it as growth of the normal zone; magnets without liquid have no boil-off. | «رشد خودبه‌خود ناحیه عادی در آهنربای ابررسانا، که انرژی میدان را به گرما تبدیل می‌کند.» Decide whether its bold place is Ch 21 or Ch 24. |

New rows proposed: normal state «حالت عادی»; normal zone «ناحیه عادی»; Stekly number «عدد استکلی» (Ch 24 still writes «پارامتر استکلی»).
Order of teaching: load line, current-sharing temperature and temperature margin have first_chapter 22, but the reader meets and needs them in c and e of
this chapter. Either move first_chapter to 21 with the bold names, or keep them plain here and say «در @sec-ch22 دقیق‌تر تعریف می‌شود».
«حالت پایدار بسته» is also in Ch 5 and Ch 25: keep it, although «پایدار» here means "lasting". Ch 25 makes it bold a second time. Ch 23, 26, 27, 58, 65, 66, 69, 70 (old text)
write «حالت پایا»: carry list.

## Print faults

1. p. 30, table 21.5: ranges are reversed: «20–15» for 15–20 and «1–0.3» for 0.3–1. Write «۱۵ تا ۲۰» and «۰٫۳ تا ۱».
2. Captions of tables 21.7, 21.8 and 21.9 have no full stop.
3. p. 40, derivation 2, step 4: two lines are stretched apart by the formulas. Set $k=\dots$ as a displayed equation.
4. p. 21, figure 21.7: the label «کمترین خنک‌سازی هلیوم» runs over the vertical axis; move it to the right.
5. p. 14, figure 21.4, left: label «۴٫۲» without «کلوین» beside «۲ کلوین» and «۶ کلوین».
6. p. 19, figure 21.6: the strip below 0.5 T is white like the region «پرش ممکن نیست», although the risk is largest there. Shade it, or begin the axis at 0.5 T.
7. p. 16, c:68: `$1.8$ کلوین` in prose; elsewhere «۱٫۸».
8. p. 32, i:21: in $500\ \mathrm{A}\times76\ \mathrm{km}=38000$ the unit of the result stands outside the formula, so the equality is false. Put $\mathrm{kA\,m}$ inside.
9. Pp. 20–21, 23–24 and 28–29: figures 21.7, 21.8 and 21.10 print away from their paragraph; p. 29 is mostly empty.

## NEW recurring faults, for all writers

1. **«رسانایی / ابررسانایی» with the indefinite «-ی»** are the names of a quantity and of a phenomenon. Write «سیمی که»، «ماده‌ای که»، «یک رسانا».
2. **A current does not pass through a voltage, work does not become warm, a resistance does not bring a measurement to zero.** Test each short causal sentence for its subject.
3. **«در هر سانتی‌متر مربع» for a resistance times area** says the inverse. Write «برای سطح تماس یک سانتی‌متر مربع».
4. **«کندتر از $\tau$»**: compare a time with a time.
5. **«باید N برابر … افزود»** is N+1. Write «باید N برابر شود».
6. **«دیگر» after a noun** («طرح دیگر») reads "another"; **«سخت‌تر»** before a verb reads "more violently".
7. **A caption with "above X"** is checked to the end of the axis: curves may cross twice.
8. **«ایمن» for a wire or a design** is a promise; name the risk that becomes smaller.

## For `picture-words.yml`

- words: «آهنربای انسانی» → «آهنربای تصویربرداری از انسان»؛ «بسته‌های (?:برابر|شار)» → «گردابه‌هایی با شار برابر»؛ «گردابه‌ها را هل» → «به گردابه‌ها نیرو وارد می‌کند»؛
  «حاشیه دما(?!یی)» → «حاشیه دمایی»؛ «هسته یک‌تکه» → «ابررسانای یک‌تکه»؛ «از کار می‌افتد» for a material → «دیگر ابررسانا نیست»؛ «حاشیه[^.]{0,15}مصرف» → «دما به دمای اشتراک جریان می‌رسد».
- traps: add «نازک‌تر» to the list of comparatives after «… برابر» (row 26 passed the checker), and «چند برابر کمتر».

## Not checked

- Sources, prices and the choice of data: only read as sentences. I recalculated only the numbers that a corrected sentence depends on (rows 4, 6, 12, 25, 26, 27, 33, 35, 57).
- The claims «آن سیم در کسری از ثانیه می‌سوزد» (e:31), «ارزان‌تر» (d:3) and «لغزش چندمیکرومتری دیگر مهم نیست» (h:41) have no number beside them: for the expert.
- Printed pages 7 to 44 were looked at; the last page image (references) was not. The web edition was not opened.
