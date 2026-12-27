# Chapter 4: review of the Persian editor

**Counts:** WRONG 8, MISLEADING 20, UNCLEAR 20, WISH 7 (55 rows); glossary 8 rows; layout 4 rows.
Files are named by their letter: `a` = `chapters/04/_04-a-series.qmd`, …, `z` = `_04-z-closing.qmd`; the number is the line.
Corrected sentences already use «هارمونیک» and «آلیاسینگ» (see the two questions).

## The two questions

### 1. harmonic: «هارمونیک» is right

- **Evidence in the chapter.** «هماهنگ» also means "coordinated", and «هماهنگی» means "harmony, coordination". z:7 prints «فیلتر نمی‌تواند هماهنگی را که روی خود خط آب بیفتد حذف کند»: it reads "the filter cannot remove the harmony". «هارمونیکی را که» has one reading. The same accident stands in Ch 31, line 201 («نخستین هماهنگی که باقی می‌ماند»).
- **Evidence in the book.** The old chapters have «هارمونیک» 293 times in 36 files. For harmonics, «هماهنگ» stands in Ch 4, 8, 31 and 32. The glossary has «هارمونیک‌های کروی», «هارمونیک زونال», «تابع هارمونیک».
- **Outside.** The Persian Wikipedia article «سری فوریه» uses «هارمونیک» and never «هماهنگ». The article «هارمونیک» gives «هماهنگ» and «همساز» as synonyms (for the harmonic series). So «هماهنگ» is not an error; it is the weaker choice here.
- **Do not replace blindly.** «نوسانگر هماهنگ» (harmonic oscillator: Ch 6, 10, 24) is the fixed name in physics; keep it, or settle it separately. «هماهنگ» = matched, synchronised (Ch 1, 14, 19, 23, 34, 39, 41, 48) and «آب هماهنگ‌شده» (coordinated water, Ch 16) stay.
- In this chapter: 33 places in the text, and the labels in `ch04-series.tex` lines 5 and 12 (five labels).

### 2. aliasing: «آلیاسینگ» for the phenomenon, «تاخوردگی تصویر» only for what is seen in an image

The book has **five** words, not three:

| Word | Uses in `chapters/` | Verdict |
|---|---:|---|
| الایاسینگ، الایاس‌شده | 34 in 11 files | Wrong letters. In *alias* the «l» is followed by «i», then «a»: آ‌ل‌ی‌ا‌س. «الایاس» puts «ا» before «ی» and reads "al-āyās" |
| آلیاسینگ، آلیاس، ضدآلیاسینگ | 31 in 8 files | **Keep.** The letters follow the English word, and it already forms «فیلتر ضدآلیاسینگ» |
| آلایش | 64 in 6 files; for aliasing in Ch 18, 36, 45, 46, 47 | **Remove for aliasing.** It means contamination, and Ch 26 uses it with that meaning («آلایش فلزی») |
| تاخوردگی، تاخورده | 49 in 9 files | Keep for images. Ch 36 and 40 use it for spectra: change to «آلیاسینگ» |
| هم‌پوشانی ([aliasing]{.ltr}) | Ch 44, line 123 | Change. Overlap of the copies is the cause, not the name |

- Outside: the Persian Wikipedia article is titled «الایزینگ», with «دگرنامی» and «ایلیاسینگ» beside it. There is no single settled Persian word. «دگرنامی» is unsuitable: the same encyclopaedia uses it for metonymy.
- I could not open a printed Persian signal-processing textbook. The verdict on «آلیاسینگ» rests on the letters and on the use in this book, not on a count of textbooks.
- Rule to record: aliasing = «آلیاسینگ»; its result in an image = «تاخوردگی تصویر», verb «روی تصویر می‌افتد»; anti-aliasing filter = «فیلتر ضدآلیاسینگ»; never الایاسینگ, آلایش, هم‌پوشانی.
- In this chapter: j:1, j:17, j:80, z:98, `ch04-map.tex` line 8, and the glossary row.

## WRONG

**W1** d:54. Now: «عکس آن هم درست است». Problem: in this lesson «عکس» is the photograph (d:3, 13, 21, 70), and «عکس قضیه» in mathematics is the converse, which is a different statement. What follows is the dual theorem. Corrected: «چون دو رابطه رفت و بازگشت فقط در علامت نما فرق دارند، قضیه با جابه‌جا شدن نقش دو حوزه نیز درست است: **طیف حاصل‌ضرب دو تابع، کانولوشن طیف‌های آن‌هاست.**»

**W2** g:73. Now: «هیچ سیگنال کوتاهی طیف کاملاً محدود ندارد». Problem: «کوتاه» is not the condition; a long record of finite length has no band-limited spectrum either. Corrected: «هیچ سیگنال ناصفری که مدت محدود دارد، طیف کاملاً محدود ندارد. سری بالا هم بی‌نهایت جمله دارد. پس قضیه در عمل به صورت تقریبی به کار می‌رود: …»

**W3** k:39. Now: «متناهی و کران‌دارند و دو شرط نخست انتگرال $s$ را دارند … نشان می‌دهد چرا سطر دوم لازم است». Problems: «دو شرط نخست انتگرال» cannot be parsed; and «لازم» contradicts the caption of the same table («این شرط‌ها لازم نیستند»). Corrected: «سیگنال‌هایی که در آزمایشگاه ثبت می‌شوند مدت محدود و اندازه کران‌دار دارند. پس $\int\lvert s\rvert\,dt$ و $\int\lvert s\rvert^2dt$ برای آن‌ها متناهی است. مستطیل @eq-ch04-rect نشان می‌دهد چرا سطر دوم به شرطی درباره $S$ هم نیاز دارد: انتگرال قدر مطلق سینک متناهی نیست و رابطه بازگشت در محل جهش فقط میانگین دو مقدار دو سو را می‌دهد.»

**W4** k:22, m:22, h:46. Now: «$8/\pi^2=81$ درصد»، «$e^{-0.256/0.15}=18$ درصد»، «$1-0.64=36$ درصد». Problem: the printed equality is false ($8/\pi^2=0.81$); the word «درصد» outside the formula does not repair it. Corrected: «$8/\pi^2=0.81$، یعنی ۸۱ درصد»؛ «$e^{-0.256/0.15}=0.18$، یعنی ۱۸ درصد»؛ for h:46 see M9.

**W5** z:5. Now: «چون هر دو بازه کوچک‌تر از آن بود». Problem: an interval is compared with a position; the reader compares 1000 and 1250 with 2180, but the limits are ±500 and ±625. Corrected: «چون ۲۱۸۰ هرتز بیرون هر دو بازه، یعنی $\pm500$ و $\pm625$ هرتز، است.»

**W6** a:61. Now: «ضریب $n$ام مشتق آن $i2\pi n/T_p$ برابر ضریب خود موج است. پس مشتق گرفتن، ضریب‌ها را در $n$ ضرب می‌کند.» Problems: «برابر» beside a symbol (a known fault); the second sentence drops the factor $i2\pi/T_p$. Corrected: «اگر موج پیوسته باشد، ضریب $n$ام مشتق آن از ضرب $i2\pi n/T_p$ در ضریب $n$ام خود موج به دست می‌آید. پس نسبت این دو ضریب با $n$ متناسب است.»

**W7** h:52. Now: «پس لکه چراغی که در پیکسل ششم @tbl-ch04-blur باشد، از سوی دیگر در پیکسل اول پدیدار می‌شود.» Problem: it says that the whole spot moves; only the quarter that falls beyond pixel 6 does. Corrected: «پس اگر چراغی در پیکسل ششم @tbl-ch04-blur باشد، یک‌چهارم نور آن که باید در پیکسل هفتم بیفتد، در پیکسل اول پدیدار می‌شود.»

**W8** k:22, k:59, z:30, z:109. Now: «انرژی سیگنال» for $\frac1{T_p}\int\lvert s\rvert^2dt$. Problem: this is a mean over a period, that is, the mean power. The energy of a periodic signal is infinite, so «سیگنال‌های تناوبی با انرژی متناهی» in the key-idea box describes no signal but zero. Corrected k:22: «سمت چپ رابطه نخست، **توان میانگین** موج تناوبی و سمت چپ رابطه دوم، **انرژی** سیگنال گذراست. هر دو را می‌توان از طیف نیز حساب کرد. در موج مربعی، هارمونیک اول به تنهایی $8/\pi^2=0.81$، یعنی ۸۱ درصد توان میانگین را دارد.» Corrected k:59: «هارمونیک‌ها پایه‌ای متعامد و کامل برای سیگنال‌های تناوبی با توان میانگین متناهی‌اند؛ ضریب‌های فوریه مؤلفه‌های سیگنال در این پایه‌اند و جمع مربع اندازه آن‌ها برابر است با توان میانگین سیگنال.» (k:63: «برابری پارسوال» for «برابری انرژی».)

## MISLEADING

**M1** Whole chapter: **«نمونه» is both the specimen and the sample of the signal.** Specimen: c:32 «اگر نمونه جابه‌جا شود», c:70 «دو سر نمونه», e:3 «نمونه‌ای از آب و روغن», e:38 «میدان در همه نمونه یکسان نیست», f:7 «در طول نمونه … در نمونه», z:78, z:121 «سیگنال نمونه». In a chapter on sampling, e:38 stands beside «تعداد نمونه‌ها» and can be read as "the field is not the same in all samples". Corrected: in this chapter «نمونه» only for the sample; for the specimen «جسم» (c, f), «لوله» (e, z). Ready: c:32 «اگر جسم جابه‌جا شود»؛ c:70 «دو سر جسم»؛ e:3 «مریم لوله‌ای با آب و روغن دارد»؛ e:38 «میدان در همه جای لوله یکسان نیست»؛ f:7 «در طول جسم … توزیع سیگنال در جسم»؛ z:78 «سیگنال ماده درون دستگاه»؛ z:121 «سیگنال ماده و مزاحم بیرونی … ماده را بردارید».

**M2** f:35. Now: «ساختار واقعی با تغییر $k_{\max}$ جابه‌جا نمی‌شود، نوار گیبس می‌شود.» Reads: "it becomes a Gibbs band". Corrected: «اگر $k_{\max}$ تغییر کند، ساختار واقعی سر جای خود می‌ماند، ولی نوار گیبس جابه‌جا می‌شود.»

**M3** f:66 (key idea). Now: «نوسانی می‌سازد که بیشینه آن ۹ درصد جهش است». The maximum is 109 percent of the step; 9 percent is the excess. Corrected: «بریدن داده در $\pm k_{\max}$ کنار هر لبه تیز نوسانی می‌سازد که بیشینه آن به اندازه ۹ درصد جهش از مقدار درست بالاتر است. این ۹ درصد به $k_{\max}$ بستگی ندارد. پنجره‌گذاری نوسان را کم و لبه را پهن‌تر می‌کند.»

**M4** e:54, m:10, z:18, z:93. «پهنای طبیعی» for the width from $T_2^{*}$. In magnetic resonance the natural linewidth is $1/(\pi T_2)$, without the field inhomogeneity. Corrected everywhere: «پهنای ناشی از واپاشی». e:54: «… و هم پهنای ناشی از واپاشی هر خط باید کمتر از این فاصله باشد.»

**M5** i:33–34 (@tbl-ch04-dictionary). Now: «$T$: پهنای خط حدود $1.2/T$»، «$\Delta t$: طیف با فاصله … تکرار می‌شود». A symbol with a colon reads as its definition: "$T$ is the line width". Corrected cells: «گام $\Delta t$؛ فاصله نسخه‌های طیف $1/\Delta t$ است» | «گام $\Delta k$؛ فاصله نسخه‌های تصویر $1/\Delta k$ است» | «طول ثبت $T$؛ پهنای خط حدود $1.2/T$ است» | «گستره $2k_{\max}$؛ پهنای تابع پخش نقطه حدود $1.2/(2k_{\max})$ است».

**M6** z:183. Now: «کانولوشن با هر دلتا، طیف را به جای همان دلتا منتقل می‌کند.» Reads: "instead of the delta". Corrected: «کانولوشن $S$ با $\delta(f-mf_s)$ نسخه‌ای از $S$ است که به اندازه $mf_s$ جابه‌جا شده است.»

**M7** c:44. Now: «ضرب در $e^{+i\omega t}$ خط را از $-f_0$ به نزدیکی صفر می‌آورد.» Two lines above, $f_0$ is the frequency of the multiplying oscillation and moves the spectrum by $+f_0$; here $-f_0$ is the place of the line; $\omega$ is not defined. Corrected: «رفتن به چارچوب چرخان در @sec-ch02 همین قاعده بود: ضرب در $e^{+i2\pi f_{\text{ref}}t}$، با بسامد مرجع $f_{\text{ref}}$، خط سیگنال را از قرینه بسامد لارمور به نزدیکی صفر می‌برد.»

**M8** h:66. Now: «یعنی ۸۲۰۰ بار کمتر ضرب.» «بار کمتر» is not a defined operation, and the sentence has no verb. Corrected: «تعداد ضرب‌ها به حدود $1/8200$ مقدار پیشین می‌رسد.»

**M9** h:46. Now: «ارتفاع بلندترین نقطه را به جای دامنه گزارش نکنید. در بدترین حالت، … کمتر است.» Less than what? Corrected: «ارتفاع بلندترین نقطه همیشه برابر دامنه نوسان نیست. اگر خط درست میان دو نقطه باشد، این ارتفاع فقط ۶۴ درصد دامنه است، یعنی ۳۶ درصد کمتر از آن.»

**M10** c:7, c:16, e:30, e:32, f:33. «چهار بار کوتاه‌تر / باریک‌تر / پهن‌تر»، «$a$ بار فشرده»، «سه بار باریک‌تر». «بار» counts events (standard, section 4). Corrected: c:7 «مدت پالس یک‌چهارم شده است. پهنای طیف آن یک‌چهارم می‌شود، چهار برابر می‌شود، یا تغییر نمی‌کند و فقط ارتفاع طیف کم می‌شود؟»؛ c:16 «همان سیگنال است که مدت آن $1/a$ شده است»؛ e:30 «پهنای هر خط یک‌سوم شده است»؛ f:33 «پهنای نوارهای کنار لبه یک‌سوم می‌شود».

**M11** g:52. Now: «برای آب و موادی که همه در فاصله ۳۰۰ هرتزی بسامد مرجع‌اند». Reads: exactly 300 Hz away, and the materials, not their lines, have the distance. Corrected: «اگر فاصله همه خط‌ها از بسامد مرجع کمتر از ۳۰۰ هرتز باشد، نرخ ۶۰۰ نمونه در ثانیه کافی است.» (With a strict "less than", 600 itself is enough.)

**M12** k:55. Now: «نوفه یکنواخت در داده، به نوفه یکنواخت در تصویر تبدیل می‌شود … نوفه پیکسل‌های همسایه به هم وابسته می‌شود». «نوفه یکنواخت» is also noise with a uniform distribution, and the paragraph shows correlation, not dependence. The heading «نوفه سفید» is never explained. Corrected: «چنین نوفه‌ای را **نوفه سفید** می‌نامند. پس اگر واریانس نوفه در همه داده‌ها یکسان باشد، در همه پیکسل‌ها نیز یکسان است. اگر داده را پیش از تبدیل در پنجره ضرب کنید، واریانس نوفه داده‌ها دیگر یکسان نیست و نوفه پیکسل‌های همسایه همبسته می‌شود (@sec-ch06).»

**M13** k:24. Now: «فضایی از این نوع، که ضرب داخلی دارد …». No space was mentioned. Corrected: «مجموعه همه تابع‌های تناوبی با توان میانگین متناهی یک فضای برداری با ضرب داخلی است. حد هر دنباله کوشی از این تابع‌ها نیز در همین فضاست. چنین فضایی **فضای هیلبرت** نامیده می‌شود.» («دنباله همگرا» would make the condition empty: a convergent sequence has its limit in the space by definition.)

**M14** j:47. Now: «بسامدسنج تا نیم هرتز گرد کرده و این خطا در هماهنگ ۲۱ام تا ۱۰ هرتز می‌رسد.» Corrected: «خطای گرد کردن بسامدسنج حداکثر نیم هرتز است. این خطا در هارمونیک ۲۱ام ۲۱ برابر می‌شود و حداکثر به حدود ۱۰ هرتز می‌رسد.»

**M15** j:69. Now: «لبه این فیلتر از ۴۰۰ تا ۶۰۰ هرتز پهن است … کمتر از یک صدهزارم. دامنه نوفه هر عدد هم به ۰٫۴۴ …». An edge is not "wide from … to"; «یک صدهزارم» has no base; noise has no amplitude but a standard deviation. Corrected: «ناحیه گذار این فیلتر از ۴۰۰ تا ۶۰۰ هرتز است. تا ۴۰۰ هرتز، دامنه نوسان‌ها کمتر از یک درصد تغییر می‌کند. از ۶۰۰ هرتز به بعد، دامنه خروجی کمتر از یک درصد دامنه ورودی و در ۲۱۸۰ هرتز کمتر از یک صدهزارم آن است. انحراف معیار نوفه نیز به ۰٫۴۴ مقدار آن بدون فیلتر می‌رسد.»

**M16** g:73, j:59–61, j:74–75, z:7: **«کنار گذاشتن»** is used as the name of an operation, in a heading and a warning title, while Ch 36, 38–40, 42, 43 and 69 call it «کاهش نرخ» ([decimation]{.ltr}). Without the term «همین فیلتر پس از کنار گذاشتن عددها کمکی نمی‌کند» cannot be found again. Corrected, j:59: «##### فیلتر پایین‌گذر پیش از کاهش نرخ»؛ j:61: «نگه داشتن یکی از هر چند نمونه **کاهش نرخ** ([decimation]{.ltr}) نام دارد. پیش از کاهش نرخ باید همه نوسان‌هایی که بسامدشان بیرون $\pm500$ هرتز است حذف شوند.» The word stays free in the opening scene.

**M17** a:16 (caption). Now: «دامنه هماهنگ‌ها فقط با وارون شماره آن‌ها کم می‌شود؛ هماهنگ ۲۱ام هنوز ۶ درصد دامنه موج مربعی را دارد.» A known fault («با $1/r$ کم می‌شود»), and «دارد» makes it a share. Corrected: «دامنه هارمونیک‌های فرد با وارون شماره آن‌ها متناسب است؛ دامنه هارمونیک ۲۱ام هنوز ۶ درصد دامنه موج مربعی است.»

**M18** z:70 and z:136. $\sigma_t$ is the timing error of a sample in exercise 11 and the width of the signal in derivation 2. Corrected z:70 and z:119: write $\sigma_j$ («خطای زمانی $\sigma_j$»).

**M19** m:47. Now: «بسامد $127.732$ مگاهرتز و پهنایی کمتر از $\pm0.25$ مگاهرتز دارد». A width has no sign: 0.25 or 0.5? Corrected: «بسامد مرکزی سیگنال پروتون در ۳ تسلا $127.732$ مگاهرتز است و همه بسامدهای آن کمتر از ۰٫۲۵ مگاهرتز با این مقدار فاصله دارند.»

**M20** e:64. Now: «خط‌های بریده، در دو سوی خود دنباله دارند.» The signal is cut, not the lines. Corrected: «در ثبت محدود، هر خط طیف در دو سوی خود دنباله دارد. در طیف این دنباله‌ها کوچک‌اند. در تصویر چه شکلی پیدا می‌کنند؟»

## UNCLEAR

**U1** g:5, g:36. «آنچه نمونه‌ها از طیف می‌دانند»، «نمونه‌ها فقط همین جمع را می‌دانند». Samples do not know (standard, section 4, rules 2 and 7: heading). Corrected: «##### رابطه طیف نمونه‌ها با طیف سیگنال»؛ «از نمونه‌ها فقط همین جمع به دست می‌آید، نه تک‌تک جمله‌های آن.»

**U2** i:29, i:37. Heading «فرهنگ دو زوج» is a riddle (culture? dictionary? couples?); caption «تکرار را دور می‌کند … جزئیات را ریزتر می‌کند». Corrected: «##### مقایسه نمونه‌برداری در زمان و در $k$»؛ caption «هر چه گام نمونه‌برداری کوچک‌تر باشد، نسخه‌ها از هم دورترند؛ هر چه گستره داده بزرگ‌تر باشد، خط طیف یا تابع پخش نقطه باریک‌تر است».

**U3** f:31, f:50, f:72, z:241. «بیرون‌زدگی» for overshoot; the glossary has «فراجهش» (Ch 5), and Ch 31, 44 and 45 use it, Ch 44 and 45 for Gibbs. Corrected: «**فراجهش** ([overshoot]{.ltr}) همیشه ۹ درصد اندازه جهش است»; the same word in a:70, in the table header and in z:241. The glossary row must then be widened (below).

**U4** f:58. Now: «دسی‌بل نسبت دنباله به بیشینه مرکزی است … بلندترین دنباله همه ماجرا نیست». Decibel is a unit, not this ratio. Corrected: «ستون سوم، نسبت ارتفاع بلندترین دنباله به بیشینه مرکزی را بر حسب دسی‌بل نشان می‌دهد: $-13$ دسی‌بل یعنی ۲۲ درصد و $-31$ دسی‌بل یعنی کمتر از ۳ درصد. تنها معیار مقایسه، بلندترین دنباله نیست: …» and last sentence: «پنجره‌هایی نیز هست که شکل آن‌ها با یک پارامتر پیوسته تنظیم می‌شود (@sec-ch44).»

**U5** f:62. Now: «اندازه پیکسل را با فاصله کوچک‌ترین دو جزء قابل تشخیص یکی نگیرید.» The noun chain is broken. Corrected: «پس اندازه پیکسل با کوچک‌ترین فاصله‌ای که دو نقطه در آن جدا دیده می‌شوند، یکی نیست.»

**U6** h:15. Now: «$x_n$ را از $X_m$ پس می‌گیریم». «پس» is first read as "so", «پس گرفتن» as "take back". Corrected: «جمع زیر، $x_n$ را از $X_m$ بازمی‌سازد:»

**U7** h:38. Heading «خطی که میان دو نقطه می‌افتد» does not name its subject. Corrected: «##### نشت طیفی: خطی که میان دو نقطه محور است»

**U8** h:56. Now: «@eq-ch04-dft برای هر $m$ حدود $N$ ضرب دارد و در مجموع $N^2$.» No verb. Corrected: «محاسبه مستقیم @eq-ch04-dft برای هر $m$ حدود $N$ ضرب و برای همه $m$ها حدود $N^2$ ضرب لازم دارد.»

**U9** g:69. Now: «هر نمونه یک سینک می‌گیرد.» Corrected: «هر نمونه در یک سینک ضرب می‌شود که مرکز آن در لحظه همان نمونه است.»

**U10** a:70 and k:33, k:39. «سری مقدار وسط را می‌دهد». Middle of what? Corrected: «در محل جهش، مقدار سری میانگین دو مقدار دو سوی جهش است: در اینجا صفر.»; cell: «سری در هر نقطه همگراست؛ در محل جهش به میانگین دو مقدار دو سو».

**U11** d:40. Now: «انتگرال مکان را پیش از انتگرال $x'$ حساب می‌کنیم». $x'$ is a position too. Corrected: «انتگرال روی $x$ را پیش از انتگرال روی $x'$ حساب می‌کنیم.»

**U12** d:21. Now: «روشنایی این نقطه $\rho(x')\,dx'$ است.» A point has no $dx'$. Corrected: «روشنایی بازه کوچکی به پهنای $dx'$ در $x'$ برابر است با $\rho(x')\,dx'$.»

**U13** e:48. Now: «خط دوم درست همان ۶ هرتز است.» Corrected: «پهنای خط دوم درست همین ۶ هرتز است.»

**U14** e:59. «نوسان ثابت» (constant in frequency, amplitude or value?). Corrected: «پهنای خط نوسانی که دامنه آن با زمان تغییر نمی‌کند، در ثبتی به طول نیم ثانیه چقدر است؟»; z:225 likewise: «با دامنه‌ای که با زمان تغییر نمی‌کند».

**U15** m:14. «توان بعدی ۲ را می‌گیریم». Reads "the next power, 2". Corrected: «کوچک‌ترین توان ۲ را که از ۲۵۰ بزرگ‌تر است برمی‌داریم:»; m:12: «تا میان ۳۰۰ و ۵۰۰ هرتز جایی برای افت فیلتر بماند.»

**U16** c:68, c:70, f:39. Headings «تصمیم مریم» and «پنجره و بهای آن» do not name their subject. Corrected: «##### انتخاب مدت پالس»؛ «##### پنجره‌گذاری: نوسان کمتر، لبه پهن‌تر». In c:70 «بهای آن را در شکل می‌بینید: با همان دامنه، ارتفاع طیف یک‌چهارم است» → «ولی با همان دامنه، ارتفاع طیف یک‌چهارم می‌شود (@fig-ch04-pair).»

**U17** z:9. Now: «سه سرنخ به پاسخ رسید.» Clues do not arrive. Corrected: «سه سرنخ ما را به پاسخ رساند. چون جریان منبع جهش دارد، هارمونیک‌های آن تا بیش از دو مگاهرتز ادامه دارند. پهنای ۶ هرتزی خط نشان داد که سرچشمه آن مغناطش درون لوله نیست. دو ردیف نامزد هم فقط یک عضو مشترک داشتند.»

**U18** z:243. «با دما و بار تغییر کند». «بار» is charge, times or load. Corrected: «با دما و با جریان خروجی منبع تغییر کند».

**U19** i:3. «بازه پوشیده از $k$ را تغییر نمی‌دهد». Reads "an interval covered with $k$". Corrected: «برای کوتاه شدن آزمایش، از هر دو داده یکی را می‌گیرد؛ گام $k$ دو برابر می‌شود، ولی $k_{\max}$ همان است.»

**U20** z:89. «بردارهای دیگر فقط در دوره کامل دور درست می‌زنند». Reads "turn correctly". Corrected: «بردارهای دیگر فقط در یک دوره کامل، تعداد درستی دور کامل می‌زنند و میانگینشان صفر می‌شود.»

## WISH

**S1** a:14. «سینوس‌هایی با بسامد ۳ و ۵ برابر» → «سینوس‌هایی که بسامد آن‌ها ۳ و ۵ برابر بسامد سینوس نخست است».
**S2** c:3. «پالس رادیویی» → «پالس RF» (settled word: رادیوفرکانس، RF); write `پالس [RF]{.ltr}`.
**S3** d:29. «جابه‌جایی‌ناوردا» has no English name, and for a circuit the usual Persian term is «تغییرناپذیر با زمان» (Ch 55; Ch 31 and 45 have «زمان‑ناوردا»). Add: «**جابه‌جایی‌ناوردا** ([shift-invariant]{.ltr}) … در مدار، این شرط یعنی پاسخ با زمان تغییر نمی‌کند و سامانه را **تغییرناپذیر با زمان** ([time-invariant]{.ltr}) می‌نامند.»
**S4** e:22, f:41–58. «دنباله» for the side lobe. Ch 13 and 40 say «گلبرگ», Ch 35 «لوب». Name it once, at e:22: «و دنباله‌ای از بیشینه‌های کوچک‌تر در دو سو، که **گلبرگ‌های کناری** ([side lobes]{.ltr}) نام دارند», and in the table header «بلندترین گلبرگ کناری».
**S5** b:5 (caption). «میانگین فقط وقتی بیشینه است» → «طول میانگین فقط وقتی بیشینه است». The average is a vector.
**S6** j:49. «چه چیزی پس از نمونه‌برداری درست‌شدنی است» → «##### آیا آلیاسینگ را می‌توان پس از نمونه‌برداری جبران کرد؟»
**S7** Figure labels «۱۰۰۰ عدد در ثانیه» are right in @fig-ch04-opening, before the term exists. In `ch04-rows.tex` line 6 write «۱۰۰۰ نمونه در ثانیه» and «۱۲۵۰ نمونه در ثانیه»; `ch04-clean.tex` line 5: «کاهش نرخ بدون فیلتر» and «فیلتر پایین‌گذر، سپس کاهش نرخ».

## Glossary rows with first_chapter 4

The words are those of Persian textbooks as I know them, except aliasing. Definitions to change:

| Row | Problem | Corrected definition or word |
|---|---|---|
| aliasing | spelling | «آلیاسینگ»؛ definition stays |
| convolution | «در هم می‌آمیزد» is a picture word in a definition | «عملی که از دو تابع، تابع سومی می‌سازد: جمع نسخه‌های جابه‌جاشده یکی، با ضریب‌هایی برابر مقدارهای دیگری؛ تبدیل فوریه آن حاصل‌ضرب دو تبدیل است.» |
| apodization | «لبه‌های داده» (edges of what?); only $k$, but j:66 uses a window in time | «ضرب داده در تابعی که به سوی دو سر بازه آرام کم می‌شود، برای کاهش نوسان گیبس و دنباله‌های تابع پخش نقطه.» |
| spectral leakage | «نقطه‌های مجاور»; the chapter (h:44) rightly says near and far | «پخش شدن یک خط در نقطه‌های دیگر طیف گسسته، نزدیک و دور، به سبب طول محدود ثبت.» |
| sampling | only time; Ch 4 also samples $k$ | «خواندن مقدار یک تابع فقط در نقطه‌های معین زمان یا فضای $k$.» |
| overshoot (Ch 5) | only a time response; needed for U3 | «عبور پاسخ یا تصویر از مقدار نهایی درست، کنار یک جهش.» |
| carrier frequency (no chapter) | «حامل بسامد» is reversed: "carrier of a frequency" | «بسامد حامل» (Ch 31 has it) |
| missing | in bold or used as terms, no row found | sampling rate «نرخ نمونه‌برداری»؛ decimation «کاهش نرخ»؛ sinc «سینک»؛ shift-invariant «جابه‌جایی‌ناوردا»؛ anti-aliasing filter «فیلتر ضدآلیاسینگ» |

«تابع تبدیل» (transfer function) and «تبدیل فوریه» stand together safely. Ch 30 has «تابع انتقال» once: change it there.

## Print

- **P1** p. 50, @tbl-ch04-data, last row: the citation breaks over two lines and its brackets are reversed («(Smith» / «(2011»). Put the citation at the end: «محاسبه؛ سطر هَن سازگار با منبع [@smith2011sasp]», or move it below the table.
- **P2** p. 41, @tbl-ch04-conditions: the integral signs of neighbouring rows almost touch. Add row space, or write the conditions in words.
- **P3** p. 35, @tbl-ch04-dictionary: wrapped cells run on without a gap between rows, so «می‌شود» looks like part of the next row. M5 shortens them; add row space.
- **P4** j:41 and m:47 have Latin decimals in a Persian sentence («$101.265$ کیلوهرتز»), while z:5 has «۱۰۱٫۲۶۵ کیلوهرتز». Use the Persian form in prose.
- Signs and mixed lines on the pages I looked at at full size are otherwise correct.

## New recurring faults for all writers

1. **«نمونه» in a chapter with sampling** is the sample of the signal only; the specimen is «جسم», «ماده» or «لوله».
2. **«عکس»**: photograph, "opposite" and converse. For duality write «با جابه‌جا شدن نقش دو حوزه».
3. **«به جای»** before a place reads "instead of" → «به محل …».
4. **«… نمی‌شود، X می‌شود»** with the verb left out: "X becomes" → repeat the full verb.
5. **An equality with «درصد» outside the formula is false:** `$8/\pi^2=81$ درصد` → «$0.81$، یعنی ۸۱ درصد».
6. **Symbol and colon in a table cell** read as a definition («$T$: پهنای خط»).
7. **«انرژی» of a periodic signal** is infinite; the mean of $\lvert s\rvert^2$ over a period is «توان میانگین».
8. **«کوتاه» is not «با مدت محدود».**

## Nicknames for `outline/picture-words.yml`

«کنار گذاشتن عددها» = کاهش نرخ؛ «فرهنگ دو زوج» = مقایسه زمان و بسامد با $k$ و مکان؛ «آنچه نمونه‌ها می‌دانند» = طیف نمونه‌ها؛ «بیرون‌زدگی» = فراجهش؛ «لبه فیلتر» = ناحیه گذار فیلتر؛ «خط بریده» = خط طیف در ثبت محدود؛ «بهای پنجره» = پهن شدن تابع پخش نقطه.
«لکه چراغ» (d:3–21) is a marked comparison that ends with its term: it stays.

## Not checked

- No printed Persian textbook on signals was available; the web search returned almost only English pages, and the Persian teaching site I tried did not answer. Outside evidence is the Persian Wikipedia only.
- Numbers were not recalculated, except where a sentence depended on one.
- Pages seen at full size: 7–11, 13, 17–19, 26, 35, 36, 38, 41, 44, 46, 50, 51 (printed numbers). The others from page 19 on were seen only on the reduced sheets; pages 12, 14–16 were not seen. Their text was read in the source.
