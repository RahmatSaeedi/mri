# Chapter 34, review of the Persian editor

**Counts:** 13 WRONG, 22 MISLEADING, 17 UNCLEAR, 5 WISH; 57 rows.

`main` is `chapters/34-rf-receive-arrays-lna.qmd`; `h:34` is line 34 of `chapters/34/_34-h-protect.qmd`, and so on for `a` to `m` and `z`.
Corrected text is ready to paste; «…» at an end means that the rest of the sentence stays, with its references.

**General judgement.** The Persian is short and calm, and the opening, the guess and the honest limits should stay. The faults form five
families: (1) a quantity called by the name of another; (2) safety sentences that describe where they should forbid; (3) «می‌بیند», «می‌ارزد» and
«از دست می‌رود» used as terms; (4) «N برابر کم»; (5) the word for decoupling. Rows use the present words «واهم‌بندی» etc. only where they quote.

## The word for decoupling (whole book): replace «واهم‌بندی» by «کاهش کوپلاژ»

- **Not natural beside «کوپلاژ».** The book says «کوپلاژ» for the thing and then uses a word with no visible link to it for its removal. A reader cannot
  guess that «واهم‌بندی» is the opposite of «کوپلاژ».
- **It points elsewhere.** «هم‌بندی» is earthing and bonding; Ch 64 uses it so in a heading («معماری زمین و هم‌بندی») and many times in the text. «واهم‌بندی» then reads as
  "undoing the bonding", a dangerous thing in a chapter on device safety.
- **It already has two meanings in the drafts.** Ch 33 (lines 12, 463 to 504, 944, 1024), Ch 35:764 and Ch 60:576 use it for active and passive DETUNING.
- **Proposal: «کاهش کوپلاژ»**; it is the glossary's own definition of the term, needs no explanation, and does not promise zero (against «رفع کوپلاژ» and
  «حذف کوپلاژ»). Verb: «کوپلاژ را کم کردن». Method: «کاهش کوپلاژ با پیش‌تقویت‌کننده». Adjective: «با کوپلاژ کم». For a figure in dB name the quantity: «کاهش جریان حلقه: ۱۸ دسی‌بل».
- Detuning everywhere: «خارج کردن از تشدید». So Ch 33, 35 and 60 do NOT get the new word by blind replacement; each place must be judged.

This is my judgement as an editor; I opened no dictionary or standard.

## Verdicts on the other words

| Word | Verdict |
|---|---|
| آرایه | Good. Always «آرایه گیرنده» at first use in a chapter (the bench magnet is an «آرایه هالباخ»). |
| کانال | Good, and the definition in main:23 helps. But «هر حلقه یک کانال دارد» is false in lesson j, where N loops in series have one channel: row 33. |
| حلقه | Keep for the receive loop. Do not use it in this chapter for a looped cable (h:36, h:42): rows 7 and 28. |
| عدد نوفه / ضریب نوفه | Good, and used correctly everywhere (dB / ratio). But «عدد نوفه» carries the argument of f:32 before it is recalled in g:7: row 36. |
| همبستگی، کوواریانس | Good. One quantity is printed as 0.28, as «۸ درصد» and as 0.08: row 35. |
| سفید کردن / سفیدسازی | One form: «سفیدسازی نوفه» (glossary), with half a sentence of meaning at c:120: row 37. |
| تله | Good; it is short and vivid. Ch 33 has «دام موازی» for the same thing: change it there. «تله فعال» and «تله غیرفعال» need glossary rows. |
| خارج کردن از تشدید | Good and clear. «خارج از تشدید» alone is off-resonance of spins; a coil is «خارج‌شده از تشدید»: row 40. |
| بهره، پیش‌تقویت‌کننده | Good, consistent. |

## Titles

| Place | Now | Proposed |
|---|---|---|
| chapter | «آرایه‌های گیرنده RF پرچگال، واهم‌بندی و پیش‌تقویت‌کننده کم‌نوفه» (two lines; «پرچگال» is never explained or used again) | «آرایه گیرنده و پیش‌تقویت‌کننده کم‌نوفه» |
| d | «ترکیب بدون نقشه حساسیت، و بهای آن» | «ریشه جمع مجذورها: ترکیب بدون نقشه حساسیت» |
| e | «هم‌پوشانی بحرانی: صفر کردن شار مشترک» | see row 5 |
| f | «واهم‌بندی با پیش‌تقویت‌کننده» | «کاهش کوپلاژ با پیش‌تقویت‌کننده» |
| g | «زنجیره نوفه: پیش‌تقویت‌کننده کجا باشد؟» (a chain of noise) | «عدد نوفه زنجیره گیرنده و جای پیش‌تقویت‌کننده» |
| h | «حلقه گیرنده هنگام فرستادن» | «خطر حلقه گیرنده هنگام فرستادن، و مدار تله» |
| l | «درس تکمیلی: پذیرش یک آرایه، و محصول‌های امروز» | «درس تکمیلی: آزمون‌های پذیرش آرایه گیرنده» |

## WRONG

**1 (WRONG)** h:34. Now: «ولی تله غیرفعال اجازه نمی‌دهد آرایه را وصل‌نشده روی بیمار بگذاریم». Problem: the first reading is that the passive trap physically
prevents this. Meant is the opposite: it gives no permission. This is the most important safety sentence of the lesson. Corrected: «ولی وجود تله غیرفعال مجوز
گذاشتن آرایه وصل‌نشده روی بیمار نیست: آرایه‌ای که کابل آن وصل نیست باید پیش از تصویربرداری از روی بیمار و از تونل آهنربا برداشته شود. دستور استفاده سازنده لازم‌الاجراست.»

**2 (WRONG)** e:15. Now: «نسبت ولتاژ القایی به مقاومت حلقه است: $x=\omega\lvert M\rvert/R$». Problem: voltage over resistance is a current; $x$ has no unit. Corrected:
«آنچه اهمیت دارد خود $M$ نیست، بلکه نسبت $\omega\lvert M\rvert$ به مقاومت حلقه است: $x=\omega\lvert M\rvert/R$. اگر جریانی در حلقه ۱ باشد، دامنه جریان القایی در حلقه تنظیم‌شده ۲ برابر است با حاصل‌ضرب $x$ در دامنه آن جریان.»

**3 (WRONG)** i:41. Now: «این کار نوفه‌ای اضافه دارد که ضریب هندسه نام دارد». Problem: the geometry factor is a multiplier, not a noise. Corrected: «این بازسازی انحراف معیار نوفه را
در عددی ضرب می‌کند که ضریب هندسه نام دارد و با حلقه‌های بیشتر کوچک‌تر می‌شود.»

**4 (WRONG)** c:102 to c:114. Now: $R_{11}$ is introduced in «توان گرمای بدن سه جمله دارد», then used as $12.97+0.51$, body plus wire. Problem: two definitions of one symbol six lines
apart; with the first, $\rho=0.29$. Corrected, c:102: «اگر در دو حلقه جریان‌های $I_1$ و $I_2$ بگذاریم، توان کل گرما در بدن و در سیم‌ها سه جمله دارد: …»؛ after the equation:
«$R_{11}$ و $R_{22}$ مقاومت کل هر حلقه‌اند، یعنی مقاومتی که بدن می‌افزاید به علاوه مقاومت سیم. $R_{12}$ فقط از بدن است و آن را **مقاومت مشترک** می‌نامیم.»

**5 (WRONG)** e:1 (title). Now: «صفر کردن شار مشترک». Problem: the flux of the shared area is NOT zero; the key idea of the same lesson says that it is positive and is balanced. Zero is the total
flux through the second loop. Corrected: «هم‌پوشانی بحرانی: صفر کردن القاوری متقابل».

**6 (WRONG)** c:94. Now: «هیچ شاری از یکی در دیگری نگذرد». Same fault: field lines do pass; their total flux is zero. Corrected: «طوری روی هم می‌لغزاند که شار کل میدان هر حلقه از حلقه دیگر صفر شود».

**7 (WRONG)** h:36 (heading). Now: «کابل هم حلقه است». Problem: false; the lesson says it acts like any long wire. The warning box then says «کابل حلقه نشود», which contradicts it. Corrected: «جریان روی غلاف کابل».

**8 (WRONG)** a:18. Now: «مقاومت مجموع چهار حلقه درست همین مقدار شد». Problem: «مجموع» reads as the sum of the four resistances, which is 4 times one, not 10.5. Corrected: «وقتی هر چهار حلقه جریان
یکسان دارند، مقاومتی که آب به کل مجموعه می‌افزاید نیز ۱۰٫۵ برابر مقاومت یک حلقه کوچک حساب شد، نه چهار برابر آن.»

**9 (WRONG)** j:18. Now: «سیم‌ها روی کره‌ای به شعاع ۵ سانتی‌متر و به قطر ۲ میلی‌متر است». Problem: a sphere with radius 5 cm and diameter 2 mm. Corrected: «سیم‌هایی به قطر ۲ میلی‌متر روی کره‌ای به شعاع ۵ سانتی‌متر قرار دارند.»

**10 (WRONG)** i:41. Now: «آرایه فقط برای نوفه نیست». Reads: the array is made for noise. Corrected: «فایده آرایه فقط زیاد شدن نسبت سیگنال به نوفه نیست.» Also «چون هر حلقه از جای دیگری می‌بیند» → «چون نقشه حساسیت حلقه‌ها با هم فرق دارد».

**11 (WRONG)** d:23. Now: «آنگاه اریبی همان مقدار کوچک یک کانال است». Problem: d:17 says that for one channel without signal it is $1.25\,\sigma$, which is not small. Corrected: «آنگاه اریبی به اندازه اریبی یک کانال است، نه ۳۲ کانال.»

**12 (WRONG)** Settled words and symbols not followed: d:21 «تصویر پخش با وزن زیاد» → «تصویر دیفیوژن با ضریب b بزرگ»؛ k:11 «از اوج تا اوج» → «قله‌به‌قله»؛ z:140 $k_BT_0\Delta f$ → $k_BT_0B$, with
«$B$ پهنای باند است، نه میدان» (decisions: $\Delta f$ is only the signed offset); k:15 «یکنواختی میدان را هم به هم می‌زنند» → «یکنواختی میدان را هم بدتر می‌کنند».

**13 (WRONG)** z:79. Now: «فقط آب برش سیگنال می‌دهد». Problem: «آب برش» reads as one term (water jet cutting), and the reason is not stated. Corrected: «چون فقط پروتون‌های همان برش برانگیخته می‌شوند، نه پروتون‌های کل جسم.»

## MISLEADING

**14** c:94. A member of the group lays two home-made loops with preamplifiers in the hospital's 3 T scanner. Read as an example to follow. Corrected: «در تمرین گروه، هادی دو حلقه سیمی به شعاع ۵ سانتی‌متر را
کنار مخزن آب نمک در میدان ۳ تسلا در نظر می‌گیرد …»؛ if the scene stays real, add: «این اندازه‌گیری با اجازه مسئول دستگاه، بدون بیمار و با فرستنده خاموش انجام می‌شود.» z:203 already says that the numbers come from the model.

**15** h:42. Now: «ساختن و آزمودن آرایه برای انسان به آزمایشگاه مجاز، افراد آموزش‌دیده و تأیید رسمی نیاز دارد». Problem: describes; a trained reader with a laboratory takes it as permission. Corrected: «هیچ حلقه یا آرایه‌ای
که با این فصل طراحی یا ساخته شود نباید روی بدن انسان قرار گیرد. حلقه‌های این فصل فقط برای محاسبه و فانتوم‌اند.»

**16** h:38. Now: «کابل بلندتر از یک‌هشتم طول موج تله داشته باشد؛ در ۳ تسلا یعنی ۲۹ سانتی‌متر». Problem: reads as "a cable under 29 cm is safe". Add: «این قاعده برای طراحی است و نمی‌گوید کابل کوتاه‌تر گرم نمی‌شود؛ ۲۹ سانتی‌متر با طول موج در هوا حساب شده است.»

**17** main:13. Now: «حلقه را هنگام فرستادن بی‌خطرتر کنید». A promise. Corrected: «توضیح دهید مدار تله چگونه جریان حلقه را هنگام فرستادن کم می‌کند و چه خطری باقی می‌ماند».

**18** h:47 (key idea). «تله فعال این جریان را حدود صد برابر کم می‌کند» has no condition. Corrected: «حلقه گیرنده‌ای که هنگام فرستادن در تشدید بماند، می‌تواند جریان چندآمپری داشته باشد و بیمار را بسوزاند. تله فعال، اگر سالم باشد و جریان
مستقیم به آن برسد، این جریان را به حدود یک‌صدم می‌رساند. تله غیرفعال برای حالتی است که جریان مستقیم نرسد. جریان روی غلاف کابل به تله جداگانه نیاز دارد.»

**19** j:57. Now: «دو درس بعدی برای کسی است که می‌خواهد آرایه را بسازد یا بخرد». Invites building. Corrected: «دو درس بعدی درباره محدوده کار پیش‌تقویت‌کننده و آزمون‌های یک آرایه است.»

**20** z:58, z:98. The knee exercise asks for an array for a person. z:58 add: «این طراحی فقط روی کاغذ است.» z:98 now ends «همه روی فانتوم»; corrected: «همه آزمون‌ها روی فانتوم انجام می‌شود، و قبولی در آن‌ها اجازه استفاده روی انسان نیست.»

**21** i:3 (also main:3, i:35). «مریم مدلی از اندازه‌گیری او می‌سازد» and then the model gives 1.27 and 1.00, exactly the "measured" values. The reader takes this as a confirmation; only z:203 says that نیلوفر's numbers ARE the model. Add in i:3:
«عددهای اندازه‌گیری نیلوفر در آغاز فصل با همین مدل ساخته شده‌اند؛ پس برابری آن‌ها با مدل، درستی مدل را نشان نمی‌دهد. مقایسه با آرایه‌های واقعی در پایان درس است.»

**22** «می‌ارزد» is defined in main:7 (at least 20 % at 2 cm) and then means "gives" or "is worth buying": c:144, g:57, j:53, j:54. Corrected: c:144 «نسبت دو کانال کمتر از $\sqrt2$ برابر یک کانال است»؛ g:57 see row 24؛
j:53 «نسبت سیگنال به نوفه چهار کانال چند برابر یک حلقه است؟»؛ j:54 «کدام یک نسبت سیگنال به نوفه مرکز سیب را بیشتر زیاد می‌کند: …؟»

**23** «N برابر کم می‌کند» is not a defined operation. f:13 «جریان را در بسامد کار به یک‌سی‌وچهارم می‌رساند»؛ f:47 «جریان حلقه به چه کسری از مقدار پیشین می‌رسد؟» (answer z:74: «$1/(1+50/2)=1/26$»)؛ j:39 «ورودی ۱٫۵ اهمی آن را به یک‌سی‌وچهارم،
یعنی ۰٫۲۸، می‌رساند»؛ z:73 «مقاومت حلقه حدود یک‌هزارم است»؛ z:84 «جریان به $1/13.5$ می‌رسد، یعنی ۲۲٫۶ دسی‌بل کاهش».

**24** g:57. «دو برابر گران‌تر است» can be two or three times the price. Corrected: «قیمت گیرنده‌ای با عدد نوفه ۴ دسی‌بل دو برابر است. آیا نسبت سیگنال به نوفه زنجیره نخست را آن‌قدر زیاد می‌کند که خرید آن توجیه داشته باشد؟»

**25** i:46 (key idea). «با معیار این فصل، ۶۴ کانال می‌ارزد و ۱۲۸ کانال نه» is empty when read alone. Corrected: «در عمق ۲ سانتی‌متر، رفتن از ۳۲ به ۶۴ کانال نسبت سیگنال به نوفه را ۲۷ درصد و رفتن از ۶۴ به ۱۲۸ کانال ۱۲ درصد زیاد می‌کند. اگر مرز ۲۰ درصد باشد، ۶۴ کانال مناسب است.»

**26** f:42 (key idea). Garden path: «حلقه را برای پیش‌تقویت‌کننده ۵۰ اهم و پیش‌تقویت‌کننده کم‌مقاومت را برای حلقه …». Corrected: «شبکه بی‌اتلاف دو کار می‌کند. مقاومت منبعی که به پیش‌تقویت‌کننده وصل است ۵۰ اهم می‌ماند، و ورودی کم‌مقاومت پیش‌تقویت‌کننده
به صورت امپدانسی بزرگ در مسیر جریان حلقه قرار می‌گیرد. جریان حلقه کم می‌شود، ولی سیگنال و نوفه به یک نسبت کم می‌شوند و نسبت آن‌ها تقریباً تغییر نمی‌کند.»

**27** j:47 (key idea). «چند کانال هم‌حساسیت از همان حلقه‌ها به صورت سری بهتر نیستند»: "from the same loops" or "than"? Corrected: «وقتی نوفه سیم غالب است و چند حلقه در یک نقطه حساسیت یکسان دارند، ثبت جداگانه آن‌ها نسبت سیگنال به نوفه‌ای بیشتر از سری کردن
آن‌ها نمی‌دهد. …» The same in z:7: «اگر حساسیت چند حلقه در نقطه‌ای یکسان باشد، کانال‌های جداگانه همان نسبتی را می‌دهند که سری کردن حلقه‌ها با یک کانال می‌دهد.»

**28** h:41, h:42. The heading «سوختگی با سیم‌پیچ گیرنده رخ می‌دهد» states a fact without subject; «کابل حلقه نشود» uses the word of the chapter. Corrected: «سیم‌پیچ گیرنده و کابل آن می‌توانند بیمار را بسوزانند»؛ «کابل نباید روی خود دور بزند». Rules in the box take «باید»/«نباید»: «سیم‌پیچ‌ها و کابل‌ها باید مرتب بررسی شوند، قطعه آسیب‌دیده نباید به کار رود».

**29** m:17. Now: «سیگنال کانال دوم درست به اندازه‌ای است که نوفه مشترک هم در آن دیده می‌شود». Says nothing that can be checked. Corrected: «نسبت سیگنال کانال دوم به کانال اول، ۰٫۵، درست برابر ضریب همبستگی نوفه است. اگر نیمی از خوانش کانال اول را از کانال دوم کم کنیم تا نوفه مشترک حذف شود، سیگنال کانال دوم هم صفر می‌شود؛ پس کانال دوم چیزی نمی‌افزاید.»

**30** b:65. Now: «به شرط آنکه به اندازه سیگنالش به آن اعتماد کنیم». A riddle in the place of the rule. Corrected: «کانال ضعیف هم نسبت سیگنال به نوفه را زیاد می‌کند، به شرط آنکه وزن آن با سیگنالش متناسب باشد.»

**31** b:88. «اگر نوفه کانال دوم دو برابر شود»: standard deviation or power? The answer divides by 4, so it is the standard deviation. Corrected: «اگر انحراف معیار نوفه کانال دوم دو برابر شود، …»

**32** d:17. «خطا به ۸ درصد می‌رسد» reads as growth and has no base; at $5\,\sigma$ it was 88 %. Corrected: «برای سیگنال واقعی $20\,\sigma$، خطا فقط ۸ درصد سیگنال واقعی است.»

**33** main:23. Now: «دو چیز را «کانال» و «حلقه» می‌نامیم … هر حلقه یک کانال دارد … تا مبدل». «مبدل» is not named before, and lesson j has loops in series. Corrected: «در این فصل حلقه و کانال دو چیزند: حلقه بخشی از آرایه است که در آن ولتاژ القا می‌شود، و کانال مسیر جداگانه سیگنال تا مبدل
آنالوگ به دیجیتال است. در آرایه‌های این فصل هر حلقه یک کانال دارد؛ اگر چند حلقه را سری کنیم، با هم یک کانال دارند.»

**34** g:35. «که توان دریافتی آن $k_BT$ … است»: received power. Corrected: «توان نوفه موجود هر مقاومت در ۲۹۰ کلوین، یعنی $k_BT$ در هر هرتز، در یکای رایج مهندسان $-174\ \mathrm{dBm/Hz}$ است.»

**35** c:144. One coefficient in two forms, and «۸ درصد» of nothing. Corrected: «برای آرایه ۶۴ کاناله ۳ تسلا میانگین حدود ۰٫۰۸ و بیشینه ۰٫۳۸ گزارش شده است». The same in the table of l:23.

## UNCLEAR

**36** f:32. «عدد نوفه» decides the argument, but is recalled only in the next lesson. Add at first use: «عدد نوفه، یعنی نسبت نوفه کل به نوفه منبع در ورودی بر حسب دسی‌بل (@sec-ch06)، به امپدانس **منبعی** بستگی دارد که …». In the same line the clause «ولی … به یک نسبت» has no verb:
«ولی ولتاژ سیگنال و ولتاژ نوفه حلقه هر دو به یک نسبت کم می‌شوند».

**37** c:120. «سپس نوفه را سفید می‌کنیم». Corrected: «سپس **سفیدسازی نوفه** را انجام می‌دهیم (@sec-ch06): کانال‌ها را چنان ترکیب می‌کنیم که نوفه آن‌ها ناهمبسته و با واریانس برابر شود. اینجا کانال دوم را …» (without bold if Ch 6 already has it in bold).

**38** f:34. «این دو خواسته … برای هر ترانزیستور حدی مشترک دارند» does not say that one costs the other. Corrected: «در عمل نمی‌توان هر دو را با هم به بهترین مقدار رساند: مداری که عدد نوفه را کمینه می‌کند، کاهش جریان حلقه را محدود می‌کند، و این حد به ترانزیستور بستگی دارد.»

**39** c:98. «این دو ولتاژ یک علت دارند و پس همبسته‌اند»: «و پس» is not Persian, and only a part has one cause. Corrected: «بخشی از این دو ولتاژ یک علت دارد؛ پس نوفه دو کانال همبسته است.» Next sentence: «این **همبستگی نوفه** (…) از بدن است، نه از کوپلاژ دو مدار.»

**40** l:20, l:33. «بقیه خارج از تشدید» → «بقیه حلقه‌ها خارج‌شده از تشدید»؛ «حلقه‌های آن را کلیدهای مکانیکی ریز از سیم‌پیچ فرستنده جدا می‌کنند» reads as a mechanical separation → «در آن، کلیدهای مکانیکی ریز حلقه‌ها را هنگام فرستادن از تشدید خارج می‌کنند».

**41** The loop, the channel or the person «می‌بیند»: i:24, i:31, i:41, j:9, j:14, j:29, j:37, j:52, f:38, z:7; two of them in a question and a summary. Name the sensitivity: i:24 «مقاومتی که بدن به حلقه کوچک می‌افزاید کمتر است»؛ i:31 «کسی که فقط لایه بیرونی مغز را بررسی می‌کند»؛
j:9 «که حساسیت آن‌ها در یک نقطه هم‌اندازه و هم‌فاز است»؛ j:14 «فقط در نقطه‌هایی کمک می‌کنند که حساسیت حلقه‌ها در آن‌ها **متفاوت** است»؛ j:37 «کانالی که از سیب سیگنال نمی‌گیرد ولی تداخل را دریافت می‌کند»؛ j:52 «حساسیت چهار حلقه یکسان در یک نقطه هم‌فاز و هم‌اندازه است».

**42** i:35. «در مرکز مغز همانند، در قشر بیرونی مغز ۱٫۳ برابر»: which over which, and of what? Corrected: «نسبت سیگنال به نوفه آرایه ۶۴ کاناله در مرکز مغز همانند آرایه ۳۲ کاناله، در قشر مغز ۱٫۳ برابر و در پوست و جمجمه تا ۱٫۵ برابر آن بود». End: «گوی، سر نیست و قالب واقعی در جای صورت باز است.»

**43** i:22 (caption). «با رسیدن از نصف این تعداد به این تعداد» has to be read three times. Corrected: «اثر دو برابر کردن تعداد حلقه در ۳ تسلا. سه ستون آخر: نسبت سیگنال به نوفه با تعداد حلقه همان سطر، تقسیم بر مقدار آن با نصف این تعداد؛ سطر ۳۲ در برابر ۱۶ حلقه است. …»

**44** i:5 and i:13, j:7, j:31, j:41 (headings as riddles). → «حد ذاتی نسبت سیگنال به نوفه»؛ «نوفه سیم در حلقه‌های کوچک»؛ «کانال‌های جداگانه و حلقه‌های سری»؛ «سه راه دیگر برای کم کردن نوفه»؛ «شرط‌های این نتیجه».

**45** a:3, a:34, a:26. «نقطه عمیق را از دست می‌دهیم» → «در نقطه عمیق نسبت سیگنال به نوفه کم می‌شود»؛ «چیزی از دست نمی‌رود» → «نسبت سیگنال به نوفه با حلقه بزرگ برابر است»؛ column «بهترین حلقه تنها» → «فقط یک حلقه، بهترین آن‌ها».

**46** g:3. «آرایه سه بخش پس از حلقه دارد»: the receiver is no part of the array. Corrected: «پس از هر حلقه سه بخش می‌آید: …»

**47** g:31. «عدد نوفه را به ۱٫۷ و بهره ۲۰ دسی‌بل به ۰٫۹ می‌رساند»: verb and unit missing in the first half. Corrected: «در همین زنجیره، اگر بهره ۱۵ دسی‌بل باشد عدد نوفه ۱٫۷ دسی‌بل است، و اگر ۲۰ دسی‌بل باشد ۰٫۹ دسی‌بل.»

**48** h:7, h:16. «مؤلفه عمود بر حلقه» → «مؤلفه‌ای از میدان که بر صفحه حلقه عمود است، با دامنه ۱۳٫۵ میکروتسلا نوسان می‌کند»؛ «میدان این جریان در مرکز حلقه نیز، ۴۰ میکروتسلا، از خود …» → «دامنه میدان چرخان این جریان در مرکز حلقه حدود ۴۰ میکروتسلا است، یعنی بزرگ‌تر از میدان خود فرستنده؛ پس زاویه چرخش در آنجا نادرست می‌شود».

**49** j:33. «سهم سیب از نوفه فقط ۵ درصد است»: of the power, before the amplifier? Corrected: «سهم سیب از توان نوفه سیم‌پیچ و سیب با هم فقط ۵ درصد است.» (The expert should confirm that the 5 % excludes the preamplifier.) j:39 «مقاومت حلقه چند میلی‌اهم است» does not agree with 13.8 in e:27 → «حدود ۱۴ میلی‌اهم».

**50** k:9 (caption). «بخشی از سیگنال که در نمودار سمت راست خط‌چین است» reads "that is dashed". Corrected: «بهره ۲۸ دسی‌بل همه محدوده را به توان‌های بزرگ‌تر می‌برد. قسمتی از نوار پایین که سمت راست خط‌چین عمودی قرار دارد، از بیشینه ورودی مبدل بیشتر است.»

**51** z:34 (exercise 3). «آن را در ورودی معادل خود به چند می‌رساند؟» Corrected: «اگر این منبع به زنجیره‌ای با عدد نوفه ۰٫۵۷ دسی‌بل وصل شود، توان نوفه کل، بازگردانده به ورودی زنجیره، چند $\mathrm{dBm}$ است؟»

**52** One letter, two meanings without a warning: $x_1,x_2$ are readings (c, d) and $x=\omega\lvert M\rvert/R$ (e, j, l, z); $b$ and $\mathbf b$ for one column (c:126, m:6). Proposed: $\kappa$ for the coupling ratio, or one sentence in e:15: «این $x$ با خوانش‌های $x_1$ و $x_2$ درس‌های پیش فرق دارد»؛ $\mathbf b$ everywhere for the column.

## WISH

**53** main:7. The second question gets its object: «و چرا در دستگاه رومیزی، برای جسمی به اندازه سیب، دو کانال از هشت کانال بهتر است؟» (also z:3).

**54** d:13. «[RSS]{.ltr} کوواریانس را نمی‌شناسد» → «این روش کوواریانس نوفه را به کار نمی‌برد». d:9 «روش یکی از این دو اشکال را دارد» → «اگر یکی از این شرط‌ها برقرار نباشد، اشکالی پیش می‌آید».

**55** k:3. «رابطه فریس بهره بیشتر را بهتر نشان می‌دهد» can be read "shows more gain better". → «طبق رابطه فریس، هرچه بهره بیشتر باشد عدد نوفه زنجیره کمتر است.»

**56** l:27, l:29, i:50. «گروه» is the team of the book: «پژوهشگران»، «تجربه چند آزمایشگاه»، «سازنده‌ای می‌گوید …». l:33 «نهاد غذا و داروی آمریکا» → «سازمان غذا و داروی آمریکا», the usual name (from my knowledge).

**57** z:74 «مستقیم ولتاژ القا می‌کنند» → «مستقیماً» («جریان مستقیم» is DC here). l:13 «در ۳ تسلا … در آن»: «$x=0.07$ مقدار $-29$ دسی‌بل و $x=0.21$ مقدار $-20$ دسی‌بل می‌دهد.»

## Words in the figures

- `ch34-tiles`: «میدان آن‌ها صفر است» → «جمع میدان آن‌ها تقریباً صفر است»؛ «چهار حلقه کوچک با یک جریان» → «چهار حلقه کوچک با جریان یکسان».
- `ch34-map`: «چگونه حلقه‌ها مستقل کار کنند» / «حفاظت بیمار» → «کم کردن کوپلاژ حلقه‌ها» / «کاهش خطر سوختگی». The caption: «تعداد کانال از مقایسه دو چیز به دست می‌آید: …».
- `ch34-chain`: «بهره ۲۸» has no unit → «بهره ۲۸ دسی‌بل».
- `ch34-count`: the left panel has no curve names; the caption gives them, but names on the curves would be better.

## Glossary

| Row | Change |
|---|---|
| 254 decoupling | «کاهش کوپلاژ»: «کم کردن اثر جریان یک حلقه بر حلقه‌های دیگر آرایه، با هم‌پوشانی، خازن یا ورودی کم‌امپدانس پیش‌تقویت‌کننده.» (the present text says «عناصر مجاور»; the chapter shows that second neighbours matter) |
| 740 preamplifier decoupling | «کاهش کوپلاژ با پیش‌تقویت‌کننده»; definition stays |
| 39 receive array | now «چند سیم‌پیچ گیرنده هم‌زمان برای SNR و شتاب» → «چند حلقه گیرنده که سیگنال هر کدام هم‌زمان و در کانالی جداگانه ثبت می‌شود.» |
| 739 critical overlap | «هم‌پوشانی دو حلقه به اندازه‌ای که القاوری متقابل آن‌ها صفر شود.» |
| 745 trap circuit | the impedance is large only when the trap is switched on: add «و جلوی جریان حلقه یا کابل را می‌گیرند» |
| new | active trap, تله فعال؛ passive trap, تله غیرفعال؛ Friis formula, رابطه فریس (bold in g:17, no row)؛ mutual resistance, مقاومت مشترک (bold in c:108, no English, no row). All 34 |
| bold | «حساسیت» (b:69) and «ضریب نوفه» (g:7) belong to Ch 13 and Ch 6: no bold here |

## Print faults

1. Citations broken over two lines print the year away from its bracket: printed pages 18, 24, 26, 32.
2. Table 34.8 (acceptance sheet) and table 34.9 (summary) break over two pages; the sheet should stand on one.
3. The line with four quantities under equation 34.6 (page 19) is hard to read: display «$X$، $C_m$، $L_d$».
4. Caption of table 34.8 has no full stop. In its cells «دسی‌بل a, b» the source letters look like units: put them into a column of their own.
5. Large empty areas on pages 10, 14, 15, 30. No cells overlap, and all signs are on the right side.

## New recurring faults for all writers

1. **«اجازه نمی‌دهد» of a device** reads "prevents". A missing permission is «مجوز … نیست», followed by a «نباید».
2. **A rule of thumb with a limit** («بلندتر از ۲۹ سانتی‌متر تله داشته باشد») is read backwards as a permission below the limit. Say what it does not show.
3. **A ratio is described by what it divides:** check the units of the words, not only of the formula («ولتاژ به مقاومت» is a current).
4. **«هیچ شاری نمی‌گذرد» for zero total flux.** Write «شار کل صفر است».
5. **An everyday verb that the opening defines** («می‌ارزد» = at least 20 %) may not be used in its loose sense later.
6. **Two dimensions joined by «و»** hang on the nearest noun («کره‌ای به شعاع … و به قطر …»).
7. **A "measurement" of the story made with the model** must be called so before the model is compared with it.

## For `picture-words.yml`

- «حلقه/کانال … (را) می‌بیند» → «حساسیت حلقه در …»
- «واهم‌بندی» → «کاهش کوپلاژ»؛ for detuning «خارج کردن از تشدید»
- «زنجیره نوفه» → «عدد نوفه زنجیره گیرنده»
- «بودجه نوفه» → «سهم هر بخش از نوفه»
- «کوواریانس را نمی‌شناسد» → «کوواریانس را به کار نمی‌برد»
- «دام موازی» → «مدار تله»
- «تنظیم را به هم می‌زند» → «تنظیم را تغییر می‌دهد»
- trap: «[۰-۹]+ برابر کم» → a fraction

## Not checked

Sources and citations; numbers, except the few that decide what a sentence means (rows 4, 8, 11, 23, 32); the finished chapters only by search, not read. Pages 42 and 43 of the images (references) were not
opened. That a Persian term is "usual" is my knowledge, not a source.
