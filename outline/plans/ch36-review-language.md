# Chapter 36, language review

Counts: WRONG 9, MISLEADING 21, UNCLEAR 20, WISH 6 (56 rows). Read: every sentence, the 13 `.tex` files, print p08 to p49.
Place = letter of the file in `chapters/36/` and line (`c:7` = `_36-c-bits.qmd`, line 7; `z` = closing). Numbers in the corrections were recalculated by hand.

## WRONG

**W1** c:7 and z:118. Now: «مجذور میانگین $2^{2n}\Delta^2/8$»، «مجذور میانگین مشتق». Problem: this is the square of the mean, which is zero for a sine. The mean of the square is meant; b:35 has it right. Corrected: «میانگین مجذور آن $2^{2n}\Delta^2/8$ است»؛ «برای $v=a\sin2\pi ft$، میانگین مجذور مشتق $(2\pi fa)^2/2$ است».

**W2** g:50 (key idea). Now: «خطای لحظه نمونه‌برداری با بسامد متناسب است و در ۳ تسلا ۶۰ برابر دستگاه رومیزی اهمیت دارد.» Problem: the error of the instant does not depend on the frequency; the voltage error does. "60 times the importance" is no quantity. Corrected: «برای یک خطای زمان معین و دامنه یکسان، خطای ولتاژ با بسامد سیگنال متناسب است؛ در ۳ تسلا ۶۰ برابر دستگاه رومیزی است. فرستنده، گیرنده و مبدل باید از یک نوسان‌ساز و با لحظه شروع ثابت کار کنند.»

**W3** g:42. Now: «یک نمونه ۸ نانوثانیه‌ای زودتر یا دیرتر … در ۳ تسلا یک دور کامل عوض می‌شود.» Problem: (1) a whole turn is no change of phase, so the sentence says the opposite of what is meant; (2) 8 ns belongs to 125 MS/s, the 3 T receiver of the chapter has 10 ns; (3) a sample has no duration. $127.73\ \mathrm{MHz}\times10\ \mathrm{ns}=1.277$ turns, that is 460°, seen as 100°. Corrected: «اگر گیرنده در یک سطر به اندازه یک نمونه زودتر یا دیرتر شروع کند، فاز آن سطر عوض می‌شود: در دستگاه رومیزی، با فاصله نمونه ۸ نانوثانیه، ۶ درجه؛ در ۳ تسلا، با ۱۰ نانوثانیه، ۱٫۲۸ دور، که پس از کنار گذاشتن دور کامل ۱۰۰ درجه است.»

**W4** h:42 and h:47. Now: $14+4\log_2 625=52$ and $14+6\log_2 625=70$. Problem: false equalities (51.2 and 69.7); the reader who checks finds an error. The example (n:44) does it right. Corrected: `14+4\log_2 625=51.2`, then «پس ثبّات دست‌کم ۵۲ بیت لازم دارد»؛ «$14+6\log_2 625=69.7$، یعنی ۷۰ بیت».

**W5** e:19. Now: «نوفه تصویر، میانگین نوفه همه سطرهاست.» Problem: variances are averaged, not noise values or standard deviations. Corrected: «واریانس نوفه تصویر با میانگین واریانس نوفه همه سطرها متناسب است.»

**W6** l:24, z:54, z:101. Problem: settled word is «هارمونیک» (decisions, after Ch 3; «هماهنگ‌ها» is in `picture-words.yml`). Corrected: «هارمونیک هفتم آن درست همین عدد است»؛ «نزدیک‌ترین هارمونیک آن به ۲۱۲۸٫۹ کیلوهرتز کجاست؟»؛ «هارمونیک هشتم، ۲۱۱۲ کیلوهرتز».

**W7** g:46 «میان دو تحریک»، k:27 «پالس تحریک». Problem: «تحریک» is for nerves (rule after Ch 17). Corrected: «میان دو برانگیزش»؛ «با پالس برانگیزش در فاز صفر».

**W8** d:54. Now: «وقتی نوفه مبدل ۱۷ دسی‌بل پایین‌تر از نوفه سیم‌پیچ باشد، سهم آن فقط ۱ درصد است.» Problem: 17 dB is 2 per cent of the noise power; 1 per cent is the loss of SNR. Corrected: «وقتی توان نوفه مبدل ۱۷ دسی‌بل کمتر از توان نوفه سیم‌پیچ باشد، نسبت سیگنال به نوفه فقط ۱ درصد کم می‌شود.»

**W9** `ch36-levels.tex` and caption a:43. Problem: the axis reads «نسبت به نوفه باند تصویر», false for the third bar ($2^{14}$ to 1). $2^{14}$ is the number of codes, not «بزرگ‌ترین عدد ۱۴ بیتی». «بیرون می‌ماند» is a picture. Corrected axis: «نسبت ($\mathrm{dB}$)». Caption: «دو میله بالا: نسبت بزرگ‌ترین اکو به نوفه باند تصویر. میله پایین: نسبت تعداد عددهای مبدل ۱۴ بیتی به یک. نسبت گوی ۳ تسلا ۱۹ دسی‌بل بزرگ‌تر از میله پایین است؛ درس بعد نشان می‌دهد که این مقایسه معیار درستی نیست.»

## MISLEADING

**M1** z:9. Now: «۱۴ بیت با یک بهره دیگر بس نیست». Read as "with another gain". Corrected: «اگر نسبت از حدود ۸۴ دسی‌بل بیشتر باشد، تراشه ۱۴ بیتی با یک بهره کافی نیست.»

**M2** j:46. Now: «دلیل اصلی دو بیت بیشتر نیست، بلکه …». Read as "the reason is no more than two bits". Corrected: «دلیل اصلی، خود آن دو بیت اضافه نیست؛ دلیل این است که گستره مجاز بهره به ۱۱ دسی‌بل می‌رسد. پس گام‌های بهره می‌توانند درشت‌تر و پیش‌اسکن کم‌دقت‌تر باشد.»

**M3** h:46, h:39, n:42, n:44, n:54, z:21, z:126. «ثبات» (register) is written exactly like "stability": the heading «سرریز فقط با ثبات کافی بی‌زیان است» reads "harmless only with enough stability". It is never explained, nor is «سرریز». Corrected at h:39: «این جمع‌ها در **ثبّات** ([register]{.ltr}) نگه داشته می‌شوند، یعنی حافظه‌ای با تعداد بیت معین. اگر عدد از گنجایش ثبّات بیشتر شود، **سرریز** ([overflow]{.ltr}) رخ می‌دهد: شمارش از صفر ادامه می‌یابد.» Heading: «سرریز فقط وقتی بی‌زیان است که ثبّات بیت کافی داشته باشد». Write the tashdid everywhere. (h:21 uses «سرریز» earlier: define it there.)

**M4** a:19, c:3, l:32 «برد هادی». Read "conductive board" (the name follows a component directly; same fault as «سیم‌پیچ هادی»). Corrected: «بردی که هادی پیدا کرده است»، then «برد ۱۴ بیتی».

**M5** d:7 «بیشینه برد»، and full scale in general. «بیشینه برد» is "maximum range". «بیشینه مبدل» also collides with «عددهای بیشینه و کمینه مبدل» (e:33) and «بیشینه عددهای مبدل» (z:77). Ch 34 (closed) already has «بیشینه ورودی مبدل». Use that everywhere: «بیشینه ورودی این برد $+10\ \mathrm{dBm}$ است».

**M6** c:31. Now: «نسبت سیگنال به نوفه مبدل ۲۵۰ برابر، یعنی ۲۴ دسی‌بل، بهتر می‌شود». The factor 250 is a ratio of powers; every percentage of SNR in the chapter (33, 71, 95, 99.3) is a ratio of voltages. Corrected: «نسبت توان سیگنال به توان نوفه مبدل ۲۵۰ برابر می‌شود، یعنی ۲۴ دسی‌بل بیشتر.» And once, at the condition of the opening: «در این فصل درصدهای نسبت سیگنال به نوفه، نسبت ولتاژها هستند.»

**M7** d:9, d:23, d:34, e:19, table j:40, figure `ch36-gain`: per cent of what? d:23 «۹۹٫۳ درصد مقدار ورودی مبدل» even reads as a per cent of the input value. Corrected, d:9: «نسبت سیگنال به نوفه به ۷۱ درصد مقداری می‌رسد که بدون نوفه مبدل داشت». d:23: «در این نقطه نسبت سیگنال به نوفه ۹۹٫۳ درصد مقدار آن بدون نوفه مبدل است.» Caption j:40: «نسبت سیگنال به نوفه، تقسیم بر مقدار آن بدون نوفه مبدل. …». The others can then say «… درصد همان مقدار».

**M8** i:20 «اکوی عقب‌افتاده». «عقب‌افتاده» is an insulting word for a disabled person. Corrected: «اکویی که دیرتر ثبت شده است، در فضای $k$ جابه‌جا می‌شود.» Also caption i:16: «شکل دو منحنی یکی است؛ خروجی گیرنده ۱۶۰ میکروثانیه دیرتر است.»

**M9** e:29. Now: «مقداری یکسان از همه پیکسل‌ها کم می‌شود. … زمینه … روشن می‌شود.» Subtracting makes the background brighter: a contradiction for the reader, because the magnitude is not mentioned. Corrected: «مقدار زمینه از صفر به عددی منفی می‌رسد. تصویر اندازه، قدر مطلق را نشان می‌دهد؛ پس زمینه خاکستری دیده می‌شود.»

**M10** «اشباع» (e:17, e:27, e:33, f:33, j:48, z:82). In chapters 12 and 16 it is magnetization with $M_z=0$, in 8 iron. «اکوهای نزدیک مرکز اشباع می‌شوند» can be read as echoes without signal. The device saturates, not the echo. One sentence at d:50: «این اشباع مبدل است و با اشباع مغناطش در @sec-ch12 ارتباطی ندارد.» Caption e:17: «… فقط اکوهای نزدیک مرکز با این بهره مبدل را اشباع می‌کنند.» j:48: «با ۶ دسی‌بل بهره بیشتر از $G_{\max}$، قله اکوی مرکز ۳ دسی‌بل از بیشینه ورودی مبدل بیشتر می‌شود و بریده می‌شود.»

**M11** «پله»: the step of the converter, and also a step of the gain (e:25, e:37, j:46, z:159) and of the test signal (l:12). In e:25 «پله نامی ۶ دسی‌بل» is read as a converter step. Gain: «گام بهره». Corrected e:25: «گام بهره‌ای که سازنده ۶ دسی‌بل، یعنی ۲٫۰۰ برابر، اعلام کرده بود، در اندازه‌گیری ۲٫۱۲ برابر بود».

**M12** «پنجره» has three meanings: «نگاه کردن از پشت پنجره» (f:5, never explained), «پنجره بهره» (j, z), «پنجره خوانش» (i:28); in Ch 4 it is the window function. «پنجره بهره» is used from j:11 without a definition, and «باز است / بسته شود / نمی‌گذارد» are figures. Decision: **گستره مجاز بهره**. Define at d:40: «اختلاف $G_{\max}-G_{\min}$ را **گستره مجاز بهره** می‌نامیم.» j:11: «این مقدار پهنای گستره مجاز بهره است. اگر منفی باشد، هیچ بهره‌ای هر دو شرط را برآورده نمی‌کند.» j:31: «با کم شدن هر بیت مؤثر، گستره مجاز بهره ۶ دسی‌بل باریک‌تر می‌شود. تا وقتی این گستره مثبت است، با بهره درست حداکثر ۵ درصد از نسبت سیگنال به نوفه کم می‌شود.» (now «تقریباً چیزی … نمی‌رود», while the chapter's own limit allows a loss of up to 5 %). f:5 heading: «آلیاسینگ عمدی».

**M13** «مزاحم» means the alias frequency in f, n, z:42, z:89 (nothing need be there) and a source of interference in l. Alias: «بسامد آلیاس», e.g. table f:23 «نزدیک‌ترین بسامدهای آلیاس (مگاهرتز)». Keep «مزاحم» for l, as in Ch 4.

**M14** f:23, last header «تضعیف کمتر با همان فیلتر». Reads "less attenuation". Corrected: «تضعیف آن که کمتر ضعیف می‌شود (دسی‌بل)», or simply «کمترین تضعیف این دو بسامد (دسی‌بل)».

**M15** f:3. Now: «باند سیگنال باید در پهنایی به اندازه نصف نرخ نمونه‌برداری جا بگیرد». The glossary row of the theorem (Ch 4) says «پهنای نرخ نمونه‌برداری» (complex samples). Corrected: «برای نمونه‌های حقیقی، باند سیگنال باید در بازه‌ای به پهنای نصف نرخ نمونه‌برداری جا بگیرد».

**M16** f:31. Now: «سازنده ورودی این برد را فقط تا ۶۰ مگاهرتز تعریف کرده است» reads "the maker of the input". Corrected: «افزون بر آن، طبق صفحه سازنده، ورودی این برد فقط تا ۶۰ مگاهرتز کار می‌کند.» Same line, «بد افتاده است» → «با این نرخ، سیگنال به مرز ناحیه بسیار نزدیک است».

**M17** j:50, product sentence. Now: «برد ۱۶ بیتی SDRlab … انتخاب راحت‌تری است؛ ولی …». A purchase recommendation from a data sheet of the chip, while the lesson teaches that a board is worse than its chip. Corrected: «برد ۱۶ بیتی [SDRlab]{.ltr} برای رومیزی [@redpitaya_sdrlab]: ورودی ۵۰ اهمی دارد و گستره مجاز بهره، اگر با برگه داده تراشه آن حساب شود، ۳۱ دسی‌بل است. نوفه خود برد را نمی‌دانیم و این مقایسه توصیه خرید نیست. برد موجود شرط گروه را برآورده می‌کند.» Same line: «مبدل ۲۵۶ میلیونی» reads as a price → «مبدلی با ۲۵۶ میلیون نمونه در ثانیه».

**M18** l:18. Now: «اگر عدد نوفه بهتر شد، نوفه از مبدل است. اگر نشد، پیش از بهره متغیر است.» «بهتر» has no direction, and answer 8 (z:102) names also the supply and the last amplifier. Corrected: «اگر عدد نوفه کمتر شد، منشأ نوفه پس از بهره متغیر است: مبدل، تغذیه آن یا آخرین تقویت‌کننده. اگر تغییر نکرد، منشأ پیش از بهره متغیر است.»

**M19** l:7, safety. «این آزمون‌ها باید با فرستنده خاموش و جدا از زنجیره انجام شوند»: who is separate, the tests or the transmitter? «مقاومت ۵۰ اهم کوچکی» reads "a small 50 ohm". Corrected: «پیش از این آزمون‌ها فرستنده باید خاموش و خروجی آن از زنجیره جدا شده باشد. مقاومت ۵۰ اهمی که جای سیم‌پیچ را می‌گیرد، برای توان پالس ساخته نشده است.» Keep the rest of the paragraph.

**M20** m:39 (key idea). «داده هر کانال را به حدود یک‌شصتم می‌رساند»: true only for the 3 T example (200 to 3.2 MB/s); on the bench it is about 1/680. Corrected: «در مثال ۳ تسلا، کاهش نرخ دیجیتال داده هر کانال را به حدود یک‌شصتم می‌رساند، …».

**M21** n:6, z:66. dB without its quantity: «پیش‌تقویت‌کننده ۰٫۵ دسی‌بلی» reads as gain; «۷۳٫۱ دسی‌بل», «مبدل ۷۳٫۱ دسی‌بلی». Corrected: «پیش‌تقویت‌کننده‌ای با عدد نوفه ۰٫۵ دسی‌بل»؛ «مبدلی با $\mathrm{SNR}_{\mathrm{FS}}=73.1\ \mathrm{dB}$». Also j:46 «نسبت ۷۵ دسی‌بل» beside $D=75$: «اگر $\mathrm{SNR}_{\mathrm{FS}}$ را به جای ۸۰، ۷۵ دسی‌بل بگیریم».

## UNCLEAR

**U1** a:37. «برای مبدل، مهم‌ترین توان بزرگ‌ترین موج سینوسی است که …» is a garden path, and the text defines a power, the glossary a wave. Corrected: «بزرگ‌ترین موج سینوسی که در محدوده ورودی مبدل جا می‌شود، **بیشینه ورودی مبدل** ([full scale]{.ltr}) نام دارد. آن را با توانش بیان می‌کنیم: دامنه ۱ ولت روی ۵۰ اهم، ۱۰ میلی‌وات یا $+10\ \mathrm{dBm}$ است.»

**U2** Main file, line 5 and the two conditions: «مبدل», «بیشینه مبدل» come before their definitions (a:19, a:37). Corrected: «مبدل آن، یعنی مداری که ولتاژ را به عدد تبدیل می‌کند، ۱۴ بیت دارد»؛ «دوم، بزرگ‌ترین اکو دست‌کم ۳ دسی‌بل پایین‌تر از بزرگ‌ترین موجی بماند که مبدل می‌پذیرد».

**U3** «نوفه سیم‌پیچ» from d:9 on includes the preamplifier (d:7, j:54). Say it once at d:7: «این مجموع را از این پس نوفه سیم‌پیچ می‌نامیم.»

**U4** d:59 (key idea). «به بیش از نوفه مبدل می‌رساند» would allow 1 dB; the condition needs 9.7. Corrected: «بهره درست، نوفه سیم‌پیچ را حدود ۱۰ دسی‌بل یا بیشتر بالاتر از نوفه مبدل می‌برد و بزرگ‌ترین سیگنال را ۳ دسی‌بل پایین‌تر از بیشینه ورودی نگه می‌دارد. چنین بهره‌ای فقط وقتی وجود دارد که نسبت بیشینه ورودی مبدل به نوفه آن در باند تصویر، حدود ۱۳ دسی‌بل از نسبت بزرگ‌ترین سیگنال به نوفه سیم‌پیچ بیشتر باشد.»

**U5** d:48, heading «آنچه عدد دیگر برنمی‌گرداند»: a riddle, also "what another number …". → «اشباع پس از نمونه‌برداری جبران نمی‌شود».

**U6** c:50, c:54, z:17 «نوفه میان بسامدها پخش باشد» reads "between the frequencies". → «نوفه مبدل باید روی همه بسامدها، از صفر تا نصف نرخ نمونه‌برداری، یکنواخت پخش باشد.»

**U7** e:33. «عددهای بیشینه و کمینه مبدل را در هر خوانش بشمارد». Corrected: «دستگاه باید در هر خوانش بشمارد که چند نمونه برابر بزرگ‌ترین یا کوچک‌ترین عدد ممکن مبدل شده است، و اگر چنین نمونه‌ای هست خبر بدهد.»

**U8** e:7. «در نقطه‌ای بزرگ‌ترین است که به مرکز فضای $k$ نزدیک‌تر است»؛ «بیشینه نوسان‌های آن». Corrected: «بزرگ‌ترین مقدار هر سطر در نزدیک‌ترین نقطه آن به مرکز فضای $k$ است. دامنه سیگنال گوی با فاصله از مرکز نوسان می‌کند؛ جدول، قله این نوسان‌ها را نشان می‌دهد.»

**U9** e:37. «این بزرگ‌ترین اکوی تصویربرداری است»: «این» is the run. → «اکوی این اجرا، بزرگ‌ترین اکوی تصویربرداری است.»

**U10** e:23 heading «دو بهره باید به هم بخورند» (can mean "collide") → «اندازه‌گیری نسبت دو بهره». e:41 «اگر یک بهره برای همه نرسد» → «اگر یک بهره برای همه سطرها کافی نباشد».

**U11** g:30 «لرزش خود تراشه‌ها», g:32 «نوفه لرزش», z:19 «لرزش تصادفی»: a chip that shakes. Always «لرزش زمانی»; g:32 «نوفه ناشی از لرزش زمانی».

**U12** g:40. «همه لحظه‌ها از یک نوسان‌ساز ساخته می‌شوند: بسامد پالس، …»: frequencies are not instants. → «**همه بسامدها و زمان‌ها از یک نوسان‌ساز ساخته می‌شوند**: …».

**U13** g:46. «ساعت خوب آهنربا را ثابت نمی‌کند» reads "the magnet's good clock"; «آهنربای رومیزی … ۲۵۵ هرتز پایین می‌آید». Corrected: «ساعت دقیق از رانش میدان جلوگیری نمی‌کند. با هر ۰٫۱ درجه گرم شدن آهنربای رومیزی، بسامد لارمور ۲۵۵ هرتز کم می‌شود». Heading «رانش» → «رانش میدان آهنربا».

**U14** g:7 «بیشترین شیب موجی با دامنه یک $2\pi f$ است» reads "amplitude of one 2πf". → «اگر دامنه موج ۱ باشد، بیشترین شیب آن $2\pi f$ است.» g:38 «سطرها با هم نمی‌خوانند» → «فاز سطرها با هم سازگار نیست».

**U15** h:27 «هر دو کانال»: no channels were introduced here, and in the chapter «کانال» is a receive channel. «شماره فاز، سطر جدولی …» is no clear sentence. Corrected: «مقدار شمارنده تعیین می‌کند که کدام سطر از جدول کسینوس و سینوس خوانده شود. هر دو مؤلفه $I$ و $Q$ از همین جدول و همین شمارنده ساخته می‌شوند؛ پس نابرابری دامنه و فاز، که در مدار آنالوگ هست، میان آن‌ها پیش نمی‌آید.» k:13 heading: «دو کانال نابرابر $I$ و $Q$».

**U16** h:13. A sentence without a verb («حالا همان موج با ۹۰ درجه فاز …»), and «ضرب، یکی را می‌ایستاند و دیگری را دو برابر تندتر می‌کند». Corrected: «اکنون فاز موج را ۹۰ درجه می‌گیریم.»؛ «موج حقیقی جمع دو بردار چرخان با جهت‌های مخالف است. پس از ضرب، یکی ساکن می‌شود و دیگری با دو برابر بسامد می‌چرخد. میانگین، دومی را حذف می‌کند.»

**U17** h:52. «بسامدهای کمی بیرون از باند»: few, or a little outside? → «بسامدهایی را که بیرون از باند ولی نزدیک لبه آن‌اند، عبور می‌دهد». «تا ۰٫۳ درصد هموار است» → «تغییر پاسخ در باند تصویر از ۰٫۳ درصد کمتر است».

**U18** h:58 to 63, `ch36-chain`, `ch36-filter`, z:20: after the terms CIC and FIR are taught, tables and captions go back to «میانگین‌گیری» and «فیلتر پایانی»; a column «میانگین‌گیری» with the value 625 is a rate reduction. Headers: «کاهش نرخ در [CIC]{.ltr}»، «نرخ پس از آن»، «کاهش نرخ در [FIR]{.ltr}». Key idea h:69 «قرینه و نوفه»: read alone nobody knows what «قرینه» is → «مؤلفه‌ای را که به دو برابر بسامد رفته است و نوفه بیرون از باند را».

**U19** k:7. «این بسامد آینه است و با تصویر پزشکی ارتباطی ندارد»: no Persian reader would connect them; it warns about the English word. → «در انگلیسی آن را [image frequency]{.ltr} می‌نامند، ولی منظور از [image]{.ltr} در اینجا تصویر پزشکی نیست.» k:33 «نقطه وسط» → «نقطه روشن در مرکز تصویر».

**U20** m:18. «نسبت بیشینه به کف نوفه‌ای که نباید خراب شود». Corrected: «برای گوی، خطای گرد کردن خروجی باید ۱۲٫۷ دسی‌بل یا بیشتر پایین‌تر از نوفه سیم‌پیچ بماند. پس نسبت بزرگ‌ترین اکو به این خطا باید حدود ۱۱۶ دسی‌بل باشد؛ این حدود ۱۹ بیت است.» (I read 116 as $103.1+12.7=115.8$: the expert or writer must confirm that this is its origin; 12.7 contains the 3 dB of headroom.)

## WISH

**S1** Nicknames in sentences that are read alone: «برد کشو» (heading j, tables, captions, key idea j:61), «بیت روی جعبه» (key idea c:54), «$D$ انسان», «پنجره انسان». → «برد ۱۴ بیتی»، «تعداد بیت اسمی»، «$D$ در تصویربرداری از انسان». «برد کشو» may stay in the running story.

**S2** Rounding noise: the term «کوانتش» is taught in bold (b:35) and then never used; «نوفه گرد کردن» stands in c:7, c:17, z:15, z:30. → «نوفه کوانتش»; «گرد کردن» stays for the act. Chapters 38, 39, 48 and 57 use «کوانتش».

**S3** Direction: «در جهت خوانش / کدگذاری فاز» (f:9, f:43, g:42, l:3) → «در راستای …» (line, no sense), as in Ch 13, 15 and 16.

**S4** l:24 «عددهای این بند ساختگی‌اند», z:190 «نوفه ساختگی»: "faked" (rule after Ch 18). → «عددهای این بند برای مثال انتخاب شده‌اند»؛ «نوفه شبیه‌سازی‌شده».

**S5** Rates without «در ثانیه» («۱۰۰ میلیون نمونه» in the heading f:1, m:7, n:34, z:103), and g:42 «کنسول باز» ("open console") → «کنسول متن‌باز», as in the whole book. z:73 «چهار برابر بیشتر، ۰٫۱۲ پله» → «چهار برابر، یعنی ۰٫۱۲ پله». z:76 and z:79: «۸۲٫۷» and «۶» lack «دسی‌بل».

**S6** m:26, near the patient: «گرمای مدار نباید به بیمار برسد» describes a wish, no test. → «پیش از هر استفاده روی انسان باید با اندازه‌گیری نشان داده شود که سطح نزدیک بدن از دمای مجاز گرم‌تر نمی‌شود؛ این فصل چنین چیزی را نشان نمی‌دهد.» m:24 «توان هر کانال» → «توان مصرفی هر کانال». m:24 «چکیده مقاله نهایی …» belongs only in the data table, where it already stands.

## Title

Now two lines, «تبدیل پایین» is word-for-word English and not the glossary's «پایین‌آوری», and «بودجه نوفه» is one part of five. Proposed for the chapter and `chapters.yml`: **«گیرنده دیجیتال: از ولتاژ سیم‌پیچ تا داده فضای k»**. Second choice: «گیرنده دیجیتال: مبدل، بهره و پایین‌آوری بسامد».

## Decisions about the words (counts: word search in `chapters/`)

| Word | Decision | Reason |
|---|---|---|
| مبدل / مبدل آنالوگ به دیجیتال | full form once, then «مبدل» | Ch 4, 6, 34 already do so. Ch 31 (not yet rewritten) uses «مبدل» for a power converter: write «مبدل توان» there |
| بیت مؤثر | keep | clear; also in Ch 57, 58 |
| نوفه کوانتش | use it (S2) | 0 uses now; «کوانتش» in nine other chapters |
| گستره پویا | no; **گستره دینامیکی**, the name of $D$ | «پویا» 0 uses; later chapters have «دامنه / محدوده دینامیکی», no finished one has a term. Now $D$ has no name, and «گستره قابل ثبت», «گستره ۸۱ دسی‌بل» mean the same |
| اشباع | keep «اشباع ورودی»; the converter saturates, never the echo; one warning sentence | M10 |
| سرریز | keep for registers, define | M3; in Ch 31 it means "headroom": change there |
| بهره؛ بهره پردازش | keep both; add once «بهره پردازش ولتاژ را زیاد نمی‌کند؛ فقط نوفه را کم می‌کند» | settled word for gain |
| نمونه‌برداری مستقیم | keep, but define in f | used in k:29 and m:24 without definition; 12 uses in Ch 38, 40, 43 |
| زیرنمونه‌برداری | never here; «نمونه‌برداری در ناحیه بالاتر» (as z:128) | Ch 18 owns it; this chapter correctly avoids it |
| ناحیه نایکوئیست | keep | Ch 4 has «بسامد نایکوئیست» |
| پایین‌آوری دیجیتال | keep; at first use «پایین‌آوری دیجیتال بسامد» | otherwise lowering of what? |
| نوسان‌ساز عددی | keep | same word in Ch 38 |
| دسیماسیون | no; «کاهش نرخ», first time «کاهش نرخ نمونه‌برداری» | settled after Ch 4 |
| افت لبه باند | keep, not «لبه فیلتر» | the droop is at the edge of the passband |
| تأخیر گروه | **تأخیر گروهی** | 40 uses in eight other chapters; «گروه» is the team of the book: "the group's delay" |
| لرزش زمانی | keep; first bold «لرزش زمانی ساعت»; never «لرزش» alone | «لرزش» is mechanical in Ch 5, 20, 25, 29. «جیتر» stands 116 times in Ch 38, 41, 44, 48, 57, 58: carry list |
| ساعت | readable after g:3 if the first use is «ساعت نمونه‌برداری» or «ساعت مشترک»; not before an object (U13), no durations in hours nearby | |
| همدوسی فاز | not used here, rightly; for later chapters «همدوسی فاز فرستنده و گیرنده» | «همدوسی» alone is the spin term of Ch 9 |
| خط ناخواسته | keep for a peak in the spectrum; the stripe in the image is «نوار باریک» (l:3) | |
| پنجره بهره | **گستره مجاز بهره** | M12 |
| کانال | alone = one receive channel; «کانال‌های $I$ و $Q$» always with the letters | Ch 2 and 34 |

## Glossary

Change: full scale → «بیشینه ورودی مبدل»; group delay → «تأخیر گروهی», definition «زمانی که پوش سیگنال هنگام عبور از فیلتر به تأخیر می‌افتد»; clock jitter → «لرزش زمانی ساعت»؛ digital down-conversion → «پایین‌آوری دیجیتال بسامد».
Wrong or weak definitions: **digital receiver** (old row) has «پایین‌تبدیل» and «دیجیتالی‌سازی»; the text defines it as the chain AFTER the converter. → «زنجیره‌ای که پس از مبدل، با محاسبه روی عددها، سیگنال را به نزدیک بسامد صفر می‌برد، فیلتر می‌کند و نرخ آن را کم می‌کند.» **ADC** (old row): sampling only, no numbers → «مداری که ولتاژ را در زمان‌های منظم به عدد صحیح تبدیل می‌کند.» **CIC**: «برابر چند میانگین متحرک» → «هم‌ارز چند میانگین متحرک پشت سر هم، همراه با کاهش نرخ». **overload**: «بزرگ‌تر شدن سیگنال از محدوده ورودی» → «حالتی که سیگنال از محدوده ورودی مبدل یا تقویت‌کننده بیشتر است و قله‌های آن بریده می‌شود.» **process gain**: add «نسبت بیشینه ورودی به نوفه مبدل». The other rows are right.
New: dynamic range «گستره دینامیکی»; register «ثبّات»; overflow «سرریز»; direct sampling «نمونه‌برداری مستقیم»; quantization noise «نوفه کوانتش»; quantization step (LSB) «پله مبدل»; sampling clock «ساعت نمونه‌برداری» (bold in g:3, but without English name and without a row).

## Print

(Page numbers are those of the image files.)

- p12, p19, p23, p24, p36, p41: captions of the tables dither, lines, rates, jitter, tests and summary have no full stop (decision after volume 1).
- p22 (printed 21): upper part of the page empty above the zone figure; p37 (printed 36): half a page empty before the data-rate table.
- `ch36-jitter`: the drawn waves have a ratio of 10, the text says 60, and the time error is enormous. Add to the caption: «برای دیده شدن، خطای زمان بزرگ و نسبت بسامدها کوچک‌تر از واقعیت کشیده شده است.»
- `ch36-chain`: «همه به یک سو» says nothing → «هر دو جابه‌جا شده». `ch36-answer`: «+2 تا +25» without unit; the caption «از ۲ و برای انسان تا ۲۵ دسی‌بل می‌رود» → «در ۳ تسلا، بهره متغیر برای گوی ۲ و برای انسان ۲۵ دسی‌بل است.»
- `ch36-zones`: the lower axis has no name («بسامد دیده‌شده ($\mathrm{MHz}$)»).
- p43: «گام شما در مثال 36.3. ۳۳ بیت»: two numbers meet; begin with a word («ثبّات ۳۳ بیت لازم دارد و …»).
- «(MaRCoS 2023)» is printed instead of the authors; `refs.bib` now has them, so the next render should repair it.
- No wrong order of Latin and Persian was found in the units and type names on the pages.

## New recurring faults for all writers

1. «مجذور میانگین» is the square of the mean; the mean square is «میانگین مجذور».
2. A factor in dB is a ratio of powers, a per cent of SNR here a ratio of voltages: say which. "x dB amplifier / converter" names no quantity.
3. A phase change of whole turns is no change: give the remainder.
4. A rounded-up integer is not written behind «=».
5. «دیگر» after a noun ("another") and «بیشتر نیست» ("no more than") turn a sentence round.
6. A person's or a maker's name directly before or after a component («برد هادی», «سازنده ورودی»).
7. «عقب‌افتاده» is an insult: «دیرتر», «با تأخیر». A register is «ثبّات», with tashdid.

## For `picture-words.yml`

«پنجره (بهره|انسان)» → گستره مجاز بهره; «بیت روی جعبه» → تعداد بیت اسمی; «برد کشو» (heading, table, caption, key idea) → برد ۱۴ بیتی; «برد هادی» → برد ۱۴ بیتی; «عقب‌افتاده» → دیرتر، با تأخیر; «میانگین ارزان» → میانگین‌گیری بدون ضرب; «دو بهره … به هم بخورند» → نسبت دو بهره; «هماهنگ (هفتم|هشتم)» → هارمونیک. In running text also «گم شده است» (c:25, bits "lost in noise") and «باز است» (f:17, input "open" to 750 MHz → «پهنای باند ورودی … است»).

## Not checked

The sources (no web), the measured values quoted from them, the programs and the curves in the figures. Of the numbers only those in the rows above. The web edition. The word search in chapters that are still first drafts was by count and a few samples, not by reading.
