# Chapter 31, language review

Counts: WRONG 11, MISLEADING 21, UNCLEAR 18, WISH 3 (53 rows). Read: every sentence, the 10 `.tex` files, print images p08 to p41.
Place = letter of the file in `chapters/31/` and line (`j:79` = `_31-j-sheet.qmd`, line 79; `m` = examples; `main` = main file; `z` = closing).
(calc) = recalculated by me from the chapter's or chapter 29's printed numbers; other numbers are the chapter's own.
The corrected texts already use the terms of the table below («بالاروی», «بخش ثابت», «سطح», «کارایی گرادیان»).

**Title.** Now «طراحی تقویت‌کننده توان گرادیان (IGBT/MOSFET) و حلقه‌های کنترل». Not good: Latin with a slash, and the types of switch are one lesson of eleven; «طراحی» promises a circuit that the chapter forbids to build; energy, which carries the answer, is missing. Proposed: **«تقویت‌کننده توان گرادیان: انرژی پالس، کلیدزنی و کنترل جریان»**.

## Terms: one word for each

| English | Write | State in chapter 31 |
|---|---|---|
| flat top | **بخش ثابت** | glossary (Ch 15) and Ch 1, 4, 13, 14, 15 (25 times); 31 has «بخش تخت» 26 times, Ch 19 twice. Change 31 and 19 |
| ramp up / down | **بالاروی / پایین‌روی** | glossary (Ch 15), 13, 29; 31 has «خیز» 66 times and «پایین آمدن». «خیز» is the deflection of a beam in 53 and is also the medical word for oedema. Change 31 |
| area under a gradient | **سطح** | 13, 15, 29 (114 times); 31 has «مساحت» 14 times |
| gradient efficiency | **کارایی گرادیان** | glossary (Ch 29); 31 has «بازده سیم‌پیچ» (d:13, d:52, z:15, m:34) and also «بازده ۹۹ درصد» for power (h:48). Keep «بازده» for power only: «بازده توان» |
| capacitor bank | **بانک خازن**, short «بانک» | «خازن» in b, i, main box for the same thing: allowed only where one capacitor is meant (b:12) |
| supply | **منبع تغذیه**, short «منبع» after the map | good. Mains = «شبکه برق». Bench «تغذیه ۳۰ ولت» as in 35: good |
| full bridge / half bridge | **پل کامل / نیم‌پل** | c, d, m, z call the half bridge «نیمه» (14 times) and b:27 «ستون». «دو نیمه با هم» → «دو نیم‌پل با هم»; «دو نیمه به نوبت» → «دو نیم‌پل به نوبت» |
| switching | **کلیدزنی** | good; also 35, 36 |
| dead time (bridge) | **وقفه کلیدزنی** | good, differs from «زمان مرده» (35). See U7 for the English |
| ripple | **تموج جریان** | good |
| duty cycle | **نسبت زمان روشن** | same as 35, but the glossary row speaks only of the transmitter: widen it (below) |
| control loop | **حلقه کنترل جریان**, short «حلقه» | «حلقه کنترل», «حلقه جریان», «تصحیح خودکار», «کنترل جریان»: name it once in e:5 |
| overshoot | **فراجهش** | settled (Ch 4), never used here: f:30 and f:36 describe it with «از مقدار خواسته بالاتر می‌رود» |
| headroom | **حاشیه ولتاژ** | good; but «ذخیره» (j:35, j:89) and «فاصله» (c:35) for margins → «حاشیه». «ذخیره» only for stored energy |
| trip | **قطع خودکار** | settled in 30 and 35, never used here: i:20, k:27 |
| pre-emphasis | **پیش‌تأکید** | good, as in 8, 15, 29 |
| freewheeling | **حالت ولتاژ صفر** | the chapter's own name (b, i), clear. No second term; never «گردش آزاد» («گردش» is circulation) |
| fault | **خرابی** in lesson i, z:23, z:79, k:38 | «خطا» is the current error in c to g (72 times in all); 35 and 38 have «خرابی» |
| row of a table or sheet | **ردیف** | settled for volume 5: «سطر» is a line of $k$-space, which d and g also use. 11 places: a:42, b:21, c:45, f:26, i:26, i:51, j:35, j:85, j:96, j:109, z:7, z:73 |
| switching harmonics in the receiver | **خط ناخواسته** (Ch 36) | k calls them «نوفه», which is random (glossary) |
| 31.25 kHz switch | «بسامد کلیدزنی بیشتر», not «کلید تندتر» | c:1, c:3, c:39 |

## WRONG

**W1 (safety)** j:77, j:79, z:7. Now: «راه سوم … با نرخ ۱۴۰ … برای انسان راه سوم تعیین‌کننده است. … نرخ ۲۰۰ برای این پالس در مدل بدن از آستانه عصب می‌گذرد»؛ «نرخ ۲۰۰ برای گوی آزمون و برای تغییرهای کوچک گرادیان معنا دارد»؛ z: «اگر نرخ ۱۴۰ … پذیرفتنی باشد، … کافی است». Problem: the reader concludes that 140 is the rate for people. In the same model (0 to 45 mT/m, time 0.32 ms) 140 gives 1.3 times the mean threshold (calc: 6.13 against 4.66 V/m); i:32 allows only 59 for 80 per cent. "Small changes make sense at 200" is a second permission. Corrected j:79: «کندتر کردن بالاروی تا ۱۴۰ فقط مشکل ولتاژ را حل می‌کند، نه مشکل عصب را. در مدل بدن @sec-ch29، همین پالس با نرخ ۱۴۰ هنوز حدود ۱٫۳ برابر آستانه میانگین است و با نرخ ۲۰۰ حدود ۱٫۵ برابر. هیچ‌یک از این دو نرخ برای انسان پذیرفته نیست، و کمتر بودن از آستانه مدل هم مجوز نیست. پس مریم می‌پرسد آیا هزینه بانک بزرگ می‌ارزد. پاسخ به رشته پالسی بستگی دارد که دستگاه باید اجرا کند؛ همان رشته باید در برگه نوشته شود.» z:7: «برای گوی آزمون، با نرخ ۱۴۰ تسلا بر متر در ثانیه، تقویت‌کننده صحنه آغاز هم این دو پالس را درست می‌سازد. این نرخ برای انسان پذیرفته نیست (@sec-ch31-j-sheet).»

**W2** d:47 (key idea). Now: «خطای کوچک و ماندگار از تموج بزرگ و تند زیان‌بارتر است.» Problem: the lesson's own table disproves it: 105 A of ripple has 3.6 times the limit, the small slow error 1.0. Corrected: «جای نمونه در فضای $k$ به سطح زیر نمودار خطای جریان وابسته است. پس خطای کوچکی که مدتی با یک علامت بماند، می‌تواند زیان‌بارتر از تموجی باشد که دامنه آن چند برابر است، ولی علامت آن در هر دوره عوض می‌شود.»

**W3** h:29. Now, directly below the figure: «در سیلیسیم، دو اتلاف در ۲ کیلوهرتز برابر می‌شوند و در کاربید سیلیسیم در ۳۲ کیلوهرتز.» Problem: these values are for 1201 A; the figure is for 382 A, where the curves give 1.2 and 5.9 kHz (calc from `ch31-loss.csv`). Corrected: «در ۱۲۰۰ آمپر، اتلاف هدایت و اتلاف کلیدزنی در سیلیسیم در ۲ کیلوهرتز برابر می‌شوند و در کاربید سیلیسیم در ۳۲ کیلوهرتز. شکل برای ۳۸۲ آمپر است و این دو بسامد در آن کوچک‌ترند: ۱٫۲ و ۵٫۹ کیلوهرتز.»

**W4** a:5 heading, a:50 (key idea). Now: «جریان، انرژی ذخیره‌شده است». Problem: a current is not an energy. Corrected heading: «هر جریان، مقداری انرژی در میدان دارد». Key idea: «جریان سیم‌پیچ همیشه با انرژی $\tfrac12LI^2$ در میدان همراه است؛ پس جریان فقط وقتی تغییر می‌کند که انرژی به میدان برسد یا از آن برگردد. در بالاروی، بانک خازن این انرژی را می‌دهد و در پایین‌روی بیشتر آن را پس می‌گیرد. منبع تغذیه، به طور میانگین، فقط گرما را جبران می‌کند.»

**W5** a:15. Now: «ولتاژ بخش اول گرما نمی‌سازد؛ در میدان سیم‌پیچ انرژی ذخیره می‌کند». Problem: a voltage stores nothing. Corrected: «توان بخش اول، یعنی $L\,\mathrm dI/\mathrm dt$ ضرب در $I$، گرما نمی‌سازد؛ این توان به صورت انرژی در میدان سیم‌پیچ ذخیره می‌شود:»

**W6** z:5. Now: «بخش تخت پالس اول … بانک را خالی کرد.» Problem: 5380 of 8859 J were left, and this is a chapter in which «خالی بودن خازن» is the matter of life and death (main:25, i:39). Corrected: «بخش ثابت پالس اول، ۲۰ میلی‌ثانیه با ۱۶۳ کیلووات گرما در سیم‌پیچ، ۳٫۲ کیلوژول از ۸٫۹ کیلوژول انرژی بانک را گرفت.» Same in z:80 «بانک را خالی می‌کند» → «ولتاژ بانک را پیوسته پایین می‌آورد» and z:95 «بانک خالی می‌شود» → «ولتاژ بانک افت می‌کند».

**W7** f:34. Now: «آمپرسنج جریان درست را نشان می‌دهد و هیچ نشانه‌ای از افت نیست.» Problem: eight lines above, the controller MEASURES the voltage of the bank. Corrected: «حسگر جریان مقدار درست را نشان می‌دهد؛ پس در نمودار جریان نشانه‌ای از افت نیست. فقط کسی که ولتاژ بانک یا نسبت زمان روشن را هم رسم کند آن را می‌بیند.»

**W8** i:13. Now: «راه اول برای کلیدها امن‌ترین است، ولی برای عصب نه.» Problem: «امن‌ترین» is a verdict (Ch 38: no «ایمن»), it is not shown, and it says between the lines that the other two are safe for nerves. Corrected: «راه اول به هیچ کلید سالمی نیاز ندارد، ولی گرادیان را از هر سه راه تندتر تغییر می‌دهد. در مدل بدن @sec-ch29 این پایین‌روی میدان الکتریکی را به ۱٫۷ برابر آستانه میانگین می‌رساند. پس سازنده باید بنویسد تقویت‌کننده در هر خرابی کدام راه را می‌رود، و هر سه راه باید با تونل خالی از انسان آزموده شود. این آزمون بی‌خطر بودن را ثابت نمی‌کند.»

**W9** i:28 and figure `map` («حفاظت مستقل»). Now: «لایه‌های حفاظت از هم مستقل‌اند». Problem: a promise, and the figure shows one arrow to the bridges: all layers act through the same gates (the fault found in Ch 38, W2). Corrected: «هر لایه حفاظت، یعنی مدار گیت، مقایسه‌گر، زنجیره توقف و نرم‌افزار، باید خرابی را بدون کمک لایه‌های دیگر تشخیص دهد. ولی همه آن‌ها سرانجام همان کلیدها را خاموش می‌کنند؛ پس کاملاً مستقل نیستند و هیچ‌کدام بی‌خطر بودن را تضمین نمی‌کند.» Figure: «حفاظت» with small line «جدا از کنترل جریان».

**W10** m:34, m:43, z:85. Now: «فاز خطا در ۱۰۰ میلی‌متر چقدر است؟» Problem: phase of the error; meant is the error of the phase. Corrected: «خطای فاز در ۱۰۰ میلی‌متری مرکز چقدر است؟»; m:43 «و خطای فاز … رادیان است»; z:85 «سطح تموج و خطای فاز یک‌هشتم می‌شوند».

**W11** h:12, h:13. Now: «$4\times2.62\times1201=12.6$ کیلووات»، «$0.0062\times1201^2=9.0$ کیلووات»، and 2.6 V in the text. Problem: the equalities are false as printed (12586 W; 8943 W, that is 8.9). Corrected: «$4\times2.62\times1201=12\,600$ وات، یعنی ۱۲٫۶ کیلووات»؛ «$0.00622\times1201^2=8970$ وات، یعنی ۹٫۰ کیلووات».

## MISLEADING

**M1 (safety)** i:40. Now: «هیچ‌کس نباید با تکیه بر زمان، چراغ یا این حساب در تقویت‌کننده را باز کند». Problem: (1) reads "nobody … relying on X", so with another ground one may; (2) «در تقویت‌کننده» reads "in the amplifier". Corrected: «**هیچ‌کس جز سرویس‌کاری که برای همان دستگاه آموزش دیده نباید محفظه تقویت‌کننده را باز کند یا به ترمینال‌های سیم‌پیچ نزدیک شود.** زمان گذشته، چراغ خاموش و حساب این فصل هیچ‌کدام خالی بودن خازن را نشان نمی‌دهد. قطع، قفل کردن، تخلیه و سنجش ولتاژ فقط با دستورکار سازنده و دو نفره انجام می‌شود. این فهرست کامل نیست.»

**M2 (safety)** i:36. Now: «رسیدن به ۵۰ ولت ۲۳۵ ثانیه طول می‌کشد.» Problem: a waiting time and a harmless voltage, three lines before the warning. Add directly: «نه ۲۳۵ ثانیه مدت انتظار است و نه ۵۰ ولت ولتاژ بی‌خطر.»

**M3 (safety)** i:15, i:24. Now: heading «هر خطا چقدر مهلت می‌دهد؟»؛ caption «زمانی که برای هر کدام هست»؛ i:26 «فقط ۱۰ میکروثانیه دوام دارد». Problem: «مهلت» is the deadline term (Ch 38); reads as time that may be used. Corrected heading: «هر خرابی در چه مدتی آسیب می‌زند؟» Caption: «چهار خرابی و مدتی که در این طرح تا آسیب یا جریان بیش از حد می‌گذرد. حفاظت باید بسیار زودتر عمل کند.» i:26: «سازنده آن را فقط تا ۱۰ میکروثانیه اتصال کوتاه آزموده است».

**M4 (safety)** i:32. Now: «با نرخ ۵۹ … به ۸۰ درصد آستانه میانگین می‌رسد». Problem: only for 0 to 45; for a full reversal the same model gives 95 per cent (calc), and Ch 29 prints 48 (and 59 for another coil and body). Add: «برای برگشت کامل از $-45$ به $+45$ همان نرخ ۹۵ درصد آستانه میانگین می‌دهد.»

**M5 (safety)** j:92. Now: «آزمون پذیرش | همین دو پالس …». Problem: read as acceptance of the machine. Corrected: «آزمون ولتاژ و جریان | همین دو پالس، با سیم‌پیچ و کابل واقعی و بدون انسان | پلاک این را نمی‌گوید؛ این آزمون ایمنی را نشان نمی‌دهد».

**M6** b:3, b:12, table b:14. Now: «خاموش، با جریان صفر», then «خاموش، ۴۰ میکروثانیه» with 8.8 to 11.2 A. Problem: the reader sees current through a switch that is off. The path comes only in b:31. Corrected, after b:12: «در ۴۰ میکروثانیه خاموش، جریان از خود کلید نمی‌گذرد؛ از مسیر دیگری با ولتاژ صفر می‌گذرد که پایین‌تر می‌بینیم.»

**M7** b:35 (key idea). Now: «کلید میان چند ولتاژ ثابت جابه‌جا می‌شود.» Problem: a switch does not move, and the bank voltage is just what is NOT constant in this chapter. Corrected: «پل، ولتاژ خروجی را میان $+V_b$، صفر و $-V_b$ عوض می‌کند. نسبت زمان روشن، میانگین این ولتاژ را تعیین می‌کند. جریان سیم‌پیچ هموار می‌ماند، چون در زمان کوتاه فقط کمی تغییر می‌کند.»

**M8** e:55 (key idea). Now: «بهره بیش از یک حد معین نوسان می‌سازد.» Problem: the table shows that $g=0.5$ also oscillates, but dies out. Corrected: «بازخورد بر پایه خطای یک گام پیش عمل می‌کند. اگر تصحیح هر گام بخش کوچکی از خطا باشد، خطا به صفر می‌رسد. با تأخیر ثابت، بهره بیشتر نخست نوسانی میرا می‌سازد و بیش از یک حد معین، نوسانی که بزرگ‌تر می‌شود.»

**M9** g:14. Now: «دو پالس یکسان بیشتر آن را حذف می‌کنند». Problem: in this chapter «دو پالس یکسان» are the pulses of the opening, whose areas ADD. Meant is a pair on the two sides of a refocusing pulse. Corrected: «اگر دو پالس یکسان در دو طرف یک پالس بازکانونی باشند، بیشتر این خطا حذف می‌شود، ولی نه همه آن: …».

**M10** f:30. Now: «جریان سنجیده را با جریان خواسته ۱۶ میکروثانیه پیش مقایسه کند». Two readings (compare earlier / earlier value). Corrected: «جریان سنجیده را با مقداری مقایسه کند که جریان خواسته ۱۶ میکروثانیه پیش‌تر داشت. … وگرنه در پایان بالاروی فراجهش می‌سازد.»

**M11** d:43. Now: «این خطا ثابت است و باید در تنظیم دستگاه کم شود.» «کم شود»: reduced or subtracted? And 200 is not compared with the limit 59. Corrected: «… ۲۰۰ میکروآمپرثانیه می‌شود، بیش از سه برابر حد. چون این خطا ثابت است، آن را هنگام تنظیم دستگاه می‌سنجند و از عدد حسگر کم می‌کنند.»

**M12** g:3. Now: «آمپرسنج شبیه‌سازی خطایی کمتر از ۰٫۱ درصد نشان می‌دهد.» An ammeter shows no error; per cent of what? Corrected: «در شبیه‌سازی، جریان در بخش ثابت کمتر از ۰٫۱ درصد با جریان خواسته اختلاف دارد.»

**M13** g:12. Now: «۳٫۸۹ درصد با ثابت زمانی ۱۰۵ میلی‌ثانیه، $-2.43$ درصد با ۵۸». Per cent of what; 58 what? Corrected: «دامنه این جمله‌ها، نسبت به تغییر گرادیان، چنین است: ۳٫۸۹ درصد با ثابت زمانی ۱۰۵ میلی‌ثانیه، $-2.43$ درصد با ثابت زمانی ۵۸ میلی‌ثانیه، و چند جمله کوچک‌تر.»

**M14** g:30. Now: «قاعده‌ای که ۱۰ تا ۲۰ درصد … کنار می‌گذارد، … ده برابر نیاز است». Whose rule, and 24 V of 2173 is 1.1 per cent, so 9 to 18 times (calc). Corrected: «گاهی ۱۰ تا ۲۰ درصد ولتاژ را برای پیش‌تأکید کنار می‌گذارند. این سیم‌پیچ‌ها فقط حدود ۱ درصد می‌خواهند، چون پوشش فعال دارند.»

**M15** j:50. Now: «کیلووات در میلی‌ثانیه ژول می‌دهد». Read "per millisecond" (known trap). Corrected: «در این جمع، حاصل‌ضرب کیلووات در میلی‌ثانیه بر حسب ژول است.»

**M16** h:31. Now: «این مقایسه ۲۱ برابری». 21 was never printed. Corrected: «انرژی کلیدزنی ماژول سیلیسیم در این مقایسه ۲۱ برابر است (۱۴۷۰ در برابر ۷۰ میلی‌ژول). این نسبت را نباید به همه تقویت‌کننده‌ها تعمیم داد.»

**M17** k:19 to k:23, k:31. «نوفه» for harmonics at fixed frequencies; «گرما تصمیم می‌گیرد»، «نوفه تصمیم می‌گیرد»، «گرما، تقویت‌کننده خطی را کنار می‌گذارد». Corrected heading: «هارمونیک‌های کلیدزنی و گیرنده». k:23: «در دستگاه رومیزی گرما کم است و **خط‌های ناخواسته** در سیگنال، که از کلیدزنی می‌آیند، انتخاب را تعیین می‌کنند.» Key idea: «در طرح ۳ تسلا تقویت‌کننده خطی به دلیل گرما کنار گذاشته می‌شود. …»

**M18** k:38, z:81. Now: «کدام خطا سیم‌پیچ رومیزی را زودتر از ترانزیستور به خطر می‌اندازد؟» answer «جریان گیرکرده: ۷۲ وات». Problem: with the stuck current the transistor has 351 W (k:11); nothing shows which fails first. Corrected: «کدام خرابی گرمای سیم‌پیچ رومیزی را از حد میانگین آن بیشتر می‌کند؟» Answer: «(۳) اگر جریان روی ۱۴٫۱ آمپر بماند، سیم‌پیچ ۷۲ وات می‌گیرد، ۲۰ برابر حد میانگین ۳٫۶ وات.»

**M19** m:6. Now: «محوری با کابل ۲۵۰ میکروهانری و ۶۰ میلی‌اهم دارد». Read: the cable has 250 µH. And «پایین می‌آید» has no duration, though 77.4 J needs it. Corrected: «سیم‌پیچ یک محور و کابل آن روی هم ۲۵۰ میکروهانری و ۶۰ میلی‌اهم دارند. جریان در ۰٫۲ میلی‌ثانیه به ۸۰۰ آمپر می‌رسد، ۵ میلی‌ثانیه می‌ماند، در ۰٫۲ میلی‌ثانیه به صفر می‌رسد و بی‌درنگ دوباره بالا می‌رود.»

**M20** z:170. Now: «وقفه کلیدزنی، تموج، … در آن نیست. القاوری سیم‌پیچ در آن به بسامد وابسته نیست.» Read as a finding about the coil. Corrected: «… در نظر گرفته نشده است. تغییر القاوری سیم‌پیچ با بسامد هم در مدل نیامده است.»

**M21** «عقب‌ماندگی» (f:17, j:58, j:77, z:98 for a current in ampere; e:43 for a phase), «عقب می‌ماند». Two meanings; the word is also used for mental retardation (cf. «عقب‌افتاده», Ch 36). Corrected: current «**کمبود جریان**» (header «کمبود جریان در بالاروی، آمپر»; main:5 «جریان در میانه راه تا ۱۵۸ آمپر کمتر از جریان خواسته است»); phase: «تأخیر $T_d$ به اندازه $\omega_cT_d$ تأخیر فاز می‌افزاید.»

## UNCLEAR

**U1** a:3 against main:5, j:22. 2170 V and 2180 V for the same moment, no word why. Main:5 add: «۲۱۸۰ ولت: ۲۱۷۳ برای سیم‌پیچ و ۷ برای کلیدها».
**U2** «دفتر» (a:31, j:9, j:20 caption, z:23): nickname. → «**موازنه انرژی** یک پالس چنین است»؛ caption «موازنه انرژی بانک ۳٫۵ میلی‌فارادی»؛ z:23 «موازنه انرژی بانک را تا پایان آخرین بالاروی حساب کنید».
**U3** «می‌بیند» for devices: headings d:1, g:10; c:33, c:49, i:7. → d:1 «چه خطایی در جریان، تصویر را خراب می‌کند؟»؛ g:10 «آنچه حسگر جریان نمی‌سنجد»؛ c:33 «ولتاژ هر کلید فقط $1/N$ ولتاژ کل است»؛ c:49 «آیا این تموج در تصویر دیده می‌شود؟»؛ i:7 «ولتاژ سیم‌پیچ اکنون برابر ولتاژ بانک، با علامت منفی، است».
**U4** Headings that do not name their subject: b:1 → «کلیدزنی: ساختن ولتاژ میانگین با کلید روشن و خاموش»؛ b:25 → «ولتاژ مثبت، صفر و منفی با پل کامل»؛ e:1 → «حلقه کنترل جریان: چرا بهره بیشتر همیشه بهتر نیست؟»؛ e:5 «حلقه‌ای با خبر کهنه» → «بازخورد با یک گام تأخیر» (e:20 «خبر» → «خطای گام پیش»)؛ e:39 «همین حرف با فاز» → «تأخیر و حاشیه فاز»؛ f:15 → «خطای باقی‌مانده با پیش‌خور»؛ f:32 → «حاشیه ولتاژ»؛ i:1 → «خرابی‌ها و مسیر انرژی سیم‌پیچ».
**U5** c:9 to c:13. «پشت سر هم جمع می‌شود» reads "one after the other"; in way 1 the two half bridges change in OPPOSITE sense. → «دو نیم‌پل در یک لحظه و در جهت مخالف عوض می‌شوند.»؛ «دو پل سری‌اند و ولتاژهای خروجی آن‌ها جمع می‌شود». Bold «کلیدزنی نوبتی» stands only at way 3, though way 2 is also «به نوبت»: add «در هر دو راه دوم و سوم».
**U6** c:39 (key idea). «پله را کوچک‌تر و تندتر می‌کنند» (a faster step = steeper edge). → «پله را کوچک‌تر و تعداد پله‌ها در ثانیه را بیشتر می‌کنند، بی‌آنکه بسامد کلیدزنی هیچ کلیدی بیشتر شود».
**U7** b:31. The English prints «(blanking time (switching))» with two brackets; the reader will meet "dead time" in every other book. → «**وقفه کلیدزنی** ([blanking time]{.ltr}؛ در کتاب‌های الکترونیک قدرت [dead time]{.ltr})»، and one sentence: «این با زمان مرده گیرنده (@sec-ch35) فرق دارد.» b:27 «هر دو کلید یک ستون» → «دو کلید هر ستون».
**U8** d:26, z:14. «مساحت دور از میانگین» cannot be understood. → «سطح خطا در هر دوره کم و زیاد می‌شود. بیشترین فاصله آن از مقدار میانگین خود، برای موج مثلثی، $\Delta I/(16f)$ است.»
**U9** d:24, d:33. «خطای کند، ۰٫۲ میلی‌ثانیه» («کند» also reads as the verb). → heading «تموج و خطای ماندگار»؛ row «خطای ثابت، به مدت ۰٫۲ میلی‌ثانیه».
**U10** e:41. «سیم‌پیچ ولتاژ را جمع می‌زند تا جریان بسازد؛ موج سینوسی با این جمع ۹۰ درجه عقب می‌افتد.» → «جریان سیم‌پیچ با انتگرال ولتاژ متناسب است. پس اگر ولتاژ سینوسی باشد، فاز جریان ۹۰ درجه دیرتر از فاز ولتاژ است.»
**U11** e:65. «زمان این حلقه» → «ثابت زمانی این حلقه، $1/\omega_c$، حدود ۲۳ میکروثانیه است».
**U12** f:11. «بدون پیش‌خور و بدون آن» (without what?). → «بدون پیش‌خور و بدون جمله انتگرالی، جریان بخش ثابت ۸ آمپر کمتر از مقدار خواسته می‌ماند، چون …».
**U13** f:17 to f:22. «اشتباه یا نبود»، «بی‌خبر»، «سنجیده‌شده»، «کم‌آمده» (also g:20, g:22). → header «وضعیت»؛ «ولتاژ بانک ۱۰ درصد کمتر، بدون سنجش»؛ «ولتاژ بانک ۱۰ درصد کمتر، با سنجش»؛ «کمبود ولتاژ، ولت»؛ g:22 «کمبود گرادیان پس از ۱ میلی‌ثانیه، درصد مقدار خواسته».
**U14** Indefinite «سیم‌پیچی» reads "winding": b:7, j:112, m:34, z:28, z:56. → «یک سیم‌پیچ …»؛ j:112 «… همین برگه را برای سیم‌پیچ دستگاه رومیزی، با انرژی ۴۴ میلی‌ژول، می‌نویسد».
**U15** i:9, i:22, i:26, i:36. «دو کلید هم‌ردیف» → «دو کلید بالا یا دو کلید پایین»؛ «یک درصد مانده» → «یک درصد جریان مانده»؛ «ایستادن آب» → «قطع جریان آب»؛ «جریان‌سنج آب» (beside current) → «دبی‌سنج»؛ «کلید … می‌شکند» → «کلید بسیار پیش از آن آسیب می‌بیند»؛ «**نخورده** بود» → «به دستی جهید که با آن تماس نداشت».
**U16** «آمپرسنج» (f:34, f:50, g:3, j:22) and «حسگر جریان» for one part. → «حسگر جریان».
**U17** k:21. «۱۴۴ دسی‌بل کمتر» compares an amplitude with an rms value (calc: 147 from the printed 1.7 V; 144 with its rms). → «این نوفه ۱۴۴ دسی‌بل کمتر از مقدار مؤثر آن هارمونیک است، یعنی حدود یک‌شانزده‌میلیونیم ولتاژ آن.»
**U18** Words left out: j:87 «بالاتر از نیاز، برای افت» → «بیشتر از ولتاژ لازم، چون بانک افت می‌کند»؛ j:69 «در یک طرح سازنده» → «در طرح یکی از سازندگان»؛ z:60 «$R=0.128$ اهم داغ» → «$R=0.128$ اهم با مس داغ»؛ k:9 header «کار» → «حالت»؛ «نرخ ۲۰۰» without its unit: once per lesson «نرخ ۲۰۰ تسلا بر متر در ثانیه».

## WISH

**S1** «بس است» (5) and «کافی است» (12): one word, «کافی است».
**S2** g:34 «گروهی … به دست آوردند» → «پژوهشگران …» («گروه» is the team of the book); say 0.2 per cent of what.
**S3** g:36 «این بخش را نه تقویت‌کننده همان محور، که مرکز بسامد گیرنده و سیم‌پیچ‌های شیم تصحیح می‌کنند» → «این بخش را با تغییر بسامد مرکزی گیرنده و با سیم‌پیچ‌های شیم تصحیح می‌کنند، نه با تقویت‌کننده همان محور.»

## Glossary

Change:
- **gradient power amplifier**: «منبع جریان پرتوانی که سیم‌پیچ گرادیان را می‌راند» → «تقویت‌کننده‌ای که جریان یک محور سیم‌پیچ گرادیان را مطابق فرمان کنسول کنترل می‌کند.»
- **duty cycle**: → «نسبت مدت روشن بودن به کل زمان: برای فرستنده در یک توالی، یا برای کلید در یک دوره کلیدزنی. با نسبت توان میانگین به توان قله یکی نیست.»
- **voltage headroom**: «بیش از نیاز سیم‌پیچ» → «اختلاف ولتاژ بانک در یک لحظه با ولتاژی که سیم‌پیچ، کابل و کلیدها در همان لحظه می‌خواهند.»
- **pulse-width modulation**: «ولتاژ دلخواه» → «ولتاژ مطلوب» (also b:23; «دلخواه» = arbitrary).
- **interleaving**: «تموج‌ها کوچک‌تر و تندتر شوند» → «جابه‌جا کردن زمان کلیدزنی نیم‌پل‌ها یا پل‌ها نسبت به هم، تا پله ولتاژ خروجی کوچک‌تر و بسامد آن بیشتر شود.»
- **blanking time (switching)**: add «در متن‌های انگلیسی بیشتر dead time نامیده می‌شود؛ با زمان مرده گیرنده فرق دارد.»
- **feedback**: → «تعیین فرمان از روی اختلاف خروجی سنجیده‌شده با خروجی خواسته‌شده.»

No new rows are needed: «بالاروی», «بخش ثابت», «فراجهش», «قطع خودکار», «کارایی گرادیان» exist.

## Print (numbers of the image files)

- p10, p11, p20, p22: the page ends one third to one half empty, because a figure or table moved to the next page; on p10 and p22 the sentence «… چنین است:» stands without its table.
- p18 to p19: the figure of the loop separates «بسامد گذر آن ۷ کیلوهرتز است» from «در طرح، $K=…$».
- p25: the equation for the switching loss stands alone at the top, its sentence is on p24.
- p27: the table of faults has two-line cells without space between rows; the rows run together. Add thin rules or space.
- p38 to p39: the data table is split over two pages; «12» (figure 12) and «ولت» stand alone on a line.
- p37, answer 9: three formulas in the running text stretch the lines badly: set them as displays. Derivation 1, step 1: the first line is stretched over the whole width.
- p37, answer 4: Persian and Latin digits mixed in one list: set all six in `$…$`.
- p14: the upper row of plots has no label on the time axis.
- z:21: the caption has no full stop.
- Signs of negative numbers and the order in mixed lines are correct everywhere else.

## New recurring faults for all writers

1. A remedy for the MACHINE (a slower ramp) offered in the same paragraph as the limit of the PERSON is read as the safe value for people: print what the body model gives for the remedy too.
2. A text below a figure gives crossing points for another current than the figure.
3. Current, voltage and energy are not each other: a current "is" no energy, a voltage "stores" nothing.
4. «خالی کردن» of a capacitor only when it is empty. A discharge time is followed at once by "this is no waiting time".
5. «در» for "door" beside a noun reads "in".
6. Before a chapter coins a word for a part of a pulse, look up the word of chapter 15.
7. «کم شود» in a text on corrections: subtracted or reduced?
8. A key idea with "small … is worse than large …" is tested against every row of the table above it.

## For `picture-words.yml`

«بخش تخت» → بخش ثابت؛ «خبر کهنه» → خطای گام پیش؛ «دفتر (?:بانک|یک پالس|انرژی)» → موازنه انرژی؛ «عقب‌ماندگی» → کمبود جریان / تأخیر فاز؛ «کم‌آمده» → کمبود …؛ «کلید تندتر» → بسامد کلیدزنی بیشتر؛ «ولتاژ را می‌بیند» → ولتاژ آن برابر است با؛ «گرما تصمیم می‌گیرد» → گرما انتخاب را تعیین می‌کند؛ «خیز (?:اول|دوم|آرام)» → بالاروی. Run each on the whole book first; «خیز» is a term (deflection) in 53.

## Not checked

The sources (no web): whether the data sheets, the abstracts and the two safety pages say what the text says. The simulation itself; from its outputs only the values marked (calc) and those compared with `companion/ch31/expected/`. The web edition. The ratio 1.3 for 140 T/m/s comes from the printed threshold formula of Ch 29 and 8.76 V/m at 200 T/m/s; the expert should confirm it with the program.
