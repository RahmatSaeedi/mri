# Chapter 49: language review

Read: every sentence of the chapter, the words of the 12 figures, printed pages 6 to 46 (image number minus 1). Numbers were set against
`companion/ch49/expected/` and `outline.py` where a sentence depends on them.

**Counts: 14 WRONG, 25 MISLEADING, 16 UNCLEAR, 4 WISH.** File letters: `a` = `_49-a-count.qmd` and so on; `main` = `49-ai-beyond-recon.qmd`.

## The nine questions in short

1. **Words.** «ناحیه‌بندی» and «شاخص هم‌پوشانی» are used well. «مرزکش» is never introduced and stands beside «مرزکشی»; «برنامه» has four meanings (M1); one limit has four names (M2); «جریمه» has two meanings (M3); «عوض» 32 times (M25); «خطای منظم» is right but its relation to «اریبی» of chapters 6 and 17 is never said (M24); «داوری‌نشده» → «پیش‌چاپ», the word of nine other chapters (U12); «پیکسل ریزتر» is right, «تصویر ریزشده» is not (U7).
2. **Give-aways.** Yes, five (M6). The heading of d is also false (W2).
3. **Question.** The same words in opening, answer and summary; only the map figure shortens it. The answer answers both halves. But the opening itself denies one of the possible answers (W1), and the answer misjudges what the group would have got wrong (W11).
4. **Key ideas.** Of ten, only f is nearly right as it stands. False alone: k (W7). A condition is missing in a, b, c, d, e, g, h (M7 to M9, M12, M15, M18, M19); l has a broken verb (M21).
5. **Evidence.** Too much is claimed in d (cause of the failure of the denoiser), e (trained program better than interpolation), f ("next machine"), h (what the human eye sees), heading of l (M13, M16, M17, M20, M21).
6. **Title.** «مرز و حجم» does not say of what. Proposal: **«پس از بازسازی: کاهش نوفه، پیکسل ریزتر و اندازه‌گیری حجم از تصویر»**.
7. **Persons.** Four professions as in the story file, no gendered word, no praise. «مریم جواب را رو می‌کند» is slang (U9).
8. and 9. At the end.

## WRONG

**W1 (WRONG)** `main:14`; again `c:84`. Now: «فقط یک چیز در میان این دو تاریخ عوض شده است: هادی به برنامه مرحله‌ای برای کم کردن نوفه افزوده است.» Problem: if only ONE thing changed, and it is the program, then the gel did not change. The narrator answers the bold question two lines before it is asked, and wrongly (true change −1 %). Corrected: «در روش کار فقط یک چیز تغییر کرده است: پیش از برنامه مرزکش، هادی مرحله‌ای برای کم کردن نوفه افزوده است. به همین دلیل تصویر دوم صاف‌تر است.» `c:84`: «پس وارسی نخست چیزی را ثابت نمی‌کند. به سراغ تنها تغییری برویم که در روش کار می‌شناسیم.»

**W2 (WRONG)** `d:1`, heading. Now: «کاهش نوفه: پراکندگی کمتر، خطای منظم بیشتر». Problem: read in the contents page it says that the VOLUME scatters less. Lesson g shows the opposite (0.83 → 1.25 per cent). It also spoils the guess of d and misleads the guess of g. Corrected: «اثر کاهش نوفه بر مرز و حجم». In `d:60`: «کاهش نوفه پراکندگی **روشنایی پیکسل‌ها** را کم می‌کند و در عوض خطایی منظم در حجم می‌سازد. اندازه این خطا به شکل و اندازه جسم بستگی دارد.»

**W3 (WRONG)** `z:70` answer 1; glossary row 1393. Now: «کوچک‌ترین اختلافی که با احتمال ۹۵ درصد از پراکندگی تکرار بزرگ‌تر است.» Problem: this is a probability statement about one observed difference; the quantity is a limit for pairs WITHOUT change. `g:52` itself says that a change of just this size is seen only in half of the experiments. Lesson g has no definition in words at all. Corrected, for `g:11`, z and glossary: «اختلافی که اگر جسم هیچ تغییری نکرده باشد، ۹۵ درصد جفت‌های تکراری از آن کمترند. اختلاف بزرگ‌تر از آن را به سختی می‌توان فقط به پراکندگی نسبت داد.»

**W4 (WRONG)** `z:72`, answer 3 («کاهش ۱ درصدی را ببیند»). Now: «در هر نوبت دست‌کم ۶ اسکن». Problem: with 6 scans the limit is 0.94 per cent, and a true change of 1 per cent exceeds it in only about 55 per cent of the cases. `g:52` warns of exactly this. My calculation (normal scatter, one change of 1 per cent): 11 scans give 81 per cent. Corrected: «در هر نوبت بیشتر از ۶ اسکن با جاگذاری دوباره بگیرد. با ۶ اسکن، حد تقریباً برابر خود تغییر است و فقط در حدود نیمی از آزمایش‌ها دیده می‌شود؛ با ۱۱ اسکن این احتمال به حدود ۸۰ درصد می‌رسد.» Then the raw data as now. (Expert: please confirm the 11.)

**W5 (WRONG)** `c:40`; glossary row 1392. Now: «برای هر پیکسل مرزی یکی، فاصله تا نزدیک‌ترین پیکسل مرزی دیگری را بگیرید». Problem: one direction only. From the reference to the program, the lost island (last row, 39.5 mm) would not show; the program takes the LARGER of the two directions. «یکی … دیگری» is also hard to parse. Corrected: «برای هر پیکسل روی مرز نخست، فاصله تا نزدیک‌ترین پیکسل مرز دوم را بگیرید و مقداری را بیابید که ۹۵ درصد این فاصله‌ها از آن بیشتر نیستند. همین کار را از مرز دوم به مرز نخست تکرار کنید. عدد بزرگ‌تر، فاصله مرزی ۹۵ درصد است.»

**W6 (WRONG)** `h:21`, caption. Now: «پهنای دو خط پایین ضریب تکرارپذیری همان پردازش است.» Problem: the lines run from −3.1 to +1.5: the width is TWICE the coefficient. Corrected: «هر خط به اندازه یک ضریب تکرارپذیری در هر سوی نقطه کشیده شده است. برای دو خط پایین، ضریب همان پردازش به کار رفته است. برای خط بالا ضریب پردازش نخست به کار رفته است، همان که گروه در آغاز به کار برد؛ این ضریب برای دو پردازش متفاوت معتبر نیست.»

**W7 (WRONG)** `k:39`, key idea. Now: «میانگین مربع‌ها منهای $2\sigma^2$، یا میانگین تصویرهای مختلط، این خطای منظم را برمی‌دارد.» Problem: the mean of squares minus $2\sigma^2$ is $A^2$, not the brightness; and one receiver, known $\sigma$ and constant phase are missing. Corrected: «میانگین گرفتن از تصویرهای اندازه، پراکندگی را کم می‌کند، ولی کف نوفه را کم نمی‌کند. با یک گیرنده و $\sigma$ معلوم، ریشه دوم «میانگین مربع‌ها منهای $2\sigma^2$» برآوردی تقریباً بدون این خطا می‌دهد. اگر فاز ثابت مانده باشد، میانگین تصویرهای مختلط هم این خطا را ندارد.»

**W8 (WRONG)** `e:26`. Now: «ورودی برای هر دو جسم **یکی** است، پس خروجی هم یکی است … برای هر شبکه عصبی، با هر اندازه، درست است.» Problem: chapter 47 taught the diffusion model, which starts from random noise and gives several pictures for one input. A reader has a counter-example at hand. Corrected: «نمی‌تواند. ورودی برای هر دو جسم **یکی** است، پس چیزی در آن نیست که دو جسم را از هم جدا کند. این نتیجه به ساختار شبکه عصبی و اندازه آن بستگی ندارد. مدل انتشار (@sec-ch47) ممکن است از یک ورودی چند تصویر متفاوت بسازد، ولی تفاوت آن تصویرها از عددهای تصادفی است، نه از جسم.»

**W9 (WRONG)** `d:42`, caption. Now: «با کم شدن نوفه، خطای حجم بیشتر می‌شود». Problem: the open circle in the same figure has the LEAST noise and an error of only −0.7. Corrected: «هر نقطه توپر یک پهنای میانگین‌گیری است و نقطه توخالی شبکه عصبی حذف‌گر نوفه. با پهن‌تر شدن میانگین‌گیری، نوفه کمتر و خطای حجم بزرگ‌تر می‌شود، در ژل کوچک بسیار بیشتر. شبکه عصبی حذف‌گر نوفه فقط برای ژل بزرگ از این قاعده بیرون است.»

**W10 (WRONG)** `f:31`, `f:44`. Now: «هادی شبکه عصبی دومی آموزش می‌دهد، این بار با تصویرهایی که …»؛ caption «دو شبکه عصبی با یک ساختار و دو داده آموزش». Problem: in `outline.py` the second one was also trained with 120 scans instead of 60 and 6000 steps instead of 3000. The reader takes the whole difference for the effect of variety: two more inputs were changed. Either run both with equal numbers (better), or say it: «هادی شبکه عصبی دومی آموزش می‌دهد، با ۱۲۰ اسکن و ۶۰۰۰ گام. روشنایی، کنتراست، نوفه و میزان صاف شدن تصویرها را هم به طور تصادفی تغییر داده است.» and below the table: «چون تعداد اسکن‌ها و گام‌ها هم دو برابر شده است، این جدول اثر تنوع را به تنهایی نشان نمی‌دهد.»

**W11 (WRONG)** `h:39`. Now: «در ۸۷ درصد جفت‌ها گروه همان نتیجه نادرست آغاز فصل را می‌گرفت.» Problem: the opening contains a question, not a conclusion; and in this simulation "the gel has become smaller" would be TRUE. False is the size. Corrected: «با پردازش متفاوت، ۲٫۶ درصد دیگر به کاهش افزوده می‌شود. در ۸۷ درصد جفت‌ها تغییر گزارش‌شده از حد ۲٫۳ درصد بیشتر بود. گروه در این جفت‌ها کوچک شدن را اعلام می‌کرد، با عددی که به طور میانگین بیش از سه برابر کاهش واقعی است.» The next sentence begins «پس از ۳٫۷ درصد، …» and reads "after 3.7 per cent": «بنابراین بخش بزرگ‌تر این ۳٫۷ درصد از مرحله تازه و بقیه آن از تغییر واقعی و پراکندگی بود.»

**W12 (WRONG)** `d:26`, bold. Now: «**هر برش، بزرگ یا کوچک، به یک اندازه از دست می‌دهد.**» Problem: `d:56` shows 13 of 16 lost pixels in two end slices. The condition ($s$ small against $r$, full slice, decision halfway) is in other sentences. Corrected: «شعاع حذف شد. **در این رابطه، هر برش پر که شعاع آن از $s$ بسیار بزرگ‌تر است، به یک اندازه مساحت از دست می‌دهد.**»

**W13 (WRONG)** `k:5`. Now: «نوفه دو بخش مختلط هر علامتی دارد». Problem: the parts of a complex number are real; "two complex parts" is false. Corrected: «در پیکسل خالی، نوفه بخش حقیقی و نوفه بخش موهومی گاهی مثبت و گاهی منفی است، ولی اندازه عدد مختلط هیچ‌وقت منفی نیست.» Then «این مقدار را» has no owner: «میانگین اندازه در پیکسل بدون سیگنال را **کف نوفه** می‌نامیم.»

**W14 (WRONG)** `h:3`. Now: «این بار در هر مقایسه فقط زمان فرق دارد.» Problem: the first row of the table right below compares two processings. Corrected: «دو مقایسه تازه به دست می‌آید که در هر کدام پردازش یکی است و فقط زمان فرق دارد. ردیف نخست جدول، مقایسه آغاز فصل است.» In the table «ندارد» → «حد معتبری ندارد».

## MISLEADING

**M1 (MISLEADING)** «برنامه», 83 uses, four things: Hadi's program; a trained network for finer pixels (e); published products (l, two of three times); our script (`h:29`, z). Also the noise step is once part of the program (`main:14`), later a step before it (d, f). Rule, from the table of 75:

| Thing | Write | Places |
|---|---|---|
| Hadi's program | «برنامه مرزکش», after that «برنامه» | define in `a:3`; `d:40` «برنامه مرزکشی» → «برنامه مرزکش» |
| trained network of e | «شبکه عصبی آموزش‌دیده» | `e:24`, `e:28`, `e:30`, `e:38`, `e:43`, `e:45`; figure `profiles` «قاعده آموزش‌دیده» → «شبکه عصبی آموزش‌دیده» |
| product or package of others | «نرم‌افزار» | `l:32` «نرم‌افزارهای مرزکشی», `l:34`, `l:41`, `l:43`, `l:47`, `l:49`; `h:45`, `z:72`, `s:55` «نسخه نرم‌افزار» |
| our script | «برنامه همراه فصل» | `h:29` «برنامه همراه فصل همین آزمایش را با ۲۰۰ جفت تکرار کرد», z tools and data |

Definition for `a:3`: «برنامه‌ای را که این تصمیم را می‌گیرد و مرز را رسم می‌کند، **برنامه مرزکش** می‌نامیم.»

**M2 (MISLEADING)** One limit, four names: «ضریب تکرارپذیری», «کوچک‌ترین تغییر قابل تشخیص», «حد تکرار», «حد تکرارپذیری», and once «خطای تکرار». A reader looks for four quantities. Say once in `g:11`: «در این مقایسه، ضریب تکرارپذیری همان **کوچک‌ترین تغییر قابل تشخیص** ([smallest detectable change]{.ltr}) برای یک اسکن در هر نوبت است. در این فصل آن را کوتاه **حد تکرار** می‌نامیم.» Then «حد تکرار» everywhere; «حد تکرارپذیری» (`g:58`) goes.

**M3 (MISLEADING)** «جریمه»: in `f:23`, `f:25`, `z:68` it is the loss of one pixel; in `s:11`, as in chapter 46, the term of the iterative reconstruction. The table of 47 says «هدف آموزش». `f:9`: «هدف آموزش میانگین عدد $\ell$ روی پیکسل‌های آموزش است. آموزش این میانگین را کم می‌کند:» Caption: «مقدار $\ell$ برای یک پیکسل ژل. اشتباه با اطمینان زیاد، بزرگ‌ترین مقدار را دارد.» `f:25`: «وزن‌ها در ۳۰۰۰ گام آموزش چنان تغییر می‌کنند که هدف آموزش کم شود.»

**M4 (MISLEADING)** `main:14`. «پس مرزها با چشم انسان می‌خوانند» — nobody looked (the hand outline is simulated, as the line above says), and «می‌خوانند» also means "they read". Corrected: «پس مرز برنامه به مرز دستی نزدیک است، و ۳٫۷ درصد هم از حد ۲٫۳ درصد بیشتر است.»

**M5 (MISLEADING)** `b:46`; figure `repeats`. Maryam keeps the answer secret, but tells the shape, whose volume is 22620 mm³ = 22.62 mL: exactly the number that the program reported at the first date. A careful reader concludes that the program makes no error without noise reduction (its mean error is −0.5 %), or thinks that the shape was calculated from the report. Add: «این همان حجم درست نوبت نخست است. عدد برنامه در این اسکن تصادفاً با آن برابر شده است؛ در اسکن‌های دیگر چنین نیست (@fig-ch49-repeats).»

**M6 (MISLEADING)** Give-aways, headings read alone in order:
- Figure `map`, third box: «پردازش یکسان» is the answer. → «تکرار اندازه‌گیری، مقایسه دو نوبت». Title of the box «داوری درباره تغییر» → «تغییر یا خطا؟».
- `main` map: «نوفه کمتر یعنی اندازه‌گیری بهتر» + «هیچ‌کدام در حالت کلی درست نیست» answers the guess box of d and most of g. → drop «هیچ‌کدام در حالت کلی درست نیست» and write «در پایان درس‌ها ببینید هر باور تا کجا درست است.»
- `d:1` (W2), and `d:10` «مرز خمیده جابه‌جا می‌شود» directly under the guess box → «مرز راست و مرز خمیده».
- Figure `layers` and its caption stand before the guess box of e in the source (in the web edition always) and say «یکسان برای هر دو». Move the guess box above the figure.
- `h:1` «پاسخ: یک پردازش برای هر دو نوبت» stands in the contents page. → «پاسخ: آیا ژل کوچک شده است؟»

**M7 (MISLEADING)** `a:36`, key idea a. Now: change of the volume means that the decision about some pixels changed; cause: object or processing. Missing: the volume of one pixel (h: a wrong gradient scale changes the volume), noise and place (g: more than half of the scatter). Corrected: «حجم گزارش‌شده برابر است با تعداد پیکسل‌هایی که به جسم نسبت داده شده‌اند، ضرب در حجم هر پیکسل. تغییر آن ممکن است از خود جسم باشد، از پردازش، از نوفه و جای جسم، یا از خطای مقیاس تصویر.»

**M8 (MISLEADING)** `b:56`, key idea b. «جسم کوچک را … عوض می‌کند»: the object does not change. Direction missing. Corrected: «اگر مرز همه‌جا به یک اندازه کوچک به درون برود، کاهش نسبی حجم گزارش‌شده تقریباً برابر است با حاصل‌ضرب جابه‌جایی در نسبت سطح به حجم. جابه‌جایی یکسان در جسم کوچک، تغییر نسبی بزرگ‌تری می‌سازد.»

**M9 (MISLEADING)** `c:72`, key idea c. «چه سهمی از دو ناحیه مشترک است» is read as common part of the whole covered area; that is the OTHER measure of the derivations. And "does not show the volume error" contradicts the lesson, which gives its bounds. Corrected: «شاخص هم‌پوشانی، تعداد پیکسل‌های مشترک را بر میانگین تعداد پیکسل‌های دو ناحیه تقسیم می‌کند. برای خطای حجم فقط یک بازه می‌دهد، نه مقدار و نه علامت آن را، و لکه دورافتاده را هم آشکار نمی‌کند. کنار آن، خطای حجم با علامت و فاصله مرزی را هم گزارش کنید.»

**M10 (MISLEADING)** `c:36`, `z:5`. The interval 0.887 to 1.128 is against the HAND outline, which has its own error; the text says «خطا». Corrected: «شاخص ۰٫۹۴ در **هر** نوبت با هر حجمی از ۱۱ درصد کمتر تا ۱۳ درصد بیشتر از حجم مرز دستی سازگار است.» `z:5`: «چون با اختلاف حجمی بیش از ۱۰ درصد نسبت به مرز دستی هم سازگار است». Caption `c:34` «حجمی که هر شاخص اجازه می‌دهد» → «کمترین و بیشترین نسبت حجم دو ناحیه برای هر شاخص».

**M11 (MISLEADING)** `c:68`. «دو وارسی که هر دو ۰٫۹۴ بودند، درباره علامت تغییر هم توافق ندارند» — the two checks (one at each date) do not disagree; the program and the hand do. Corrected: «شاخص در هر دو نوبت ۰٫۹۴ بود، ولی از نوبت نخست تا نوبت دوم حجم برنامه ۳٫۷ درصد کم و حجم مرز دستی ۳ درصد زیاد شده است.» Heading `c:66` «وارسی نیلوفر» → «حجم دو مرز دستی».

**M12 (MISLEADING)** `d:64`, key idea d. "Moves curved edges inward" holds for a convex edge; the edge of a notch moves outward. Corrected: «میانگین‌گیری از همسایه‌ها نوفه را کم می‌کند و مرز برآمده جسم را به درون می‌برد. حذف‌گر نوفه آموزش‌دیده ممکن است برای جسم‌هایی مانند داده آموزش این خطا را نداشته باشد و برای جسم‌های دیگر داشته باشد. پس اثر هر مرحله را روی همان کمیتی بسنجید که گزارش می‌شود، و برای جسم‌هایی به همان اندازه.» Also `z:5`: «مرز برآمده».

**M13 (MISLEADING)** `d:48`, `d:50`. «ژل کوچک بیشتر آسیب دید»: nothing happened to the gel. "There was no small gel in its training data" is offered as the cause, never tested alone (the end slices are another candidate, `d:48`). Corrected: «**خطای حجم ژل کوچک بزرگ‌تر شد،** …»؛ «**شبکه عصبی حذف‌گر نوفه برای ژل بزرگ خطای کمی داشت و برای ژل کوچک خطای زیاد.** علت محتمل این است که در داده آموزش آن ژل کوچکی نبود؛ این علت را جدا نیازموده‌ایم.»

**M14 (MISLEADING)** `d:28`, heading «اندازه‌گیری روی سی اسکن»: a simulation. → «آزمایش با سی اسکن شبیه‌سازی‌شده». Headers of `tbl-ch49-noise` and the axes of three figures: «خطای میانگین» reads "error of the mean" → «میانگین خطای حجم (درصد)».

**M15 (MISLEADING)** `e:11` «در صفحه تصویر این کار سودی ندارد», then «فقط نوفه کمتر می‌شود»: a benefit. → «در **صفحه** تصویر این کار تفکیک را بهتر نمی‌کند.» `e:49`, key idea e: "only new data, like shifted slices" — images shifted in the plane are also newly recorded, and a stack moved by a whole slice gives nothing. Corrected: «پیکسل ریزتر با تفکیک بهتر یکی نیست. دو جسمی که داده یکسان می‌دهند، با هیچ پردازشی از هم جدا نمی‌شوند. برای جدا کردن آن‌ها داده‌ای لازم است که برای دو جسم فرق داشته باشد، مانند برش‌هایی که کمتر از یک ضخامت برش جابه‌جا شده‌اند.»

**M16 (MISLEADING)** `e:45`. «خروجی به طور میانگین به جسم نزدیک‌تر است تا درون‌یابی ساده» has no number and no source in the lesson. Corrected: «اگر جسم‌ها شبیه داده آموزش باشند، می‌توان انتظار داشت که خروجی به طور میانگین از درون‌یابی ساده به جسم نزدیک‌تر باشد. این را در این فصل نیازموده‌ایم.» Or print the comparison from `pixels.py`.

**M17 (MISLEADING)** `f:50`, column heads, figure `machines`. «این عدد درباره دستگاه بعدی چیزی نمی‌گفت»: no second machine was simulated, only brightness, contrast, noise and smoothing. → «**این عدد درباره تصویرهایی با روشنایی یا کنتراست دیگر چیزی نمی‌گفت.** دستگاه دیگر ممکن است هر دو را تغییر دهد.» «یک دستگاه:» → «آموزش یکنواخت:»؛ «آموزش با یک دستگاه» → «آموزش با یک روشنایی و کنتراست». «شرط آزمون», «شش شرط» → «وضعیت آزمون», «شش وضعیت» (شرط is a requirement, table of 62, and so used in the studio).

**M18 (MISLEADING)** `g:26`, `g:58`. A comparison with another processing shows only the DIFFERENCE of two systematic errors. → «این خطا فقط در مقایسه با حجم معلوم دیده می‌شود. مقایسه با پردازش دیگر فقط تفاوت دو خطای منظم را نشان می‌دهد.» Key idea g: «تکرار اسکن پراکندگی را نشان می‌دهد، ولی خطای منظم را نشان نمی‌دهد. حد تکرار فقط برای دو اندازه‌گیری با همان دستگاه، همان پردازش و جسمی به همان اندازه معتبر است. میانگین گرفتن از تکرارهای بیشتر پراکندگی را کم می‌کند، نه خطای منظم را.» `g:18` explains the scatter WITHOUT noise reduction; why it rises to 1.25 is not tested. Add: «این که چرا با کاهش نوفه پراکندگی حجم بیشتر شد، جدا آزموده نشده است.»

**M19 (MISLEADING)** `h:64`, key idea h. "Has meaning only if both went through one chain" reads as sufficient; lesson h itself gives the gradient scale as a counter-example. Corrected: «برای مقایسه حجم در دو نوبت، هر دو داده خام باید با یک زنجیره پردازش شوند. این شرط لازم است، ولی کافی نیست: مقیاس تصویر هم باید وارسی شود. اختلاف کوچک‌تر از حد تکرار یعنی «نمی‌دانیم»، نه «تغییر نکرده است».» Box `h:58`: it describes and does not forbid; the comma in the title separates subject and verb. Title: «عدد حجم تشخیص بیماری نیست». Text: «در این فصل فقط ژل را اندازه گرفتیم. هیچ انسانی نباید با دستگاه رومیزی اسکن شود و هیچ تصمیم پزشکی نباید بر برنامه این فصل تکیه کند.» Then the hospital sentence.

**M20 (MISLEADING)** `h:55`. «نگاه انسان جابه‌جایی یک‌دهم پیکسلی را نمی‌بیند … هر کدام خطای دیگری را پیدا می‌کند»: no person looked; «خطای دیگری» is "another error" or "the error of the other". Corrected: «نگاه انسان هنوز لازم است: لکه جدا در @fig-ch49-overlap با یک نگاه دیده می‌شود، ولی شاخص آن را آشکار نمی‌کند. برعکس، انتظار نداریم کسی جابه‌جایی یک‌دهم پیکسلی را با چشم ببیند؛ برای آن جسم معلوم و پردازش یکسان لازم است. این دو وارسی جای یکدیگر را نمی‌گیرند.»

**M21 (MISLEADING)** `l:1` heading (also `h:76`) promises a complete survey. → «درس تکمیلی: چند آزمون منتشرشده تا پایان ۲۰۲۶». Key idea `l:69`: «این آزمون را بی‌نیاز نمی‌کند» is no Persian sentence with this meaning, and «نتیجه آن» generalises two papers. Corrected: «در مطالعه‌ای با سه دستگاه، کوچک‌ترین تغییر قابل تشخیص حجم مغز میان دو دستگاه چند برابر مقدار آن در یک دستگاه بود. شبکه عصبی بزرگ هم به چنین آزمونی نیاز دارد: در آزمون‌هایی که دیدیم، نتیجه آن با بافت و با راهنمایی کاربر تغییر می‌کرد.»

**M22 (MISLEADING)** `s:22`, `s:88`. In the studio the weighted mean has the SMALLEST scatter of the volume (1.2 against 1.5); lesson g has just shown a larger one (1.25 against 0.83). The reader must think that one of the two is a mistake. Exchange the values, or add under the table: «در این کارگاه فرض شده است که میانگین وزن‌دار پراکندگی حجم را کم می‌کند. در ژل درس @sec-ch49-g-repeat چنین نبود؛ این اثر به جسم و برنامه بستگی دارد.»

**M23 (MISLEADING)** `z:186`. «برای هر جسم و هر برنامه‌ای به کار می‌آیند» denies the column «شرط» of the summary table. → «این رابطه‌ها به ژل محدود نیستند، ولی هر کدام فقط با شرط خود در @tbl-ch49-summary درست است.» `z:188` «آزمون دستگاه و بسته‌های آن»: packages of what? → «آزمون پذیرش کل دستگاه در @sec-ch59 است».

**M24 (MISLEADING)** «خطای منظم» and «اریبی». The prerequisites name «اریبی», the chapter never uses it. Keep «خطای منظم» (26, 27, 51) and join them at the first use, `d:46`: «خطایی که با تکرار از میان نمی‌رود **خطای منظم** است. میانگین آن را در @sec-ch06 اریبی نامیدیم.» In k the reader then recognises the bias of chapter 6. `k:18` «این همان معامله … است: نوفه کمتر، خطای منظم باقی» has no verb, and is not the same: averaging does not CREATE the error. → «میانگین گرفتن در اینجا خطای منظم تازه‌ای نمی‌سازد، ولی خطای موجود را هم کم نمی‌کند.»

**M25 (MISLEADING)** «عوض شدن», 32 uses, against the table of 60. All «عوض می‌شود / می‌کند» of a volume, edge, weight, scale, result, plan → «تغییر می‌کند / می‌دهد» (`main:38`, `a:27`, `a:36`, `b:10`, `c:21`, `f:25`, `f:31`, `f:60`, `g:30`, `h:51`, `k:35`, `l:30`, `l:39`, `l:47`, `n:6`, `s:54`, `s:93`, `s:99`, `z:22`, `z:74`; figure `map` «آنچه مرز را جابه‌جا می‌کند»). Replacement: `l:78` «دستگاه خود را … تعویض می‌کند»؛ `l:24` «نسخه را تغییر ندهید»؛ `s:95` «تغییر نسخه بدون خبر».

## UNCLEAR

**U1** `main:3`. A piece of gel IN water does not dry; the reader stops here, and the studio speaks of «خشک شدن». Say when it is in the water: «تکه‌ای ژل را هر بار فقط برای اسکن در بطری آب می‌گذارند و در بقیه سال بیرون از آب نگه می‌دارند.» (Expert: agree with the story.)

**U2** `a:5`, `d:12`, `d:14`, `d:26`, `f:29`: «میانه این دو» — «میانه» is the median in the glossary. → «نیمه راه میان دو روشنایی» (as in the summary table), or «میانگین دو روشنایی».

**U3** `c:57`, `d:48`, `d:54`, `g:18`, `s:92`: «دو سر ژل», «در یک سر آن» → «دو انتهای ژل», «در یک انتهای آن» (settled: «سر» only for the head; lesson l speaks of brains).

**U4** `d:54`, caption. «پاک‌تر» → «دو تصویر چپ نوفه کمتری دارند، ولی حجم کمتری می‌دهند.» `d:60` «لکه‌ای کم‌رنگ» → «لکه‌ای با کنتراست کم».

**U5** `d:69`. «مرز راست» beside «راست:» in captions: right or straight? At first use «مرزی که خط راست است», question: «چرا میانگین‌گیری مرزی را که خط راست است جابه‌جا نمی‌کند، ولی مرز خمیده را جابه‌جا می‌کند؟»

**U6** `e:41`, caption «سه راه با چهار حالت» → «سه راه برای رسیدن به پیکسل ریزتر. راه دوم دو حالت دارد: جابه‌جایی در صفحه و در راستای برش.» `e:30` «برای هر دو جسم یکی» has no verb → «این خروجی برای هر دو جسم یکی است».

**U7** `e:45`. «نه همیشه.» after «بی‌فایده است؟» reads "no, always" or "not always". → «همیشه بی‌فایده نیست.» «تصویر ریزشده» is a shrunk picture → «تصویر با پیکسل ریزتر».

**U8** `f:31`, `f:52`: «صافی» is a filter or sieve → «میزان صاف شدن». `f:3` tells an event at the machine; it is a calculation: «فرض کنید تنظیم دستگاه تغییر کند و همه تصویرها ۱۰ درصد تیره‌تر شوند.» … «برنامه هادی حجم همان ژل را ۱۷ درصد بیشتر از حجم درست گزارش می‌دهد.»

**U9** `h:25` «مریم جواب را رو می‌کند» is card-players' slang → «مریم جواب را می‌گوید». `h:27` «این تغییر واقعی بود» → «این تغییر را مریم در شبیه‌سازی گذاشته بود».

**U10** `g:18` «نوفه تنها … جای تنها»: only / alone / lonely, and no unit after 1.25. → «کمتر نشد: $\sigma_w$ به ۱٫۲۵ درصد و ضریب تکرارپذیری به ۳٫۵ درصد رسید. … نوفه به تنهایی انحراف معیار ۰٫۵ درصد و تغییر جای ژل به تنهایی ۰٫۷ درصد می‌سازد.»

**U11** `g:36`, `z:5`: «گذشتن از آن», «گذشتن از حد تکرار»: exceed or pass. → «اختلاف بیشتر از این حد نشان می‌دهد که …»؛ «این که ۳٫۷ درصد از حد تکرار بیشتر بود هم روشن نمی‌کرد». `a:7` «احتمال از ۰٫۵ می‌گذرد» → «احتمال ۰٫۵ است».

**U12** `l:30`, `l:47`. «داوری‌نشده» reads "not yet judged", beside «داوری درباره تغییر» in the map. → «در پیش‌چاپی از سال ۲۰۲۶ …»؛ «در پیش‌چاپ دیگری از سال ۲۰۲۶ …»; at the first: «پیش‌چاپ، یعنی مقاله‌ای که هنوز داوری علمی نشده است».

**U13** `k:7`, header «میانگین اندازه بخش بر $\sigma$»: «اندازه بخش» = "size of the part", and the caption does speak of «هر بخش پیکسل». → «نسبت میانگین اندازه به $\sigma$». Caption: «$\sigma$ انحراف معیار نوفه در هر یک از دو بخش حقیقی و موهومی است.» `k:31` «جذر» → «ریشه دوم» (settled).

**U14** `l:24` «همان ۳۰ تصویر»: no earlier 30. → «در مطالعه‌ای از سال ۲۰۱۲، هر یک از ۳۰ تصویر با سه نسخه نرم‌افزار [FreeSurfer]{.ltr} پردازش شد.» `l:20` «نُه مطالعه» → «۹ مطالعه». `l:28` «تصویر کامل» → «تصویر مرجع». `l:39` «همان، با …» → «همان کار، پس از آموزش با بیش از 1.5 میلیون جفت تصویر پزشکی و مرز»; «شاخص 5 تا 15 درصد»: per cent or hundredths of the index? Expert to look.

**U15** `n:6`. The events stand in the wrong order. → «دو ژل کروی با شعاع ۲۰ و ۶ میلی‌متر یک سال بی‌تغییر مانده‌اند. در این مدت پردازش تغییر کرده است و پردازش تازه مرز هر جسم را ۰٫۱۵ میلی‌متر به درون می‌برد. حجم هر ژل چقدر کمتر گزارش می‌شود؟ حد تکرار برای هر دو ۴ درصد است. گروه درباره هر کدام چه خواهد گفت؟» `n:32` «به جای درست هر پیکسل» reads "instead of correct" → «برای کاری که در آن محل هر پیکسل مهم است».

**U16** `s:107`. «$-3.2$ درصد است و از ۲٫۹ بزرگ‌تر»: a negative number is not larger. → «تغییر اصلاح‌شده $-3.2$ درصد است و اندازه آن از حد ۲٫۹ درصد بیشتر است.»

## WISH

- **S1** `a:9` «حجم، شمارش است» → «حجم از شمارش پیکسل‌ها».
- **S2** `h:23`: add that the two valid comparisons use the same two scans, so they are not two independent confirmations: «این دو مقایسه از همان دو اسکن به دست آمده‌اند و دو تأیید مستقل نیستند.»
- **S3** `g:54`: «میان ۱٫۷ و ۳٫۴». With 20 squared differences I get 1.8 and 3.3. Expert to decide.
- **S4** «می‌خواند / نمی‌خواند» for "agrees" (`b:68`, `d:56`, `e:28`, `h:23`) → «سازگار است / نیست»; in a chapter on reading images the verb is needed for reading (`h:59`).

## Headings, read alone

| Now | Proposed |
|---|---|
| title | «پس از بازسازی: کاهش نوفه، پیکسل ریزتر و اندازه‌گیری حجم از تصویر» |
| a, b, c, e, g | keep |
| d | «اثر کاهش نوفه بر مرز و حجم» |
| f «آموزش برنامه مرزکش» | keep; «شرایط دیگر» inside it → «تصویرهایی با شرایط دیگر» |
| h | «پاسخ: آیا ژل کوچک شده است؟» |
| l | «درس تکمیلی: چند آزمون منتشرشده تا پایان ۲۰۲۶» |

## Glossary

Four corrected rows (segmentation, edge distance, smallest detectable change, augmentation), then new ones. `Dice overlap index`, `super-resolution`, `foundation model` are right. «کف نوفه» (6) also covers lesson k.

```csv
en,fa,abbr,notes,first_chapter
image segmentation,ناحیه‌بندی تصویر,,تعیین این که هر پیکسل تصویر به جسم موردنظر تعلق دارد یا نه؛ مرز جسم از آن به دست می‌آید.,49
95th percentile edge distance,فاصله مرزی ۹۵ درصد,HD95,فاصله‌ای که ۹۵ درصد پیکسل‌های یک مرز از مرز دیگر بیشتر از آن دور نیستند؛ در هر دو جهت حساب می‌شود و عدد بزرگ‌تر گزارش می‌شود.,49
smallest detectable change,کوچک‌ترین تغییر قابل تشخیص,SDC,اختلافی که اگر جسم تغییری نکرده باشد ۹۵ درصد جفت‌های تکراری از آن کمترند؛ با میانگین n اسکن در هر نوبت به نسبت ریشه دوم n کوچک می‌شود.,49
data augmentation,متنوع کردن داده آموزش,,افزودن تصویرهایی به داده آموزش که روشنایی یا کنتراست یا نوفه یا شکل آن‌ها به طور تصادفی تغییر داده شده است.,49
outlining program,برنامه مرزکش,,برنامه‌ای که ناحیه‌بندی را انجام می‌دهد و مرز جسم را رسم می‌کند.,49
systematic error,خطای منظم,,خطایی که در تکرار اندازه‌گیری با همان روش باقی می‌ماند و با میانگین گرفتن کم نمی‌شود؛ میانگین آن اریبی است.,49
processing chain,زنجیره پردازش,,همه مرحله‌ها از داده خام تا عدد گزارش‌شده، با نسخه و تنظیم هر کدام.,49
preprint,پیش‌چاپ,,مقاله‌ای که منتشر شده ولی هنوز داوری علمی نشده است.,49
```

Coordinator: `systematic error` and `preprint` are used in earlier chapters (26, 27; 18, 27); set `first_chapter` there if one of them teaches the word.

## Term table for chapter 77 (only what is not settled elsewhere)

Binding already: tables of 47 (جزء کاذب، داده آزمون، تغییر شرایط اندازه‌گیری), 75 (اجازه عرضه، تأیید، گواهی، نرم‌افزار), 49 (مدل پایه).

| Concept | Write | Never / remark |
|---|---|---|
| ultra-high field | «میدان بسیار قوی (۷ تسلا و بیشتر)»; the number is said at first use | «میدان‌فوق‌بالا» (title of 77); matches «میدان ضعیف» |
| research machine at 9.4 to 11.7 T | «دستگاه پژوهشی ۱۱٫۷ تسلا» | «سامانه مرزی» |
| roadmap | «مسیر پژوهش»؛ «گام‌های بعدی» | «نقشه راه»: in more than 40 chapters it is the plan of a derivation |
| foundation model | «مدل پایه» | «مدل بنیادی». 72 uses «مدل پایه» for its basic models: there «مدل ساده» |
| pre-training; fine-tuning | «آموزش آغازین»؛ «آموزش تکمیلی» | «پیش‌آموزش»، «تنظیم دقیق» (تنظیم = adjustment) |
| label | «جواب درست هر تصویر»؛ «مرز مرجع» | «برچسب» (label of raw data, 43) |
| adaptive software | «نرم‌افزاری که پس از فروش تغییر می‌کند» | «سازگارشونده» |
| head-only gradient coil | «سیم‌پیچ گرادیان ویژه سر» | «اینسرت سرتنها» |
| portable; low field | «دستگاه قابل‌حمل»؛ «میدان ضعیف» | «میدان پایین» for the field |
| preprint; review; prototype; product | «پیش‌چاپ»؛ «مقاله مروری»؛ «نمونه آزمایشی»؛ «محصول» | one for another; «نمونه اولیه» beside samples of the signal |
| shown once; shown in patients; in routine use | «یک بار گزارش شده»؛ «در مطالعه با بیمار آزموده شده»؛ «در کار روزانه بیمارستان به کار می‌رود» | «ثابت شده»، «امکان‌پذیر است» for all three |
| forecast | «انتظار می‌رود، اگر …», with who says so and when | «خواهد شد» |

## Print (printed page)

- p. 8: ends with «این حجم است:», the formula is on p. 9. p. 24: ends with a colon, equation 49.9 on p. 25. p. 32: ends with «با معادله 49.2:», the formula on p. 33.
- p. 9/10: the problem of the sphere on p. 9, its guess box on p. 10. p. 19/20: the paragraph on five stacks is cut in the middle.
- p. 15: a sixth of the page is empty and the table announced as «چنین می‌دهد» stands on p. 16. p. 21: the same; figure and table on p. 22. p. 41: half empty (page break before the model answer, intended).
- p. 16, table 49.4: headers of four lines («ژل 22.6 mL: / خطای / میانگین / (درصد)») → «ژل بزرگ (درصد)», «ژل کوچک (درصد)», volumes in the caption. Same remedy for table 49.7, p. 22 (four lines).
- p. 31, table 49.12: citations break inside the cells («Isensee et al. / 2021)») → one line of sources below the table.
- p. 30 and p. 32: the citations «(Wittens et / al. 2021)» and «(University Hospital / Basel 2026)» are torn over two lines and read in swapped order. Put a Persian word before the citation or move it to the end of a shorter sentence.
- p. 31, second bullet: «۰٫۰۶۴ تسلا» beside «۴۷ تا ۸۸ میلی‌تسلا»: one unit.
- p. 35: the answers are one dense block with «(۱) … (۲) …» inside lines; formulas `$\sqrt{6-2}=2$` and `$(4/1.5)^2$` push the lines apart.
- p. 46: one reference alone on the last page.
- Signs, digits, brackets, names under the pictures and their order from the right: no fault found. `?@sec-…` is expected in a draft.

## NEW recurring faults for all writers

- "Only one thing changed" in the opening also denies the change that the bold question asks about: say in WHAT only one thing changed (the method).
- A heading «X کمتر، Y بیشتر» names the quantity: less scatter of the pixels is not less scatter of the result.
- A limit for pairs without change is not "a difference that is real with 95 per cent".
- An experiment planned with the limit EQUAL to the wanted change finds it only half of the time; test every answer «چند اسکن؟» against this.
- Two trained networks are compared only if the number of training pictures and of steps is equal, or the difference is printed.
- The bar $\pm L$ in a figure is $2L$ wide: the caption says "on each side".
- A caption with "the less X, the more Y" is tested on EVERY point of the figure, also the open one.
- A true value of the story that is printed early must not equal the reported number by chance without a sentence.
- "The eye agrees" is not written about an outline that was simulated.
- An assumption table of a studio must not contradict the result of the lessons before it, or it says that it does.
- «پس از N درصد، …» reads "after N per cent": «بنابراین از این N درصد …».
- One name for one limit: coefficient, detectable change and repeat limit are joined in one sentence.

## For `picture-words.yml`

- `جواب را رو می‌کند` → جواب را می‌گوید
- `(?:ژل|جسم) (?:کوچک )?(?:بیشتر )?آسیب دید` → خطای حجم … بزرگ‌تر شد
- `شاخص شکل را نمی‌بیند` → شاخص به شکل مرز وابسته نیست
- `گره را باز نکرد` → پرسش را جواب نداد
- trap `نه همیشه\.` → همیشه چنین نیست
- trap `تصویر ریزشده` → تصویر با پیکسل ریزتر
- trap `پس از [۰-۹٫]+ درصد،` → بنابراین از این … درصد

## Not checked

- The sources (no web): every «گزارش شد» of l, the CLAIM list, the 5 to 15 per cent of the review.
- The programs were read, not run. Not found in `expected/`: the source of «برش‌های دو انتها گاهی شمرده می‌شوند».
- The probabilities in W4 and S3 are my own short calculation (normal scatter, 20 degrees of freedom).
- The web edition. The new word patterns were not run on the whole book.
