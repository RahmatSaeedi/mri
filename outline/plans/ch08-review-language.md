# Ch 08, language review (Persian editor)

**Counts:** WRONG 8, MISLEADING 21, UNCLEAR 24, WISH 4 (57 rows), then glossary (12), layout (4), new recurring faults (6), nicknames.
Files are in `chapters/08/`; `a:41` means `_08-a-magnetization.qmd`, line 41; `main` is `chapters/08-em-in-matter-quasistatics.qmd`. Physical statements that I call false were checked by my own short calculation or derivation, given in the row.

## WRONG

**W1** h:41. Now: «میدان در ۰٫۰۸ میلی‌ثانیه در ضخامت دیواره یکنواخت می‌شود و جریان به طور یکسان در ضخامت توزیع می‌شود.» Problem: the two halves exclude each other. If the field were uniform through the thickness, the current would be zero ($\partial B/\partial x=-\mu_0\sigma E$, lesson g). With an even current the field changes linearly from one face to the other.
Corrected: «در حدود ۰٫۰۸ میلی‌ثانیه، توزیع جریان در ضخامت دیواره یکنواخت می‌شود. سپس همین جریان، دور لوله، ده‌ها میلی‌ثانیه ادامه می‌یابد.»

**W2** d:63. Now: «بسامد ۶۰۱ هرتز زیاد می‌شود، یعنی $\Delta\chi/2$.» Problem: hertz set equal to a unitless number, and the sign is wrong: $\Delta\chi$ is negative here, the frequency rises. The change of the factor is $(\tfrac13-\tfrac12)-(\tfrac13-0)=-\tfrac12$.
Corrected: «پاسخ حدس: بله. با چرخاندن لوله از موازی به عمود، بسامد ۶۰۱ هرتز زیاد می‌شود. تغییر نسبی بسامد $-\Delta\chi/2=+4.71\ \text{ppm}$ است.»

**W3** g:51 (caption). Now: «در بسامد رادیویی، چند صدم میلی‌متر مس کافی است تا میدان از آن نگذرد». Problem: the table's own column for 2.13 MHz gives $\delta=0.045$ mm; a few hundredths of a millimetre is less than one skin depth there and lets about half of the amplitude through.
Corrected: «عمق پوستی. در ۱۲۷٫۷ مگاهرتز، ورق مسی به ضخامت چند صدم میلی‌متر تقریباً مانع عبور میدان است؛ در ۱ کیلوهرتز، چند میلی‌متر مس هم برای این کار کافی نیست.»

**W4** i:57 (caption). Now: «آلومینیوم نیمی از گرادیان را برای ده‌ها میلی‌ثانیه کم می‌کند.» Problem: says that the loss stays at one half for tens of milliseconds. With the printed modes it is about 0.41 after 5 ms, 0.30 after 10 ms and 0.17 after 20 ms; the figure ends at 5 ms.
Corrected: «با دیواره آلومینیومی، گرادیان مرکز در پایان افزایش جریان حدود نصف مقدار فرمان است و این کمبود در ده‌ها میلی‌ثانیه، آهسته، از میان می‌رود. با فولاد نازک، کمبود آغازین کمی کوچک‌تر است و در چند میلی‌ثانیه از میان می‌رود.»

**W5** i:63. Now: «جای هر نقطه را بسامد آن تعیین می‌کند.» Problem: cause and effect exchanged; the place sets the frequency, and the reconstruction infers the place.
Corrected: «در بازسازی تصویر، جای هر نقطه را از بسامد سیگنال آن به دست می‌آورند.»

**W6** z:210. Now: «هسته آن دیواره را به ۳۶۰ حلقه تقسیم می‌کند.» Problem: read as «the nucleus/core of that wall»; the subject of the verb is lost.
Corrected: «بخش اصلی این برنامه، دیواره را به ۳۶۰ حلقه تقسیم می‌کند.»

**W7** z:75. Now: «ورقی مسی و لوله‌ای نزدیک سیم‌پیچ گرادیان راستای $z$ است.» Problem: read as two objects, a sheet and a tube.
Corrected: «ورقی مسی، که به شکل لوله خم شده است، نزدیک سیم‌پیچ گرادیان راستای $z$ قرار دارد.»

**W8** b:43. Now: «از جدول سه نکته به دست می‌آید … سوم، پروتون‌ها هم مغناطش دارند … سیگنال از دومی و تغییر بسامد به طور عمده از اولی است.» Problem: the third point is not in the table, and «اولی/دومی» point the wrong way for a reader who counts from the start of the sentence (protons are named first).
Corrected: «از جدول دو نکته به دست می‌آید.» … then a new paragraph: «پروتون‌ها هم مغناطش دارند، ولی مغناطش الکترونی آب در ۳ تسلا حدود ۲۳۰۰ برابر مغناطش تعادلی پروتون‌های آن در دمای بدن است (@sec-ch11). سیگنال از مغناطش پروتون‌هاست؛ تغییر بسامد به طور عمده بر اثر مغناطش الکترون‌هاست.»

## MISLEADING

**M1** k:32 «پس $Q$ حلقه تنها با $\sqrt f$ متناسب است.» Reads «only with $\sqrt f$». → «پس $Q$ حلقه، اگر فقط تلفات سیم را در نظر بگیریم، با $\sqrt f$ متناسب است.»

**M2** f:61 «میدان الکتریکی مماس بر پوست، بیشتر از میدان عمود بر آن بافت را گرم می‌کند». Chain read as «عمود بر آن بافت»; also lacks its condition. → «بنابراین، اگر دامنه دو مؤلفه در هوا یکسان باشد، گرم شدن بافت بر اثر مؤلفه مماسی بسیار بیشتر از گرم شدن آن بر اثر مؤلفه عمود است (@sec-ch37).»

**M3** c:9 (caption) «خط میدان، با هر زاویه‌ای درون آهن، تقریباً عمود بر سطح وارد هوا می‌شود». Not for every angle: 89.9° inside gives 30° in air, and this is the case of a shield. → «خط میدان، مگر آنکه درون آهن تقریباً موازی سطح باشد، تقریباً عمود بر سطح وارد هوا می‌شود.» Add the same condition at c:43: «این نتیجه تا هنگامی درست است که میدان درون آهن کاملاً به سطح مماس نباشد و آهن اشباع نشده باشد».

**M4** a:7 «میدان بیرونی این گشتاورها را اندکی هم‌جهت می‌کند.» Stated for all matter, but lesson b says that water, the main material of the book, has no such moments and is magnetized the other way. → «در آلومینیوم، میدان بیرونی این گشتاورها را اندکی هم‌جهت می‌کند. در ماده‌هایی مانند آب، سازوکار دیگری در کار است که در درس بعد می‌آید.»

**M5** l:33 (key idea) «در بافت، جریان رسانش و جریان جابه‌جایی هم‌مرتبه‌اند». Without a field strength; at 2.13 MHz the chapter's ratio is 6.1. → «در ۳ تسلا و بالاتر، جریان رسانش و جریان جابه‌جایی در بافت هم‌مرتبه‌اند؛ پس …»

**M6** i:7 «دو چیز در مرکز میدان می‌سازند.» Reads «in the centre of the field». → «وقتی جریان زیاد می‌شود، گرادیان مرکز جمع دو سهم است.»

**M7** h:35 «معادله ضخامت را با توان اول و **شعاع** را هم در خود دارد.» Reads «the equation of thickness». → «این ثابت زمانی با توان اول ضخامت متناسب است، نه با مربع آن، و با **شعاع** لوله هم متناسب است.»

**M8** d:52 (caption) «عددها تغییر بسامد ناشی از شکل ظرف در هواست.» The shape alone shifts nothing; the cause is the difference of susceptibility. → «عددها تغییر بسامد ناشی از اختلاف پذیرفتاری آب و هواست که مقدار آن به شکل ظرف بستگی دارد.»

**M9** d:69 (key idea) «تغییر بسامد پروتون در یک مایع برابر است با …». Read alone it includes the chemical shift and every shape. → «در ظرفی به شکل بیضی‌گون یا حالت حدی آن، تغییر بسامد پروتون‌های مایع بر اثر پذیرفتاری برابر است با $(\tfrac13-N)\Delta\chi$ ضرب در بسامد لارمور. پس این تغییر به شکل ظرف و راستای آن نسبت به میدان هم بستگی دارد، نه فقط به ماده.»

**M10** g:27, g:31, g:33, g:34. $B_0$ is the amplitude of the alternating field at the surface, while in the whole book and in lessons a to e of this chapter it is the static field. → $B_s$ in these four lines, and «اگر میدان سطح $B_s\cos\omega t$ باشد ($B_s$ دامنه میدان متناوب در سطح است)، جوابی را می‌آزماییم …».

**M11** z:71 and z:186 «ناپدید شدن بار درون رسانا». Charge is conserved; f:74 says correctly that it moves to the surface. → heading «۶. کاهش چگالی بار درون رسانا»; exercise «ثابت زمانی کاهش چگالی بار درون آن و نسبت دو جریان …».

**M12** e:21 (caption) «تغییر میدان در راستای میدان آهنربا مثبت و در پهلوها منفی است.» Component or place? → «میدان در بالا و پایین کاواک، یعنی روی خطی که از مرکز آن موازی $\mathbf B_0$ می‌گذرد، زیاد و در پهلوها کم می‌شود.»

**M13** e:56 (key idea) «تغییر $B_z$ در راستای $\mathbf B_0$ دو برابر پهلو … است». A change is compared with a side, and equal distance is missing. → «در فاصله یکسان از مرکز، تغییر $B_z$ روی خط موازی $\mathbf B_0$ دو برابر تغییر آن در پهلو و با علامت مخالف است؛ هر دو با وارون مکعب فاصله متناسب‌اند.»

**M14** e:50 «میدان خود آهنربای بالینی روی کره‌ای به قطر ۴۵ سانتی‌متر، حتی روی کاغذ، ۹٫۳ [ppm]{.ltr} تغییر می‌کند.» «روی کاغذ» is translated idiom beside «روی کره‌ای»; «تغییر می‌کند» reads as time. → «میدان خود آهنربای بالینی، حتی در محاسبه و بدون خطای ساخت، در نقطه‌های مختلف کره‌ای به قطر ۴۵ سانتی‌متر تا ۹٫۳ [ppm]{.ltr} تفاوت دارد (@sec-ch22).»

**M15** f:45 (caption) «فلز در همه این بسامدها رسانای خوب است». The table has metals at one frequency only. → «هر دو فلز در ۱۲۷٫۷ مگاهرتز رسانای بسیار خوب‌اند، و در بسامدهای پایین‌تر این نسبت باز هم بزرگ‌تر است؛ ماهیچه نه رسانای خوب است و نه عایق.»

**M16** f:63 (caption) «سهم جریان رسانش در ماهیچه کم می‌شود». The axis is the ratio of the two currents, not a share; conductivity itself rises. → «با افزایش بسامد، نسبت جریان رسانش به جریان جابه‌جایی در ماهیچه کم می‌شود؛ میان ۳ و ۷ تسلا این نسبت به ۱ می‌رسد.» Also «(طول پیکان‌ها به مقیاس نیست)».

**M17** h:14 (caption) «در لوله آلومینیومی در حدود صد میلی‌ثانیه به میدان بیرون می‌رسد». At 100 ms it is 94 per cent, as the curve shows. → «میدان درون لوله فولادی در چند میلی‌ثانیه تقریباً به میدان بیرون می‌رسد؛ در لوله آلومینیومی، پس از صد میلی‌ثانیه هنوز ۹۴ درصد آن است.»

**M18** g:43 (caption) «در بیش از یک‌ونیم عمق پوستی، میدان … جهت مخالف دارد». The sign changes at $\pi/2=1.57$ and again at $4.7$. → «در لحظه بیشینه سطح، میدان در عمق‌های ۱٫۶ تا ۴٫۷ برابر عمق پوستی جهت مخالف دارد.»

**M19** j:34 «برای $\alpha=0.53$ دیواره بدون پوشش، فرمان باید …». Broken chain, and 0.53 is the sum over several patterns, not one term. → «در دیواره بدون پوشش، جمع ضریب‌ها حدود ۰٫۵۳ است؛ پس فرمان در آغاز باید بیش از دو برابر مقدار نهایی باشد.»

**M20** i:74 «زهره باید دو چیز را وارسی کند: ۳ میلی‌متر فولاد فشار جو را تحمل می‌کند، و جوشکاری ورق را مغناطیسی نکرده است.» Reads as two established facts. → «زهره باید دو چیز را وارسی کند: آیا ورق فولادی ۳ میلی‌متری فشار جو را تحمل می‌کند (@sec-ch25)، و آیا جوشکاری آن را فرومغناطیس نکرده است.»

**M21** c:27 «شار روی استوانه‌ای با ارتفاع صفر برای میدان متغیر هم صفر می‌ماند». The flux through each base is not zero; the total through the closed surface is. → «شار مغناطیسی کل از سطح بسته برای میدان متغیر هم صفر است، و جریان جابه‌جایی گذرنده از مستطیل، وقتی مساحت آن به صفر می‌رسد، صفر می‌شود. پس این شرط‌ها برای میدان متغیر هم درست‌اند.»

## UNCLEAR

**U1** main:5–7. «گرادیان فرمان» carries the question of the chapter but is never defined. → main:5 «فرمان او گرادیان ۴۵ میلی‌تسلا بر متر است؛ این مقدار را، که بدون دیواره برقرار می‌شد، **گرادیان فرمان** می‌نامیم (@fig-ch08-map).»

**U2** d:10, e:63, z:39 begin with «گویی» («as if»). → «یک گوی با نفوذپذیری نسبی $\mu_r$ در میدان یکنواخت $B_0$ قرار دارد.»؛ «یک گوی تیتانیومی درون بافت است.»؛ «یک گوی از آهن نرم با $\mu_r=1000$ …».

**U3** e:19 «$\theta$ زاویه این خط با $\mathbf B_0$ است … در پهلو $-1$». No line was named, and the angle of the side is missing. → «$r$ فاصله نقطه از مرکز کاواک و $\theta$ زاویه خط واصل مرکز و نقطه با $\mathbf B_0$ است. در راستای میدان ($\theta=0$) پرانتز ۲ و در پهلو ($\theta=90^\circ$) برابر $-1$ است (@fig-ch08-ball).»

**U4** d:14 «در نقطه‌ای که در راستای $\mathbf B_0$ است (قطب) … در نقطه پهلویی (استوا)». A point has no direction. → «قطب نقطه‌ای از سطح است که خط واصل مرکز و آن موازی $\mathbf B_0$ است؛ برای نقطه‌های استوا این خط بر $\mathbf B_0$ عمود است. سهم دوقطبی در قطب $+2p$ و در استوا $-p$ است.» Same repair in z:35.

**U5** g:57, h:31, z:157 «فاصله میدان … تا مقدار تازه». «فاصله» beside thickness and radius reads as a length. → «اختلاف میدان درون ورق با مقدار تازه، روی سطح‌ها صفر و در وسط بیشینه است.»؛ «اختلاف میدان درون و بیرون با $e^{-t/\tau}$ متناسب است.»؛ «اختلاف میدان با مقدار تازه، در آغاز، …».

**U6** l:25 «از دامنه ۵ سانتی‌متر دورتر از وسط بیشتر است». Cannot be parsed at first reading. → «در ۱۲۷٫۷ مگاهرتز، دامنه در وسط لایه یک‌چهارم دامنه سطح است. با این همه، دامنه وسط از دامنه در نقطه‌ای به فاصله ۵ سانتی‌متر از وسط بزرگ‌تر است، چون در وسط، دو موج هم‌فازند و یکدیگر را تقویت می‌کنند.»

**U7** f:70 «درون فلز، این پرسش جای پرسش نخست را می‌گیرد: مقیاس طول، عمق پوستی است». → «درون فلز، ابعاد جسم را به جای طول موج با عمق پوستی مقایسه می‌کنیم، که در درس بعد می‌آید.»

**U8** a:31 «باید سهم مغناطش را از $\mathbf B$ کم کنیم. **میدان H** … همین است». «همین» has no owner, and $\mathbf M$ and $\mathbf B$ have different units. → «باید سهم مغناطش، یعنی $\mu_0\mathbf M$، را از $\mathbf B$ کم کنیم. حاصل این تفریق، تقسیم بر $\mu_0$، **میدان H** ([magnetic field strength H]{.ltr}) است:»

**U9** a:43 «درون میله بلند جریان آزادی نیست و $H$ همان مقدار بیرون … است». «و» hides the reason. → «چون روی سطح میله بلند جریان آزادی نیست، $H$ درون میله با $H$ بیرون، $B_0/\mu_0$، برابر است.»

**U10** c:3 «با زاویه‌ای نزدیک به موازی سطح پیش می‌روند و با همان زاویه وارد هوا می‌شوند»؛ «پوشش مغناطیسی اتاق». An angle is not «near parallel»; «پوشش مغناطیسی» is in the glossary for the electrons of a molecule (Ch 11). → «زهره برای پوشش آهنی اتاق طرحی می‌کشد: خط‌های میدان درون ورق آهن تقریباً موازی سطح‌اند، و در همان راستا وارد هوا می‌شوند.»

**U11** f:55–59. $E_{1n}$ and $E_{2n}$ are used without saying which is air; «پیوسته تغییر می‌دهد» uses «پیوسته», here the term for continuity. → «ماده ۱ هوا و ماده ۲ ماهیچه است. … در میدان متناوب، جریان رسانش این بار را در هر لحظه تغییر می‌دهد.»

**U12** f:21 «در خلأ ۱ و در ماهیچه و بسامد ۱۲۷٫۷ مگاهرتز ۶۳٫۵». Two numbers run together. → «$\varepsilon_r$ **گذردهی نسبی** ([relative permittivity]{.ltr}) است. مقدار آن در خلأ ۱ است؛ برای ماهیچه، در بسامد ۱۲۷٫۷ مگاهرتز، به ۶۳٫۵ می‌رسد.»

**U13** f:69 «۲۴٫۵ سانتی‌متر است، نه ۲٫۳۵ متر». → «… ۲۴٫۵ سانتی‌متر است؛ در هوا، در همین بسامد، ۲٫۳۵ متر است.»

**U14** f:15 «میدانی تعریف می‌کنیم که چشمه آن فقط بار آزاد است». Too strong ($\mathbf D$ also depends on $\mathbf P$, as $\mathbf H$ on $\mathbf M$) and not parallel with lesson a. → «میدانی تعریف می‌کنیم که شار آن از هر سطح بسته فقط با بار آزاد درون سطح تعیین می‌شود: …»

**U15** f:72 «طول موج در هوا ده‌ها کیلومتر است». Frequency not named; at 1 kHz, the value of the next lesson, it is 300 km. → «طول موج در هوا، در بسامد ۱ کیلوهرتز، ۳۰۰ کیلومتر است و جریان جابه‌جایی در فلز ناچیز است.»

**U16** h:12 «میدان درون تونل را کسی تعیین نمی‌کند.» Reads as a joke, and hides the point. → «در لوله، میدان درون تونل از پیش معلوم نیست، چون جریان خود دیواره هم در آن سهم دارد.»

**U17** i:17 «شکل آن در طول لوله یکسان نیست». «آن»: field or current? → «چگالی این جریان در طول لوله یکسان نیست، پس یک ثابت زمانی کافی نیست.»

**U18** i:25 «جنس دیواره فقط زمان‌ها را» against i:78 «رسانایی و ضخامت دیواره». → «ضریب‌ها را **هندسه** سیم‌پیچ و لوله تعیین می‌کند؛ رسانایی و ضخامت دیواره تقریباً فقط ثابت‌های زمانی را تغییر می‌دهد.»

**U19** i:37 «جریان در زمان $T=0.225$ میلی‌ثانیه افزایش می‌یابد … روی زمان $T$». «at the time» or «during»? → «افزایش جریان به اندازه $T=0.225\ \mathrm{ms}$ طول می‌کشد. … میانگین $e^{-t'/\tau}$ در بازه‌ای به طول $T$ ضریب تازه را می‌دهد.»

**U20** i:33, z:94 «ثابت زمانی‌ها»، «ثابت زمانی‌های آن». Wrong plural. → «ثابت‌های زمانی»، «ثابت‌های زمانی آن».

**U21** i:63, i:67 «نقطه‌ای در ۲۰ سانتی‌متری مرکز». Along which axis? (listed fault) → «نقطه‌ای به فاصله ۲۰ سانتی‌متر از مرکز، در راستای گرادیان»؛ table header «خطای مکان در فاصله ۲۰ سانتی‌متر از مرکز، در راستای گرادیان ($\mathrm{mm}$)».

**U22** z:55 «سیم‌پیچ گرادیان سر». Reads «end». → «سیم‌پیچ گرادیان ویژه تصویربرداری از سر».

**U23** z:96 «در مغز میله جریانی نمی‌گذرد». «مغز» is the brain everywhere else in the chapter. → «از بخش مرکزی میله تقریباً جریانی نمی‌گذرد.»

**U24** l:15, l:21 header «رابطه رسانای خوب ($\mathrm{cm}$)» names a method, not a quantity; «نادرست‌تر». → «عمق با رابطه رسانای خوب ($\mathrm{cm}$)»؛ «هر چه نسبت دو جریان کوچک‌تر باشد، خطای رابطه رسانای خوب بزرگ‌تر است.»

## WISH

**S1** Verbs and nouns of the science. m:46 «نیروی بزرگی نمی‌بیند» → «نیروی بزرگی به تیتانیوم وارد نمی‌شود»؛ z:87 «تغییر یک ppm را به صورت ۱۲۸ هرتز می‌بیند» → «در ۳ تسلا، تغییر یک [ppm]{.ltr} برابر ۱۲۸ هرتز است و به آسانی اندازه‌گیری می‌شود»؛ b:41 «صدها برابر آلومینیوم پاسخ می‌دهد» → «پذیرفتاری آن صدها برابر آلومینیوم است»؛ z:115 «۴۳۴ هرتز از ابر الکترونی … است» → «اختلاف ۴۳۴ هرتز بر اثر پوشش مغناطیسی الکترون‌های خود مولکول چربی است»؛ z:95 «زوال» → «کاهش».

**S2** j:29, j:31, j:35. «حد این روش»، «چهار حد» is word for word («limit»). → «محدودیت‌های این روش»، «چهار محدودیت مهم است». And «میدانی با شکل همان سیم‌پیچ» → «میدانی با همان توزیع فضایی میدان سیم‌پیچ».

**S3** Headings that do not name their subject. h:50 → «راه‌های کوتاه کردن ثابت زمانی لوله»؛ i:61 «۹۱ درصد هم کافی نیست» → «چرا پوشش فعال لازم است؟»؛ b:46 «دو یکا و دو معنی برای ppm» (ppm has no two units) → «دو دستگاه یکا، و دو کاربرد [ppm]{.ltr}»؛ b:61 «در یکای [CGS]{.ltr}» → «در دستگاه [CGS]{.ltr}».

**S4** Small repairs. h:3 «لوله‌ای آلومینیومی را عمود نگه دارید» → «قائم»؛ h:31 «مدار مقاومت و القاوری» → «مدار مقاومت و سلف»؛ k:30 «حلقه مسی تنها، بدون بدن، خازن و لحیم» → «فقط تلفات سیم مسی به حساب آمده است؛ تلفات بدن، خازن و لحیم $Q$ واقعی را کم می‌کند»؛ k:36 «رشته‌های بسیار نازک و جدا از هم» → «رشته‌های بسیار نازک با روکش عایق»؛ z:111 «تفاوت سوم» → «عبارت سوم»؛ z:114 «$B$ برابر $2.994B_0$» → «$B=2.994B_0$ و $H=0.002994H_0$»؛ z:15 → «نسبت جریان رسانش به جریان جابه‌جایی»؛ i:88 «به بخشی از دستگاه می‌رساند» → «در بخشی از دستگاه به کار می‌برد»؛ d:76 «خون بدون اکسیژن» → «خون کم‌اکسیژن».

## Glossary, rows with first_chapter 8

The Persian words are those of the textbooks. The definitions need work:

| Row | Problem | Definition, ready to paste |
|---|---|---|
| eddy current | «ناخواسته» is not part of the meaning | جریان القایی که بر اثر تغییر میدان مغناطیسی در مسیرهای بسته درون یک رسانای پیوسته برقرار می‌شود. |
| demagnetizing factor | «میدان» unnamed: $H$ falls, $B$ rises | عدد N میان صفر و ۱، وابسته به شکل جسم و راستای میدان؛ H درون جسم برابر است با H بیرون منهای N ضرب در مغناطش. |
| magnetic susceptibility | circular; «اعوجاج $T_2^{*}$» means nothing | نسبت مغناطش ماده به میدان H؛ بی‌یکا. |
| diamagnetic؛ paramagnetic | «میدان را می‌راند» | ماده‌ای با پذیرفتاری منفی و کوچک؛ مغناطش آن مخالف جهت میدان است. / ماده‌ای با پذیرفتاری مثبت و کوچک؛ مغناطش آن هم‌جهت با میدان است. |
| relative permeability؛ relative permittivity | «نسبت … به خلأ» | نسبت نفوذپذیری مغناطیسی ماده به نفوذپذیری خلأ. / نسبت گذردهی الکتریکی ماده به گذردهی خلأ. |
| skin effect | «راندن جریان» | متمرکز شدن میدان و جریان متناوب در لایه‌ای نزدیک سطح رسانا، که مقاومت را زیاد می‌کند. |
| proximity effect؛ Litz wire | no verb; «جداعایق» is not a word | تغییر توزیع جریان یک رسانا بر اثر میدان متناوب رساناهای مجاور؛ تلفات را زیاد می‌کند. / سیمی از رشته‌های نازک عایق‌دار و به هم تابیده، برای کم کردن تلفات در بسامد بالا. |
| pre-emphasis | «پیش‌جبران» | تغییر حساب‌شده شکل موج جریان گرادیان، تا جمع میدان سیم‌پیچ و میدان جریان گردابی به شکل خواسته‌شده برسد. |
| bound surface current؛ electric polarization | «بر واحد»; the chapter writes «در یکای» | replace «بر واحد طول» by «در یکای طول», «بر واحد حجم» by «در یکای حجم» |
| boundary conditions | clashes with «boundary condition، شرط مرزی» (Ch 5): singular and plural as two terms | rename the English entry «electromagnetic boundary conditions», Persian «شرایط مرزی میدان الکترومغناطیسی» |
| active shielding | clashes three ways: it is defined as a coil, though «سیم‌پیچ پوششی» (Ch 22) is the coil and «پوشش غیرفعال» is a method; «پوشش‌دار فعال» is a further row | کم کردن میدان بیرون سیم‌پیچ گرادیان یا آهنربا با سیم‌پیچی دیگر که جریان آن در جهت مخالف است. In i:63: «در روش **پوشش فعال** ([active shielding]{.ltr})، سیم‌پیچ دومی میان سیم‌پیچ گرادیان و دیواره، با جریانی در جهت مخالف، قرار می‌گیرد.» |
| displacement current (Ch 7) | vacuum only; Ch 8 uses $\partial\mathbf D/\partial t$ | add: «در ماده، چگالی آن آهنگ تغییر میدان جابه‌جایی الکتریکی است.» |

## Layout (page image names)

1. `p-p48`, data table, tissue row: «[IT'IS 5.0]{.ltr} [@itis2025v5]» prints the name twice in broken order. Write only «داده [@itis2025v5]».
2. `p-p47`, derivation 6: the fraction of step 3 touches the line of step 2 (z:190). Use `$\partial\rho/\partial t=-(\sigma/\varepsilon_0\varepsilon_r)\,\rho$` or a display.
3. `p-p27`, `ch08-skin.tex:11`: the grid line at 0.37 runs through the label «یک‌هشتم دوره پس از بیشینه سطح»; add `fill=white`, or move it to 0.45. In `ch08-pre.tex:7` the label «گرادیان با پیش‌تأکید» touches the dotted curve. In `ch08-wire.tex:10`, «دقیق» → «حل دقیق».
4. Table of patterns (i:29–31) prints 0.31, 0.24 and −0.02; the calculation below uses 0.315, 0.241 and −0.020. Print the same digits.

No table has touching cells. Signs and Persian digits are in order on the pages. «هادی» is used only for the person.

## New recurring faults, for all writers

1. **«فاصله» for a difference of values.** Beside lengths → «اختلاف … با …».
2. **«تنها» after a noun** («حلقه تنها با … متناسب است») reads «only» → name what is left out.
3. **A noun straight after «در مرکز»، «هسته»، «معادله» joins it by ezafe** («در مرکز میدان می‌سازند»، «هسته آن دیواره»، «معادله ضخامت را …») → another order, or a verb between them.
4. **«گویی» as the first word** for a sphere reads «as if» → «یک گوی …».
5. **Plural of a compound term:** «ثابت‌های زمانی», not «ثابت زمانی‌ها».
6. **A list of things to check written as statements** → «آیا …».

## Nicknames, each with its term

- «زمان دور لوله» (h:43, h:48, h:65, z:93) → «ثابت زمانی جریان دور لوله»
- «زمان ضخامت» (z:93) → «ثابت زمانی نفوذ در ضخامت»
- «ناپدید شدن بار» → «کاهش چگالی بار»
- «نیرو نمی‌بیند» → «نیرو به آن وارد نمی‌شود» (the list has only the positive form)
- «مغز میله» → «بخش مرکزی میله»

## Not checked

The sources behind the citations, the program, and the printed numbers other than those named above. References to other chapters print as `?@sec-…` in the draft.
