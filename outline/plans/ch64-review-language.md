# Chapter 64, language review

Counts: WRONG 11, MISLEADING 23, UNCLEAR 17, WISH 3 (54 rows). Read: every sentence of the 13 files, the words of the 12 `.tex` files, the glossary rows, print p08 to p38.
Place = letter of the file in `chapters/64/` and its line (`h:47` = `_64-h-answer.qmd`, line 47; `m` = main file; `z` = closing).
"Check" = the corrected text needs a source or a number that the expert must confirm.

## The six questions in short

1. **Words.** Clean: «کلید خودکار», «ولتاژ تماس», «جریان نشتی», «مقاومت تخلیه», «تخلیه» (only of a capacitor here). Not clean: «پاره» for a wire that has come off a screw (W1); three names for one conductor, and a fourth in chapter 52 (M1); «عایق اصلی» against «عایق پایه» of 52 (U3); «خطا» never defined although the table of volume 9 gives it another meaning (U1); «حلقه» for the current loop and for the iron core (M2); «کلید» for switch and for the key of a lock (U5); «انرژی مانده» against «انرژی ذخیره‌شده» of 07, 24, 31, 62 (title). The words electricians really use (سیم ارت, کلید مینیاتوری) are missing: M1.
2. **«فاز» and «باقی‌مانده».** Three places can be misread: «هم‌فازند» (U4), «فاز ۳٫۰۰ آمپر است» (U4), «باقی ۲۳۰ ولت» (W5). The rest is safe.
3. **Danger.** One sentence tells the reader to touch phase to an enclosure (W2), one describes shorting a capacitor with a wire as normal practice (W3). Three verdicts of harmlessness: M3, M4, M5. Descriptions instead of prohibitions: M7, M8, M9. **There is no word on first aid or on what a bystander must not do** (M6). No needless fear found.
4. **Answer.** Same quantity and same words as the question: good. But «درون کابینت» is claimed before the evidence allows it (W4), and "all tests were good" is not literally true, because the 115 V was itself a test (M10).
5. **Title and headings:** see below.
6. **Print:** see below. No sign, power or unit on the wrong side. One label sits at the wrong wire (P1).

**Title.** Now: «خطا» is a trade word that a new reader takes for "mistake", «انرژی مانده» can be read "stale energy", «پیش از کار» does not say which work. Proposal: **«ایمنی برقی دستگاه: برق‌گرفتگی، اتصال زمین و انرژی ذخیره‌شده»**. `outline/chapters.yml` (n: 64) must change with it.

**Headings** (rule 2 of section 4: no picture word, the subject is named):

| Place | Now | Write |
|---|---|---|
| b:1 | زمین برق را نمی‌بلعد: مسیر بسته جریان خطا | مسیر بسته جریان خطا: چرا جریان به منبع برمی‌گردد |
| b:40 | چه کسی قطع می‌کند و در چه مدتی؟ | چه وسیله‌ای قطع می‌کند و در چه مدتی؟ |
| c:1 | کلیدی که جمع جریان‌ها را می‌سنجد | کلید جریان باقی‌مانده: کلیدی که جمع جریان‌ها را می‌سنجد |
| d:1 | خطای جریان یکسو: کلیدی که کور می‌شود | جریان خطای یکسو و کلید جریان باقی‌مانده |
| d:5 | بدتر از ندیدن | اثر جریان یکسو بر خطای متناوب بعدی |
| f:1 | خاموش یعنی خالی نیست ("off means: not empty", listed fault of Ch 5) | انرژی ذخیره‌شده پس از قطع برق |
| f:30 | مقاومت هم خراب می‌شود، بی‌صدا | خرابی نهفته مقاومت تخلیه |
| f:44 | فلزی که کسی به آن شک نمی‌کند | ولتاژ در جایی که انتظار نداریم |
| g:30 | سنجه‌ای که خود مرده است («مرده» is forbidden in the table of volume 9) | خرابی سنجه و صفر نادرست |
| h:1 | پاسخ: مداری که با سکوت خراب می‌شود | پاسخ: رسانای حفاظتی قطع است و هیچ کلیدی آن را نشان نمی‌دهد |
| h:45 | اتصال سست: کلیدی که دیگر مطمئن نیست | اتصال سست رسانای حفاظتی: آیا کلید خودکار هنوز قطع می‌کند؟ |

## WRONG

**W1** h:11, h:37, h:56, h:64, h:70, n:24, z:5, z:30, z:42, z:148, heading of derivation 1, figure `answer` (label «پاره», twice; titles 2 and 3). Now: «رسانای حفاظتی … پاره است». Problem: nothing is torn. h:27 says that the screw is loose and the wire has come off it. A reader who looks for a torn wire will not find this fault. The table of volume 9 also asks for «وصل / قطع» for a current path. Corrected everywhere: «رسانای حفاظتی قطع است» (state), «قطع شدن رسانای حفاظتی» (event), label «قطع». Keep «پاره» only for insulation (b:9, e:3). So that «قطع» is not confused with tripping, the trip always has its subject: «کلید خودکار قطع می‌کند».

**W2** h:47. Now: «مقاومت اضافه $R_x$ را در اتصال رسانای حفاظتی بگذارید و فاز را به بدنه بزنید». Problem: as it stands, an instruction to connect phase to a metal enclosure. Corrected: «سیم همیشه یک‌باره قطع نمی‌شود. در محاسبه فرض می‌کنیم اتصال رسانای حفاظتی مقاومت اضافه $R_x$ دارد و عایق فاز خراب شده و فاز به بدنه کابینت رسیده است. این فقط محاسبه است؛ هیچ‌کس نباید آن را روی دستگاهی بیازماید.»

**W3** f:42. Now: «خازن را لحظه‌ای اتصال کوتاه می‌کنند، ولتاژ صفر می‌شود، سیم را برمی‌دارند، …». Problem: "they short the capacitor with a wire" describes an accepted practice, in the lesson on a bank of 41 kJ. Corrected: «فرض کنید خازنی تا ولتاژ صفر تخلیه شده و سپس از مدار تخلیه جدا شده است. پس از چند دقیقه ممکن است دوباره ولتاژ داشته باشد. بخشی از بار الکتریکی در خود عایق مانده بود و آهسته بیرون می‌آید: **جذب دی‌الکتریک** ([dielectric absorption]{.ltr}). اتصال کوتاه کردن خازن با سیم روش تخلیه نیست: با انرژی این بانک قوس می‌سازد و می‌تواند بکشد.» Same paragraph: the 2.5 per cent belongs to a ceramic, and the bank is not said to be ceramic. → «اگر خازنی با ۲٫۵ درصد در ۲۶۰۰ ولت کار کرده باشد، این بخش ۶۵ ولت است.»

**W4** h:11. Now: «**رسانای حفاظتی درون کابینت پاره است.**» Problem: the two readings show only that the conductor is open somewhere between the socket (tested) and the enclosure; the plug and the 2 m cable are equally possible, as h:25 and z:68 say. "Inside" is known only after h:27. Corrected: «**رسانای حفاظتی جایی میان پریز و بدنه کابینت قطع است.**» After h:27 add: «پس محل قطع شدن، درون کابینت است.» z:5 can then stay (with W1).

**W5** b:38. Now: «باقی ۲۳۰ ولت روی بخش‌های دیگر حلقه می‌افتد». Problem: reads "the remaining 230 V". 175 V remain. Corrected: «۱۷۵ ولت دیگر روی بخش‌های دیگر حلقه می‌افتد.»

**W6** h:66. Now: «ولی تک‌خرابی فقط تا وقتی تک است که دیده شود». Problem: says "it is single only until it is seen", the opposite. Corrected: «ولی اگر خرابی اول آشکار نشود، خرابی دوم به آن افزوده می‌شود و دیگر با یک خرابی روبه‌رو نیستیم.»

**W7** f:36. Now: «کسی که فقط نیمه سالم را بسنجد، نزدیک صفر می‌خواند». Problem: the sentence before says 25 V at this moment. Corrected: «کسی که فقط نیمه سالم را بسنجد، در این لحظه ۲۵ ولت و چند دقیقه بعد تقریباً صفر می‌خواند و از ۱۳۰۰ ولت نیمه دیگر خبر ندارد.»

**W8** h:41. Now: «دو حفاظت طرح شده بود و گروه با یکی کار می‌کرد». Problem: which two? The paragraph has just named the breaker and the residual-current device; h:64 says that the two are insulation and protective conductor. Read with the first pair it is false: in state 2 both switches are healthy. Corrected: «طرح کابینت دو حفاظت داشت: عایق پایه و رسانای حفاظتی. دو هفته بود که فقط عایق مانده بود و هیچ‌کس نمی‌دانست.»

**W9** c:13. Now: «ولتاژ القا می‌کند و کلید را می‌کشد». Problem: «می‌کشد» without vowels is "kills" or "pulls"; the chapter uses it for "kills" in a:3 and m:16. Also «این دو جریان با علامت جمع می‌شوند، پس در کار عادی صفر است» has no subject. Corrected: «این دو جریان با علامت جمع می‌شوند، پس جمع آن‌ها در کار عادی صفر است. اگر صفر نباشد، میدان مغناطیسی هسته در سیم‌پیچ کوچکی ولتاژ القا می‌کند و سازوکار قطع را به کار می‌اندازد (@fig-ch64-residual).»

**W10** g:50, key idea. Now: «خاموش کردن فرمان است». Problem: read without the lesson: "it is switching off the command". Corrected: «خاموش کردن فقط یک فرمان به دستگاه است. جدا کردن وضعیتی است که قفل آن را نگه می‌دارد و سنجه آزموده آن را اثبات می‌کند.»

**W11** a:27. Now: «الف … زیر $c_1$ است. ب … از $c_3$ بسیار گذشته است». Problem: in the figure current is the horizontal axis. Point الف lies to the LEFT of $c_1$; nothing is "below" it. Corrected: «جریان الف پس از ۴۰ میلی‌ثانیه قطع شده و از مرز $c_1$ برای این مدت کمتر است. جریان ب پنج ثانیه ادامه دارد و از مرز $c_3$ برای این مدت بسیار بیشتر است.»

## MISLEADING

**M1** One conductor, four names. «رسانای حفاظتی» (33 times), «سیم زمین» (c:45, h:27, i, all), «اتصال زمین» (h:58), and «سیم اتصال زمین حفاظتی» in chapters 52 and 54. The reader who was told in 52 never to cut one wire does not know that this is the same wire. b:7: «سیم سوم **رسانای حفاظتی** ([protective conductor]{.ltr}) است. برق‌کارها آن را «سیم ارت» می‌نامند؛ در @sec-ch52 نام آن سیم اتصال زمین حفاظتی بود.» Then only «رسانای حفاظتی»: c:45, h:27, h:58, i:27, i:45. «سیم زمین» stays only in the general comparison i:1 to i:7. Same service for the breaker, b:42: «**کلید خودکار** ([circuit breaker]{.ltr})، که در بازار کلید یا فیوز مینیاتوری نام دارد، …».

**M2** c:7, c:15, c:26, c:34, c:48, d:3. «حلقه» is the closed path of the current (term of lesson b) and the iron ring. «جریان آن فقط یک بار از حلقه بگذرد», «جریان آن سمت به این حلقه نمی‌رسد» can be read of the fault loop. Corrected, c:7: «فاز و نول با هم از میان یک **هسته مغناطیسی** به شکل حلقه می‌گذرند.» Then «هسته» everywhere (d:7 already does). «آهن‌ربایی» → «مغناطیسی» (settled spelling is «آهنربا»).

**M3** h:43. Now: «پس ۱۱۵ ولت خود خطر بزرگ نبود». Problem: a verdict of harmlessness for a live enclosure, against e:23 (seven times the current that made a heart fibrillate) and against the decision of the scene to keep the cabinet off. Corrected: «پس مهم‌ترین پیام ۱۱۵ ولت این بود: **حفاظت از کار افتاده است.** چنین بدنه‌ای را، با هر جریان اندک، نباید بی‌خطر دانست. سنجه دوم درست خوانده بود؛ برداشت «شبح» نزدیک بود تنها نشانه را کنار بگذارد.»

**M4** figure `zones`. Label «معمولاً بی‌آسیب» over the area that contains point پ. Problem: a permission, and lesson e shows that the same current can kill inside the heart. The curve $b$ is explained neither in the caption nor in the text. Label: «معمولاً بدون آسیب ماندگار،\\ فقط از راه پوست» (check the wording of the zone). Caption, add: «$b$: آغاز گرفتگی عضله. این مرزها برای جریان از راه پوست‌اند، نه برای سیمی که به قلب می‌رسد؛ مرز بی‌خطری نیستند.»

**M5** a:35. Now: «جریان یکسوی پیوسته مرز فیبریلاسیون بالاتری دارد». Problem: in a chapter with a bank of 2600 V direct current this comforts. Add: «این به معنای بی‌خطر بودن جریان یکسو نیست: ولتاژ بانک خازن چنان زیاد است که جریان بدن از هر دو مرز بسیار بیشتر می‌شود.» (1300 V over 1000 ohm is 1.3 A.)

**M6** a:21, whole chapter. "The muscles do not release the conductor" stands without the one consequence a bystander must know, and first aid does not occur at all, also not in the old text. Proposal for the box m:14 or after a:23 (check against a guide that was opened): «اگر کسی با برق در تماس است، نباید به او دست زد: جریان از بدن کمک‌کننده هم می‌گذرد. نخست باید برق قطع شود و بی‌درنگ از اورژانس کمک خواسته شود. پس از هر برق‌گرفتگی، حتی اگر شخص حالش خوب است، پزشک باید او را ببیند. این جمله‌ها جای آموزش کمک‌های اولیه را نمی‌گیرد.»

**M7** e:42. Heading «چرا بیمار را به زمین وصل نمی‌کنیم؟» describes and sounds as if the group had patients. Chapter 54 forbids. Heading: «چرا نباید بدن را به زمین وصل کرد؟» Text: «گاهی پیشنهاد می‌شود بدن را با الکترودی به زمین وصل کنند تا نوفه تصویر کم شود. هیچ‌کس نباید چنین کند (@sec-ch54-h-bench). الکترود زمین، بدن را به بخشی از راه بازگشت تبدیل می‌کند. …» and the end: «یک تماس تنها، حلقه نمی‌سازد» («تنها» is a listed trap, and capacitance still closes a weak path) → «در این صورت یک تماس با فاز، مسیر کم‌مقاومتی از بدن نمی‌سازد.»

**M8** i:27, h:66. «رسانای حفاظتی را هرگز … قطع نمی‌کنند», «کابینت به برق برنمی‌گردد» describe. Chapter 52 has «نباید». → «رسانای حفاظتی را نباید برای کم کردن نوفه قطع کرد، حتی برای چند دقیقه.»؛ «… تا شخص صلاحیت‌دار آزمون برقی را انجام نداده است، کابینت نباید به برق وصل شود.»

**M9** j:35. Now: «آتش‌نشانی که با تجهیز فولادی می‌رسد باید بداند که …». Problem: knowing is not enough; and the first duty, to leave, is missing. Corrected: «خاموش‌کننده فولادی معمولی در اتاق آهنربا ممکن است پرتابه شود. … قطع برق ساختمان میدان را از میان نمی‌برد؛ پس هیچ‌کس، آتش‌نشان هم، نباید با تجهیز فولادی وارد اتاق آهنربا شود تا مسئول محل نبودن میدان را تأیید کند (@sec-ch24). این بند روش کار در آتش نیست؛ رویه آن در @sec-ch66 می‌آید.» «نوع مشروط برای MR» → «دارای شرط MR» (terms of chapter 63).

**M10** m:11, z:3. Now: «در حالی که همه آزمون‌ها خوب بوده‌اند». Problem: the measurement of the enclosure is also a test and was not good. Corrected, both places in the same words: «بدنه کابینت نصف ولتاژ برق شهر را دارد، در حالی که آزمون پریز و هر دو کلید خوب بوده است. چه چیزی خراب است، و چرا هیچ حفاظتی خبر نمی‌دهد؟»

**M11** m:5. Now: «مقاومت مسیر رفت و برگشت برق در پریز اندازه‌گیری شده … یعنی زمین پریز سالم است». Problem: "way out and back of the electricity" is phase and neutral; from that, nothing follows about the earth contact. This is a clue of the puzzle. Corrected: «مقاومت مسیری که از فاز پریز می‌رود و از پایه زمین همان پریز برمی‌گردد اندازه‌گیری شده و ۰٫۶۳ اهم است؛ یعنی اتصال زمین تا پریز سالم است.»

**M12** c:21, key idea c:38. Now: «این کلید جلوی برق‌گرفتگی را نمی‌گیرد؛ مدت آن را کوتاه می‌کند». Problem: contradicts h:60 (with a sound protective conductor it trips before anybody touches), and can be read as "useless". Corrected: «**اگر جریان از بدن بگذرد، این کلید جلوی برق‌گرفتگی را نمی‌گیرد؛ فقط مدت آن را کوتاه می‌کند.** اگر رسانای حفاظتی سالم باشد، بیشتر خطاهای بدنه را پیش از تماس کسی قطع می‌کند. پس هم لازم است و هم کافی نیست.»

**M13** h:41, h:60. Now: «که پس از آغاز برق‌گرفتگی قطع می‌کند»؛ «خطا را پیش از تماس کسی می‌بیند». Two promises. → «که اگر سالم و از نوع مناسب باشد، پس از آغاز برق‌گرفتگی قطع می‌کند»؛ «… کلید جریان باقی‌مانده سالم و از نوع مناسب، با آغاز خطا قطع می‌کند و منتظر تماس کسی نمی‌ماند.»

**M14** c:34. "If the switch trips, core, coil and mechanism have worked." Problem: read as "the device is in order"; the button shows neither the time nor the threshold. Add: «دکمه نشان نمی‌دهد که کلید با چند میلی‌آمپر و پس از چند میلی‌ثانیه قطع می‌کند؛ آن را با دستگاه آزمون می‌سنجند.» (check) «بپرد» → «قطع کند».

**M15** d:26. Now: «خوب است؟ برای ادامه کار بله. ولی …». Problem: names only the short circuit, not the person: whoever now touches the other pole and the enclosure has the full voltage across the body. Corrected: «… قطب دیگر همه ولتاژ را نسبت به بدنه دارد. از این پس تماس با آن قطب و بدنه، ولتاژ کامل مدار را به بدن می‌رساند. اگر عایق دوم هم خراب شود، …»

**M16** g:44 to g:46 against chapter 31. The box of 31 says that isolation, discharge and measurement are done «با دستورکار سازنده و دو نفره»; here the second person is missing. → «… با دستورکار سازنده و قانون محل، و نه به‌تنهایی.» Heading «اجازه» → «مجوز» (word of 29, 31, 34).

**M17** g:39. Now: «اگر آزمون دوم رد شود، صفر میانی هیچ معنایی ندارد». «رد شدن» = pass, be rejected (listed fault). Also n:36 «کدام توضیح رد می‌شود» is good. Corrected: «اگر سنجه در آزمون دوم ولتاژ منبع معلوم را نشان ندهد، صفر میانی هیچ معنایی ندارد.» Same in b:44: «از همین مرز رد می‌شود» → «از همین مرز بیشتر است».

**M18** g:37, bold. Now: «خرابی سنجه درست مانند ایمنی به نظر می‌رسد». Problem: zero volts is called "safety". Corrected: «**سنجه خراب همان صفری را نشان می‌دهد که نبودن ولتاژ.**»

**M19** e:31, e:38. Header «جریان متناوب مجاز», caption «نشتی به زمین بیشتری مجاز است». «مجاز» is a verdict. → «حد استاندارد برای جریان متناوب»؛ «حد نشتی به زمین بیشتر است». Add to the caption: «این حدها برای آزمودن دستگاه‌اند و درباره یک شخص معین چیزی نمی‌گویند.»

**M20** b:3, bold. Now: «به منبع خود برمی‌گردد، نه به خاک». Problem: absolute; z:170 names networks in which the fault current does return through the soil. Corrected: «جریان همیشه مسیری بسته می‌خواهد و **به منبع خود برمی‌گردد**. در بعضی شبکه‌ها خاک بخشی از این مسیر است، ولی پایان آن نیست.»

**M21** b:46. Now: «ایمنی از حلقه کم‌مقاومت می‌آید». Problem: a promise, and two lines above 183 mA exceed the limit. The bold sentence names only the fuse, although the switch is meant too. Corrected: «**فیوز و کلید خودکار از کسی که مستقیم به فاز دست بزند محافظت نمی‌کنند.** کار آن‌ها این است که با کمک مسیر کم‌مقاومت، خطای بدنه را به اتصال کوتاه تبدیل و زود قطع کنند.»

**M22** a:21 against figure `scale`. Text: 6 mA and 22 mA; figure: the dot «رهایی» at 16 mA, in no sentence; «آستانه حس» at 1 mA, while the text gives 0.5 mA. And «زیر ۶ میلی‌آمپر می‌توانند رها کنند» is read as a safe value. Text and figure must use the same numbers (expert chooses). Add: «این عددها میانگین یا درصد گروه‌اند و حد بی‌خطری هیچ شخصی نیستند.» The label «حد عادی» → «حد نوع $\mathrm{CF}$».

**M23** h:70, z:5. Now: «ولتاژ کم‌توان بدنه», «این ۱۱۵ ولت کم‌توان است». Problem: «کم‌توان» is the word for a disabled person; and a voltage has no power. Corrected, h:70: «ولتاژی بر بدنه که فقط جریان کوچکی می‌دهد، نشانه آن بود.» z:5: «این ۱۱۵ ولت فقط ۰٫۳۴ میلی‌آمپر می‌دهد، ولی خبر می‌دهد که …».

## UNCLEAR

**U1** b:9. «خطا» is never defined, and in the table of volume 9 it is a wrong value or a human error. Once in b:9: «در برق، **خطا** یعنی اتصالی که نباید باشد، مانند تماس فاز با بدنه بر اثر خرابی عایق. جریان آن **جریان خطا** ([fault current]{.ltr}) است. اشتباه انسان را در این فصل «اشتباه» می‌نامیم.» The chapter already keeps this distinction.
**U2** «می‌بیند / نمی‌بیند / کور / بینا / بی‌صدا / ساکت / فریاد» for devices (m:24, m:29, b:38, b:60, c:23, c:38, d:18, d:28, d:34, h:35, h:39, h:60, j:11, j:27 to j:45, z:69; figure `direct` «نوع‌های بینا»). Once as a comparison is fine; not in key ideas, tables, questions, figures. → «به … پاسخ می‌دهد / نمی‌دهد». d:18 → «قطع می‌کند». Figure → «نوع‌های مناسب این شکل:». h:35 «خطا خود را فریاد می‌زند» → «قطع شدن کلید خطا را آشکار می‌کند». d:34 → «… ممکن است پاسخ آن به خطای متناوب را هم از میان ببرد. در مدار جدا از زمین، خطای اول هیچ کلیدی را قطع نمی‌کند؛ مقاومت عایق را باید وسیله‌ای جدا پایش کند.» «کور شدن» is a real term: keep it once in d:7, with [blinding]{.ltr}.
**U3** h:64. «عایق اصلی» → «عایق پایه» (chapter 52). «کلاس یک», «کلاس دو» are bold without the English names: «[class I]{.ltr}», «[class II]{.ltr}». «خرابی یک بخش باید بی‌آسیب بماند» → «خرابی یکی از دو بخش نباید به آسیب بینجامد».
**U4** n:20 «نشتی‌ها هم‌فازند» beside the phase conductor → «قله جریان نشتی همه دستگاه‌ها هم‌زمان است، پس جریان‌ها جمع می‌شوند». c:43 «فاز ۳٫۰۰ و نول ۲٫۹۸ آمپر است» → «جریان فاز ۳٫۰۰ و جریان نول ۲٫۹۸ آمپر است». h:75, z:68 «خازن فاز دو برابر خازن نول» → «ظرفیت خازن میان فاز و بدنه دو برابر ظرفیت خازن میان نول و بدنه». Figures `residual`: «باقی‌مانده: صفر» → «جریان باقی‌مانده: صفر».
**U5** g:19, g:22. «قفل، با کلیدی که …», «قطع کردن کلید اشتباهی» («کلید» = switch in the whole chapter; "wrong key"?) → «قفلی که کلید آن فقط نزد خود شخص است»؛ «قطع کردن کلید مداری دیگر، به اشتباه».
**U6** «بدنه» (enclosure) and «بدن» (person) differ by one letter and stand side by side (h:41, h:49, b:44, figures). Table h:49 and the labels of `answer`: «ولتاژ بدنه کابینت». h:41: «کسی هم‌زمان به بدنه کابینت و زمین دست بزند».
**U7** h:53 to h:55. «نامعلوم؛ شاید فقط با گرما، کند»: «نامعلوم» is a listed trap, «کند» is read as the verb, and the thermal part of the breaker was never introduced. b:42 add: «بخش دیگر آن با گرما کار می‌کند و به اضافه‌جریان کوچک، پس از چند ثانیه تا چند دقیقه پاسخ می‌دهد.» Cells: «حتمی نیست؛ میان ۵ و ۱۰ برابر»، «حتمی نیست؛ شاید فقط بخش گرمایی، با تأخیر»، «فقط بخش گرمایی، با تأخیر زیاد». (check the times)
**U8** f:22. «همیشه دو سر خازن است» ("is two heads"); «این نه زمان انتظار است و نه ۵۰ ولت بی‌خطر» (broken pair). → «همیشه به دو پایانه خازن وصل است»؛ «با آن، رسیدن به ۵۰ ولت ۲۳۷ ثانیه طول می‌کشد. نه ۲۳۷ ثانیه زمان انتظار است و نه ۵۰ ولت ولتاژ بی‌خطر.»
**U9** f:3 «با انرژی‌ای که پیش‌تر وارد شده کاری ندارد» (listed: "is easy") → «انرژی‌ای که پیش‌تر ذخیره شده است می‌ماند». f:18 «یک خازن … هم کوچک نیست» (its size?) → «انرژی خازن ۳۳۰ میکروفارادی یک منبع کوچک هم ناچیز نیست». f:18 «خطر از کجا حتماً جدی گرفته می‌شود» → «این عددها حد بی‌خطری نیستند: از آن‌ها به بالا خطر قطعی شمرده می‌شود و پایین‌تر از آن‌ها هم آسیب ممکن است».
**U10** f:50. «هر نیمه بانک جداگانه پر می‌ماند» states it as a rule → «هر نیمه بانک ممکن است جداگانه پر مانده باشد». f:46 «پوشش عایق» → «درپوش عایق».
**U11** e:3 «هر دستگاه بزرگی» — the example is a bench cabinet → «تقریباً هر دستگاهی که رسانای حفاظتی و فیلتر ورودی دارد». e:11 «راه پربسامد را باز می‌کند، ولی راه ۵۰ هرتز را کامل نمی‌بندد» (open and closed turn round in a circuit) → «امپدانس خازن برای جریان پربسامد کم و برای ۵۰ هرتز زیاد است، ولی بی‌نهایت نیست».
**U12** e:58 «چه چیزی در آن هنوز زنده است» → «کدام بخش آن هنوز برق‌دار است». «باید درون کابینت را دید» is an invitation → «سرویس‌کار مجاز باید درون کابینت را ببیند».
**U13** a:33 «مسیر سومی … که همه عددهای این درس را هزار بار کوچک می‌کند» → «مسیر سومی می‌بینیم که در آن مرز خطر به حدود یک‌هزارم می‌رسد». a:23 «مرز خطر با مدت پایین می‌آید» → «هر چه مدت بیشتر باشد، جریان کمتری خطرناک است». a:12 «عدد گرد این فصل» → «مقدار فرضی این فصل». a:17 «دلگرم‌کننده نیست» → «ردیف اول را نباید نشانه بی‌خطری دانست».
**U14** c:3 «با اندازه گرفتن ۵ آمپر و کم کردن آن از ۵٫۲۳ نه» (no verb) → «می‌توان دو جریان را جدا اندازه گرفت و از هم کم کرد، ولی خطای دو اندازه‌گیری تفاوت را می‌پوشاند. راه بهتر این است که دو میدان مغناطیسی یکدیگر را کم کنند.» c:25 «جریانی را که از فاز به نول از بدن می‌گذرد» → «جریان بدن کسی که هم‌زمان به فاز و نول دست زده است». c:30 → «بدنه‌ای که برق‌دار است ولی راهی به زمین ندارد، جریانی نمی‌سازد و کلید قطع نمی‌کند.»
**U15** i:11 «قربانی» in a chapter where people die → «منبع، راه و مدار حساس». i:25 «که پالس صد نانوثانیه‌ای را نشنود» → «که به پالس ۱۰۰ نانوثانیه‌ای پاسخ ندهد»؛ «یک فرمان کاذب است» → «ممکن است مانند یک فرمان خوانده شود». i:13 «۱۳۰۰ ولت را … جابه‌جا می‌کند» → «ولتاژ خروجی را در ۱۰۰ نانوثانیه ۱۳۰۰ ولت تغییر می‌دهد». i:3 «برای ایمنی عالی است» → «در ۵۰ هرتز مقاومت بسیار کمی دارد».
**U16** j:29 «گشتاور درست پیچ» → «محکم کردن پیچ با گشتاور نیروی تعیین‌شده سازنده»، and say whose work it is: «کار شخص صلاحیت‌دار». z:70 (3) lists signs without what follows: add «با دیدن هر یک، دستگاه را نباید به کار برد و باید به مسئول آن خبر داد.» z:86 «حفاظت افزوده اشخاص» is not defined → «برای محافظت از کسی که به فاز دست بزند ساخته نشده است».
**U17** m:3, h:27. Who replaced the fan? «باز کرده و بسته‌اند», «باز کرده بودند» leave it open, and Zohreh (g:3) seems involved. The cause of the whole story stays without an owner. One clause in h:27: «پس از آن کار، هیچ‌کس پیوستگی رسانای حفاظتی را نیازموده بود.»

## WISH

**S1** g:41. The paragraph on NFPA 70E 2027 "according to a maker" names no method and gives the reader nothing. Keep only the bold sentence; the edition stands in z:142.
**S2** h:80. The bridge asks "why is there a capacitor at all?", but e:7 has answered it. → «یک نکته ماند: همان سیم در بسامد بالا رفتار دیگری دارد، و همان پیچ شل در جای دیگری آتش می‌سازد.»
**S3** The box m:14 is the best paragraph of the chapter: keep it word for word (with M6).

## Settled words not followed

- f:46 «قله تا قله» → «قله‌به‌قله». z:117 «جذر ثانیه» → «ریشه دوم ثانیه». h:9 «۵۵ میلیونیم ولت» → «۵۵ میکروولت».
- Direct current: 30, 33, 34, 35, 48, 52 say «جریان مستقیم», 64 says «جریان یکسو» (20 times; 16 and 45 use «یکسو» for something else). Either change 64, or say once in d:3: «جریان مستقیم، که برق‌کارها جریان یکسو می‌نامند». I prefer «جریان مستقیم»; «یکسوی تپنده» stays for the rectified shape.
- «سوئیچینگ» (d:9, e:7) beside «کلیدزنی» of chapter 31: «منبع تغذیه کلیدزنی (سوئیچینگ)» at the first use.

## Terms to add to the table of volume 9

| Concept | Write | Never |
|---|---|---|
| protective conductor | رسانای حفاظتی (برق‌کارها: سیم ارت) | سیم زمین، سیم ایمنی |
| open conductor / break | قطع است؛ قطع شدن | پاره (only insulation) |
| fault (electrical) | خطا، always in «جریان خطا», «حلقه خطا» or after U1 | خطا for a human mistake: اشتباه |
| circuit breaker | کلید خودکار (بازار: کلید مینیاتوری) | |
| RCD | کلید جریان باقی‌مانده | محافظ جان, except as the quoted trade name |
| toroidal core | هسته | حلقه |
| basic insulation | عایق پایه | عایق اصلی |
| enclosure | بدنه کابینت | بدنه alone beside «بدن» |
| stored energy | انرژی ذخیره‌شده | انرژی مانده |
| proving dead | اثبات نبودن ولتاژ؛ بی‌برق | مرده |
| live | برق‌دار | زنده |

## Glossary

- protective conductor: «تا جریان خطا بزرگ شود» gives half of the purpose → «رسانایی که بدنه فلزی دستگاه را به زمین منبع می‌رساند تا هنگام خطا، جریان بزرگ شود و وسیله حفاظتی قطع کند.»
- residual-current device: «با نابرابر شدن …» → «کلیدی که وقتی جمع جریان رساناهای رفت و برگشت از مقدار معینی بیشتر شود، قطع می‌کند.»
- lockout-tagout: add that it is a method → «روش نگه داشتن وسیله جدا کردن انرژی در وضعیت قطع، با قفل شخصی و برچسب.»
- line isolation monitor: «پایش‌گر ایزولاسیون خط» → «پایشگر عایق» (d:28 uses it).
- New, first_chapter 64: fault current «جریان خطا»; basic insulation «عایق پایه»; class I equipment «دستگاه کلاس یک». The other rows are good.

## Print (page = number of the image)

- **P1** p11, figure `loop`: the red «343 A» stands directly above the words «رسانای نول» and is read as the current of the neutral. Move it to the red line.
- p26, figure `answer`: state 1 also has failed insulation, but only state 3 shows the dashed line that the caption explains; draw it in both. The source «230» has no unit. The figure stands alone on a page, half empty, and its three numbered paragraphs are on p25.
- p24: a third of the page is empty after the bold answer. p10: figure `zones` comes a page after the words about its points.
- p22/p23: table `loto` is split over two pages, and rows of two lines run into each other.
- p14, figure `residual`: the caption says «در وضع سمت چپ». Settled form: «راست: کار عادی. وسط: بخشی از جریان به زمین می‌رود. چپ: جریان بدن از فاز به نول می‌رود و جریان باقی‌مانده صفر است.»
- p09, figure `scene`: both meters are drawn connected; the caption corrects it. A dashed wire for the second meter would say it at once.
- p18, p10, p36: «International Electrotechnical Commission» breaks over two lines inside Persian sentences, about ten times. Give these entries the short author name IEC.
- p38: the second paragraph of the scope differs from the source (z:172 is newer than the print). Render again before accepting.
- Correct everywhere: signs, powers, units, digits in tables, order of the three wave shapes, both warning boxes whole on one page.

## New recurring faults for all writers

1. A calculation with a dangerous case («بگذارید», «بزنید») is written with «در محاسبه فرض می‌کنیم», never as an order.
2. A wrong practice described with «می‌کنند» reads as the accepted practice: say in the same paragraph that it is not.
3. «می‌کشد» is "kills", "pulls" and "draws": in a chapter on danger only the first.
4. «باقی ۲۳۰ ولت» is "the remaining 230 V": print the difference.
5. An answer claims a place («درون کابینت») only when a clue has excluded the other places.
6. "All tests were good" is tested against the test that found the fault.
7. «فقط تا وقتی … که» means "only until": rebuild the sentence.
8. «کم‌توان» is a word for people.
9. A weak live part is never called "not a great danger": say what it is a sign of.
10. In a plot with current on the horizontal axis nothing is «زیر» a limit: «کمتر از».

## For `picture-words.yml`

«نوع‌های بینا» → نوع‌های مناسب؛ «سنجه.{0,12}مرده» → سنجه خراب؛ «خطا.{0,12}بی‌صدا|با سکوت خراب» → خرابی نهفته؛ «فریاد می‌زند» → آشکار می‌شود؛ «ولتاژ کم‌توان» → ولتاژی که جریان کوچکی می‌دهد؛ «زمین.{0,8}می‌بلعد» → جریان به منبع برمی‌گردد؛ «نقطه‌های کور» → آنچه حفاظت به آن پاسخ نمی‌دهد. Run each on the whole book first.

## Not checked

No source was opened (no web): the wording of the zones, of the limits of 60601-1, of the exception for permanently connected devices, the 6 and 22 mA, the thermal times of U7, and the first-aid text of M6, which must not be printed without an opened guide. Numbers were not recalculated, except those used in a corrected sentence. The last pages (references) and the web edition were not looked at. I read chapters 52, 54, 31 and 62 only where the shared words occur, and searched, but did not read, 07, 24 and 35. No other review of this chapter was read.
