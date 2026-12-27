# Chapter 25, review of the Persian editor

**Counts:** 13 WRONG, 24 MISLEADING, 17 UNCLEAR, 4 WISH; 58 rows.

`main` is `chapters/25-cryostat-cryogenics.qmd`; `a:43` is line 43 of `chapters/25/_25-a-layers.qmd`, and so on for `b` to `m` and `z`.
Text after «Corrected» is ready to paste; where a row gives part of a sentence, the rest stays, with its references.

**General judgement.** Lively, short sentences, a real question carried to the last page, and good scenes (the squeezed 60 layers, the
leak detector, 7 litres in the catalogue). They should stay. The faults form five families: one word for two things («سر سرد», «نشت»,
«تخلیه», «ساختمان», «حاشیه»); a relation read out wrongly after its equation; nicknames that became terms («پتو», «پل», «پیر شدن»,
«سرمای بخار»); a key idea or answer that lost its condition; «می‌ایستد», which also means "stands".

## WRONG

**1 (WRONG)** j:22. Now: «در حالت پایا سه جمله با هم برابر می‌شوند.» Problem: the three terms are not equal; one is the difference of the other two. Corrected: «در حالت پایا، گرمایی که به سپر می‌رسد برابر است با جمع گرمایی که از سپر به جرم سرد می‌رود و گرمایی که بخار از سپر می‌گیرد.»

**2 (WRONG)** j:28. Now: «سمت چپ گرمایی است که در سپر می‌ماند.» and «این رابطه خود را تنظیم می‌کند». Problem: in a steady state nothing stays in the shield (it would warm); and a relation does not regulate itself. Corrected: «سمت چپ گرمایی است که بخار باید از سپر بگیرد تا دمای سپر ثابت بماند.» and «این سازوکار خود را تنظیم می‌کند: اگر سپر گرم‌تر شود، نشت گرمایی به هلیوم و در نتیجه آهنگ تبخیر بالا می‌رود، و بخار بیشتر گرمای بیشتری از سپر می‌گیرد.»

**3 (WRONG)** c:72, key idea. Now: «اتصال تسمه به سپر، گرمای جرم سرد را در این طرح به یک‌دهم می‌رساند.» Problem: read alone it says that the whole heat load falls to a tenth. By the chapter's own table 25.11 the load goes from 1.80 to 1.04 W; only the part through the straps falls to a tenth (0.84 to 0.082 W). Corrected: «در این طرح، اتصال تسمه‌ها به سپر گرمایی را که از راه تسمه‌ها به جرم سرد می‌رسد به یک‌دهم می‌رساند.»

**4 (WRONG)** e:9, answer z:87 (1). Now: «هیدروژن و به‌ویژه هلیوم در ۴٫۲ کلوین یخ نمی‌زنند». Problem: hydrogen is solid far above 4.2 K (it melts near 14 K, from memory). What matters is its vapour pressure, and `_10-b-boltzmann.qmd:56` says exactly that with the same source, so the two chapters disagree. Corrected: «دو گاز از این قاعده بیرون‌اند: در ۴٫۲ کلوین فقط هیدروژن و به‌ویژه هلیوم فشار بخار چشمگیر دارند [@baglin2020cryopumping]، پس سطح سرد آن‌ها را به اندازه کافی نگه نمی‌دارد.»

**5 (WRONG)** e:7. Now: «سطح سرد خودش پمپ می‌شود». Problem: «پمپ می‌شود» is the passive: the surface is pumped. In e:39 «پمپ کرد» has that passive sense. Corrected: «سطح سرد خود مانند یک پمپ عمل می‌کند و فشار را پایین می‌آورد. این پدیده **پمپ‌کردن سرمایی** ([cryopumping]{.ltr}) نام دارد.» (term: see the glossary part)

**6 (WRONG)** d:33. Now, guess: «گرمای تابشی از سپر ۵۰ کلوین کم می‌شود یا زیاد؟» Problem: the answer («یعنی بیشتر!») is about the total heat, most of which is contact between the layers; the radiative heat, which was asked, is not what grows. Corrected: «اگر ۱۰ لایه عایق روی آن بگذاریم، گرمایی که از سپر ۵۰ کلوین به مخزن هلیوم می‌رسد کم می‌شود یا زیاد؟»

**7 (WRONG)** d:36. Now: «دلیل آن را در @eq-ch25-blanket ببینید: … در ۵۰ کلوین تماس است که تعیین می‌کند. درزها و سوراخ‌ها هم در مقدار اندازه‌گیری‌شده هستند.» Problem: the equation gives only 18 mW/m² for 10 layers between 50 and 4.2 K (2 radiation, 16 contact; my calculation). Contact explains 14 → 18, not 14 → 50; the larger part belongs to the "also". And «با $T^4$ کم می‌شود» is not a relation. Corrected: «@eq-ch25-blanket بخشی از دلیل را نشان می‌دهد: تابش با $T^4$ و تماس تقریباً با $T^2$ متناسب است، پس در ۵۰ کلوین سهم تماس از سهم تابش بزرگ‌تر است. ولی این رابطه فقط ۱۸ میلی‌وات بر متر مربع می‌دهد. مقدار اندازه‌گیری‌شده اثر درزها و سوراخ‌های دستگاه نصب‌شده را هم در بر دارد.» (Expert: please confirm that the source names seams.)

**8 (WRONG)** a:5, caption of figure 25.2. Now: «فقط تسمه‌ها، گلوگاه و سردساز از پوسته‌ها می‌گذرند.» Problem: a:17 names the wires as a third path; and the straps end on the vacuum vessel, they do not pass through it. Corrected: «تسمه‌ها، گلوگاه و سردساز میان این پوسته‌ها گرما را هدایت می‌کنند؛ سیم‌ها رسم نشده‌اند. نقطه‌های سبز محل اتصال تسمه به سپر را نشان می‌دهند.»

**9 (WRONG)** z:104, answer to exercise 2. Now: «دیواره تونل در کشش است و کمانش نمی‌کند». Problem: b:32 has just calculated an axial compression of 34 MPa in this wall and compared it with its axial buckling stress. The absolute sentence contradicts the lesson. Corrected: «فشار جو دیواره تونل را در راستای محیطی می‌کشد، پس این فشار آن را به داخل خم نمی‌کند؛ خطر کمانش زیر فشار جو برای دیواره بیرونی است.»

**10 (WRONG)** i:15. Now: «عمق پوست». Problem: that is the thickness of skin; the settled term is «عمق پوستی». Corrected: «عمق پوستی در ۱ کیلوهرتز $\delta=1.0\ \mathrm{mm}$ است».

**11 (WRONG)** i:59. Now: «فقط یک پروتکل، با تکرار ثابت بسامد خواندن، فشار هلیوم را بالا می‌برد. مدت خواندن را ۵ درصد تغییر می‌دهند». Problem: "constant repetition of the frequency of reading" has no meaning; "readout" is «خوانش». Corrected: «از میان همه پروتکل‌ها فقط یکی فشار هلیوم را بالا می‌برد. در آن پروتکل، گرادیان خوانش با بسامد ثابتی تکرار می‌شود. مدت هر خوانش را ۵ درصد تغییر می‌دهند و مشکل برطرف می‌شود. توضیح دهید.» In z:95: «بسامد خواندن» → «بسامد تکرار خوانش».

**12 (WRONG)** z:55 and z:107, exercise 5. Now: «دمای طبقه اول … حدوداً چند کلوین می‌شود؟ از @fig-ch25-capacity بخوانید.» Problem: the load is 71 W, but the figure and its caption stop at 60 W. The answer 73 K needs the next column of the data file, which is not drawn. Corrected: draw and label the next dashed line, or print its node and write «با درون‌یابی میان گره‌های ۶۰ وات و … وات بیابید».

**13 (WRONG)** z:79 (2). Now: «سرد کردن آن گرمای اتاق را مستقیم وارد می‌کرد؛ جایی باید اختلاف دما با خلأ جدا شود.» Problem: the second clause cannot be parsed. Corrected: «هوای اتاق پیوسته به دیواره سرد گرما می‌داد و رطوبت روی آن یخ می‌زد. باید میان سطح گرم و سطح سرد خلأ باشد، پس دیواره‌ای که با هوا تماس دارد گرم می‌ماند.»

## MISLEADING

**14 (MISLEADING), safety** h:32. Now: «لوله تخلیه لازم نیست.» Problem: a bare general statement that a safety part is not needed. The sources are statements of makers about their own products (`outline/facts/magnets-systems.md`). Corrected: «سازندگان محصول‌های @tbl-ch25-products اعلام کرده‌اند که دستگاه آن‌ها لوله تخلیه به بیرون ساختمان ندارد. این گفته درباره همان دستگاه‌هاست؛ هر مخزن بسته هلیوم باید برای فشار گاز گرم طراحی و وارسی شود.» Also «در همان مخزن می‌ماند، چون مخزن …»: no tank has been named → «در همان مدار بسته می‌ماند، چون مخزن کوچک این مدار …».

**15 (MISLEADING), safety** e:62. Now: «لوله تخلیه را سالانه بازرسی می‌کنند». Problem: reads as a description of what happens everywhere, so the reader may think it has been done. Corrected: «راهنمای بریتانیایی بازرسی سالانه لوله تخلیه را توصیه می‌کند؛ بازرسی انجام‌شده هم تضمین نمی‌کند که مسیر تا سال بعد باز بماند.» (Expert: wording of the source.) Same box: «پس از کوئنچ یخ راه خروج را بست» reads "after the quench of ice" → «پس از کوئنچ، یخ راه خروج را بست».

**16 (MISLEADING), safety** e:56. Now: «خود مخزن خلأ هم دریچه تخلیه دارد». Problem: for a vacuum vessel «تخلیه» is evacuation, so this names the pump port, and «دریچه پمپ» stands on the page before. Corrected: «خود مخزن خلأ هم به قطعه جداگانه‌ای برای رها کردن فشار اضافی نیاز دارد، چون …».

**17 (MISLEADING), safety** e:37. Now: «چند ده گرم زغال جای زیادی برای اطمینان باقی می‌گذارد». Problem: a promise built on the capacity for hydrogen, one clause after the text says that helium is held less; the plan says that no capacity for helium was found. Corrected: «ظرفیت برای هلیوم کمتر است و به دما و فشار بستگی دارد. پس این مقایسه فقط مرتبه بزرگی را نشان می‌دهد؛ مقدار زغال را باید با داده هلیوم در همین دما و فشار تعیین کرد.»

**18 (MISLEADING), safety** e:52. Now: «بدترین حادثه معتبر». Problem: «معتبر» is valid, creditable (a document); word-for-word "credible". Corrected: «بدترین حادثه‌ای را که می‌تواند رخ دهد معین کنید».

**19 (MISLEADING), safety** b:32. Now: «پس ۳ میلی‌متر کافی است.» Problem: a verdict on a pressure wall from two hand formulas; the caution comes only at b:62 and for the other wall. Corrected: «پس در این حساب ساده، ۳ میلی‌متر برای هر دو نیرو کافی است؛ جوش‌ها و سوراخ‌ها در آن نیامده‌اند.» z:105 «و می‌پذیریم» → «و از ۳ بزرگ‌تر است؛ پس این شرط برقرار است».

**20 (MISLEADING), safety** z:93 (3). Now: «حمام بی‌مشکل است.» Problem: a promise; the bath still boils off. Corrected: «آهنربای با حمام هلیوم در این دو ساعت فقط چند لیتر از ۱۵۰۰ لیتر خود را تبخیر می‌کند.»

**21 (MISLEADING)** «سردساز می‌ایستد»: main:7, j:1, j:66, h:48, f:58, j:72, z:3, figure labels «روز پس از ایستادن سردساز», map figure «سردساز ایستاده», glossary 707. Problem: «ایستادن» is also "to stand"; «سردساز ایستاده» in the map is simply a standing cooler. Two forms for two things: the event «از کار افتادن», the state «خاموش» (table 25.6 already has it). Corrected: main:7 «اگر سردساز از کار بیفتد، این آهنربا چند روز در ۳ تسلا می‌ماند؟»; j:1 «سردساز از کار می‌افتد: آهنربا چند روز می‌ماند؟»; map «سردساز خاموش: چند روز؟»; axis «زمان پس از خاموش شدن سردساز (روز)». j:72: «اگر فقط طبقه دوم سردساز از کار بیفتد و طبقه اول سالم بماند، …».

**22 (MISLEADING)** «سرمای بخار», «نیمی از سرمای بخار»: j:22, j:40, j:42, j:66, z:3, z:157, figure labels «همه، نیمی، هیچ». Problem: cold is not a quantity that the shield "receives"; $h_g$ is defined as heat that the gas takes up. «نیمی از بخار» is one slip away and means half of the gas. Corrected j:22: «$\eta$ نسبت گرمایی است که بخار واقعاً از سپر می‌گیرد به بیشترین گرمایی که می‌تواند تا دمای سپر بگیرد». Name it «بازده خنک شدن سپر با بخار» in j:42, z:157. Key idea j:66: «اگر بخار نیمی از گرمایی را که می‌تواند از سپر بگیرد واقعاً بگیرد، زمان ماندگاری طرح ما حدود ده روز است.» Figure labels: $\eta=1$, $\eta=0.5$, $\eta=0$.

**23 (MISLEADING)** «سر سرد» has two meanings: the cold END of the lead (f:12 to f:28, f:69, z:189) and the cold HEAD of the cooler (g:25, g:43, g:58, j:14), which is never defined. The figure already says «انتهای سرد». Corrected: in lesson f and z:189 «انتهای سرد» and «انتهای گرم»; g:25 «درون **سر سرد**، یعنی بخشی از سردساز که در گلوگاه آهنربا جای دارد، …». Add the glossary row.

**24 (MISLEADING)** «نشت» for gas and for heat without a noun beside it: e:50 «این صد هزار برابر نشت عادی است» (after a page about gas leaks), h:53 «با نشت ۱٫۰ وات», m:60 «۱٫۳ وات نشت», z:62, z:97. Corrected: «نشت گرمایی» in every one of these; e:50 «این گرما صد هزار برابر نشت گرمایی در کار عادی است». Key idea j:66 «نشت گرمایی هلیوم» → «نشت گرمایی به هلیوم».

**25 (MISLEADING)** a:39, key idea. Now: «سردساز در دمای سپر بسیار بیشتر از ۴٫۲ کلوین گرما می‌گیرد». Problem: reads "takes heat much above 4.2 kelvin". Corrected: «زیرا توان سرمایشی سردساز در دمای سپر بسیار بزرگ‌تر از توان سرمایشی آن در ۴٫۲ کلوین است».

**26 (MISLEADING)** g:43, g:58. Now: «مدل ۱٫۵ واتی پس از ۱۴ ماه هیچ حاشیه‌ای ندارد.» Problem: the loss was reported as LESS than 10 per cent and AT MOST 5 per cent; both upper limits together are the worst case, not the state after 14 months. Corrected: «اگر هر دو افت به بیشترین مقدار گزارش‌شده برسند، برای مدل ۱٫۵ واتی پس از ۱۴ ماه حاشیه‌ای نمی‌ماند.»

**27 (MISLEADING)** g:41, g:56, g:58, g:64, g:69, h:18, z:12, z:17. Now: «سردساز پیر می‌شود»، «پیری دو بار ضربه می‌زند»، «افت پیری»، «توان نو». Problem: a nickname in a heading, a key idea and a question; «دو بار» beside heat loads; «توان نو» is "new power"; the loss at high ambient temperature is not ageing at all. Corrected: heading «توان سرمایشی با کارکرد کم می‌شود»; g:58 «کارکرد دو اثر دارد: توان سرمایشی کم می‌شود، و سپر گرم‌تر گرمای بیشتری به جرم سرد می‌رساند.»; g:56 «سردساز کارکرده در هر دو طبقه ۸۵٫۵ درصد توان سرمایشی سردساز نو را دارد.»; g:64 «پس از کم کردن افت ناشی از کارکرد و دمای محیط»; h:18 «توان سرمایشی سردساز کم شده یا …».

**28 (MISLEADING)** «توان» of the cooler: table 25.4 header «توان در ۴٫۲ کلوین», g:43 «افت توان», g:74, m:52, m:54, h:7, z:154. Problem: the same machine takes 7 kW of electric power; settled: «توان سرمایشی». Corrected: «توان سرمایشی در ۴٫۲ کلوین»، «افت توان سرمایشی». g:74 also lost its verb: «توان سرمایشی سردساز ۱٫۴ وات و بار آن ۱٫۰ وات است. ۰٫۴ وات باقی‌مانده را چه کنیم؟»

**29 (MISLEADING)** i:21. Now: «شکاف سپر … دو لبه دارد». Problem: meant as "cuts both ways", but a slit literally has two edges, and d:56 has just spoken of «دو لبه روی هم». Corrected: «به همین دلیل شکاف سپر، که در @sec-ch25-d-blanket دیدیم، هم سود دارد و هم زیان: جریان گردابی سپر را کم می‌کند، ولی میدان بیشتری را به مخزن هلیوم می‌رساند.»

**30 (MISLEADING)** i:62. Now: «حالا کلید سردساز را می‌زنیم». Problem: «کلید را زدن» is normally to switch ON. Corrected: «حالا سردساز را خاموش می‌کنیم».

**31 (MISLEADING)** i:36 to i:42. Now: «در هر چرخه نیم‌ساعتی: [فرمول 1.96 kJ] باقی می‌ماند.» Problem: the verb is cut off behind the display and can be read "is left of the reserve". Corrected: before the display «گرمایی که سردساز در هر چرخه نیم‌ساعتی نمی‌تواند بگیرد:»; after it «در حمام، این گرما حدود ۰٫۸ لیتر هلیوم تبخیر می‌کند.» Then «سردساز ۰٫۴۱ وات را پس می‌گیرد: در ۱۲ ساعت ۱۸ کیلوژول» → «سردساز با حاشیه ۰٫۴۱ وات در ۱۲ ساعت ۱۸ کیلوژول از این گرما را می‌گیرد».

**32 (MISLEADING)** d:3. Now: «گرما کمتر نمی‌شود، بیشتر می‌شود.» Problem: more than what? Than without insulation, or than with fewer layers? Figure 25.5 shows less heat for every added layer. Corrected: «گرمای رسیده به سپر از مقداری که با ۳۰ لایه شل اندازه گرفته بود بیشتر است.» Also «تابش را به $1/(N+1)$ می‌رساند» → «گرمای تابشی را به $1/(N+1)$ مقدار بدون لایه می‌رساند».

**33 (MISLEADING)** d:38. Now: «اگر خلأ خراب شود، این پتو گرما را تا یک‌چهارم و اگر هوا وارد شود تا یک‌هفتم سطح برهنه پایین می‌آورد.» Problem: both conditions are the same event for the reader; «تا یک‌چهارم» is BY or TO. Corrected: «اگر خلأ خراب شود، گرمایی که به سطح دارای این عایق می‌رسد یک‌چهارم گرمای سطح برهنه است و در حالتی که هوا وارد شود یک‌هفتم آن.» and say which gas or pressure the first case has.

**34 (MISLEADING)** f:36, caption of figure 25.7. Now: «سیم نازک‌تر از آن زود داغ می‌شود. … سیم بهینه هنوز سه‌چهارم گرما را می‌رساند. … مقاومت آن در ۲۷۳ کلوین صد برابر ۴ کلوین است.» Problem: nothing in the figure is about time («زود»); three quarters of which heat; a resistance equal to 100 times 4 kelvin. Corrected: «سیم نازک‌تر از آن به دمای بسیار بالا می‌رسد. وقتی جریان قطع است، سیم بهینه هنوز سه‌چهارم گرمای حالت ۵۰۰ آمپر را می‌رساند. … یعنی مقاومت ویژه آن در ۲۷۳ کلوین صد برابر مقاومت ویژه آن در ۴ کلوین است.»

**35 (MISLEADING)** f:62, key idea. Now: «زیرا در فلز رسانندگی برق و گرما به هم گره خورده‌اند». Problem: a picture in a key idea; the relation is not stated. Corrected: «زیرا در فلز، حاصل‌ضرب مقاومت ویژه و رسانندگی گرمایی فقط به دما بستگی دارد (قانون ویدمان–فرانتس)». The heading f:10 «دو گرما در یک سیم» → «رسانش و گرمای ژول در رابط جریان».

**36 (MISLEADING)** j:52. Now: «پس ۱۰ روز عددی محتاطانه است، نه یک حد اثبات‌شده؛ اتصال ضعیف بخار به سپر آن را کوتاه‌تر می‌کند.» Problem: «محتاطانه» says that the truth is not worse, the second half says that it can be (3.7 days in table 25.6). The hospital reads the first half. Same in z:5. Corrected: «پس ۱۰ روز یک برآورد است، نه حد پایین: عایق بهتر آن را بلندتر و اتصال ضعیف بخار به سپر آن را کوتاه‌تر می‌کند.»

**37 (MISLEADING)** title, main:1 (and `outline/chapters.yml`, coordinator). Now: «آهنرباهای بدون هلیوم و سردساز». Problem: reads "magnets without helium and without a cryocooler", the opposite of the chapter; and the magnets taught have a few litres. Corrected: «مهندسی کرایوستات و سرماسازی: سردساز و آهنرباهای کم‌هلیوم».

## UNCLEAR

**38 (UNCLEAR)** «پتو» used as a term: headings d:5 and d:23, d:7 to d:38, caption d:21, question d:65, d:56, z:28, figure label «پتوی نصب‌شده». Problem: a nickname for «عایق چندلایه», never introduced; the first sentence can be read as a real blanket. Corrected: headings «دو راه گرما در عایق چندلایه»، «چرا عایق فشرده بد است؟»; caption, question and table «عایق چندلایه»; label «عایق نصب‌شده، اندازه‌گیری». If the workshop word is wanted, once in d:7: «هر تکه دوخته‌شده این عایق را در کارگاه پتو می‌نامند».

**39 (UNCLEAR)** «پل»: heading a:15, a:19, question a:46, answer z:79, e:77, heading j:14. Problem: a comparison that became a term. The question asks «کدام پل‌ها» and the answer lists «تابش», which is no bridge. Corrected: heading «سه مسیر رسانش»; a:19 «هیچ قطعه‌ای بدون اتصال به سپر از دیواره گرم به جرم سرد نمی‌رسد»; a:46 «گرما از کدام راه‌ها بیشتر به هلیوم می‌رسد؟»; j:14 «سردساز خاموش خودش گرما را هدایت می‌کند».

**40 (UNCLEAR)** main:27 and the map figure. Now: «نخست ساختمان را می‌سازیم». Problem: «ساختمان» is the building, and is used so in e:53 and z:97 («بیرون ساختمان»). «راه‌های دیگر ورود گرما را می‌بندیم» is also not possible. Corrected: «نخست ساختار کرایوستات را طراحی می‌کنیم: … سپس گرمایی را که از راه‌های دیگر می‌رسد کم می‌کنیم.» Map: «ساختار».

**41 (UNCLEAR)** j:18, heading. Now: «چه چیزی سپر را نگه می‌دارد؟» Problem: asks what carries it. Corrected: «چه چیزی سپر را سرد نگه می‌دارد؟» In j:20 «اگر هیچ چیز نبود» → «اگر هیچ چیز سپر را خنک نمی‌کرد».

**42 (UNCLEAR)** b:14, caption. Now: «فشار جو دیواره بیرونی را فشرده و دیواره تونل را کشیده می‌کند. … خط افقی فشار جو است.» Problem: «فشرده و» needs a second reading; the line is the ratio 1. Two pictures: begin with «راست:». Corrected: «راست: صفحه‌های انتهایی فشار کمانش دیواره بیرونی را بیش از بیست برابر می‌کنند؛ نقطه، دیواره ۸ میلی‌متری ما است و روی خط افقی فشار کمانش با فشار جو برابر است. چپ: فشار جو در دیواره بیرونی تنش فشاری و در دیواره تونل تنش کششی می‌سازد.» The same order for c:23.

**43 (UNCLEAR)** b:34, heading. Now: «دیواره بیرونی کمانش می‌کند». Problem: says that the wall of the design collapses. Corrected: «خطر کمانش دیواره بیرونی».

**44 (UNCLEAR)** «حاشیه» for a ratio (b:32 «حاشیه بیش از بیست برابر است») and for a difference in watts (everywhere else). e:23 uses «حاشیه سردساز» two lessons before it is defined. Corrected b:32: «این مقدار بیش از بیست برابر تنش موجود است»; e:23 add «(حاشیه: توان سرمایشی سردساز منهای بار گرمایی)»; b:62 «نیز جا بماند» → «نیز ذخیره‌ای بماند».

**45 (UNCLEAR)** c:1, c:7, c:19. Now: «محکم برای بار، بد برای گرما»؛ «تکیه‌گاه وزن را می‌برد و شتاب حمل‌ونقل را». Problem: «بار» is mechanical here and thermal in g; «می‌برد» reads "takes away". Corrected: heading «تکیه‌گاه: تحمل نیرو با کمترین گرما»; «تکیه‌گاه باید وزن جرم سرد و نیروی ناشی از شتاب حمل‌ونقل را تحمل کند». In c write «نیرو», in g «بار گرمایی» at first use.

**46 (UNCLEAR)** c:72. Now: «تکیه‌گاه خوب نسبت انتگرال رسانندگی به تنش مجاز کوچکی دارد.» Problem: «کوچکی» arrives after «تنش مجاز» and is taken with it. Corrected: «برای تکیه‌گاه، ماده‌ای مناسب است که در آن نسبت انتگرال رسانندگی گرمایی به تنش مجاز کوچک باشد.»

**47 (UNCLEAR)** e:37, e:67. Now: «نشت مرزی ما»؛ «نشتی در حد توان نشت‌یاب». Problem: "border leak"; «توان» as ability or power. Corrected: «نشت $10^{-10}$ پاسکال متر مکعب بر ثانیه»; «نشتی برابر کوچک‌ترین مقداری که نشت‌یاب نشان می‌دهد». e:33 «به سختی می‌بیند» → «به زحمت نشان می‌دهد».

**48 (UNCLEAR)** f:46 against g:23. Now: «این گرما به طبقه اول می‌رسد». Problem: the two stages of the cooler are explained only in the next lesson. Corrected: «این گرما به سپر می‌رسد، که سردساز آن را در حدود ۵۰ کلوین می‌گیرد».

**49 (UNCLEAR)** d:21, caption. Now: «پتوی واقعی بیش از رابطه تابش خالص گرما می‌رساند». Problem: compares insulation with a formula; and both curves are calculated, only the dot is measured. Corrected: «فاصله دو منحنی گرمایی است که از تماس لایه‌ها می‌گذرد. نقطه، اندازه‌گیری روی عایق نصب‌شده است.»

**50 (UNCLEAR)** f:7, f:3. Now: «جفت سیم چند برابر توان سردساز …: یک‌دهم، یک برابر، یا سی برابر؟»، «گرمای اتاق پایین نیاید». Problem: "how many times … a tenth"; up and down for warm and cold are not yet introduced. Corrected: «گرمایی که جفت سیم می‌رساند چه نسبتی با توان سرمایشی سردساز ۱٫۵ واتی دارد: یک‌دهم آن، برابر آن، یا سی برابر آن؟»; «گرمای کمتری از اتاق به هلیوم برسد».

**51 (UNCLEAR)** Sentences without a verb. f:42 «جفت سیم ما ۱٫۱ وات و هنگام شارژ ساعتی ۱٫۵ لیتر هلیوم»; h:59 «۰٫۷ لیتر نیم ساعت.»; h:61 «۵ ساعت اندازه‌گیری شد». Corrected: «جفت سیم ما ۱٫۱ وات می‌رساند و هنگام شارژ در هر ساعت ۱٫۵ لیتر هلیوم تبخیر می‌کند»; «با ۰٫۷ لیتر این زمان نیم ساعت است»; «زمان ماندگاری ۵ ساعت اندازه‌گیری شد».

**52 (UNCLEAR)** h:61. Now: «چنین آهنربایی پیش از کوئنچ خودش میدان را پایین می‌آورد». Problem: "before its own quench"? And does it apply to all of them? Corrected: «سامانه کنترل چنین آهنربایی میدان را، پیش از آنکه کوئنچ رخ دهد، پایین می‌آورد».

**53 (UNCLEAR)** i:30, i:32. Now: «جریان گردابی در میدان ۳ تسلا نیرو می‌بیند»؛ «بسامدهای ممنوع را در برنامه اسکن می‌بندد». Corrected: «میدان ۳ تسلا به جریان گردابی نیرو وارد می‌کند»; «نرم‌افزار دستگاه اجازه نمی‌دهد گرادیان در این بسامدها کار کند».

**54 (UNCLEAR)** j:59, z:7. Now: «زنگ خطر خاموشی سردساز، فشار و سطح هلیوم از راه دور به مرکز خدمات برسد. قرارداد قطعه را در ۷ روز برساند»؛ «قرارداد قطعه در ۷ روز». Problem: an alarm of three things or an alarm and two readings; a contract that carries a part. Corrected: «خاموش شدن سردساز و مقدار فشار و سطح هلیوم خودکار به مرکز خدمات گزارش شود. در قرارداد نوشته شود که قطعه حداکثر در ۷ روز می‌رسد، نه ده روز.» z:7: «رسیدن قطعه حداکثر در ۷ روز، طبق قرارداد».

## WISH

**55 (WISH)** main:21, h:65, h:67, h:71, table 25.5. «آهنربای پر از هلیوم»، «آهنربای حمام»، «حمام معمول»، «حمام» alone. The sealed magnet also contains helium. One name: «آهنربای با حمام هلیوم», defined in h:7: «سیم‌پیچ‌ها در **حمام هلیوم**، یعنی در مایع جوشان، قرار دارند».

**56 (WISH)** z:9 to z:20, table 25.8, read alone. «کمانش با ضریب ۵٫۵» → «فشار کمانش ۵٫۵ برابر فشار جو»; «جریان گردابی کوتاه‌تر» → «جریان گردابی زودتر واپاشی می‌کند»; «تابش گرم؛ حادثه خلأ» → «کاهش تابش؛ کاهش گرما هنگام از دست رفتن خلأ»; «آب‌بندی» → «درزهای بی‌نشت» (there is no water).

**57 (WISH)** Percentages and shares whose whole can be added cheaply. j:52 «روزی حدود ۳ درصد هلیوم» → «روزی حدود ۳ درصد گنجایش مخزن»; i:44 and z:109 «۱۴ درصد زمان با ۳ وات» → «اسکن ۳ واتی فقط در ۱۴ درصد زمان»; m:26 «هر تسمه فقط $\sin30^\circ$ کشش خود را در آن جهت دارد» → «مؤلفه پهلویی نیروی هر تسمه برابر است با کشش آن ضرب در $\sin30^\circ$»; g:43 «۱۵ درصد دیگر بگیرد» → «توان سرمایشی را ۱۵ درصد دیگر کم کند».

**58 (WISH)** z:5, j:10. «حساب او فقط سردساز را می‌دید»، «هادی سه چیز را ندید». Corrected: «او فقط نشت گرمایی هنگام کار سردساز را حساب کرده بود»; heading «سه چیز که در حساب هادی نبود». c:66 «پیش‌کشیدگی» stands only in the heading: add «این کشش آغازین **پیش‌کشیدگی** نام دارد» or drop the word.

## Checked and good

«تنش», «کشش», «فشار» and «کمانش» are kept apart in lesson b; «طبقه» has only the meaning of a stage in this chapter (no storey), only its first use is too early (48). «تسمه» and «تکیه‌گاه» are used consistently. «ماندگاری» is defined on the first page and answers the same quantity at the end. «مخزن خلأ» and «مخزن هلیوم» are clear; «مخزن» alone is safe except in h:32 and in e:56 (14, 16).

## The 17 new glossary rows

| Row | Change |
|---|---|
| 695 vacuum vessel | «دیواره بیرونی» is wrong: the bore tube and the end plates belong to it. → «پوسته بسته بیرونی کرایوستات، شامل دیواره تونل گرم و صفحه‌های انتهایی، که خلأ را نگه می‌دارد و فشار جو را تحمل می‌کند.» |
| 696 buckling | «زیر فشار» is pressure or compression, and bars buckle too. → «تغییر شکل ناگهانی قطعه‌ای نازک یا باریک زیر تنش فشاری، که می‌تواند پیش از رسیدن تنش به حد تسلیم رخ دهد.» |
| 697 suspension strap | the material is that of this design. → «تسمه‌ای کششی، معمولاً از کامپوزیت الیاف شیشه و اپوکسی، …» |
| 698 heat intercept | «گرما … را می‌گیرد تا نرسد» promises all of it. → «اتصال تکیه‌گاه، گلوگاه یا سیم به سپر، تا بخش بزرگ گرمای رسانشی پیش از رسیدن به جرم سرد گرفته شود.» |
| 699 cryopumping | «پمپ سرمایی» is the machine (cryopump); the row defines a process. → «پمپ‌کردن سرمایی»: «گیر افتادن مولکول‌های گاز روی سطح بسیار سرد، که فشار گاز را پایین می‌آورد.» |
| 701 getter | → «ماده‌ای که مولکول‌های گاز باقی‌مانده در خلأ را به خود می‌گیرد و نگه می‌دارد؛ در کرایوستات معمولاً زغال فعال سرد.» (not every getter is porous) |
| 702 current lead | good |
| 703 capacity map | good |
| 704 recondensation | «سطح سرد سردساز» stumbles → «مایع شدن دوباره بخار هلیوم روی طبقه دوم سردساز، درون همان مخزن.» |
| 705 sealed magnet | «آهنربایی که چند لیتر هلیوم آن …» is a broken clause and «مهروموم» defines itself. → «آهنربایی با چند لیتر هلیوم در مداری بسته که در کار عادی و پس از کوئنچ هلیوم از آن بیرون نمی‌رود.» |
| 706 thermosiphon | «مداری بسته که در آن مایع سنگین‌تر پایین می‌آید و مخلوط سبک‌تر مایع و بخار بالا می‌رود؛ گرانش، بدون پمپ، گردش را برقرار می‌کند.» |
| 707 ride-through time | differs from the text (time to the lowest level). → «مدت میان خاموش شدن سردساز و رسیدن آهنربا به حدی که باید میدان آن را پایین آورد.» |
| 708 relief valve | good |
| 709 rupture disc | add «و پس از آن باید تعویض شود» |
| 700 outgassing, 713 neck, 714 pulse tube | good |

Missing rows: cold head «سر سرد»; helium bath «حمام هلیوم»; safety factor «ضریب ایمنی»; allowable stress «تنش مجاز»; Wiedemann–Franz law «قانون ویدمان–فرانتس».

## Print faults

1. Figure 25.6 (p. 20): the white box of the label $10^{-10}$ interrupts the green line, which is the line of $10^{-11}$, and the label $10^{-11}$ covers the end of the limit line. The reader gives each label to the wrong line. Put each label at the right end of its own line.
2. Figure 25.11 (p. 34): «هیچ» in the left panel touches the axis and the curve; solved by the labels of row 22.
3. Figure 25.8 (p. 26): the values of the dashed lines stand only in the caption, «از سرد به گرم»; print 0, 20, 40, 60 W on the lines.
4. Table 25.4 (p. 26): $1.24-1.25$ is printed as $0.00$; write $-0.01$ or say that the values are rounded.
5. h:53: the text says ۱٫۰ وات, the display divides by 1.02. Use one value.
6. Table 25.5 (p. 29): words in the column of litres. «کمتر از یک درصد حمام» → «—», with the statement in the column «وضعیت».
7. Captions of tables 25.9 and 25.10 have no full stop.
8. Data table z:146 «جاده در آیین‌نامه حداکثر $1g$» against c:7 (0.8 and 0.5): name the direction of the 1 g.
9. Large empty spaces at the foot of pp. 16, 21, 22 and 24, before a figure or a display. Not a fault of the text.

## New recurring faults for all writers

1. **Read the equation aloud term by term.** «سه جمله با هم برابر می‌شوند», «در سپر می‌ماند»: in a steady state nothing "stays"; say which heat enters and which leaves.
2. **«ایستادن» of a machine** is also "to stand": the event «از کار افتادن», the state «خاموش».
3. **«سر» of a wire beside «سر سرد» of a cooler:** ends are «انتها».
4. **Cold is not a quantity.** Write who takes heat from whom, not «سرما می‌گیرد».
5. **«تخلیه»** is venting and evacuation: beside a vacuum name what is let out.
6. **A share in a key idea names its whole** («گرمای تسمه‌ها», not «گرمای جرم سرد»).
7. **«محتاطانه»** only if every other assumption can make the result better, not worse.
8. **A verb after a displayed formula** gets lost: finish the sentence before the display.
9. **A title «X بدون A و B»** denies B as well.

## Nicknames for `outline/picture-words.yml`

| Nickname | Term |
|---|---|
| پتو | عایق چندلایه |
| پل (for a support, neck or wire) | مسیر رسانش؛ تکیه‌گاه، گلوگاه، سیم |
| سردساز پیر، پیری، افت پیری | افت توان سرمایشی با کارکرد |
| سردساز ایستاده، ایستادن سردساز | سردساز خاموش؛ از کار افتادن سردساز |
| سرمای بخار | گرمایی که بخار می‌گیرد |
| نیرو می‌بیند | نیرو به آن وارد می‌شود |
| به هم گره خورده‌اند | the relation itself |
| نشت مرزی | the value of the leak |
| عمق پوست (without ی) | عمق پوستی |
| بیمه روز حادثه، ذخیره روز حادثه (outside a scene) | کاهش گرما هنگام از دست رفتن خلأ؛ ذخیره هلیوم |

## What I did not check

- The numbers, except: equation 25.4 for 10 layers (18 mW/m²), the strap share against table 25.11, the drawn range of figure 25.8, and simple ratios. No source was opened (no web); rows 7, 15 and 33 need the expert's look at the source.
- The melting point of hydrogen is from memory; the statement on its vapour pressure is that of chapter 10 and of the note in the list of references.
- The English code blocks and the reference list were only looked at. Printed page 46 (image p47), the end of the reference list, was not opened.
