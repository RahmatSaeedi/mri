# Chapter 45, language review

Counts: WRONG 8, MISLEADING 24, UNCLEAR 16, WISH 5 (53 rows). Read: every sentence of the source, the words in the 12 `.tex` files, the glossary rows of ch. 45. Print: 29 of the 40 pages at full size.
Place = letter of the file in `chapters/45/` and line (`j:35` = `_45-j-answer.qmd`, line 35; `main` = `45-artifacts-corrections.qmd`; `z` = closing). Answers to the seven questions stand after the rows.

## WRONG

**W1** j:35. Now: «لکه آبی در $(-95,\ 35)$، رگی با ضربان ۱ هرتز و گویچه‌ای از چربی». Problem: read "a BLUE spot" (trap in the standard, section 4), in the sentence that gives the solution. Corrected: «لکه‌ای پر از آب در $(-95,\ 35)$، رگی با ضربان ۱ هرتز در $(-30,\ -34)$ و گویچه‌ای از چربی در $(-56,\ 53)$. هر سه پاسخ نیلوفر درست است.» Same trap j:53: «پس $C$ چربی است، نه آب در جایی که میدان خطا دارد.»

**W2** c:27. Now: «تصویر ۲٫۳ برابر بیشتر طول می‌کشد. با ۱۰ درصد، ۴٫۹ برابر.» Problem: "2.3 times MORE" is 3.3 times; $1/0.44=2.3$ is the ratio. Corrected: «۴۴ درصد زمان به کار می‌آید و مدت تصویربرداری ۲٫۳ برابر می‌شود. اگر فقط ۱۰ درصد پایینی مسیر را بپذیریم، ۴٫۹ برابر می‌شود.»

**W3** a:45 (caption). Now: «هر چهار در راستای کدگذاری فاز دیده می‌شوند.» Problem: the first row of the same table says that the constant error is not seen at all. Corrected: «چهار الگوی خطا در سطرها. خطای ثابت الگویی نمی‌سازد؛ اثر سه خطای دیگر در راستای کدگذاری فاز دیده می‌شود.» In row 1 «هیچ» → «هیچ الگویی؛ اگر دامنه عوض شده باشد، همه تصویر به یک نسبت روشن‌تر یا تاریک‌تر است» (question 2 of the same lesson halves the signal).

**W4** g:1, bridge f:64, map figure (`ch45-map.tex:7`). Now: title «آنچه از جسم نیامده است: جرقه، موج بیگانه، برش همسایه». Problem: the neighbouring slice IS the body, and cross-talk is a loss of signal, not something added. Corrected: title «خطای افزوده و تداخل برش‌ها: جرقه، موج بیگانه، برش همسایه»; f:64 «تا اینجا هر خطا در سیگنال ضرب می‌شد. گاهی چیزی به داده افزوده می‌شود که از جسم نیامده است. گاهی هم پالس یک برش سیگنال برش همسایه را کم می‌کند.»; map box «خطای افزوده» with «جرقه، موج بیگانه» and a third line «و تداخل برش‌ها».

**W5** d:34. Now: «نیمی از داده به یک برش و نیمی به برش دیگر تعلق دارد.» Problem: d:7 and the figure have the movement after one third of the rows (20 of 64). Corrected: «سطرهای پیش از حرکت به یک برش و سطرهای پس از آن به برشی دیگر تعلق دارند.»

**W6** z:3. Now: «آرتیفکت خطایی در فاز یا دامنه داده است، در جایی که می‌توان آن را پیدا کرد. لکه‌های برش مریم را سه رابطه کوتاه از هم جدا کرد:» Problem: (1) contradicts the definition a:5, where the artifact is in the IMAGE; (2) leaves out added errors; (3) the table has five relations and the spots needed two. Corrected: «آرتیفکت در تصویر دیده می‌شود، ولی علت آن خطایی در داده است: در فاز، در دامنه، یا عددی که افزوده شده است. دو رابطه نخست جدول لکه‌های این فصل را از هم جدا کردند:»

**W7** z:55. Now: «کنار مهره؛ در شکل زیر رگ دیده می‌شود.» Problem: read "in the figure below, the vessel is seen". «مهره» is named nowhere before. Corrected: «شبح دیگر در $y=-34-30.7=-64.7$ میلی‌متر است: لکه‌ای کم‌نورتر در @fig-ch45-scene، پایین رگ و کنار بیضی تاریک که مهره را نشان می‌دهد.»

**W8** z:94. Now: «تصویر ستون $m$ جمع … است.» Problem: $m$ counts pixels along the phase-encoding axis (a:30), so it is a place IN a column, not a column. Corrected: «در هر ستون تصویر، مقدار پیکسل $m$ برابر است با $\frac1N\sum_nf_ns_ne^{i2\pi nm/N}$.»

## MISLEADING

**M1** whole chapter, 12 lines or more: «برش مریم», «رگ مریم» (b:35, b:50, b:69, c:21, c:25, c:37, e:13, g:13, i:9, z:3, z:40, z:154). Problem: read as a slice of Maryam's body and Maryam's blood vessel; the scene stresses that no person was scanned. A person's name directly after a thing (known fault). Corrected: define in main:3 «آن را **برش تمرین** می‌نامیم.» Then «برش تمرین», «رگ برش تمرین». c:37 «رگ برش تمرین را در لحظه‌ای ثبت می‌کنیم که سیگنالش بیشترین است.»

**M2** «واقعی» is not defined and changes its meaning. The opening asks for the PLACE («واقعاً در همان جای بدن»). j:17 calls only $A$ «واقعی», while j:33 calls $C$ «سیگنالی واقعی»; elsewhere it means true ($\mathbf k$ واقعی), measured (تصویر واقعی) and human (بدن واقعی). Corrected: main:19 «**کدام لکه جزئی از بدن را در جای درست آن نشان می‌دهد، و کدام آزمایش‌ها این را معلوم می‌کنند؟**» j:3 «جزئی از بدن در همان جا، شبح رگ، و سیگنال چربی که جابه‌جا شده است»; j:7 «**جزئی در جای درست**»; j:17 «$A$، در جای درست»; j:33 «پس $A$ جزئی از بدن است و در جای درست دیده می‌شود. $B$ شبح رگ است و در کبد جزئی در آن جا نیست. $C$ هم جزئی از بدن است، ولی در جای نادرست دیده می‌شود: …».

**M3** j:33 to j:55. The second half of the opening question ("which experiments?") gets a table but no answer sentence. Add at the end of j:53: «**پاسخ:** لکه $A$. تعویض دو راستا به تنهایی $A$ را از شبح و از چربی جابه‌جاشده جدا کرد. پالس حذف چربی معلوم کرد که $C$ چربی است، نه آب با خطای میدان. تغییر $T_R$ و پهنای باند مقدار جابه‌جایی را تأیید کردند.»

**M4** main:5, j:31, j:33. Left and right. «۸٫۷ میلی‌متر راست‌تر» beside «جایش در بدن» is read as the patient's right; in the picture the liver is on the left, so it is the patient's LEFT. Corrected: after main:5 add «در این فصل، راست و چپ و بالا و پایین یعنی راست و چپ و بالا و پایین تصویر. جلوی بدن بالاست و سمت راست بدن در سمت چپ تصویر است.» j:33 «جای آن در بدن $(-56,\ 53)$ است، یعنی ۸٫۷ میلی‌متر در جهت مثبت $x$ دورتر از جایی که در تصویر نخست دیده می‌شد.»

**M5** f:20, f:46 against caption f:24. Two meanings of "up" in one lesson: «بالای سینوس‌ها»، «زیر برش»، «پایین و بالای برش» are along the body (to the top of the head); «جلوی سر بالاست» is the picture. Corrected: f:20 «در برشی که کمی بالاتر از سینوس‌ها، به سوی فرق سر، است … حفره‌ای کروی از هوا، ۲۴ میلی‌متر دور از صفحه برش و به سوی پاها»; f:46 «فازهای دو سطح برش از هم دور می‌شوند. کنار همان حفره …»; caption f:24 «در هر تصویر، جلوی سر در بالاست.»

**M6** f:24, f:38, `ch45-epi.tex:8,10,12`. Now: «سطرها از پایین به بالا». Problem: below an image, the reader sees image rows being recorded from bottom to top, the very error that ch. 13 fights. They are rows of $k$-space. Corrected: labels «$k_y$ از منفی به مثبت» and «$k_y$ از مثبت به منفی»; f:38 «اگر سطرهای فضای $k$ را یک بار از $k_y$ منفی به مثبت و یک بار از مثبت به منفی بپیماییم، …».

**M7** e:19 (heading). Now: «درمان و بهای آن». Problem: "treatment and its price", in a chapter with patients. Corrected: «کم کردن جابه‌جایی و بهای آن».

**M8** c:35, c:37 (heading and text). Now: «اگر پالس قلب نابه‌جا بیاید». Problem: read as an ectopic heartbeat, a diagnosis; meant is the start pulse of the circuit. Corrected: heading «اگر پالس شروع نابه‌جا بیاید»; text «اگر مدار این پالس را گاهی در لحظه نادرست بدهد چه می‌شود؟»; caption c:46 «اثر پالس‌های شروع نابه‌جا …». c:48 «اگر ضربانی دیده نشود» → «اگر مدار یکی از ضربان‌ها را تشخیص ندهد».

**M9** c:25. Now: «همه سطرها در یک نفس ثبت می‌شوند. برش مریم ۱۵٫۴ ثانیه می‌خواهد.» Problem: «در یک نفس» is "in one breath", not "while the breath is held"; the number reads as a demand on a patient. Corrected: «همه سطرها در مدتی ثبت می‌شوند که بیمار نفس خود را نگه داشته است. برای برش تمرین این مدت ۱۵٫۴ ثانیه است. همه بیماران نمی‌توانند نفس خود را این مدت نگه دارند؛ این عدد دستور کار نیست.» Same phrase z:40 and z:86: «در یک بار نگه داشتن نفس».

**M10** c:31. Now: «اگر سیگنال چربی … از میان برود، شبح آن هم نیست.» Problem: saturation makes the signal weaker; the chapter's own data keep 10 per cent after a fat pulse (z:138). Corrected: «اگر سیگنال چربی جلوی شکم پیش از هر برانگیزش ضعیف شود، شبح آن هم به همان نسبت ضعیف می‌شود. بافت‌های آن ناحیه هم دیگر در تصویر دیده نمی‌شوند.»

**M11** k:38 (key idea). Now: «فاز مزدوج آن را برمی‌دارد». Problem: "removes it", but the lesson measures 14 to 2 per cent. Corrected: «بازسازی با فاز مزدوج این تاری را کم می‌کند، به شرطی که میدان با مکان آرام تغییر کند.» Same in f:16 «سیگنال چربی را حذف می‌کنند» → «سیگنال چربی را تا حد ممکن سرکوب می‌کنند», and e:34 «پالسی که فقط چربی را حذف می‌کند» → «پالسی که فقط سیگنال چربی را سرکوب می‌کند».

**M12** «برگشتن / برگرداندن» has four meanings: a movement is undone (d:1, d:7, d:50), signal goes back to its place (f:52), a ghost re-enters at the other edge (b:37), a phase is cancelled (k:11). d:7 «کدام … کاملاً برمی‌گردد؟» reads "which movement comes back?". Corrected: movement and phase «جبران می‌شود»; keep «به جای خود برگرداندن» only for signal; at the edge «از لبه دیگر وارد می‌شود». d:1 «اصلاح حرکت: چه چیزی با فاز جبران می‌شود؟»; d:7 «اثر کدام حرکت با ضرب هر نمونه در یک فاز کاملاً جبران می‌شود؟»; k:11 «فازی را که میدان همان پیکسل … ساخته است با فاز مخالف جبران می‌کنیم».

**M13** «اختلاف … درصد» (d:18, d:26, d:28, f:36, f:38, f:40, h:25, k:17, k:19, k:25): per cent of what? Never said. The program takes the root of the summed squared differences over that of the right image, and in f only in the front of the head. Add at first use, d:18: «**اختلاف** دو تصویر در این فصل چنین است: ریشه میانگین مربع تفاوت پیکسل‌ها، تقسیم بر ریشه میانگین مربع پیکسل‌های تصویر درست.»; in f:38 and f:40 repeat «در جلوی سر».

**M14** f:1, f:8, j:102. «راستای کند» is in the title, a heading asks «کدام راستا کند است؟», and no sentence answers. «کند» is also read as a verb. Corrected: title «خوانش اکوپلنار: همان خطا در راستای کدگذاری فاز»; heading «در کدام راستا نمونه‌ها کندتر ثبت می‌شوند؟»; add after f:14 «در راستای خوانش فاصله دو نمونه چند میکروثانیه است و در راستای کدگذاری فاز ۰٫۵۲ میلی‌ثانیه. به همین دلیل جابه‌جایی در راستای کدگذاری فاز دیده می‌شود.» j:102 «به خوانشی می‌پردازیم که در آن خطای میدان به جای جابه‌جایی، تاری می‌سازد.»

**M15** k:5. Now: «میدانی آرام از $-92$ تا $+38$ هرتز در سر باقی مانده است. فاز میان این دو سر …». Problem: «این دو سر» beside «در سر» reads "these two heads". Corrected: «خطای میدان در سر از $-92$ تا $+38$ هرتز است و با مکان آرام تغییر می‌کند. اختلاف فاز نقطه‌هایی که این دو مقدار را دارند، در پایان خوانش به $3.4$ دور می‌رسد.» c:29 «از یک سر فضای $k$ تا سر دیگر» → «از یک لبه فضای $k$ تا لبه دیگر».

**M16** e:17 (caption). Now: «در جایی کشیده می‌شود که خط به این بسامد می‌رسد: ۸٫۷ میلی‌متر دورتر». Problem: «کشیده» is "stretched" in the next lesson; «دورتر» has no direction. Corrected: «چربی‌ای که در مرکز است بسامدی ۴۳۴ هرتز کمتر دارد. در تصویر، در جایی دیده می‌شود که خط به این بسامد می‌رسد: ۸٫۷ میلی‌متر در جهت منفی $x$ با ۱۰۰ هرتز بر پیکسل، و ۲٫۲ میلی‌متر با ۴۰۰ هرتز بر پیکسل.»

**M17** e:13. Now: «چربی در ۳ تسلا ۴۳۴ هرتز کمتر از آب می‌چرخد.» Problem: fat does not rotate (fault 5 of the pilot). Corrected: «در ۳ تسلا بسامد لارمور پروتون‌های چربی ۴۳۴ هرتز کمتر از بسامد لارمور پروتون‌های آب است.» e:34 «آبی که میدانش ۴۳۴ هرتز کمتر باشد» → «آب در جایی که بسامد لارمور بر اثر خطای میدان ۴۳۴ هرتز کمتر است».

**M18** h:46 (title of the warning). Now: «تصویر صاف، تصویر درست نیست». Problem: asserts that a smooth image is wrong. Corrected: «تصویر صاف ممکن است هنوز نادرست باشد».

**M19** g:13 (line 13 of the file). Now: «بسامد مرجع گیرنده را ۵۰۰ هرتز عوض کنید و جسم را با همان تغییر در جایش نگه دارید.» Problem: read as holding the object by hand; which change? Corrected: «بسامد مرجع گیرنده را ۵۰۰ هرتز عوض کنید. در برش تمرین، جسم و خط هر دو ۵ پیکسل جابه‌جا می‌شوند، مگر آنکه دستگاه جابه‌جایی جسم را جبران کند. اگر جبران کند، فقط خط ۵ پیکسل نسبت به جسم جابه‌جا می‌شود.» The expert should confirm which of the two the test means.

**M20** main:33. Now: «بسیاری آرتیفکت را فهرستی از شکل‌ها می‌دانند … یا نشانه خرابی دستگاه. هیچ‌کدام درست نیست.» Problem: «بسیاری آرتیفکت» is first read "many artifacts"; and a spark IS a fault of the machine (lesson g). Corrected: «بسیاری از خوانندگان گمان می‌کنند آرتیفکت‌ها فهرستی از شکل‌ها هستند که باید حفظ کرد، یا همیشه نشانه خرابی دستگاه‌اند. ولی آرتیفکت در دستگاه سالم هم پدید می‌آید، چون جسم یا میدان با فرض بازسازی فرق دارد.»

**M21** «نوار» has six meanings: haze above and below the body (a:34, a:58), broad sets of rows (d:30), saturation band (c:31), stripes of a spark (g), dark bands of bSSFP (j:81), and the ECG (c:37). Corrected: keep «نوارهای موازی» (spark), «نوار اشباع» and «نوارهای تاریک» (bSSFP). a:34 and a:58 «سایه‌ای محو در بالا و پایین جسم», «این سایه نوفه گیرنده نیست»; also z:53; d:30 «دسته‌های پهنی از سطرهای موازی».

**M22** j:23, j:27, j:29 against @fig-ch45-tests. (1) «در هر سه تصویر»: the figure shows four, and the fourth (synchronised, 400 Hz) is in no sentence. (2) With the axes swapped there are TWO ghosts; the other, at $(-72,\ -34)$ on the lower edge of the liver, is clearly visible and not mentioned: the reader takes it for a new spot. Corrected: j:27 «در هر چهار تصویر»; j:29 add «شبح دیگر در $(-72,\ -34)$ است، روی لبه پایین کبد.»; after j:31 add «در تصویر چهارم هر سطر در یک لحظه از ضربان ثبت شده است و هر دو شبح رگ ناپدید شده‌اند.»

**M23** «عوض کردن دو راستا» (j:9 to j:55, table heads «راستاها عوض», «تصویر راستای عوض‌شده»): "change" is not "exchange", and the table head has no verb. Corrected: one name, defined at j:9: «**تعویض دو راستا**، یعنی راستای کدگذاری فاز را $x$ و راستای خوانش را $y$ بگیریم». Table head «پس از تعویض دو راستا»; figure label the same; j:97 «در تصویر پس از تعویض دو راستا، …».

**M24** m:12, m:16. Now: «هر دو ممکن است.» Problem: m:10 found THREE frequencies; 1.92 Hz (115 beats per minute) disappears without a word. Corrected: «۰٫۲۵ هرتز ۱۵ نفس در دقیقه، ۱٫۴۲ هرتز ۸۵ ضربان و ۱٫۹۲ هرتز ۱۱۵ ضربان در دقیقه است. هر سه ممکن است.» Then m:14 needs the third prediction ($0.96$ turn, ghost at 10 mm).

## UNCLEAR

**U1** b:52, z:24 «شبح نیمه میدان دید» reads "ghost of half the field of view"; ch. 13, 18, 39 write «نصف میدان دید». → «شبح در نصف میدان دید».
**U2** b:35. «شدت هر شبح $a/2$ برابر سیگنال جسم است»: «برابر» beside a symbol. → «شدت هر شبح برابر است با حاصل‌ضرب $a/2$ در میانگین سیگنال جسم.»
**U3** a:9, a:20. «فاز … را ۵۷ درجه می‌چرخانیم»، «همه پیکسل‌ها را … می‌چرخاند»: a phase is not rotated and the picture seems to turn. → «به فاز همه عددهای خام یک تصویر ۵۷ درجه می‌افزاییم»؛ «فاز همه پیکسل‌ها را به یک اندازه تغییر می‌دهد».
**U4** c:13. «هر سطر $0.125$ دور جلو می‌رود»: the row does not move. → «از هر سطر به سطر بعد، تنفس $0.125$ دور پیش می‌رود».
**U5** c:17. «ناهمگنی روشنایی … $0.010$»: which measure? The program prints a standard deviation. → «انحراف معیار روشنایی در بخشی از کبد، که بدون حرکت ۰٫۰۱۰ بود (فقط نوفه)، با تنفس ۰٫۰۱۴ و پس از این اصلاح ۰٫۰۳۸ شد.»
**U6** f:28. «سیگنال هر نقطه را از جای جابه‌جاشده برمی‌داریم»: "remove" (fault known since ch. 44). → «مقدار تصویر را در جای جابه‌جاشده هر نقطه می‌خوانیم». Same k:23 «ترکیبی … را بردارید» → «بسازید», h:12 «میدان را از نقشه‌ها … برمی‌داریم» → «می‌گیریم».
**U7** h:12, h:16. «میله‌های خالی»: empty of what? «محور لوله»: which tube? $z$ appears in $du/dz$ without definition. → «با میله‌هایی بدون سیگنال، به فاصله ۱۵ میلی‌متر، در صفحه عمود بر محور تونل آهنربا می‌گذاریم. راستای خوانش $z$، هم‌راستا با میدان اصلی و در شکل افقی است.»
**U8** i:9. «باقی‌مانده را بر نوفه تقسیم و مربع آن را میانگین می‌گیریم. مدل درست باید حدود ۱ بدهد.» → «باقی‌مانده هر نمونه را بر انحراف معیار نوفه تقسیم می‌کنیم. سپس میانگین مربع این عددها را حساب می‌کنیم. اگر مدل درست باشد، حاصل حدود ۱ است.»
**U9** z:69. «یا مدل نوفه را هم در تصویر گنجانده است»: read "the noise model". → «یا بخشی از نوفه هم به جای سیگنال جسم در تصویر آمده است.»
**U10** d:34 (bold lead) «حرکت از برش بیرون», d:46 «حرکت از برش بیرون را هم»: order of words. → «حرکت به بیرون از برش».
**U11** d:26. «۴۹ جابه‌جایی گوناگون را به جای چرخش آزمودیم»: who is «ما», and "instead of" or "in the place of"? → «در شبیه‌سازی کوشیدیم اثر چرخش را با جابه‌جایی جبران کنیم. هیچ‌یک از ۴۹ جابه‌جایی گوناگون اختلاف ۲۱٫۵ درصدی را کم نکرد.»
**U12** j:29, main:7. The body has no legend: «ماهیچه» (j:29) and the dark ellipse are never named, and the arms appear only at j:23. Add after main:7: «ناحیه خاکستری روشن کبد است، حلقه بیرونی چربی زیر پوست و بیضی تاریک مهره. بازوها بیرون میدان دید راستای $x$ مانده‌اند و دیده نمی‌شوند.» j:29 «روی بافت بیرون کبد». The expert checks the arms sentence.
**U13** h:33. «نسبت دو سیگنال»: which? Name them from ch. 19.
**U14** `ch45-epi.tex:16` «کدگذاری سه برابر تندتر» is a third name for «یک سطر از هر سه سطر» (f:40). → «یک سطر از هر سه سطر، اصلاح با نقشه میدان».
**U15** `ch45-tests.tex:27` «فاصله سطرها ۱۵۰ میلی‌ثانیه» below an image reads as a distance. → «$T_R=150$ میلی‌ثانیه». Also «فاصله دو سطر ۱۲۰ میلی‌ثانیه» (c:21) → «فاصله زمانی دو سطر».
**U16** m:6. «در فاصله ۳۶ میلی‌متری لبه‌اند»: edge of what (body or field of view)? → «از لبه بدن ۳۶ میلی‌متر فاصله دارند».

## WISH

**H1** f:16, k:5, c:17, e:46, j:9: Persian and Latin digits alternate inside one sentence («با پیکسل $3.5$ میلی‌متری این ۱۷٫۵ میلی‌متر است»). Prose: Persian digits.
**H2** g:9: 146 words with four subjects. Split: what is seen; where the bad sample is; what to do.
**H3** d:46 «جعبه‌ای از این روش‌ها» → «مجموعه‌ای از این روش‌ها».
**H4** z:162 «فضای $k$ را سطر به سطر … پر می‌کنند» → «از فضای $k$ سطر به سطر یا با مسیری معلوم نمونه می‌گیرند» (standard, section 4).
**H5** b:58 «این اصلاح شکست نخورده است؛ خطا ساده‌تر از واقع فرض شده است» → «علت این است که اصلاح فقط خطایی را در نظر می‌گیرد که در راستای کدگذاری فاز یکسان است.»

## Answers to the special questions

1. **Names.** «شبح» (15), «تاخوردگی تصویر» / «آلیاسینگ» (4), «اعوجاج هندسی» (13) agree with the earlier chapters; «تصویر تکراری», «تاشدگی», «راه‌راه» do not occur. «نسخه» is the general copy, «شبح» the copy made by a periodic error: say so once at a:24. Faults: «نوار» (M21), «لکه» also for a dark ghost (b:50, acceptable), «جابه‌جایی» for the movement of the head and for the image shift in the same lesson (d; acceptable, because the lesson equates them).
2. **Directions.** Not safe yet: M4, M5, M6, M16, M23. Phase and readout direction are otherwise always named.
3. **Answer and opening.** Same three spots, but «واقعی» has four meanings (M2) and the experiments get no answer sentence (M3).
4. **Too strong verbs.** M10, M11. Good as they stand: f:36 «نه به صفر», h:16, d:28.
5. **Medicine.** No diagnosis is given; j:86 and z:164 are clear and stay. To change: M7, M8, M9.
6. **Title.** Good: it names the subject first, has no picture word, agrees with `outline/chapters.yml`, and the chapter keeps the promise. Keep it.
7. **Print.** Below.

## Terms and glossary

- «شیم‌گذاری» (9 times, h and z) → «شیم‌بندی» (glossary and title of ch. 27). Table h and `ch45-bench.tex`: «پیش از شیم‌بندی», «پس از شیم‌بندی».
- «انتشار مولکول‌ها» (h:33) → «دیفیوژن مولکول‌ها» (decisions, section 2).
- «جذر میانگین مربع» (a:34, c:39, z:127) → «ریشه میانگین مربعات» (decisions: not «جذر»).
- «کامپیوتر» (h:3) → «رایانه».
- «کدگذاری فاز» (33 times here) against «کدگذاری فازی» (glossary, ch. 13, 15, 16, 18, 19, 43). One form for the book: the glossary's, or a ruling to change it.
- Glossary, artifact: «ساختار ناخواسته … که با آناتومی واقعی متناظر نیست» excludes phantoms, displaced fat and wrong brightness. → «هر چیزی در تصویر که در جسم نیست، یا در جای دیگر یا با سیگنالی دیگر نشان داده شده است؛ نوفه تصادفی گیرنده جزو آن نیست.»
- Glossary, geometric distortion: «کجی مکانی» → «جابه‌جایی نابرابر نقطه‌های تصویر بر اثر ناخطی بودن گرادیان یا خطای میدان.»
- Glossary, ghost: «خط‌های فضای k» → «سطرهای فضای k».

## Print

- The figures on printed pages 23, 28 and 33 stand alone on a page with more than half of it empty, and come after the text that explains them.
- Tables 45.8, 45.11 and 45.13: cells of two lines and no space between rows; the second line reads as a new row («فرد», «سطرها», «$a/2$»). More row space or thin rules.
- Printed page 22: «سر در ۳ تسلا (@sec-ch15) ۶۴ سطر» prints the reference directly before the digits (known fault). → «در خوانش اکوپلنار سر در ۳ تسلا، که در @sec-ch15 طراحی شد، تعداد سطرها ۶۴ است. همه پس از یک برانگیزش، هر $T_L=0.52$ میلی‌ثانیه یک سطر، ثبت می‌شوند.»
- Signs in Persian sentences and in tables print correctly on the pages seen. No Persian word stands inside a displayed formula.

## New recurring faults for all writers

- A person's name after a body part or an image of a body («رگ مریم», «برش مریم») makes it that person's body.
- "Rows from top to bottom" below an image is read as image rows: name the direction in $k_y$.
- «درمان» for the correction of a machine error, and «پالس قلب» for a start pulse, are read medically.
- A chapter that asks "what is real?" defines the word and uses it for nothing else.
- A visible detail of a figure that the text does not explain (second ghost) is taken for a new finding.
- «N برابر بیشتر طول می‌کشد» is N+1: «N برابر می‌شود».

## Nicknames for `picture-words.yml`

- «برش مریم», «رگ مریم» → برش تمرین؛ رگ برش تمرین
- «راستای کند» → راستای کدگذاری فاز در خوانش اکوپلنار
- «پالس قلب» → پالس شروع
- «شبح نیمه میدان دید» → شبح در نصف میدان دید
- «جعبه‌ای از روش‌ها» → مجموعه‌ای از روش‌ها

## Not checked

The numbers (expert), the sources, the web edition, and 11 pages of the print at full size (their text was read in the source). M19 and U12 need the expert's word.
