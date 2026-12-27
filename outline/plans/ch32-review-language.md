# Chapter 32, review of the Persian editor

**Counts:** 11 WRONG, 25 MISLEADING, 17 UNCLEAR, 5 WISH; 58 rows.

`main` is `chapters/32-rf-coil-theory.qmd`; `a:43` is line 43 of `chapters/32/_32-a-resonance.qmd`, and so on for `b` to `m` and `z`.
Text in the last column is ready to paste; «…» means that the rest of the sentence stays, with its references.

**General judgement.** Short, calm, natural Persian; the opening scene, the guesses and the measured $Q$ work well and should stay. The
faults form six families: «توان» for the exponent beside «توان» in watts; «سود» for a ratio; «حلقه» for four objects; «روی میز»
(unloaded) beside «دستگاه رومیزی» (50 mT); a quantity called by the name of another (width for resistance, impedance for reactance);
people whose jobs are not those of `outline/story.md`.

## WRONG

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 1 | e:3 | «نیلوفر، فیزیک‌دان گروه، حلقه لوله‌ای را …» | In `story.md` and in nine chapters (2, 3, 4, 7, 8, 9, 12, 13, 20) نیلوفر is the imaging technologist; the physicist is مریم. | «نیلوفر، کارشناس تصویربرداری گروه، حلقه لوله‌ای را …» |
| 2 | h:3, h:32 | «بهنام، فیزیک‌دان گروه، می‌پرسد»؛ «پاسخ بهنام برای این حلقه‌ها …» | بهنام is not one of the four people. «پاسخ بهنام» also says that the person who ASKED gave the answer. | h:3 «مریم، فیزیک‌دان گروه، می‌پرسد: …»؛ h:32 see row 14 |
| 3 | g:3 | «و این پهنا همان مقاومت است» | A width in hertz is not a resistance; it is $R/(2\pi L)$. | «و این پهنا با مقاومت حلقه متناسب است: $f_0/Q=R/(2\pi L)$.» |
| 4 | b:13 | «امپدانس آن $-123.8$ اهم است و از امپدانس القایی $X=22.1$ اهم باقی می‌ماند» | A negative impedance is a negative resistance; meant is the imaginary part. $X$ is used here without a definition. | «بخش موهومی امپدانس آن $-123.8\ \Omega$ است. بخش موهومی امپدانس حلقه $145.9\ \Omega$ است؛ پس بخش موهومی کل، که آن را $X$ می‌نامیم، $22.1\ \Omega$ می‌شود.» |
| 5 | z:5 | «جنس رسانا اهمیت کمی دارد» | «جنس» is the material. Both loops are copper; the chapter compared diameters (wire and tube), never materials. | «ضخامت رسانا، یعنی سیم یا لوله بودن آن، اهمیت کمی دارد» |
| 6 | j:32 | «خازن را به دو نیم تقسیم کنید» | Read literally: two capacitors of half the capacitance (in series a quarter), which destroys the tuning. | «به جای آن خازن، دو خازن سری در دو نقطه روبه‌روی حلقه بگذارید، هر کدام با ظرفیت دو برابر.» |
| 7 | a:43, z:69 | «$2.129/275=7.7$ کیلوهرتز»؛ «$2.129/90=24$ کیلوهرتز» | False equalities: the left side is in MHz ($0.0077$). | a:43 «$2129/275=7.7\ \mathrm{kHz}$»؛ z:69 «$2129/90=24\ \mathrm{kHz}$» |
| 8 | main:9 (caption 32.1) | «یک حلقه، یک مخزن، دو دستگاه.» | The figure compares TWO loops; no conclusion is given. | «دو حلقه هم‌شعاع کنار یک مخزن، در دو دستگاه. لوله به جای سیم، نسبت سیگنال به نوفه را در ۵۰ میلی‌تسلا ۱٫۸۸ برابر و در ۳ تسلا فقط ۱٫۰۱ برابر می‌کند. در هر دستگاه مقدار حلقه سیمی یک گرفته شده است.» |
| 9 | z:12 | «میدان بر توان» with $\beta/\sqrt{2R}$ | It is the field per ROOT of the power. | «$B_1^+$ بر ریشه توان» |
| 10 | main:7 | «قطعه یعنی بخشی از رسانا که میان دو خازن پیاپی است» | With one capacitor there are no «دو خازن پیاپی», yet the answer table says «یک یا دو» segments. | «قطعه بخشی از رسانا است که از یک خازن تا خازن بعدی ادامه دارد؛ پس تعداد قطعه‌ها با تعداد خازن‌های سری حلقه برابر است.» |
| 11 | glossary 643 | سیم‌پیچ ربعی: «… که سیگنال آن‌ها با اختلاف فاز ۹۰ درجه جمع می‌شود» | Added WITH a difference of 90° the signals give $\sqrt2$ and no gain. They are brought into phase first (l:9). | see «Glossary» |

## MISLEADING

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 12 | f:41, h:7, h:12, h:20–31, h:40–41, h:44, h:51, i.e. the lesson on field strength; g:58; z:147; z:185 | «هندسه توان را تعیین می‌کند»؛ «توان محلی، سیم»؛ «توان $1.94\pm0.16$» | Settled word: «توان» is $z^n$, «نما» is $n$. The chapter is full of watts: in z:185 «توان‌های $7/4$ و ۱ …» is followed by «توان‌های حساب‌شده برای پالس». | f:41 «نمای شعاع را هندسه تعیین می‌کند»؛ h:12 «همین دو نما»؛ h:22 «نمای محلی، حلقه سیمی»، «نمای محلی، حلقه لوله‌ای»؛ h:28 «نمای $B_0$ در نزدیکی هر بسامد، برای نقطه هدف»؛ h:30 «برای دستگاه رومیزی با حلقه لوله‌ای، نما نه $7/4$ است و نه ۱. در ۱۲۷٫۷ مگاهرتز هم نما دوباره از ۱ دور می‌شود»؛ h:40 «نمای $1.94\pm0.16$»؛ h:41 «با نمای حدود ۱ … با نمای حدود ۱٫۹»؛ h:44 «نما دوباره بزرگ‌تر از ۱ می‌شود»؛ h:51 «نمای $B_0$»؛ z:147 «نمای $B_0$ در مرکز کره»؛ z:185 «نماهای $7/4$ و ۱ به حالت‌های حدی تعلق دارند». «با توان پنجم شعاع» stays. |
| 13 | `ch32-snr.tex` | «توان $1$»، «توان $\tfrac74$» | Same; on a plot of resistance and SNR it reads as 1 watt. | «شیب $1$»، «شیب $\tfrac74$» |
| 14 | h:32 | «حلقه بهتر، نسبت کوچک‌تری می‌دهد، چون دستگاه رومیزی از آن بیشتر سود می‌برد» | «نسبت» is read as SNR: a better loop gives a smaller SNR. | «پاسخ پرسش مریم برای این حلقه‌ها چنین است: نسبت سیگنال به نوفه با حلقه سیمی ۲۴۱ برابر و با حلقه لوله‌ای ۱۳۰ برابر می‌شود؛ نه ۶۰ برابر و نه $60^{7/4}=1290$ برابر. عدد حلقه لوله‌ای کوچک‌تر است، چون لوله نسبت سیگنال به نوفه دستگاه رومیزی را بیشتر از دستگاه بالینی بهتر می‌کند.» |
| 15 | i:37, i:42, j:45, m:43, m:46, m:47, z:80, z:82 | «سود نسبت به شعاع 5 cm: 1.005»؛ «۱٫۵ برابر سود می‌دهد»؛ «سود $1.03$ است» | «سود» is an increase; 1.51 can be read as +151 per cent. In z:80 «هیچ» means a factor of 1. The base of i:37 is the same conductor, that of j:45 the wire loop. | i:37 «نسبت سیگنال به نوفه، تقسیم بر مقدار آن برای شعاع $5\ \mathrm{cm}$ با همان رسانا»؛ i:42 «حلقه کوچک نسبت سیگنال به نوفه را **۱٫۵ برابر** می‌کند، در حالی که لوله به جای سیم آن را فقط ۱ درصد زیاد کرده بود»؛ j:45 «نسبت سیگنال به نوفه، تقسیم بر مقدار حلقه سیمی $5\ \mathrm{cm}$»؛ m:43 «پس نسبت سیگنال به نوفه $\sqrt{0.873/0.658}=1.15$ برابر می‌شود»؛ m:47 «نسبت سیگنال به نوفه چند برابر می‌شود؟»؛ z:80 «نسبت سیگنال به نوفه تغییر نمی‌کرد، چون نوفه هم دو برابر می‌شد»؛ z:82 «و نسبت سیگنال به نوفه $1.03$ برابر می‌شود» |
| 16 | k:15, a:65, g:48, m:32, z:5 | «روی میز $kQ=31$ است … در دستگاه رومیزی … $kQ=9.7$» | «روی میز» (away from any load) and «رومیزی» (the 50 mT machine) differ by one letter, and here the first is the 3 T frequency. | k:15 «دور از هر جسم رسانا، در ۱۲۷٫۷ مگاهرتز، $kQ=31$ است»؛ a:65 «لوله، دور از هر جسم دیگر، در هر دو بسامد …»؛ g:48 «$Q$ بزرگ بدون بدن»؛ m:32 «دور از هر جسم، $Q_u=280$»؛ z:5 «حلقه لوله‌ای دور از هر جسم همیشه بهتر بود» |
| 17 | g:48 | «نسبت دو $Q$ … اختلاف آن با $Q$ کنار بدن می‌گوید» | The key idea says ratio, then difference. 400→350 and 100→50 have the same difference and very different noise. | «نسبت $Q_\ell$ به $Q_u$ سهم بدن از واریانس نوفه را تعیین می‌کند: $1-Q_\ell/Q_u$. بزرگ بودن $Q_u$ به تنهایی نشان نمی‌دهد که نوفه حلقه کنار بدن از کجاست.» |
| 18 | `ch32-quadrature.tex` | box «جمع: سیگنال $2$، نوفه $\sqrt2$» | Beside the boxes «سیگنال ۱» and «سیگنال ۲» it reads "signal number 2". | «جمع\\{\footnotesize سیگنال: $2\mathcal E$، نوفه: $\sqrt2\,v_n$}» |
| 19 | l:5 (caption 32.14) | «مغناطش به نوبت رو به هر یک از دو حلقه عمود می‌ایستد» | «می‌ایستد» = stops. The magnetization turns without stopping. | «مغناطش می‌چرخد و با یک‌چهارم دوره فاصله زمانی با محور هر یک از دو حلقه هم‌جهت می‌شود؛ پس دو سیگنال ۹۰ درجه اختلاف فاز دارند. $B_0$ رو به خواننده است.» |
| 20 | l:3 | «$M_y$ همان سیگنال را یک‌چهارم دوره دیرتر یا زودتر دارد» | The convention of e:30 (phasors $1$ and $i$) settles it: earlier. As written, the reader learns that it does not matter, but l:13 says that the wrong sign cancels everything. «می‌بیند» is a nickname. | «حلقه‌ای که محور آن $x$ است فقط از $M_x$ سیگنال می‌گیرد. در قرارداد ما، که مغناطش ساعت‌گرد می‌چرخد، $M_y$ همان نوسان را یک‌چهارم دوره زودتر دارد.» |
| 21 | e:59, e:1 | «میدان حلقه بیضی می‌پیماید»؛ heading «یکی می‌فرستد، دیگری دریافت می‌کند» | The TIP of the vector moves on an ellipse; a component neither sends nor receives. Both are read alone. | e:59 «نوک بردار میدان حلقه یک بیضی می‌پیماید»؛ e:1 «## دو مؤلفه چرخان میدان: یکی برای فرستادن، دیگری برای دریافت {#sec-ch32-e-rotating}» |
| 22 | e:35 | «هر دو میدان خود حلقه برای جریان یک آمپرند؛ سیگنال … $2\omega B_1^-MV/I$» | If they are for one ampere, the division by $I$ is wrong; in @eq-ch32-b1plus they are for the current $I$. «هر دو میدان» also reads "both fields". | «هر دو مؤلفه از میدان خود حلقه‌اند، هنگامی که جریانی با دامنه $I$ از آن می‌گذرد؛ …» |
| 23 | f:58 | «تعویض سیم با لوله فقط ۴ درصد نوفه را هدف می‌گیرد»؛ «لوله مقاومت آن را یک‌پنجم می‌کند» | 4 per cent of what? It is the share of the coil in the variance, and the upper limit of the change. «آن» has no owner. | «در ۵۰ میلی‌تسلا بیشتر نوفه از **خود حلقه** است. مقاومت حلقه لوله‌ای یک‌پنجم مقاومت حلقه سیمی است و نسبت سیگنال به نوفه آن تقریباً دو برابر است. در ۳ تسلا تقریباً همه نوفه از **آب** است؛ سهم حلقه سیمی از واریانس نوفه فقط ۴ درصد است، پس تعویض سیم با لوله نمی‌تواند واریانس را بیش از این کم کند.» |
| 24 | f:5, f:19, f:7 | headings «حلقه‌های جریان در آب»، «نخست یک حلقه از آب»؛ «میدان الکتریکی دایره‌ای» | «حلقه» is the coil in the whole chapter (202 times). «حلقه از آب» is a loop made of water. | f:5 «جریان گردابی در آب نمک»؛ f:19 «توان تلف‌شده روی یک دایره در آب»؛ f:7 «در آب میدانی الکتریکی می‌سازد که خط‌های آن دایره‌اند» |
| 25 | f:17, with `ch32-noise.tex` and @tbl-ch32-rb | «نوفه بدن» for a tank; the circuit has «بدن، 310 K», the drawing beside it «آب نمک» | Body, water, tank, phantom, «جسم رسانا» are used for one thing without a sentence that joins them. | Add in f:17 after «است.»: «در این فصل، $R_b$ و «نوفه بدن» برای هر جسم رسانای کنار حلقه به کار می‌رود؛ در آزمایش هادی، مخزن آب نمک جای بدن را گرفته است.» In the figure: «بدن یا آب نمک» with $T_b$ and no number. |
| 26 | main:3, then d:29, d:31, f:51–54, h:18, h:50, z:76 | «برای سیم، با مقاومت کل ۴۸٫۷ میلی‌اهم»؛ «سیم را تا ۷۷ کلوین سرد می‌کنیم» | «سیم» is the nickname of one loop and also the conductor of every loop («شعاع سیم» of the tube). Never announced. | main:3, add: «این دو را «حلقه سیمی» و «حلقه لوله‌ای» می‌نامیم.» Then in prose always these names. h:50 «رسانای حلقه سیمی را تا ۷۷ کلوین سرد می‌کنیم»؛ z:76 «بخش بزرگ نوفه از حلقه است» |
| 27 | a:53 | «حلقه اندکی توان به صورت موج می‌فرستد. این سهم با توان چهارم بسامد متناسب است.» | Power and exponent in neighbouring sentences; «این سهم» = of the power? Meant is the resistance. | «حلقه اندکی توان به صورت موج می‌تاباند. مقاومت متناظر با آن با $\omega^4$ متناسب است.» |
| 28 | i:26 | «شعاعی که بیشترین سیگنال را می‌دهد $1.41d$ است، با نوفه سیم‌پیچ $d$، و با نوفه بدن کمتر از نصف $d$» | Reads as if the radius of the largest SIGNAL changed with the noise. | «بیشترین سیگنال در شعاع $1.41d$ است. بیشترین نسبت سیگنال به نوفه، اگر فقط نوفه سیم‌پیچ باشد، در شعاع $d$ و اگر فقط نوفه بدن باشد، در شعاع $0.45d$ است.» |
| 29 | i:50 | «با نوفه بدنی که حلقه روی آن است حدود $0.45d$ است» | "the noise of a body on which the loop lies"; a key idea read alone. | «بهترین شعاع به منبع نوفه بستگی دارد. برای نقطه‌ای روی محور، در فاصله $d$ از صفحه حلقه، این شعاع حدود $d$ است اگر نوفه سیم‌پیچ غالب باشد، و حدود $0.45d$ اگر نوفه بدن غالب باشد و حلقه روی سطح بدن باشد. …» |
| 30 | d:39 | «تنها راه بهتر کردن حلقه کم کردن مقاومت کل یا دمای آن است»؛ «هندسه و میدان ثابت» | «حلقه کم کردن» is a garden path; «میدان» which? The sentence is about SNR, not about the loop. | «اگر هندسه و $B_0$ تغییر نکند، نسبت سیگنال به نوفه حلقه فقط با کاهش مقاومت کل یا کاهش دمای مقاومت‌ها بهتر می‌شود.» |
| 31 | j:30 | «خازن بیشتر نوفه را زیاد کرد» | Reads "the capacitor mostly increased the noise". | «افزودن خازن، نوفه را زیاد کرد» |
| 32 | j:21 | «دو سر تنها خازن آن … ولت ولتاژ دارد» | «دو سر تنها» (only two ends). | «ولتاژ دو سر خازن، که در این حلقه یکی است، $0.39\times145.9=57$ ولت است» |
| 33 | j:5 | heading «دور بیشتر: ولتاژ یا نسبت سیگنال به نوفه؟» | «دور بیشتر» reads as "farther" in a chapter about distance («دور از مخزن»). | «افزایش تعداد دور: ولتاژ بیشتر یا نسبت سیگنال به نوفه بهتر؟» |
| 34 | j:60 | «نوفه القایی بدن ($R_b$)» | $R_b$ is a resistance, not a noise; a segmented coil does reduce the ELECTRIC noise of the body. | «چرا قطعه‌بندی، مقاومت $R_b$ را، که از جریان گردابی در بدن است، کم نمی‌کند؟» |
| 35 | z:121, z:102, z:115 | $4/3\pi$؛ $\mu_0I/2\pi r$؛ $e^{-2kh}/2k$ | A slash with two factors below it: $4/3\pi$ is read as $\tfrac43\pi$, and the prefactor would become $\pi^2/3$. | $4/(3\pi)$؛ $\mu_0I/(2\pi r)$؛ $e^{-2kh}/(2k)$. The same for $1/\omega C$ in a:18, z:11, z:89: $1/(\omega C)$ |
| 36 | g:19 | «موج گذشته یا بازگشته را می‌سنجد» | «گذشته» = past; the glossary has «بازتابیده». | «و موج گذرنده از مدار یا موج بازتابیده از آن را می‌سنجد» |

## UNCLEAR

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 37 | g:23 | «دو حلقه کاوشگر … در دو سوی حلقه بگذارید. بدون حلقه، $S_{21}$ باید بسیار کوچک باشد» | Which loop is absent? | «… در دو سوی حلقه تشدید بگذارید (@fig-ch32-setup). وقتی حلقه تشدید را برمی‌دارید و فقط کاوشگرها می‌مانند، $S_{21}$ باید بسیار کوچک باشد.» |
| 38 | a:69 | «ولتاژ سیگنال و ولتاژ نوفه **مقاومت‌های همان حلقه** را به یک نسبت بزرگ می‌کند» | Can be read "makes the resistances of the loop larger". | «در تشدید، خازن امپدانس القایی حلقه را خنثی می‌کند. ولتاژ سیگنال و ولتاژ نوفه‌ای که از مقاومت خود حلقه است، هر دو در $Q$ ضرب می‌شوند؛ پس خازن بی‌اتلاف نسبت آن‌ها را تغییر نمی‌دهد.» |
| 39 | a:33, z:26, z:78, j:58 | «خازن ۳۶۰۰ بار کوچک‌تر می‌شود»؛ «خازن تشدید چند برابر می‌شود؟» | «بار کوچک‌تر» is not a defined operation and «بار» is charge; the capacitor is not smaller, its capacitance is. | a:33 «پس ظرفیت لازم $1/3600$ مقدار پیشین می‌شود: ۸٫۵ پیکوفاراد»؛ z:26، j:58 «ظرفیت خازن تشدید چند برابر می‌شود؟» |
| 40 | b:3 | «هادی حلقه تنظیم‌شده را مستقیم به کابل وصل می‌کند و تقریباً چیزی نمی‌گیرد» | «هادی حلقه» can be read "the conductor of the loop"; what does he not get? | «هادی کابل را مستقیم به حلقه تنظیم‌شده وصل می‌کند و سیگنالی در نوفه نمی‌بیند.» |
| 41 | b:35 | «می‌گوید چه کسری از دامنه موج … برمی‌گردد»؛ b:44 «تقریباً همه موج را بازمی‌گرداند» | $\Gamma$ is complex; the fraction is $\lvert\Gamma\rvert$. 0.96 is of the amplitude. | «… نسبت دامنه موج بازتابیده به دامنه موج رسیده به ورودی را، همراه با فاز آن، نشان می‌دهد. …»؛ b:44 «در ۳ تسلا سیم‌پیچ بدون بدن ۹۶ درصد دامنه موج را بازمی‌تاباند.» |
| 42 | b:42 | caption «تطبیق با مخزن تنظیم شده است» | «تنظیم» is the term for tuning; says nothing of the result. | «ضریب بازتاب حلقه لوله‌ای، وقتی خازن‌ها برای تطبیق کنار مخزن انتخاب شده‌اند» |
| 43 | b:48 | «واریانس نوفه را فقط ۱۲ تا ۳۲ درصد بیشتر می‌کند» | Per cent of which variance? | «پیش‌تقویت‌کننده … به واریانس نوفه حلقه فقط ۱۲ تا ۳۲ درصد می‌افزاید» |
| 44 | c:21 | «نقطه‌ای در عمق ۴ سانتی‌متر دیگر رفتار موجی را حس می‌کند»؛ «طول موج در آب به متر می‌رسد» | A point does not feel; «به متر می‌رسد» is no value (from the chapter's σ and ε I get about 2.6 m). | «و در عمق ۴ سانتی‌متر اثر انتشار موج دیگر ناچیز نیست. در ۵۰ میلی‌تسلا طول موج در آب بیش از ۲ متر است و رابطه درست می‌ماند.» |
| 45 | d:46, with d:19 | «چرا سیگنال ۳ تسلا حدود ۳۶۰۰ برابر … است؟» after «حدود ۴۰۰۰ برابر» | Two numbers for one ratio on facing pages. | «اگر تغییر $\beta$ را نادیده بگیریم، چرا سیگنال ۳ تسلا ۳۶۰۰ برابر، و نه ۶۰ برابر، سیگنال ۵۰ میلی‌تسلا است؟» |
| 46 | d:35 | «این راه آزمودن گیرنده است: …» | Reads "this way of testing the receiver is …". | «بنابراین گیرنده را می‌توان چنین آزمود: …» |
| 47 | e:7 | «کدام یک تقارن را شکسته است» | The answer (e:49) is two of the three together; the question allows one. | «چه چیزی تقارن را شکسته است: حلقه‌ای که کج نصب شده، جهت میدان $B_0$، آب نمک، یا چند تای آن‌ها با هم؟» |
| 48 | g:44 | «مقدار ۰٫۸ دسی‌بل یعنی نسبت حدود ۶» | Which ratio, $R_b/R_c$ (5) or $Q_u/Q_\ell$ (6)? | «۰٫۸ دسی‌بل یعنی $Q_u/Q_\ell\approx6$.» |
| 49 | g:58 | «دو دستگاه در دو سوی یک مرزند» | The boundary was never named. | «در دستگاه رومیزی نوفه سیم‌پیچ غالب است و در دستگاه بالینی نوفه بدن. مرز میان این دو حالت در کدام بسامد است، و …» |
| 50 | j:7, j:53, j:58 | «سطح مسی که جریان از آن می‌گذرد را ثابت می‌گیریم»؛ «و، با سطح مس ثابت، … را نه» | «سطح» = surface or cross-section; in j:53 the verb is lost. | j:7 «سطح مقطع کل مسی را که جریان از آن می‌گذرد ثابت می‌گیریم»؛ j:53 «تعداد دور، ولتاژ و امپدانس را تغییر می‌دهد؛ ولی اگر سطح مقطع کل مس ثابت بماند، نسبت سیگنال به نوفه حلقه تغییر نمی‌کند. …» |
| 51 | k:13, k:15, k:24, `ch32-pair.tex` | «۷ مگاهرتز فاصله»؛ «کوپلاژ نرفته است»؛ «فاصله از 127.7 MHz» | A difference of values is «اختلاف»; «نرفته است» is a riddle. | «اختلاف آن‌ها ۷ مگاهرتز است، در حالی که پهنای هر اوج ۰٫۲۳ مگاهرتز است»؛ «ولی کوپلاژ همچنان وجود دارد»؛ «اختلاف دو بسامد چقدر است؟»؛ axis «اختلاف بسامد با $127.7\ \mathrm{MHz}$ ($\mathrm{MHz}$)» |
| 52 | m:57 | «$\beta=2.47$ میکروتسلا بر آمپر، ۷٫۱ میکروتسلا بر ریشه وات، و ۷٫۹ وات» | A list of numbers without quantities. | «$\beta=2.47\ \mu\mathrm{T/A}$ و $B_1^+/\sqrt P=7.1\ \mu\mathrm T/\sqrt{\mathrm W}$ است؛ پس توان لازم ۷٫۹ وات است.» |
| 53 | z:72 | «حجم یک‌هشتم می‌شود و زمان با مجذور آن جبران می‌کند» | Subject and object are lost. | «حجم و سیگنال یک‌هشتم می‌شود. نسبت سیگنال به نوفه با $\sqrt{t_s}$ متناسب است، پس زمان ثبت باید $8^2=64$ برابر شود.» |

## WISH

| No | Place | Now | Problem | Corrected |
|---|---|---|---|---|
| 54 | k:5 | «جریان حلقه نخست، تنها و با همسایه‌ای یکسان.» | The caption does not say what is seen. | «با آمدن حلقه همسایه، یک اوج به دو اوج در دو سوی ۱۲۷٫۷ مگاهرتز تبدیل می‌شود و جریان در خود این بسامد تقریباً صفر است. هر دو حلقه دور از بدن‌اند.» |
| 55 | b:9, f:9, h:14 | «راست: … چپ: …» | True in print, but a row of pictures should be named, not placed. | b:9 «نمودار: … مدار: …»؛ f:9 «مدار: … طرح مخزن: …»؛ h:14 use the titles «مقاومت» and «نسبت سیگنال به نوفه» |
| 56 | e:51 | «خط‌های هم‌میدان» | Settled in Ch 22: «خط‌های هم‌اندازه میدان»; here of $B_1^+$ or $B_1^-$. | «خط‌های هم‌اندازه $B_1^+/I$ (فرستادن) و $B_1^-/I$ (دریافت): ۴، ۲، ۱ و ۰٫۵ میکروتسلا بر آمپر. …» |
| 57 | m:30 | «تصمیم از روی دو عدد» | The heading does not name its subject. | «انتخاب سیم از روی $Q_u$ و $Q_\ell$» |
| 58 | l:19, i:60 | «عدد 8»؛ «این رسانا چند بار دور بپیچد و در چند جا بریده شود» | Latin digit in prose; «دور بپیچد» is a garden path. | «عدد ۸»؛ «هنوز باید تعداد دور و تعداد قطعه را تعیین کنیم» |

## Glossary

| Row | Now | Proposed |
|---|---|---|
| 42 impedance matching | «تنظیم امپدانس سیم‌پیچ به 50 Ω برای انتقال بیشینه توان» | «تبدیل بی‌اتلاف امپدانس سیم‌پیچ، با چند خازن یا سلف، به مقداری که کابل و تقویت‌کننده برای آن ساخته شده‌اند، معمولاً [50 Ω]{.ltr}.» («تنظیم» is the word for tuning; the lesson's reason is the noise of the preamplifier.) |
| 637 loaded Q | «ضریب کیفیت با بدن» | Not a term beside «ضریب کیفیت بی‌بار», and the chapter uses it for a tank. Proposed: «ضریب کیفیت با بار»؛ «ضریب کیفیت سیم‌پیچ وقتی بدن یا فانتوم («بار» سیم‌پیچ) در جای خود است.» One sentence in g:7 explains «بار». This verdict rests on my knowledge of Persian engineering usage only. |
| 638 network analyzer | «موج بازتابیده و گذرنده مدار» | «دستگاهی که موج بازتابیده از مدار و موج گذرنده از آن را در هر بسامد می‌سنجد.» |
| 643 quadrature coil | see row 11 | «دو سیم‌پیچ با محورهای عمود بر هم؛ سیگنال یکی ۹۰ درجه تغییر فاز داده می‌شود تا با دیگری هم‌فاز شود و سپس جمع می‌شوند.» |
| 644 surface coil | «حلقه گیرنده‌ای که …» | The chapter also transmits with it: «سیم‌پیچی که روی سطح بدن و نزدیک ناحیه هدف قرار می‌گیرد.» |
| new | «ضریب کوپلاژ» is bold in k:7, without English and without a row | coupling coefficient, ضریب کوپلاژ, k, «نسبت القاوری متقابل دو حلقه یکسان به القاوری هر یک.», 32. In the text: «**ضریب کوپلاژ** ([coupling coefficient]{.ltr})» |

Checked and good: سیم‌پیچ رادیوفرکانس، ضریب کیفیت، تطبیق امپدانس، اصل تقابل، نوفه گرمایی، تحلیلگر شبکه، ضریب بازتاب، آشکارسازی ربعی، عدد نوفه، واهم‌بندی
agree with the glossary. That they are the usual Persian terms is my knowledge, not a source I opened. Rows 635, 636, 639 to 642 fit the use.

## Print faults

1. **Unit on the wrong side, 42 places.** `$a=5$ سانتی‌متر` prints with the unit beside $a$, not beside 5 (p. 9, 13, 16, 20, 35, 37, 38). The brief
   already asks for `$a=5\ \mathrm{cm}$`. Search: `=[^$]*[0-9]\$ ` followed by a unit. All of `a:24, 43`; `b:11–15`; `c:13, 52`; `d:29`; `e:12, 50`; `f:17, 29, 31, 41`;
   `i:3`; `j:21`; `m:14, 34, 53, 57`; `z:34, 38, 69–71, 77, 79, 87–90, 92`.
2. j:7: «یک‌$N$اُم» prints with the vowel sign on the $N$ (p. 29). Write «پهنای هر دور $1/N$ پهنای پیشین است».
3. Lines stretched by formulas: p. 39 («توان: $\tfrac12R_bI^2=\dots$», very bad), p. 14 («$P=\tfrac12RI^2$»), p. 27 («$R\propto a$»). Move to displays.
4. Citations broken over two lines print the bracket away from the year: p. 24 (Kumar), p. 30 (Webb), p. 40 (table 32.11).
5. Figure 32.5 stands inside the sentence «جمله … آن را جدا می‌کنیم» (p. 17 to 18). Large empty spaces on p. 8, 15, 18, 25, 32.
6. z:144–147: «متن کامل خوانده شد»، «چکیده» are notes on how a source was read; the brief forbids them in print.
7. No table cells touch, no mixed digits within a table. Signs are on the correct side.

## New recurring faults for all writers

1. **«سود» with a number**: gain or factor? A ratio is «… برابر می‌شود»; only an increase is «سود … درصد».
2. **A state and a machine with almost one name** («روی میز» unloaded, «دستگاه رومیزی»). Name the state: «دور از هر جسم رسانا».
3. **An object is not divided when its value is** («خازن را به دو نیم تقسیم کنید»). Say how many parts, how they are connected, and the value of each.
4. **«جنس» is the material**, not thickness or shape.
5. **A number after a label word becomes an index**: «سیگنال 2» beside «سیگنال ۲». Write «سیگنال: $2\mathcal E$».
6. **«تنها» before a noun after another noun** («دو سر تنها خازن»): rebuild with «که یکی است».
7. **A ratio and a difference are not synonyms** in a key idea: check the word against the formula.
8. **«گذشته» for "transmitted"** reads "past" → «گذرنده».
9. **An equality whose two sides have different units** (MHz on the left, kHz on the right).
10. **A person gets the name and the job of `outline/story.md`**; check both before the first scene.

## Nicknames for `outline/picture-words.yml`

(Not run on the whole book.)

- {word: 'نوفه را هدف می‌گیرد|درصد نوفه را هدف', term: 'سهم … از واریانس نوفه'}
- {word: 'پاداش می‌ده(?:د|ند)', term: 'نسبت سیگنال به نوفه را بیشتر می‌کند'} (i:42: «در یکی کاهش مقاومت حلقه و در دیگری انتخاب شعاع مهم‌تر است.»)
- {word: '(?:خازن|نشانه‌ای) رایگان', term: 'مقاومت می‌افزاید؛ بدون اندازه‌گیری اضافی'} (j:30, g:31)
- {word: 'رفتار موجی را حس می‌کند', term: 'اثر انتشار موج ناچیز نیست'}
- {word: 'حلقه[^.؛]{0,30} می‌بیند', term: 'از … سیگنال می‌گیرد؛ حساس است به'} (l:3, i:46)
- {word: 'کوپلاژ (?:نرفته|رفته) است', term: 'کوپلاژ وجود دارد / ندارد'}
- {word: 'حلقه(?:‌ای)? از آب|حلقه‌های جریان', term: 'جریان گردابی؛ دایره‌ای در آب'}
- {word: 'خط‌های هم‌میدان', term: 'خط‌های هم‌اندازه میدان'}

## Not checked

- The numbers were not recalculated, except the few that a sentence depended on (units of the bandwidth, 0.8 dB, $4/(3\pi)$, sign of $M_y$, wavelength at 2.13 MHz).
- No source was opened; whether the cited papers say what is claimed is the expert's part. The Python code was read only as print.
- Usual Persian engineering terms: judged from knowledge, no dictionary or web.
- Content, for the coordinator: the scene lets Hadi and Nilufar measure at 3 T, but `story.md` says that the clinical machine is a design study and is
  never built; z:181 says that none of the loops was built or measured. Either the scene names a borrowed scanner, or it says «محاسبه نشان می‌دهد».
