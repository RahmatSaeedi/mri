# Chapter 5: review of the Persian editor

**Counts:** WRONG 11, MISLEADING 25, UNCLEAR 16, WISH 6 (58 rows); glossary 12 rows; print 6 rows.
Files are named by their letter: `a` = `chapters/05/_05-a-statement.qmd`, …, `z` = `_05-z-closing.qmd`, `0` = `chapters/05-differential-equations-numerics.qmd`; the number is the line. «p. 15» is the printed page number.

## «هادی»: how to write it

One real violation: b:46 (W1). All other uses in the text are the person, and the conductor is «رسانا» (h:74, z:245). Rule for this chapter: the coil is «سیم‌پیچ گرادیان» or, inside a lesson, «سیم‌پیچ»; to say whose it is, use a verb: «سیم‌پیچی که هادی بررسی می‌کند». «پرسش هادی», «پاسخ هادی» and «هادی می‌خواهد» are safe.

## WRONG

**W1** b:46. Now: «برای سیم‌پیچ هادی $\tau=\dots$». Reads "for the conducting coil". Corrected: «$\tau$ همان **ثابت زمانی** فصل ۱ است. برای سیم‌پیچ گرادیان، $\tau=200/0.5=400\ \mathrm{s}$ است.»

**W2** g:48. Now: «**پایدار یعنی دقیق نیست**». It says "stable means: not accurate", in bold. Corrected: «همچنین **پایدار بودن به معنای دقیق بودن نیست**.»

**W3** j:19. Now: «دو همسایه، $e^{iK\Delta x}$ و $e^{-iK\Delta x}$ برابر $u_j$ هستند». Reads "both neighbours are equal to $u_j$"; then $\delta u_j$ would be zero. Corrected: «مقدار دو همسایه برابر است با حاصل‌ضرب $u_j$ در $e^{iK\Delta x}$ و در $e^{-iK\Delta x}$. پس $\delta u_j=(2\cos K\Delta x-2)\,u_j$.»

**W4** b:69 (table). Now: «مغناطش در تعادل با محیط». Magnetization in equilibrium does not change, so it has no time constant to show. Corrected: «مغناطش در راه بازگشت به تعادل (@sec-ch12)»

**W5** g:3. Now: «حسگر سبک است و در نیم ثانیه به دمای سیم‌پیچ می‌رسد». 0.5 s is the time constant (g:12, z:225); after it 37 per cent of the difference is left. Corrected: «حسگر سبک است و با ثابت زمانی نیم ثانیه به دمای سیم‌پیچ نزدیک می‌شود. هادی می‌خواهد دما را برای نیم ساعت حساب کند و …»

**W6** g:20 (heading). Now: «هر حالت، یک آهنگ». A state (g:24: «هر حالت آغازین جمع سهم‌هایی …») has many rates; it is the mode that has one. Corrected: «هر مد، یک آهنگ»

**W7** c:58. Now: «هر دو سوی جدول بد است … میراگر بسیار قوی اجازه نمی‌دهد سکو به جای خود بازگردد». It does return, slowly (the table: 1.23 s). Corrected: «هم میرایی بسیار ضعیف و هم میرایی بسیار قوی، زمان نشست را بلند می‌کند. با میراگر ضعیف، نوسان مدتی دراز ادامه می‌یابد. با میراگر بسیار قوی، سکو نوسان نمی‌کند، ولی بسیار آهسته به حالت تعادل بازمی‌گردد. بهترین مقدار …»

**W8** f:38. Now: «مرز ناپایداری $\lvert1-h/\tau\rvert=1$ است، یعنی: $h\le2\tau$». An equality does not mean an inequality. Corrected: «شرط پایداری $\lvert1-h/\tau\rvert\le1$ است، یعنی:»

**W9** k:39. Now: «وگرنه برنامه از همسایه‌ای که اثرش رسیده خبر ندارد». The program does use the neighbour; what it misses is the points beyond it. «خبر ندارد» is also a picture. Corrected: «مرز معادله موج معنای روشنی دارد. اگر موج در یک گام بیش از یک خانه شبکه پیش برود، مقدار تازه هر نقطه به نقطه‌هایی دورتر از همسایه‌هایش هم بستگی پیدا می‌کند، ولی روش صریح فقط مقدار همسایه‌ها را به کار می‌برد.»

**W10** a:42. Two faults. (1) The definition excludes the constant term $P$, so @eq-ch05-balance itself would not be linear. (2) «توان چهارم دما»: $u$ is the rise; the law has the absolute temperature (z:35 has it right). Corrected: «… معادله‌ای است که در آن تابع ناشناخته و مشتق‌هایش فقط در ضریب‌هایی ضرب و با هم جمع شده باشند. جمله‌ای که به تابع ناشناخته بستگی ندارد، مانند $P$، نیز مجاز است. ضریب‌ها ممکن است به زمان بستگی داشته باشند، ولی نه به خود تابع. اگر سیم‌پیچ داغ با تابش سرد شود، جمله‌ای با توان چهارم دمای مطلق وارد معادله می‌شود و معادله دیگر خطی نیست.»

**W11** d:72. Now: «ورق پلاستیکی با شکل واقعی خود چنین فرمولی ندارد». The plate of this chapter has one: h:70 and @eq-ch05-series. Corrected: «تا اینجا جواب هر معادله را با یک فرمول نوشتیم. برای بیشتر معادله‌های کار واقعی چنین فرمولی نداریم، و برای ورق پلاستیکی هم فرمول فقط در ساده‌ترین حالت به دست می‌آید. بدون فرمول چه کنیم؟»

## MISLEADING

**M1** a:31, i:65, i:74, `ch05-grid.tex` 12, `ch05-stiff.tex` 5 and 10. Now: «دمای پایای ۴۰ کلوین»، «دمای محل حسگر به ۱ کلوین می‌رسد»، axis «دمای حسگر (K)». Read alone these are temperatures near absolute zero. Corrected: a:31 «… به افزایش دمای پایای ۴۰ کلوین نزدیک می‌شوند»; i:65 «زمانی را می‌خوانیم که افزایش دمای محل حسگر به ۱ کلوین می‌رسد»; axes «افزایش دمای حسگر ($\mathrm{K}$)». Add to 0:28: «عددهایی که برای $u$ با «درجه» یا «کلوین» می‌آید، افزایش دما نسبت به دمای اتاق است، نه خود دما.»

**M2** e:37. Now: «… از مرتبه چهار، چهار شیب در آغاز، دو بار در وسط، و در پایان گام حساب می‌کند». Reads "four slopes at the start". Corrected: «**روش رونگه–کوتا** ([Runge–Kutta method]{.ltr}) از مرتبه چهار، در هر گام چهار شیب حساب می‌کند: یکی در آغاز، دو تا در وسط و یکی در پایان گام. سپس …»

**M3** e:27. Now: «در گام ۲ اثر خطای هر گام بر گام‌های بعدی را کنار گذاشتیم». Two meanings of «گام» in one sentence, and the omission is in item 3 (the sum), not item 2. Corrected: «هنگام جمع کردن خطاها در بند ۳، اثر خطای هر گام بر گام‌های بعدی را کنار گذاشتیم.» The same double use: 0:24 («پاسخ به چهار گام نیاز دارد … گام سوم»), k:43, m:3, m:42, z:98, z:137, z:151. In this chapter keep «گام» for the time step; elsewhere «مرحله» or «بند». («گام شما» as the fixed title of an exercise may stay.)

**M4** f:19 (heading). Now: «چرا روش اویلر حرکت تقدیمی را بزرگ می‌کند». A motion is not enlarged; the length of the vector is. Corrected: «چرا روش اویلر اندازه مغناطش را در حرکت تقدیمی زیاد می‌کند»

**M5** f:23 (caption). Now: «نقطه سیاه، چرخش سمت راست است». Reads "clockwise rotation". Corrected: «نقطه سیاه، مقدار $h\lambda$ برای بردار چرخان نمودار سمت راست را نشان می‌دهد؛ این نقطه بیرون از ناحیه روش اویلر و درون ناحیه روش رونگه–کوتای مرتبه چهار است.»

**M6** f:21. Now: «طول تازه طبق قضیه فیثاغورس $\sqrt{1+(\omega h)^2}$ برابر طول پیشین است». «برابر» beside a symbol: "is equal to the previous length". Corrected: «طبق قضیه فیثاغورس، هر گام طول بردار را در $\sqrt{1+(\omega h)^2}$ ضرب می‌کند. این ضریب به ازای **هر** گام ناصفر از ۱ بزرگ‌تر است.»

**M7** f:44. Now: «دماهای زهره همین نشانه را داشت: کنار نقطه‌ای با ۷۸۲ درجه زیر دمای آغازین، نقطه‌ای با ۹۵۲ درجه بالاتر از آن بود». «دماهای زهره» is Zohreh's own temperature; «آن» may be the first point. Corrected: «نتیجه برنامه زهره همین نشانه را داشت: در یک نقطه ۷۸۲ درجه زیر دمای آغازین، و در نقطه کناری ۹۵۲ درجه بالاتر از دمای آغازین.» In the same line «نوسان علامت» → «عوض شدن پی‌درپی علامت».

**M8** h:3. Now: «ورق را نصف می‌کنم تا تأخیر هم نصف شود». Reads "I cut the plate in two". Corrected: «ضخامت ورق را نصف می‌کنم تا تأخیر هم نصف شود.»

**M9** h:33. Now: «مشتق دوم، خمیدگی نمودار دماست … جایی که نمودار رو به بالا خم شده». A falling curve bent "upwards" can be read either way, and the sign decides the physics. Corrected: «مشتق دوم نشان می‌دهد شیب نمودار دما با مکان چگونه تغییر می‌کند. … جایی که مشتق دوم مثبت است، یعنی تقعر نمودار رو به بالاست، گرمای ورودی از گرمای خروجی بیشتر است و دما بالا می‌رود. جایی که مشتق دوم منفی است، دما پایین می‌آید. پس دیفیوژن اختلاف‌ها را هموار می‌کند، و هر چه اندازه مشتق دوم بزرگ‌تر باشد، سریع‌تر (@fig-ch05-profiles).»

**M10** h:74. Now: «نام «دیفیوژن» از همین حرکت مولکولی گرفته شده است». The word is older than the molecular explanation (Latin *diffundere*, "pour out"), as far as I know; the chapter gives no source. Delete the sentence. Also «اختلاف غلظت و مغناطش را» → «اختلاف غلظت و اختلاف مغناطش میان نقطه‌ها را»; «با همین معادله پیش می‌رود» → «طبق همین معادله نفوذ می‌کند».

**M11** m:40. Now: «با کوتاه کردن گام، ناپایداری عددی ناپدید می‌شود». Lesson 6 has just shown a case where it never does (Euler, pure rotation). Corrected: «این رشد پدیده‌ای فیزیکی است، نه خطای روش عددی. در این معادله، ناپایداری عددی با کوتاه کردن گام ناپدید می‌شود، ولی رشد فیزیکی می‌ماند.»

**M12** z:63. Now: «روش اویلر صریح با مشکل سختی روبه‌روست یا نه». Reads "faces a difficult problem". Corrected: «در هر مورد بگویید معادله برای روش اویلر صریح سخت ([stiff]{.ltr}) است یا نه، و چرا.» Same word at g:34: «سختی اهمیتی ندارد. سختی هنگامی آزار می‌دهد که …» → «سخت بودن معادله محدودیت تازه‌ای نمی‌سازد. این ویژگی هنگامی مهم است که پدیده‌ای آهسته را در مدتی بلند بخواهیم.»; and g:26 «سخت‌ترین شرط» → «محدودکننده‌ترین شرط».

**M13** z:47. Now: «جرم روی سکوی زهره دو برابر می‌شود». The answer ($1/\sqrt2$) needs the total mass; the platform has its own. Corrected: «جرم کل سکو و دستگاه دو برابر می‌شود، ولی فنر و میراگر همان‌اند.»

**M14** z:22. Now: «آیا با نصف کردن گام، عدد به همان نسبتی تغییر می‌کند که مرتبه روش می‌گوید؟». The order speaks of the error, not of the number. Corrected: «آیا با هر بار نصف کردن گام، اختلاف دو نتیجه پی‌درپی به همان نسبتی کوچک می‌شود که از مرتبه روش انتظار داریم؟»

**M15** d:62 (key idea). Now: «دامنه آن نزدیک بسامد طبیعی بزرگ می‌شود». Only for weak damping; z:161 says there is no peak for $\zeta\ge1/\sqrt2$. Corrected: «در سامانه خطی میرا، نوسان پایا بسامد نیرو را دارد. اگر نسبت میرایی کوچک باشد، دامنه نزدیک بسامد طبیعی بیشینه می‌شود. در خود بسامد طبیعی، دامنه برابر است با $1/(2\zeta)$ ضرب در جابه‌جایی ایستا.»

**M16** d:32–34. Now: «نیروی آهسته / نیروی تند»، «فنر، نیرو را دنبال می‌کند»، «جرم فرصت حرکت ندارد»، «فنر و جرم یکدیگر را خنثی می‌کنند». A force is not slow; springs and masses do not cancel, terms do. Corrected:
«- **بسامد نیرو بسیار کمتر از بسامد طبیعی، $x\ll1$.** کسر تقریباً ۱ است. جابه‌جایی در هر لحظه تقریباً همان نیرو تقسیم بر سختی فنر است.
- **بسامد نیرو بسیار بیشتر از بسامد طبیعی، $x\gg1$.** کسر تقریباً $1/x^2$ است. نیرو پیش از آنکه جرم جابه‌جایی زیادی پیدا کند، جهت خود را عوض می‌کند. در ۵۰ هرتز، …
- **$x=1$، تشدید.** جمله $1-x^2$ صفر می‌شود: نیروی فنر و حاصل‌ضرب جرم در شتاب یکدیگر را حذف می‌کنند و فقط میراگر دامنه را محدود می‌کند. کسر $1/(2\zeta)$ می‌شود.»

**M17** a:51 (key idea). Now: «معادله دیفرانسیل آهنگ تغییر یک کمیت را به مقدار کنونی آن مربوط می‌کند». True for order one only; a:41 has just named order two. Corrected: «معادله دیفرانسیل رابطه‌ای میان یک تابع ناشناخته و مشتق‌های آن است. در معادله مرتبه یک، مقدار کنونی کمیت آهنگ تغییر آن را تعیین می‌کند؛ معادله همراه با شرط آغازین، مقدار کمیت را در لحظه‌های بعد می‌دهد.»

**M18** a:3. Now: «هر سه درباره **تغییر** آن‌اند». 20 W and 0.5 W per degree are not statements about a change of temperature. Corrected: «ولی هیچ‌کدام نمی‌گوید دما در یک لحظه معین چقدر است. با هم فقط می‌گویند دما با چه آهنگی **تغییر** می‌کند.»

**M19** b:3. Now: «دو تابع که مقدار آغازین یکسان و قانون تغییر یکسان دارند، در همه جا برابرند. اکنون آن را ثابت می‌کنیم». The proof covers $dw/dt=\lambda w$ only; the variable is time, not place. Corrected: «در فصل ۲ یک نتیجه را بدون اثبات پذیرفتیم: اگر دو تابع مقدار آغازین یکسان داشته باشند و هر دو در معادله $dw/dt=\lambda w$ با یک $\lambda$ صدق کنند، همیشه برابرند.» And b:31: «پس رابطه اویلر … کامل شد» → «پس اثبات رابطه اویلر، که در فصل ۲ به همین نتیجه نیاز داشت، کامل شد.»

**M20** b:52. Now: «سیم‌پیچ دو برابر گرم می‌شود، ولی در همان مدت». Not a defined statement. Corrected: «پس اگر هادی توان را دو برابر کند، افزایش دمای پایانی دو برابر می‌شود، ولی زمان رسیدن به نصف آن، یا به هر کسر دیگری از آن، تغییر نمی‌کند.»

**M21** k:23. Now: «اگر دما ثابت نباشد، گرم‌ترین نقطه روی مرز است». In a steady state the temperature IS constant (in time). Corrected: «پس اگر دما در همه نقطه‌ها یکسان نباشد، گرم‌ترین نقطه روی مرز است». Same at k:59: «مگر آنکه در همه نقطه‌ها یکسان باشد»; and «میدان مغناطیسی ثابت» → «میدان مغناطیسی‌ای که با زمان تغییر نمی‌کند».

**M22** i:67, j:40, z:79. Now: «زمان افزایش ۱ کلوین». Reads "the time during which 1 K is gained". Corrected: «زمان رسیدن به افزایش ۱ کلوین ($\mathrm{s}$)»

**M23** g:30. Now: «حسگر پس از ۶۳ ثانیه ۲۱ درجه و پس از ۱۰۵ ثانیه ۶۹۹ درجه نشان می‌دهد». The program gives these numbers, not the sensor. Corrected: «برنامه برای حسگر پس از ۶۳ ثانیه افزایش ۲۱ درجه و پس از ۱۰۵ ثانیه افزایش ۶۹۹ درجه می‌دهد، در حالی که …»

**M24** g:46. Now: «این روش برای هر آهنگ میرا و با هر گامی پایدار است». A rate is not damped. Corrected: «پس این روش برای هر $\lambda$ با بخش حقیقی منفی، با هر گامی پایدار است.»

**M25** `ch05-map.tex` 5 and `ch05-setup.tex` 10. Now: «حسگر … یک درجه بالا می‌رود؟» (the sensor moves up) and the line «ناگهان ۲۰°C» (a temperature, not a step). Corrected: «حسگر چند ثانیه پس از گرم شدن سیم‌پیچ، یک درجه افزایش نشان می‌دهد؟»؛ «سیم‌پیچ گرادیان\\ناگهان ۲۰ درجه\\گرم‌تر می‌شود». In 0:7 «این عدد از صفر مطلق هم پایین‌تر است» → «چنین دمایی از صفر مطلق هم پایین‌تر است» (782 itself is a difference).

## UNCLEAR

**U1** b:13 and everywhere. «آهنگ» is the name of $\lambda$ and also the head of «آهنگ تغییر» ($du/dt$). Say it once, b:13: «عدد ثابت $\lambda$ را **آهنگ** می‌نامیم. آن را با «آهنگ تغییر»، یعنی خود $dw/dt$، اشتباه نگیرید: $\lambda$ نسبت آهنگ تغییر به مقدار کمیت است.» Then z:35: «آهنگ خطی چند درصد کمتر از آهنگ واقعی است» → «آهنگ سرد شدن در معادله خطی چند درصد کمتر از آهنگ سرد شدن واقعی است»; the same in z:110.

**U2** a:41, a:43. «**مرتبه:** بالاترین مشتقی که در معادله هست» (the order is a number); «چنین معادله‌ای» has no equation before it. Corrected: «**مرتبه:** مرتبه بالاترین مشتقی که در معادله هست.»؛ «**تعداد متغیرها:** دمای سیم‌پیچ فقط به زمان بستگی دارد. معادله‌ای را که تابع ناشناخته آن فقط یک متغیر دارد، **معادله دیفرانسیل معمولی** (…) می‌نامند.»

**U3** a:47. «گرما درون جسم بسیار سریع‌تر از سطح آن جابه‌جا شود»: faster than the surface moves? Corrected: «این فرض وقتی خوب است که گرما درون جسم بسیار آسان‌تر جابه‌جا شود تا از سطح جسم به هوا.»

**U4** g:1 (heading), g:44, g:59. «چند معادله با هم» is not what a reader looks up; and «اویلر ضمنی», used in the whole of lesson j, is never introduced (g:59 even has «روش ضمنی اویلر»). Corrected: heading «دستگاه معادله‌های دیفرانسیل و معادله سخت»; g:44 «این **روش اویلر ضمنی** است. روشی را که در آن شیب به مقدار ناشناخته پایان گام بستگی دارد، **روش ضمنی** ([implicit method]{.ltr}) می‌نامند. روش‌های درس پنجم همه صریح بودند.»; g:59 «در روش اویلر ضمنی، …».

**U5** e:56, e:62. «خطا به $1/2^p$ می‌رسد» (of what?); «اختلاف‌ها باید به نسبت $2^p$ کوچک شوند». Corrected: «در روشی از مرتبه $p$، با نصف کردن گام، خطا به $1/2^p$ مقدار پیشین می‌رسد.»؛ «هر اختلاف باید تقریباً $1/2^p$ اختلاف پیشین باشد.» Same: g:48 «به دو میلیونیم می‌رسد» → «به دو میلیونیم مقدار آغازین می‌رسد»; i:76 «به یک‌چهارم می‌رسند» → «هر تفاوت تقریباً یک‌چهارم تفاوت پیشین است».

**U6** i:45. «دیگر میانگین نیست» has no subject. Corrected: «ضریب نخست $1-2r=-1.2$ است. پس دمای تازه دیگر میانگین وزن‌دار دماهای پیشین نیست و ممکن است از همه آن‌ها بیشتر یا کمتر شود.»

**U7** i:49. «@eq-ch05-second برابر $-4/\Delta x^2$ ضرب در $u_j$ است»: an equation is not equal to a number. Corrected: «برای این موج، سمت راست @eq-ch05-second برابر است با حاصل‌ضرب $-4/\Delta x^2$ در $u_j$.»

**U8** i:61. «محاسبه هشت برابر گران می‌شود: دو برابر نقطه و چهار برابر گام». "Four times the step" is the opposite of what is meant. Corrected: «اگر ضخامت لایه‌ها نصف شود، بلندترین گام مجاز به یک‌چهارم می‌رسد. پس حجم محاسبه هشت برابر می‌شود: تعداد نقطه‌ها دو برابر و تعداد گام‌ها چهار برابر.»

**U9** i:17, i:21. «به جای مشتق، تفاضل نقطه‌های همسایه را می‌گذاریم» (points are not subtracted); «این شماره توان نیست» (the exponent is «نما»). Corrected: «به جای هر مشتق، ترکیبی از مقدارهای نقطه‌های همسایه، تقسیم بر توانی از فاصله آن‌ها، می‌گذاریم.»؛ «شماره گام را بالای $u$ می‌نویسیم؛ این شماره نما نیست:»

**U10** Headings that do not name their subject: i:63 «آیا عدد را می‌توان باور کرد» → «آزمون درستی نتیجه با ریزتر کردن شبکه»; j:5 «سه جا برای شیب» (there are two places and a mean) → «شیب در آغاز گام، در پایان گام، یا میانگین هر دو»; e:19 «خطا با گام چگونه کم می‌شود» → «رابطه خطا با طول گام»; m:26 «سیم‌پیچی که با گرم شدن گرم‌تر می‌شود» → «دمای پایانی سیم‌پیچ وقتی مقاومت مس با دما زیاد می‌شود».

**U11** j:30, j:34, j:36. «موج‌های تند»: fast-moving? «چنین جهشی همه موج‌های ریز را دارد». Corrected: j:30 «برای $\lvert\lambda\rvert\Delta t$ کوچک، کرنک–نیکلسون دقیق‌ترین است؛ برای موج‌هایی که سریع واپاشی می‌کنند، ضریب آن به $-1$ نزدیک می‌شود.»; j:34 «برای موج‌هایی که سریع واپاشی می‌کنند»; j:36 «سیم‌پیچ ناگهان گرم می‌شود، و چنین جهشی جمع موج‌هایی با طول موج‌های گوناگون است، تا کوتاه‌ترین طول موجی که شبکه می‌پذیرد.»

**U12** k:3, k:19. A rod has faces; the section has sides. «چهار نسخه چرخانده این میله را با هم جمع کنید» adds rods. Corrected: k:3 «یک وجه جانبی میله‌ای فلزی با مقطع مربع را در ۱۰۰ درجه و سه وجه جانبی دیگر را در صفر درجه نگه می‌داریم …»; k:19 «این مسئله را چهار بار در نظر بگیرید، هر بار با ۹۰ درجه چرخش بیشتر، و چهار توزیع دما را با هم جمع کنید. چون معادله خطی است، جمع آن‌ها هم جواب است. در این جمع هر چهار ضلع ۱۰۰ درجه‌اند، پس دما همه جا ۱۰۰ درجه است. سهم هر یک از چهار توزیع در مرکز یکسان است، پس دمای مرکز ۲۵ درجه است.»

**U13** k:7, k:31. «زمان هم نیست» ("nor is it time"); the column «چه می‌کند» holds nouns. Corrected: «زمان هم در معادله نیست، پس به شرط آغازین نیاز نداریم.»; header «پدیده», cells «حالت پایا»، «هموار شدن اختلاف‌ها»، «انتشار با سرعت $c$»; last cell of the first row «بدون گام زمانی».

**U14** h:44. «شرط سوم به دست می‌آید … در همه حل‌گرهای @sec-ch28 هست». Third after which? Corrected: «اگر اتلاف به هوا را به حساب بیاوریم، نوع سومی از شرط مرزی به دست می‌آید: شار با اختلاف دمای سطح و هوا متناسب است. همه حل‌گرهایی که در @sec-ch28 به کار می‌بریم این سه نوع شرط را می‌پذیرند.»

**U15** z:215. «و در دو و سه بعد، مثلث و چهاروجهی» has no verb, and the equality with @eq-ch05-second is not exact. Corrected: «اگر بازه‌ها برابر باشند، همان معادله‌ای به دست می‌آید که @eq-ch05-second برای $u''=0$ می‌دهد. برتری روش اجزای محدود این است که طول بازه‌ها می‌تواند نابرابر باشد. در دو بعد به جای بازه مثلث، و در سه بعد چهاروجهی به کار می‌رود.»

**U16** b:75 against z:130–137. $s$ is "seconds ago" in the lesson and "the instant of the input" in the derivation. Corrected, b:75: «اثر ورودی لحظه $s$ بر دمای لحظه $t$ در $e^{-(t-s)/\tau}$ ضرب می‌شود.»

## WISH

**V1** c:26. «عددی بدون یکاست که قدرت میراگر را می‌سنجد» («قدرت» is also power). → «عددی بدون یکاست: نسبت ضریب میرایی $b$ به مقدار بحرانی آن.» And c:12 «با سرعت مخالفت می‌کند» → «در خلاف جهت سرعت است».

**V2** c:46, c:48. Settling time is «زمان نشست» 9 times in the other chapters; only here «زمان آرام گرفتن». → header «زمان نشست ($\mathrm{s}$)», c:46: «جدول زیر **زمان نشست** ([settling time]{.ltr}) را نشان می‌دهد: زمانی که پس از آن …».

**V3** c:46. «بسامد طبیعی» was defined as $\omega_0$ in rad/s and is now 5 Hz. → «$\omega_0=\dots=31.6\ \mathrm{rad/s}$، یعنی $\omega_0/2\pi$ حدود ۵ هرتز است.»

**V4** e:13. «شیب **آغاز** گام را ثابت بگیر» is the only singular imperative. → «ثابت بگیرید». e:52 «معادله‌های هموار» → «معادله‌هایی که جواب هموار دارند».

**V5** z:79. «حل @eq-ch05-ftcs را برای ورق با ۱۰ لایه بنویسید» → «برنامه‌ای بنویسید که @eq-ch05-ftcs را برای ورق با ۱۰ لایه حل کند.» z:239 «ورق سه بار حساب شد» → «دمای ورق از سه راه حساب شد».

**V6** z:137. «ضرب‌کننده گام نخست» has a textbook name: «**عامل انتگرال‌ساز** $e^{\int p\,dt}$ است». b:100 «ولی فنر چنین نیست» (a spring is not a quantity) → «ولی جابه‌جایی جسمی که به فنر بسته شده، چنین نیست».

## Glossary (rows with first_chapter 5)

The words are those of Persian textbooks as I know them; «معادله سخت», «روش صریح», «روش ضمنی», «تفاضل محدود» and «اجزای محدود» are all usual. Changes:

| Row | Problem | Corrected |
|---|---|---|
| linear differential equation | excludes the input term (W10) | «معادله‌ای که در آن تابع ناشناخته و مشتق‌هایش فقط در ضریب‌هایی مستقل از خود تابع ضرب و با هم جمع می‌شوند؛ جمله مستقل از تابع نیز مجاز است.» |
| characteristic equation | «نرخ» against «آهنگ» of the chapter | «معادله‌ای جبری که ریشه‌هایش آهنگ‌های نمایی جواب یک معادله دیفرانسیل خطی با ضریب ثابت را می‌دهند.» |
| partial differential equation | does not mention what makes it partial | «معادله‌ای میان تابعی از چند متغیر و مشتق‌های جزئی آن.» |
| numerical stability | a growing true solution also grows numerically | «بی‌کران نشدن جواب عددی با افزایش تعداد گام‌ها، وقتی جواب واقعی رشد نمی‌کند.» |
| order of accuracy | a noun phrase that needs decoding | «عدد $p$، وقتی خطای کل برای گام‌های کوچک با توان $p$ طول گام متناسب است.» (written without dollar signs if the tool needs it) |
| finite difference method | «با … با» | «حل عددی معادله دیفرانسیل با گذاشتن تفاضل مقدارهای شبکه به جای مشتق‌ها.» |
| boundary / initial condition | fine; four older files still have «شرط اولیه» (6 uses) | «شرط آغازین» everywhere |
| **steady state** (Ch 12) | clash: the row speaks only of magnetization before each pulse; a:27 uses the term in bold for $du/dt=0$ | «حالتی که کمیت‌ها در آن با زمان تغییر نمی‌کنند؛ در توالی پالس، حالتی که مغناطش پیش از هر پالس با مقدار پیش از پالس قبلی برابر است.»; first_chapter 5 |
| **overshoot** (Ch 4) | «کنار یک جهش»; here it is crossing the equilibrium after release | «گذشتن پاسخ از مقدار نهایی، پیش از آرام گرفتن روی آن؛ در تصویر، کنار یک جهش.» |
| **electrical conductivity** (Ch 8) | the row has «رسانایی الکتریکی»; h:74 and z:71 have «رسانندگی الکتریکی», as do four other files; h:9 has «رسانندگی گرمایی» (27 uses in the book) | one rule for the coordinator. My proposal: «رسانندگی» for both quantities, «رسانایی» for conductance. Until then h:74 and z:71 must follow the row |
| diffusion coefficient (Ch 12) | defined by moving molecules; here $D=\kappa/\rho c$ | add a row: thermal diffusivity = «ضریب دیفیوژن گرما», «رسانندگی گرمایی تقسیم بر حاصل‌ضرب چگالی و گرمای ویژه». In h:29 give the name readers will meet elsewhere: «برای گرما آن را «معادله گرما» هم می‌نامند.» |
| missing | bold or used as terms, no row | mode «مد»؛ underdamped «کم‌میرا»؛ overdamped «بیش‌میرا»؛ damper «میراگر»؛ settling time «زمان نشست»؛ implicit Euler method «روش اویلر ضمنی»؛ Poisson's equation «معادله پواسون»؛ von Neumann stability analysis «تحلیل پایداری فون نویمان» (the glossary writes «فون‌نویمان» in the entropy row: one spelling) |

## Print

- **P1** p. 48, @tbl-ch05-data: in the row of the platform the value cell runs up to the source cell («فرض آموزشی ۵۰ کیلوگرم؛ ۵۰ کیلونیوتن بر»). Give the second column more width.
- **P2** p. 41, @tbl-ch05-summary: the first formula almost touches «خطی، ضریب ثابت»; the table breaks after two rows. Also the column «شرط» holds things that are not conditions («مرتبه یک»، «زمان متناسب با $L^2/D$»): header «شرط یا توضیح».
- **P3** p. 37, @tbl-ch05-implicit: the header «روش، گام ۱۰ ثانیه، $\Delta x=0.25$» is not the name of a column. Header «روش»; put the step and $\Delta x$ into the caption.
- **P4** p. 16, `ch05-damping.tex` 22: «بخش حقیقی ریشه» stands far below the axis, under the drawing, and can be taken for its title. Place it at the end of the horizontal axis.
- **P5** p. 34, `ch05-grid.tex` 10 (right): the legend has only «20 s، 30 s، 40 s». Add to the caption: «در سه لحظه ۲۰، ۳۰ و ۴۰ ثانیه».
- **P6** p. 46, derivation 4, item 2: the built-up fractions inside the line touch the line above. Use `\tfrac` or a displayed formula.
- Signs, brackets and Persian–Latin order are otherwise correct on every page (7 to 49).

## New recurring faults for all writers

1. **A temperature RISE called a temperature.** «دمای پایای ۴۰ کلوین» is minus 233 °C. In a caption, axis or question write «افزایش دما».
2. **«گام» for the time step and for a stage of an argument** in one chapter. In chapters with numerical methods: «گام» only for the step; «مرحله»، «بند» otherwise.
3. **«X یعنی Y نیست»** reads "X means: not Y". Write «X به معنای Y نیست».
4. **«سخت» and «سختی»** beside «معادله سخت» (stiff) read as "difficult"; the stiffness of a spring is «سختی فنر» with its noun.
5. **The program gives a number, not the sensor or the coil:** «برنامه برای حسگر … می‌دهد».
6. **«دماهای زهره», «گام مریم»**: a person's name directly after a quantity makes it a property of the person. «نتیجه برنامه زهره».
7. **«هر گام فلان برابر $a$ می‌شود» with a negative or symbolic factor:** «در $-3.4$ ضرب می‌شود» (g:30, z:7).

## Nicknames for `outline/picture-words.yml`

«موج تند»، «موج ریز» = موجی که سریع واپاشی می‌کند / موج با طول موج کوتاه؛ «نیروی تند»، «نیروی آهسته» = نیرویی با بسامد بسیار بیشتر / کمتر از بسامد طبیعی؛ «جرم فرصت حرکت ندارد» = دامنه با $1/\omega^2$ متناسب است؛ «برنامه از همسایه خبر ندارد» = روش آن نقطه را به کار نمی‌برد؛ «خمیدگی نمودار» = مشتق دوم. «مد تند» is safe after g:24.
«تقلب کوچک» (e:56) and «زیگزاگ» (defined at i:49) may stay.

## Not checked

- Numbers were not recalculated, except the 782 and 952 degrees of the opening (both agree with my own run).
- M10: the history of the word «diffusion» is from my knowledge, not from an opened source.
- No printed Persian textbook was available; the verdict on the terms rests on my knowledge and on the use in this book.
- References to other chapters print as `?@sec-…`; sentences built around them (h:44, z:245) should be read once in the full book.
