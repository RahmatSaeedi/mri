# Chapter 12, review of the Persian editor

**Counts:** 6 WRONG, 30 MISLEADING, 24 UNCLEAR; 60 rows.

File names are shortened: `main` is `chapters/12-bloch-equations-relaxation.qmd`; `a:42` is line 42 of
`chapters/12/_12-a-longitudinal.qmd`, and so on for `b` to `m` and `z`. Text after «Corrected» is ready to paste; where a
row gives a part of a sentence, the rest stays as it is, with its references.

**General judgement.** The Persian is clean, short and mostly natural, and the scenes, guesses and wrong arguments work:
keep them. The definitions of $T_1$ and $T_2$ are exact (a:42, b:21). The faults fall in a few families: «کند» (slow)
read as the verb, «بلندتر/کمتر» without its base, «مصرف» for what a pulse does, riddle headings, and short sentences that
state a relation of the simple model as a general one.

## WRONG

**1 (WRONG)** z:5. Now: «دلیل این تفاوت، سه فرایند با سه زمان متفاوت است.» Problem: the next lines give $T_1=3$ s and $T_2=3$ s, which are equal. Corrected: «دلیل این تفاوت، سه فرایند است که هر کدام ثابت زمانی خود را دارد.»

**2 (WRONG)** main:24 (caption) and `ch12-map.tex`:5. Now: «سه فرایند، ولتاژ حلقه را پس از پالس تعیین می‌کنند»؛ «ولتاژ حلقه در هر لحظه پس از پالس». Problem: the recovery of $M_z$ does not act on the voltage after this pulse; a:65 teaches exactly this. Corrected, caption: «سه فرایند، ولتاژ حلقه را تعیین می‌کنند. افت مغناطش عرضی و ناهمگنی میدان ایستا، ولتاژ پس از هر پالس را کم می‌کنند؛ بازگشت مغناطش طولی تعیین می‌کند که پالس بعدی چه ولتاژی می‌دهد. فقط اثر ناهمگنی میدان ایستا را می‌توان با پالس ۱۸۰ درجه جبران کرد.» Figure: «ولتاژ حلقه پس از پالس‌ها».

**3 (WRONG)** i:9, answer z:144, glossary row "correlation time". Now: «زمانی است که پس از آن جهت مولکول تقریباً با جهت پیشین خود ارتباطی ندارد». Problem: z:233 takes the correlation as $e^{-\lvert s\rvert/\tau_c}$; after $\tau_c$ it is still 37 %. Corrected, i:9: «**زمان همبستگی** ([correlation time]{.ltr})، $\tau_c$، مقیاس زمانی از میان رفتن همبستگی جهت مولکول با جهت پیشین آن است: در مدل این درس، همبستگی جهت مولکول با جهت پیشین آن پس از زمان $\tau_c$ به ۳۷ درصد می‌رسد و پس از چند $\tau_c$ تقریباً صفر است.» z:144: «زمانی که در آن همبستگی جهت مولکول با جهت پیشین آن به ۳۷ درصد می‌رسد.»

**4 (WRONG)** j:55. Now: «آب آزاد با یک $T_1$ میانگین دیده می‌شود.» Problem: the rates are averaged, not the times (z:262 says so). «دو مخزن» is also not explained here. Corrected: «اگر تبادل بسیار سریع‌تر از واهلش باشد، مغناطش طولی هر دو گروه پروتون با یک آهنگ مشترک بازمی‌گردد. این آهنگ، میانگین وزنی آهنگ‌های $1/T_1$ دو گروه است. پس $T_1$ بافت فقط به مولکول‌های آب بستگی ندارد. معادله‌های این دو گروه، که «دو مخزن» نامیده می‌شوند، در @sec-ch12-derivations آمده است.»

**5 (WRONG)** l:11 (caption). Now: «مساحت زیر مربع $2\pi k$ برابر $b$ است.» Problem: the figure draws $2\pi k$ itself, a trapezium, and «مربع» beside a drawing reads as the shape. Corrected: «پالس گرادیان نخست فاز را به مکان وابسته می‌کند و پالس دوم این وابستگی را برای مولکول‌های ساکن حذف می‌کند. نمودار پایین $2\pi k$ را نشان می‌دهد؛ $b$ برابر است با انتگرال $(2\pi k)^2$ در زمان.»

**6 (WRONG)** k:49. Now: «$D$ فقط به ماده». Problem: k:18 gives two values for the same water at 20 and 37 °C. «$b$ را ضریب $b$ می‌نامند» defines nothing. Corrected: «کمیت $b$، یعنی انتگرال $(2\pi k)^2$ از پالس ۹۰ درجه تا اوج اکو، **ضریب $b$** ([b-value]{.ltr}) نام دارد. یکای آن ثانیه بر میلی‌متر مربع است. برای یک هسته معین، $b$ فقط به گرادیان و زمان‌بندی بستگی دارد. $D$ به ماده و دمای آن بستگی دارد.»

## MISLEADING

**7 (MISLEADING)** i:44, i:65, i:71, z:145. Now: «یعنی اثر میدان‌های موضعی کند. این میدان‌ها …»؛ «میدان موضعی کند $T_2$ را کوتاه می‌کند»؛ «میدان کند فاز را تغییر می‌دهد». Problem: «کند» (slow) is read first as the verb «کند». Corrected, i:44: «رابطه $1/T_2$ جمله $J(0)$ را نیز دارد. این جمله اثر میدان‌های موضعی‌ای را نشان می‌دهد که به آهستگی تغییر می‌کنند. چنین میدان‌هایی فاز را پراکنده می‌کنند، ولی نمی‌توانند $M_z$ را تغییر دهند.» i:65: «میدان‌هایی که آهسته تغییر می‌کنند، فقط $1/T_2$ را افزایش می‌دهند.» i:71: «چرا میدان موضعی‌ای که آهسته تغییر می‌کند، $T_2$ را کوتاه می‌کند ولی بر $T_1$ تقریباً اثری ندارد؟» z:145: «میدانی که آهسته تغییر می‌کند، بسامد حرکت تقدیمی و در نتیجه فاز را تغییر می‌دهد. برای تغییر زاویه گشتاور با $B_0$، نوسانی نزدیک بسامد لارمور لازم است.»

**8 (MISLEADING)** i:25. Now: «برای تغییر $M_z$، گشتاور باید نسبت به $B_0$ بچرخد.» Problem: precession is also a rotation about $B_0$ and does not change $M_z$. Corrected: «برای تغییر $M_z$، زاویه گشتاور با $B_0$ باید تغییر کند.»

**9 (MISLEADING)** f:7. Now: «باید مغناطش طولی بازگردد. کار و پرسل پیشنهاد کردند …». Problem: the name Carr reads as «کار» (work). Corrected: «هرمان کار و ادوارد پرسل پیشنهاد کردند پس از هر اکو، یک پالس ۱۸۰ درجه دیگر فرستاده شود [@carrpurcell1954].»

**10 (MISLEADING)** j:59. Now: «فقط **نه نفر** در این پژوهش بودند.» Problem: «نه» also means "not"; the trap table names it. Corrected: «در این پژوهش فقط **۹ نفر** شرکت داشتند.»

**11 (MISLEADING)** b:3. Now: «دو نفر با هم شروع به کف زدن کنند، هر کدام با آهنگی که خود درست می‌داند.» Problem: (1) the sentence has no main verb; (2) two constant but different rates are the picture of $T_2'$, the part that an echo brings back; $T_2$ needs irregular changes. Corrected: «فرض کنید دو نفر با هم و با یک آهنگ شروع به کف زدن کنند، ولی فاصله کف‌های هر کدام گاهی کمی بلندتر و گاهی کمی کوتاه‌تر شود. در آغاز یک صدا می‌شنوید. کمی بعد، کف‌های دو نفر دیگر هم‌زمان نیست، با اینکه هیچ‌کدام آرام‌تر کف نمی‌زند.»

**12 (MISLEADING)** e:3 with e:10–14. The runners turn back; the phase does not. After the pulse it goes on changing in the same sense (step 3). A reader who trusts the comparison expects the frequency to change its sign. Add after e:17: «این تشبیه یک تفاوت با پالس دارد: دونده‌ها جهت حرکت خود را عوض می‌کنند، ولی پالس جهت تغییر فاز را عوض نمی‌کند. پالس فاز را قرینه می‌کند و سپس همان آهنگ پیشین، فاز را به صفر می‌رساند.»

**13 (MISLEADING)** e:19, h:26; figures. Now: «زمان پژواک», not bold, without its English name; everywhere else the word is «اکو» («اوج اکو»، «زمان اکو» in k and in two figures). Problem: two words for one thing in the definition of a central quantity. Corrected: «فاصله زمانی وسط پالس ۹۰ درجه تا اوج اکو را **زمان اکو** ([echo time، TE]{.ltr}) می‌نامند و با $T_E$ نشان می‌دهند. اینجا $T_E=2\tau$ است.» The glossary now has «زمان پژواک»: see «For the coordinator». h:26 uses $T_E$ without an echo; there: «اگر سیگنال نه درست پس از پالس، بلکه پس از زمان $T_E$ خوانده شود، عامل $e^{-T_E/T_2^{*}}$ نیز در آن ضرب می‌شود.»

**14 (MISLEADING)** g:24. Now: «مغناطش طولی آن بافت صفر است و سیگنالی نمی‌دهد. فاصله پالس وارونگی تا پالس ۹۰ درجه را زمان وارونگی … می‌نامیم … این روش وارونگی–بازیابی نام دارد.» Problem: «آن بافت» has no owner yet; «این روش» follows a definition of a time, not a method; «فاصله» does not say from where to where. Corrected: «اگر در این لحظه پالس ۹۰ درجه بفرستیم، بافتی که مغناطش طولی آن صفر است، سیگنالی نمی‌دهد. روشی که در آن نخست پالس وارونگی و پس از مدتی پالس ۹۰ درجه فرستاده می‌شود، **وارونگی–بازیابی** ([inversion recovery، IR]{.ltr}) نام دارد. فاصله زمانی وسط پالس وارونگی تا وسط پالس ۹۰ درجه، **زمان وارونگی** ([inversion time، TI]{.ltr}) است و با $T_I$ نشان داده می‌شود.»

**15 (MISLEADING)** d:34. Now: «ثابت زمانی افت سیگنال وقتی ناهمگنی میدان نیز اثر دارد. $T_2^{*}$ همیشه از $T_2$ کوچک‌تر است.» Problem: the signal of an echo train is measured in the same field and decays with $T_2$; and in a uniform field the two are equal. Corrected: «$T_2^{*}$ **زمان واهلش عرضی مؤثر** ([effective transverse relaxation time]{.ltr}) است: ثابت زمانی افت سیگنال پس از پالس ۹۰ درجه، وقتی ناهمگنی میدان نیز اثر دارد و با پالس ۱۸۰ درجه جبران نمی‌شود. $T_2^{*}$ هرگز از $T_2$ بزرگ‌تر نیست و فقط در میدان کاملاً یکنواخت با آن برابر است.»

**16 (MISLEADING)** d:28. Now: «با نیم‌پهنای $\Delta f_{1/2}$ در نصف بیشینه». Problem: most books give the full width; a factor 2 hangs on this word, and d:54 uses the full width. Corrected: «با نیم‌پهنای $\Delta f_{1/2}$ (فاصله مرکز خط تا بسامدی که در آن $p$ به نصف بیشینه می‌رسد)». d:54, last sentences: «برای گوی آب این پهنا ۴۳ هرتز، یعنی دو برابر نیم‌پهنای ۲۱٫۳ هرتز، است. ثابت زمانی افت و پهنای خط یک پدیده را بیان می‌کنند، یکی در زمان و دیگری در بسامد: هرچه افت سریع‌تر باشد، خط پهن‌تر است.»

**17 (MISLEADING)** d:16. Now: «ولتاژی که پس از پالس، بدون میدان RF، به این شکل افت می‌کند فروپاشی القای آزاد نام دارد». Problem: «به این شکل» limits the name to an inhomogeneous field. Corrected: «ولتاژی که پس از پایان پالس و بدون میدان RF در حلقه القا می‌شود و افت می‌کند، **فروپاشی القای آزاد** ([free induction decay، FID]{.ltr}) نام دارد (@fig-ch12-fid).»

**18 (MISLEADING)** c:49, c:51 (caption). Now: «گشتاورها تقریباً هیچ جهت ترجیحی ندارند»؛ «طول مغناطش در این فاصله تا یک‌پنجم $M_0$ کم می‌شود». Problem: even in equilibrium the preference is a few parts per million, and here one fifth of it remains; «تا یک‌پنجم کم می‌شود» can mean "loses one fifth"; «این سه کمیت» has only two formulas before it. Corrected, c:49: «@fig-ch12-bloch مغناطش عرضی، مغناطش طولی و طول مغناطش را برای ماده سفید در ۳ تسلا نشان می‌دهد. طول مغناطش پس از حدود ۱۶۰ میلی‌ثانیه به یک‌پنجم $M_0$ می‌رسد و سپس دوباره بزرگ می‌شود. در این لحظه، جمع برداری گشتاورها در هر راستایی، چه عرضی و چه طولی، کوچک است.» Caption: «… از میان می‌رود؛ طول مغناطش به کمینه‌ای برابر با یک‌پنجم $M_0$ می‌رسد.»

**19 (MISLEADING)** a:3. Now: «پالس ۹۰ درجه فقط مغناطش **طولی** را به صفحه عرضی می‌چرخاند.» Problem: the pulse turns the whole vector; transverse magnetization is turned too. Corrected: «پالس ۹۰ درجه، سیگنال تازه را از مغناطش **طولی** موجود می‌سازد: این مغناطش را به صفحه عرضی می‌چرخاند.»

**20 (MISLEADING)** h:10, h:20, h:30, h:56 (key idea), z:139. Now: «مصرف پالس»؛ «مغناطش طولی مصرف‌شده در هر پالس». Problem: a picture word in a heading, a key idea and an answer; magnetization is turned, not consumed. Corrected, h:10: «##### کاهش مغناطش طولی با پالس و بازگشت آن تا پالس بعد {.unnumbered}». h:20: «در هر تکرار، پالس مغناطش طولی را کم می‌کند و واهلش طولی درست به همان اندازه آن را افزایش می‌دهد.» h:30: «پالس ۹۰ درجه مغناطش طولی را به صفر می‌رساند. … با زاویه کوچک، هر پالس مغناطش طولی را فقط کمی کاهش می‌دهد و مغناطش طولی بزرگ می‌ماند.» h:56: «در حالت پایا، کاهش مغناطش طولی در هر پالس با افزایش آن تا پالس بعد برابر است؛ …». z:139: «هر پالس مغناطش طولی را به صفر می‌رساند و تا پالس بعد فقط کسر کوچک $T_R/T_1$ از $M_0$ بازمی‌گردد.»

**21 (MISLEADING)** h:3. Now: «چون این زاویه همه مغناطش طولی را عرضی می‌کند». Problem: listed in `picture-words.yml`. Corrected: «چون این زاویه تمام مغناطش طولی را به مغناطش عرضی تبدیل می‌کند».

**22 (MISLEADING)** h:52. Now: «نوفه با میانگین‌گیری از $N$ تکرار، به نسبت سیگنال با عامل $\sqrt N$ کم می‌شود. در زمان ثابت، …»؛ «روش پالسی نسبت به روبش آهسته بسامد، حساسیت را در زمان یکسان بسیار بالا می‌برد». Problem: the first sentence cannot be parsed at once. Corrected: «با میانگین‌گیری از $N$ تکرار، نسبت سیگنال به نوفه $\sqrt N$ برابر می‌شود. اگر زمان کل اندازه‌گیری ثابت باشد، $N$ با $1/T_R$ متناسب است.» Last sentence: «ارنست و اندرسون در سال ۱۹۶۶ نشان دادند که در زمان یکسان، حساسیت روش پالسی بسیار بیشتر از حساسیت روبش آهسته بسامد است [@ernstanderson1966].»

**23 (MISLEADING)** h:44. Now: «سیگنال ماده سفید در این زاویه ۹ درصد کمتر است، ولی اختلاف دو بافت ۱۸ درصد بیشتر.» Problem: less than what? Corrected: «در زاویه ۱۲ درجه، سیگنال ماده سفید ۹ درصد کمتر از مقدار آن در زاویه ارنست است، ولی اختلاف سیگنال دو بافت ۱۸ درصد بیشتر از مقدار آن در زاویه ارنست است.»

**24 (MISLEADING)** g:48 (key idea). Now: «پالس ۹۰ درجه در این لحظه از آن بافت سیگنالی نمی‌گیرد.» Problem: a pulse does not receive. Corrected: «اگر پالس ۹۰ درجه در این لحظه فرستاده شود، آن بافت سیگنالی نمی‌دهد.»

**25 (MISLEADING)** g:40. Now: «علامت منفی به فاز ۱۸۰ درجه متفاوت تبدیل می‌شود»؛ «نمی‌توان گفت $M_z$ پیش از صفر است یا پس از آن». Corrected: «پس از پالس ۹۰ درجه، علامت منفی به صورت ۱۸۰ درجه اختلاف فاز در سیگنال ظاهر می‌شود. … به همین دلیل دو زمان وارونگی متفاوت می‌توانند روشنایی یکسانی بدهند: … با یک اندازه‌گیری نمی‌توان گفت $M_z$ هنوز منفی است یا از صفر گذشته و مثبت شده است.»

**26 (MISLEADING)** g:44. Now: «مغناطش عرضی را با گرادیان پراکنده می‌کنند»؛ «این روش، اشباع–بازیابی نام دارد»؛ «لازم نیست پیش از آن …». Problem: the phase is dispersed; «اشباع» is never explained; «آن» has no owner. Corrected: «راه دیگر، آغاز از $M_z=0$ است. این حالت را **اشباع** ([saturation]{.ltr}) می‌نامند. پس از یک پالس ۹۰ درجه، فاز مغناطش عرضی را با گرادیان پراکنده می‌کنند تا سیگنال آن صفر شود، و پس از زمان دلخواه $t$ پالس ۹۰ درجه دوم را می‌فرستند. این روش **اشباع–بازیابی** ([saturation recovery]{.ltr}) نام دارد و سیگنال آن با $1-e^{-t/T_1}$ متناسب است. دامنه تغییر سیگنال نصف روش وارونگی–بازیابی است، ولی لازم نیست پیش از پالس نخست برای رسیدن به تعادل صبر کرد.» Heading g:42: «اشباع–بازیابی».

**27 (MISLEADING)** i:3. Now: «گشتاور در حدود ۱۰ میکروثانیه یک رادیان می‌چرخد … چند صد هزار برابر بلندتر.» Problem: the moment also precesses about $B_0$, much faster; «برابر بلندتر» is not a defined operation. Corrected: «چنین میدانی فاز گشتاور را در حدود ۱۰ میکروثانیه یک رادیان تغییر می‌دهد. … ولی $T_2$ آب ۳ ثانیه، یعنی چند صد هزار برابر این زمان، است.»

**28 (MISLEADING)** i:60. Now: «$T_1$ بافت‌ها هیچ‌کدام از این دو رفتار را ندارد و بسیار آرام‌تر با میدان تغییر می‌کند.» Problem: nothing changes more slowly than "not at all". Corrected: «$T_1$ بافت‌ها هیچ‌کدام از این دو رفتار را ندارد: با میدان بلندتر می‌شود، ولی بسیار آرام‌تر از مربع میدان.»

**29 (MISLEADING)** l:51. Now: «حرکت یکنواخت سر با سرعت فقط ۰٫۱ میلی‌متر بر ثانیه»؛ «میان تکرارها ناهماهنگی می‌سازد». Problem: «یکنواخت» is kept for homogeneity; «ناهماهنگی» names no quantity. Corrected: «در همین تنظیم، اگر سر با سرعت ثابت فقط ۰٫۱ میلی‌متر بر ثانیه در راستای گرادیان حرکت کند، فاز ۳۷ درجه تغییر می‌کند. … پس دامنه را کم نمی‌کند، ولی اگر سرعت در تکرارهای مختلف متفاوت باشد، فاز سیگنال آن‌ها نیز متفاوت می‌شود.»

**30 (MISLEADING)** k:36. Now: «فاز مغناطش در راستای $x$ مانند یک مارپیچ می‌چرخد.» Problem: the direction turns, the phase grows; «می‌چرخد» suggests time. Corrected: «فاز مغناطش عرضی با $x$ به صورت خطی تغییر می‌کند. اگر در یک لحظه در راستای $x$ پیش برویم، جهت مغناطش عرضی مانند پله‌های یک پلکان مارپیچ می‌چرخد.»

**31 (MISLEADING)** k:18. Now: «مولکول آب … حدود ۲۰ میکرومتر جابه‌جا می‌شود. زمان با مربع فاصله افزایش می‌یابد». Problem: the lesson has just said that the mean displacement is zero. Corrected: «جذر میانگین مربع جابه‌جایی مولکول آب در ۲۰ درجه، پس از ۱۰۰ میلی‌ثانیه و در راستای $x$، حدود ۲۰ میکرومتر است. زمان لازم با مربع فاصله متناسب است: برای یک سانتی‌متر حدود ۷ ساعت.»

**32 (MISLEADING)** e:47 and e:51. Now: «تا ۹۵ درصد مغناطش طولی بازگشته باشد»؛ «اکو به اندازه $\sin^2(150°/2)=0.93$ برابر مقدار کامل تشکیل می‌شود. پس اکو به زاویه دقیق حساس نیست.» Problem: the timing of the echo does not depend on the angle, its amplitude does, and slightly. Corrected, e:47: «تا مغناطش طولی به ۹۵ درصد $M_0$ برسد». e:51: «دامنه اکو $\sin^2(150°/2)=0.93$ برابر دامنه آن با پالس ۱۸۰ درجه است. پس خطای کوچک زاویه، دامنه یک اکو را فقط اندکی کم می‌کند.»

**33 (MISLEADING)** e:25, e:33, e:55. Now: «ناهمگنی میدان آهنربا این شرط را دارد. میدان‌های موضعی مولکول‌ها ندارند»؛ «از اختلاف‌های **ثابت** میدان می‌آید». Problem: «ثابت» in time or in space? A static field gives the condition only if the molecule stays in its place (lesson 11). Corrected, e:25: «اگر مولکول‌ها در جای خود بمانند، ناهمگنی میدان آهنربا این شرط را برآورده می‌کند. میدان‌های موضعی مولکول‌ها آن را برآورده نمی‌کنند، چون پیوسته و بی‌نظم تغییر می‌کنند.» e:33: «افتی که با پالس ۱۸۰ درجه بازمی‌گردد، نتیجه اختلاف‌هایی در میدان است که **با زمان تغییر نمی‌کنند**. افتی که بازنمی‌گردد، نتیجه تغییرهای **بی‌نظم** میدان در زمان است.» e:55: «اثر اختلاف‌هایی از میدان که با زمان تغییر نمی‌کنند، در $2\tau$ صفر می‌شود».

**34 (MISLEADING)** z:151. Now: «یک زمان همبستگی یا هیچ وابستگی نمی‌دهد یا وابستگی به مربع میدان. اندازه‌گیری‌ها میان این دو هستند.» Corrected: «با یک زمان همبستگی، $T_1$ یا به میدان بستگی ندارد یا با مربع میدان متناسب است. وابستگی اندازه‌گیری‌شده میان این دو حالت است.»

**35 (MISLEADING)** z:47. Now: «توزیع بسامد نمونه‌ای گاوسی با انحراف معیار $\sigma_f$ است.» Problem: reads as "a Gaussian sample". Corrected: «در یک نمونه، توزیع بسامدها گاوسی است و انحراف معیار آن $\sigma_f$ است.»

**36 (MISLEADING)** main:3. Now: «در فصل پیش این ولتاژ تا ابد ثابت می‌ماند.» Problem: the voltage oscillates; its amplitude is constant, and only in a model without relaxation. Corrected: «معادله فصل پیش واهلش نداشت و در آن، این دامنه تا ابد ثابت می‌ماند.»

## UNCLEAR

**37 (UNCLEAR)** main:3, g:3, h:3. The people come without a profession, against the rule for the first appearance in a chapter. Corrected, main:3: «هادی، مهندس الکترونیک گروه، زمان‌بندی آزمایش گوی آب را می‌نویسد. … مریم، فیزیک‌دان گروه، می‌گوید …». g:3: «نیلوفر، کارشناس تصویربرداری، …». h:3: «زهره، مهندس مکانیک گروه، …».

**38 (UNCLEAR)** Headings that are riddles or do not name their subject. f:9 «خطای هم‌جهت و خطای متقابل» → «جمع شدن یا حذف شدن خطای زاویه پالس». f:5 «چرا زنجیره؟» → «اندازه‌گیری $T_2$ با زنجیره اکو». g:34 «دو شرط پنهان» → «شرط‌های درستی رابطه $T_1\ln2$». g:38 «علامت از دست رفته» → «علامت مغناطش طولی در تصویر اندازه». l:5 «فاز رفت و فاز برگشت» → «دو پالس گرادیان در دو سوی پالس ۱۸۰ درجه». l:27 «عدد برای اسکنر بیمارستانی» → «مقدار $b$ در یک اسکنر بیمارستانی». d:48 «$T_2^{*}$ ویژگی بافت به تنهایی نیست» → «$T_2^{*}$ فقط به بافت بستگی ندارد».

**39 (UNCLEAR)** j:20, j:43, j:47. Now: «همه مقدارها «حدود» هستند»؛ «چرا «حدود»؟». Problem: «حدود» is not an adjective; a table caption is read alone. Corrected: «همه مقدارها تقریبی‌اند»؛ heading: «چرا مقدارهای جدول تقریبی‌اند؟».

**40 (UNCLEAR)** main:22, z:7. Now: «زمان‌های واهلش از کجا به دست می‌آیند»؛ «زمان‌های واهلش از میدان‌های موضعی متغیر مولکول‌ها به دست می‌آیند». Problem: reads as "are obtained / measured from". Corrected, main:22: «سپس می‌پرسیم چه چیزی زمان‌های واهلش را تعیین می‌کند و چرا این زمان‌ها با بافت و میدان تغییر می‌کنند.» z:7: «میدان‌های موضعی متغیر مولکول‌ها زمان‌های واهلش را تعیین می‌کنند.»

**41 (UNCLEAR)** d:7, d:12. Now: «یک دور کامل از هم جدا می‌شوند»؛ «یک دور کامل از هم فاصله می‌گیرند». Problem: name the quantity: phase. Corrected, d:7: «اختلاف فاز گشتاورهای این دو نقطه پس از چه زمانی به یک دور کامل می‌رسد». d:12: «اختلاف فاز دو گشتاور با این اختلاف بسامد، پس از $1/43$ ثانیه یا ۲۳ میلی‌ثانیه به یک دور کامل می‌رسد.»

**42 (UNCLEAR)** d:64. Now: «اگر $T_2^{*}$ آب ۷٫۵ میلی‌ثانیه است، چرا نمی‌گوییم آب نیز $T_2$ کوتاهی دارد؟» Problem: «نیز» is misplaced, and the lesson says that $T_2^{*}$ does not belong to the water alone. Corrected: «$T_2^{*}$ گوی آب در این آهنربا ۷٫۵ میلی‌ثانیه است. چرا نمی‌توان نتیجه گرفت که $T_2$ آب نیز کوتاه است؟»

**43 (UNCLEAR)** d:18 (caption). Now: «برای دیده شدن نوسان‌ها، بسامد رسم ۲۰۰ هرتز انتخاب شده است.» Corrected: «برای اینکه نوسان‌ها دیده شوند، در شکل به جای بسامد لارمور بسامد ۲۰۰ هرتز به کار رفته است.»

**44 (UNCLEAR)** f:13–14. Now: «مغناطش هم‌فاز را ۹ درجه بیرون از صفحه عرضی رها می‌کند … بخش دیگر …». Problem: at the time of the pulse the isochromats are not in phase; «بخش دیگر» of what? Corrected, f:13: «ایزوکروماتی را در نظر بگیرید که بسامد آن درست بسامد تشدید است. پالس نخست مغناطش آن را ۹ درجه بیرون از صفحه عرضی قرار می‌دهد. هر پالس بعدی ۹ درجه دیگر در همان سو می‌افزاید.» f:14: «مؤلفه‌ای از مغناطش که در راستای $y'$ است، با هیچ زاویه‌ای جابه‌جا نمی‌شود. مؤلفه عمود بر آن پس از پالس نخست ۹ درجه از صفحه خارج می‌شود. تا پالس بعدی علامت این مؤلفه عوض شده است و همان خطا آن را به صفحه بازمی‌گرداند.»

**45 (UNCLEAR)** f:22. Now: «اکوهای فرد هنوز کمی کوچک‌ترند. … حفاظت نیز از میان می‌رود. … حرکت مولکول‌ها، $T_2$ اندازه‌گیری شده با فاصله‌های بلند را کوتاه‌تر نشان می‌دهد.» Problem: smaller than what; protection of what; a broken noun chain. Corrected: «توالی CPMG اثر همه خطاها را از میان نمی‌برد: اکوهای فرد هنوز کمی کوچک‌تر از اکوهای زوج‌اند. اگر محور پالس‌ها با مغناطش هم‌راستا نباشد، خطاها دیگر یکدیگر را حذف نمی‌کنند. فاصله اکوها نیز اهمیت دارد: درس یازدهم نشان می‌دهد که اگر این فاصله بلند باشد، حرکت مولکول‌ها در میدان ناهمگن سبب می‌شود $T_2$ کوتاه‌تر از مقدار واقعی به دست آید.»

**46 (UNCLEAR)** f:18 (caption). In the figure the CP echoes grow again after echo 13; neither text nor caption says why. Add to the caption: «افزایش دوباره اندازه اکوهای CP پس از اکوی سیزدهم، بازگشت سیگنال درست نیست: خطای جمع‌شده علامت اکوها را عوض کرده است.» How I know: my own sum over isochromats gives 0.34 at echo 10, zero at echo 13 and the opposite sign, relative to the correct train, after it.

**47 (UNCLEAR)** b:38. Now: «جمع این دو برابر ۱ نیست و لازم هم نیست باشد.» Problem: which two? 76 % and 11 % stand just before. Corrected: «در ماده سفید مغناطش عرضی به ۲۴ درصد و مغناطش طولی به ۱۱ درصد $M_0$ رسیده است. جمع این دو عدد ۱ نیست و لازم هم نیست ۱ باشد، چون مغناطش عرضی از دست رفته به مغناطش طولی تبدیل نمی‌شود.»

**48 (UNCLEAR)** b:15. Now: «اندازه مغناطش عرضی در هر بازه کوتاه با نسبتی ثابت کم می‌شود.» Problem: true only for intervals of equal length. Corrected: «در بازه‌های کوتاه هم‌اندازه، مغناطش عرضی هر بار به یک نسبت کم می‌شود.»

**49 (UNCLEAR)** b:7. Now: «هر پروتون، افزون بر $B_0$، میدان کوچک همسایه‌های خود را نیز دارد.» Problem: a proton does not have a field of others. Corrected: «در محل هر پروتون، افزون بر $B_0$، میدان کوچک گشتاورهای همسایه نیز وجود دارد.»

**50 (UNCLEAR)** a:55, b:27. «گوی دربسته» gives $T_1=T_2=3$ s, but the text does not say that closed means free of oxygen. Corrected, a:55: «فرض می‌کنیم آب گوی مریم بدون اکسیژن و گوی دربسته است، و $T_1=3$ ثانیه می‌گیریم.» Also b:27: «اکسیژن … گشتاور **مغناطیسی** الکترونی دارد».

**51 (UNCLEAR)** a:29, a:63, a:44. «مشتق آن برابر خودش ضرب در عدد ثابت» has the trap «برابر» (times / equals). Corrected, a:29: «تابعی که مشتق آن برابر است با حاصل‌ضرب خود تابع در عدد ثابت $-1/T_1$، تابع نمایی است». a:63: «۱۰۰ میلی‌ثانیه پس از پالس، مغناطش طولی فقط به ۳ درصد مقدار تعادلی رسیده است.» Header a:44: «فاصله باقی‌مانده تقسیم بر $M_0$».

**52 (UNCLEAR)** c:33, c:19, c:57. «حل آن باز تابع نمایی است» reads as "open function": «حل آن نیز تابع نمایی است». c:19 «در یک عدد مختلط جمع می‌کنیم»: «به صورت یک عدد مختلط می‌نویسیم». c:57 «فقط ۲۳ درصد مغناطش عرضی را به دست می‌دهد»: «مغناطش عرضی در پایان همان پالس ۲ میلی‌ثانیه‌ای فقط ۲۳ درصد $M_0$ است»; and «$T_2$ آن کمتر از خود پالس است»: «$T_2$ آن از مدت پالس کوتاه‌تر است».

**53 (UNCLEAR)** h:12, h:14. Now: «با گرادیان یا تغییر فاز پالس»؛ «درست پیش از پالس $n$»؛ «فاصله از ۱ با عامل $E_1$ … کم می‌شود». Corrected: «با گرادیان یا با تغییر فاز پالس RF از هر تکرار به تکرار بعد»؛ «$m_n$ را مقدار $M_z/M_0$ درست پیش از پالس شماره $n$ می‌گیریم. پالسی با زاویه چرخش $\alpha$ آن را به $m_n\cos\alpha$ می‌رساند. سپس در زمان $T_R$، فاصله $M_z/M_0$ از مقدار تعادلی ۱ در عامل $E_1=e^{-T_R/T_1}$ ضرب می‌شود:»

**54 (UNCLEAR)** i:13, i:15, i:21, i:65. Now: «حدود دو ده‌میلیونیم رادیان»؛ «فاز معمول با جذر آن بزرگ می‌شود»؛ «حرکت سریع‌تر، میدان موضعی را بهتر میانگین می‌گیرد». Corrected, i:13: «حدود $2\times10^{-7}$ رادیان». i:15: «اندازه معمول فاز با جذر تعداد گام‌ها متناسب است: $\theta\sqrt{t/\tau_c}$.» i:21: «هرچه حرکت سریع‌تر باشد، میانگین میدان موضعی در زمان به صفر نزدیک‌تر است.» i:65: «هرچه حرکت سریع‌تر باشد، میانگین این میدان‌ها به صفر نزدیک‌تر و هر دو زمان بلندترند (در حرکت سریع)؛».

**55 (UNCLEAR)** i:31, i:33. Now: «بیشتر شدت در بسامدهای کمتر از $\omega_0$ است … میان آن‌ها کمینه‌ای هست»؛ «این اندیشه را به رابطه تبدیل کردند». BPP is never explained. Corrected: «بخش بزرگ‌تر شدت در بسامدهای کمتر از $\omega_0$ است. در هر دو حالت $T_1$ بلند است و میان این دو حالت، $T_1$ یک کمینه دارد.»؛ «بلومبرگن، پرسل و پاوند در سال ۱۹۴۸ رابطه‌های کمی این اثر را به دست آوردند [@bloembergen1948]. نظریه آن‌ها با حرف‌های نخست سه نام، BPP، شناخته می‌شود.»

**56 (UNCLEAR)** j:45. Eight numbers in two lists have to be paired with four fields. Add «به ترتیب»: «$T_2^{*}$ مغز در ۰٫۵۵، ۱٫۵، ۳ و ۷ تسلا، به ترتیب، برای ماده سفید حدود …». Better: two rows in @tbl-ch12-t2-tissue. j:49: «بخشی از این پراکندگی نتیجه تفاوت روش‌های اندازه‌گیری است. … به ازای هر درجه سلسیوس افزایش دما …».

**57 (UNCLEAR)** k:65, k:70, l:55. Now: «فازی به دست می‌آورد»؛ «جابه‌جایی معمول مولکول‌ها در زمان چهار برابر، چند برابر می‌شود؟»؛ «در یک عدد جمع می‌کند». Corrected, k:65: «مولکولی که در گرادیان میدان جابه‌جا می‌شود، در زمان اکو فازی دارد که پالس ۱۸۰ درجه آن را حذف نکرده است؛». k:70: «اگر زمان چهار برابر شود، جابه‌جایی معمول مولکول‌ها چند برابر می‌شود؟» l:55: «اثر گرادیان و زمان‌بندی را با یک عدد بیان می‌کند.»

**58 (UNCLEAR)** z:13, z:15, z:71, z:171, z:209. z:13 «حد کلی» → «حد بالای $T_2$». z:15 condition «میدان ثابت» → «میدان بدون تغییر در زمان، دیفیوژن ناچیز». z:71 «با سهم‌های ۰٫۹ و ۰٫۱» → «که ۰٫۹ و ۰٫۱ از کل پروتون‌ها هستند». z:171 «به ۳۷ درصد می‌رسد» → «به ۳۷ درصد مقدار آغازین می‌رسد». z:209 «این عبارت فقط وقتی همیشه از ۱ بزرگ‌تر نمی‌شود که …» → «برای اینکه این عبارت در هیچ زمانی از ۱ بزرگ‌تر نشود، باید $2/T_2\ge1/T_1$ باشد.»

**59 (UNCLEAR)** Figure labels. `ch12-bloch.tex`: the vertical axis «تقسیم بر $M_0$» has no quantity → «مغناطش تقسیم بر $M_0$»; the grey curve has no name → add «$\lvert\mathbf M\rvert$». `ch12-echo.tex`:40–41 «پیش از $180^\circ$» → «پیش از پالس $180^\circ$», and the same for «پس از». `ch12-phases.tex` runs in time from right to left, `ch12-echo.tex` from left to right: use one direction, that of the time axes.

**60 (UNCLEAR)** Terms, notation and notes on work. m:8, m:17, j:45, z: «شیم» → glossary «شیم‌بندی» («پس از شیم‌بندی»؛ «بهبود شیم‌بندی»). m:17 «بیشتر افت بازگشت‌پذیر است» → «بخش بزرگ‌تر افت بازگشت‌پذیر است». $1/2T_1$ (b:42, b:44, b:48), $1/\pi T_2^{*}$ (d:54) and $T_R/2T_1$ (z:183) need brackets: $1/(2T_1)$, $1/(\pi T_2^{*})$, $T_R/(2T_1)$. j:7 «در منابع خوانده‌شده نبود» → «اندازه‌گیری قابل اعتمادی پیدا نشد»; z:299 delete «منابع در ۲۴ دسامبر ۲۰۲۶ باز شدند.» (no notes on how sources were read).

## New recurring faults, for all writers

1. **«کند» after a noun is read as the verb.** «اثر میدان‌های موضعی کند» → «میدان‌هایی که آهسته تغییر می‌کنند». «حرکت کند» as a fixed name beside «حرکت سریع» is safe.
2. **A foreign name that is a Persian word** (Carr = «کار») gets its first name.
3. **«تا یک‌پنجم کم می‌شود»** can mean "by" or "to" → «به یک‌پنجم … می‌رسد».
4. **«ثابت» of a field: in time or in space?** → «با زمان تغییر نمی‌کند»؛ «در همه نقطه‌ها یکسان است».
5. **Average of times or of rates?** With exchange or several processes the rates $1/T$ are averaged or added; write «آهنگ».
6. **A comparison must share the feature that the lesson teaches.** Constant different rhythms illustrate $T_2'$, not $T_2$. Say where the comparison stops.
7. **«مربع» beside a drawing** reads as the shape → write $(\ldots)^2$.

## Nicknames used as names (for `outline/picture-words.yml`)

| Now | Term |
|---|---|
| مصرف پالس، مغناطش طولی مصرف‌شده | کاهش مغناطش طولی بر اثر پالس |
| فاز رفت و فاز برگشت | فاز پالس گرادیان نخست و دوم |
| علامت از دست رفته | علامت مغناطش طولی در تصویر اندازه |
| حفاظت (CPMG) | حذف متقابل خطای زاویه |
| دام (e:65) | خطای اندازه‌گیری |
| فازها با هم جور نیستند (d:68) | فازها متفاوت شده‌اند |
| پالس سیگنال می‌گیرد | بافت سیگنال می‌دهد |

## For the coordinator

- Echo time: the glossary has «زمان پژواک» but «اکو»، «اکوی اسپینی»، «اکوی گرادیانی»; two glossary definitions also use «پژواک». I recommend «زمان اکو» for the whole book. If «زمان پژواک» stays, use it in lessons k and l and in the figures of this chapter too.
- Glossary: correct "correlation time" (row 3); add "saturation recovery" «اشباع–بازیابی».
- «واهم‌فازشدگی» is taught in b:9 and never used again in the chapter; use it at least in d, e and k.

## Not checked

- Pages 8 to 55 were read as images: no digit, sign or bracket prints on the wrong side in the running text, and no table cells overlap. The HTML version was not seen.
- Sources were not opened; the tissue values were not compared with `outline/facts/`. I recalculated only the numbers needed for a finding.
