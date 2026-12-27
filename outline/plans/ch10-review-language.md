# Chapter 10: review of the Persian editor

**59 rows: WRONG 10, MISLEADING 26, UNCLEAR 22, WISH 1.** Worst first in each table.

Files: `a` … `z` = `chapters/10/_10-a-first-law.qmd` … `_10-z-closing.qmd` (letter of the file); `c:89` = line 89.
Corrected text is ready to paste; words in English around it are instructions. Citations that follow a sentence stay.
Rows marked "from my knowledge" were not checked in a book.

## WRONG

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| W1 | c:89 | پس جسم سرد به گرمای کمی نیاز دارد، چه برای سرد شدن و چه برای گرم شدن ناخواسته. | Key idea, read alone. A body does not need heat in order to be cooled; heat is taken from it. The physics is reversed. | پس در دمای پایین گرمای کمی باید از جسم گرفت تا سردتر شود، و گرمای کمی هم کافی است تا ناخواسته گرم شود. |
| W2 | m:32 | تبخیر این مقدار انرژی به $11.06\times10^{6}/2564=4310$ لیتر هلیوم نیاز دارد. | Says that the energy is evaporated. | این مقدار انرژی می‌تواند $11.06\times10^{6}/2564=4310$ لیتر هلیوم را تبخیر کند. |
| W3 | d:3 | مقدار هلیوم در هر کیلوگرم یکی است. | "The amount of helium in each kilogram is the same": empty. The meant fact (same latent heat per kilogram) is lost, and it is the core of the puzzle. | در هر دو روش، تبخیر هر کیلوگرم هلیوم به یک اندازه گرما می‌گیرد. |
| W4 | d:30 | میان این دو، سهمی از ظرفیت گرمایی گاز را که به کار رفته است $\eta$ می‌نامیم. | «ظرفیت گرمایی» was defined in lesson a as heat per kelvin. Here it means the heat that the gas could take up. The same misuse stands in the caption of fig-ch10-fill (d:51), the x axis of `ch10-litres.tex`:5, h:3 («ظرفیت هلیوم») and the summary (z:3). $\eta$ is thus defined with the wrong quantity. | میان این دو، نسبت گرمایی را که گاز پس از تبخیر واقعاً می‌گیرد به بیشترین گرمایی که می‌تواند بگیرد، یعنی $h_g(T)$، $\eta$ می‌نامیم. (d:51: «روش وارد کردن هلیوم تعیین می‌کند گاز سرد چه مقدار گرما از فلز بگیرد.» Axis: «کسر گرمای گرفته‌شده با گاز از بیشترین مقدار ممکن، $\eta$». h:3: «گرمایی که هر لیتر هلیوم می‌گیرد». z:3: «گاز هلیوم نیمی از بیشترین گرمای ممکن را بگیرد».) |
| W5 | i:60 | عامل بولتزمان می‌گوید وقتی ذره‌ای انرژی برمی‌دارد، محیط چه تعداد ریزحالت از دست می‌دهد. | Key idea. The factor is a ratio, not the number of states lost. The first half also drops $k_B$. | آنتروپی برابر است با $k_B$ ضرب در لگاریتم تعداد ریزحالت‌ها؛ عامل بولتزمان نسبت تعداد ریزحالت‌های محیط پس از دادن انرژی $E$ به ذره، به تعداد آن‌ها پیش از آن است. (replaces the whole box) |
| W6 | b:80 | پله‌ای که از $k_BT$ بسیار بلندتر باشد در عمل وجود ندارد. | Key idea. The level exists; it is almost never occupied. Line 76 rightly says that the oscillation has not stopped. | ترازی که انرژی آن بسیار بیشتر از $k_BT$ باشد، تقریباً همیشه خالی است. |
| W7 | e:39 | هر ژول گرما در ۴٫۲ کلوین دست‌کم ۲۵ برابر گران‌تر از همان ژول در ۷۷ کلوین است. | 68.8/2.79 = 24.7 is the ratio of the two MINIMUM works. It is not a lower bound for real machines, and it is not "at least 25". | کمترین کار لازم برای گرفتن یک ژول گرما در ۴٫۲ کلوین حدود ۲۵ برابر کمترین کار لازم در ۷۷ کلوین است. |
| W8 | k:48 | پس هر چرخه سهم کوچک‌تری از دما می‌کاهد | By the lesson's own rule $T_2=T_1B_2/B_1$ every cycle removes the same FRACTION. What shrinks is the drop in kelvin. | پس کاهش دما بر حسب کلوین در هر چرخه کوچک‌تر از چرخه پیش است |
| W9 | f:61 | بقیه گرما، یعنی ۱٫۰۳ وات، در ۵۰ کلوین گرفته می‌شود. | "The rest" of 1.10 W happens to be 1.03, but the two sections are each 20 cm: 1.03 W ($0.007\times146.6$) ARRIVES at the joint, 0.07 W goes on, 0.96 W is taken there. «۶ درصد گرما» also has no whole. | به نقطه اتصال ۱٫۰۳ وات می‌رسد؛ ۰٫۰۷ وات آن به ۴٫۲ کلوین می‌رود و بقیه در ۵۰ کلوین گرفته می‌شود. (before it: «گرمایی که به ۴٫۲ کلوین می‌رسد فقط ۶ درصد مقدار آن بدون این اتصال است.») |
| W10 | g:3 | ظرف هلیوم آهنربا، که **کرایوستات** ([cryostat]{.ltr}) نام دارد، بر همین اصل ساخته می‌شود. | The cryostat is the whole assembly (outer wall, vacuum, shield, helium vessel). Everywhere else in the chapter «ظرف» is the 1500 L vessel inside it. | مجموعه‌ای که آهنربا را سرد نگه می‌دارد، یعنی دیواره بیرونی، فضای خلأ و ظرف هلیوم، **کرایوستات** ([cryostat]{.ltr}) نام دارد و بر همین اصل ساخته می‌شود. |

## MISLEADING

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| M11 | a:3 | این جمله عادی به نظر می‌رسد، ولی خطایی در آن هست که بعداً در شمارش هلیوم خود را نشان می‌دهد. | It never does. The count failed because $c$ was constant and the gas was ignored; line 90 and h:58 say that the first law was applied correctly. | این جمله عادی به نظر می‌رسد، ولی از نظر فیزیک دقیق نیست. |
| M12 | a:14 | پس فلز انرژی درونی دارد، ولی «گرما در خود» ندارد. | The chapter then says «گرمای فلز», «گرمای جرم سرد», «گرمای مس» at least 14 times (map figure, c:7, c:69, c:71, c:99, h:12, z:5), exactly what this sentence forbids. One definition repairs all of them. | پس فلز انرژی درونی دارد، ولی «گرما در خود» ندارد. از این پس «گرمای فلز» کوتاه‌شده این عبارت است: گرمایی که باید از فلز گرفت تا از دمای آغازین به ۴٫۲ کلوین برسد. |
| M13 | h:58 | فلز سرد گرمای کمتری دارد، گاز سرد بیشتر از تبخیر گرما می‌گیرد | The conclusion of the chapter: "cold metal HAS less heat" is the error of lesson a, and it is trivially true of any cold body. The point is the specific heat. | گرمای ویژه فلز در دمای پایین بسیار کوچک است، گرم شدن گاز سرد بسیار بیشتر از تبخیر گرما می‌گیرد |
| M14 | b:53 | اختلاف ۱۵ درصدی بیشتر از آن است که گرمای تبخیر در دمای پایین‌تر کمی بزرگ‌تر است. | «بیشتر از آن است که» is read "is greater than that…". Meant: mostly because. | دلیل اصلی این اختلاف ۱۵ درصدی این است که گرمای تبخیر در دمای پایین‌تر کمی بزرگ‌تر است. |
| M15 | s:83 | برای سیم‌پیچ بزرگ، نقشه نمونه سرد با فاصله ۸ و حداکثر ۱۲ میلی‌متر به کارگاه می‌رود. | «نمونه» is the specimen in the whole studio, so this is "the drawing of the cold SAMPLE", though the sample must stay warm. It also reads as the prototype and as «پاسخ نمونه». Two gaps cannot be given to a workshop. | برای سیم‌پیچ بزرگ، نقشه یک حلقه سرد آزمایشی با ضخامت عایق ۸ میلی‌متر به کارگاه می‌رود؛ اگر در ساخت ضخامت بیشتری لازم شد، حد آن ۱۲ میلی‌متر است. |
| M16 | s:53 | پیش از ساخت نهایی، یک حلقه سرد آزمایشی بسازید و $\mathcal Q$ آن را اندازه بگیرید. | Cannot be followed as written: the limit 410 contains $R_s$ (4.91/0.0120), so it holds only with the large sample inside. An empty loop needs 4.91/0.0110 = 447; a reader who measures 420 on an empty loop accepts a bad coil. | پیش از ساخت نهایی، یک حلقه سرد آزمایشی بسازید و $\mathcal Q$ آن را هنگامی اندازه بگیرید که نمونه بزرگ درون آن است. |
| M17 | s:19 | شعاع حلقه گرم، $a$: کوچک و بزرگ | The radius of the COLD loop is given nowhere before the answer (20 and 68 mm); figure 10.15 shows more than one gap. Tasks 1 to 5 depend on it. | Keep this row; change the next label «فاصله عایق» to «ضخامت عایق، $d$» (also in `ch10-studio.tex`:15) and add below the table: «شعاع حلقه سرد برابر است با شعاع حلقه گرم به اضافه ضخامت عایق، یعنی $a+d$.» |
| M18 | d:22 | یعنی **۷۳ برابر** گرمای نهان. | 73 here, 74 in the caption and figure just below, with no sentence joining them. | یعنی **۷۳ برابر** گرمای نهان. اگر گرمای نهان را هم بیفزاییم، گرمای کل ۷۴ برابر گرمای نهان می‌شود. |
| M19 | d:45 | این همان عاملی است که در حساب نخست گم شده بود. | «عامل» = factor, cause, or «عامل بولتزمان». 38 is the best case, not the factor that was missing. | حساب نخست فقط ستون $\eta=0$ را در نظر گرفته بود، یعنی گرم شدن گاز را به حساب نیاورده بود. |
| M20 | d:61 | بخش عمده توان سردکنندگی هلیوم در گاز سرد آن است، نه در تبخیر؛ هلیومی که سرد بیرون برود هدر رفته است. | Key idea. «توان» is watts; meant is heat per kilogram. "Wasted" is false: its latent heat was used. | بخش بزرگ گرمایی که هلیوم می‌تواند بگیرد، صرف گرم شدن گاز سرد می‌شود، نه تبخیر؛ گازی که سرد بیرون برود، این بخش را نگرفته است. |
| M21 | d:57 | ۱۵۰۰ لیتر هلیوم مایع در دمای اتاق ۱۱۲۴ متر مکعب گاز می‌شود. | "Liquid helium at room temperature". | ۱۵۰۰ لیتر هلیوم مایع پس از تبخیر و رسیدن به دمای اتاق، ۱۱۲۴ متر مکعب گاز می‌شود. |
| M22 | d:47 | ##### چگونه گاز را وادار به کار کنیم {.unnumbered} | In a chapter that defines «کار» as energy, "making the gas do work" suggests expansion work. A picture in a heading. | ##### روش وارد کردن هلیوم {.unnumbered} |
| M23 | e:65 | تبخیر هلیوم روی فلز گرم درست همین کار را می‌کند. | «کار» as "thing done", directly below a table of work in megajoules; reads as "does exactly this work". «راه سوم ۷۲ برابر گران‌تر است» just before it does not say than what. | کمترین کار راه سوم ۷۲ برابر مجموع دو سطر نخست است. تبخیر هلیوم روی فلز گرم نمونه‌ای از راه سوم است، چون همه گرما در ۴٫۲ کلوین گرفته می‌شود. (replaces both sentences) |
| M24 | e:67 | سرمای واقعاً پایین گران است، حتی وقتی مقدار گرما کم باشد. | "Low cold": سرما is not low, temperature is. «گران» is again a nickname for work. | گرفتن گرما در دمای بسیار پایین کار زیادی می‌خواهد، حتی وقتی مقدار گرما کم باشد. |
| M25 | f:3 | میله باید در حمل‌ونقل ضربه‌ای برابر سه برابر وزن آهنربا را تحمل کند. | «برابر سه برابر»; and the calculation at line 47 uses the cold mass (4714 kg), not the magnet. | میله‌ها باید در حمل‌ونقل نیرویی سه برابر وزن جرم سرد را تحمل کنند. |
| M26 | f:26 | در ۴ کلوین، رسانندگی مس خالص بیش از ده هزار برابر رسانندگی کامپوزیت است. | True only for the RRR 300 curve (about 27,000). The other curve, RRR 50, gives about 4500, and the reader cannot tell which one is «خالص». | در ۴٫۲ کلوین، رسانندگی مس با [RRR]{.ltr} برابر ۳۰۰ بیش از ده هزار برابر رسانندگی کامپوزیت است. |
| M27 | f:40 | سیمی که برق را خوب می‌برد، گرما را هم خوب می‌برد. | Answer 7 (z:160) uses a material that carries current without resistance and heat badly. The rule needs its case. | در فلز عادی، یعنی فلزی که ابررسانا نیست، سیمی که رسانای خوب برق است رسانای خوب گرما هم هست. |
| M28 | c:79 | سیم آهنربای بالینی مخلوطی از مس و آلیاژ ابررسانای نیوبیوم و تیتانیوم است، با هشت حجم مس در برابر یک حجم آلیاژ. | «مخلوط» of metals is an alloy or a powder. The wire has alloy filaments inside copper. | سیم آهنربای بالینی از رشته‌های آلیاژ ابررسانای نیوبیوم و تیتانیوم در زمینه‌ای از مس ساخته شده است؛ حجم مس هشت برابر حجم آلیاژ است. |
| M29 | g:52 | جرم سرد لوله‌ای هم برای هلیوم دارد: فولاد با قطر ۱۰ سانتی‌متر، ضخامت ۰٫۵ میلی‌متر و دو بخش ۳۰ سانتی‌متری. | Garden path: «جرم سرد لوله‌ای» = a tubular cold mass. The second half has no verb. | لوله‌ای هم برای ورود و خروج هلیوم به جرم سرد وصل است. این لوله فولادی ۱۰ سانتی‌متر قطر و ۰٫۵ میلی‌متر ضخامت دیواره دارد و از دو بخش ۳۰ سانتی‌متری ساخته شده است: یکی تا سپر و دیگری از سپر تا جرم سرد. |
| M30 | g:48 | $\alpha$ سهمی از انرژی است که مولکول در برخورد با سطح مبادله می‌کند | A share of what? It is the accommodation coefficient, relative to the greatest possible exchange. (Persian name from my knowledge: «ضریب تطبیق».) | $\alpha$ نسبت انرژی‌ای است که مولکول در برخورد با سطح مبادله می‌کند به بیشترین انرژی‌ای که می‌توانست مبادله کند، یعنی وقتی هم‌دمای سطح شود |
| M31 | g:67 | نشریه یک سازنده برای آهنربای بدون سردسازی حدود ۳ درصد در روز را گزارش می‌کند | 3 per cent of what? (m:16 repeats it with «نرخ».) | نشریه یک سازنده گزارش می‌کند که آهنربای بدون سردسازی هر روز حدود ۳ درصد حجم هلیوم خود را از دست می‌دهد |
| M32 | h:54 | هلیوم برای سرد کردن ۱۳۷۰ لیتر، حدود ممکن ۷۴۰ تا ۱۰۲۰۰ لیتر. | «حدود» = about, or limits. In z:3 «حدود فیزیکی» stands two sentences after «حدود ۱۴۰۰ لیتر». | هلیوم برای سرد کردن ۱۳۷۰ لیتر، با حد پایین ۷۴۰ و حد بالای ۱۰۲۰۰ لیتر. (z:3: «حد پایین فیزیکی این مقدار ۷۴۰ و حد بالای آن ۱۰۲۰۰ لیتر است.») |
| M33 | h:12 | پس هلیوم سفارش را فلز تعیین می‌کند، نه نشت. | Broken object, and not true of the order: of 3600 L, 1500 fill the vessel and a fifth is lost in transfer. | پس مقدار هلیوم لازم برای سرد کردن را گرمای فلز تعیین می‌کند، نه نشت گرمایی. |
| M34 | h:40 | چنین دستگاهی با توان ۱٫۴ کیلووات در دمای اتاق | Power drawn or heat removed? The same with «توان سردساز» in g:61, h:44 and z:239, while e:3 gives 7 kW for the same machine. | چنین دستگاهی، که در دمای اتاق ۱٫۴ کیلووات گرما از آهنربا می‌گیرد، (g:61, h:44, z:239: «توان سرمایشی سردساز») |
| M35 | i:12 | با $10^{23}$ ذره این برتری چنان بزرگ است که نتیجه‌های دیگر هرگز دیده نمی‌شوند. | Exactly half heads is itself almost never seen with $10^{23}$ coins. What is never seen is a NOTICEABLE departure. | با $10^{23}$ ذره این برتری چنان بزرگ است که نتیجه‌هایی با اختلاف محسوس از «نیم شیر و نیم خط» هرگز دیده نمی‌شوند. |
| M36 | k:3 | حباب‌ها لحظه‌به‌لحظه تندتر می‌جوشند. سپس در ۲٫۱۷ کلوین جوشش ناگهان آرام می‌گیرد، با اینکه تبخیر ادامه دارد. | Bubbles do not boil. The last clause also rules out choice 2 of the guess box right below. | جوشش لحظه‌به‌لحظه شدیدتر می‌شود. سپس در ۲٫۱۷ کلوین حباب‌ها ناگهان ناپدید می‌شوند. |

## UNCLEAR

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| U37 | a:76 | دو جسم که مدتی در تماس باشند، سرانجام دیگر خالص گرمایی به هم نمی‌دهند | «دیگر خالص گرمایی» is not a Persian phrase. | اگر دو جسم مدتی در تماس باشند، سرانجام گرمای خالصی میان آن‌ها مبادله نمی‌شود |
| U38 | a:90 | برای پاسخ باید بدانیم گرما میان ذره‌ها چگونه تقسیم می‌شود. | Heat inside the body again, one page after it was forbidden. | برای پاسخ باید بدانیم انرژی میان ذره‌ها چگونه تقسیم می‌شود. |
| U39 | b:61 | احتمال هر پله $e^{-hf/k_BT}$ برابر پله پایین‌تر است | «برابر» after a symbol. Also «پله» is both the level («پایین‌ترین پله») and the step between levels («بلندتر»). Chapters 9 and 11 say «تراز». Change to «تراز» in b:59–80, the caption b:63, i:54, z:191. | انرژی نوسانگر فقط ترازهایی با اختلاف $hf$ دارد. احتمال هر تراز برابر است با احتمال تراز پایین‌تر ضرب در $e^{-hf/k_BT}$ |
| U40 | b:55 | توان نمایی $-24.9$ | Settled word: exponent = «نما». | نمای تابع نمایی $-24.9$ |
| U41 | c:45 | فولاد در سردترین بخش بیست برابر مس گرما می‌گیرد. | «بخش بیست برابر»; which part, which quantity? | در همین دما، گرمای ویژه فولاد حدود بیست برابر گرمای ویژه مس است. |
| U42 | c:59 | گرمای یک کیلوگرم از آن‌ها نسبت به ۴٫۲ کلوین | "The heat of a kilogram relative to 4.2 K": the operation is not stated. | گرمای لازم برای رساندن یک کیلوگرم از آن‌ها از ۴٫۲ کلوین به دمای هر سطر |
| U43 | d:57 | چگالی گاز هلیوم در ۲۰ درجه سلسیوس و ۱۰۱٫۳ کیلوپاسکال ۰٫۱۶۶ کیلوگرم بر متر مکعب است. | Two numbers and two units run together in print (p. 20). | در دمای ۲۰ درجه سلسیوس و فشار جو، چگالی گاز هلیوم برابر ۰٫۱۶۶ کیلوگرم بر متر مکعب است. |
| U44 | f:28 | در فلز خالص، گرما را بیشتر الکترون‌ها می‌برند. | «بیشتر الکترون‌ها» = most of the electrons. | در فلز خالص، بخش بزرگ گرما را الکترون‌ها منتقل می‌کنند. |
| U45 | f:22 | فقط به ماده و دو دمای سر میله بستگی دارد | "Two temperatures of the end". Repeated in answer z:116. | فقط به ماده و دمای دو سر میله بستگی دارد |
| U46 | g:14 | نسبت این دو **گسیلندگی** ([emissivity]{.ltr}) نام دارد | A definition with no order and no common temperature. | نسبت توان تابشی سطح واقعی به توان تابشی سطح سیاه هم‌دما، **گسیلندگی** ([emissivity]{.ltr}) نام دارد |
| U47 | g:26 | جرم سرد فقط تابش سپر را می‌بیند. | A mass does not see (fault 9 of the brief). In the next paragraph «دمای خود را پیدا می‌کند» and «تابش را به $1/(N+1)$ می‌رسانند» are of the same kind; the last lacks its whole. | فقط تابش سپر به جرم سرد می‌رسد. (g:34: «و دمای آن در مقداری میانی ثابت می‌شود. $N$ لایه یکسان، تابش را به $1/(N+1)$ مقدار بدون لایه می‌رسانند») |
| U48 | g:73 | خلأ جلو رسانش و همرفت را می‌گیرد، ولی جلو تابش را نه؛ | Key idea without its verb. | خلأ جلو رسانش و همرفت گاز را می‌گیرد، ولی جلو تابش را نمی‌گیرد؛ |
| U49 | h:18 | هلیوم بر حسب لیتر، آغاز از | The header of the first column names another column's quantity. The caption says «ستون نخست و آخر», but the first printed column is the temperature. | Header: «دمای آغازین». Caption: «هلیوم مایع لازم، بر حسب لیتر، برای رساندن جرم سرد به ۴٫۲ کلوین. ستون‌های $\eta=0$ و $\eta=1$ دو حد فیزیکی‌اند؛ …» |
| U50 | i:20 | سامانه رهاشده به سوی حالتی می‌رود که ریزحالت‌های بیشتری دارد. | «حالت» is here the macrostate; three lines later «یک حالت با انرژی $E$» is a single microstate. Name the first one. (Term from my knowledge.) | سامانه منزوی به سوی **درشت‌حالتی** ([macrostate]{.ltr}) می‌رود که ریزحالت‌های بیشتری دارد؛ درشت‌حالت را فقط کمیت‌هایی مانند انرژی و حجم مشخص می‌کنند. |
| U51 | j:19 | ولتاژ نوفه مقاومت با چگالی یکنواخت $s$، یعنی مربع ولتاژ در هر هرتز، از صافی مقاومت و خازن می‌گذرد. | «یکنواخت» is reserved for "the same in space" and Ch 6 already taught «نوفه سفید». Same at j:29. | نوفه مقاومت را سفید می‌گیریم: مربع ولتاژ در هر هرتز در همه بسامدها مقدار ثابت $s$ است. این ولتاژ از صافی مقاومت و خازن می‌گذرد. (j:29: «نوفه تا وقتی سفید است که …») |
| U52 | k:22 | پس کسر فعال با $T/T_F$ متناسب است | $T_F$ is never defined, and «انرژی فرمی» is used without introduction. | پس کسر فعال با $T/T_F$ متناسب است؛ $T_F$ همان ۸۲ هزار کلوین است و دمای فرمی نام دارد |
| U53 | k:28 | به این حالت **ابرشاره** ([superfluid]{.ltr}) می‌گویند. | «ابرشاره» is the fluid, not a state. The next paragraph speaks of «دو بخش آن» though no second part was named. | چنین مایعی **ابرشاره** ([superfluid]{.ltr}) نام دارد و مانند آمیزه‌ای از دو بخش رفتار می‌کند: بخش ابرشاره و بخش عادی. |
| U54 | m:8 | سطح آن نباید از ۵۰۰ لیتر پایین‌تر برود | A level is not in litres. | مقدار هلیوم مایع نباید از ۵۰۰ لیتر کمتر شود |
| U55 | z:49 | بهترین سیم بدون سردسازی با گاز، به سر سرد خود $\dot Q=I\sqrt{\mathcal L\,(T_h^2-T_c^2)}$ گرما می‌رساند | Garden paths: «بدون سردسازی با گاز», «به سر سرد خود»; the formula is squeezed into the sentence. | اگر سیم با گاز سرد نشود و سطح مقطع آن بهترین مقدار را داشته باشد، آهنگ گرمایی که به انتهای سرد می‌رسد $\dot Q=I\sqrt{\mathcal L\,(T_h^2-T_c^2)}$ است |
| U56 | z:65 | فرض کنید همه سردسازها ۴ درصد حد کارنو کار کنند. | «۴ درصد … کار کنند» is ungrammatical, and «کار» is ambiguous. | فرض کنید ضریب عملکرد $Q/W$ هر سردساز ۴ درصد مقدار کارنو باشد. |
| U57 | z:146 | حالت‌های نزدیک انرژی بیشتر الکترون‌ها پر است | Chain without ezafe: "near more energy"? | برای بیشتر الکترون‌ها، همه حالت‌هایی که انرژی آن‌ها فقط کمی بالاتر است پرند |
| U58 | s:53 | کوچک‌ترین $\mathcal Q$ را بیابید که با آن شرط گروه هنوز برقرار است. | A graded task (2 points) hidden in «وارسی»; the numbered list ends at 6. | Move to the list as task 7: «۷. کوچک‌ترین $\mathcal Q$ سیم‌پیچ بزرگ سرد را، هنگامی که نمونه درون آن است، بیابید که شرط گروه با آن هنوز برقرار باشد.» |

## WISH

| No. | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| H59 | i:54 | در دمای بسیار بالا، هر دو حالت هم‌جمعیت‌اند و دیگر جایی برای گرما نیست. | Pictures instead of the relation; likewise i:26 «محیط برای آن بهای آماری می‌پردازد» and i:70 «آن را به شکل نوفه می‌شنود». | در دمای بسیار بالا، هر دو حالت هم‌جمعیت‌اند و انرژی میانگین با دما تقریباً تغییر نمی‌کند. (i:26: «ولی محیط در آن ریزحالت‌های کمتری دارد»؛ i:70: «آن را به صورت نوفه دریافت می‌کند») |

## Words with two meanings: decisions for the coordinator

1. **«جرم سرد»** is a quantity and an object («حجم جرم سرد», a:42; «جرم سرد … آلومینیوم است»). It is used in 10 files of this
   chapter and in Ch 22 and 23, so I would keep it and add a glossary row that says it is an object.
2. **«مرحله»** is a stage of the cryocooler, a step of a derivation (e:29 «از مرحله ۲») and a step of magnetic cooling. Ch 6 uses
   «طبقه» for amplifier stages. Proposal: «طبقه ۵۰ کلوین», «سردساز دو طبقه»; «مرحله» for steps only. e:78 then reads «سپری
   ۵۰ کلوینی». From my knowledge both words are used in Persian for cryocoolers.
3. **«بهره»** is "use" in lessons d and h («بهره کامل از گاز») and "gain" in j:19. Write «استفاده کامل از گاز سرد» (d:38, d:71, h:26, h:32,
   z:3) and keep «بهره» for gain.
4. **«گرما» in watts** (tables f:52 and s:28, a:66, z:49): one sentence at a:66, «گرمای نشتی در یکای زمان را آهنگ نشت می‌نامیم»; headers
   «آهنگ گرما، فولاد ($\mathrm{W}$)».
5. **«نمونه»**: the resistor «با نمونه‌ای گران‌تر» (j:3) → «با مقاومتی گران‌تر»; «ساده‌ترین نمونه» (i:46) → «ساده‌ترین مورد»; «پاسخ نمونه»
   (s:55) → «پاسخ پیشنهادی». Then only the specimen is left.
6. **«گران، ارزان، بها، هزینه»** for work or litres (d:3, e:67, e:71, h:58, k:30). Keep them in the opening of lesson e; in the key idea e:71 write
   «سردساز برای هر ژول گرما دست‌کم $(T_0-T)/T$ ژول کار می‌خواهد، چون باید آنتروپی را به اتاق ببرد».
7. h:3: the supplier asks three questions (litres, day, rate). Only the first is answered. Delete the other two or answer them.

## Glossary

| Row | Now | Problem | Write |
|---|---|---|---|
| entropy | کمیت حالتی که تغییر آن … | read as "the quantity of a state whose…" | کمیتی که فقط به حالت جسم بستگی دارد؛ تغییر آن در فرایند برگشت‌پذیر برابر است با گرمای مبادله‌شده تقسیم بر دما. |
| cryostat | محفظه خلأ-عایق نگه‌دارنده آهنربا در دمای برودتی. | unreadable chain | مجموعه دیواره بیرونی، خلأ، سپر گرمایی و ظرف هلیوم که آهنربا را در دمای پایین نگه می‌دارد. |
| cryocooler | سردساز مکانیکی برای … | defined by itself | دستگاهی که با مصرف کار، گرما را از دمای بسیار پایین می‌گیرد و در دمای اتاق دفع می‌کند. |
| heat leak | شار گرمای ناخواسته به محیط سرد (در برودت). | flux is per area; «محیط» is the surroundings | گرمای ناخواسته‌ای که در یکای زمان از بیرون به جسم سرد می‌رسد. |
| residual resistivity ratio | نسبت مقاومت دمای اتاق به دمای پایین | the text defines 273 K over 4 K, and table 10.5 agrees with 273 K only (293 K gives 109 for RRR 100) | نسبت مقاومت ویژه در ۲۷۳ کلوین به مقاومت ویژه در حدود ۴ کلوین؛ سنجه خلوص رسانا. |
| Boltzmann factor | عامل $e^{-E/k_BT}$ که … می‌دهد | which over which? | نسبت احتمال حالتی با انرژی بیشتر به احتمال حالتی که انرژی آن به اندازه $E$ کمتر است: $e^{-E/k_BT}$. |
| microstate | یک چیدمان کامل ذره‌ها و انرژی آن‌ها | does not fit the coins of lesson i | مشخصات کامل حالت تک‌تک ذره‌های یک سامانه. |
| superfluid | fits | the text calls it a state | see the row on k |

Rows missing for terms that the chapter prints in bold with English: cold mass, Debye temperature, Carnot limit, convection, noise
temperature. Used but not introduced in bold: «گرمای ویژه» (a:46, specific heat), «ضریب عملکرد» (e:35, coefficient of performance; Ch 25
introduces it too). «نوفه گرمایی» has first_chapter 6 and is introduced a second time in j:29: recall it instead («این همان نوفه گرمایی @sec-ch06 است»).
i:36 «مربع انحراف معیار» = «واریانس», taught in Ch 6.

Terms judged usual, from my knowledge only: آنتالپی، آنتروپی، گرمای نهان تبخیر، گسیلندگی، قضیه هم‌بخشی، تابع پارش، ابرشاره، ریزحالت، بازیاب، حد کارنو، دمای دبای، همرفت.
«سردساز» is a settled word. No change needed.

## Print faults

- p. 25: the heading «چرا مواد این همه متفاوت‌اند» is followed at once by the figure; put the first paragraph (f:28) before it.
- Figures 10.6, 10.8, 10.9: grid lines run through labels («گاز هم‌دمای اتاق», «۴٫۲ کلوین», «RRR برابر 300», «کامپوزیت»); in 10.6 the curve touches
  «فقط تبخیر». Give the labels a white background.
- The same label mixes digits: «گاز ۷۷ کلوین: 19.8», «4.9 در ۵۰ کلوین», «RRR برابر 300». Choose one kind per figure.
- Figure 10.7, right: «گاز هم‌دمای فلز» → «گاز تقریباً هم‌دمای بالای فلز»; the metal there has many temperatures.
- Table 10.11 (p. 44): headers break into three narrow lines although the first column has room. Widen the last two columns.
- z:205, heading «لایه‌های شناور» («floating»): never explained → «لایه‌های بدون اتصال به سردساز».
- No overlapping cells, lost characters or signs on the wrong side found on pp. 8 to 55.

## New recurring faults for all writers

1. **The operation of cooling is reversed.** «گرما برای سرد شدن» → «گرمایی که باید از جسم گرفت». Say who gives and who takes.
2. **An energy is not evaporated.** «تبخیر این انرژی» → «این انرژی … لیتر را تبخیر می‌کند».
3. **A word corrected in a lesson returns later** («گرما در خود ندارد», then «گرمای فلز»). Define the short form at once, or avoid it.
4. **«بیشتر از آن است که»** is read as a comparison → «دلیل اصلی این است که».
5. **«حدود» for limits** beside «حدود» for about → «حد پایین» and «حد بالا».
6. **Ratio of two minimum values is not a minimum ratio.** «دست‌کم ۲۵ برابر» → «کمترین مقدار اولی ۲۵ برابر کمترین مقدار دومی».
7. **Two definitions side by side, 73 and 74 «برابر»**: say in one sentence what the difference is.
8. **«توان» of a cooler**: electrical power or cooling power («توان سرمایشی»).
9. **«سهم» or «کسر» of a smaller quantity.** A smaller step in kelvin is not a smaller fraction.
10. **An acceptance test names the state of the object** (loaded or empty, warm or cold); a studio table gives every input that a task uses.

## Nicknames for `outline/picture-words.yml`

| Nickname | Term |
|---|---|
| گاز را وادار به کار | گرم شدن گاز سرد با گرمای فلز |
| بهای آماری | کاهش تعداد ریزحالت‌های محیط |
| جایی برای گرما نیست | انرژی میانگین با دما تقریباً تغییر نمی‌کند |
| لایه‌های شناور | لایه‌های بدون اتصال به سردساز |
| سرمای (واقعاً )?پایین | دمای پایین |
| تابش … را می‌بیند | تابش به … می‌رسد |
| نوفه … می‌شنود | نوفه را دریافت می‌کند |

«یخ زده» (b:76) is introduced with quotation marks and explained at once; it may stay, only as a quoted word.

## Not checked

- No textbook, dictionary or web page was opened: verdicts on usual Persian terms, and the names «درشت‌حالت» and «ضریب تطبیق», are my knowledge.
- Sources of the citations, and the physics beyond what a sentence claims. I recomputed only the ratio 24.7, the ratio 72, the flows in the supports,
  the RRR values against table 10.5, and the limits 410 and 447 of the studio. Rows on f:61 and on the studio limit should be seen by the expert.
- Whether «یک سازنده» in g:67 and h:40 is one company («همان سازنده», h:56).
- The web version. References to other chapters print as `?@sec-…`, as expected in a draft.
