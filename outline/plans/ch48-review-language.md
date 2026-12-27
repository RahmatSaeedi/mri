# Chapter 48: language review

Read: the main file, all 14 lesson files, the words in `diagrams/ch48-*.tex`, pages p08 to p42 of `_render/accept-ch48`, the listings, `companion/ch48/expected/`. Compared with 13, 15, 18, 27, 39, 41, 43, 44 (searches and the passages named here, not a full reading) and the term tables of 38 to 46. Files are named by their letter (`j:24` = `_48-j-answer.qmd` line 24; `main` = the chapter file; `z` = closing). Page numbers are those of the image files.

**Counts:** WRONG 11, MISLEADING 15, UNCLEAR 19, WISH 5 (50 rows). Then: the six special questions, title and headings, terms, glossary, print, recurring faults, nicknames.

## WRONG

**W1** c:3 to c:30 (table, text), heading c:1, z:53. Two sentences give a cause that a small test does not support.
- «برای جدول کوچک ترتیب تقریباً بی‌اثر است.» The small table is no comparison: one call of `.sum()` costs about 1.6 to 2.4 microseconds, the 64 additions almost nothing. Both columns (35 and 41 ms) are 12,800 calls, not memory.
- «بسته‌های پیشین از حافظه نهان بیرون رفته‌اند، چون ۶۴ مگابایت در ۳۲ مگابایت … جا نمی‌شود.» One column touches 4096 packets of 64 bytes, 256 kB. That fits, so the size of the whole table cannot be the reason why they are gone at the next column.

How I know: `_render/review-ch48-language/stride.py`, run twice on this (busy) computer: 4096 x 4096 gives a ratio of 11.6 and 11.8; **4000 x 4000, practically the same size, only 3.2 and 4.2**; 4096 x 4112 gives 3.2 and 3.3. So the large factor belongs to the side 4096, a power of two: the numbers of one column then compete for the same few places of the cache. Usual explanation, from memory; the expert should confirm it.
Corrected, if the example stays: measure 4000 x 4000 beside 4096 x 4096, replace the small table by one whose rows are long enough that the call does not decide, and write: «حافظه نهان هر بسته را فقط در چند خانه معین می‌تواند بگذارد. وقتی طول ردیف توانی از ۲ است، بسته‌های یک ستون برای همان چند خانه رقابت می‌کنند و پیش از ستون بعد بیرون می‌روند. با ۴۰۰۰ ستون به جای ۴۰۹۶، نسبت زمان‌ها در این رایانه از حدود … به حدود … رسید.» Key idea, answers c(1) and c(2), summary and heading follow.

**W2** f:33. «عدد دوم برآورد است، نه اندازه‌گیری.» Both numbers (16 and 470) come from the assumption "one round = two simple reconstructions". → «هر دو عدد برآوردند، نه اندازه‌گیری: زمان یک بازسازی ساده سنجیده شده و تعداد دورها و هزینه هر دور فرض شده است.»

**W3** z:59 (answer f(3)) and f:54. «راه‌اندازی کارت به تنهایی حدود 3.8 میلی‌ثانیه است.» In @fig-ch48-card «راه‌اندازی» is $1.22$. The $3.8$ is the constant of the line, which contains more than the start. → answer: «پردازنده معمولی: زمان ثابت هر بار استفاده از کارت گرافیکی به تنهایی حدود $3.8$ میلی‌ثانیه است.» Question f:54: «… و زمان ثابت آن همان $3.8$ میلی‌ثانیه @eq-ch48-card است.»

**W4** f:45 (key idea), f:28, z:12. «زمان آن برابر است با زمان راه‌اندازی، کپی داده و محاسبه.» The figure above has five bars and the longest, «گردآوری» ($3.01$ of $8.9$), is missing from the sum. → «زمان آن برابر است با زمان گردآوری داده، کپی، راه‌اندازی و محاسبه. وقتی محاسبه کوتاه است، سه بخش دیگر زمان را تعیین می‌کنند.» f:28: «چهار هزینه».

**W5** f:3, z:146. «کارت مصرفی» is a consumable card (like «لوازم مصرفی»); meant is a consumer card. → «کارت گرافیکی این رایانه از نوع خانگی و نسل سال ۲۰۱۸ است و ۲۰۴۸ واحد محاسبه دارد.»

**W6** g:41. «دو بیت حاشیه، گام را یک‌چهارم می‌کند.» The choice is 16 bits instead of 10: six bits. → «شش بیت بیشتر، گام را یک‌شصت‌وچهارم می‌کند ($2^{-6}$).»

**W7** d:5 (and d:38). «تا وقتی گیرنده‌ها و جسم جابه‌جا نشده‌اند، وزن‌ها همان است.» The object of this chapter moves all the time; read literally, the prepared weights are never valid. In the program the weights depend on the sensitivity map only. → «وزن‌ها به جای گیرنده‌ها بستگی دارند، نه به جای لوله. تا وقتی گیرنده‌ها جابه‌جا نشده‌اند و نقشه حساسیت همان است، وزن‌ها هم همان است.» d:38 «اگر بیمار یا گیرنده جابه‌جا شود» → «اگر گیرنده‌ها جابه‌جا شوند یا جسم چنان عوض شود که حساسیت آن‌ها تغییر کند»: there is no patient in this chapter.

**W8** h:53 (caption). «دو ردیف آخر داوری ماست، ردیف‌های دیگر در این فصل سنجیده یا شمرده شد.» The last two rows are «پراکندگی زمان» (measured or counted) and «نوشتن و آزمون»; the first, «خوب برای», is a judgement. → «سه راه برای یک محاسبه. ردیف‌های «خوب برای» و «نوشتن و آزمون» داوری ماست.» Also print the scatter: finish on the processor $4.9$ to $21$, card $2.9$ to $14.7$ ms (`measured.json`), instead of «بزرگ»; third cell «صفر، اگر حافظه در هر گام داده بدهد».

**W9** h:44. «همان کار روی پردازنده معمولی گاهی تا ۲٫۷ برابر میانه طول کشید.» Not the same work: the circuit does the weighted sum, `finish` also the second transform ($21/7.8=2.7$). → «تابع `finish`، یعنی تبدیل دوم و جمع، روی پردازنده معمولی گاهی تا ۲٫۷ برابر میانه طول کشید.»

**W10** j:40. «پس زنجیره کامل چهار کار دیگر هم **می‌کند**.» `measure.py` does none of the four: no age on the image, no dropping, no mark, no log. A safety passage that describes instead of demanding. → «زنجیره شبیه‌سازی‌شده ما این چهار کار را نمی‌کند. زنجیره‌ای که کسی به تصویر آن تکیه می‌کند، دست‌کم باید این‌ها را هم انجام دهد:» and every item with «باید».

**W11** j:1, heading «پاسخ: زنجیره‌ای که دست را دنبال می‌کند». No hand was followed; the box on the same page says that the chain is not for people. → «پاسخ: فاصله لوله کمتر از ۱۰ میلی‌متر».

## MISLEADING

**M1** «سن تصویر» has three meanings, «بیشترین سن» two. (1) a:7 and the glossary: middle line to appearance on the screen. (2) a:33, a:50: grows until the next image. (3) i:36, j: read from the place of the tube, 20 ms more than the clock. @tbl-ch48-lines «بیشترین سن (ms)» INCLUDES the wait for the next image (207); @tbl-ch48-answer «بیشترین سن (ms)» does NOT (55); three lines below it «بیشترین سن: 55+128=183». Corrected, a:7: «**سن تصویر** در هر لحظه، زمانی است که از بودن لوله در جای دیده‌شده گذشته است. با ترتیب خطی، این زمان از ثبت سطر میانی شمرده می‌شود. دو مقدار آن را نام می‌گذاریم: **سن هنگام نمایش**، و **سن پایانی**، درست پیش از رسیدن تصویر بعد.» Then
- @tbl-ch48-lines: «سن پایانی (ms)»;
- @tbl-ch48-answer: «میانگین سن هنگام نمایش»، «بیشترین سن هنگام نمایش»، «بیشترین سن پایانی»، «بیشترین فاصله»;
- j:16: «بیشترین سن پایانی:».

**M2** a:50 (key idea), z:3. «سن تصویر از ثبت سطر میانی شمرده می‌شود» stands alone as a rule; lesson i shows 20 ms more when the middle line is last. → «با ترتیب خطی، سن تصویر از ثبت سطر میانی شمرده می‌شود، نه از پایان اسکن.» In z:3 add: «اگر سطر میانی آخر باشد، لوله کمی پیرتر دیده می‌شود.»

**M3** j:16 to j:34. The question says «همیشه»; the answer is 70 images without the first five. → after the calculation: «در هر ۷۰ تصویر سنجیده‌شده فاصله کمتر از ۱۰ میلی‌متر بود؛ پنج تصویر نخست، هنگام شروع برنامه‌ها، در شمار نیامده‌اند. این آزمایش «همیشه» را ثابت نمی‌کند: حتی اگر تصویرها مستقل از هم باشند، با اطمینان ۹۵ درصد فقط می‌توان گفت که سهم تصویرهای دیرتر کمتر از حدود ۴ درصد است.» (3/70)

**M4** h:38. The comparison «پس یک نسخه از مدار سریع‌تر از کارت نیست» sets $4.2$ ms (calculated) against $0.5$ ms (measured WITHOUT copying), one lesson after the reader learned that copying decides (whole way $8.9$). → «محاسبه خود کارت، همراه با همه تبدیل‌ها، ۰٫۵ میلی‌ثانیه بود و با گردآوری و کپی ۸٫۹ میلی‌ثانیه. عدد ۴٫۲ حساب شده است و زمان رساندن داده به تراشه در آن نیست. پس فقط خود محاسبه‌ها را می‌توان مقایسه کرد، و در آن یک نسخه از مدار کندتر است.»

**M5** «کارت» for the graphics processor in headings, key ideas, table and summary (f:26, f:35, f:39, f:45, h, z:12) is never introduced. «کاری که به کارت نمی‌خورد» also reads "a job that does not suit your work", and «برنده» is a picture. → f:3, after the definition: «این پردازنده همراه حافظه خودش روی یک **کارت گرافیکی** نصب است؛ زمان کپی از همین جدا بودن حافظه است.» Then «کارت گرافیکی» in headings and key sentences. Headings: «چه وقت کارت گرافیکی زودتر تمام می‌کند؟»، «چند کارت گرافیکی»، «محاسبه‌هایی که برای پردازنده گرافیکی مناسب نیستند».

**M6** f:30, f:31, h:38. «پردازنده معمولی» is ONE thread of a processor with 16 cores (caption of @tbl-ch48-programs); the whole card stands against it. Say so: «پردازنده معمولی با یک رشته». The same in @tbl-ch48-three.

**M7** One name, three numbers. The first program with all lines: 335 (chain), 347 (repeated); with a quarter: 223 (@tbl-ch48-programs) and «حدود ۲۴۰» (e:7). The card: 20 (main) and $8.9$ (f:16). The reason for the card is first given in z:150. → d:28 (caption): «این زمان‌ها جدا از زنجیره و در اجرای پیاپی سنجیده شده‌اند؛ درون زنجیره همان برنامه‌ها زمان دیگری دارند.» f:16: «در زنجیره، مرحله محاسبه ۲۰ میلی‌ثانیه بود، چون گرفتن سطرها از کابل هم در آن است و کارت میان دو تصویر بیکار می‌ماند. سهم این دو را جدا نکرده‌ایم.»

**M8** b:25, main (map), «دو برابر پردازنده». The experiment changes the number of THREADS on one processor. «پردازنده» = the chip, «هسته» = a part of it, «رشته» = a sequence of instructions. → heading «دو برابر رشته، نصف زمان؟»; map «دو برابر کردن تعداد رشته‌ها زمان را نصف می‌کند».

**M9** b:29 to b:32. The guess box uses «هسته» and «رشته اجرا»; the second is defined below the box, the first nowhere, and in this book «هسته» is the nucleus, the kernel of 44 and of the operating system in 41. → before the box: «پردازنده چند **هسته پردازنده** ([processor core]{.ltr}) دارد: واحدهایی که هر کدام جداگانه دستور اجرا می‌کنند. **رشته اجرا** …». Afterwards «هسته‌های پردازنده» at the first use of each lesson and in z:51, z:146.

**M10** e:9. «برنامه‌ای که ۲۴۰ میلی‌ثانیه طول می‌کشد برای یک تصویر در ثانیه بی‌درنگ است.» Chapter 41 defines the term by the LARGEST response time; 240 is a mean. → «… بی‌درنگ است، اگر بیشترین زمان آن هم همیشه کمتر از یک ثانیه باشد؛ برای هشت تصویر در ثانیه نیست.» And without bold: the term is from 38 and 41.

**M11** l:3 to l:9, i:38. «تأخیر» of the papers is set beside the «سن» of this chapter, and nobody says from which instant it is counted. → one sentence, after checking the source: «در این مقاله تأخیر از … تا … شمرده شده است.» If only the abstract was read, say «تعریف دقیق آن در چکیده نیامده است». l:9 «تأخیر را فقط ۱٫۱ برابر بهتر می‌کرد» → «تأخیر را از ۲۲۱ فقط به ۲۰۰ میلی‌ثانیه می‌رساند». «ثبت حدود نیمی از کل»: of which one, 2D or 3D?

**M12** j:30 against @tbl-ch48-answer. «۴۰ میلی‌ثانیه دیگر. بدون آن بیشترین سن ۲۳۳»: the table gives $233-183=50$. Both are right (means 83 and 41, largest 105 and 55) but not said. → «سطر میانی در پایان: میانگین سن حدود ۴۰ و بیشترین سن پایانی ۵۰ میلی‌ثانیه کمتر شد (از ۲۳۳ به ۱۸۳).»

**M13** d:32. «از ۳۴۷ به ۲۴ میلی‌ثانیه رسیدیم»: 347 is the whole work, 24 only the part after the last line. → «کار پس از سطر آخر از ۳۴۷ به ۲۴ میلی‌ثانیه رسید». «عددها نصف حجم گرفت» comes before the lesson on precision → «هر عدد با ۳۲ بیت به جای ۶۴ بیت ذخیره شد (@sec-ch48-g-bits)».

**M14** e:13. «این دو با هم کم و زیاد نمی‌شوند.» Too strong: a faster calculation improves both. → «ممکن است یکی بهتر و دیگری بدتر شود.»

**M15** z:51 (answer b(2)). States as fact the cause that b:43 says was not separated. → «احتمالاً چون رشته‌ها هسته‌های پردازنده و حافظه را با یکدیگر و با برنامه‌های دیگر شریک‌اند؛ سهم هر یک را نسنجیده‌ایم.»

## UNCLEAR

**U1** j:26. «چه چیزی باید عوض **شد**؟» is no Persian → «چه چیزی باید عوض شود؟», the words of the opening question.

**U2** One program, three names: «برنامه تازه» (d), «برنامه آماده» (f:30, j:11, j:12), «برنامه آماده‌شده» (figure). «برنامه آماده» reads "ready-made". → «برنامه تازه» everywhere.

**U3** main:3. The tube gives no signal; no line says so, although the figure shows a dark spot. → «لوله‌ای بدون سیگنال، به قطر ۱۰ میلی‌متر، در ظرف آب …».

**U4** i:13 (caption). «ترتیب یک‌لبه تا لبه دیگر» is broken. «ترتیب خطی» is then used in the self-test of i and in n:6 without a word of recall; it is defined in 15. → i:5: «این ترتیب، از یک لبه تا لبه دیگر، همان **ترتیب خطی** @sec-ch15 است.» (no bold) and caption «برای ترتیب خطی؛ همه عددها حساب شده‌اند.»

**U5** i:34. «آیا تصویر همه این ۶۰ میلی‌ثانیه را می‌برد؟» (wins? carries?) → «آیا سن تصویر واقعاً ۶۰ میلی‌ثانیه کم می‌شود؟»

**U6** i:36. «پس از این پس» → «بنابراین از اینجا به بعد».

**U7** «صفحه» is page, plane and screen. main:5 «صفحه در هر ثانیه ۶۰ بار تازه می‌شود» → «صفحه نمایش»; also a:29 and the legends of the figures `age` and `answer`.

**U8** a:5. «لبه‌ها جزءهای ریز را می‌سازند»: edges of the image? → «سطرهای نزدیک لبه‌های فضای $k$ جزئیات ریز را می‌سازند.»

**U9** g:23, z:136. «نوفه هر جزء پیکسل»: «جزء» is a detail of the image in a:5 and in 46. → «نوفه هر یک از دو بخش حقیقی و موهومی پیکسل».

**U10** g:31 (header). «خطای گرد کردن، سهم از نوفه»: a ratio, not a share → «نسبت خطای گرد کردن به نوفه».

**U11** k:3. «وعده دادند»، «از پس زمان برنمی‌آید» → «در @sec-ch45 و @sec-ch46 گفتیم که نقشه خطای میدان را می‌توان درون ماتریس $\mathbf A$ گذاشت. این محاسبه بدون روشی ویژه بسیار طول می‌کشد.»

**U12** k:21. «تصویر را در فاز لحظه $t_l$ ضرب کنید» (a phase is no factor) and «جمع $L$ نتیجه، داده است» (reads "has given"). → «تصویر را در $e^{-i2\pi f(\mathbf r)t_l}$ ضرب کنید، … جمع این $L$ نتیجه تقریباً برابر $d(t)$ است.»

**U13** k:25. «دو پیکسل … دور از هم جدا می‌شوند» reads as motion → «اختلاف فاز دو پیکسلی که خطای بسامدشان بیشترین اختلاف را دارد، در پایان خوانش $6.4$ دور است.» k:33 «خطا ناگهان فرو می‌ریزد» → «خطا به سرعت کم می‌شود».

**U14** k:39. «خطای نمونه آن‌ها»: «نمونه» is the sample → «خطا در مثال آن‌ها».

**U15** k:43. «میدان‌سنج‌ها» is no term of 27 → «اگر دوربین میدان مسیر واقعی $\mathbf k(t)$ را بدهد».

**U16** d:34. «شرط این کار» is vague and, in d:36, «۳۹ میلی‌ثانیه از هر ۴۰ میلی‌ثانیه خالی است» does not say what is idle → «پردازنده در ۳۹ میلی‌ثانیه از هر ۴۰ میلی‌ثانیه بیکار است.»

**U17** f:37. «گروهی در آلمان»: «گروه» is the team of the book → «پژوهشگرانی در آلمان».

**U18** z:3. «۲۸ درصد بیشترین سن میانگین» (largest or mean?) → «۲۸ درصد میانگین سن پایانی».

**U19** l:25. «کار مداخله‌ای» is not explained → «تصویربرداری هنگام یک کار درمانی، مانند هدایت سوزن».

## WISH

**H1** z:19. The method in six steps is one paragraph of 75 words with «۱) … ۶)»: the most useful lines of the chapter. Print a list. «بیشترین سن مجاز» → «بیشترین سنی که هدف می‌پذیرد» (مجاز is a verdict).
**H2** z:12. «راه‌اندازی + کپی + محاسبه» is no relation and does not answer «چه وقت» → «وقتی گردآوری + کپی + راه‌اندازی + محاسبه از زمان پردازنده معمولی کمتر باشد».
**H3** $T$ is the age (a), the time in the chain (Little, where the wait for the middle line is not included) and the whole time (derivation 1). → in Little and derivation 2 $T_{\mathrm c}$, with «زمان ماندن در زنجیره».
**H4** n:40 «کی آماده می‌شود» ("who") → «چه زمانی». f:10 «هر یک از شماره خود می‌فهمد» → «از شماره خود پیدا می‌کند». e:15 «مجموع مرحله‌ها سن را.» → «سن با مجموع مرحله‌ها زیاد می‌شود.»
**H5** b:29 «زمان چند برابر کمتر می‌شود» → «کار چند برابر سریع‌تر می‌شود».

## The six special questions

1. **One meaning each?**

| Word | Finding |
|---|---|
| سن تصویر | three meanings: M1 |
| تأخیر | right for the experiment with the pointer (a:46); in l and i:38 undefined (M11); j:48 «هر تأخیر را ثبت می‌کند» → «سن هر تصویر را ثبت کند» |
| دیرکرد | not used: right |
| زمان پاسخ | only in the prerequisites. One sentence is missing: «زمان پاسخ از لحظه درخواست شمرده می‌شود (@sec-ch41)، سن تصویر از لحظه‌ای که جسم آنجا بود.» |
| زمان محاسبه | one meaning, several values (M7) |
| حافظه، حافظه نهان | clear; always with an adjective where needed (اصلی، نهان، کارت، بلوکی، بیرونی) |
| پهنای باند | only of the memory, always near «حافظه»; h:40 and z:32 → «پهنای باند حافظه», because 36 and 44 use the word for the signal |
| پردازنده | M6, M8 |
| هسته | processor core, undefined (M9). The nucleus and the iron core do not occur; `kernel` stands in a listing without a word (question 5) |
| رشته | one meaning; 43 has «رشته‌ای از رقم» (string), no conflict |
| موازی | «تصویربرداری موازی» and «نسخه‌های موازی»: clear |
| خط لوله | not used: good, there is a real tube here. «مرحله‌های هم‌زمان» and «مرحله‌بندی با ثبّات» (39) are the same idea; h:11 names the second |
| برنامه | the sending program, two reconstruction programs, the program of one pixel, other programs: owner mostly named; U2 |
| پرونده | one meaning |
| تراشه برنامه‌پذیر، گام ساعت | as in 39, except the caption h:9 «در هر گام ساعت عدد تازه می‌گیرند» → «در هر **لبه** ساعت» |

Departures from settled words: h:44 «صافی» → «فیلتر», «کاهش نرخ نمونه‌برداری» → «کاهش نرخ». h:3 «مدار پخش جدول» → «توالی‌ساز» (39 never says «پخش»). h:66 «لغزش مهلت» → «از دست رفتن مهلت» (as in d:36); also z:63. l:23 «ISMRMRD» → «قالب مشترک داده خام، [MRD]{.ltr} (نام پیشین: [ISMRMRD]{.ltr})», as in 43.

2. **Measured, calculated, simulated?** Mostly good: the map, the caption of the queue figure and z say it. Not marked: @tbl-ch48-lines (calculated), the curves of @fig-ch48-rest (calculated; only the dot is measured), the cable and the screen in a (simulated by waiting; calculated), $4.2$ ms in h (calculated) beside $0.5$ and $7.8$ (measured), «تا ۱۶ بار» in c (counted, not measured). One computer as the rule: heading c:1 «۹ برابر زمان» (W1), f «کارت … برنده» with one card and one thread (M6), the $4.8$ operations per byte is correctly bound to «این رایانه».

3. **Same words at both ends?** Yes for the first half («بقیه زمان کجا رفت؟»). Second half: U1, and «همیشه» is not taken up (M3). The opening gives a mean (59), the table the largest value (63): one half sentence there, «میانگین ۵۹، بیشترین ۶۳ میلی‌متر». Scene: plainly a tube in water; the three slips are the heading of j (W11), «بیمار» in d:38 (W7) and «برای دنبال کردن دست بد است» (e:28) → «برای دنبال کردن حرکت». The warning box is right and forbids.

4. **Title.** «هم‌زمان با حرکت» promises what the chapter disproves: the image is always behind, at best 183 ms at its end; «هم‌زمان» is "at the same instant" since 38, and stands in e for overlapping stages. Proposed: **«بازسازی بی‌درنگ: سن تصویر، حافظه و پردازنده»**. The term is known from 38 and 41, is what a reader looks up, promises a deadline and not simultaneity. Headings:

| Now | Proposed |
|---|---|
| حافظه: همان جمع، ۹ برابر زمان | حافظه نهان و پهنای باند: زمان جابه‌جایی داده |
| پیش از اسکن و هنگام ثبت | کدام محاسبه پیش از سطر آخر انجام می‌شود؟ |
| پردازنده گرافیکی: محاسبه کوتاه، راه بلند | پردازنده گرافیکی: زمان محاسبه و زمان کپی |
| دقت عدد در برابر نوفه | تعداد بیت: خطای گرد کردن در برابر نوفه |
| پاسخ: زنجیره‌ای که دست را دنبال می‌کند | W11 |
| زنجیره‌های واقعی تا پایان ۲۰۲۶ | زنجیره‌های سنجیده‌شده و نرم‌افزارها، دسامبر ۲۰۲۶ |
| تأخیر برای دست انسان | اثر تأخیر بر حرکت دست |
| شرط این کار | دو شرط: وقت کافی و وزن درست |
| خطایی که کوچک نیست | سرریز |
| تصویر دیر | تصویری که دیر می‌رسد |

The others are good.

5. **Listings.** Direction, colours and comments print correctly; the English comments are short and simple. Not explained:
- d: `sign_sample`, `sign_line`, `64:192`, `unfold`, `self.r`. → «`sign_sample` و `sign_line` فقط علامت بعضی عددها را عوض می‌کنند تا مرکز تصویر در وسط قرار گیرد. `64:192` نیمه میانی خوانش را نگه می‌دارد. `unfold` جمع وزن‌دار است.»
- f: `kernel`, `global`, `float2`, `%`. → «`kernel` در این زبان نام برنامه‌ای است که کارت گرافیکی اجرا می‌کند و با «هسته» در فصل‌های دیگر ارتباطی ندارد. `global` یعنی در حافظه کارت، و `float2` دو عدد: بخش حقیقی و موهومی. `%` باقی‌مانده تقسیم است.» The comment `which pixel am I?` → `number of this pixel`.
- h: `valid`, `last`, `done`, the test `== 8'd0` or `8'd255`, `16'h8000`. → «`valid` یعنی در این گام داده درست وارد شده است و `last` یعنی گیرنده آخر. اگر هشت بیت بالایی همه صفر یا همه یک باشند، نتیجه در ۱۶ بیت جا می‌شود؛ وگرنه `16'h7fff` بزرگ‌ترین و `16'h8000` کوچک‌ترین عدد نوشته می‌شود (شانزده‌شانزدهی).» h:16 «متن مدار» → «متن برنامه مدار».

6. **Print.** Below.

## Terms and glossary (coordinator)

| Row | Problem | New |
|---|---|---|
| image age | contradicts the use in a, i, j | زمان گذشته از لحظه‌ای که جسم در جای دیده‌شده در تصویر بود؛ با ترتیب خطی، زمان گذشته از ثبت سطر میانی. |
| throughput | slash, no `first_chapter` | تعداد کارهایی که در واحد زمان تمام می‌شود. (48) |
| roofline model | hard to read | مدلی که بیشترین آهنگ محاسبه را می‌دهد: کمترین مقدار از دو سقف، آهنگ عمل پردازنده، و پهنای باند حافظه ضرب در تعداد عمل برای هر بایت. |
| graphics processing unit | the separate memory is missing | add: «معمولاً با حافظه جداگانه روی کارت گرافیکی». |
| memory bandwidth, thread, cache, work item, the number formats, Little, batch, sliding window, time segmentation | right | keep |

New rows: «هسته پردازنده» (processor core): «واحدی از پردازنده که جداگانه دستور اجرا می‌کند.»، 48. «مرحله‌های هم‌زمان» (pipeline): «چند مرحله که هر کدام روی تصویر دیگری کار می‌کند، تا تصویرها با آهنگ کندترین مرحله تمام شوند.»، 48; it is bold with English in e:15 and has no row. «کارت گرافیکی» (graphics card), 48. «سن پایانی», if M1 is accepted.

## Print

- p15: «رابطه معادله 48.3 را مدل سقف کارایی …»: the reference already prints «معادله» → delete «رابطه».
- p20/p21: the OpenCL listing is split after `for (…)`. p34/p35: the self-test box of l leaves its third question on the next page.
- p17, figure 48.6: «تبدیل دوم و جمع» touches the dashed line «پایان ثبت» and reads «| تبدیل دوم»: move the label 3 mm to the right. Caption: «پایین» without «بالا». → «بالا: همه کار پس از سطر آخر. پایین: …». Add «زمان از چپ به راست می‌گذرد» here and in figure 48.8, where a Persian reader starts at «کپی برگشت».
- p28, figure 48.10: the new order stands on the right and is read first; swap the pictures. Label «سطر میانی در وسط» says "middle in the middle" → «سطر میانی در نیمه ثبت» (also table 48.8 and figure 48.11).
- p33, figure 48.12: order from the right is right. Label «خطای میدان در مدل» names an error, not the image → «بازسازی با نقشه در مدل».
- p29/p30: «بیشترین سن:» ends p29, the figure comes between it and its formula. Move the figure below the calculation.
- p35: line «تعداد عمل. هر گیرنده یک ضرب مختلط …» is stretched with wide gaps, because the formula cannot break; p39, derivation 3, the same with «$c > a$». Set $W=\dots$ and $nc-(n-1)a=\dots$ as displays.
- p38, answer 48.2: «نیم سطر آخر 2.5:» stands beside the next formula → display «$5n+2.5+50\le200$».
- p30, first formula: two results in one line; the second with a fraction of units → two lines.
- Dense: p40 (data, tools) and p22 (seven numbers in the paragraph on four cards → a small table: 1, 2, 3, 4 cards; $8.3$, $13.1$, $13.5$, $13.8$). The lesson pages have a good density.
- Minus signs, digits, brackets, references, units in headers, file names: no fault of direction found.

## NEW recurring faults for all writers

1. A quantity that grows with time (age, wait) needs a name for each instant at which it is read; the same column title in two tables means the same instant.
2. A measured ratio is repeated with a slightly changed size before its cause is named; sizes that are powers of two are special cases.
3. A control measurement must be long enough that the call of the function does not decide it.
4. «می‌کند» for a protection that the program does not have: say «باید» and say that ours lacks it.
5. «همیشه» in a question needs the number of trials in the answer.
6. The parts named in a key idea are counted against the bars of the figure above it.
7. "Processor" in a comparison says how many threads were used.
8. The heading of the answer names the object that was tested, not the wish of the first page.

## Nicknames for `picture-words.yml`

- `کارت مصرفی` → کارت گرافیکی خانگی
- `کارت (?:وقتی )?برنده|کارت چه وقت برنده` → زمان کل کمتر از پردازنده معمولی
- `به کارت نمی‌خورد` → برای پردازنده گرافیکی مناسب نیست
- `خطا ناگهان فرو می‌ریزد` → خطا به سرعت کم می‌شود
- `از پس زمان` → در زمان موجود انجام نمی‌شود
- `لغزش مهلت` → از دست رفتن مهلت
- `مدار پخش جدول` → توالی‌ساز

## Not checked

Sources of the citations (no web); the numbers, except those set against `expected/` and `measured.json`; the explanation of W1 by the places of the cache is from memory, the measurements are mine and come from a busy computer. The web edition was not looked at. Chapters 39, 41, 43, 44 were searched for the terms, not read again.
