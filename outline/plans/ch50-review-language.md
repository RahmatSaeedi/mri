# Chapter 50, language review

Read: main file, all 12 parts, the words in `diagrams/ch50-*.tex`, pages p08 to p45 of the print. Files are named by their letter (`b:38` = `chapters/50/_50-b-steel.qmd` line 38; `main` = the chapter file; `z` = closing).
Counts: **WRONG 11, MISLEADING 17, UNCLEAR 20, WISH 6** (54 rows). `check_terms.py 50` reports 0 key sentences; none of the faults below is in its lists.

Short answers to the special questions:

1. **Words of volume 7: not yet one meaning each.** Five conflicts with the glossary or finished chapters: «سفتی» (glossary, ch. 5, 23, 30, 53: «سختی»), «فرورفتن» (glossary, ch. 53: «خیز»), «برگه مشخصات» (for a maker's sheet: «برگه داده»), «فشار ۳۶۸ نیوتن» (a force; ch. 53: «پیش‌بار»), «تیتانیم / آلومینیم» (ch. 8, 10, 21, 22, 25: «تیتانیوم / آلومینیوم»). «معیار» has three meanings inside the chapter. Table below.
2. **Answer against question: no.** The summary drops «قله‌به‌قله» and «واقعاً از همان ماده», gives no number for «محکم نگه دارند», and the nut «از ماده دیگر» would allow the stainless insert that the lesson rejects (M1, M2).
3. **Measured / calculated / assumed: mostly separated**, five failures: W1, W2, W3, M3, M4.
4. **Comparisons:** W6, W7, M5, M6, M7. The phrase "N times lighter" does not occur.
5. **Title: good.** It names the subject and is true for the whole chapter; keep. The print still shows the old title, and `chapters/51-precision-machining-3dprint.qmd:17` still quotes it.
6. **Contact with a person:** no sentence gives permission outright. Four should be tightened: M8 to M11.
7. **Print:** section "Print faults".

## WRONG

**W1** b:38. Now: «با عدد برگه مشخصات فقط ۹ به دست می‌آمد؛ مقدار واقعی حدود نود برابر آن است.» Problem: 863 is not a real value. It is calculated, with permeabilities measured on other bolts of another size (z:150 says so). Corrected: «با عدد برگه داده فقط ۹ به دست می‌آمد. با نفوذپذیری‌هایی که در یک مقاله روی پیچ‌های دیگری از فولاد ۳۰۴ اندازه گرفته‌اند، نتیجه محاسبه حدود نود برابر می‌شود.»

**W2** b:34, table row in bold. Now: «سر و رزوه اندازه‌گیری‌شده … 863». Problem: reads as if 863, or Zohreh's bolt, had been measured. Corrected row name: «**سر و رزوه با عددهای مقاله**»; add to the caption: «ستون آخر محاسبه است.»

**W3** c:19. Now, heading: «عددهای آزمون زهره». Problem: the table below is calculated («همه عددها محاسبه‌اند»); nobody has weighed anything yet. Corrected: «پیش‌بینی خوانش ترازو». In c:21 «زهره … برمی‌دارد» → «زهره برای آزمون، یک مکعب ۱۲ میلی‌متری … در نظر می‌گیرد».

**W4** j:47. Now: «خوانش ۲۵ یعنی پیچ در بودجه می‌گنجد، ولی تیتانیم این استاندارد نیست.» Problem: the last clause says "titanium is not this standard"; it has no sense. Corrected: «خوانش ۲۵ یعنی اثر مغناطیسی پیچ در سهم آن می‌گنجد، ولی نشان نمی‌دهد که پیچ از تیتانیوم است؛ خوانش پیچ تیتانیومی باید نزدیک ۱ میلی‌گرم باشد.»

**W5** j:29. Now: «فقط بسته‌ای که آزمون را بپذیرد». Problem: the batch accepts the test; it must be the reverse. Corrected: «فقط بسته‌ای که در آزمون پذیرفته شود».

**W6** d:54, key idea. Now: «ماده با $\sqrt E/\rho$ بزرگ‌تر سبک‌تر است». Problem: the beam is lighter, not the material; the lesson's own table shows it (PEEK has the lower density and the heavier beam). Corrected: «تیری که از ماده‌ای با $\sqrt E/\rho$ بزرگ‌تر ساخته شود سبک‌تر است».

**W7** a:47. Now: «مشکل این نیست که همه کره به یک اندازه جابه‌جا شود. جابه‌جایی یکسان را می‌توان …». Problem: the sphere does not move; the field changes. Corrected: «مشکل این نیست که میدان همه کره به یک اندازه تغییر کند. تغییر یکسان را می‌توان با تغییر بسامد فرستنده جبران کرد. مشکل این است که تغییر میدان در بخشی از کره مثبت و در بخشی منفی است و نزدیک پیچ با مکان بسیار سریع عوض می‌شود.»

**W8** j:13; j:26 (header); h:20; g:53. Now: «هر پیچ ۳۶۸ نیوتن فشار»، «فشار ۳۶۸ نیوتن»، «نیروی فشار هر پیچ»، «فشار در سرما بیشتر می‌شود؟». Problem: «فشار» is pressure, in pascals; newtons are a force. The bolt itself is in tension. Corrected: h:20 «نیروی کششی لازم در هر پیچ، یعنی **پیش‌بار** آن:»; j:13 «وظیفه: پیش‌بار ۳۶۸ نیوتن در هر پیچ، یعنی تنش ۱۸ مگاپاسکال، برای یک سال»; j:26 «پیش‌بار ۳۶۸ نیوتن را تأمین می‌کند؟»; g:53 «پیش‌بار پیچ در سرما بیشتر می‌شود یا کمتر؟».

**W9** c:38. Now: «پیچی با پاسخ معلوم را هر بار بسنجید تا فاصله و ترازو عوض نشده باشند.» Problem: weighing a bolt does not keep the distance constant, it shows a change. Corrected: «پیچی با خوانش معلوم را هر بار بسنجید. اگر خوانش آن عوض شده باشد، فاصله یا ترازو تغییر کرده است.»

**W10** e:20. Now: «ماده دیگری مشکل را حل نمی‌کند؛ **شکل** آن را حل می‌کند.» Problem: false in general. The reason given holds for metals only; some ceramics (for example aluminium nitride, from memory) conduct heat well and insulate. Corrected: «عوض کردن یک فلز با فلز دیگر این مشکل را حل نمی‌کند؛ تغییر **شکل** ورق آن را کم می‌کند.»

**W11** h:20. Now: «پیچ وارونه تیر است: طول آن ثابت مانده و نیرو با زمان کم می‌شود.» Problem: reads "the bolt is an upside-down beam". Corrected: «وضع پیچ عکس وضع تیر است: در تیر، بار ثابت است و تغییر شکل زیاد می‌شود؛ در پیچ، طول ثابت است و نیرو کم می‌شود.»

## MISLEADING

**M1** z:3. The question is repeated in other words. Corrected: «پرسش این بود: این چهار پیچ را از چه ماده‌ای بسازیم که با هم میدان کره را کمتر از ۲۰ [ppm]{.ltr} قله‌به‌قله تغییر دهند و قاب را محکم نگه دارند، و چگونه بفهمیم پیچ تحویلی واقعاً از همان ماده است؟»

**M2** z:5 to 7. Three gaps: the nut «از ماده دیگر» (a stainless insert is also another material, and j:39 rejects it); no number for the strength; «قطعه تحویلی را آهنربای روی ترازو می‌سنجد» does not answer "is it the same material". Corrected: «**از تیتانیوم رده ۲، با مهره برنجی از بسته‌ای که با ترازو آزموده شده است.** در محاسبه ما چهار پیچ ۰٫۴ [ppm]{.ltr} قله‌به‌قله می‌سازند. پیش‌بار لازم در هر پیچ تنش ۱۸ مگاپاسکال می‌سازد، در برابر حد تسلیم ۲۷۵ در برگه داده؛ ولی چون قاب چاپی خزش دارد، پیش‌بار باید پس از یک هفته و یک ماه وارسی شود.» and «**هیچ آزمونی به تنهایی نشان نمی‌دهد که پیچ از همان ماده است.** ترازو اثر مغناطیسی را می‌سنجد: جمع دو خوانش باید حداکثر ۲۵ میلی‌گرم باشد و برای تیتانیوم نزدیک ۱. چگالی خانواده ماده را نشان می‌دهد و رده و استحکام را فقط گواهی بسته یا آزمون کشش.»

**M3** h:12, h:14, creep figure, z:139. The value 1860 is «در برگه» in the text and «عدد برگه مشخصات» in the figure, but «اندازه‌گیری [@fischbach2023creep]» in the data table, and the caption says both ends of the curve are from the paper. One of these is wrong. The note in `refs.bib` only says "1040 MPa against 1860 MPa": the writer must look. If it is the maker's value quoted in the paper: z:139 «$1.86$ برگه داده، به نقل از مقاله؛ $1.04\ \mathrm{GPa}$ پس از ۱۷۰ ساعت، اندازه‌گیری».

**M4** b:30. Now: «ورق سردکارشده» as the name of a bolt state. No bolt is made of sheet: it is a bolt calculated with the sheet's value. Corrected: «پیچی با نفوذپذیری ورق سردکارشده».

**M5** d:50. Now: «سیگنال به نوفه تا ۸۹ درصد کم شد.» "By" or "to" 89 per cent? The bib note says "loss up to 89 per cent". Corrected: «در بدترین حالت ۸۹ درصد سیگنال به نوفه از دست رفت، یعنی ۱۱ درصد آن ماند.»

**M6** g:33. Now: «میان آن‌ها ۱ میلی‌متر فاصله باز می‌شود.» The 1 mm is the difference of the two diameters (60 × 1.71 % = 1.03 mm). A centred washer has half of it on each side. Corrected: «اختلاف دو قطر ۱ میلی‌متر می‌شود، یعنی حدود نیم میلی‌متر فاصله در هر طرف.»

**M7** g:43. Now: «کامپوزیت … حدود یک‌بیستم فولاد گرما می‌آورد.» Equal in what? Corrected: «با نیرو و طول برابر، گرمایی که تسمه کامپوزیت شیشه و اپوکسی میان ۴٫۲ و ۵۰ کلوین می‌آورد حدود یک‌بیستم گرمای تسمه فولادی است.» The same condition in z:17: «شیشه، با نیرو و طول برابر، یک‌بیستم فولاد».

**M8** i:31, heading. Now: «گردی که از قطعه بی‌خطر بیرون می‌آید». «گردی» is also "roundness", and «قطعه بی‌خطر» is the verdict that the key idea of this lesson forbids. Corrected: «خطر گرد هنگام بریدن قطعه».

**M9** i:38. Now: «پیچ جامد نمی‌سوزد». Reads as a guarantee. Corrected: «پیچ جامد به‌آسانی آتش نمی‌گیرد، ولی براده نازک آن به‌شدت سوختنی است».

**M10** c:42. Now: «میدان آن تا حدود ۹ سانتی‌متر بیش از ۰٫۵ میلی‌تسلا است.» Read backwards: safe beyond 9 cm. Add: «این فاصله حد ایمنی نیست.» And «نباید … کنار آن بایستد» → «نباید این آزمون را انجام دهد یا به آن نزدیک شود».

**M11** i:40. Now: «رزین کاملاً سخت‌شده دیگر حساس‌کننده نیست. پس پوست باید …». The reader of the group cannot know that a resin is "completely" cured. Add after it: «از ظاهر رزین نمی‌توان فهمید که کاملاً سخت شده است.»

**M12** j:68, key idea; j:7, c:33, d:1, a:47. «معیار» is (1) the combination of properties, (2) the 25 mg, (3) the measure peak-to-peak. In the key idea «همان معیار» therefore points at $\sqrt E/\rho$. Use «معیار انتخاب», «حد پذیرش», «سنجه». Key idea: «… ماده روی کاغذ انتخاب می‌شود، ولی فقط قطعه‌ای در دستگاه به کار می‌رود که خوانش آن در آزمون از حد پذیرش بیشتر نباشد و با ماده ادعاشده سازگار باشد.» c:33 «**حد پذیرش گروه:**»; j:51 «هر چهار خوانش کمتر از حد پذیرش است» and «**پس حد پذیرش به تنهایی کافی نیست …**».

**M13** b:40. Now: «مریم پیشنهاد می‌کند میدان را با همین پیچ‌ها شیم کنیم.» Reads "use the bolts as shims". Corrected: «مریم پیشنهاد می‌کند پیچ‌ها را ببندیم و سپس آهنربا را شیم‌بندی کنیم.»

**M14** c:57, key idea. Now: «می‌توان پذیرفتاری قطعه تحویلی را … سنجید». The balance gives a force that follows $\chi_{\text{eff}}V$; the table above it says «گشتاور مغناطیسی». For a bolt with two different parts no single susceptibility comes out. Corrected: «با آهنربایی روی ترازو می‌توان اثر مغناطیسی قطعه تحویلی را در میدانی نزدیک میدان دستگاه سنجید.»

**M15** b:44 against a:10. «پذیرفتاری مؤثر» is $\chi/(1+N\chi)$ in lesson a and "magnetization over field, with saturation" here. Corrected in b:44: «با منحنی نمونه جوش‌خورده همان مقاله، نسبت مغناطش به میدان در ۵۰ میلی‌تسلا ۸۴ درصد و در ۳ تسلا حدود ۶ درصد مقدار آن در میدان بسیار ضعیف است.»

**M16** Symbols with two meanings, no warning: $\sigma$ = conductivity (e, z:14) and stress (g:19, g:39, z:17, z:18); $\varepsilon$ = permittivity (f) and strain (g:19); $\delta$ = deflection (d) and loss angle (f). Both $\sigma$ stand in one summary table. Add at g:18: «در این درس $\sigma$ تنش است، نه رسانندگی، و $\varepsilon$ کرنش است، نه گذردهی.» and under the summary table: «در سطر ورق رسانا $\sigma$ رسانندگی و در سطر تسمه $\sigma_a$ تنش مجاز است.»

**M17** b:12, b:14, b:50 and lesson g. «سرد» is "at room temperature" in steel forming and "at 4 K" in lesson g. «سر پیچ را از میله سرد می‌کوبند» also reads "cold rod". Corrected b:12: «اگر فلز را در دمای اتاق خم کنید، بکشید یا بکوبید»; b:14: «سر پیچ را در دمای اتاق با کوبیدن میله می‌سازند و رزوه را با نورد. این کار **تغییر شکل سرد** نام دارد: «سرد» یعنی پایین‌تر از دمای بازپخت، نه دمای کرایوستات.»

## UNCLEAR

**U1** h:37. «پیچ خوب در قاب خزنده» = "in a crawling frame" (خزنده: reptile). Also j:39 «نمی‌خزد … قاب می‌خزد». → «حتی پیچ فلزی در قابی که خزش دارد شل می‌شود»; j:39 → «خزش خود پیچ در این تنش و دما ناچیز است، ولی قاب خزش دارد و پیچ ممکن است شل شود».

**U2** g:1 «در سرما ماده دیگری داریم»: literally false. → «ویژگی‌های ماده در دمای پایین». Bridge g:57 → «دمای پایین ویژگی‌های ماده را عوض می‌کند. زمان هم آن‌ها را عوض می‌کند، حتی در دمای اتاق.»

**U3** h:1 «زمان: ویژگی‌ای که در برگه نیست»: time is no property. → «خزش: تغییر شکل پلاستیک با زمان».

**U4** f:1 «دی‌الکتریک: عددی که نوفه می‌سازد»: a number makes no noise. → «دی‌الکتریک: اتلاف در قالب و نوفه سیم‌پیچ».

**U5** j:1 «انتخاب، و اثبات قطعه تحویلی»: a part is not proved. → «انتخاب ماده و آزمون قطعه تحویلی».

**U6** d:48 «برنده، تا وقتی ویژگی ممنوع را نپرسیم»: riddle. → «سبک‌ترین تیر و ویژگی ممنوع آن».

**U7** j:8, j:39, j:68, z:97. «نانوشته» as a noun («ویژگی نانوشته دارد») is a nickname. → step 4 «**خارج از برگه داده:** کدام ویژگی لازم در برگه داده نیست؟»; j:39 «تیتانیوم عیبی دارد که در جدول ویژگی‌ها نیست: **گیر کردن رزوه** …».

**U8** f:3 «مولکول‌های پلاستیک با این میدان می‌چرخند»: molecules in a solid do not rotate freely. → «بخش‌های قطبی مولکول‌های پلاستیک با این میدان اندکی نوسان می‌کنند و ماده گرم می‌شود.»

**U9** f:32 «عامل اتلاف ۰٫۸ و ۲٫۰ درصد» beside 0.024, 0.017, 0.025: two notations, and per cent of what? → «۰٫۰۰۸ و ۰٫۰۲۰».

**U10** f:32 and loss figure. «یک سازنده ۰٫۰۱۷ و دیگری ۰٫۰۲۵ … همان ورق پس از ۴۸ ساعت»: which sheet? In the figure «سازنده اول» is the one the text names second. → «سازنده اول ۰٫۰۲۵ و سازنده دوم ۰٫۰۱۷ می‌نویسد … ورق سازنده اول پس از ۴۸ ساعت در آب به ۰٫۰۴۵ می‌رسد.» «سه درس هست» → «سه نکته هست» («درس» is a lesson of the chapter).

**U11** a:45, c:9, c:25 to 28, j:58. «پیچ با سر ۱٫۸ و رزوه ۱٫۲»، «همه جا 1.02»: a number without its quantity, readable as millimetres. → «نفوذپذیری نسبی: سر $1.8$، رزوه $1.2$». In the caption c:9 add «با سر رو به آهنربا».

**U12** c:3 «پیچی … به دست کششی حس نمی‌شود، ولی چهار تا از آن»: → «کشش پیچی با پذیرفتاری ۰٫۰۲ را با دست حس نمی‌کنیم، ولی در محاسبه ما چهار پیچ از این نوع ۴۷ [ppm]{.ltr} می‌سازند.»

**U13** c:33 «چنین پیچ‌هایی هر جور که مغناطش میان سر و رزوه تقسیم شده باشد، چهارتایی کمتر از …»: spoken style, broken order. → «در مدل ما، اثر چهار پیچ که این حد را رعایت کنند کمتر از ۲۰ [ppm]{.ltr} است، هر طور که مغناطش میان سر و رزوه تقسیم شده باشد.»

**U14** d:3 «آیا این ستون درست است؟»: in a text on loads «ستون» is a pillar. → «آیا ستون استحکام جدول، معیار درستی است؟»

**U15** d:7 «فانتوم با هر بار گذاشتن جای دیگری می‌نشیند»: «بار» is "load" two words earlier. → «زیر این نیرو وسط تیر ۶ میلی‌متر پایین می‌رود. هر دفعه که فانتوم را بگذاریم، در ارتفاع دیگری قرار می‌گیرد.»

**U16** g:23. No verb; «ضریب» was never named. → «میله‌ای آلومینیومی را در نظر بگیرید که دو انتهای آن به قطعه‌ای کامپوزیتی بسته است. از ۲۹۳ تا ۴ کلوین، آلومینیوم ۰٫۴۲ درصد و کامپوزیت در راستای الیاف ۰٫۲۵ درصد کوتاه می‌شود. اگر کامپوزیت بسیار سخت‌تر باشد:»

**U17** g:7 and glossary: «چقرمگی توان ماده برای تحمل ترک است»: «توان» is watts. → «**چقرمگی** ایستادگی ماده در برابر رشد ترک است: ماده چقرمه پیش از شکستن تغییر شکل می‌دهد و ناگهان نمی‌شکند.»

**U18** e:34, e:46, z:43, j:41. «افزایش گرادیان» is «بالاروی» (ch. 15, 28, 31); «زمان جریان گردابی» is «ثابت زمانی جریان گردابی»; «جریان ورق مدت‌ها پس از آن هنوز هست» → «ثابت زمانی جریان ورق حدود هفت برابر مدت بالاروی است». j:41 «جریان گردابی در حدود ۴ میکروثانیه از میان می‌رود» → «با ثابت زمانی حدود ۴ میکروثانیه واپاشی می‌کند» (the writer checks that 4 µs is the time constant).

**U19** i:25 «کنار بیماری که نمی‌تواند خود را بیرون بکشد»: «بیماری» reads "illness". → «کنار یک بیمار که نمی‌تواند خودش از دستگاه بیرون بیاید». i:46 «دستگاه‌هایی که سیم‌پیچ یکپارچه دارند و در فاصله ۱ متری مرکز به کار می‌روند»: who is within 1 m, the solder, the coil or the machine? The writer rebuilds it from the annex.

**U20** m:53 «چگالی چند درصد نامعلوم است؟»: listed trap. → «عدم قطعیت چگالی چند درصد است؟»

## WISH

**S1** main:15 «@sec-ch20 حداکثر ۱۶۰۰ می‌خواهد» → «حداکثر ۱۶۰۰ را می‌پذیرد».
**S2** a:19 «زاویه آن خط»: no line was named. → «$r$ فاصله نقطه از قطعه و $\theta$ زاویه خط واصل آن دو با $B_0$ است».
**S3** e:38, h:14: «دو سر نوار»، «دو سر منحنی» → «دو انتهای نوار»، «نقطه آغاز و پایان منحنی» («سر» is the bolt head here).
**S4** j:57 to 60: «۴۰۳: باز رد می‌شود»، «۱۱: حتی …» have no unit. → «$403\ \mathrm{ppm}$؛ باز رد می‌شود». j:64 «سطر سوم گاه ارزان‌ترین راه است» → «دور کردن قطعه گاه ساده‌ترین راه است».
**S5** j:37 «تیتانیم ۴۳ درصد سبک‌تر از فولاد است» → «چگالی تیتانیوم ۴۳ درصد کمتر از فولاد است».
**S6** One name for one material: table «بافته کربن و اپوکسی / الیاف شیشه یک‌سو و اپوکسی», figure «کامپوزیت کربن / کامپوزیت شیشه», e:16 «پوسته کربنی». Say once «این دو را کامپوزیت کربن و کامپوزیت شیشه می‌نامیم» or change the labels.

## Words of volume 7 (for chapters 51 and 53)

| Concept | Write | Meaning, one only | Not | To change |
|---|---|---|---|---|
| material | ماده | what the part is made of, with its state («فولاد ۳۰۴ بازپخت‌شده») | خاصیت، متریال | ch. 50 is clean |
| kind of material, in a comparison | جنس | only "made of which material" («جنس قالب»), as in ch. 8, 10, 23, 25, 28, 33 | a second term beside «ماده» in a definition or table | ch. 50 does not use it: good |
| part | قطعه | one manufactured object; «قطعه تحویلی» = the one received | «تکه» (piece of a calculation) | none |
| property | ویژگی | susceptibility, density, modulus … | خاصیت، خواص | ch. 51 (old draft), 52 g:28 |
| selection criterion | معیار انتخاب | combination of properties that follows from the task; its formula is «شاخص ماده» | «معیار» for 25 mg | M12 |
| acceptance limit | حد پذیرش | number that decides accept / reject | معیار | M12; ch. 30 has «معیار پذیرش» once |
| acceptance | پذیرش | decision on a delivered part after a test; «آزمون پذیرش» as in the glossary | «پذیرفتن آزمون» | W5 |
| stiffness | **سختی** | force divided by displacement, of a part | **سفتی** | ch. 50: 8 places, ch. 25: 4. Glossary, ch. 5, 23, 29, 30, 53 have «سختی» |
| stiffness of a material | مدول یانگ | stress divided by strain, elastic | سختی ماده، ضریب کشسانی | ch. 25 c:84 «ضریب کشسانی» |
| hardness (scratch, indentation) | سختی سطح | always with «سطح» | «سختی» alone | ch. 51 when written |
| strength | استحکام | stress at which the material breaks; «استحکام کششی / خمشی» | مقاومت (ohms; ch. 23 is the exception) | none |
| yield strength | حد تسلیم | as in the glossary | تنش تسلیم | h:33; ch. 21 (2) |
| allowable stress | تنش مجاز | chosen by the designer, below both | استحکام | none |
| stress / strain | تنش / کرنش | MPa / no unit | «فشار» for stress or force | W8 |
| preload | پیش‌بار | tensile force of the tightened bolt | نیروی فشار، فشار | W8; row of the glossary to first_chapter 50 |
| deflection | **خیز** | displacement of a point of a beam under load | **فرورفتن** (11) | ch. 50 d, h, m, z |
| creep | خزش | strain that grows at constant load; verb «خزش دارد» | می‌خزد، خزنده | U1 |
| stress relaxation | واهلش تنش | force that falls at constant length | «شل شدن» as a term | none |
| susceptibility | پذیرفتاری | $\chi$, no unit | حساسیت مغناطیسی (old ch. 51) | ch. 51 |
| permeability | نفوذپذیری (نسبی) | $\mu_r=1+\chi$; always with its name beside the number | تراوایی | U11 |
| maker's sheet | **برگه داده** | typical values of a product, written by the maker | برگه مشخصات، برگه سازنده | ch. 50: all 9 places, h:26, creep figure; ch. 53 a:41, g:3 |
| specification | برگه مشخصات | requirements of a device, written by the group (ch. 20, 22, 26, 27, 29) | for a maker's data | also ch. 10 e:3, 21 c:89, 22 f:3, 39 g:11 (maker's sheets) |
| certificate | گواهی بسته | statement of the maker for the delivered batch | برگه داده | c:51 «گواهی سازنده» → «گواهی بسته» |
| safety data sheet | برگه ایمنی | | | none |
| loss | اتلاف؛ عامل اتلاف | power turned into heat; $\tan\delta$ | تلف (f:22, f:48, f:50, z:75) | ch. 50 |
| titanium, aluminium, beryllium | تیتانیوم، آلومینیوم، بریلیوم | as in ch. 8, 10, 21, 22, 25 | تیتانیم، آلومینیم، بریلیم | ch. 50 (57), 23 (11), 28 (17), 53. «نئودیمیم» stays: 13 uses, no other form |
| PA 66 | پلی‌آمید ۶۶ | first use: «که نایلون هم نامیده می‌شود» | نایلون alone | ch. 51 (8) |

«سختی» is a ruling for the coordinator: «سفتی» would separate stiffness from hardness better, but it needs about 40 changes in five finished chapters. Either way only one may stay.

## Glossary changes

- `biocompatible materials`: now «موادی که در تماس با بافت، واکنش زیانبار ایجاد نمی‌کنند» states what the lesson denies. → «موادی که فروشنده آن‌ها را برای تماس با بدن مناسب می‌نامد؛ ارزیابی فقط برای وسیله تمام‌شده، در تماس و مدت معین، معنا دارد.»
- `martensite`: «با سرد کردن سریع یا تغییر شکل سرد پدید می‌آید» contradicts b:14, where fast cooling restores austenite. → «آرایشی از اتم‌ها در فولاد که فرومغناطیس است؛ در فولاد ۳۰۴ با تغییر شکل سرد و در فولاد معمولی با سرد کردن سریع پدید می‌آید.»
- `austenite`: «آهن» → «اتم‌ها در فولاد».
- `loss tangent`: ratio to the stored energy lacks "per radian". → «نسبت جریان هم‌فاز با ولتاژ به جریان خازنی؛ برابر است با انرژی تلف‌شده در هر دوره تقسیم بر $2\pi$ برابر بیشترین انرژی ذخیره‌شده.» (symbol in words, not in dollar signs)
- `annealing`: → «گرم کردن فلز و سپس سرد کردن آن، برای از میان بردن اثر تغییر شکل سرد.»
- `toughness`: see U17. `galling`: the definition covers any two surfaces, the term only a thread; add «در پیچ و مهره».
- `deflection`, `preload`, `stiffness`: first_chapter 53 → 50 (they are needed here first); chapter 53 then repeats the meaning without the English name.
- `non-magnetic materials`: no first_chapter; give 50 and add «ناچیز بودن به حجم و فاصله بستگی دارد».

## Print faults

Page numbers here are the printed ones (image number minus 1).

- p. 7: the print has the old title; render again.
- Latin units and signs in tables are in the right order; no reversed sign was found in the tables of ppm. Latin names (A2, A4, PEEK, PLA, CW614N, S-2) are correct.
- p. 39 and 40, table 50.13: rows with several bare numbers («5.0، 0.025؛ … 5.4، 0.045»، «4.8، 0.017»، «2.04، 0.00027») do not name the quantities. Write $\varepsilon_r=5.0$، $\tan\delta=0.025$.
- p. 35 and 36: table 50.12 is split with only two rows on the next page. Table 50.13 is split as well.
- p. 11: 30 per cent of the page is empty before the next lesson; p. 9: 26 per cent before table 50.1.
- p. 32, table 50.9: «۲ تا ۴۳۶» in Persian digits below Latin ones; header mixes a question and an amount (W8); «مقدار از بسته به بسته» has no verb → «مقدار از بسته‌ای به بسته دیگر فرق می‌کند».
- p. 20: figure 50.7 gives microseconds (2350, 235), the text milliseconds (2.35, 0.24). Use one unit.
- z:19 «$1.86\to1.04$»: the arrow runs left to right inside a Persian line. → «از $1.86$ به $1.04\ \mathrm{GPa}$».
- Equation 50.5 has the English words "task" and "material" under the braces. Allowed by the rule against Persian in `\text{}`, but no sentence translates them: name them in d:29 («عامل نخست، task، …») or drop the braces.

## New recurring faults, for all writers

1. A force in newtons is not «فشار»: «نیرو», «پیش‌بار», «نیروی تماس».
2. A value calculated with data from another specimen is neither «واقعی» nor «اندازه‌گیری‌شده»: say whose data, and that the result is calculated.
3. "The material is lighter" is said of the part: density of the material, mass of the part.
4. A batch does not accept a test; it is accepted in it.
5. A change of diameter is not the gap on one side.
6. «معیار» names one thing in a chapter: choice («معیار انتخاب») or accept / reject («حد پذیرش»).
7. «سرد» of a metal process is at room temperature; in a chapter with a cryostat say so.
8. A heading that is a riddle (g, h, f, j) does not help the reader who looks something up.
9. In mechanics chapters $\sigma$, $\varepsilon$ and $\delta$ already have electrical meanings: warn once.

**For `picture-words.yml`** (run on the whole book first): «قاب خزنده|قاب می‌خزد» → «قاب خزش دارد»; «ویژگی نانوشته» → «ویژگی‌ای که در برگه داده نیست»; «آزمون را بپذیرد» → «در آزمون پذیرفته شود»; «نیوتن فشار|فشار [۰-۹]+ نیوتن» → «نیرو؛ پیش‌بار»; «تنش تسلیم» → «حد تسلیم»; «پیچ سالم» → «پیچ غیرمغناطیسی»; «سفتی تصمیم می‌گیرد» → «سختی تعیین‌کننده است».

## Not checked

- No source was opened. M3, M5 and U19 rest on the notes in `references/refs.bib`.
- Physics and numbers were not recalculated, except 60 × 1.71 % (M6). W10 (ceramics) is from memory.
- The reference list (images p43 to p45) was only glanced at. References to other chapters print as `?@sec-…`; not counted. The web edition was not seen.
- Other chapters were searched for words, not read; chapter 51 is still the old draft and chapter 53 was unfinished.
