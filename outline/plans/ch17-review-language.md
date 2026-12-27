# Chapter 17, review "language" (Persian editor)

**Counts:** 56 findings: 11 WRONG, 22 MISLEADING, 18 UNCLEAR, 5 WISH. Then the decisions on words, glossary, print faults, recurring faults, nicknames.
Files are `chapters/17/_17-X-*.qmd`, written `a:59` = lesson file a, line 59; `main` = `chapters/17-quantitative-advanced-mri.qmd`.
"Calc" = my own short calculation from numbers printed in the chapter.

## WRONG

**R1** h:44. Now: «اگر آستانه را بر تعداد آزمون‌ها تقسیم کنیم، احتمال حتی یک مثبت کاذب کمتر از ۵ درصد می‌شود». Problem: the only threshold in the paragraph is 0.001; divided by the number of tests it gives 0.1 %, not 5 %. The 5 % appears only if 0.05 is divided. «احتمال حتی یک» is also a translated phrase. Corrected:
«اگر آستانه هر وکسل را برابر با $0.05$ تقسیم بر تعداد آزمون‌ها بگیریم، احتمال اینکه در کل نقشه دست‌کم یک مثبت کاذب دیده شود حداکثر ۵ درصد است. ولی اثرهای ضعیف‌تر از دست می‌روند (@fig-ch17-tests).»

**R2** h:40. Now: «همبستگی دو تصویر همسایه ۰٫۴ باشد و با فاصله به صورت توانی کم شود». Problem: «توانی» is a power law ($1/n^p$). The printed factor $(1+0.4)/(1-0.4)$ holds for a geometric decrease. Corrected (split the sentence too):
«فرض کنید همبستگی دو تصویر همسایه ۰٫۴ باشد و با هر تصویر فاصله بیشتر، دوباره در ۰٫۴ ضرب شود: ۰٫۴، ۰٫۱۶، ۰٫۰۶. اگر بلوک‌ها بلند باشند، واریانس میانگین $(1+0.4)/(1-0.4)=2.3$ برابر می‌شود و $t$ به حدود ۳٫۶ می‌رسد.»

**R3** m:14; z:11. Now: «خطا با $f^2$ متناسب است، پس ۵ درصد خطای زاویه ۱۰ درصد خطای $T_1$ ساخت.» / row «خطای زاویه در روش دو زاویه | $T_1'\approx f^2T_1$». Problem: the reported $T_1$ is proportional to $f^2$; the error is proportional to $f^2-1$ (with $f=1$ the text gives an error of 100 %). Corrected: m:14 «$T_1$ گزارش‌شده با $f^2$ متناسب است. $1.05^2=1.10$، پس ۵ درصد خطای زاویه حدود ۱۰ درصد خطای $T_1$ می‌سازد. اگر زاویه واقعی از زاویه اسمی بزرگ‌تر باشد، $T_1$ گزارش‌شده نیز بزرگ‌تر از مقدار واقعی است.» z:11 «**$T_1$ گزارش‌شده در روش دو زاویه، وقتی زاویه واقعی $f$ برابر زاویه اسمی است**».

**R4** e:73. Now: «چرا برای تانسور شش راستا لازم است و نه سه یا نه؟» Problem: «نه» stands for "not" and then for nine: "and not three or not?". Corrected: «چرا تانسور دست‌کم شش راستا می‌خواهد؟ چرا سه راستا کافی نیست و ۹ راستا لازم نیست؟»

**R5** b:34. Now: «علامت مطلق در @eq-ch17-irfit». Problem: "the absolute sign", while the same line speaks of the sign of the magnetization. Corrected: «نماد قدر مطلق در @eq-ch17-irfit یادآوری می‌کند که تصویر اندازه، منفی بودن مغناطش را نشان نمی‌دهد. برای $T_I$ کوتاه، $M_z$ منفی است و در برازش باید علامت منفی بگیرد.»

**R6** a:54. Now: «در $T_2$ پالس‌ها نقشی نداشتند.» Problem: false: an echo time of 100 ms needs refocusing pulses, and their error acts on $T_2$. The lesson only assumed that they act alike on both echoes. Corrected: «برای $T_2$ فرض کردیم پالس‌ها در هر دو اکو اثر یکسان دارند. برای $T_1$ باید مغناطش طولی را با پالس تغییر دهیم، و هیچ پالسی کامل نیست.»

**R7** f:36. Now: «سرعت نمایش‌داده‌شده همیشه به اندازه دو برابر VENC جابه‌جا می‌شود.» Problem: false for a speed above 3 VENC, and m:26 rightly says "a multiple of 200". Corrected: «بیرون از بازه $-\mathrm{VENC}$ تا $+\mathrm{VENC}$، سرعت نمایش‌داده‌شده به اندازه مضربی از دو برابر VENC با سرعت واقعی اختلاف دارد. این همان آلیاسینگ است.»

**R8** g:14, z:98. Now: «نشان هم‌زمان با $T_1$ خون، یعنی ۱۶۵۰ میلی‌ثانیه در ۳ تسلا، از میان می‌رود.» Problem: read as "the label disappears at 1650 ms". Then nothing would be left at the reading after 1.8 s. Corrected: «در همین مدت، اختلاف مغناطش خون نشان‌دار با ثابت زمانی $T_{1b}$، یعنی $T_1$ خون، واپاشی می‌کند. این ثابت در ۳ تسلا حدود ۱۶۵۰ میلی‌ثانیه است.» z:98: «اختلاف مغناطش با ثابت زمانی $T_1$ خون واپاشی می‌کند و در نوفه گم می‌شود.»

**R9** i:18, z:106. Now: «پهنای پایه خط آب از خود متابولیت‌ها بزرگ‌تر است.» Problem: a width is compared with molecules; what matters is the height of the water line at the frequency of the metabolite. Corrected: «خط آب چنان بلند است که دنباله آن در بسامد متابولیت‌ها هنوز از خط خود آن‌ها بلندتر است.» z:106: «دنباله خط آب در بسامد متابولیت‌ها از خط آن‌ها بلندتر است و آن‌ها را می‌پوشاند.»

**R10** k:15, 18, 45, z:118. Now: «طول هر سیگنال را ۱ می‌کنیم». Problem: the length of a signal is its duration, and all the times of the chapter are «طول می‌کشد». Corrected: «هر سیگنال را بر ریشه دوم جمع مربع‌های عددهایش تقسیم می‌کنیم. پس از آن، اندازه بردار همه سیگنال‌ها ۱ است و چگالی پروتون و بهره گیرنده حذف می‌شوند.» Caption: «پس از یکسان کردن اندازه بردار سیگنال‌ها»؛ question: «چرا اندازه بردار سیگنال‌ها را پیش از مقایسه یکسان می‌کنند؟»

**R11** f:44. Now: «خطای دو تصویر با $\sqrt2$ جمع می‌شود.» Problem: nothing is added to $\sqrt2$. Corrected: «انحراف معیار فاز هر تصویر حدود $1/\mathrm{SNR}$ رادیان است. انحراف معیار اختلاف دو فاز مستقل $\sqrt2$ برابر آن است.»

## MISLEADING

**M1** main:1, a:22, a:42, z:5, glossary 796. «کمی» without tashdid. Now (key idea): «عدد کمی، پاسخ یک مدل است.» Problem: reads "a small number"; the title reads "a little MRI". The other chapters already write «کمّی». Corrected everywhere: «کمّی»؛ key idea: «عددی که MRI کمّی می‌دهد، پاسخ یک مدل است.» z:5 the same.

**M2** main:24, e:45, j:33, j:41, j:70, k:52 against j:21. The chapter defines تکرارپذیری as SAME machine, method and short time. But «گزارشی بنویسید که اندازه‌گیری را قابل تکرار کند»، «گزارشی که بتوان آن را تکرار کرد»، «توضیح مقاله برای تکرار کافی نیست»، «باید در مرکزهای دیگر تکرار شود» all mean ANOTHER hospital. The reader learns the two words the wrong way round. Corrected: main:24 «گزارشی بنویسید که بیمارستان دیگری بتواند اندازه‌گیری را بازتولید کند.» e:45 «… بدون وضعیت سر، قابل بازتولید نیست.» j:33 «برای بازتولید نتیجه کافی نیست» j:41 «گزارشی که نتیجه آن را بتوان بازتولید کرد» k:52 «باید در مرکزهای دیگر بازتولید شود». And in j:21 a small table, so that the difference is seen:

| | تکرارپذیری | بازتولیدپذیری |
|---|---|---|
| دستگاه و تیم | همان | دیگر |
| روش | همان | همان، یا پیاده‌سازی دیگری از آن |
| فاصله زمانی | کوتاه | آزاد |
| پرسش | آیا خودم دوباره همین عدد را می‌گیرم؟ | آیا دیگری هم همین عدد را می‌گیرد؟ |

**M3** h:52 (key idea). Now: «لکه رنگی یعنی تغییر کوچک اکسیژن خون در آن وکسل با برنامه کار هماهنگ بوده و از آستانه‌ای گذشته است.» Problem: contradicts the lesson: some coloured voxels are false positives, without any change of oxygen. Read alone it is a statement on a brain. Corrected: «لکه رنگی یعنی تغییر سیگنال آن وکسل‌ها با برنامه کار هم‌زمان بوده و از یک آستانه آماری بیشتر شده است. علت محتمل، تغییر اکسیژن خون است، ولی مثبت کاذب هم ممکن است. لکه، فعالیت عصبی را مستقیم نشان نمی‌دهد و نبودن لکه ثابت نمی‌کند که آن ناحیه فعال نیست.»

**M4** h:48. Now: «مثبت کاذب بسیار بیشتر از ۵ درصد می‌شود». Per cent of what: voxels, clusters or studies? Corrected: «احتمال دیدن دست‌کم یک گروه کاذب در یک نقشه بسیار بیشتر از ۵ درصدی است که آزمون ادعا می‌کند».

**M5** g:56, j:13 (coffee). A reader about to be examined can take «کافئین رگ‌های مغز را تنگ می‌کند … ۲۰ درصد کم کرد» as harm, or as advice to give up coffee or a medicine (j:48 lists «دارو»). Add after g:56: «این تغییر، نشانه بیماری یا آسیب نیست. این داستان درباره مقایسه دو عدد است و توصیه‌ای پیش از آزمایش نیست: هیچ‌کس نباید به سبب آن دارویی را قطع کند. دستور آمادگی را مرکز تصویربرداری می‌دهد.» j:48: «**وضعیت فرد:** ساعت، داروها و کافئین فقط ثبت می‌شوند؛ …»

**M6** j:33. Now: «تغییر ضریب ظاهری مغز را در یک فرد فقط وقتی واقعی می‌شمارد که از حدود ۸ درصد بیشتر باشد». Problem: this is the sentence a patient with a follow-up of a tumour will use: "9 % is real", "7 % is nothing". Corrected: «طبق سند توافقی، اگر ضریب ظاهری مغز یک فرد میان دو اندازه‌گیری با همان دستگاه و همان روش بیش از حدود ۸ درصد تغییر کند، با اطمینان ۹۵ درصد خطای تکرار علت آن نیست. این حد نمی‌گوید علت چیست و معیار بهتر یا بدتر شدن بیماری نیست. تغییر کوچک‌تر هم به معنای بدون تغییر نیست.» (Expert: please open the source for the 8 %; from memory I expected about 11 % for the brain.)

**M7** m:34, b:46, h:22, main table, g:81. Values for named groups («ماده خاکستری یک داوطلب ۷۵ ساله ۴۵ …»، «$T_1$ ماده سفید ۸۱۰») read as normal values. The warning stands only on the last page (z:196). Bring it to main:34: «این فصل اندازه‌گیری را توضیح می‌دهد. عددهای آن مثال‌اند، نه مقدار طبیعی، و از آن‌ها نمی‌توان درباره سلامت یا بیماری کسی نتیجه گرفت.» m:34: «در این مثال فرضی، …». Answer z:99: «حدود ۲۲ میلی‌لیتر بر ۱۰۰ گرم بر دقیقه. این عدد هنوز به معنای کم بودن جریان نیست: ابتدا باید زمان رسیدن خون و کارایی نشان‌گذاری را بررسی کرد.»

**M8** j:13, z:3. Now: «عدد با قهوه تغییر می‌کند.» Problem: the key idea demands that only ONE condition changes, but between the two measurements two hours also passed. What is shown is "the body, not the machine". Corrected: «مریم یک روز دیگر همین دو اندازه‌گیری را بدون قهوه هم می‌خواهد: ۶۰ و ۶۰. پس گذشت دو ساعت علت نیست.» (invented data, computed as the others; otherwise write only «اختلاف از بدن بود؛ قهوه محتمل‌ترین علت است».) Also «بیمارستان «ب» بدون قهوه ۶۰ می‌گیرد» → «بیمارستان «ب» در روزی که داوطلب قهوه ننوشیده است، ۶۰ اندازه می‌گیرد.»

**M9** Term, 14 places in f, also fig-ch17-shots and glossary 807: «تحریک»، «چهارتحریکی»، «یک‌تحریکی». In this book the excitation of magnetization is «برانگیزش» (117 uses) and «تحریک» is the stimulation of a NERVE (Ch 15). «مغز … چند تحریک» in a chapter with brain activity is a real misreading. Corrected: «یک برانگیزش یا چند برانگیزش»، «چهار برانگیزش، بدون اصلاح»، «تصویر دیفیوژن با یک برانگیزش».

**M10** Term: g:68 (twice), l:7 (twice), h:30 «پیچش»، «می‌پیچانیم». Settled word: «کانولوشن» («پیچش» is torsion). And «وارون کرد» in a chapter where وارونگی is a pulse. Corrected: g:68 «منحنی بافت، کانولوشن پاسخ بافت با منحنی غلظت در شریان ورودی است. برای یافتن پاسخ بافت باید اثر این کانولوشن را حذف کرد.» h:30 «کانولوشن برنامه کار و استراحت با پاسخ همودینامیک را حساب می‌کنیم تا شکل مورد انتظار سیگنال به دست آید». l:7 «میدان کل، کانولوشن نقشه پذیرفتاری با میدان دوقطبی است. در فضای بسامد مکانی، کانولوشن به ضرب تبدیل می‌شود.»

**M11** i:37, glossary 829. «گروه جفت‌شده»، «جفت‌شدگی». Settled: spins «برهم‌کنش». Corrected: «یک بار با پالسی اندازه می‌گیرند که فقط گروه همسایه را می‌چرخاند، یعنی گروهی که با آن برهم‌کنش $J$ دارد، و یک بار بدون آن پالس. در تفاضل، خط‌هایی که با آن گروه برهم‌کنش ندارند حذف می‌شوند.»

**M12** main:8, main:32, e:43, z:12, glossary 802. A phenomenon stands where a quantity is meant. «دیفیوژن ماده سفید (میانگین)» in $\mathrm{mm^2/s}$, «میانگین دیفیوژن». Diffusion has no value. Corrected: table «ضریب دیفیوژن ماده سفید (میانگین راستاها)»; MD = «میانگین ضریب دیفیوژن»; main:32 «ضریب دیفیوژن، وابستگی آن به راستا، و سرعت».

**M13** d:3 against e:18, e:43. «میانگین ضریب دیفیوژن را از دو تصویر حساب کرده‌اند.» The next lesson shows that a mean over directions needs several images, and then says that THIS number is the MD. Corrected: «هر دو بیمارستان ضریب دیفیوژن را با دو مقدار $b$ حساب کرده‌اند: صفر و یک مقدار بزرگ‌تر، در چند راستا، و سپس میانگین راستاها را گزارش کرده‌اند.»

**M14** d:15–78. One name and one letter $D$ for two quantities: the coefficient from two images and the coefficient of the curve at $b\to0$. The lesson turns on this difference. Ch 12 already taught «ضریب دیفیوژن ظاهری». Corrected: in @eq-ch17-adc $D_{\text{app}}$; «عددی که از دو تصویر به دست می‌آید **ضریب دیفیوژن ظاهری** است (@sec-ch12) و آن را $D_{\text{app}}$ می‌نامیم. $D$ شیب خم در $b=0$ است.» j:11: «هر دو عدد، ضریب ظاهری بافت را درست گزارش می‌کنند، ولی با دو تعریف.»

**M15** One letter with several meanings. $f$: ratio of angles (c), blood flow (g), share of protein protons (z:138). $\alpha$: flip angle (c), labelling efficiency (g). $b$: $1+q$ (b) and the b value (d). $D$: diffusion coefficient and dipole factor (l). $K$ and $k$. The worst are $f$ and $D$. Corrected: angle ratio $f_\alpha$ or $\kappa$; dipole factor $G_d(\mathbf k)$; fit constants of @eq-ch17-ir $A$ and $C$; g:22 «$\alpha$ در این درس کارایی نشان‌گذاری است، نه زاویه چرخش».

**M16** a:1 against a:38. Title «دو تصویر و یک مجهول», body «دو معادله و دو مجهول». The body is right. Corrected title: «محاسبه $T_2$ از نسبت دو تصویر».

**M17** a:3. Now: «آب بافت، $T_1$، $T_2$، بهره گیرنده و فاصله از سیم‌پیچ همه در آن ضرب شده‌اند.» The signal is not multiplied by $T_1$ or by a distance. Corrected: «روشنایی به مقدار آب بافت، $T_1$، $T_2$، بهره گیرنده و حساسیت سیم‌پیچ در آن نقطه بستگی دارد و هر کدام یک ضریب از سیگنال را تعیین می‌کند.»

**M18** z:7–18. The column «رابطه» gives right sides without left: «کشیدگی | $-bD+b^2D^2K/6$» makes this the kurtosis; it is $\ln(S/S_0)$. «اثر BOLD | $-T_E\Delta R_2^*$» the same. Corrected: write equalities: $T_2=\dots$, $S=\dots$, $T_1'\approx f^2T_1$, $D_{\text{app}}=\dots$, $\ln(S/S_0)\approx\dots$, $D(\mathbf g)=\dots$, $v=\dots$, $\Delta S/S\approx\dots$, $\mathrm{RC}=\dots$; row names «سیگنال با کشیدگی دیفیوژن»، «تغییر نسبی سیگنال BOLD».

**M19** j:60, j:66. «0.43 سیگنال در 20 درجه می‌ماند»، «نزدیک ۲۰ درجه، $D$ با هر درجه …». In a chapter where «۲۰ درجه» is a flip angle. Corrected: «در دمای ۲۰ درجه سلسیوس، ۴۳ درصد سیگنال تصویر $b=0$ می‌ماند»؛ «نزدیک دمای ۲۰ درجه سلسیوس، $D$ آب به ازای هر درجه ۲٫۸ درصد تغییر می‌کند». Also d:38, j:37: «آب در دمای صفر درجه سلسیوس».

**M20** j:37. Now: «مقدارهای آن به مرجع ملی می‌رسد». Reads "the values reach the national reference". Corrected: «مقدارهای آن به استاندارد ملی اندازه‌گیری قابل ردیابی است». j:39 «فانتوم آب کشیدگی ندارد» ("has no stretching") → «در فانتوم آب، کشیدگی دیفیوژن صفر است و $B_1$ آن مانند سر نیست. فانتوم وضعیت بدن را هم نشان نمی‌دهد.»

**M21** k:36. «تکرار در مغز ۲ تا ۳ درصد برای $T_1$ … میان مرکزها این عددها ۳ تا ۸ و ۸ تا ۱۴ درصد شد.» Per cent of what is missing. Corrected: «ضریب تغییرات، یعنی انحراف معیار تقسیم بر میانگین، در تکرار با همان دستگاه برای $T_1$ مغز ۲ تا ۳ درصد و برای $T_2$ ۵ تا ۸ درصد بود. میان مرکزها، این ضریب برای $T_1$ به ۳ تا ۸ و برای $T_2$ به ۸ تا ۱۴ درصد رسید.» The term must be defined at j:33, its first use.

**M22** e:63. Now: «۲۰ گروه ۹۰ درصد دسته‌های واقعی را یافتند، ولی بیشتر برنامه‌ها دسته‌های نادرست بیشتری از دسته‌های درست ساختند.» «بیشتری از» is read "more OF the correct ones"; whether each group or all together found 90 % is open. Corrected: «در آزمونی با پاسخ معلوم، ۲۰ گروه شرکت کردند. بیشتر نتیجه‌ها ۹۰ درصد دسته‌های واقعی را در بر داشتند، ولی در بیشتر آن‌ها تعداد دسته‌های نادرست از تعداد دسته‌های درست بیشتر بود.» (expert: check against the source.) Add: «پس بودن یا نبودن یک خط در این تصویر، بودن یا نبودن یک مسیر عصبی را ثابت نمی‌کند.»

## UNCLEAR

**U1** f:1. «فاز حرکت: مزاحم و اندازه‌گیر» → «فاز ناشی از حرکت و اندازه‌گیری سرعت». (z:86 too.)

**U2** f:17. «هر چهارم سطرها فاز دیگری دارد … سطرها دیگر با هم نمی‌خوانند» → «هر یک‌چهارم از سطرها فازی متفاوت دارد، چون سرعت سر در هر برانگیزش متفاوت است. این اختلاف فاز میان سطرها چند نسخه جابه‌جا از سر می‌سازد که روی هم می‌افتند.»

**U3** f:21. Navigator = «تصویر کوچکی از مرکز فضای $k$ که … از داده کم می‌شود»: an image of k-space? an image subtracted? The glossary says «خوانش کوتاه». → «خوانش کوتاهی از مرکز فضای $k$. از آن نقشه‌ای کم‌جزئیات از فاز همان برانگیزش به دست می‌آید و این فاز پیش از ترکیب سطرها اصلاح می‌شود.»

**U4** f:23. «۲۱ هرتز خطا یعنی ۰٫۷ پیکسل، یا ۲٫۵ میلی‌متر جابه‌جایی.» The «اگر» has no verb in its consequence. → «اگر … ۰٫۵ میکروتسلا باقی بگذارد، بسامد ۲۱ هرتز خطا دارد. تصویر در راستای کدگذاری فاز ۰٫۷ پیکسل، یعنی ۲٫۵ میلی‌متر، جابه‌جا می‌شود.»

**U5** f:34, m:22. «میلی‌تسلا میلی‌ثانیه مربع بر متر» is read "per square metre" or "square millitesla". → $\Delta M_1=7.8\ \mathrm{mT\,ms^2/m}$ and $11.7\ \mathrm{mT\,ms^2/m}$ in mathematics.

**U6** f:48. «سرعت را روی سطح رگ جمع می‌کنیم»: the surface of a vessel is its wall. → «سرعت را در سطح مقطع رگ جمع می‌کنیم: دبی برابر است با میانگین سرعت ضرب در سطح مقطع.»

**U7** g:12. The reader may believe that something is injected. Add after the first sentence: «چیزی تزریق نمی‌شود؛ نشان، فقط جهت مغناطش آب خون است.» g:62: «تصویرهای تندی گذر آن را ثبت می‌کنند» ("harsh images") → «تصویرهای پیاپی و سریع، گذر آن را ثبت می‌کنند.»

**U8** g:24. $\lambda$ is «نسبت آب بافت به خون» but has the unit mL/g. → «$\lambda=0.9$ میلی‌لیتر بر گرم، نسبت مقدار آب در هر گرم بافت به مقدار آب در هر میلی‌لیتر خون است.»

**U9** g:37. «یک جفت تصویر سیگنال به نوفه ۰٫۵ می‌دهد» → «نسبت سیگنال به نوفه تفاضل یک جفت ۰٫۵ است.» In all 10 places the chapter writes «سیگنال به نوفه» without «نسبت»; the term is «نسبت سیگنال به نوفه».

**U10** g:49, 54, 58. «خون پس از 2.0 ثانیه می‌رسد، نه پیش از 1.8» → «زمان رسیدن خون 2.0 ثانیه است؛ فرمول کمتر از 1.8 می‌خواهد». «چند تأخیر متفاوت، زمان رسیدن را هم مجهول می‌گیرد» → «با چند تأخیر متفاوت می‌توان زمان رسیدن را هم مجهول گرفت و حساب کرد.» «در درس پایانی» is not the last lesson (two follow) → «در @sec-ch17-j-answer».

**U11** h:3. «تصویربرداری کارکردی مغز همین است»: what, the finger, the spot or the software? → «**تصویربرداری کارکردی مغز** (…) جست‌وجوی تغییرهای کوچک سیگنال است که با کار داوطلب هم‌زمان‌اند.»

**U12** h:26, 36, 40. «رگ‌ها کند پاسخ می‌دهند» → «پاسخ رگ‌ها آهسته است». «$\beta$ پاسخ را به خطای معیار آن تقسیم می‌کنیم» → «$\beta$ را بر خطای معیار آن تقسیم می‌کنیم؛ حاصل، $t$ است». «۶۰ تصویر در حال کار» (images at work) → «۶۰ تصویر هنگام حرکت انگشتان و ۶۰ تصویر هنگام استراحت».

**U13** i:10, 20. «سوزنی کنار کوه» as a heading → «نسبت سیگنال متابولیت به سیگنال آب». «عدد نوفه سر»: «عدد نوفه» is the noise figure of an amplifier in this book → «مقدار نوفه سر». «وکسل ۸ میلی‌متر مکعبی» (side 8 mm?) → «وکسلی به حجم ۸ میلی‌متر مکعب، یعنی به ضلع ۲ میلی‌متر».

**U14** i:28. «یک عارضه هم دارد: پالس انتخابی، برش هر مولکول را کمی جابه‌جا می‌کند»: medical word, "cutting of each molecule". → «تفاوت بسامدها پیامد دیگری هم دارد: پالس انتخابی برای هر مولکول، برشی در جای کمی متفاوت را برمی‌انگیزد.»

**U15** i:53 (key idea). «تعداد مولکول را در برابر تعداد مولکول‌های آب می‌سنجد» ("against") → «از طیف، نسبت تعداد مولکول‌های یک متابولیت به تعداد مولکول‌های آب همان حجم به دست می‌آید. برای این نسبت باید سیگنال آب را هم اندازه گرفت و اثر واهلش را اصلاح کرد.»

**U16** j:51. «نقش سازمان QIBA را که سندهای توافقی می‌نوشت، از سال ۲۰۲۵ ائتلاف QMIC دنبال می‌کند.» → «سندهای توافقی را پیش‌تر سازمان QIBA می‌نوشت. از سال ۲۰۲۵ ائتلاف QMIC این کار را ادامه می‌دهد.» In print explain both abbreviations once.

**U17** j:55–64. «دستگاه … چه می‌تواند»، «می‌شود؟»، «علت» (with «بله» it is a condition), «نصف پهنای خط آب». → heading «اندازه‌گیری کمّی با دستگاه ۵۰ میلی‌تسلا»; columns «کمیت | قابل اندازه‌گیری؟ | شرط یا دلیل»; «فاصله دو خط ۲٫۲ هرتز است، ولی نیم‌پهنای خط آب ۲۱ هرتز»; caption «چهار ردیف اندازه‌گیری …» (the first row alone holds two quantities).

**U18** l:18, z:125, z:142. «گوی ۰٫۰۸۱ دیده می‌شود» → «مقدار برآوردشده برای گوی نخست ۰٫۰۸۱ است، نه ۰٫۱۰». «نوفه کمتر هم سیگنال نبوده را ایجاد نمی‌کند» → «کم شدن نوفه، سیگنالی را که وجود ندارد ایجاد نمی‌کند.» «لوله کنار لوله مرجعی که تغییر نمی‌کند، دما ثبت می‌شود» → «لوله را کنار لوله مرجعی قرار می‌دهیم که $T_1$ آن تغییر نمی‌کند، و دما را ثبت می‌کنیم.»

## WISH

**S1** main:5, main:23, main:36. Header «اختلاف (درصد)» → «اختلاف ب با الف (درصد مقدار الف)». «با حدود واقعی آن‌ها» → «با محدودیت‌های آن‌ها». Captions of fig-ch17-shots and fig-ch17-print name the picture but not the conclusion: «با چهار برانگیزش، اختلاف فاز حرکت چند نسخه جابه‌جا از سر می‌سازد. …».

**S2** Headings that are read alone: c:20 «وقتی زاویه همان نیست که فکر می‌کنیم» → «اثر خطای زاویه بر $T_1$»؛ d:22 «خط راستی که راست نیست» → «انحراف لگاریتم سیگنال از خط راست»؛ k:10 «یک امضا برای هر جفت» → «سیگنال محاسبه‌شده برای هر جفت $T_1$ و $T_2$»؛ l:16 «چند راه برای بخش گمشده» → «روش‌های برآورد بخش اندازه‌گیری‌نشده»؛ g:1 «جریان خون بافت» is good.

**S3** c:39 «کاملاً سازگار» stands beside an approximate formula; z:71 says «تقریباً کامل». → «تقریباً به همان خوبی سازگار». c:71 «با مربع … تغییر می‌کند» → «تقریباً با مربع … متناسب است».

**S4** d:56, 74. «سهمی آن در …» can be read "a share of it" → «خم این معادله یک سهمی است و در … کمینه دارد». «گرادیان ۵۰۰ به ۱۶» → «گرادیان ۵۰۰ میلی‌تسلا بر متر به ۱۶ میلی‌ثانیه».

**S5** The guess of lesson i is never closed: before i:18 add «پاسخ حدس: سیگنال آب حدود **۲۶۰۰ برابر** است.» Lesson b answers in bold but without the words «پاسخ حدس».

## Decisions on the words asked about

| Word | Decision | Reason |
|---|---|---|
| Title | **«MRI کمّی: واهلش، دیفیوژن، جریان خون و طیف»** (fallback «MRI کمّی: از تصویر تا عدد و خطای آن») | the present title is a list of six names, fills two lines, prints fMRI and MRS in the wrong order, and does not say that the chapter teaches measuring. Change also `outline/chapters.yml`. |
| دیفیوژن / پخش | **دیفیوژن** | settled in `decisions.md`, used so in 5 and 12. Avoid «پخش کردن» in e:51: «توزیع آن‌ها در راستاهای گوناگون». |
| کشیدگی دیفیوژن | keep, always both words | «کشیدگی» is the Persian term of statistics, alone it is stretching. Add once: «کشیدگی در آمار، سنجه انحراف یک توزیع از توزیع نرمال است.» |
| ناهمسانگردی کسری | keep, with a gloss | the usual term, but «کسری» also means deficit: «کسری یعنی عددی میان صفر و یک». |
| ردیابی الیاف | **ردیابی رشته‌ها** | the chapter writes «رشته» everywhere, only this term and one figure say «الیاف». Say at once that computed lines are followed, not fibres. |
| سرعت کدگذاری | **حد سرعت** (VENC) | "speed of encoding" is how fast one encodes. VENC is the largest speed shown without aliasing. |
| پرفیوژن / جریان خون بافت | both, two jobs | «پرفیوژن» is the process and the family of methods; the QUANTITY with a unit is always «جریان خون بافت» (in the brain CBF). |
| نشان‌دار کردن خون | keep «نشان‌دار کردن خون شریانی»; durations «نشان‌گذاری» | clear, if U7 is added. Do not use «برچسب» here. |
| پاسخ خونی | **پاسخ همودینامیک** | «خونی» means bloody. Ch 73 already has «همودینامیک». |
| اثرانگشت مغناطیسی | keep | established; explain once: «همان‌گونه که اثر انگشت فرد را مشخص می‌کند»، and end the comparison there. |
| واژه‌نامه سیگنال‌ها | keep; in key ideas, captions and questions the full name | alone, «واژه‌نامه» is the glossary of this book. |
| پذیرفتاری | keep; «پذیرفتاری مغناطیسی» in the title of lesson l, its first sentence and glossary 824 | the settled word of Ch 8; alone it can read "acceptability". |
| تکرارپذیری / بازتولیدپذیری | keep both; apply M2 | the words are right, the use is not. |
| مثبت کاذب | keep | clear, established. |
| کمّی‌سازی | avoid; «اندازه‌گیری» or «برآورد» | not used in the chapter; only in glossary 186. |
| ویرایش طیفی | keep, with M11 | established. |
| آرتیفکت | keep | settled. |
| کارایی وارونگی ($q$) | **ضریب وارونگی** as in Ch 16; «کارایی نشان‌گذاری» for ASL | one quantity had two names, and one name two quantities. |
| کمترین مجذورها | **کمترین مربعات** | glossary 91, Ch 3 (24 uses). Also in glossary 815. |

## Glossary (line = line of the CSV)

No row with first_chapter 17 is empty or unreadable. To change:

- 69 perfusion: «رسیدن خون به بافت از راه مویرگ‌ها. کمیت آن جریان خون بافت است.» (now it calls the process a "parameter").
- 70 spectroscopy: «ثبت سیگنال یک حجم بدون گرادیان خوانش، تا مقدار هر مولکول از خط آن در طیف به دست آید.»
- 186 MR fingerprinting: «برآورد هم‌زمان چند کمیت، مانند $T_1$ و $T_2$، از مقایسه سیگنال یک قطار پالس متغیر با سیگنال‌های محاسبه‌شده.» («امضا»، «شبه‌تصادفی»، «پارامتر» out).
- 316 functional MRI: «تصویربرداری از تغییر سیگنال هم‌زمان با یک کار، از راه اثر [BOLD]{.ltr}. فعالیت عصبی را مستقیم اندازه نمی‌گیرد.» The present definition says the opposite of lesson h.
- 796 «MRI کمّی». 802 «میانگین ضریب دیفیوژن». 804 «ردیابی رشته‌ها»: «دنبال کردن راستای بیشترین ضریب دیفیوژن از وکسلی به وکسل دیگر با محاسبه؛ حاصل آن خط محاسبه‌شده است، نه رشته عصبی.»
- 803: «عددی میان صفر و یک؛ صفر یعنی ضریب دیفیوژن در همه راستاها برابر است.»
- 806 «حد سرعت». 807 «هر برانگیزش». 814 «پاسخ همودینامیک». 815 «کمترین مربعات».
- 812 AIF «غلظت شریانی ورودی» → «منحنی غلظت در شریان ورودی» (a function of time, not one concentration).
- 816 false positive: too narrow for other chapters: «نتیجه‌ای که از آستانه آزمون بیشتر است، در حالی که اثر واقعی وجود ندارد؛ برای مثال یک وکسل در [fMRI]{.ltr}.»
- 817: «انجام آزمون‌های بسیار با یک آستانه؛ تعداد مثبت‌های کاذب مورد انتظار با تعداد آزمون‌ها متناسب است.»
- 821: add «همان کمیت»: fine otherwise. 822: add «با همان دستگاه و همان روش».
- 829: «تفاضل دو طیف، یکی با پالسی روی گروه همسایه و یکی بدون آن؛ فقط خط‌هایی که با آن گروه برهم‌کنش $J$ دارند می‌مانند.»
- 845 coefficient of variation: first_chapter 33 → 17 (used in j:33 and in k).
- Missing: «ضریب دیفیوژن ظاهری» (ADC, taught in Ch 12) and, if kept, «حجم خون بافت» (CBV), «میانگین زمان گذر» (MTT): g:68 uses them in exercise 4 without bold or English name.
- `add_term.py` refuses a changed Persian word and does not overwrite a filled definition: the coordinator edits these rows.

## Print

I looked at p08 to p47 of the images (p48, p49 are references). Of the 40 warnings "Latin outside an LTR span", **one prints in the wrong order**:

1. p08, title: «پرفیوژن، ،fMRI» and on the next line «MRS،»: the Persian comma between two Latin words joins them into one left-to-right piece, so two commas meet and fMRI stands on the wrong side of its own. The new title removes it.
2. Same cause, inside a span: p24 «(،cerebral blood flow» and p27 «(،hemodynamic response function»: the comma comes directly after the opening bracket when the line breaks. Write `([cerebral blood flow]{.ltr}، [CBF]{.ltr})` in all pairs "name، abbreviation".
3. All others (MD, FA, VENC, NAA, BOLD, ppm) stand alone between Persian words and are right.
4. Labels on a curve: p25 (fig-ch17-label) «رسیدن پس از 2.5 s» is crossed by both curves; p10 (fig-ch17-echo) «میانگین عدد تصویر» touches its curve.
5. Stretched lines: p20 line 1 (two formulas in the sentence, e:26: make a display) and p41 (m:38, $\Delta M/M_0$).
6. p34 fig-ch17-answer: «جدول واهم‌فازسازی» is not a word of this chapter; the text says «اصلاح مغناطش عرضی باقی‌مانده». fig-ch17-profile: «یک دسته الیاف» → «یک دسته رشته»; its axes have no unit.
7. fig-ch17-tests, caption: «هیچ‌کدام نمی‌گذرد و یکی از ۳۶ …» → «راست: … چپ: با آستانه اصلاح‌شده هیچ وکسلی بیرون از مربع نمی‌گذرد، ولی یکی از ۳۶ وکسل درون آن نیز از دست می‌رود.»

## New recurring faults, for all writers

- «کمی» is read "a little": «کمّی» with tashdid.
- «تحریک» is for nerves; magnetization has «برانگیزش».
- A word that the chapter defines («تکرارپذیری») may not be used in its everyday sense before or after the definition.
- «خطا با $f^2$ متناسب است»: say whether the VALUE or the ERROR follows the law.
- A corrected threshold names what is divided (0.05, not "the threshold"). A percentage of false positives names its base: voxels, maps or studies.
- «با $T_1$ از میان می‌رود» reads as a moment: «با ثابت زمانی … واپاشی می‌کند».
- A key idea about a result ("a coloured spot means …") must leave room for the error that the same lesson teaches.
- A limit for a "real change" says: not the cause, not better or worse, and a smaller change is not "no change".
- A summary table prints equalities, not right-hand sides.
- «درجه» in a chapter with flip angles: «درجه سلسیوس» for temperature.
- Two Latin words are never joined by «،» alone.

## For `picture-words.yml`

- «سوزنی کنار کوه»: نسبت سیگنال متابولیت به آب
- «امضا(ی سیگنال)»: سیگنال محاسبه‌شده برای یک جفت $T_1$ و $T_2$
- «پاسخ خونی»: پاسخ همودینامیک
- «طول سیگنال» (vector): اندازه بردار سیگنال
- «علامت مطلق»: نماد قدر مطلق
- «سطرها با هم نمی‌خوانند»: سطرها فاز متفاوت دارند
- «می‌پیچانیم»: کانولوشن … را حساب می‌کنیم
- «گرادیان … می‌بیند» (e:3): سیگنال فقط به جابه‌جایی در راستای گرادیان بستگی دارد
- «فاز دور ریخته شد» (k:54): از فاز استفاده نشد

## Not checked

- No source was opened; M6 (8 %), M21 and M22 need the expert's look at the papers. «۲۲ نشانگر» (k:52): «نشانگر» is the tracer in g:10; if the paper reports 22 quantities, write «۲۲ کمیت».
- I recalculated only what a sentence rests on (error and $f^2$, the threshold, rows 3 and 4 of @tbl-ch17-asl, 40 expected false voxels, noise floor, venc wrap).
- The web edition was not seen. Words in later chapters (first draft) were only counted.
