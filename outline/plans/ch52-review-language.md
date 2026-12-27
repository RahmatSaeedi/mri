# Chapter 52, language review

Counts: **WRONG 8, MISLEADING 21, UNCLEAR 20, WISH 5** (54 rows). Letters a to z are the files `chapters/52/_52-x-*.qmd`; "main" is
`chapters/52-pcb-design-fabrication.qmd`; the number after the colon is the line. Page numbers are those of the image files.

The chapter is well built: short sentences, honest limits, no Latin title. The main faults are (1) one word for several things («خط», «مسیر», «پوشش», «پایه»),
(2) one sentence that places the coil near a body, against the chapter's own warning, (3) an answer that lists evidence the scene never gave.

## The seven questions

**1. The words.**

| Word | State in the chapter | Ruling proposed |
|---|---|---|
| برد | one meaning, always the circuit board; as in 34, 36, 38, 40 | keep |
| مدار چاپی | only in «برد مدار چاپی», defined at a:3 | keep |
| لایه | copper layer; also «لایه نیکل», «لایه‌ای کمی رسانا» (always with its adjective) | keep; but «لایه زمین» (i:19, i:35, i:63, z:91) → «صفحه زمین» |
| صفحه زمین | defined well (a:7), not used in 34 to 40, so no conflict | keep; «صفحه» also stands for a web page (i:35, U13) and capacitor plates (d:48, M7) |
| مسیر | copper trace, but also "path" in the opening question, the answer, the summary, h:30, z:73, `distance.tex` and the glossary | «مسیر» = trace only; path = «راه» (already so in b and c). See M1 |
| خط | six meanings: line in the spectrum, line of the diagram, command trace, wire of the stop chain, transmission line, line of code | see M2 |
| شکاف / شیار | «شیار» 59 times, «شکاف» twice for the same thing (c:45); «شیار» is also a cut in the insulation (h:11, another object) | copper removed = «شیار صفحه زمین»; cut board = «شیار بریده در عایق», with one sentence (M10). «شکاف» stays for the RF shield (Ch 33) and the seams of the room (Ch 54): replace the two here |
| سوراخ | «سوراخ رابط» defined at d:17; also hole in the box (f:32) and hole of a mesh (z:114) | keep; always «سوراخ رابط» or «سوراخ دیواره» |
| پایه | never defined; lead of a part, copper land (g:28), leg of the U (b:12), «عایق پایه», «استاندارد پایه» | see M4 |
| قطعه | electronic part, one meaning; but the heading a:1 calls the trace a «قطعه» | keep; heading: U1 |
| خازن کنار تراشه | three names: «خازن کنار تراشه» (heading), «خازن محلی تغذیه» (term), «خازن محلی». «تراشه» is not explained and the calculated capacitor stands in the converter | only «خازن محلی تغذیه» (M8) |
| جریان برگشت | does not occur; «جریان بازگشت» 21 times, defined at b:12 | keep «جریان بازگشت» |
| لحیم | used at i:39 without a meaning; «لحیم سرد» unexplained | one sentence (U14) |

Not asked, but the worst after «خط»: **«پوشش»** has four meanings (M3) and **«مبدل»** two (M5).

**2. Answer and opening.** Partly. The question asks for a «مسیر … برای جریان مزاحم»; the answer says «انتهای شیار» (an end is no path), the summary says «صفحه زمین در انتهای یک شیار». «جریان مزاحم» becomes «ولتاژ ناخواسته». The number (8) and the method are answered for the same quantity. Corrected in M1.

**3. Dense sentences.** Six places: U15 to U20.

**4. Orders.** Mostly good: c:51 and k:15 state their limit. Without a reason or not marked as a rule of thumb: a:35 last sentence (U2), f:38 (reason follows, good), c:49 (M9), g:60 (good), i:50 «چند پل پهن بهتر» (good), j:62 (U12). «هرگز» occurs once (e:41) and there describes, it does not forbid (M14).

**5. Safety.** W1, M12 to M17. No sentence is an outright guarantee, except the self-test word «حتماً» (M13).

**6. Title.** No Latin, good. But «زمین» and «پوشش» are trade words: a new reader reads "copper, earth and cover". Proposal: **«برد مدار چاپی: طراحی، ساخت و راه جریان»**. Old title in `outline/chapters.yml` («طراحی و ساخت PCB (KiCad)، مونتاژ، حفاظ و زمین») must follow.

**7. Print.** See "Print".

## WRONG

**W1** h:3. Now: «سیم‌پیچ روزی نزدیک بدن قرار می‌گیرد.» Problem: announces exactly what the box h:46 forbids («این برد، سیم‌پیچ آن … نباید …»). It is the first thing the lesson says on people. Corrected: «ولی منبع ۱۲ ولت به برق شهر وصل است، و شاید کسی وسوسه شود دست خود را درون سیم‌پیچ بگذارد. این درس می‌گوید گروه چه کارهایی را انجام نمی‌دهد و چرا.»

**W2** c:7. Now: «انتهای شیار درست زیر مسیر ورودی است.» Problem: the slot is 37 mm long, the input trace lies at 31.5 mm (figures `layout`, `slot`; listing z: `SLOT … 37`, `INPUT … 31`). The end is about 5.5 mm beyond the trace. The same picture is needed to understand why both currents go round. Corrected: «شیار از زیر مسیر ورودی هم می‌گذرد و حدود ۵ میلی‌متر بالاتر از آن تمام می‌شود.» Caption c:9, last sentence: «در برد «ب» شیار آن را وادار می‌کند از زیر مسیر ورودی بگذرد و انتهای شیار را دور بزند.»

**W3** j:3. Now: «مبدل، کابل، ترانزیستور و قطعه‌ها عوض شده‌اند». Problem: the scene exchanged converter, cable and transistor only; regulator and capacitors were never exchanged. j:29 «قطعه‌ها عوض شدند و خط ماند: مس، نه قطعه» draws the conclusion from this. Corrected j:3: «مبدل، کابل و ترانزیستور میان دو برد عوض شده‌اند و خط با برد «ب» مانده است.» j:29: «مبدل، کابل و ترانزیستور عوض شدند و خط با برد «ب» ماند. سه نمونه از هر برد هم یکسان رفتار کردند. پس علت، قطعه‌ای معیوب یا لحیمی بد نیست؛ در طرح برد است.» (then delete the bullet «سه نمونه …»).

**W4** a:60, key idea. Now: «در بسامد کم مقاومت و در بسامد زیاد القاوری بزرگ‌تر است.» Problem: ohms are compared with henries, and it reads as if the inductance grew with frequency. Corrected: «در بسامد کم، مقاومت مسیر از واکنش القایی آن ($\omega L$) بزرگ‌تر است و در بسامد زیاد، واکنش القایی از مقاومت.»

**W5** f:50, key idea. Now: «جعبه فقط وقتی کار می‌کند که به زمین مدار وصل باشد …». Problem: the lesson's own formula f:8 for the magnetic field contains no connection; the condition belongs to the electric field (f:30). Corrected: «پوسته بسته مسی نازک، میدان مغناطیسی ۲ مگاهرتزی را به کمتر از یک‌صدم می‌رساند، ولی میدان ۵۰ هرتزی را تقریباً تغییر نمی‌دهد. برای میدان الکتریکی، جعبه باید به زمین مدار وصل باشد. در هر دو حالت، جریان ناخواسته سیم‌ها باید در محل دیواره به جعبه برگردد.»

**W6** f:46. Now: «جریان گردابی دیواره بر سیم‌پیچ هم اثر دارد؛ درس بعد آن را حساب می‌کند.» Problem: the next lesson calculates the ground plane of $60\times40$ mm, not the wall of a box. Corrected: «جریان گردابی دیواره بر سیم‌پیچ هم اثر دارد. درس بعد همین اثر را برای صفحه زمین برد حساب می‌کند؛ اثر جعبه را باید جداگانه حساب کرد یا سنجید.» The final design (j:58) contains a box, so its effect on the tuning is open; j:73 should read «با برد **و جعبه** در جای خود» without the number 1 kHz for the box.

**W7** j:5 heading «زنجیره، با چهار ضرب». The table has two products and two divisions. Corrected: «از تموج مبدل تا ورودی، در چهار گام». In the table «قدم» → «گام»; d:34 «سه قدم مانده است» → «سه گام مانده است».

**W8** Equalities that are false as printed. c:27 «$M=10^{-7}\times0.046\times0.0169=78$ پیکوهانری» (the left side is $7.8\times10^{-11}$); n:8 «$M=1.2\times10^{-3}/(1.338\times10^7)=90$ پیکوهانری»; z:68 «$30\times0.15\times5\times10^{-4}=2.3$ میلی‌ولت»; z:88 «$0.004\times3=12$ میلی‌ولت». Corrected pattern: «$M=10^{-7}\times0.046\times0.0169=7.8\times10^{-11}\ \mathrm H$، یعنی ۷۸ پیکوهانری». z:67 «$134-9=124$» does not close: «$\lvert5+i(133.7-9.4)\rvert=124$ میلی‌اهم».

## MISLEADING

**M1** main:17, j:24, z:3 to z:5. «مسیر» for path and trace; question, answer and summary name three different things. Corrected question: «**در برد «ب» جریان مزاحم از چه راهی به ورودی می‌رسد، در حالی که نقشه مدار آن راه را نشان نمی‌دهد؟ و چگونه می‌توان بزرگی خط را، که هشت برابر نوفه یک ستون است، از روی شکل مس حساب کرد؟**» Answer: «**پاسخ:** جریان مزاحم از راه نوار مسی میان انتهای شیار و لبه برد به ورودی می‌رسد. جریان بازگشت مسیر تغذیه و جریان بازگشت مسیر ورودی، هر دو از همین نوار می‌گذرند. نقشه مدار این راه مشترک را نشان نمی‌دهد. ولتاژ ناخواسته ورودی برابر است با جریان مزاحم مسیر تغذیه ضرب در $\lvert Z_{12}\rvert$، و $Z_{12}$ از شکل مس حساب می‌شود. حاصل، خطی است که ۸ برابر نوفه یک ستون است.» z:3 repeats the new question, z:5: «آن راه، نوار مسی میان انتهای شیار و لبه برد است.» Also «راه» at z:73 («مسیر کوپلاژ») and h:11.

**M2** «خط». Settled word of Ch 36 (glossary, "spurious line"): «خط ناخواسته». Ch 52 says «خط», «خط روشن», «خط مزاحم». main:11 «خط فرمان را از دو سر جدا می‌کنند؛ خط روشن می‌ماند» reads "the line stays switched on"; «خط فرمان» is also the usual Persian for the command line, and i:26 prints such commands. Write: spectrum = «خط ناخواسته» (then «خط» alone in the same paragraph); command trace = «مسیر فرمان» (in the air: «سیم فرمان»); stop chain h:30 «پس سیم آن از این برد نمی‌گذرد»; code z:150 «این چهار سطر برنامه»; k:34, k:30 «مسیر ساعت»; z:49, z:90 «مسیر ۲ مگاهرتزی». Corrected main:11: «مسیر فرمان را از دو انتها جدا می‌کنند؛ خط ناخواسته باز هم دیده می‌شود.» Heading j:1: «خط ناخواسته از کجا آمد؟»; also `map.tex`:7 and d:40.

**M3** «پوشش»: (a) shield (title, lesson f), (b) screen of a cable, (c) metal finish of the copper (g:18, g:28, i:35), (d) solder mask («پوشش محافظ», `section.tex`:12). In g:28 «پوشش رایج» follows a whole lesson on shields. Write: (a) «جعبه پوششی» or «پوشش فلزی», (b) «پوشش کابل», (c) **«روکش سطح»**, (d) **«لاک محافظ»**. Corrected g:28: «روی مس برد، در جاهایی که لحیم می‌شود، روکشی نازک می‌نشانند تا مس اکسید نشود. روکش رایج [ENIG]{.ltr}، نیکل زیر طلا، …». i:35: «روکش سطح بدون نیکل». i:9 caption: add «لاک محافظ، مس را جز در جای لحیم می‌پوشاند.»

**M4** «پایه». No definition anywhere. At the first use, d:17: «**پایه** بخش فلزی قطعه است که به مس برد لحیم می‌شود؛ جای مسی زیر آن را **جای پایه** می‌نامیم.» b:12 «پایه‌هایش» → «دو بازوی آن». h:18 «عایق پایه» → keep, but add under the table: «عایق پایه یک لایه حفاظت است؛ عایق تقویت‌شده باید به‌تنهایی به اندازه دو لایه حفاظت کند.»

**M5** «مبدل» (main:5) is the ADC for a reader who comes from Ch 36, which is named as prerequisite; here it is the supply, explained only at d:7. Corrected main:5: «مبدل تغذیه، یعنی مداری که ۱۲ ولت را می‌سازد، با کابلی یک‌متری به برد وصل است.» «یک متر دورتر» also lacks its "than what".

**M6** b:16, table cell. Now: «پخش در صفحه، بیشتر از راه مستقیم». Reads "spread in the plane, more than the direct way". Corrected: «پخش‌شده در صفحه؛ بخش بزرگ‌تر جریان از راه مستقیم می‌گذرد».

**M7** d:48, key idea. Now: «خازن محلی تغذیه یک حلقه است». A capacitor is no loop. Corrected: «جریان خازن محلی تغذیه در یک حلقه می‌گذرد: خازن، پایه‌ها، سوراخ‌های رابط و صفحه زمین. در بسامدهای بالاتر از بسامد تشدید خازن، القاوری این حلقه امپدانس را تعیین می‌کند و افزایش ظرفیت کمک زیادی نمی‌کند.»

**M8** d:1 heading «خازن کنار تراشه و سیم‌های آن»; d:24 «سیم‌های خازن بیشتر از خود خازن اثر دارند». The parts have no wires (d:17 speaks of leads and vias), «تراشه» does not return, and the numbers belong to the output capacitor of the converter, one metre from any chip. Heading: «خازن محلی تغذیه و حلقه جریان آن». d:24: «القاوری حلقه بیشتر از ظرفیت خازن در امپدانس اثر دارد.» Figure caption d:26: «امپدانس یک خازن ۱۰ میکروفارادی با حلقه جریان آن، در مبدل یا روی برد.»

**M9** c:49, j:36. «دو لبه شیار را … با یک پل مسی به هم وصل کرد». The command trace runs inside this slot: a copper bridge laid flat shorts it to the ground. Corrected, c:49: «… با یک پل مسی به هم وصل کرد. پل باید از روی مسیر فرمان بگذرد و از آن عایق باشد.» In the same line «زیر هیچ مسیر حساسی را نبرد» → «صفحه زمین را در زیر هیچ مسیر حساسی قطع نکند». «دو پل … به ۱٫۷ میلی‌اهم» and j:36 «یک پل … ۱٫۷ برابر نوفه» print the same digits for two quantities: in c write «از ۵۴ به ۱٫۷ میلی‌اهم», in j «با دو پل، $\lvert Z_{12}\rvert$ به ۱٫۷ میلی‌اهم و خط به ۰٫۲۴ برابر نوفه می‌رسد.»

**M10** h:11. The slot in the ground plane was a fault in five lessons; here a slot is good. Add: «این شیار در خود عایق بریده می‌شود و با شیار صفحه زمین، که فقط مس آن برداشته شده، فرق دارد.» Caption: decisions want «راست:» first; and the right-hand drawing does not show the clearance: «راست: شیار بریده در عایق، فاصله خزشی را بلندتر می‌کند. چپ: روی سطح پیوسته، فاصله هوایی و خزشی تقریباً برابرند.» The red path crosses the air below the cut; it should follow the wall and go round the end of the cut (expert to confirm).

**M11** c:55 key idea «کوپلاژ با مجذور فاصله کم می‌شود»; g:64 «با مکعب فاصله کم می‌شود»; z:108. Not an operation, and the limit is missing. Corrected c:55: «و اگر فاصله دو مسیر چند برابر ارتفاع آن‌ها از صفحه باشد، القاوری متقابل با عکس مجذور فاصله متناسب است». g:64: «با حجم آن متناسب و با مکعب فاصله نسبت عکس دارد». g:24 «اثر را هشت برابر کم می‌کند» → «اثر را به یک‌هشتم می‌رساند».

**M12** h:30 «دو شرط لازم است». Read as "these two suffice". Corrected: «دست‌کم دو شرط لازم است، و این دو برای ایمنی کافی نیستند: …».

**M13** h:56 and z:71. «کدام فاصله را **حتماً** بیشتر می‌کند؟» A cut that is too narrow is not counted by the insulation standards (from memory; expert to confirm). «حتماً» is a guarantee on mains insulation. Corrected: «شیاری که در عایق میان دو مسیر بریده شده و پهنای آن به حد استاندارد رسیده است، کدام فاصله را بیشتر می‌کند؟»

**M14** e:41. «سیم ایمنی دستگاه موضوع دیگری است و هرگز … بریده نمی‌شود» describes, does not forbid; and «سیم ایمنی» is another name for the wire of the box. Corrected: «سیم اتصال زمین حفاظتی دستگاه موضوع دیگری است و نباید برای کم کردن نوفه قطع شود.» e:45, end: «مسیر کابل‌ها را عوض کنید» can be read of the protective wire too: «برای کم کردن نوفه، فقط جای کابل سیگنال و کابل تغذیه ۱۲ ولت را عوض کنید.»

**M15** h:46. The heading forbids to bring the board near a body, the text only to image people. A hand in the coil for a test stays open. Corrected first sentence: «هیچ بخشی از بدن انسان نباید کنار این برد، درون سیم‌پیچ یا در تماس با کابل‌های آن قرار گیرد؛ نه برای تصویربرداری و نه برای یک آزمون کوتاه. منبع پزشکی یا باتری این حکم را عوض نمی‌کند.»

**M16** i:52. Washing hands only «پس از کار با لحیم سرب‌دار» reads as "not needed with the SAC305 of this chapter"; hot parts are not mentioned although the table above gives 255 °C. Corrected: «هنگام لحیم‌کاری باید دود مکیده شود و عینک حفاظتی به چشم باشد. برد و کوره می‌توانند پوست را بسوزانند؛ پیش از سرد شدن نباید به آن‌ها دست زد. پس از کار با هر نوع لحیم باید دست‌ها را شست. کوره‌ای که با آن لحیم می‌کنند نباید برای غذا به کار رود. این فهرست کامل نیست و جای دستور ایمنی آزمایشگاه را نمی‌گیرد.»

**M17** j:77. «برق را قطع کنید و قطعه گرم را بیابید» invites the finger. Corrected: «برق را قطع کنید. قطعه‌ای را که گرم شده است با دوربین گرمایی یا دماسنج بیابید، نه با انگشت. حد جریان را بالا نبرید.»

**M18** f:24. «پوشش آهنی هم درون آهنربا جایی ندارد، چون به سوی آهنربا کشیده می‌شود». A hazard told as a remark. Corrected: «جعبه آهنی نباید به آهنربا نزدیک شود: آهنربا آن را با نیرو به سوی خود می‌کشد. یکنواختی $B_0$ هم بدتر می‌شود.» Same line: «جعبه برای میدان مغناطیسی وجود ندارد» → «جعبه میدان مغناطیسی ۵۰ هرتزی را تقریباً تغییر نمی‌دهد»; «۲۳۰ بار» → «۲۳۰ برابر».

**M19** «شیب گرادیان» (e:15 caption, e:19, e:25, e:59, e:60, g:60, z:88). The slope of the field IS the gradient. The word of Ch 15, 29, 31 is «بالاروی»: «ولتاژ در بالاروی گرادیان، که ۰٫۳۳ میلی‌ثانیه طول می‌کشد.»

**M20** «جابه‌جایی». b:23, b:67, z:29: change-over between two ways; g: shift of a frequency. «بسامد جابه‌جایی» beside «جابه‌جایی بسامد» cannot be kept apart. Corrected for b: «**بسامد گذار**»: «گذار از راه نخست به راه دوم وقتی رخ می‌دهد که …».

**M21** j:32. «باتری علت را پنهان می‌کند، نه درمان.» Reads "hides the cause, not the cure". Corrected: «باتری خط را حذف می‌کند، ولی شیار را از میان نمی‌برد.»

## UNCLEAR

**U1** Headings that do not name their subject. a:1 «مسیر مسی، قطعه‌ای است که در نقشه نیست» (the trace IS in the diagram, as a line) → «مسیر مسی مقاومت و القاوری دارد». c:1 «شیاری که دو مدار را به هم می‌بندد» → «شیار صفحه زمین و کوپلاژ دو مدار». e:1 «حلقه‌هایی که میدان را می‌گیرند» → «ولتاژ گرادیان در حلقه‌های برد و کابل». f:1 → «پوشش فلزی و سیم‌هایی که از آن می‌گذرند». h:1 «دو مرز» → «برق شهر و بدن انسان: آنچه این برد برایش ساخته نشده است». i:1 → «ساخت، لحیم‌کاری و بازرسی برد». k:32 «شیار، برای لبه تند» → «اثر شیار بر سیگنال دیجیتال».

**U2** a:35. «مسیر پیش از تطبیق باید کوتاه و پهن باشد.» Say why and where: «پس مسیری که درون مدار تشدید است باید کوتاه و پهن باشد تا مقاومت آن در برابر مقاومت سیم‌پیچ کوچک بماند.»

**U3** main:5. «در ۲۱۲۶٫۵ کیلوهرتز خطی هست که هشت برابر نوفه یک ستون تصویر است. این ۲٫۴ کیلوهرتز …»: neither the spectrum nor the column is explained, «این» joins the number. Corrected: «با برد «ب»، در طیف یک خط ناخواسته در ۲۱۲۶٫۵ کیلوهرتز دیده می‌شود. اندازه آن هشت برابر نوفه‌ای است که در یک ستون تصویر می‌افتد. بسامد خط ۲٫۴ کیلوهرتز کمتر از بسامد مرکز تصویر است.»

**U4** «روی برد»: "on the board" and "the front of the board". a:7 «سراسر روی دیگر برد مس است», caption a:9 «روی برد، در هر دو نمونه یکسان», j:55 and z:91 «روی همان روی مسیرها». → «سمت بالای برد» / «پشت برد». a:9: «سمت بالای برد، که در هر دو برد یکسان است.» j:55: «مسیر فرمان در همان سمتی که مسیرهای دیگر هستند».

**U5** c:7. «جریان مسیر تغذیه نمی‌تواند زیر آن بماند.» The supply current is in the trace. → «جریان بازگشت مسیر تغذیه نمی‌تواند زیر آن مسیر بماند.» c:3 «برای آنکه خط فرمان به زمین نچسبد» → «برای آنکه مسیر فرمان با زمین اتصال کوتاه نداشته باشد».

**U6** d:7. «در سیم‌پیچ درون آن» → «در القاگر درون آن» («سیم‌پیچ» is the MRI coil in this chapter). d:44 «جریان تند» (also in the glossary) → «جریان پربسامد».

**U7** b:31. «جریانی را می‌یابد که همه حلقه‌های بسته را برآورده کند». → «جریانی را می‌یابد که با آن، جمع ولتاژها در هر حلقه بسته صفر باشد.» b:44 «منابع مستقل» with one citation → «یک منبع مستقل»; «بالای حدود مگاهرتز» → «بالاتر از حدود یک مگاهرتز».

**U8** b caption of `return`. «در ۵۰ هرتز جریان از راه مستقیم پایین می‌گذرد»: the picture and the key idea show it spread over the whole plane. → «در ۵۰ هرتز جریان در صفحه پخش است و بخش بزرگ‌تر آن از نیمه پایین می‌گذرد.»

**U9** c:43, c:45 «گروهی …، گروه دیگری …»: «گروه» is the team of the book. → «پژوهشگران ژاپنی …» or «در یک پژوهش … در پژوهشی دیگر …». Add what was removed: «شکاف» → «نوار بدون مس».

**U10** e:50. «یک گذرگاه کوچک با جریان بزرگ هم خطرناک است.» A new word and a word of the safety lessons. → «القاوری متقابل کوچک هم، اگر جریان بزرگ باشد، ولتاژ زیادی در ورودی می‌سازد.» «کلید بخورد» → «قطع و وصل شود». e:61 «بدنه برد» (a board has none) → «زمین برد».

**U11** g:32 «$N$ ضریب شکل آن»: the glossary has «عامل میدان‌زدا» (Ch 8). → «و $N$ عامل میدان‌زدای هسته است (@sec-ch08)». g:43 «فریت توان معمولی» → «یک فریت رایج برای مدارهای توان»; «درجه» → «درجه سلسیوس»; «بخشی از ظرفیتش مصرف شده است» → «فقط بخشی از گستره آن تا اشباع باقی مانده است».

**U12** j:62. «تا وقتی یک سطر درست نشده» ; the text says «ردیف ۶» two lines later. → «تا نتیجه یک ردیف با عدد مورد انتظار نخواند، ردیف بعد را انجام ندهید، چون علت خطای بعدی را نمی‌توان جدا کرد.» Also e:25 «سطر سوم», j:49, z:37 → «ردیف».

**U13** i:3 «از همه وارسی‌ها گذشته بود», main:3 → «وارسی نرم‌افزار در هیچ یک از دو برد خطایی نشان نداد». i:17 «کوری هر کدام» → «و آنچه هر کدام نشان نمی‌دهد». i:19 «لایه زمین را تنها نشان دهید» ("only show") → «در نرم‌افزار فقط صفحه زمین را نمایان بگذارید». i:35 «از صفحه همان کارخانه» → «از وبگاه همان کارخانه».

**U14** i:39, i:50. Define: «**لحیم** آلیاژی است که در دمایی کمتر از مس ذوب می‌شود و پایه قطعه را به مس برد وصل می‌کند.» «لحیم آن ممکن است سرد بماند» → «لحیم آن ممکن است کاملاً ذوب نشود و اتصال بدی بسازد». «پل» is a remedy (c), a fault (i:56) and a thermal link (i:50): the last → «باریکه مسی».

**U15** a:45. «۱ میلی‌متر ۳۹٫۴ و ۳۵ میکرومتر ۱٫۳۸» : four numbers, no verb. → «برای مسیر ما $W=39.4$ (۱ میلی‌متر) و $T_h=1.38$ (۳۵ میکرومتر) است.» a:56 «در بردهای هم‌نام تا ۵۰ درصد فرق می‌کند» → «ضخامت مس بردهایی که با یک ضخامت سفارش داده شده‌اند تا ۵۰ درصد با هم فرق دارد».

**U16** d:15. Six numbers on a part that is not ours. Table: columns «ابعاد قطعه», «ظرفیت نوشته‌شده (µF)», «ظرفیت زیر ۱۲ ولت (µF)»; rows 0805: 4.7, 1.53; 1206: 4.7, 3.4; «فرض ما»: 10, 8. Say once that 0603, 0805, 1206 are size codes.

**U17** d:30. Table "one / two capacitors" at 2.13 and 6.5 MHz: 31, 32.5; 120, 590 mΩ. The prose then keeps only the conclusion.

**U18** e:50 and f:28. Both use the regulator place and the fifth harmonic; put them into one table: coupling (loop / conductor), assumed size, fifth harmonic (5.4 mA / 2.2 V), coupling value (3.7 pH / 1.4 fF), line over noise (10 / 75). Prose: «هر دو راه، مبدلی را که روی برد باشد برای این گیرنده نامناسب می‌کند.»

**U19** j:22. «$Z_{12}$ برابر ۱٫۰۶ میلی‌اهم است و خط ۲٫۹ نانوولت: ۰٫۱۶ نوفه. دیده نمی‌شود.» → give the chain table a second result column for board «الف» (36 µV; 3.84 µA; 4.1 nV; 2.9 nV) and one more row «نسبت به نوفه یک ستون»: 0.16 and 8.0.

**U20** e:31 «با ۰٫۳۴ میلی‌اهم برد «الف»، ۰٫۲ میلی‌ولت و با ۱٫۹ …»: no verb. → «این ولتاژ در برد «الف» ۰٫۲ میلی‌ولت و در برد «ب» بیش از ۱ میلی‌ولت است.» g:60: say that the shift of 1 kHz belongs to 5 cm. k:13 to k:15: three pairs (5 ns, 41 cm; 1 ns, 8 cm) → small table.

## WISH

**S1** main:31. «بخش اول … از بخش 52.2» prints two meanings of «بخش» in one line. → «نیمه نخست فصل … نیمه دوم …»; the caption of `map` calls the second half «برد را در آهنربا», but it also holds safety and making: «نیمه دوم، کار و ساخت برد را».

**S2** z:7 «درمان» (read medically) → «راه رفع عیب»; z:5 «جریان بازگشت می‌خواهد زیر مسیر رفت بماند» → «بیشتر جریان بازگشت زیر مسیر رفت می‌ماند»; z:66 «قربانی دوم» → «مدار دومی»; z:49 «همکاری» → «یکی از همکاران».

**S3** «اتصال» is connector (a:9, g:24, z:53), connection and short circuit. The part → «اتصال‌دهنده» (used twice already; Ch 55 has «کانکتور» and should follow).

**S4** i:23 «چون نرم‌افزار روی رایانه وارسی کتاب نصب نبود»: a note on our work. → «ما این دستورها را اجرا نکرده‌ایم؛ پیش از کار، آن‌ها را با راهنمای نسخه خودتان مقایسه کنید.»

**S5** n: the title «مسیر جریان گرادیان» has nothing to do with the 3 A direct current of the example → «پهنای مسیر برای ۳ آمپر». n:15 «رابطه سهم مقاومت مشترک را ندارد» → «این رابطه مقاومت مشترک را در نظر نمی‌گیرد»; say that 0.06 mΩ holds at 2 MHz, because c:51 gives 0.34 mΩ for direct current.

## Glossary

- `printed circuit board`: good. `return current`: «از بار مدار» reads "from the charge" → «جریانی که از مصرف‌کننده به منبع برمی‌گردد …». `ground plane`: add «و ولتاژهای دیگر نسبت به آن سنجیده می‌شوند».
- `via`: «که دو لایه برد» → «که مس دو لایه برد را به هم وصل می‌کند». `transfer impedance`: add «در یک بسامد معین».
- `decoupling capacitor`: «جریان تند آن را از فاصله کوتاه می‌دهد» → «خازنی نزدیک قطعه که برای جریان پربسامد آن راهی کوتاه می‌سازد تا این جریان از سیم تغذیه نگذرد.»
- `creepage distance`: «کوتاه‌ترین مسیر» → «کوتاه‌ترین راه». `design rule check`: «کمترین … اندازه سوراخ» add «که کارخانه می‌پذیرد؛ راه جریان بازگشت را وارسی نمی‌کند».
- Bold in the text, but no row: schematic «نقشه مدار», switching converter «مبدل کلیدزنی», ground loop «حلقه زمین». «امپدانس مشخصه» (k:19) is bold without English and has no row. «واکنش القایی» (a) is used without a definition, while Ch 33 writes «راکتانس»: one word is needed for the book, with a row.
- New rows proposed: solder «لحیم», surface finish «روکش سطح», solder mask «لاک محافظ», protective earth «اتصال زمین حفاظتی», connector «اتصال‌دهنده».

## Print

- p31/p32: the table of the bring-up tests breaks after two of eight rows; the warning on the current limit stands on the next page. Keep it on one page.
- p34 (n:8): the inline «$6\ \mathrm{nV}/5\ \mu\mathrm A=1.2$» stretches the line to wide holes: set it as a display. n:23 (formula of $L_p$ in the question) likewise.
- p17, p24, p26, p27: citations that break at the end of a line print with the bracket on the wrong side («Archambeault) / (2009», «Ferroxcube) / (2008», «International Electrotechnical Commission) / (2020»). A fault of the theme for all chapters; a no-break space between name and year helps for the short ones.
- `return` (p13) and `slot` (p15): in Persian the row is read from the right, so 2.1 MHz comes before 50 Hz and board «ب» before «الف». Reverse the order (`shield` is right). The colour bar has no title: add «چگالی جریان، ۱ = ۱۵۰ آمپر بر متر»; the caption's «رنگ ۱» is then clear. The caption of `slot` does not give the scale at all.
- `section` (p28): «سوراخ رابط» points into the empty hole, the caption speaks of its copper wall.
- g:15, magnetic table: the header «۳ سانتی‌متر (Hz)» joins a distance to another unit. → «جابه‌جایی در ۳ سانتی‌متری ($\mathrm{Hz}$)». The first column breaks in two lines and hides which row its numbers belong to; shorten: «نیکل ۵ میکرومتری، ۵ سانتی‌متر مربع».
- f:38: the reference `@sec-ch36-l-tests` points to a lesson; the rule allows only `@sec-ch36`.
- Code blocks, units, Latin names and the remaining tables: no fault seen.

## New recurring faults for all writers

- The answer lists the evidence: every clue it uses must have been given in the scene in the same words (three swapped parts are not "the parts").
- A lesson on safety must not open with the use that it forbids.
- A key idea that joins two mechanisms (magnetic and electric shielding) gives each its own condition.
- "R is larger at low, L at high frequency" compares ohms with henries: name $\omega L$.
- An act that is a fault in one lesson and a remedy in another (slot, bridge) needs one sentence that separates them.
- «درس بعد آن را حساب می‌کند»: open the next lesson and look.
- «حتماً» in a question about insulation or safety is a guarantee.

## For `picture-words.yml`

«قربانی دوم» → مدار دوم؛ «کوری (?:هر|وارسی)» → آنچه وارسی نشان نمی‌دهد؛ «کلید بخورد|کلید می‌خورد» → قطع و وصل شود؛ «گذرگاه کوچک» → القاوری متقابل کوچک؛ «راه [^.]{0,12} برنده است» → جریان بیشتر از راه … می‌گذرد؛ «خط هشت‌برابر» → خطی که هشت برابر نوفه یک ستون است؛ «جعبه[^.]{0,30} وجود ندارد» → میدان را تغییر نمی‌دهد؛ «جریان تند» → جریان پربسامد. Run each on the whole book first.

## Not checked

The physics, the sources and the numbers were not checked, except where the chapter disagrees with itself (W2, W3, W5 to W8). M13 (narrow cuts) and the leakage path in `distance` (M10) are from memory and need the expert. The proposed bridge over the command trace (M9) follows from the description of the slot, not from the program. No render was made; EPUB and web were not seen.
