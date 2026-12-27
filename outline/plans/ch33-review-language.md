# Chapter 33: language review (Persian editor, 2026-12-24)

**58 rows: 10 WRONG, 21 MISLEADING, 20 UNCLEAR, 7 WISH.** `o` = `33-rf-transmit-coil-ptx.qmd`, `a` … `z` = `_33-a-…` … `_33-z-…`, then the line. In each group the most important row comes first.
«…» in a corrected text means: the rest of the sentence stays.

## Decisions on the words asked about

| Word | Decision |
|---|---|
| title | «ساخت» promises building instructions, and the red box of the same page says «نه دستور ساخت»; the transmission-line coil is only a supplementary lesson. Proposed, one line: **«سیم‌پیچ فرستنده: بردکیج و ارسال موازی»**. Second choice: «سیم‌پیچ فرستنده: بردکیج، توان و تداخل موج در بدن» (perhaps two lines) |
| بردکیج | Keep «سیم‌پیچ بردکیج»; ch 32, 35, 37, 55, 76 use it. «قفس پرنده» stays once, as the explanation of the name (a:52). Add there: «در این فصل کوتاه می‌گوییم: بردکیج» |
| میله، حلقه انتهایی | Good. «نوار» is right for the transmission-line coil, so «میله» must not name its strips (row 45) |
| مد | Good. «مد» was taught in ch 5: no second bold in b:19. Once, in g:27: «مد مشترک» is the name of a current on the cable and not one of the modes of the ladder |
| نردبان | Good as a marked comparison; the term is «شبکه نردبانی». In key idea b:62: «شبکه نردبانی بسته …» |
| راندن | Keep, but define it (row 32). «راه‌اندازی» (d:9) is start-up and must go |
| ارسال موازی | Keep, with one sentence that it is not «تصویربرداری موازی» of ch 18 (row 14) |
| خط انتقالی | The thing is «خط انتقال» (ch 35, 52, 57, 72). «خط انتقالی» is an adjective or "a transmission line". Term: **«سیم‌پیچ خط انتقال»** (row 33) |
| بالشتک | Keep, but always «بالشتک دی‌الکتریک» at first use in a lesson, because an insulating pad between skin and bore wall (g:45) is another thing with an opposite purpose |
| متعادل‌ساز، تله کابل، مدار تله | Three words are mixed. See row 15 |
| بازده | Never defined, used for two quantities, and a percentage in ch 35. See row 13 |
| تطبیق | Good: impedance only, in the whole chapter |
| پراکندگی | Replace by «ضریب تغییرات». See row 16. Scattering itself does not occur in words |
| توان | Good: only watts. Say each time «توان قله», «توان میانگین», «توان درگاه» or «توان رسیده به سیم‌پیچ» |
| شیم‌بندی B1 | Good. Add at j:3 that no iron and no shim coil is used (the glossary definition of «شیم‌بندی» says so) |

## WRONG

**1** g:27. «دو سوی خازن نسبت به پوشش ولتاژ یکسان نداشته باشند». The two sides of a charged capacitor never have the same voltage, so the condition is always true. What drives the outer current is the voltage of the side that is joined to the braid. → «غلاف به یک سوی خازن وصل است. اگر همان سو نسبت به پوشش ولتاژ داشته باشد، بخشی از جریان از سطح بیرونی غلاف می‌گذرد.»

**2** f:52. «سیم‌پیچ تنه جریان را میان ۳۲ خازن پخش می‌کند». Six lines above: the ring current passes through every capacitor. The voltage is divided, not the current. → «در سیم‌پیچ تنه، ولتاژ میان خازن‌های پیاپی حلقه‌های انتهایی تقسیم می‌شود؛ به همین دلیل هر خازن با ۶٫۱ کیلووات فقط ۸۶۰ ولت دارد.»

**3** h:3, d:23, h:35. «هادی و زهره … نمونه‌ای از سیم‌پیچ را درون پوشش آن گذاشته‌اند»، «با کابل‌های درست سیگنال می‌گیرد». The 3 T machine is on paper (a:48, `story.md`), and z:157 says that no coil was built. Read otherwise, Hadi exchanges cables on the scanner of a hospital. → h:3: «فرض کنید نمونه‌ای از سیم‌پیچ ساخته شده و درون پوشش آن است. هادی و زهره، مهندس مکانیک گروه، فهرست آزمون‌ها را از ساده به دشوار می‌نویسند.» d:23: «آزمون آن، در دستگاهی که هنوز برای انسان به کار نمی‌رود، با فانتوم گرد و کوچکی از روغن در مرکز است: با اتصال درست سیگنال هست و با اتصال جابه‌جاشده تقریباً هیچ.» Also h:35, h:75, g:35: «هادی … می‌کند» → «باید …» or «در این طرح، …». h:75: «فرض کنید سیم‌پیچ همه آزمون‌ها را با فانتوم روغن گذرانده است. حالا بدن را درون مدل می‌گذاریم.»

**4** h:35. «آن‌هایی را که تا $\pm2$ درصد یکسان‌اند جدا می‌کند و باقی را با خازن متغیر … اصلاح می‌کند» says that the remaining capacitors are corrected. Meant is the remaining frequency difference. → «فقط خازن‌هایی را به کار می‌برد که اختلاف آن‌ها از $\pm2$ درصد کمتر است. اختلاف باقی‌مانده دو بسامد را با خازن‌های متغیر در دو محل، با ۴۵ درجه فاصله روی حلقه، از میان می‌برد.»

**5** k:7. «بار روی نوارها، که خود چند پیکوفاراد است». A charge is not measured in picofarads. → «ظرفیت خازنی میان نوارها و پوشش، که خود چند پیکوفاراد است، حالا سهم بزرگی در تنظیم دارد …»

**6** z:59. «قانون آمپر جریان صفر را در بر می‌گیرد». A path encloses a current, a law does not. → «مسیر بسته‌ای که درون پوسته باشد هیچ جریانی را در بر نمی‌گیرد؛ پس، به علت تقارن، میدان آنجا صفر است.»

**7** l:22. The heading «دو خطای متفاوت» stands over a table of three faults, «سه خطا». → «سه خطا در خارج کردن از تشدید»; caption: «سه خطا، هنگام رخ دادن و پیامد هر کدام.»

**8** b:36. «درس بعد آن‌ها را از ابعاد به دست می‌آورد». The next lesson finds 308 and 44 nH and shows that they are wrong; 107 and 28.6 nH never appear there. → «این دو عدد را محاسبه کامل، با همه رساناها و پوشش، داده است. درس بعد نشان می‌دهد چرا فرمول ساده یک نوار آن‌ها را نمی‌دهد.» (The writer must confirm the origin of the two numbers.)

**9** m:34. «نایکنواختی این دستگاه از شکل سیم‌پیچ است». The nonuniformity of the machine is first of all that of $B_0$. → «نایکنواختی $B_1$ در این دستگاه از شکل سیم‌پیچ است، نه از تداخل موج.»

**10** z:81. «$1-(0.15/0.30)^2=75$ درصد» and «$\bigl(\ldots\bigr)^2=36$ درصد»: the equalities are false without the word outside. → «$1-(0.15/0.30)^2=0.75$، یعنی ۷۵ درصد»؛ «$…=0.36$، یعنی ۳۶ درصد».

## MISLEADING

**11** «وزن» in the whole of j, k, z. In a chapter with patients and a «فانتوم ۷۵ کیلوگرمی», «وزن» is read as body weight: «هر وزن تازه به ارزیابی جداگانه گرما نیاز دارد» (key idea j:64), «همکاری وزنی پیدا کرده» (j:71), «هیچ توان، ولتاژ یا وزنی … حد گرمای بدن نیست» (z:161, straight after the 75 kg), «در ۷ تسلا وزن ثابت کافی نیست» (key idea k:39). → Define at j:3: «دامنه و فاز هر کانال با هم یک عدد مختلط است: **ضریب کانال**.» Then «ضریب‌های کانال» or «مجموعه ضریب‌ها» everywhere. j:64: «هر مجموعه تازه از ضریب‌های کانال به ارزیابی جداگانه گرما نیاز دارد.»

**12** j:48, pregnancy. «در شبیه‌سازی بارداری در ۳ تسلا، بهینه‌سازی برای یکنواختی به تنهایی، گرمای جذب‌شده جنین را تا ۱۰۶ درصد بیشتر کرد». It has no base («بیشتر» than what?), «شبیه‌سازی بارداری» is the simulation of a pregnancy, and a pregnant reader can take it as a statement about MRI in pregnancy. → «در پژوهشی با مدل‌های رایانه‌ای بدن باردار در ۳ تسلا، وقتی ضریب‌ها فقط برای یکنواختی انتخاب شدند، توان جذب‌شده در جنین تا ۱۰۶ درصد بیش از [حالت مبنا: طبق مقاله] شد [@yetisir2021fetal]. این نتیجه درباره روش انتخاب ضریب‌هاست، نه درباره انجام دادن یا ندادن تصویربرداری در بارداری؛ آن تصمیم با پزشک و طبق دستور دستگاه است.» The writer fills in the base from the paper.

**13** «بازده». First used in e:22 without a definition; a table (f:14) uses it as a name; l:7 «بازده هر آمپر» is a second quantity; in ch 35 it is a percentage. → e:22, at first use: «نسبت $B_1^+$ به ریشه توان را **بازده فرستادن** ([transmit efficiency]{.ltr}) می‌نامیم. این بازده درصد نیست؛ یکای آن میکروتسلا بر ریشه وات است.» l:7: «با میدان هر آمپر، $\beta=0.64\ \mu\mathrm{T/A}$، …». The symbol $\eta$ also stands first in a key idea (f:64): put it into f:3.

**14** j:3. «هر کانال فرستنده موج خود را دارد». In a chapter on interference «موج» is the wave in the body; meant is the waveform. → «**ارسال موازی** … یعنی چند کانال فرستنده هم‌زمان کار می‌کنند و شکل پالس هر کانال جداگانه انتخاب می‌شود. این روش با تصویربرداری موازی، که کار گیرنده‌هاست (@sec-ch18)، فرق دارد.»

**15** g:29 to g:35, l:13, l:20. Ch 34 taught «تله کابل» as any resonant circuit on the braid that blocks the outer current. Here the same function is called «متعادل‌ساز», with «تله کابل» as one of three forms, then «تله شناور»; in lesson l «تله» alone is the circuit in the ring, so «یک تله کافی نیست» has two readings. → g:29: «هر قطعه‌ای که در محل اتصال کابل به سیم‌پیچ این جریان را کم کند **متعادل‌ساز** … نام دارد. **تله کابل**، که در @sec-ch34-h-protect دیدیم، یکی از آن‌هاست و می‌تواند در طول کابل هم تکرار شود. سه ساختار رایج است:» Items: «تله با کابل پیچیده»، «لوله ربع موج»، «تله کابل شناور». Lesson l, with its figure caption, table text, z:70 and z:134: «مدار تله», never «تله» or «تله موازی».

**16** «پراکندگی» in i, j, k, z, `ch33-seven`. It is defined only in a caption (i:56); in this book «میدان پراکنده» is the stray field, «پراکنده» is also "scattered" (h:25), and scattering is a word of this subject. → «ضریب تغییرات», defined in the text before table i: «نایکنواختی را با **ضریب تغییرات** ([coefficient of variation]{.ltr}) می‌سنجیم: انحراف معیار $B_1^+$ در سطح مقطع، تقسیم بر میانگین آن.» Each percentage then has its whole.

**17** «ناحیه تاریک ضعیف‌تر می‌شود» (key idea j:64, summary z:5). A weaker dark region: less dark or darker? → «$B_1^+$ در ناحیه‌های تاریک شکم بیشتر می‌شود، ولی هنوز از میانگین کمتر است.» z:5: «شیم‌بندی با دو کانال کمترین $B_1^+$ را بالا می‌برد؛ ضریب‌هایی که در طول پالس تغییر کنند آن را بیشتر بالا می‌برند.» (The present «وزن‌های متغیر در زمان بیشتر» reads "in more time".)

**18** c:28, c:30, z:10. «بار» is the electric charge here, «با بار / بی‌بار» is the loaded and unloaded coil (ch 32, g:50, h:8, h:39), and «یک بار با عدد» is "once". «در نوع پایین‌گذر با همین مس، بدون بار، فقط ۳٫۷ پیکوفاراد» therefore says: with the coil empty. → c:28: «**ظرفیت خازنی رساناها.** نوار پهن و پوشش پشت آن خود یک خازن‌اند. اگر این ظرفیت را کنار بگذاریم، خازن لازم ۴۹ پیکوفاراد می‌شود و با آن ۴۲.» c:30: «… اگر این ظرفیت را کنار بگذاریم، فقط ۳٫۷ پیکوفاراد …؛ با در نظر گرفتن آن، …». c:49 the same. z:10: «تقریبی؛ بدون بدن». Lesson l: «بار الکتریکی ذخیره‌شده».

**19** h:43, power test. «کسی به رساناها دست نمی‌زند: ولتاژ آن‌ها صدها ولت است» describes a habit and does not forbid; table f has 1700 V; the paragraph reads as a complete procedure. → «افزایش توان کار افراد آموزش‌دیده است و شرح زیر دستور کار کامل نیست. توان را در پله‌های کوچک، با پالس کوتاه و فقط با فانتوم بالا می‌برند. … هنگام روشن بودن فرستنده هیچ‌کس نباید به رساناها دست بزند یا به آن‌ها نزدیک شود: ولتاژ آن‌ها از صدها ولت تا بیش از هزار ولت است و میدان نزدیک آن‌ها هم می‌تواند بسوزاند. پیش از هر دست زدن، تقویت‌کننده باید خاموش و جدا شده باشد. گذراندن این آزمون نشان نمی‌دهد که سیم‌پیچ برای انسان مناسب است.»

**20** h:65, key idea. «آزمون نهایی، نقشه زاویه از نسبت دو تصویر است». Read alone: after this map the coil is accepted. The map says nothing about heat. → «یکنواختی $B_1^+$ را سرانجام با نقشه زاویه چرخش می‌سنجند، که از نسبت دو تصویر به دست می‌آید و به گیرنده بستگی ندارد. این نقشه درباره گرما چیزی نمی‌گوید.»

**21** g:38 to g:45, burn box. «سه راه آن» says there are three; implants, patches and wet cloth are not among them. «در چند سانتی‌متری آن‌ها قوی است» is read backwards as safe beyond. The last sentence says that a list makes a coil unsuitable. → «سه راه مهم آن، که فهرست کامل نیست:»؛ «هرچه بدن به خازن‌ها و میله‌ها نزدیک‌تر باشد، میدان الکتریکی قوی‌تر است؛ فاصله معینی را نمی‌توان بی‌خطر دانست»؛ «رعایت همه این نکته‌ها هم سیم‌پیچ دست‌ساز را برای انسان مناسب نمی‌کند.» Title: «سه راه سوختگی با میدان رادیوفرکانس».

**22** z:65, answer 3. «دست‌ها را باید از هم جدا کرد» is a sufficient-looking instruction, and it is less than the box asks for. → «… مسیری بسته می‌سازند. دست‌ها نباید به هم یا به تنه برسند، و طبق راهنما لایه عایق تأییدشده سازنده میان آن‌ها لازم است. این کار بر عهده کارکنان آموزش‌دیده است.»

**23** j:44, pads. «بالشتک بدون لایه عایق گرم شدن را تا ۴۹ درصد بیشتر کرد» is read backwards: with a layer there is no risk. → add: «این عدد برای همان آزمون است و نشان نمی‌دهد که بالشتک عایق‌دار بی‌خطر است. بالشتک دست‌ساز نباید کنار بدن انسان گذاشته شود.» j:30 «راه بی‌هزینه‌تری» promises a way without price, then comes the risk → «راهی هم هست که کانال اضافه نمی‌خواهد:».

**24** n:25, z:5, i:73. «برای درست کردن همین نقطه، ولتاژ باید ۱٫۳۵ برابر و توان ۱٫۸ برابر شود» is, for a head, an instruction to raise the power. → «از نظر زاویه چرخش، ولتاژ باید ۱٫۳۵ برابر شود و توان ۱٫۸ برابر. آیا این توان پذیرفتنی است؟ این را فقط ارزیابی گرما (@sec-ch37) معلوم می‌کند. زاویه در همه نقطه‌های دیگر هم ۱٫۳۵ برابر می‌شود.»

**25** o:4 to o:8. «پس سیم‌پیچ خالی بی‌نقص است» does not follow: the oil phantom was in the coil, and one map does not show a coil without faults (lesson h shows that a load hides them). «سیم‌پیچی که خالی بی‌نقص است» is also a garden path. → «پس گمان خرابی سیم‌پیچ پذیرفتنی نیست و چیزی در خود بدن میدان را نایکنواخت می‌کند.» Question: «و چرا سیم‌پیچی که در فانتوم روغن میدان یکنواخت دارد، در شکم دو ناحیه تاریک می‌سازد؟» The same «بی‌نقص» in i:72, j:58.

**26** «بیماری» for "a patient" is read "an illness": «با بیماری هم‌ارز فانتوم» (caption f:26), «بیماری نصف $B_1^+$ … می‌دهد» (f:70), «بیماری دو دستش را …» (g:57), title «بیماری بزرگ‌تر» (n:4), «برای بیماری بازده …» (n:5). → «یک بیمار …»; title: «بیمار با بدن بزرگ‌تر»; f:70: «برای یک بیمار، $B_1^+$ بر ریشه وات نصف مقدار این درس است.»

**27** f:42. «هیچ عددی در این جدول به معنای مجوز نیست»: the numbers in question (140 and 176 W) stand in the text, not in a table. → «هیچ یک از توان‌های این درس، قله یا میانگین، نشان نمی‌دهد که اسکن برای بیمار پذیرفتنی است.» f:54: 1700 V can be taken as the rating to buy → «این ولتاژ کار است، نه ولتاژ نامی خازن؛ ولتاژ نامی باید با حاشیه از آن بیشتر باشد.»

**28** m:28. «این ولتاژ به دست‌زننده آسیب می‌رساند» has an odd word and no prohibition; «این سیم‌پیچ» points at the published coil, in which a knee was scanned (m:9). → «این ولتاژ می‌تواند به کسی که به سیم‌پیچ دست بزند آسیب جدی برساند؛ هنگام فرستادن نباید به آن دست زد. سیم‌پیچ گروه فقط برای فانتوم و میوه است.»

**29** e:40, key idea. «تابش سیم‌پیچ بزرگ را متوقف می‌کند»، «پوشش را برای رادیو رسانا و برای گرادیان باز نگه می‌دارند». The condition (below 231 MHz) is lost, «رادیو» is a radio set, and «باز برای گرادیان» is not a property. → «پوشش [RF]{.ltr} میدان هر آمپر را کم می‌کند، ولی سیم‌پیچ را از سیم‌پیچ گرادیان جدا می‌کند و، در بسامدهای کمتر از ۲۳۱ مگاهرتز، تابش سیم‌پیچ تنه را بسیار کم می‌کند. جریان رادیوفرکانس از خازن‌های روی شکاف‌ها می‌گذرد، ولی جریان گردابی گرادیان تقریباً نمی‌گذرد.» e:30 «شفاف» → «ولی نباید در برابر میدان گرادیان، …، جریان گردابی بزرگی داشته باشد».

**30** c:49, key idea. «نتیجه را تقریباً دو برابر تغییر می‌دهند» has no direction and no quantity (23 → 42 pF). → «… خازن لازم را از ۲۳ به ۴۲ پیکوفاراد، یعنی تقریباً به دو برابر، می‌رسانند.» c:45: «محاسبه تا حدود ۲۰ درصد خازن … درست است» → «خطای محاسبه حدود ۲۰ درصد در خازن، یعنی ۱۰ درصد در بسامد است. این فقط از یک سیم‌پیچ تنه به دست آمده است.»

**31** n:7, z:73. «پالس را … ۲۵ درصد بلندتر کنیم»: beside «قله», «بلند» is height. → «مدت پالس را، با همان شکل، ۲۵ درصد بیشتر کنیم»؛ «انرژی پالسی که مدت آن بیشتر است».

## UNCLEAR

**32** c:59, d:5, d:7, d:9. «راندن» and «درگاه» are used before they are explained (the port in g:3, four lessons later), and «چگونه آن را برانیم؟» is "drive away". → d:5: «**درگاه** جایی است که کابل به سیم‌پیچ وصل می‌شود. راندن سیم‌پیچ یعنی رساندن جریان رادیوفرکانس به آن از درگاه. اگر دو الگو را از دو درگاه با ۹۰ درجه اختلاف فاز برانیم (**راندن ربعی**)، …» c:59: «حالا جریان را از کجا و چگونه به آن برسانیم؟» Table d: «راندن», «ربعی، هر درگاه با توان $P$», «ربعی، دامنه هر درگاه نصف».

**33** k:1, k:11, k:42, `ch33-seven`, glossary. «خط انتقالی» as a noun, then «خط انتقالی کوتاهی با دو انتهای بسته»: adjective or indefinite, and «بسته» for shorted. → «**سیم‌پیچ خط انتقال** … هر نوار با پوشش، یک خط انتقال کوتاه است که دو انتهای آن به پوشش اتصال کوتاه شده‌اند.» Heading k:1: «درس تکمیلی: ۷ تسلا، سیم‌پیچ خط انتقال و نقطه‌های [kT]{.ltr}». Figure: «یک عنصر سیم‌پیچ خط انتقال».

**34** Headings that do not name their subject: e:15 «پس چرا پوشش بد نیست؟» → «اثر پوشش بر توان لازم»; f:1 «چند وات و چند ولت؟» → «توان فرستنده و ولتاژ خازن‌ها»; g:25 «جریانی که نباید باشد» → «جریان روی سطح بیرونی غلاف»; i:1 «چرا شکم تاریک می‌شود؟» → «تداخل موج‌ها در بدن و ناحیه‌های تاریک»; i:60 «نامی که گمراه می‌کند» → «چرا «تشدید دی‌الکتریک» نام درستی نیست»; j:50 «آنچه امروز هست» → «دستگاه‌های چندکاناله تا پایان ۲۰۲۶»; k:5 «بردکیج به پایان می‌رسد» → «محدودیت بردکیج در ۷ تسلا»; m:30 «سیم‌پیچ زینی چه؟» → «مقایسه با سیم‌پیچ زینی».

**35** j:20. «سطر هر نقطه $r$ و ستون هر کانال $c$، ماتریس $\mathbf A$ از نقشه‌های اندازه‌گیری‌شده … است» has no readable structure. → «ماتریس $\mathbf A$ از نقشه‌های اندازه‌گیری‌شده $B_1^+$ ساخته می‌شود: هر سطر آن یک نقطه بدن و هر ستون آن یک کانال است. بردار $\mathbf x$ ضریب‌های مختلط کانال‌هاست.» Heading j:18 «کمترین مربعات اندازه» → «کمترین مربعات برای اندازه $B_1^+$». j:26 «وزن‌های بزرگ را گران می‌کند» → «جمله $\lambda\lVert\mathbf x\rVert^2$ ضریب‌های بزرگ را محدود می‌کند».

**36** i:36. «اتلاف موج راه بلندتر را ضعیف می‌کند» is read «اتلافِ موج، راه بلندتر را …». → «موجی که راه بلندتری آمده، به علت اتلاف ضعیف‌تر است؛ پس دو موج یکدیگر را کامل حذف نمی‌کنند.» i:10 «تضعیف به تنهایی این الگو را نمی‌سازد؛ تداخل می‌سازد» → «تضعیف به تنهایی این الگو را پدید نمی‌آورد. علت آن تداخل موج‌هاست.»

**37** j:7. «$-0.22$، یعنی ناهم‌فاز». Elsewhere «ناهم‌فاز» is any phase difference; here it is 180 degrees. → «یعنی در فاز مخالف». i:62 «ضعف کناره از جمع ناهم‌فاز است» → «کم بودن $B_1^+$ در کناره از آن است که موج‌ها آنجا ناهم‌فاز می‌رسند».

**38** f:16, f:60. «آن را از حالت خالی به دست آوردیم، ۱۵۴، …» stands beside the efficiency 0.154, and four lines later $Q=145$: three numbers that look alike. → «در مدل یک عدد آزاد هست: ضریب کیفیت $Q_x$، که همه اتلاف‌های محاسبه‌نشده را نشان می‌دهد. با تطبیق دادن مدل با حالت خالی، $Q_x=154$ به دست آمد (شباهت آن با بازده ۰٫۱۵۴ تصادفی است).» f:60: «**ضریب کیفیت بی‌بار** سیم‌پیچ، با همه اتلاف‌ها، در مدل ۱۴۵ است و **ضریب کیفیت با بار** …» (terms of ch 32, no bold).

**39** h:19, l:20, h:7, g:3, g:31. Circuits and patterns that see: «دومی چیزی نمی‌بیند»، «خازن نادرست را نمی‌دید»، «کاوشگر در مرکز هم آن را می‌بیند»، «کابل … چه مقاومتی می‌بیند»، «این سلف را نمی‌بیند». → h:19 «بسامد دومی تغییر نمی‌کند»؛ h:7 «مد کار مدی است که کاوشگر در مرکز هم برای آن سیگنال دارد»؛ g:3 «مقاومت سیم‌پیچ در این دو سر چقدر است»؛ g:31 «این سلف بر جریان درون کابل اثری ندارد».

**40** l:20. «مد کار می‌تواند خود را حول آن بازسازی کند». → «آن الگو از مد کار که در محل مدار تله جریان ندارد، همچنان در تشدید می‌ماند.» z:70 (2) then says «الگوی دیگری», not «مد دیگری». l:7 «سیگنال و نوفه بدن را در خود جمع می‌کند» → «جریان القایی آن میدان سیگنال را تغییر می‌دهد و نوفه‌اش به گیرنده‌ها می‌رسد».

**41** h:19 to h:33, b:44. «فاصله» of two frequencies is «اختلاف» (settled after ch 8); «فاصله میانه» reads "middle distance", and the header «95 درصد سیم‌پیچ‌ها کمتر از» has no end. → «اختلاف دو بسامد»; headers «میانه اختلاف ($\mathrm{kHz}$)» and «صدک ۹۵ اختلاف ($\mathrm{kHz}$)»; h:16 «مد کار تقریباً چقدر جابه‌جا می‌شود» → «بسامد مد کار تقریباً چند درصد تغییر می‌کند».

**42** «حفره» (k:21, k:23, k:39, caption and label of `ch33-seven`) is a nickname in a heading, a caption and a key idea. → «نقطه‌ای با $B_1^+$ نزدیک صفر». Heading: «میدان نزدیک صفر در یکنواخت‌ترین پاسخ». Key idea: «در ۷ تسلا، در مدل سر، ضریب‌های ثابت زاویه را در همه سر یکسان نمی‌کنند، و پاسخی با کمترین ضریب تغییرات می‌تواند نقطه‌ای با $B_1^+$ نزدیک صفر داشته باشد. …» The present «کافی نیست» has no purpose and contradicts the cleared 7 T system of j:52. k:23 «پزشک می‌بیند» → «ولی این نقطه در تصویر تاریک است».

**43** d:35. «تقویت‌کننده دیگری تغییری نمی‌کند» reads "another amplifier", and the figure has one amplifier with a divider. → «یکی از دو درگاه قطع می‌شود و توان رسیده به درگاه دیگر تغییر نمی‌کند.»

**44** d:25. «میدان درون آن دیگر دایره‌ای نیست»: field lines or polarisation? → «درون بدن بیضی، $B_1^-$ و $B_1^+$ هر دو وجود دارند، حتی اگر سیم‌پیچ خالی فقط یکی را بسازد.» d:17 «در بدن گرد» → «در جسم گرد».

**45** k:9 «هر میله، مدار خود» has no verb and the wrong noun. → «هر نوار یک مدار جداگانه است». k:17 «مقدار کار آن سیم‌پیچ» → «بسامد کار آن سیم‌پیچ». k:13 uses $Z$ (112) and $c$ without a word: «که $Z=112\ \Omega$ امپدانس مشخصه خط و $c$ سرعت نور است».

**46** One letter with several meanings: $\lambda$ wavelength (i) and regularisation (j:24); $n$ rung (a, d), ratio of repetition times (h:55), turns (m:13, z:83); $r$ distance (a, i), signal ratio (h:58, n:23), point of the body (j:20); $b$ shield radius (e), target (j), field (l); $k$ wavenumber (i) and k-space (k:27). At least: turns $N_t$, regularisation $\mu$ or $\lambda_{\text{reg}}$, ratio of signals $\rho$; for the others one warning at first use.

**47** «گروه» is the team of the book. f:7 «گروهی از یک سازنده … را اندازه گرفته است» → «پژوهشگران یک شرکت سازنده … را اندازه گرفته‌اند»; k:11 «گروه سازنده‌ای که …» → «همان پژوهشگران …».

**48** h:61. «و به نسبت ولتاژ به ۳۰ درجه می‌رسانند» reads "ratio of voltage to 30 degrees". → «و سپس همه زاویه‌ها را در نسبت دو ولتاژ ضرب می‌کنند تا نقشه برای میانگین ۳۰ درجه به دست آید.» h:55: write the name out: «**روش زاویه چرخش واقعی** ([actual flip-angle imaging, AFI]{.ltr})».

**49** k:33, k:35. «در ۵ سانتی‌متری پهلو»: 5 cm from the side, or from the centre towards the side? → «در فاصله ۵ سانتی‌متر از مرکز، به سوی پهلو». «این عدد به واقعیت نمی‌رسد» → «در عمل به این عدد نمی‌رسیم». k:27: say what the letters mean, because $kT$ is the thermal energy of ch 10: «T در این نام نشانه فرستادن ([transmit]{.ltr}) است و با انرژی گرمایی $kT$ ارتباطی ندارد».

**50** z:64 «۲٫۵ برابر کمتر از واقع» → «یعنی فقط ۴۰ درصد توان واقعی». m:28 «بسامد ۶۰ برابر پایین‌تر» → «بسامد یک‌شصتم». z:152 «تا ۳ درصد برابر است» → «کمتر از ۳ درصد اختلاف دارد». z:153 has no owner for «گزارش شده است»: name the source.

**51** i:58 «بدن بزرگ‌تر بدتر است» passes a verdict on the body. → «در بدن بزرگ‌تر، $B_1^+$ نایکنواخت‌تر است.»

## WISH

**52** o:16. «سیم‌پیچ را روی میز و سپس با نقشه زاویه بیازمایید» tells the reader to test a transmit coil, against the box below it, and after «یاد می‌گیرید» the list needs «که». → «توضیح دهید سیم‌پیچ را روی میز و در دستگاه چگونه می‌آزمایند؛»

**53** o:23. «نباید … به کار رود، با هر توان و در هر میدانی» → «هیچ سیم‌پیچ فرستنده دست‌سازی، با هیچ توانی و در هیچ میدانی، نباید برای تصویربرداری از انسان به کار رود. در داستان فصل، نقشه‌ها با دستگاه تأییدشده بیمارستان و سیم‌پیچ خود آن گرفته می‌شوند؛ عددها از مدل فصل‌اند.»

**54** j:52. The first sentence has no verb and speaks of «سندهایی که گشودیم». → «سه نمونه تا پایان سال ۲۰۲۶، که فهرست کامل نیست: …». «تأییدشده‌ای»: say by whom («با مجوز عرضه در آمریکا»).

**55** «برای همین» (c:28, e:26, i:24) → «به همین دلیل». e:26 «فاصله بیشتر بهتر است» → «هرچه فاصله پوشش از سیم‌پیچ بیشتر باشد، بازده بیشتر است».

**56** a:14 «دو میدان … تفاضلی دارند» → «جمع دو میدان مخالف فقط به جابه‌جایی بستگی دارد و در همه نقطه‌های بخش مشترک یکسان است». a:54 «کار درس بعد است» → «موضوع درس بعد است».

**57** a:40 header «شعاع با انحراف کمتر از 10 درصد» → «بزرگ‌ترین فاصله از محور با انحراف کمتر از 10 درصد».

**58** Captions that name the parts but not what is seen: d:19 add «با جهت وارونه، $B_1^+$ کمتر است ولی صفر نیست»; e:24 «با فانتوم، افزایش فاصله از ۲۰ میلی‌متر به بعد بازده را کمی بیشتر می‌کند»; i:38 «روی خط جلو–پشت کمینه‌ای در ۶ سانتی‌متری مرکز هست و روی خط پهلو نیست»; h:37 «دو اوج در هم می‌روند» → «دو اوج تقریباً یکی دیده می‌شوند». o:33: the map also shows «چند کانال».

## Glossary

| Row | Change |
|---|---|
| birdcage coil | now «سیم‌پیچ حجمی همگن‌میدان با میدان دایره‌ای‌قطبیده» (two unreadable compounds; circular only with quadrature drive) → «میله‌های موازی روی یک استوانه با دو حلقه انتهایی و خازن‌ها؛ در مد کار، جریان میله‌ها با کسینوس زاویه تغییر می‌کند و در سیم‌پیچ خالی میدان عرضی تقریباً یکنواخت می‌سازد.» |
| parallel transmit | «به کار بردن هم‌زمان چند کانال فرستنده که شکل پالس هر کدام جداگانه انتخاب می‌شود.» |
| TEM coil | fa: «سیم‌پیچ خط انتقال» |
| balun | «قطعه‌ای در محل اتصال کابل هم‌محور و سیم‌پیچ که …» (the rest stays) |
| B1 shimming | add «؛ بدون آهن و بدون سیم‌پیچ اصلاحی» |
| end ring | «یکی از دو رسانای حلقوی دو انتهای سیم‌پیچ بردکیج که میله‌ها را به هم وصل می‌کند.» (now one ring stands at both ends) |
| new, 33 | RF shield, پوشش RF (bold in e:3, no row); port, درگاه; quadrature drive, راندن ربعی; transmit efficiency, بازده فرستادن; coefficient of variation, ضریب تغییرات; spokes, پره‌ها; actual flip-angle imaging, روش زاویه چرخش واقعی; double-angle method, روش دو زاویه |

## Print faults (page numbers as printed)

1. Page 26, fig 33.11: the label «خالی» lies on the dashed curve; two curves are both called «خالی». Labels: «خازن‌های یکسان، خالی»، «یک خازن نادرست، خالی»، «یک خازن نادرست، با بیمار».
2. Page 7, fig 33.1: the second pointer line has no number at its end and crosses the other dark region.
3. Page 11, fig 33.4: the label $\mathbf B_1$ is printed over a rung and is hardly readable.
4. Figs 33.7, 33.13, 33.14: maps without a colour bar; 33.14 does not say which scale it has.
5. Captions with two pictures must begin with «راست:» (decision of 24 Dec): figs 33.3, 33.6, 33.7, 33.8, 33.12, 33.16 begin with «سمت چپ».
6. Table captions without a full stop: 33.1, 33.2, 33.4 to 33.8, 33.10, 33.12 to 33.14. Digits in captions are Latin in 33.3 and 33.8, Persian in 33.11.
7. Citations broken over two lines, with the bracket on the wrong side: pages 23, 26, 31, 32, 33.
8. Key-idea box broken over pages 15 and 16. Large empty areas on pages 9, 19, 37.

## New recurring faults for all writers

1. **«وزن» of a channel in a text with patients** is body weight: «ضریب کانال».
2. **«بیماری» with the indefinite «-ی»** is an illness: «یک بیمار».
3. **A fault that becomes «ضعیف‌تر»** (dark region, shadow) has two directions: name the quantity that rises or falls.
4. **A test called «نهایی»** reads as acceptance: say which property it tests and what it does not show.
5. **A finding about a vulnerable group** (pregnancy, children, implants) names its base and says that it is no advice.
6. **A capacitance is not a charge**; «بار» is charge, load and "times": in a chapter with loaded coils write «بار الکتریکی» or «ظرفیت خازنی».
7. **A list of dangers** says that it is not complete; a distance in it is read as safe beyond.
8. **«بلند» of a pulse** beside a peak is height: «مدت پالس».

## For `picture-words.yml`

- «حفره(?:‌ای)? در (?:نقشه|پاسخ|بهترین)» → «نقطه‌ای با B1 نزدیک صفر»
- «برای رادیو» → «برای میدان رادیوفرکانس»
- «شفاف برای گرادیان» → «با جریان گردابی ناچیز»
- «موج‌ها را با بدن سازگار» → «انتخاب دامنه و فاز کانال‌ها»
- «خود را حول آن بازسازی» → «الگوی دیگر در تشدید می‌ماند»
- «وزن‌های بزرگ را گران» → «محدود می‌کند»
- «(?:کابل|کاوشگر|مد|الگو) [^.؛،]{0,20}(?:می‌بیند|نمی‌بیند)» → the quantity that changes
- «خط انتقالی» → «خط انتقال»

## Not checked

Sources and citations, above all the base of the 106 per cent (row 12) and the completeness of the burn list against the guidance. Numbers, except where they decide what a sentence means. Rows 1, 2 and 8 are physics or origin
of numbers: the expert or the writer should confirm them. That the T of kT means "transmit", and that «بردکیج» and «ضریب تغییرات» are usual among Persian specialists is my knowledge, not a source. The code listing and the last printed page (references)
were not read; printed pages 7 to 46 were seen as images.
