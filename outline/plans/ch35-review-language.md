# Chapter 35, language review

Counts: WRONG 10, MISLEADING 24, UNCLEAR 17, WISH 4 (55 rows). Read: every sentence, the 12 `.tex` files, the print (contact sheets of all pages; pages 7, 10, 17, 18, 24, 29, 30, 31, 38 at full size).
Place = letter of the file in `chapters/35/` and line (`i:27` = `_35-i-reflect.qmd`, line 27; `m` = main file; `z` = closing).
Numbers in the corrections: recalculated by hand where marked (calc); all others are the chapter's own.

The corrected texts already use the terms proposed below: blanking = «قطع بهره», trip = «قطع خودکار», coil number = «بازده فرستادن».

## WRONG

**W1** i:27. Now: «سیم‌پیچ قطع ممکن است ۰٫۵۰ دیده شود و از این آستانه بگذرد.» Problem: 0.50 is BELOW the threshold 0.6; «از آستانه بگذرد» says that it is above, so that the protection acts. The meaning is the opposite: the fault is missed. Corrected: «اگر کابل ۲ دسی‌بل اتلاف داشته باشد، کوپلر برای سیم‌پیچ قطع ممکن است فقط ۰٫۵۰ نشان دهد. این عدد از آستانه کمتر است و قطع خودکار عمل نمی‌کند: کابل پراتلاف خرابی را پنهان می‌کند.»

**W2** d:47 (key idea). Now: «زمان مرده را کندترین گام تعیین می‌کند.» Problem: line d:37 ADDS the steps (0.8 + 9.7 = 11; + 25 = 36). The slowest step alone gives 9.7 or 25. Corrected: «گام‌هایی که باید پشت سر هم انجام شوند، زمانشان جمع می‌شود؛ گام‌های هم‌زمان نه. در بسامد زیاد نوسان سیم‌پیچ زود میرا می‌شود و بیشتر زمان مرده به دیود و تقویت‌کننده مربوط است؛ در بسامد کم، به نوسان خود سیم‌پیچ.»

**W3** d:26. Now: «۲۹ دسی‌بل فاصله کمتر چیزی را عوض نمی‌کند، چون دسی‌بل لگاریتم است.» Problem: 29 dB is 23 µs of the bench machine (calc: 7.0 × 29/8.69); self-test 1 below asks for exactly such an effect (20 dB = 16 µs). Corrected: «اختلاف توان و نوفه در دستگاه رومیزی ۲۹ دسی‌بل کمتر است، ولی این فقط ۲۳ میکروثانیه از زمان کم می‌کند؛ ثابت زمانی ۴۸ برابر بلندتر اثر بسیار بزرگ‌تری دارد.»

**W4** j:49. Now: «پس از پالس، نوسان سیم‌پیچ در کمتر از یک میکروثانیه از حد آسیب پایین‌تر می‌رود». Problem: true only with a patient (0.8); d:32 gives 2.0 µs for the empty coil. The answer to the opening question lost its condition, and also «در محاسبه» for the half milliwatt (z:7 has it; a:65 says that real switches reached 19 to 46 dB). Corrected: «هنگام پالس، دو خط ربع‌موج و دو دیود روشن، در محاسبه، ۶ کیلووات را به نیم میلی‌وات می‌رسانند؛ مقدار کلید ساخته‌شده را باید اندازه گرفت. پس از پالس، توان نوسان سیم‌پیچ در ۰٫۸ میکروثانیه با بیمار، یا ۲٫۰ میکروثانیه با سیم‌پیچ خالی، از حد آسیب کمتر می‌شود. سپس بار دیودها بیرون کشیده و بهره تقویت‌کننده قطع می‌شود و همان دو خط سیگنال را می‌گذرانند.»

**W5** a:7. Now: «درگاه سیم‌پیچ ۵۰ اهمی است و ۵۹۷۰ وات می‌گیرد.» Problem: 5970 W is half of 11.9 kW, the power at the AMPLIFIER. The coil port gets 4.7 to 4.8 kW: d:19 prints 66.8 dBm = 4.8 kW (calc) «در سیم‌پیچ». Two powers for one port in one chapter; z:154 admits it only at the end. Corrected: «در خروجی تقویت‌کننده، توان قله برای هر درگاه ۵۹۷۰ وات است. کابل ۱ دسی‌بل اتلاف دارد و به سیم‌پیچ حدود ۴۷۵۰ وات می‌رسد؛ ولی کلید را برای همان ۵۹۷۰ وات حساب می‌کنیم تا حاشیه‌ای بماند.» Also m:5: «از هر یک از دو درگاه … می‌گذرد» → «تقویت‌کننده به هر یک از دو درگاه حدود ۶ کیلووات می‌فرستد».

**W6** i:48. Now: «در هر سطر حالت امن یکی است: تقویت‌کننده خاموش، دیودهای حفاظت در حالت فرستادن.» Problem: false for the first row of the table above it, where the diode current itself is missing, so the diodes cannot be put into the transmit state. «امن» is a promise. Corrected: «در همه سطرها نخست بهره تقویت‌کننده قطع می‌شود. دیودهای حفاظت، اگر جریان مستقیم آن‌ها برقرار است، تا پایان نوسان سیم‌پیچ روشن می‌مانند: اگر هم‌زمان با خطا خاموش شوند، توانی که هنوز در سیم‌پیچ و کابل است به پیش‌تقویت‌کننده می‌رسد. این جدول کامل نیست و کار کردن این مدار را تضمین نمی‌کند.»

**W7** f:36. Now: «گرما در نیمه توان بیشتر از توان کامل است. تقویت‌کننده‌ای که بزرگ‌تر از نیاز ساخته شده بیشتر گرم می‌شود». Problem: (1) compares heat with power; (2) the table's own first row (100 W: 492 W) shows that a transistor far below its maximum makes LESS heat; what grows is the heat for the same useful output. Corrected: «گرمای ترانزیستور در ۱۰۰۰ وات خروجی، ۸۸۹ وات، بیشتر از گرمای آن در ۲۰۰۰ وات خروجی، ۷۴۳ وات، است. پس تقویت‌کننده‌ای که بزرگ‌تر از نیاز ساخته شده، برای همان توان خروجی در مجموع گرمای بیشتری می‌سازد.»

**W8** g:41. Now: «حدود یک‌هشتم آنچه درون برش هست از بیرون آن می‌آید: از بافتی که در تصویر دیده نمی‌شود، ولی مغناطش برش‌های همسایه را مصرف کرده است.» Problem: says that an eighth of what is inside comes from outside; then that tissue consumes magnetization. The tissue is not "not seen": its signal is added to this image. Corrected: «مجموع مغناطش عرضی بیرون از برش، حدود یک‌هشتم مجموع آن درون برش است. سیگنال این بافت، که نباید در تصویر سهمی داشته باشد، به سیگنال برش افزوده می‌شود. مغناطش طولی همان بافت هم، که برای برش همسایه لازم است، کم شده است.»

**W9** f:47 with glossary «ترکیب‌کننده توان». Now: «ترکیب‌کننده ولتاژها را جمع می‌کند، نه توان‌ها را.» Problem: six lines above, the text multiplies the power by 6, and the glossary says «توان چند تقویت‌کننده … را جمع می‌کند». With all modules working the powers do add. And «توان به توان دوم آن» uses «توان» twice. Corrected: «وقتی همه ماژول‌ها یکسان و هم‌فازند، توان‌ها جمع می‌شوند. ولی ترکیب‌کننده در اصل دامنه‌ها را جمع می‌کند. اگر یکی از $n$ ماژول خاموش شود، دامنه خروجی $(n-1)/n$ برابر می‌شود و توان خروجی با مربع همین نسبت تغییر می‌کند:»

**W10** figure `ch35-coupler`, caption i:25. Now: dot «با بدن: ۰٫۰۵»; caption «مقدار درست در محل تقویت‌کننده … پس از ۱ دسی‌بل کابل». Problem: the other two dots contain the cable (0.43 → 0.34; 1 → 0.79), this one does not: 0.05 × 0.79 = 0.04, band 0 to 0.14 (calc). Corrected: draw 0.04 and the band to 0.14, label «با بدن: ۰٫۰۴». Caption: «نقطه: دامنه ضریب بازتاب در محل تقویت‌کننده، پس از دو بار عبور از کابل ۱ دسی‌بلی. نوار: آنچه کوپلری با جهت‌مندی ۲۰ دسی‌بل ممکن است نشان دهد. آستانه میان نوار سیم‌پیچ خالی و نوار سیم‌پیچ قطع است.»

## MISLEADING

**M1** Which power is meant? «قله» is never defined for power: m:30 defines it only for voltage and current. A reader can take the instantaneous maximum (twice as large). Put at m:30: «**توان قله** در این فصل میانگین توان روی یک دوره موج رادیویی است، در لحظه‌ای که دامنه پالس بیشترین مقدار را دارد. **توان میانگین** روی کل زمان پروتکل، با فاصله‌های بی‌پالس، حساب می‌شود. هر جا جز این نوشته نشده باشد، توان در خروجی تقویت‌کننده است.»

**M2** Per cent of which peak: b:24 «میانگین پروتکل فقط ۱٫۵ درصد قله است»; h:26 «۰٫۷ درصد»; j:53 «کمتر از ۱ درصد آن». Same 176 W, two bases (11.9 and 24 kW) (calc). b:24 corrected: «ولی توان میانگین پروتکل، ۱۷۶ وات برای هر دو درگاه، فقط ۱٫۵ درصد توان قله ۱۱٫۹ کیلووات است؛ پس گرمای میانگین دیود ۰٫۵ وات می‌شود.» h:26: «ولی توان میانگین در خروجی تقویت‌کننده، هر دو درگاه با هم، ۱۷۶ وات است: ۰٫۷ درصد توان قله ۲۴ کیلووات که تقویت‌کننده می‌تواند بدهد.»

**M3** h:28. «۱۸۵ وات توان رادیویی ماژول‌ها» beside 176 W looks like an error. Corrected: «دوازده ماژول به طور میانگین ۱۸۵ وات توان رادیویی می‌دهند، که پس از اتلاف ترکیب‌کننده ۱۷۶ وات آن به خروجی می‌رسد. برای این کار ۱٫۳ کیلووات از تغذیه گرفته و ۱۱۶۰ وات گرما ساخته می‌شود.»

**M4** h:18. «پالس برش از هر کدام ۶۷۵ وات می‌خواهد» — peak or mean? Corrected: «توان قله پالس برش برای هر ماژول ۶۷۵ وات است.»

**M5** g:3. Now the slice pulse works at «همان ۲۰۹۰ وات هر ترانزیستور»; h:18, j:32 and z:74 give 675 W for the same pulse. The reader cannot know that this is another amplifier. The 2090 W belong to the 12 kW amplifier with a coil at 0.8 of the design value (12.1 kW, table j; calc: 2.1 kW for each of six modules). Corrected, after the quotation: «فرض کنید تقویت‌کننده همان ۱۲ کیلووات نخستین هادی باشد و بازده فرستادن سیم‌پیچ ۲۰ درصد کمتر از طرح؛ آنگاه هر یک از شش ترانزیستور در قله این پالس ۲۰۹۰ وات می‌دهد.» (The expert should confirm that this is the intended case.)

**M6** Opening box m:21. (1) «کسی که … آموزش ندیده است نباید … باز کند یا بیازماید» is read backwards: a trained person may, with this chapter. (2) «بدون تماس کامل» is unclear. (3) «سیم‌پیچی که انسانی در آن است» leaves out a coil lying ON a person. (4) It does not say that the list is incomplete. Corrected, heading: «این فصل دستور ساخت نیست: خطر سوختگی و برق‌گرفتگی مرگبار». Text: «خروجی تقویت‌کننده کیلوواتی حتی بدون تماس مستقیم می‌سوزاند. بخش تغذیه آن به ولتاژ کشنده شبکه برق وصل است و خازن‌های آن پس از قطع برق ممکن است هنوز بیش از هزار ژول انرژی داشته باشند. **هیچ‌کس نباید بر پایه این فصل چنین دستگاهی را بسازد، باز کند یا بیازماید؛ این کار آموزش، ابزار و دستورکار جداگانه می‌خواهد.** هیچ مدار دست‌سازی نباید به دستگاه بیمارستان، یا به سیم‌پیچی که روی بدن انسان یا دور آن است، وصل شود. این فهرست همه خطرها را در بر ندارد.»

**M7** h:38. «یک ابزار فلزی که دو سر چنین خازنی را به هم وصل کند در لحظه‌ای ذوب می‌شود و می‌سوزاند» describes and can be read as how to discharge it. Corrected: «این انرژی پس از قطع برق هم می‌ماند. هیچ‌کس نباید دو سر چنین خازنی را با ابزار به هم وصل کند: فلز ذوب و پرتاب می‌شود. خاموش بودن دستگاه نشانه خالی بودن خازن نیست.»

**M8** i:36, «پس حفاظت باید در کمتر از ۱۰۰ میکروثانیه عمل کند», key idea i:54, table j:45. Read as: under 100 µs the transistor is safe. The voltage damage (i:33) comes in under 1 µs, and the test holds for one part, up to 2000 W. Add at i:36: «این آزمون فقط نشان می‌دهد که همین قطعه، در ۲۰۰۰ وات و با پالس‌های ۱۰۰ میکروثانیه‌ای، سالم مانده است. در برابر جهش ولتاژ، که در کمتر از یک میکروثانیه پیدا می‌شود، قطع خودکار دیر می‌رسد؛ خود ترانزیستور باید آن را تاب بیاورد.» Key idea: «حفاظت ترانزیستور باید در خود تقویت‌کننده باشد و زودتر از مدتی عمل کند که سازنده برای همان قطعه آزموده است؛ در این مثال ۱۰۰ میکروثانیه.»

**M9** i:27 (end), «با آزمون بار باز و بار کوتاه در توان کم، تعیین کرد» and z:95, «با اسیلوسکوپ بررسی کنید … این کار سرویس‌کار آموزش‌دیده است»: instructions for live work, the condition comes last or not at all. i:27: «… آستانه را سازنده یا سرویس‌کار آموزش‌دیده، با کابل خود دستگاه و در توان کم، تعیین می‌کند.» z:95: «آزمون پیشنهادی، که فقط سرویس‌کار آموزش‌دیده باید انجام دهد: فرمان قطع بهره در ورودی تقویت‌کننده ثبت شود؛ سپس، با تقویت‌کننده خاموش، جریان دیودهای سیم‌پیچ تنه.»

**M10** b:38. «تا تله باز نشده، حلقه نمی‌شنود؛ و تا تله بسته نشده، پالس نباید آغاز شود، چون حلقه تنظیم‌مانده بیمار را می‌سوزاند.» Open/closed can be read both ways for a trap (its diode conducts, the loop is interrupted); «می‌سوزاند» is stated as certain. Corrected: «تا دیود تله خاموش نشده، حلقه نمی‌تواند سیگنال را بگیرد. و تا دیود تله روشن نشده، پالس نباید آغاز شود، چون حلقه‌ای که در تشدید مانده می‌تواند بیمار را بسوزاند.» The same at d:32 «دیودها **نباید** باز شوند», d:54, l:26: in the whole chapter diodes are «روشن» or «خاموش», never «باز».

**M11** b:18. «قاعده ۱٫۵ برابر، جریان را با جریان می‌سنجد؛ چیزی که باید سنجید بار با بار است. در بسامد کم، نیم دوره بلندتر و این بار بیشتر است». «بار با بار» and «این بار» ("this time") are garden paths. Corrected: «قاعده ۱٫۵ برابر دو جریان را با هم مقایسه می‌کند، ولی باید دو بار الکتریکی را مقایسه کرد: بار ذخیره‌شده را با باری که موج در هر نیم دوره جابه‌جا می‌کند. در بسامد کم، نیم دوره طولانی‌تر است و موج بار الکتریکی بیشتری جابه‌جا می‌کند: …» In this chapter «بار» is charge, load (d:24 «یک درگاه با بار», i:7 «بار نادرست», z:107) and "times": write «بار الکتریکی» at the first use in each lesson, and «با بیمار» at d:24.

**M12** «عدد سیم‌پیچ» (j:18, 20, 30, 58; z:96; axis of `ch35-size` «میدان سیم‌پیچ برای جذر هر وات») is a nickname; Ch 33 taught **بازده فرستادن** (transmit efficiency). Corrected, j:7: «این عدد **بازده فرستادن** سیم‌پیچ است (@sec-ch33-f-power): ۰٫۱۵۴ میکروتسلا بر ریشه وات. روی سیم‌پیچ دیگری با همین قطر و با یک فانتوم اندازه‌گیری شده است.» Caption j:18: «توان قله لازم برای چند مقدار بازده فرستادن سیم‌پیچ، در خروجی تقویت‌کننده، مجموع دو درگاه، با ۱ دسی‌بل کابل.» Axis: «بازده فرستادن سیم‌پیچ». Then «بازده» alone means the transistor: write «بازده ترانزیستور» in j:32.

**M13** j:53 (key idea). «با بدترین مقدار پذیرفتنی سیم‌پیچ … توان با توان دوم خطای سیم‌پیچ بالا می‌رود.» Power does not go with the square of the error, but with the inverse square of the efficiency. Corrected: «توان تقویت‌کننده را با کمترین مقداری از بازده فرستادن تعیین می‌کنند که انتظار می‌رود، نه با بهترین برآورد آن؛ چون توان لازم با مربع بازده فرستادن نسبت وارون دارد. در این طرح: ۲۴ کیلووات توان قله در خروجی تقویت‌کننده، مجموع دو درگاه. توان میانگین پروتکل @sec-ch14 کمتر از ۱ درصد آن است.»

**M14** j:30. «پالسی ۱٫۵ برابر بلندتر، قله‌ای ۱٫۵ برابر کوچک‌تر و توانی ۲٫۲۵ برابر کمتر»: «بلند» of a pulse is read as height (rule after Ch 33), and «N برابر کمتر» is no operation. Corrected: «اگر مدت پالس ۱٫۵ برابر شود، برای همان زاویه قله به دوسوم و توان قله به ۴۴ درصد می‌رسد.» Also i:42 and z:96 «بلندتر» → «طولانی‌تر».

**M15** j:20. «کافی است عدد سیم‌پیچ ۲۰ درصد کمتر باشد تا خود پالس برش هم به قله نرسد»: «کافی است … تا …» reads as a way to reach a goal. «همین طرف را سنگین می‌کند» is a picture. Corrected: «اگر بازده فرستادن فقط ۲۰ درصد کمتر از طرح باشد، تقویت‌کننده ۱۲ کیلوواتی حتی برای قله پالس برش هم کافی نیست. سه عامل دیگر هم توان لازم را زیاد یا توان موجود را کم می‌کنند: …»

**M16** j:28. «۲۴ از هر دو کمتر است، چون هدف ما ۱۵ میکروتسلاست؛ برای ۲۴ میکروتسلا …»: 24 kW and 24 µT side by side without a unit. Corrected: «۲۴ کیلووات از هر دو کمتر است، چون هدف ما ۱۵ میکروتسلاست؛ اگر هدف ۲۴ میکروتسلا بود، با بازده فرستادن طرح، ۳۰٫۶ کیلووات لازم می‌شد.»

**M17** «لبه» has two meanings: g:24 «لبه‌های منفی پالس … برش در کجا تغییر می‌کند: در وسط، در لبه‌ها»; c:28, 35, 45; g:29, 43; z:70, 97. The edge of the slice keeps «لبه». For the pulse, Ch 4 has «گلبرگ کناری». Corrected, c:28: «پالس برش @sec-ch14 در دو سوی قله اصلی دو **گلبرگ کناری** با ولتاژ منفی دارد: دامنه آن‌ها ۱۲٫۶ درصد قله، یعنی ۰٫۶۵ ولت است.» Then «گلبرگ‌ها» everywhere.

**M18** e:45 (key idea). «نوفه‌ای حدود دو میلیارد برابر نوفه سیم‌پیچ می‌سازد»: at the output of the amplifier, before the switch, and in power; the table above prints 220,000 after it. Corrected: «توان نوفه در خروجی تقویت‌کننده‌ای که بهره آن قطع نشده، بدون هیچ ورودی، در این مثال حدود دو میلیارد برابر توان نوفه سیم‌پیچ و پیش‌تقویت‌کننده است، و پس از ۴۰ دسی‌بل جداسازی هنوز ۲۲۰ هزار برابر. …»

**M19** e:33. «۳۷ دسی‌بل را کلید خوب می‌دهد؛ ۱۱۱ دسی‌بل را به‌سختی.» No verb, and «به‌سختی» was ruled out in Ch 20. Corrected: «کلیدی با دو طبقه می‌تواند به ۳۷ دسی‌بل برسد، ولی رسیدن به ۱۱۱ دسی‌بل بسیار دشوار است.»

**M20** e:37. «نوفه تقویت‌کننده بسیار کمتر از ۰٫۷ ولت است»: name the quantity. Corrected: «ولتاژ نوفه تقویت‌کننده بسیار کمتر از آستانه ۰٫۷ ولتی دیودهاست؛ پس دیودها خاموش می‌مانند.»

**M21** a:33. «دیودی که خود پالس را به زمین وصل می‌کند، از دید سیم‌پیچ ناپدید است.» Read as "the diode itself" and as if the pulse goes to earth, which is what the lesson denies. Corrected: «دیود سر دور کابل را به زمین وصل کرده است، ولی از دید سیم‌پیچ کابل تقریباً مدار باز است و پالس را نمی‌گیرد. با این حال ۰٫۲۱ وات هنوز ۲٫۷ برابر حد ۷۹ میلی‌وات است.»

**M22** a:69 (key idea). «جداسازی هر طبقه را امپدانس دیود روشن، بیشتر سلف آن، محدود می‌کند.» «بیشتر سلف» = most of the inductor. The first sentence lacks its frequency. Corrected: «خط ربع‌موج، در یک بسامد، اتصال کوتاه یک سر را … تبدیل می‌کند. … آنچه جداسازی هر طبقه را محدود می‌کند امپدانس دیود روشن است و بخش اصلی آن از القاوری دیود است.» Heading a:35: «القاوری دیود روشن».

**M23** z:93. «برای حفاظت تقویت‌کننده کافی است» has no subject and reads as acceptance. Corrected: «توان بازتابیده حداکثر حدود ۴ درصد توان رفت است، پس بسیار کمتر از آستانه قطع خودکار ۳۶ درصد. ولی با این کوپلر نمی‌توان گفت که سیم‌پیچ خوب تطبیق شده است.»

**M24** Figure `ch35-time` and caption d:39. The bars «بلنکینگ، حداکثر ۲۵» starts at zero although the text puts it after the diode (36); its label does not say 3 T; on a logarithmic axis the lengths of bars that do not start at zero mean nothing. Corrected label: «۳ تسلا: قطع بهره تقویت‌کننده، حداکثر ۲۵». Caption: «انتهای راست هر نوار، پایان آن گام پس از پایان پالس است؛ محور زمان لگاریتمی است و طول نوارها را نباید مقایسه کرد. اگر قطع بهره پس از خاموش شدن دیودها آغاز شود، زمان مرده ۳ تسلا به حدود ۳۶ میکروثانیه می‌رسد.»

## UNCLEAR

**U1** a:16. «موج بازگشته در سر سیم‌پیچ با ولتاژ همان نقطه هم‌جهت است»: waves are in phase, voltages have no direction. Corrected: «پس موج بازگشته در سر سیم‌پیچ با موج رفت هم‌فاز است و ولتاژها جمع می‌شوند. جریان موج بازگشته در خلاف جهت است و جریان موج رفت را تقریباً خنثی می‌کند. بنابراین در ورودی کابل ولتاژ هست ولی جریان تقریباً صفر است: از دید سیم‌پیچ، کابل مدار باز است.»

**U2** z:68, answer 1. «دیود در سر سیم‌پیچ به جای امپدانس بزرگ، حدود ۵۰ اهم واکنشی دیده می‌شود» has a broken subject. Corrected: «فاصله سیم‌پیچ تا دیود اکنون یک‌هشتم موج است. در این فاصله اتصال کوتاه به امپدانس بسیار بزرگ تبدیل نمی‌شود؛ سیم‌پیچ امپدانسی القایی با اندازه حدود ۵۰ اهم می‌بیند که جریان پالس را می‌گیرد.»

**U3** a:57, caption. «ولتاژ در هر طبقه حدود ۶۰ برابر کم می‌شود» → «ولتاژ در هر طبقه به حدود یک‌شصتم می‌رسد».

**U4** a:75 and h:48: «القاوری دیود به ۳ نانوهانری برسد. جداسازی …؟», «فاصله زمانی پالس‌ها نصف شود. کدام …»: the condition lost «اگر». → «اگر القاوری دیود ۳ نانوهانری باشد، …»؛ «اگر فاصله زمانی پالس‌ها نصف شود، …». Same at b:48, d:52.

**U5** c:17, 40, 32; z:179. «دو دیود معمولی وارونه موازی»، «دیودهای وارونه»: «وارونه» is also the reverse current and the negative half of the wave in lesson b. Define once: «دو دیود معمولی را موازی و با جهت‌های مخالف وصل می‌کنیم (دو دیود وارونه، مانند تله غیرفعال @sec-ch34-h-protect)».

**U6** c:28, c:34, g:36, z:74, z:97: «سهم بیرون برش»، «مجموع … دورتر از ۴ میلی‌متر، به درون آن»: the whole is missing. Define at c:28: «**نسبت مغناطش بیرونی** را چنین می‌سنجیم: مجموع مغناطش عرضی در فاصله بیش از ۴ میلی‌متر از مرکز برش، تقسیم بر مجموع آن در فاصله کمتر از ۴ میلی‌متر.» Row g:36: «نسبت مغناطش بیرونی، درصد».

**U7** g:20. «ستون دوم»: the reader counts three columns, and the second is the peak. → «ستون «نقطه ضعیف‌تر» تصادفی انتخاب نشده است». Same line, «دقیقاً ۰٫۳۳۴» → «۰٫۳۳۴».

**U8** g:43. «هر دو سر بازه در جدول، دو ادامه ممکن منحنی است». → «برای توان‌های کمتر دو فرض را حساب کردیم: بهره ثابت بماند، یا با همان شیب کم شود. دو عدد هر بازه در جدول نتیجه این دو فرض است و نتیجه‌گیری را تغییر نمی‌دهد.» «جریان سکون» is used here and in h:28 without a definition: «جریان سکون، یعنی جریانی که ترانزیستور روشن بدون پالس ورودی می‌کشد».

**U9** g:54. «خطای باقی‌مانده را چنان گرفتیم که از قله تا ۲۰ دسی‌بل پایین‌تر آرام زیاد شود.» → «فرض کردیم که خطای باقی‌مانده بهره و فاز در قله صفر است و تا توان ۲۰ دسی‌بل کمتر از قله به تدریج به این دو مقدار می‌رسد.»

**U10** f:9. «ترانزیستور شیری است که …» (شیر: tap, lion, milk) and «اگر در همه دوره موج جریان بکشد، حتی وقتی ولتاژ روی آن زیاد است گرم می‌شود». → «ترانزیستور را مانند شیر آبی تصور کنید که جریان تغذیه را کم و زیاد می‌کند. گرمای آن در هر لحظه برابر است با حاصل‌ضرب ولتاژ دو سر آن در جریان. اگر در همه دوره جریان بگذرد، در لحظه‌هایی هم که این ولتاژ زیاد است گرما می‌سازد. …»

**U11** h:7. «گرمای یکنواخت»: «یکنواخت» only for space. → «سازنده منحنی‌ای می‌دهد که نشان می‌دهد پس از مدت $t$ با گرمای ثابت، به ازای هر وات چند کلوین گرم‌تر شده است.»

**U12** i:11, 15, 27: «آستانه … ۰٫۶ …: ۳۶ درصد توان»; «بازتاب ۰٫۴۳». Amplitude or power? Say once at i:7: «در این درس «بازتاب» همیشه دامنه ضریب بازتاب، $\lvert\Gamma\rvert$، است.» And «یعنی توان بازتابیده ۳۶ درصد توان رفت». Table i:41 and j:45: «دامنه ضریب بازتاب بیشتر از 0.6».

**U13** z:124. «بار $q$ با جریان زیاد و با ثابت زمانی $\tau$ کم می‌شود» reads "decreases with a large current". → «جریان $I$ بار الکتریکی $q$ را زیاد می‌کند و بازترکیب، با ثابت زمانی $\tau$، آن را کم می‌کند».

**U14** «فاصله» for a difference of levels: d:13, table d:21, k:17, l:28. → «اختلاف». Table row: «اختلاف دو سطر بالا، دسی‌بل». k:17: «از ۱۳۰ وات تا ۱۲ کیلووات برای هر درگاه، تقریباً ۹۰ برابر راه است» → better «توان لازم هر درگاه حدود ۹۰ برابر این ماژول است.»

**U15** j:41. «0.5 میلی‌وات، محاسبه با قطعه آرمانی»: the diodes are not ideal (0.3 Ω, 1 nH), the lines are. → «0.5 میلی‌وات در محاسبه، با خط بی‌اتلاف؛ باید اندازه‌گیری شود».

**U16** Map figure `ch35-map`: «بلنکینگ: نوفه تقویت‌کننده قطع شود» uses the term three lessons before its definition and has no verb of its own. → «قطع بهره: تقویت‌کننده هنگام دریافت نوفه نمی‌فرستد». Caption m:28 begins with colours; add «کوپلر جهت‌دار توان رفت و توان بازتابیده را می‌سنجد».

**U17** b:28, b:30: «راه‌انداز» is never explained (in Ch 31 it drives a gate). → «**راه‌انداز** دیود، یعنی مداری که جریان مستقیم دیود را وصل و قطع می‌کند، …». b:30 «زمان تخلیه:» → «زمان لازم برای بیرون کشیدن همه بار ذخیره‌شده برابر است با:».

## WISH

**H1** Headings with pictures or without the subject: a:1 → «خط ربع‌موج: حفاظت پیش‌تقویت‌کننده هنگام پالس»; c:15 «کلیدی که خودش روشن می‌شود» → «کلید غیرفعال با دو دیود وارونه»; i:1 → «توان بازتابیده و قطع خودکار»; i:29 «چه چیزی ترانزیستور را می‌کشد» → «دو راه آسیب دیدن ترانزیستور» (also because «می‌تواند بکشد» in the opening box is meant literally); j:5 → «بازده فرستادن این سیم‌پیچ اندازه‌گیری نشده است».

**H2** «جذر» (8 places: f:23, 25, 56, 61; j:7, 9; l:44; z:57; and `ch35-size`) → «ریشه دوم», and «میکروتسلا بر ریشه وات» as in Ch 32 and 33 (settled in `decisions.md`).

**H3** «گوش کردن», «نمی‌شنود», «سکوت» (c:50, l:24, e:55, m:26) → «سیگنال را ثبت کند», «نخستین لحظه دریافت», «قطع بهره».

**H4** z:13, 29, 96, 177 «خط ربع‌موج فشرده» beside «فشردگی بهره»: → «خط ربع‌موج با سلف و خازن»; «مدار سلف و خازن».

## Peak, mean, one port, both ports: result of the check

Clear: m:7, j:3, j:24, j:38, l (all three). Not clear, corrected above: m:5 and a:7 (W5), all «قله» of power (M1), b:24, h:26, j:53 (M2), h:28 (M3), h:18 (M4), g:3 (M5). Also: i:3 «توان خروجی ۶ کیلووات» → «برای این درگاه ۶ کیلووات»; k:3 → «از ۱۱٫۹ کیلووات توان قله، مجموع دو درگاه، …»; l:49 → «$P$ مجموع توان قله ماژول‌هاست».

## Title

**«فرستنده رادیوفرکانس: تقویت‌کننده توان، کلید فرستنده/گیرنده و حفاظت»** (same pattern as 27, 29, 36: subject, colon, content).

## Terms settled, and glossary

**Blanking = «قطع بهره».** Not «خاموش‌سازی»: in this chapter diodes, the ringing and the whole device are «خاموش» already, and «خاموش» suggests that the mains is off. State it at e:33: «ولتاژ دروازه ترانزیستورها را برمی‌دارند تا هیچ طبقه‌ای تقویت نکند. این کار **قطع بهره** ([blanking]{.ltr}) نام دارد. قطع بهره به معنای قطع برق نیست: تغذیه و خازن‌ها همچنان ولتاژ دارند.» The command: «فرمان قطع بهره». Heading e:1: «قطع بهره: چرا صفر کردن ورودی تقویت‌کننده کافی نیست». Later chapters with «بلنکینگ»: 37, 38, 40, 42, 55, 62, 64.

| Concept | Write | Remark |
|---|---|---|
| carrier lifetime | عمر حامل بار | in full everywhere: «حامل» alone is also "pregnant" and «بسامد حامل». Ch 35: b:7 (right), b:11, 16, 28, 36, 47, 49; z:33, 96. Ch 33: `_33-l-detune` line 18, `_33-z-closing` line 140 |
| bias current | جریان مستقیم دیود | as in 34; never «بایاس». Transistor at rest: «جریان سکون» |
| stored charge | بار ذخیره‌شده | first use in a lesson «بار الکتریکی ذخیره‌شده», as in 33; glossary note of carrier lifetime says «انباشته»: change |
| dead time | زمان مرده | right |
| recovery | آماده شدن گیرنده پس از پالس | the chapter does not use the word; «بازیابی» belongs to $T_1$. Only for z:184 «گذرای پیش‌تقویت‌کننده» |
| compression | فشردگی بهره | «فشرده» for nothing else in this chapter (H4); overload in 36 is «اشباع ورودی» |
| back-off | کار پایین‌تر از توان بیشینه | the chapter says «ذخیره توان» for the reserve of the design: keep that for the design |
| directional coupler | کوپلر جهت‌دار | Ch 62 has «کوپلر جهتی»: correct there |
| forward / reflected power | توان رفت / توان بازتابیده | as in 33; replace «توان برگشت» (i:62, z:45); Ch 68 and appendix F have «توان برگشتی» |
| trip | قطع خودکار | as in 33; the figure `ch35-coupler`: «آستانه قطع خودکار» («آستانه قطع» beside «سیم‌پیچ قطع» confuses) |
| driver | راه‌انداز (diode, gate)؛ طبقه راه‌انداز (stage before the last) | the driver stage does not occur in 35 |
| combiner | ترکیب‌کننده توان | right; definition see below |
| junction temperature | دمای پیوند | as in 31; Ch 69 has «دمای اتصال» |
| duty cycle | نسبت زمان روشن | beside it «نسبت توان میانگین به قله»; h:26 «۱۰ درصد کارکرد» stays as the quoted unclear label |
| pulse droop | افت در طول پالس | in bold at h:38 without English name and without a glossary row; Ch 36 has «افت لبه باند» |

Corrections of existing rows (the tool refuses a changed row: coordinator):

- blanking: fa «قطع بهره», note «برداشتن ولتاژ دروازه طبقه‌های تقویت‌کننده توان هنگام دریافت تا نوفه آن‌ها به گیرنده نرسد؛ تغذیه وصل می‌ماند.»
- carrier lifetime: «ثابت زمانی از بین رفتن بار ذخیره‌شده در دیود پس از قطع جریان مستقیم.»
- power combiner: «مداری که خروجی چند تقویت‌کننده هم‌فاز را در یک خط به هم می‌رساند؛ اگر یکی از آن‌ها خاموش شود، توان بیش از سهم همان یکی کم می‌شود.»
- power amplifier: now circular. «آخرین بخش فرستنده که پالس رادیوفرکانس را با توان گرفته‌شده از تغذیه به توان لازم سیم‌پیچ می‌رساند.»
- transmit/receive (T/R) switch: «سوییچ می‌کند» → «مداری که هنگام پالس گیرنده را از سیم‌پیچ جدا و هنگام دریافت آن را به سیم‌پیچ وصل می‌کند.»
- quarter-wave line: add «در یک بسامد معین».
- gain compression: «کم شدن بهره تقویت‌کننده وقتی توان خروجی به بیشترین مقدار آن نزدیک می‌شود.»

New rows, ready for `add_term.py`:

```csv
en,fa,abbr,notes,first_chapter
bias current,جریان مستقیم دیود,,جریان ثابتی که دیود پین را روشن نگه می‌دارد و بار الکتریکی را در آن ذخیره می‌کند.,35
stored charge,بار ذخیره‌شده,,بار الکتریکی الکترون‌ها و حفره‌ها در لایه میانی دیود پین روشن؛ برابر جریان مستقیم ضرب در عمر حامل بار.,35
quiescent current,جریان سکون,,جریانی که ترانزیستور روشن بدون پالس ورودی از تغذیه می‌کشد.,35
reflected power,توان بازتابیده,,توانی که از بار تطبیق‌نشده به سوی تقویت‌کننده برمی‌گردد.,35
forward power,توان رفت,,توان موجی که از تقویت‌کننده به سوی سیم‌پیچ می‌رود.,35
protective trip,قطع خودکار,,قطع پالس به فرمان مدار حفاظت خود تقویت‌کننده، بدون انتظار برای رایانه.,35
driver circuit,راه‌انداز,,مداری که جریان یا ولتاژ لازم برای روشن و خاموش کردن دیود یا ترانزیستور را می‌دهد.,35
junction temperature,دمای پیوند,,دمای بخش نیم‌رسانای قطعه که گرما در آن تولید می‌شود.,35
duty cycle,نسبت زمان روشن,,نسبت زمانی که فرستنده روشن است به کل زمان؛ با نسبت توان میانگین به توان قله یکی نیست.,35
pulse droop,افت در طول پالس,,کم شدن توان خروجی از آغاز تا پایان پالس، از جمله بر اثر افت ولتاژ تغذیه.,35
peak pulse power,توان قله,,میانگین توان روی یک دوره موج رادیویی، در لحظه‌ای که دامنه پالس بیشینه است.,35
```

(`junction temperature` and `driver circuit` are used earlier in number, in the old text of Ch 31; set `first_chapter` there if Ch 31 will teach them.)

## Print

- Citations of the patent print the title as author: «(Linear RF Power Amplifier, US Patent 5477188 1995)» (p. 17, 18, 26, 39). Give the entry `us5477188` a short label or an author.
- Tables 35.1 and 35.3: Persian digits in the first column («حد ۷۹ میلی‌وات») beside Latin digits in the others; the first column of 35.2 has Latin ones. Choose one.
- Table 35.8: the second row label breaks and its unit stands alone on the next line (cured by U6). Table 35.12: three cells break after the number («100 / میلی‌آمپر»).
- Pages 17, 18 and 24 end with a quarter page empty before a box or figure.
- Figure 35.12: the label «۱۵ میکروتسلا» touches the dashed curve.
- No lost characters seen.

## NEW recurring faults, for all writers

- «از آستانه گذشتن» for a value BELOW a threshold ("gets past it"): say «کمتر از آستانه است و قطع خودکار عمل نمی‌کند».
- "The slowest step decides" beside a sum of the steps: say which steps follow each other and which overlap.
- A power names four things at first use: peak or mean, where (amplifier or coil), one port or both, and what the percentage is of.
- A diode is «روشن» or «خاموش»; «باز» and «بسته» of diodes, traps and switches are read both ways.
- The last answer repeats the condition of the lesson (with patient, calculated, lossless).
- A key number of an earlier chapter keeps its term («بازده فرستادن»), not «عدد سیم‌پیچ».
- "Protection acts within the time that the maker tested" is no promise that the part survives.

## Nicknames for `picture-words.yml`

| word | term |
|---|---|
| عدد سیم‌پیچ | بازده فرستادن (in Ch 35 also «بزرگ‌ترین عدد سیم‌پیچ خالی»: دامنه ضریب بازتاب نشان‌داده‌شده) |
| حلقه نمی‌شنود؛ گیرنده گوش می‌کند | سیگنال را ثبت می‌کند |
| حلقه تنظیم‌مانده | حلقه‌ای که در تشدید مانده |
| ترانزیستور را می‌کشد | به ترانزیستور آسیب می‌زند |
| پالس را پس می‌زند | امپدانس بزرگ در ورودی کابل |
| مغناطش … را مصرف کرد | مغناطش طولی را کم کرد |
| سهم بیرون برش | نسبت مغناطش بیرونی |
| خط ربع‌موج فشرده | خط ربع‌موج با سلف و خازن |
| بلنکینگ | قطع بهره |

Run them on the whole book first; «گوش» needs an exception for the ear.

## Not checked

The arithmetic beyond the values marked (calc); the sources; the code; the names of the terms in the old chapters 37 to 77 except by a word search. M5 (which amplifier works at 2090 W) and W6 (order of diodes and amplifier in a fault) also need the expert.
