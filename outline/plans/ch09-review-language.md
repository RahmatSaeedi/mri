# Chapter 9, review of the Persian editor

**Counts: WRONG 13, MISLEADING 20, UNCLEAR 21, WISH 6 (60 rows).**

Files: `main` = `chapters/09-quantum-spin-density-matrix.qmd`; `a` to `j`, `m`, `z` = `chapters/09/_09-a-results.qmd` and so on.
"…" inside a quotation marks an omission. WRONG means: the sentence, as a Persian reader takes it, says something false
(or the sentence itself is false). A verdict on usual Persian textbook terms marked **(K)** rests only on my knowledge;
no book or web page was opened.
Pages p08 to p46 are the numbers of the image files; the printed page number is one lower.

The chapter is well told: scenes, questions and the return to the table work and should stay. The faults come mostly
from three sources: compounds that are already fixed terms with another meaning, a formula placed directly after a noun,
and probability, result and mean exchanged for one another.

## WRONG

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| W1 | j:39 (key idea) | «بزرگ بودن عدد اسپین به تنهایی تصویر برداری را نقض نمی‌کند؛ آنچه آن را نقض می‌کند، انرژی‌ای است که» | «تصویر برداری» is read as «تصویربرداری» (imaging): "a large spin does not violate imaging". In a book on MRI nobody reads "vector picture". | «اگر عدد اسپین بزرگ‌تر از یک‌دوم باشد، معادله کلاسیک بردار گشتاور هنوز درست است. این معادله وقتی درست نیست که انرژی به $m^2$ نیز بستگی داشته باشد و فاصله ترازها نابرابر شود.» |
| W2 | b:19 | «دو حالت پایه چنین‌اند.» | «حالت پایه» is the fixed Persian term for the **ground state** (K). Here the basis states are meant, and only one of the two is the ground state. | «دو حالت زیر پایه این فضا را می‌سازند. در اولی نتیجه $z$ با قطعیت مثبت و در دومی با قطعیت منفی است:» |
| W3 | g:3 | «نمونه ۱ پیش از پالس، آبی است که مدتی در آهنربا مانده» | Reads "sample 1 is blue before the pulse" (trap of the standard, section 4). | «پیش از پالس، آب نمونه ۱ مدتی در آهنربا مانده و به تعادل گرمایی رسیده است.» |
| W4 | g:61 | «$1.74\times10^{-7}$ طول **میانگین** بردارهای آن‌هاست» | Says "the mean length of their vectors". That mean is 1 (f:40: each vector has length 1). The length of the mean vector is meant. This is the central point of the lesson. | «$1.74\times10^{-7}$ طول **بردار میانگین** آن‌هاست (طول بردار هر پروتون ۱ است)، نه کسری از پروتون‌ها که در سیگنال شرکت دارند.» |
| W5 | g:59 | «پس سیگنال نمونه ۱ به اندازه $P=1.74\times10^{-7}$ بیشینه است.» | Reads "the signal is maximal, by the amount P". The same in z:88 «میانگین عرضی ۰٫۸۷ بیشینه است». | g:59: «پس سیگنال نمونه ۱ برابر است با حاصل‌ضرب $P=1.74\times10^{-7}$ در سیگنال بیشینه.» z:88: «و میانگین مؤلفه عرضی ۸۷ درصد مقدار بیشینه آن است.» |
| W6 | a:72 | «ولی هیچ نتیجه منفردی ۰٫۵ نیست» | Every positive result **is** $0.5\hbar$. The 0.5 of the text is in units of $\hbar/2$, which is not said. | «اگر نتیجه‌ها را در یکای $\hbar/2$ بنویسیم، هر نتیجه $+1$ یا $-1$ است و میانگین آن‌ها $(75-25)/100=0.5$، یعنی همان $\cos60^\circ$ است. هیچ نتیجه منفردی برابر این میانگین نیست.» |
| W7 | f:7 | «خط روی نمادها یعنی میانگین روی همه اسپین‌های گروه» | The same formula contains two bars: $\bar a$ is the conjugate, $\overline{a\bar a}$ the mean. As written, $\bar a$ is a mean as well. | «در این ماتریس دو نوع خط هست: خط کوتاه روی یک حرف، مانند $\bar a$، مزدوج آن است و خط بلند روی یک حاصل‌ضرب، مانند $\overline{a\bar b}$، میانگین آن روی همه اسپین‌های گروه:» |
| W8 | f:61 | «دو برچسب روی ظرف‌ها فقط درباره روش ساختن آن‌هاست.» | The only labelled jars of the lesson are those of f:3, and these **are** distinguishable. The sentence contradicts the opening. | «اگر مخلوط الف و مخلوط ب در دو ظرف باشند، برچسب ظرف‌ها فقط می‌گوید هر مخلوط چگونه ساخته شده است. این با دو ظرف آغاز درس فرق دارد: ماتریس چگالی آن دو ظرف متفاوت بود.» |
| W9 | b:61 | «**فاز نسبی** ([relative phase]{.ltr}) میان $b$ و $a$ را هر اندازه‌گیری در راستای $x$ یا $y$ نشان می‌دهد.» | One measurement gives only + or −, and the $x$ measurements alone do not fix the phase (the example at b:52 gives 0.50, like many other states). | «ولی احتمال نتیجه‌ها در راستاهای $x$ و $y$ به **فاز نسبی** ([relative phase]{.ltr})، یعنی اختلاف فاز $b$ و $a$، بستگی دارد. با تعداد زیادی اندازه‌گیری در این دو راستا، روی اسپین‌هایی با حالت یکسان، می‌توان آن را به دست آورد.» |
| W10 | b:25 (heading) | «فاز نسبی، نتیجه راستاهای دیگر را تعیین می‌کند» | The phase determines the **probability**, not the result; the chapter's main distinction is lost in a heading. | «فاز نسبی و احتمال نتیجه‌ها در راستاهای دیگر» |
| W11 | d:21 (heading) | «دو دامنه با دو آهنگ می‌چرخند» | d:45 says the opposite: one rate (half the Larmor frequency), two senses. | «دو دامنه با یک آهنگ و در دو سوی مخالف می‌چرخند» |
| W12 | e:46 | «هر دو از فاز نسبی حالت به دست می‌آید، و فاز نسبی را فاز پالس تعیین می‌کند.» | "Both" includes the angle of the largest signal. That follows from the moduli, $2\lvert a\rvert\lvert b\rvert=\lvert\sin\alpha\rvert$, not from the phase. | «زاویه‌ای که در آن سیگنال بیشینه است از حاصل‌ضرب اندازه دو دامنه به دست می‌آید. فاز آغازین سیگنال را فاز نسبی دو دامنه تعیین می‌کند، و این فاز نسبی به فاز پالس بستگی دارد.» |
| W13 | main:19 (caption) | «ستون نخست در هر سه نمونه یکسان است. جای خالی‌ها در پایان فصل پر می‌شود.» | The first printed column holds the names of the samples, which differ. There are no blanks but question marks, and the plural is «جاهای خالی». | «احتمال نتیجه مثبت برای مؤلفه $z$ در هر سه نمونه یکسان است. مقدارهایی که با علامت پرسش نشان داده شده‌اند، در پایان فصل می‌آیند.» |

## MISLEADING

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| M1 | main:9 | «نوعی هیدروژن که دو پروتون هر مولکول آن حالت ویژه‌ای دارند» | «حالت ویژه» is the eigenstate (K), beside «مقدار ویژه» and «بردار ویژه» of the same chapter. Likewise d:7 «این هامیلتونی ویژه را». | main:9: «نوعی هیدروژن که در آن دو پروتون هر مولکول یک حالت مشترک معین دارند؛ درس هشتم آن را معرفی می‌کند.» d:7: «ماتریس انرژی را **هامیلتونی** ([Hamiltonian]{.ltr}) می‌نامند. هامیلتونی گشتاور مغناطیسی در میدان، **هامیلتونی زیمان** ([Zeeman Hamiltonian]{.ltr}) نام دارد:» |
| M2 | i:19, i:20, i:22 | «دو گروه متیل به اندازه … از میانگین فاصله می‌گیرند» | «گروه متیل» is the chemical group, used two paragraphs earlier. Reads "the two methyl groups of the molecule". Lactate has one. Also: distance of what? | Before the list: «مولکول‌ها را به دو دسته تقسیم می‌کنیم: در یکی نتیجه $z$ همسایه مثبت و در دیگری منفی است.» i:19: «در نیمه نخست، فاز سیگنال متیل در این دو دسته به اندازه $\pm2\pi\tfrac J2\cdot\tfrac{T_E}{2}=\pm\tfrac{\pi JT_E}{2}$ از فاز میانگین فاصله می‌گیرد.» i:20: «فاز هر دو دسته … بسامد هر دسته». i:22: «میانگین دو دسته». |
| M3 | a:62 | «مؤلفه برداری به طول $\hbar/2$ در راستایی با زاویه $\theta$» | «مؤلفه برداری» is read as "vector component"; then the component has length $\hbar/2$. | «برداری به طول $\hbar/2$ در جهت $z$ در نظر بگیرید. مؤلفه آن در جهتی که با $z$ زاویه $\theta$ می‌سازد، $\tfrac{\hbar}{2}\cos\theta$ است. آزمایش نشان می‌دهد که **میانگین** تعداد زیادی نتیجه همین مقدار است.» |
| M4 | a:78, a:85, z:31, z:35 | «در راستایی با زاویه ۱۲۰ درجه نسبت به $z$ اندازه‌گیری شود، احتمال نتیجه مثبت چقدر است» | The book's own rule: «راستا» is a line, «جهت» has a sense. The line at 120° is also the line at 60°, and "positive" gives 0.25 or 0.75. Every sentence with an angle and "positive" needs «جهت». | After a:43 add: «نتیجه مثبت در یک جهت یعنی مؤلفه اسپین در همان جهت $+\hbar/2$ است. اگر جهت را وارونه بگیریم، نتیجه مثبت و منفی جابه‌جا می‌شوند.» a:85: «اگر اکنون مؤلفه آن در جهتی که با $z$ زاویه ۱۲۰ درجه می‌سازد اندازه‌گیری شود، …». The same change in the other three places. |
| M5 | a:72 | «در ۶۰ درجه از هر ۱۰۰ نتیجه، به طور میانگین» | Garden path: "in 60 degrees out of every 100". | «برای $\theta=60$ درجه، از هر ۱۰۰ نتیجه به طور میانگین ۷۵ نتیجه مثبت و ۲۵ نتیجه منفی است.» |
| M6 | a:7, d:7, j:7 | «انرژی گشتاور $\boldsymbol\mu$ در میدان $-\boldsymbol\mu\cdot\mathbf B$ است»؛ «انرژی ترازها در میدان $-m\hbar\omega_0$ است» | A formula directly after «میدان» is read as the value of the field: "in the field $-m\hbar\omega_0$". | a:7: «گشتاور $\boldsymbol\mu$ در میدان $\mathbf B$ انرژی $-\boldsymbol\mu\cdot\mathbf B$ دارد.» d:7: «گشتاور مغناطیسی $\boldsymbol\mu$ در میدان $\mathbf B$ انرژی $-\boldsymbol\mu\cdot\mathbf B$ دارد.» j:7: «تراز $m$ در میدان مغناطیسی انرژی $-m\hbar\omega_0$ دارد و هر سه فاصله یکسان است» |
| M7 | a:3 | «میدان آن در راستای عمود بر باریکه به تندی تغییر می‌کرد» | «به تندی» with an imperfect verb reads as fast in **time**. | «میدان آن در راستای عمود بر باریکه یکنواخت نبود و اندازه آن از نقطه‌ای به نقطه دیگر بسیار تغییر می‌کرد» |
| M8 | a:27, a:43 | «ذره‌ای با این ویژگی را اسپین یک‌دوم می‌نامند.» | «اسپین» was just defined as a **property** («ویژگی خود ذره»). From here on it is the particle («یک اسپین», «گروه اسپین‌ها») and nobody says so. | «چنین ذره‌ای را ذره‌ای با اسپین یک‌دوم می‌نامند. در این کتاب خود ذره را هم، برای کوتاهی، «یک اسپین» می‌نامیم؛ «تعداد زیادی اسپین» یعنی تعداد زیادی ذره از این نوع.» |
| M9 | e:3 | «هر چه پروتون بیشتری بالا برود، سیگنال قوی‌تر است.» | In this chapter «بالا» is the direction ↑, and that is the **lower** level (d:13 warns of exactly this). | «هر چه پروتون بیشتری به تراز بالاتر برود، سیگنال قوی‌تر است.» |
| M10 | e:25 | «همه در **یک** حالت‌اند، و جهت آن حالت عرضی است.» | «حالت عرضی» is read as one phrase: "the direction of that is the transverse state". | «همه در **یک** حالت‌اند و جهت این حالت در صفحه عرضی است.» |
| M11 | e:44, e:46 | «کدام بخش تصویر فوتون درست است»؛ «تصویر فوتون می‌گوید» | In a book on imaging: "image of a photon". | Heading: «توصیف پالس با فوتون: کدام بخش آن درست است». Text: «در توصیف پالس با فوتون، انرژی هر فوتون، $\hbar\omega$، باید برابر با فاصله دو تراز، $\hbar\omega_0$، باشد.» Also a:83 «تصویر عقربه» → «فرض عقربه»; h:48 «با این تصویر» → «با این فرض». |
| M12 | d:49, `ch09-phases.tex`:33 | «این چرخش جهت میانگین اسپین به دور میدان، با زاویه ثابت، حرکت تقدیمی است» | «جهت میانگین» reads "average direction" (an average of directions). The direction of the mean vector is meant. | d:49: «بردار میانگین اسپین با زاویه ثابت به دور راستای میدان می‌چرخد. این چرخش، حرکت تقدیمی است.» Figure: `{بردار میانگین\\در صفحه $xy$}`. Caption d:47: «ولی بردار میانگین اسپین ۱۸۰ درجه می‌چرخد». |
| M13 | d:45, d:47 | «هر دامنه با **نصف** بسامد لارمور می‌چرخد، یکی پادساعتگرد و دیگری ساعتگرد.» | Two rotations in one paragraph: a number in the complex plane and a vector in space. The figure draws both as the same dials. | «هر دامنه یک عدد مختلط است و در **صفحه مختلط** با نصف بسامد لارمور می‌چرخد، یکی پادساعتگرد و دیگری ساعتگرد. جهت اسپین در **فضا** با تفاوت این دو فاز، یعنی با خود بسامد لارمور، می‌چرخد.» Caption: «دو سطر بالا صفحه مختلط و سطر پایین صفحه $xy$ است.» |
| M14 | d:53 | «@eq-ch09-phases پاسخ هادی را در خود دارد.» | "Hadi's answer": Hadi asked. | «پاسخ پرسش هادی در @eq-ch09-phases است.» |
| M15 | e:56 (key idea) | «ولی اسپین‌ها در یک حالت عرضی مشترک‌اند» | Reads "the spins share a transverse state (have it in common)". The condition is also lost: it is true only if all started in ↑, and water does not. | «اگر همه اسپین‌ها پیش از پالس ۹۰ درجه در حالت $\lvert{\uparrow}\rangle$ باشند، پس از آن همه در یک حالت‌اند که جهت آن در صفحه عرضی است. احتمال دو تراز برابر است و سیگنال با $\lvert\bar ab\rvert$ متناسب است.» |
| M16 | f:26 | «انسجام دو شرط دارد. هر اسپین باید هر دو دامنه را داشته باشد، و فاز نسبی اسپین‌های مختلف باید به هم نزدیک باشد.» | Neither is necessary. Exercise 9 (phases over 180°) and example 3 (a quarter in ↑) of this chapter disprove it. | «انسجام وقتی ناصفر است که دست‌کم بخشی از اسپین‌ها هر دو دامنه را داشته باشند و فازهای نسبی آن‌ها چنان پخش نشده باشد که میانگین صفر شود.» |
| M17 | f:65 (key idea) | «درایه‌های قطری، جمعیت‌ها و درایه‌های غیرقطری، انسجام‌اند» | Read as a list of three things that are all coherence. | «درایه‌های قطری آن جمعیت‌ها هستند و درایه‌های غیرقطری آن انسجام را نشان می‌دهند.» |
| M18 | g:21 | «ولی توصیف دوم با حرکت پروتون‌ها در پالس بهتر می‌خواند» | The sentence before says that the two descriptions predict the same. «بهتر می‌خواند» then claims better agreement with facts. | «هیچ آزمایشی میان این دو توصیف فرق نمی‌گذارد. با توصیف دوم فقط تصور کردن پالس آسان‌تر است: پالس همه جهت‌ها را با هم می‌چرخاند [@williamson2019spins].» (Expert: check what the source claims.) |
| M19 | h:87 (key idea), main:34 | «حالت دو اسپین را در حالت کلی نمی‌توان با دو بردار توصیف کرد» | «حالت» as quantum state and as "case" in one clause; main:34 «از ساده‌ترین حالت آغاز می‌کنیم» is read as a quantum state. | h:87: «حالت مشترک دو اسپین را همیشه نمی‌توان با دو بردار توصیف کرد؛ …». main:34: «از ساده‌ترین مسئله آغاز می‌کنیم …» |
| M20 | h:81 (caption), h:76, h:77 | «سه سطر آخر به ماتریس چگالی نیاز دارد» | The third row itself says «بردار، فقط برای زمان کوتاه». In h:76 the column «معیار» holds a reference and a remark, not a criterion. | Caption: «بردار کلاسیک برای بخش بزرگی از تصویربرداری کافی است؛ دو سطر آخر، و سطر سوم در زمان‌های بلند، به ماتریس چگالی نیاز دارد.» h:77: «بردار اگر $Jt\ll1$؛ در غیر این صورت ماتریس چگالی جفت». h:76, column 3: «مدل $T_1$ و $T_2$ با اندازه‌گیری بخواند (@sec-ch12)» |

## UNCLEAR

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| U1 | a:49 and the whole chapter | «نتیجه $z$ آن‌ها مثبت بود» | «نتیجه $z$», «نتیجه $x$», «اندازه‌گیری $z$» are nicknames that are never introduced, and they stand in tables, captions and key ideas. | After a:43 add: «برای کوتاهی، نتیجه اندازه‌گیری مؤلفه $z$ اسپین را «نتیجه $z$» می‌نامیم؛ «نتیجه $x$» و «نتیجه $y$» نیز همین‌طور.» |
| U2 | a:43 | «برای پروتون $\gamma\hbar/2=1.41\times10^{-26}$ ژول بر تسلا است.» | The quantity is not named. | «پس اندازه مؤلفه گشتاور مغناطیسی پروتون در هر اندازه‌گیری $\gamma\hbar/2=1.41\times10^{-26}$ ژول بر تسلا است. این مقدار برای الکترون ۶۵۸ برابر است.» |
| U3 | a:19 to a:25 | «اتم با سرعت ۶۶۰ متر بر ثانیه در ۵۳ میکروثانیه از آهنربا می‌گذرد:» | The colon announces a time; a length follows. The displayed line has no name on its left side. | «اتم با سرعت ۶۶۰ متر بر ثانیه در ۵۳ میکروثانیه از آهنربا می‌گذرد. دو لکه در دو سوی مخالف منحرف می‌شوند، پس فاصله آن‌ها دو برابر انحراف هر کدام است:» Then delete «ضریب ۲ برای دو لکه است.» |
| U4 | a:62 | «این احتمال را می‌توان با شمردن به دست آورد. آزمایش نشان می‌دهد که» | Announces counting, but the derivation starts from the mean. | «این احتمال را از میانگین نتیجه‌ها به دست می‌آوریم.» (then the text of M3) |
| U5 | b:3, b:57 | «برگه هادی برای هر سه یک چیز می‌گوید: ۰٫۵» | No sheet was mentioned. | «روش هادی برای هر سه یک عدد می‌دهد: ۰٫۵.» b:57: «با آنکه در روش هادی فقط عدد ۰٫۶۴ نوشته می‌شد» |
| U6 | b:5 | «همین کمبود را نشان می‌دهد. ستون $z$ در سه گروه یکسان است» | The reader looks for Maryam's three protons; the figure has no $+y$ but a mixture. Which three groups? | «@fig-ch09-axes همین کمبود را برای چهار گروه پروتون نشان می‌دهد. احتمال نتیجه $z$ مثبت در سه گروه سمت چپ یکسان است، ولی احتمال نتیجه $x$ مثبت در آن‌ها، از راست به چپ، ۱، صفر و یک‌دوم است.» |
| U7 | b:11 | «آن را دامنه احتمال می‌نامیم» | A key term of the chapter without bold and English name, and not in the glossary; later «دامنه» also means the amplitude of the signal (g:59, i:3). | «آن را **دامنه احتمال** ([probability amplitude]{.ltr}) می‌نامیم» and once: «در این فصل «دامنه» بدون نام دیگر، همین دامنه احتمال است.» |
| U8 | b:35 | «این‌ها قاعده‌هایی است که با آزمایش می‌خواند» | Three columns are states, not rules. | «این سه ستون را فعلاً می‌پذیریم. احتمال‌هایی که از آن‌ها به دست می‌آید با آزمایش سازگار است، و درس بعد نشان می‌دهد که هر سه از یک الگو پیروی می‌کنند.» |
| U9 | b:61 | «از چهار عدد حقیقی دو مؤلفه، فقط دو عدد می‌ماند» | Where the other two went is not said (one: the free overall phase; the other: the sum of probabilities). | «دو مؤلفه مختلط چهار عدد حقیقی دارد. انتخاب فاز کلی یکی از آن‌ها را و شرط $\lvert a\rvert^2+\lvert b\rvert^2=1$ یکی دیگر را تعیین می‌کند. دو عدد می‌ماند: اندازه $b$ و فاز آن.» |
| U10 | c:7, e:9 | «اگر جهت قطعی اسپین با $z$ زاویه $\theta$ داشته باشد»؛ «دو حالتی که در راستای میدان قطعی‌اند» | A direction or a state is not "definite"; a result is. «جهت قطعی» is an unexplained nickname. | c:7: «جهتی را در نظر بگیرید که نتیجه اندازه‌گیری در آن با قطعیت مثبت است. اگر این جهت با $z$ زاویه $\theta$ داشته باشد، …» e:9: «دو حالتی که نتیجه اندازه‌گیری در راستای میدان برای آن‌ها قطعی است، فقط فاز می‌گیرند» |
| U11 | c:15 (caption), c:70 (key idea) | «در آن جهت نتیجه اندازه‌گیری قطعی است» | Also true of the opposite direction. The sign makes the correspondence one to one. | «در آن جهت، نتیجه اندازه‌گیری با قطعیت مثبت است» |
| U12 | c:45, f:33, g:31 | «ما می‌نویسیم «میانگین».» | One word for the mean over results (c), over spins (f, bar) and over both ($\langle\hat A\rangle$ in f). In g:31 «میانگین $\mathbf P$ روی گروه» averages a quantity that is already the mean. | f:30: «این میانگین هم روی نتیجه‌ها و هم روی اسپین‌های گروه است.» g:31: «این معادله برای بردار میانگین هر اسپین، $\langle\boldsymbol\sigma\rangle$، درست است. اگر همه اسپین‌ها در یک میدان باشند، میانگین این بردارها روی گروه، یعنی $\mathbf P$، نیز همان معادله را دارد، چون معادله خطی است:» |
| U13 | e:27 to e:42, table 9.2, table 9.5, figures 9.6 | «میانگین عرضی»؛ «احتمال تراز بالاتر» | Nicknames in a heading, table, figure and caption: "transverse mean", "probability of the upper level". | «میانگین مؤلفه عرضی اسپین»؛ «احتمال یافتن پروتون در تراز بالاتر». In the figure: «مؤلفه عرضی»، «احتمال در تراز بالاتر». |
| U14 | e:52 | «جهت اسپین پس از ۳۶۰ درجه به جای خود بازمی‌گردد، ولی خود ستون حالت پس از ۷۲۰ درجه.» | The second clause has no verb and can mean "but the column itself is after 720°". | «جهت اسپین پس از ۳۶۰ درجه به جای نخست خود بازمی‌گردد، ولی ستون حالت فقط پس از ۷۲۰ درجه دوباره همان ستون آغازین می‌شود.» |
| U15 | f:40 | «میانگین سه ماتریس پاؤلی روی گروه را مؤلفه‌های برداری به نام» | A fixed matrix has no mean over a group; and «مؤلفه‌های برداری» again reads "vector components". | «میانگین نتیجه‌ها روی گروه را در سه راستا، در یکای $\hbar/2$، با $P_k=\operatorname{Tr}(\boldsymbol\rho\sigma_k)$ نشان می‌دهیم. $P_x$، $P_y$ و $P_z$ مؤلفه‌های یک بردارند که **بردار قطبش** ([polarization vector]{.ltr}) یا **بردار بلاخ** ([Bloch vector]{.ltr}) نام دارد.» |
| U16 | f:46 | «تفاوت دو جمعیت $P_z$ و دو برابر درایه پایین‌چپ، $P_x+iP_y$ است.» | "The difference of two populations $P_z$ and twice …". | «تفاوت دو جمعیت برابر است با $P_z$. درایه پایین‌چپ برابر است با $\tfrac12(P_x+iP_y)$.» |
| U17 | h:15 | «در آن $ac=0$ و $bd=0$ است، پس اگر حاصل‌ضرب بود، $ad$ یا $bc$ هم صفر می‌شد» | $a,b,c,d$ do not exist for this state; the argument uses them before the assumption. «حاصل‌ضرب» of what? | «دامنه‌های ${\uparrow}{\uparrow}$ و ${\downarrow}{\downarrow}$ در آن صفر است. اگر این حالت حاصل‌ضرب دو حالت جداگانه بود، $ac=0$ و $bd=0$ می‌شد. آنگاه $ad$ یا $bc$ هم صفر بود، ولی دامنه‌های ${\uparrow}{\downarrow}$ و ${\downarrow}{\uparrow}$ هر دو ناصفرند.» |
| U18 | h:51 | «دو نتیجه وقتی مخالف‌اند که هر پروتون نتیجه هم‌جهت با خود یا هر دو نتیجه مخالف خود را بدهند» | «هر … یا هر دو …» cannot be parsed; "opposite to itself". And «جهت … را $\theta$ بگیرید» gives a direction the name of an angle. | «زاویه جهت پروتون اول با $z$ را $\theta$ می‌نامیم؛ جهت پروتون دوم مخالف آن است. دو نتیجه در دو صورت مخالف‌اند: یا اولی مثبت و دومی منفی است، با احتمال $\cos^4(\theta/2)$، یا اولی منفی و دومی مثبت، با احتمال $\sin^4(\theta/2)$. جمع دو احتمال:» |
| U19 | h:44, i:9, i:32 (headings) | «چرا هیچ مجموعه‌ای از بردارها این کار را نمی‌کند»؛ «همسایه‌ای که خود نیز می‌چرخد»؛ «کدام بردار این را نشان می‌دهد» | Riddles: «این کار», «این», "neighbour" have no owner in a heading. | h:44: «بردارهای جداگانه نتیجه‌های همیشه مخالف را توضیح نمی‌دهند». i:9: «پالس ۱۸۰ درجه پروتون همسایه را نیز وارونه می‌کند». i:32: «چرا یک بردار میانگین برای برهم‌کنش $J$ کافی نیست». |
| U20 | i:34 | «ولی یک بردار میانگین نمی‌گوید که کوتاه شدن آن برگشت‌پذیر است. آن بخش که در میانگین متیل دیده نمی‌شود، در ۹ عدد رابطه دو اسپین ذخیره شده است و بعد بازمی‌گردد» | Three unclear pronouns; "stored" and "returns" without a subject the reader knows. | «تا پیش از پالس ۱۸۰ درجه می‌توان متیل را با دو بردار دنبال کرد، یکی برای هر نتیجه $z$ همسایه. اگر فقط میانگین این دو بردار را نگه داریم، می‌بینیم که کوتاه می‌شود، ولی نمی‌توانیم پیش‌بینی کنیم که دوباره بلند می‌شود. برای این پیش‌بینی، آن ۹ عدد هم لازم است که رابطه نتیجه‌های دو اسپین را نشان می‌دهد (@sec-ch09-derivations).» |
| U21 | j:11, j:17, j:35 | «توزیع بار هسته‌ای با $I>\tfrac12$»؛ «$\omega_Q$ اندازه جابه‌جایی است»؛ «اثر آن میانگین می‌گیرد … دو خط کناری در آن می‌تواند تندتر از خط میانی فروبنشیند» | "Nuclear charge distribution"; displacement of what; an effect does not "take an average" and a line does not "subside". | j:11: «بار الکتریکی هسته‌هایی که $I>\tfrac12$ دارند، ممکن است توزیع کروی نداشته باشد.» j:17: «$\omega_Q$ مقدار تغییر بسامد دو خط کناری است و …» j:35: «در آب آزاد میانگین این تغییرها صفر است و خط‌های جدا دیده نمی‌شود. ولی همین تغییرها واهلش سدیم را سریع می‌کند. در بافت، سیگنال دو خط کناری می‌تواند سریع‌تر از سیگنال خط میانی واپاشی کند.» |

## WISH

| No. | Place | Now | Problem | Corrected, ready to paste |
|---|---|---|---|---|
| S1 | d:59, f:7, i:50, j:5, j:23, z:19 | «پروتون تنهایی که»؛ «یک اسپین تنها»؛ «یک هسته تنها هم»؛ «در میدان مغناطیسی تنها» | «تنها» = only / alone (brief, fault 3). | «یک پروتون آزاد که»؛ «یک اسپین»؛ «حتی یک هسته به بیش از یک بردار نیاز دارد»؛ «وقتی فقط میدان مغناطیسی هست» |
| S2 | z:35, z:75 (ت) | «نتیجه‌های مثبت نگه داشته می‌شود»؛ «مخلوطی از آب با قطبش ۲۰ درصد» | Particles are kept, not results. «مخلوط» is the statistical mixture in this chapter; here it reads "a mixture of water". | «فقط ذره‌هایی که نتیجه مثبت داده‌اند نگه داشته می‌شوند»؛ «آب با قطبش ۲۰ درصد» |
| S3 | z:104 | «دومی $i$ برابر اولی است» | «برابر» beside a symbol (brief). | «ستون دوم حاصل‌ضرب $i$ در ستون اول است؛ پس فقط فاز کلی فرق دارد.» |
| S4 | z:178, z:181, z:192 | «با هر سه مؤلفه جابه‌جا می‌شود»؛ «در گروه‌هایی با حالت یکسان»؛ «معادله بردار بسته نیست» | "Is moved with"; groups or spins with equal states; «بسته» is never explained. | «جابه‌جاگر $\hat S^2$ با هر سه مؤلفه صفر است»؛ «روی اسپین‌هایی با حالت یکسان»؛ «معادله بردار به تنهایی حل نمی‌شود: آهنگ تغییر میانگین اسپین ۱ به میانگین یک **حاصل‌ضرب** بستگی دارد.» |
| S5 | d:70 | «نه اینکه پروتون پیش از اندازه‌گیری کجاست»؛ «حالت پایا» | "Where" suggests a place. «حالت پایا» is the glossary's *steady state* (Ch 5, 12); here the *stationary state* is meant. | «نه اینکه پروتون پیش از اندازه‌گیری در کدام حالت بوده است»؛ «به این دلیل هر یک از آن‌ها را **حالت مانا** ([stationary state]{.ltr}) می‌نامند.» (K: «حالت مانا» and «حالت ایستا» are both in use) |
| S6 | c:3, c:5 | «روی کمربند توپ بگذارید»؛ «دو زاویه یک حالت» | «کمربند» for the equator; the heading reads "two angles of one state". | «روی خط استوای توپ بنویسید»؛ «توصیف حالت با دو زاویه» |

## Glossary changes

| Row | Now | Problem | Proposal |
|---|---|---|---|
| 123 coherence | «انسجام»: «… همبستگی فاز میان حالت‌ها.» | **Decision for the coordinator.** The usual word of Persian physics is «همدوسی» (K). «انسجام» is the cohesion of a text or team. The book already writes «همدوس»/«ناهمدوس» (Ch 6, 15, 16) and «مسیرهای همدوسی» for coherence pathways (Ch 16), and «انسجام» in Ch 43 (cache) and Ch 49. | «همدوسی»: «درایه غیرقطری ماتریس چگالی؛ میانگین $b\bar a$ روی گروه، که با مغناطش عرضی متناسب است.» In Ch 9 it stands in 25 places; no figure label contains it. |
| 536 relative phase | «در اندازه‌گیری دیده می‌شود» | See W9. | «اختلاف فاز دو دامنه احتمال؛ احتمال نتیجه‌ها در راستاهای $x$ و $y$ به آن بستگی دارد.» |
| 126 Ehrenfest theorem | «تحول کلاسیک‌گونه مقادیر چشم‌داشتی» | The chapter proves an exact relation with a commutator, not something "classical-like". | «آهنگ تغییر مقدار چشم‌داشتی یک کمیت برابر است با میانگین جابه‌جاگر هامیلتونی و آن کمیت، ضرب در $i/\hbar$.» |
| 136 polarization vector | «جهت و اندازه مغناطش … را می‌دهد» | It is dimensionless; the magnetization is $n\gamma\hbar/2$ times it. | «میانگین بردارهای یکه اسپین‌های گروه؛ طول آن میان صفر و ۱ است و مغناطش با آن متناسب است.» |
| 140 purity | «میزان نابودی آمیختگی» | "Degree of destruction of mixedness": wrong and unreadable. | «ردّ مربع ماتریس چگالی؛ برای حالت ناب ۱ و برای حالت آمیخته کمتر از ۱.» («خلوص» is also common, K) |
| 141 quadrupole moment | «توزیع نااسفروار بار هسته‌هایی …» | The moment is a **measure**, not the distribution; «نااسفروار» is not a word. | «سنجه انحراف توزیع بار الکتریکی هسته از کروی بودن؛ فقط برای اسپین بزرگ‌تر از یک‌دوم ناصفر است.» |
| 129 global phase | «فاز مشترک بی‌اثر بر مقادیر مشاهده‌پذیر» | Common to what? | «فاز مشترک همه دامنه‌های یک حالت؛ بر احتمال هیچ نتیجه‌ای اثر ندارد.» |
| 137 populations | «احتمال اشغال ترازها» | The chapter says "probability of the result" and argues against "occupied" levels. | «درایه‌های قطری ماتریس چگالی؛ احتمال یافتن اسپین در هر تراز.» |
| 122, 125, 133 | «عملگر چگالی» in the definitions | The chapter uses «ماتریس چگالی» throughout. | Use «ماتریس چگالی» in the definitions. |
| 146 Zeeman Hamiltonian | «انرژی برهم‌کنش …» | Row 538 says a Hamiltonian is a matrix. | «هامیلتونی گشتاور مغناطیسی در میدان مغناطیسی.» |
| new | probability amplitude | Used in every lesson, missing. | «دامنه احتمال»: «عدد مختلطی که مربع اندازه آن احتمال یک نتیجه است.», first_chapter 9 |
| new | stationary state | Collides with row 438 (steady state). | «حالت مانا»: «حالتی که در میدان ثابت فقط فاز کلی آن تغییر می‌کند.», first_chapter 9 |

Terms that I find usual in Persian quantum mechanics (K): بردار حالت، برهم‌نهی، ماتریس‌های پاؤلی (also «پائولی»)، جابه‌جاگر، حالت ناب،
حالت آمیخته، درهم‌تنیده، حالت تکتایی، مقدار چشم‌داشتی (also «مقدار انتظاری»)، شکافت زیمان، عملگر تحول.

## Print faults

1. **Figure 9.4 (p16):** the dashed equator is wider than the sphere and leaves it on the left and on the right. An equator
   touches the outline from inside. Text and caption also speak of $\lvert{-x}\rangle$, which the figure does not show.
2. **Figure 9.7 (p26):** no $z$ axis and no names of directions; the caption does not say what the thin arrows and the fractions are.
   Add an axis $z$ and: «پیکان‌های نازک جهت اسپین‌ها و عدد کنار هر کدام کسر اسپین‌های آن جهت است.»
3. **Figure 9.9 (p31):** neither the caption nor the drawing says what the height of the bars is. Begin the caption with
   «ارتفاع هر ستون احتمال نتیجه‌های مخالف برای دو پروتون یک مولکول است.»
4. **Figure 9.6 (p22), caption:** the transverse curve is also largest at 270°. Write «در ۹۰ و ۲۷۰ درجه بیشینه و در ۱۸۰ درجه صفر است».
5. **Figure 9.2 (p11):** the labels $-x$ and $-z$ touch the bars that stop the beam. Move them 2 mm to the right. The meaning of the stop bar is not said.
6. **Figure 9.8 (p28):** the entries of the matrices are the smallest text of the chapter, probably below 8 pt in print; please measure.
7. **Tables 9.3 and 9.5 (p32, p39):** no cells touch, but rows with two or three lines follow each other without space, so the
   rows are hard to separate. A little space between rows helps.
8. **p45:** the file name `companion/ch09/spin.py` is printed; the brief says no project file names in print.
9. Units after a formula: i:30 `$T_E=1/J=143$ میلی‌ثانیه`, d:19 and others. The equality is false without the unit. Rule of the brief: `$T_E=1/J=143\ \text{ms}$`.
10. Mixed Persian and Latin: the order is right on all pages that I saw, including kets, signed numbers and the arrows ↑↓.

## NEW recurring faults, for all writers

1. **An adjective makes a fixed term.** «حالت پایه» is the ground state, «حالت ویژه» the eigenstate, «بار هسته‌ای» the nuclear
   charge, «تصویر برداری» is read as imaging. For "basis", "special", "charge of a nucleus", "vector picture" rebuild the phrase.
2. **A formula directly after a noun becomes its value.** «انرژی در میدان $-m\hbar\omega_0$ است» → «انرژی تراز $m$ در میدان، $-m\hbar\omega_0$ است»
   or, better, «تراز $m$ در میدان انرژی $-m\hbar\omega_0$ دارد».
3. **The mean of lengths is not the length of the mean.** «طول میانگین بردارها» → «طول بردار میانگین»؛ «جهت میانگین» → «جهت بردار میانگین».
4. **«به اندازه X بیشینه است», «X بیشینه است»** say "is maximal" → «X برابر مقدار بیشینه است» (X a number) or «… درصد مقدار بیشینه است».
5. **«مؤلفه برداری به طول …»** reads "vector component". Introduce the vector first, then its component.
6. **A positive or negative result needs «جهت», not «راستا».** An angle above 90° has no meaning for a line.
7. **A cause fixes the probability, not the result.** In every heading and key idea ask: result, probability or mean?
8. **Two bars in one formula** (conjugate and mean), or any mark with two meanings: explain both at the same place.
9. **A technical meaning of an everyday word used for people and matter in the same paragraph** («گروه»: the team, the spins, methyl).

## Nicknames for `outline/picture-words.yml`

```yaml
  - {word: 'تصویر برداری', term: 'معادله برداری؛ توصیف با بردار (تصویربرداری = imaging)'}
  - {word: 'دو حالت پایه', term: 'دو حالتی که پایه فضا را می‌سازند (حالت پایه = ground state)'}
  - {word: 'تصویر فوتون', term: 'توصیف پالس با فوتون'}
  - {word: 'میانگین عرضی', term: 'میانگین مؤلفه عرضی اسپین'}
  - {word: 'احتمال تراز بالاتر', term: 'احتمال یافتن پروتون در تراز بالاتر'}
  - {word: 'جهت قطعی', term: 'جهتی که نتیجه اندازه‌گیری در آن با قطعیت مثبت است'}
  - {word: 'جهت میانگین', term: 'جهت بردار میانگین'}
  - {word: 'طول \*{0,2}میانگین', term: 'طول بردار میانگین'}
  - {word: 'کمربند (?:توپ|کره)', term: 'استوای کره'}
  - {word: 'دو گروه متیل', term: 'دو دسته مولکول، با نتیجه مثبت یا منفی همسایه'}
```

Run each on the whole book first; I did not.

## Not checked

- No Persian textbook, dictionary or web page was opened: all verdicts marked (K) are from knowledge.
- Numbers, sources and citations (task of the expert). W4, W6, W9, W11, W12 and M16 touch the physics; I derived them from
  formulas printed in the chapter. M18 depends on what Williamson 2019 says; I did not open it.
- The new sentences were not rendered. The print seen is `_render/accept-ch09`, p08 to p46; text sizes were judged by eye.
- The HTML version, the alignment with Chapters 10 to 12 and the plan of the chapter were not compared.
- «درس ششم», «درس هشتم» (main:34, M1) follow the count in the map, but the printed headings are numbered 9.7 and 9.9. The brief prefers
  labels to counts; I left it as one remark.
