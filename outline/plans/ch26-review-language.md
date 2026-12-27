# Chapter 26, review of the Persian editor

**Counts:** 11 WRONG, 26 MISLEADING, 16 UNCLEAR, 3 WISH; 56 rows.

`main` is `chapters/26-permanent-halbach-lowfield.qmd`; `a:13` is line 13 of `chapters/26/_26-a-current.qmd`, and so on for `b` to `j`,
`m`, `z`. Text after «Corrected» is ready to paste; where a row gives part of a sentence, the rest stays, with its references.
Numbers marked (program) were read in `companion/ch26/expected/`; I recalculated only what a row says.

**General judgement.** A strong chapter: one question carried to the last page, a wrong argument that is reasonable, honest numbers. The
scenes (the paper on the table, the sun on the magnet, the first guess about the cubes) should stay. The faults form six families:
one word for two things («چرخش», «گشتاور», «آزاد», «جای», «برگشتن», «آهنربا»); the Halbach rule, which literally says something else;
nicknames for terms («هزینه», «چرخش مشترک», «خمیدگی»); headings that are riddles; safety sentences that describe instead of
forbidding, or that can be read backwards as permission; conclusions about low field that are wider than their evidence.

## WRONG

**1 (WRONG)** d:29 (bold rule), d:54 (key idea), d:19, d:42, d:46, d:61, figure 26.5 label. Now: «هنگام پیمودن دایره، مغناطش دو برابر محل و در همان جهت می‌چرخد.» Problem: a place does not turn, and "twice the place" is not a quantity. In this book «مغناطش می‌چرخد» is always a motion in time (pulse, precession); here nothing moves. The key idea is read alone. Corrected, rule: «**زاویه مغناطش هر مکعب دو برابر زاویه محل آن روی دایره است؛ هر دو زاویه را از راستای بالا و در یک جهت می‌سنجیم.**» Key idea: «برای میدان یکنواخت و عمود بر محور لوله، زاویه مغناطش هر مکعب باید دو برابر زاویه محل آن روی دایره باشد ($\beta=2\varphi$)؛ آن‌گاه میدان همه مکعب‌ها در مرکز یکدیگر را تقویت می‌کند و در بیرون تقریباً خنثی می‌شود.» d:19: «از بالا تا کنار، زاویه محل ۹۰ درجه و زاویه مغناطش ۱۸۰ درجه تغییر می‌کند.» d:46: «اگر زاویه مغناطش $k$ برابر زاویه محل باشد و …». d:61: «اگر زاویه مغناطش دو برابر زاویه محل ولی در جهت مخالف باشد …». Headings: d:17 «قاعده هالباخ: $\beta=2\varphi$»؛ d:44 «آرایه‌هایی با ضریب دیگر». Figure label: «زاویه مغناطش دو برابر زاویه محل».

**2 (WRONG)** z:5. Now: «نیروی میان مکعب‌ها آن‌ها را به صورت منظم می‌چرخاند». Problem: lessons g and i say that the torque turns them; a net force does not. This is the summary. Corrected: «مکعب‌های همسایه به هر مکعب گشتاور نیرو وارد می‌کنند. این گشتاور مکعب‌های لق را با الگویی منظم می‌چرخاند و این چرخش در طرح نبود.»

**3 (WRONG)** f:19. Now: «هر دو لایه از ۱۳ حلقه مستقل یک شعاع دارد». Problem: reads "both layers share one radius": 13 numbers, not the 26 of the next sentence. Corrected: «آهنربا ۱۳ حلقه مستقل دارد و ۱۲ حلقه دیگر قرینه آن‌ها هستند. هر حلقه دو لایه دارد و شعاع هر لایه جداگانه انتخاب می‌شود. پس ۲۶ عدد را باید انتخاب کرد.»

**4 (WRONG)** f:33. Now: «حلقه‌های انتهایی، که از دو انتهای باز لوله می‌کاهند». Problem: "which subtract from the two open ends": no sense. Corrected: «حلقه‌های انتهایی در کمترین شعاع مانده‌اند، چون باید کاهش میدان در دو انتهای باز لوله را جبران کنند.»

**5 (WRONG)** i:103, caption of table 26.11. Now: «مرتبه‌های ۷ و ۹ کوچک‌اند و نیامده‌اند.» Problem: order 7 of the example magnet is 161 ppm (program, `j_harmonics.txt`), nearly the 181 ppm of order 8, which is printed; only order 9 (50 ppm) is small. Also the rows do not add up to 2790, and nobody says why. Corrected: add the row `| 7 | 1 | 160 |` and write «انحراف قله‌به‌قله جمله‌های هر مرتبه در کره ۲۰ سانتی‌متری. جمع سطرها با انحراف کل برابر نیست، چون بیشینه جمله‌های مختلف در یک نقطه قرار ندارد. مرتبه ۹ (۵۰ ppm در آهنربای نمونه) نیامده است.»

**6 (WRONG)** b:48, caption, against figure 26.3. Now: «در رده N48 دو خط در ۸۷ درجه … به هم می‌رسند.» Problem: the figure draws the reverse field of N45H only (column `h45` in the `.tex`). The lines that the reader sees cross near 90 degrees; 87 belongs to the N48 field, which is not drawn (my calculation: 87.4 and 90). Corrected: draw both fields, or label the line «میدان وارونه درون آرایه (N45H)» and write «میدان وارونه برای N45H رسم شده است؛ برای N48 حدود ۴ درصد بزرگ‌تر است و خط آن وادارندگی را در ۸۷ درجه قطع می‌کند.»

**7 (WRONG)** z:22, table 26.13. Now: «تغییر دما میان دو تنظیم بسامد (K) | حداکثر 0.3 | حدود ۱۲ دقیقه …». Problem: the quantity is in kelvin, the entry is a time. Corrected: leave this row with «—» in the last column and add «زمان رسیدن به تغییر ۰٫۳ کلوین، اگر هوا ناگهان ۲ درجه گرم‌تر شود ($\mathrm{min}$) | — | حدود 12».

**8 (WRONG)** b:14, z:161, z:194, z:221, glossary 766. Now: «تراوایی بازگشت». Problem: `outline/decisions.md` settles «نفوذپذیری» and forbids «تراوایی»; the reader of chapter 8 knows only «نفوذپذیری نسبی». Also «شیب آن بر حسب $\mu_0$» uses «بر حسب» as on the axes of a graph. Corrected: «شیب این خط، تقسیم بر $\mu_0$، **نفوذپذیری بازگشتی** ([recoil permeability]{.ltr}) است و یکا ندارد. ما مقدار ۱٫۰۵ را فرض می‌کنیم.» The same term in every other place (also e:34, f:47, b:56).

**9 (WRONG)** i:29, heading. Now: «خطایی که هم‌علامت است». Problem: the direction of the turn follows the sign of the torque, which changes round the ring; two sentences later the text rightly speaks of a pattern. The error is systematic, not of one sign. Corrected: «خطای منظم: چرخش مکعب‌ها بر اثر گشتاور نیرو». Also i:37 «این خطاها یکدیگر را خنثی نمی‌کنند، بلکه با هم جمع می‌شوند» → «اثر این چرخش‌ها بر میدان، برخلاف خطاهای تصادفی، یکدیگر را خنثی نمی‌کند».

**10 (WRONG)** a:37, b:12. Now: «میدان $\mathbf H$ وارونه، گشتاورها را به برگشتن وامی‌دارد»؛ «با حذف میدان وارونه قطبش تقریباً به مقدار پیشین برمی‌گردد. پس از زانو برنمی‌گردد: بخشی از حوزه‌ها برگشته‌اند.» Problem: «برگشتن» is "return" and "be reversed"; the second passage says that it does not return because the domains have returned. a:37 also says that the field forces the reversal, but below the knee it does not. Corrected a:37: «میدان $\mathbf H$ وارونه در جهت وارونه کردن گشتاورها عمل می‌کند، ولی تا اندازه معینی موفق نمی‌شود.» b:12: «پس از زانو قطبش به مقدار پیشین نمی‌رسد، چون مغناطش بخشی از حوزه‌ها وارونه شده است.» a:13: «برگرداندن آن‌ها» → «وارونه کردن آن‌ها».

**11 (WRONG)** e:3. Now: «سپس هزینه واقعی بودن را گام به گام کم می‌کنیم». Problem: says that the cost is reduced; meant is that the losses are subtracted from the field. Corrected: «و سپس گام به گام حساب می‌کنیم که هر محدودیت آهنربای واقعی چقدر از این میدان می‌کاهد.» «هزینه» is the nickname of the whole lesson, and it also stands for mass, iron and lost field in b, f, j, m: heading e:17 «چهار عامل کاهش میدان»; caption e:36 «بیشترین کاهش از فاصله خالی میان مکعب‌هاست.»

## MISLEADING: safety

**12 (MISLEADING)** g:54. Now: «این فهرست دستور کار نیست. سوار کردن آهنربا را کسی انجام می‌دهد که آموزش عملی دیده است». Problem: «انجام می‌دهد» describes, it does not forbid; the eight detailed points that follow then read as sufficient. Corrected: «این فهرست دستور کار نیست و رعایت آن برای کار ایمن کافی نیست. فقط کسی باید آهنربا را سوار کند که برای همین کار آموزش عملی دیده است، و پیش از آغاز باید ارزیابی خطر همان کارگاه انجام شده باشد.» Heading g:52 «اصول سوار کردن» → «خطرهای سوار کردن آهنربا».

**13 (MISLEADING)** g:23, g:68 (key idea). Now: «نیرو در آخرین میلی‌مترها ناگهان زیاد می‌شود». Problem: read alone it says that a few centimetres are a safe distance. The chapter's own table disproves it for large cubes: 50 mm cubes attract with 384 N at 20 mm. Corrected key idea: «میدان پراکنده یک آهنربای هالباخ کامل کوچک است، ولی قطعه‌های آن همیشه به یکدیگر و به هر جسم آهنی نیرو وارد می‌کنند: می‌کشند، می‌رانند یا می‌چرخانند. نیرو با نزدیک شدن به سرعت زیاد می‌شود، برای مکعب بزرگ از چند سانتی‌متری خطرناک است، و قاب باید آن را مهار کند، نه دست.» g:23: «نیروی مکعب ۱۲ میلی‌متری در چند میلی‌متر آخر به سرعت زیاد می‌شود، پس واکنش انسان دیر است. مکعب ۵۰ میلی‌متری در فاصله ۲۰ میلی‌متر هم ۳۸۴ نیوتن نیرو دارد.» («می‌کشند یا می‌چرخانند» also denied the repulsion that the same lesson calculates.)

**14 (MISLEADING)** g:64. Now: «آهنربای بزرگ‌تر از ده سانتی‌متر مکعب را یک مرور علمی از همان آغاز خطرناک می‌داند. مکعب ۱۲ میلی‌متری ۱٫۷ سانتی‌متر مکعب است …». Problem: a limit read backwards: the cube of the project is below it, so it is harmless. Corrected, add: «این مرز نمی‌گوید مکعب ۱۲ میلی‌متری بی‌خطر است: دو تای آن‌ها با ۸۵ نیوتن به هم فشرده می‌شوند و کار ما با هزاران مکعب است.» For the same reason g:23 «انتخاب مکعب کوچک … تصمیمی ایمنی هم هست» → «مکعب کوچک ساخت را طولانی می‌کند، ولی نیروی هر برخورد را کم می‌کند؛ خطر را از میان نمی‌برد.»

**15 (MISLEADING)** g:58. Now: «در هر لحظه فقط یک مکعب باید آزاد باشد.» Problem: «باید آزاد باشد» reads as a duty to leave one cube loose; and «آزاد» is, in lesson i, the fault itself (a cube loose in its pocket). Corrected: «**هیچ‌گاه نباید بیش از یک مکعب بیرون از جعبه باشد.** بقیه باید با فاصله‌انداز و دور از میز کار در جعبه بمانند.» The same in z:127.

**16 (MISLEADING)** g:56. Now: «کسی با ضربان‌ساز یا کاشتنی فعال نباید وارد کارگاه و انبار شود.» Problem: «کاشتنی فعال» is not explained, and a reader with a steel clip or plate concludes that the rule does not concern them. The glossary word is «ایمپلنت» (chapters 12 and 14, and j:45 of this chapter); two words for one thing. Corrected: «**کسی که ضربان‌ساز، دفیبریلاتور یا هر ایمپلنت الکترونیکی دیگری دارد نباید وارد کارگاه و انبار شود.** کسی که ایمپلنت یا ترکش فلزی دارد باید پیش از ورود با مسئول ایمنی و پزشک خود مشورت کند.» (Expert: please confirm the second sentence against `outline/facts/standards-safety.md`.) z:225 «کاشتنی» → «ایمپلنت».

**17 (MISLEADING)** g:48 (caption), j:47. Now: «ناحیه خطر به نیم متری اطراف دستگاه محدود می‌شود»؛ «با ناحیه خطری در حد نیم متر». Problem: a promise without its conditions, and not the table: 0.60 and 0.66 m from the centre. In j:47 the result of one unbuilt design becomes a property of all low-field scanners. Corrected caption: «در این محاسبه، برای آهنربای کامل و بدون آهن در اطراف، خط ۰٫۵ میلی‌تسلا در هیچ جهتی بیش از ۰٫۶۶ متر با مرکز فاصله ندارد. منحنی نقطه‌چین همان مکعب‌ها را در حالت هم‌جهت نشان می‌دهد، که می‌تواند در انبار یا جعبه رخ دهد.» j:47: see row 24.

**18 (MISLEADING)** b:50, b:52, z:23. Now: «دمای مجاز»؛ «گرم‌ترین دمای مجاز مکعب 110»؛ «هیچ مرحله ساخت، انبار یا حمل گرم‌تر از ۱۱۰ درجه نباشد». Problem: «مجاز» is a verdict, but the number rests on the chosen criterion 0.8 and on the reverse field in the COMPLETE array. During building, or with like poles facing, the reverse field can be larger (answer 3 of the same lesson says so), so 110 is not shown for «هر مرحله ساخت». In the sheet the warning on glue and frame is lost. Corrected b:50: «با این معیار، دمای N48 در آرایه کامل باید کمتر از ۶۹ درجه و دمای N45H کمتر از ۱۱۹ درجه بماند.» b:52, add: «این حد برای آرایه کامل حساب شده است؛ هنگام ساخت، که چیدمان همسایه‌ها متفاوت است، باید دما را بسیار پایین‌تر نگه داشت.» z:23: «حد بالای دما در آرایه کامل، با معیار ۰٫۸؛ چسب و قاب حد کمتری دارند ($^\circ\mathrm C$)».

**19 (MISLEADING)** g:46, z:24. Now: «خواسته … برآورده شده است». Problem: nothing has been built; the conditions come two sentences later. Corrected: «طرح روی کاغذ این خواسته را برآورده می‌کند (@fig-ch26-stray)، با دو شرط. …»

**20 (MISLEADING)** g:57. Now: «آهن باید بیرون بماند: … بدون پیچ‌گوشتی و کلید فولادی در جیب.» Problem: outside what? And only the pocket is forbidden. Corrected: «**هیچ جسم آهنی یا فولادی نباید نزدیک میز کار باشد:** ابزار غیرآهنی، میز چوبی یا آلومینیومی، و جیب خالی از ابزار، کلید و تلفن.»

## MISLEADING: low field, medicine, advertising

**21 (MISLEADING)** j:40, z:107. Now: «سکته در ۴۵ نفر از ۵۰ بیمار دیده شد»؛ «۵ بیمار از ۵۰ نفر ضایعه دیده‌شدنی نداشتند». Problem: the first does not say that all 50 HAD a stroke (`outline/facts/physics-clinical.md`, section 9); it can be read as "45 of 50 patients had one". The second says that five had no visible lesion at all. Corrected j:40: «در مطالعه‌ای با دستگاه ۶۴ میلی‌تسلا، هر ۵۰ بیمار سکته ایسکمیک داشتند. ضایعه در تصویر ۴۵ نفر دیده شد و در تصویر ۵ نفر دیده نشد [@yuen2022]. پس اگر ضایعه‌ای در چنین تصویری دیده نشود، سکته رد نشده است.» z:107: «در مطالعه نام‌برده، ضایعه ۵ نفر از ۵۰ بیمار دچار سکته در تصویر دیده نشد.»

**22 (MISLEADING)** j:45. Now, bold: «ایمپلنت و هوا تصویر را کمتر خراب می‌کنند». Problem: the bold part is what stays; the next sentence says only that it is no permission. Corrected: «**اعوجاج تصویر کنار فلز و هوا کوچک‌تر است،** چون تغییر بسامد آن‌ها با میدان متناسب است. این نکته فقط درباره تصویر است. نیرو و گرم شدن ایمپلنت موضوع دیگری است و کسی که ایمپلنت دارد نباید بر پایه این جمله وارد دستگاه شود.»

**23 (MISLEADING)** j:46. Now: «توان RF کمی در بدن جذب می‌شود.» Problem: an unconditional promise; the power depends on pulse, sequence and coil. Corrected: «**با توالی یکسان، توان RF جذب‌شده در بدن بسیار کمتر از ۳ تسلا است؛** مقدار آن را باید برای هر سیم‌پیچ و توالی حساب کرد (@sec-ch37).»

**24 (MISLEADING)** j:47. Now: «جای آن ساده است: بدون هلیوم، بدون لوله خروج گاز، با ناحیه خطری در حد نیم متر و توانی در حد لوازم خانگی. دستگاهی را می‌توان کنار تخت بیمار برد.» Problem: the tone of a brochure; no source, one design for all, and «دستگاهی را می‌توان» sounds like the bench scanner of the group. Corrected: «**نیاز به هلیوم و لوله تخلیه ندارد.** میدان پراکنده آهنربای هالباخ نیز کوچک است (@tbl-ch26-stray). یکی از محصول‌های @tbl-ch26-machines برای تصویربرداری کنار تخت بیمار ساخته شده است؛ دستگاه رومیزی این کتاب چنین کاربردی ندارد.»

**25 (MISLEADING)** j:53, key idea. Now: «در میدانی نزدیک ۵۰ میلی‌تسلا، هالباخ کمترین جرم و میدان پراکنده کوچک را می‌دهد». Problem: j:32 has just told the reader that the masses must not be compared (other openings, shields, yokes). A superlative without its set. Corrected: «در میان آهنرباهای @tbl-ch26-machines، آهنرباهای هالباخ سبک‌ترند و میدان پراکنده کوچکی دارند. آهنربای یوغ‌دار دسترسی بازتری می‌دهد، و میدان سیم‌پیچ مسی قابل تغییر است ولی توان پیوسته می‌خواهد. هیچ‌کدام نسبت سیگنال به نوفه کم در میدان ضعیف را جبران نمی‌کند.»

**26 (MISLEADING)** «میدان‌پایین» as a noun: j:3 «سه راه دیگر برای میدان‌پایین», heading j:34 «میدان‌پایین چه نمی‌تواند بکند», j:53 «کمبود سیگنال میدان‌پایین», heading j:42 «و چه می‌تواند». Problem: "low-field" is an adjective, and a field "can" nothing; the closed chapters write «میدان ضعیف». «و چه می‌تواند» is a fragment that no index can use. Rule: «میدان‌پایین» only as an adjective of a magnet, device or image; for the field itself «میدان ضعیف». Corrected headings: j:34 «محدودیت‌های تصویربرداری در میدان ضعیف»؛ j:42 «برتری‌های میدان ضعیف». j:3: «برای میدان ضعیف سه نوع آهنربای دیگر هم وجود دارد.»

## MISLEADING: other

**27 (MISLEADING)** «چرخش مشترک»: i:49, i:51, i:67, z:195, figures 26.14 and 26.15 («خطای مشترک»). Problem: never defined; "common rotation" is naturally the rotation of all cubes together by the same angle in the same sense, that is, a turned magnet, which would spoil nothing. Corrected: define in i:37 «اگر همه مکعب‌ها به یک اندازه، ولی هر کدام در جهت گشتاور نیروی خود، بچرخند، آن را **چرخش منظم** می‌نامیم.» Then «چرخش منظم» in table headers, axis, labels and z:195; caption 26.14: «چرخش منظم ۰٫۱ درجه‌ای انحرافی حدود چهار برابر خطای تصادفی ۰٫۲ درجه‌ای می‌سازد.» (1947 against 500)

**28 (MISLEADING)** «گشتاور» alone for torque: g:3, g:27, g:29, i:31, i:37, i:41, i:109, z:203, caption 26.13, map label «نیرو و گشتاور», main:15. Problem: in a, c, d and z «گشتاور» is the magnetic moment (d:42 «جمع گشتاورها صفر است»); the standard lists exactly this trap. «چرخشی که گشتاور همسایه‌ها …» can be read as the moment of the neighbours. Corrected: «گشتاور نیرو» in all these places; d:42 «جمع گشتاورهای مغناطیسی». Key idea i:109: see row 30.

**29 (MISLEADING)** «جای مکعب» is the position (table 26.8, «جای مکعب، ۰٫۱ میلی‌متر»), the pocket (i:31 «جای مکعب ۱۲ میلی‌متری را ۱۲٫۲ میلی‌متر ساخته‌ایم», z:41, z:68, figure labels) and free space («جای شیم»). main:5 «مکعب‌ها و جای آن‌ها هم با دقت ۰٫۱ میلی‌متر ساخته می‌شوند» can be all three. «آزاد در جای خود» is then nearly a contradiction. Corrected: pocket = «حفره» (row for the glossary below), position = «محل». i:31: «فرض کنید برای مکعب ۱۲ میلی‌متری حفره‌ای با ضلع ۱۲٫۲ میلی‌متر ساخته‌ایم تا مکعب آسان وارد شود. این اختلاف ۰٫۲ میلی‌متری **لقی** است.» Labels: «فشرده به دو دیواره حفره»، «لق در حفره»؛ figure 26.15 «مکعب لق در حفره ۱۲٫۲ میلی‌متری»؛ table 26.8 «محل مکعب»، «محل کل حلقه». In lesson i, summary and answers «مکعب آزاد» → «مکعب لق».

**30 (MISLEADING)** i:109, key idea. Now: «یکنواختی آهنربای هالباخ را ثابت بودن مکعب‌ها تعیین می‌کند، نه یکنواختی طرح روی کاغذ.» Problem: by table 26.9 the magnet has 1830 ppm even with zero turn, and one third of the magnets at most meets 1600. Rotations do not «جمع می‌شود», their field errors do. Corrected: «خطاهای تصادفی مکعب‌ها بخشی از یکدیگر را خنثی می‌کنند، ولی مکعب‌های لق بر اثر گشتاور نیروی همسایه‌ها با الگویی منظم می‌چرخند و اثر آن‌ها خنثی نمی‌شود. در آهنربایی مانند طرح ما، دقت ساخت و محکم بودن مکعب‌ها انحراف را تعیین می‌کند، نه انحراف طرح روی کاغذ.»

**31 (MISLEADING)** i:27. Now: «تا اینجا زهره تقریباً درست می‌گوید: هیچ یک از این خطاها، در میانه، از ۱۶۰۰ بیشتر نشد.» Problem: that is each error alone. Together, and still without any systematic turn, the median is 1830 and two thirds of the magnets fail (the text says it itself 40 lines later). Corrected: «تا اینجا به نظر می‌رسد زهره درست می‌گوید: میانه انحراف با هر یک از این خطاها، به تنهایی، کمتر از ۱۶۰۰ ppm است. ولی در آهنربای واقعی همه خطاها با هم وجود دارند، و یکی از آن‌ها تصادفی نیست.»

**32 (MISLEADING)** i:69 to i:71, z:19. Now: «آیا ۲۸۰۰ خوش‌بینانه است؟ شاید.» and in the sheet «حدود 2800» without a condition. Problem: every measured magnet of the next table is worse (4700 to 34143), so «شاید» is too weak; and other chapters will read the sheet alone. Corrected: «در مقایسه با آهنرباهای ساخته‌شده، بله. عدد ۲۸۰۰ به دقتی وابسته است که گروه هنوز نشان نداده است، و همه مقدارهای اندازه‌گیری‌شده زیر از آن بزرگ‌ترند.» z:19: «انحراف پس از ساخت، پیش از شیم‌بندی، با فرض چرخش منظم ۰٫۱ درجه ($\mathrm{ppm}$)».

**33 (MISLEADING)** z:30, caption. Now: «همه عددهای ستون آخر حاصل محاسبه‌اند». Problem: the bore, 25 rings, 22 mm, 12 mm and the grade are choices; $-1200$ is a maker's value; 75 kg is a rough guess (j:30). Corrected: «برگه مشخصات آهنربای دستگاه رومیزی. ستون آخر از انتخاب‌های طرح، داده سازنده و محاسبه تشکیل شده است؛ هیچ عدد آن اندازه‌گیری نشده است.»

**34 (MISLEADING)** i:86. Now: «در آزمون ما، فقط با خطای قدرت، انحراف از ۱۱۰۰ به ۴۷۰ ppm رسید، با اندازه‌گیری‌هایی که خود ۰٫۲ درصد خطا داشتند.» Problem: reads as a laboratory test with real cubes; it is one simulated magnet. Its 1100 is also near the 95 per cent value of table 26.8 (1130), not the median 800, so the gain looks larger than usual. Corrected: «در شبیه‌سازی یک آهنربا، فقط با خطای قدرت، انحراف از ۱۱۰۰ به ۴۷۰ ppm رسید. در این شبیه‌سازی فرض کردیم اندازه‌گیری هر مکعب ۰٫۲ درصد خطا دارد. انحراف آغازین این آهنربا از میانه ۸۰۰ در @tbl-ch26-random بزرگ‌تر بود.»

**35 (MISLEADING)** «استوانه پر»: e:5, e:21, e:57 (key idea), z:37, figure 26.7. Problem: a "full cylinder" is a solid one without a bore; e:7 even says «استوانه‌ای توخالی … را از ماده پر کنید». Read alone, the key idea gives the field inside a solid cylinder. Corrected e:7: «استوانه‌ای توخالی و بسیار بلند در نظر بگیرید، با شعاع درونی $r_i$ و بیرونی $r_o$، که دیواره آن سراسر از ماده مغناطیسی است.» Key idea: «میدان درون استوانه هالباخ توخالی و بی‌پایان، با دیواره یکپارچه، $B_r\ln(r_o/r_i)$ است؛ در آهنربای مکعبی ما فاصله‌های خالی حدود سه‌چهارم آن را کم می‌کنند، …» Label: «دیواره یکپارچه، بی‌پایان». Table: «دیواره یکپارچه، بی‌پایان، مغناطش پیوسته …».

**36 (MISLEADING)** f:47. Now: «سه وارسی انجام دادیم. … این وارسی‌ها درستی محاسبه را نشان می‌دهند.» Problem: two are listed, and changing the permeability from 1.02 to 1.08 tests the sensitivity to an assumption, not the correctness. Corrected: «مکعب دقیق به جای دوقطبی، میدان میانگین را کمتر از یک در میلیون و انحراف را ۹ ppm تغییر می‌دهد؛ پس تقریب دوقطبی کافی است. اگر نفوذپذیری بازگشتی به جای ۱٫۰۵ برابر ۱٫۰۲ یا ۱٫۰۸ باشد، میدان ۵۰٫۵ یا ۴۹٫۵ میلی‌تسلا می‌شود و انحراف کمتر از ۳۰۰ ppm می‌ماند؛ پس نتیجه به این فرض حساس نیست. هیچ‌کدام درباره خطای ساخت چیزی نمی‌گوید.»

**37 (MISLEADING)** «پسماند»: a:17 (term), j:9. Problem: in Persian school physics «پسماند» is the usual word for hysteresis («حلقه پسماند»), from memory. Here it is the remanence, and j:9 «یوغ جریان گردابی و پسماند مغناطیسی خود را هم دارد» falls back into the other meaning. Chapter 21 calls hysteresis «هیسترزیس». I would keep the short word and close the door once. Corrected a:17, add after the definition: «در بعضی کتاب‌ها پسماند نام پدیده هیسترزیس است؛ در این کتاب پسماند همیشه مقدار $B_r$ است.» j:9: «یوغ جریان گردابی و هیسترزیس خود را هم دارد.»

## UNCLEAR

**38 (UNCLEAR)** Title, main:1, also `outline/chapters.yml` and the old chapter 27, line 18 (coordinator). Now: «آهنربای دائمی و هالباخ؛ آهنربای مقاومتی؛ معماری میدان‑پایین». Problem: a list with semicolons; the Halbach array IS a permanent magnet, so «و» separates what belongs together; «معماری» is a translation; the non-breaking hyphen prints as a minus and the rest of the book writes a zero-width non-joiner; the resistive magnet has only half a page. Corrected: **«آهنربای دائمی، آرایه هالباخ و آهنرباهای میدان‌پایین»** (shorter alternative: «آهنربای دائمی و آرایه هالباخ»).

**39 (UNCLEAR)** Headings that are riddles or claims (standard, section 4, rule 7). b:16 is also false for the array: the next paragraph says that the neighbours count too. Corrected: h:1 «یک درجه، ۲۶۰۰ هرتز» → «تغییر میدان با دما: ۲۶۰۰ هرتز بر درجه»؛ i:1 «عدد کاغذ و عدد میدان‌سنج» → «خطای ساخت: انحراف طرح و انحراف آهنربای واقعی»؛ i:5 → «خطای یکسان و خطای متفاوت مکعب‌ها»؛ i:88 «خطا چه شکلی دارد؟» → «سهم مرتبه‌های مختلف در انحراف»؛ b:16 → «نقطه کار: اثر شکل آهنربا و همسایه‌ها»؛ b:26 «دما هر دو طرف را تغییر می‌دهد» → «اثر دما بر وادارندگی و میدان وارونه»؛ c:1 → «تقریب دوقطبی برای یک مکعب»؛ j:1 → «درس تکمیلی: مقایسه آهنرباهای میدان‌پایین».

**40 (UNCLEAR)** main:26, caption of the map. Now: «هر بخش عددی به بخش بعد می‌دهد؛ عدد روی کاغذ پاسخ پرسش فصل نیست.» Problem: read first as "every numerical part". Corrected: «نتیجه هر بخش ورودی بخش بعد است. انحراف محاسبه‌شده برای طرح، پاسخ پرسش فصل نیست؛ خطای ساخت را هم باید حساب کرد.»

**41 (UNCLEAR)** main:5. Now: «شش برابر بهتر از خواسته‌ایم.» Problem: «خواسته‌ایم» is the verb "we have wanted"; and "six times better" has no operation. Corrected: «انحراف طرح یک‌ششم مقدار پذیرفته در برگه است.»

**42 (UNCLEAR)** «مکعب تنها»: b:18, b:20; a:41 «یک آهنربای تنها». Now: «برای مکعب تنها این میدان $B_r/(3\mu_0)$ است.» Problem: read as "for the cube only this field is …". Corrected: «برای یک مکعب منفرد، این میدان $B_r/(3\mu_0)$ است.» b:20: «پس میدان وارونه بعضی مکعب‌ها کمتر و بعضی بیشتر از مکعب منفرد است.» a:41: «درون یک آهنربای منفرد».

**43 (UNCLEAR)** b:10 to b:18, two curves with one name. Problem: «منحنی مغناطش‌زدایی» is defined as polarization against $H$ and called almost horizontal; four lines later it has a slope of 1.05, and the operating line is drawn «در نمودار $B$ بر حسب $H$» and cuts «منحنی». Corrected, add after b:12: «همین داده را می‌توان به صورت $B$ بر حسب $H$ هم رسم کرد، چون $B$ برابر است با جمع قطبش و $\mu_0H$. در این نمودار، منحنی پیش از زانو خط راستی با شیب نزدیک $\mu_0$ است.» A small figure of the two curves with knee, line and operating point would help more than words: the lesson has four new terms and none of them is drawn.

**44 (UNCLEAR)** «رده»: main:13, b:5. Problem: used in the aims, the guess box and a heading, never explained. Corrected b:5: «فروشنده دو **رده** ([grade]{.ltr}) پیشنهاد می‌کند. رده نامی است که سازنده به ماده‌ای با پسماند و وادارندگی معین می‌دهد.» Table header «کمترین $H_{cJ}$» → «حداقل $H_{cJ}$ اعلام‌شده», otherwise it reads as the lowest value over the temperature.

**45 (UNCLEAR)** «آهنربا» for one cube, for the whole magnet and for the material. Worst: b:18 «آهنربا روی کدام نقطه منحنی است؟»؛ f:67 «۳۱۲۶ آهنربا را بدون آسیب کنار هم بگذارد»؛ g:62 «آهنربا را نباید سوراخ کرد»؛ figure 26.7 «اثر آهنرباها بر یکدیگر»؛ j:9 «۸۸ کیلوگرم آهنربا»؛ m:54 «چند کیلوگرم آهنربا». Rule: one piece «مکعب» or «قطعه», the whole «آهنربا», the substance «ماده مغناطیسی». Corrected: b:18 «هر مکعب روی کدام نقطه منحنی است؟»؛ f:67 «چگونه ۳۱۲۶ مکعب را بدون آسیب دیدن افراد و قطعه‌ها کنار هم بگذارد»؛ g:62 «مکعب را نباید …»؛ figure «اثر مکعب‌ها بر یکدیگر»؛ j:9 and m:54 «کیلوگرم ماده مغناطیسی».

**46 (UNCLEAR)** a:19, a:25. Now: «جریان این نوار در هر متر ارتفاع برابر $M$ است» and «کار حلقه‌ای با جریان ۱۲٬۹۰۰ آمپر را انجام می‌دهد». Problem: the display shows $Ma$, which no sentence announces; and in a lesson whose heading is «نگه داشتن میدان کار نمی‌خواهد» the cube now «کار … انجام می‌دهد». Corrected: «این جریان به ازای هر متر ارتفاع $M$ آمپر است، پس جریان کل نوار برای ضلع $a$ برابر است با حاصل‌ضرب $M$ در $a$:» and «پس هر مکعب ۱۲ میلی‌متری، با جرم ۱۳ گرم، همان میدانی را می‌سازد که نوار جریانی با ۱۲٬۹۰۰ آمپر می‌سازد، بدون گرما.»

**47 (UNCLEAR)** c:24. Now: «برای یک میله یا یک ورق چنین نیست و دوقطبی دیرتر خوب می‌شود.» Problem: "the dipole recovers later". Corrected: «برای یک میله یا یک ورق این تصحیح حذف نمی‌شود، پس تقریب دوقطبی در فاصله دورتری به همین دقت می‌رسد.»

**48 (UNCLEAR)** f:13, z:174. Now: «خمیدگی میدان در مرکز صفر است»، «رو به پایین خمیده است». Problem: the settled word is «مشتق دوم» (`picture-words.yml`; chapters 1, 5, 7); the checker missed it because of the word order. Corrected: «مشتق دوم $g$ نزدیک صفحه حلقه منفی و دورتر مثبت است و در $x=R/\sqrt6\approx0.41R$ صفر می‌شود. پس اگر دو حلقه را در $\pm0.41R$ بگذاریم، مشتق دوم میدان در مرکز صفر است.» f:15: «مشتق دوم میدان حلقه‌های نزدیک و دور در مرکز علامت مخالف دارد.»

**49 (UNCLEAR)** h:33, h:35. Now: «گرمای نایکنواخت شکل میدان را عوض می‌کند و بسامد آن را اصلاح نمی‌کند.» Problem: heat is not temperature, and the second half reads "and does not correct its frequency". Corrected: heading «دمای نایکنواخت»؛ «اگر دما در همه آهنربا یکسان نباشد، توزیع میدان تغییر می‌کند و تنظیم بسامد این تغییر را جبران نمی‌کند.» h:50 «گرم شدن یکسان را اندازه‌گیری مکرر بسامد جبران می‌کند» → «اثر گرم شدن یکسان با اندازه‌گیری و تنظیم مکرر بسامد جبران می‌شود».

**50 (UNCLEAR)** h:27. Now: «عدد فرضی در تبادل گرما نقش مستقیم دارد: با ضریب دو برابر، ۶ دقیقه می‌ماند.» Problem: what remains? Corrected: «این زمان به مقدار فرض‌شده برای تبادل گرما بستگی دارد: اگر تبادل گرما دو برابر باشد، آهنربا پس از ۶ دقیقه ۰٫۳ درجه گرم می‌شود.»

**51 (UNCLEAR)** i:9, i:41. Now: «سهم آن با نسبت $(163/63)^3=17$ بزرگ‌تر است: حدود ۱۵۰ ppm.» Problem: 150 ppm is not the contribution of the cube but of its half-per-cent error. i:41 «مقایسه با @tbl-ch26-random روشن است: یک درجه خطای تصادفی … ۱۹۰۰»: the table has 0.2 degrees only. Corrected i:9: «در نقطه‌ای از لبه کره که ۶۳ میلی‌متر با مکعب فاصله دارد، اثر همین خطای نیم‌درصدی $(163/63)^3=17$ برابر می‌شود: حدود ۱۵۰ ppm. پس خطای هر مکعب بیشترین اثر را در نقطه‌های نزدیک خودش دارد، …» i:41: «برای مقایسه: برنامه برای خطای تصادفی با انحراف معیار یک درجه، میانه ۱۹۰۰ ppm می‌دهد.»

**52 (UNCLEAR)** i:82, i:90, i:105. Now: «طرح نگهدارنده شیم را برای ۱۸٬۰۰۰ ppm آماده می‌کند»؛ «شیم‌بندی در عمل انحراف را پنج تا بیست برابر کم کرده است»؛ «یک آهنربای نمونه کنار می‌گذاریم»؛ «تغییرهای آهسته در کره». Problem: first noun chain can be split in three ways; «N برابر کم» is not an operation; «کنار می‌گذاریم» is also "discard"; «آهسته» is time, here space is meant. Corrected: «زهره نگه‌دارنده شیم را چنان طراحی می‌کند که برای انحراف ۱۸٬۰۰۰ ppm هم کافی باشد، ولی …»؛ «در این اندازه‌گیری‌ها، انحراف پس از شیم‌بندی میان یک‌پنجم و یک‌بیستم مقدار پیشین بود»؛ «برای @sec-ch27 یک آهنربای نمونه انتخاب می‌کنیم»؛ «یعنی میدان از یک سوی کره تا سوی دیگر به آرامی تغییر می‌کند و نوسان ریز ندارد».

**53 (UNCLEAR)** Figure 26.13 and i:61, i:86. Now: «دو نیروی فشار، مکعب را به دو دیواره مرجع می‌چسباند.» Problem: «چسباندن» is gluing, and i:61 has both acts: press, then glue. Corrected: «راست: دو نیرو مکعب را به دو دیواره مرجع حفره می‌فشارند. چپ: مکعب لق بر اثر گشتاور نیروی همسایه‌ها می‌چرخد. زاویه برای دیده شدن بزرگ‌تر از مقدار واقعی رسم شده است.»

## WISH

**54 (WISH)** j:7, definition of the yoke. Now: «شار را از بیرون برمی‌گرداند». It can be read "brings the flux back from outside". Better: «این قطعه آهنی **یوغ** ([yoke]{.ltr}) است و مسیر برگشت شار از پشت یک صفحه به پشت صفحه دیگر را می‌سازد.»

**55 (WISH)** g:27. Now: «پس مکعبی که در جای خود آزاد باشد حتماً می‌چرخد». The torque is given as «حداکثر», so for some cubes it is small. Better: «پس مکعب لق، جز در محل‌هایی که گشتاور نیرو نزدیک صفر است، می‌چرخد تا دیواره آن را متوقف کند.» g:31: «دو نیمه آهنربا با نیروی ۵۰۰ نیوتن از هم دور می‌شوند» → «دو نیمه آهنربا یکدیگر را با ۵۰۰ نیوتن می‌رانند».

**56 (WISH)** a:3, a:51, m:6. «آهنربای مسی همین دستگاه» (the device has none) → «اگر همین میدان را با سیم‌پیچ مسی می‌ساختیم، پیوسته ۱٫۲ کیلووات توان می‌خواست». «این میدان وارونه چه وقت خطرناک می‌شود؟» (danger is for people in this chapter) → «این میدان وارونه چه وقت بخشی از مغناطش را از میان می‌برد؟»؛ likewise exercise 2 «کدام یک در ۲۰ درجه در خطر است؟» → «کدام یک در ۲۰ درجه بخشی از مغناطش خود را از دست می‌دهد؟» m:6 «بدون فکر یکنواختی» → «بدون در نظر گرفتن یکنواختی».

## Glossary

| Row | Now | Proposal |
|---|---|---|
| 766 recoil permeability | تراوایی بازگشت | «نفوذپذیری بازگشتی»: «شیب $B$ بر حسب $H$ در بخش راست منحنی مغناطش‌زدایی، تقسیم بر نفوذپذیری خلأ.» |
| 67 Halbach array | «میدان را در یک سو متمرکز می‌کند» | Fits the flat array only, not the ring of this chapter: «چینشی از آهنرباهای دائمی که جهت مغناطش در آن از هر قطعه به قطعه بعد می‌چرخد، تا میدان در یک سو (در حلقه: درون آن) تقویت و در سوی دیگر تقریباً خنثی شود.» |
| 66 permanent magnet | «منبع میدان ایستا بدون نیاز به جریان پیوسته» | A superconducting coil in persistent mode needs no supply either: «ماده‌ای که پس از مغناطیده شدن، بدون جریان الکتریکی در سیم، میدان مغناطیسی پایا می‌سازد.» |
| 760 magnetic domain | «بخش کوچکی از ماده فرومغناطیس که همه گشتاورهای آن …» | add «مغناطیسی» after «گشتاورهای» |
| 763 intrinsic coercivity | good | add: «در فصل ۲۶ «وادارندگی» همیشه همین کمیت است.» |
| 764, 765 | «نمودار قطبش یا B» | good; the text must say it too (row 43) |
| 768 irreversible loss | «کاهشی از پسماند که …» | «کاهشی از مغناطش که با سرد کردن آهنربا جبران نمی‌شود و فقط مغناطیدن دوباره آن را جبران می‌کند.» |
| 769 yoke | «از یک قطب به قطب مقابل» | good |
| new | grade | رده: «نام سازنده برای ماده‌ای با پسماند و وادارندگی معین.» |
| new | knee (of the demagnetization curve) | زانوی منحنی |
| new | pocket, clearance | حفره؛ لقی: «اختلاف ضلع حفره و ضلع قطعه درون آن.» |

Settled spelling: «نگه‌دارنده», four times «نگهدارنده» here (chapters 1, 3, 10, 16, 25 have the settled form). h:46 «کم‌تر» → «کمتر».

## Print

1. Answers, printed pages 40 and 41, all ten self-test lines: the first number jumps into the heading and prints as «بخش ۱ .26.2) حوزه‌های». Put the answers on a new line after the bold heading, or write «پاسخ ۱:».
2. Figure 26.14 prints 266 for the design, the text and tables 270 and 271. In this chapter 266 is also the calculated value of the OTHER magnet (main:7). Print 270 in the figure.
3. Printed page 26 holds only figure 26.11 and page 31 only two figures, each with large empty areas; figure 26.11 also stands inside the safety list.
4. Table 26.10: three magnets in one cell with slashes read as a division. One row for each magnet.
5. Table 26.13 mixes Persian and Latin digits in one cell («3126 عدد، ۱۲ میلی‌متر»): split it into rows for number, side and grade.

## New recurring faults, for all writers

- «می‌چرخد» for a pattern in space. Magnetization that differs from place to place does not turn: give the angle as a function of the place.
- «برگشتن» is "return" and "be reversed": for domains and moments «وارونه شدن».
- «N برابر محل» and similar: a multiple needs a quantity (angle, distance), not a thing.
- «مشترک» of an error: common to all, or of the same cause? Define «منظم» against «تصادفی».
- A force or field limit with a distance is read backwards as a safe distance: say what holds for the larger part.
- «در آزمون ما» for a simulation. A simulated result is called «در شبیه‌سازی».
- A caption «همه عددها محاسبه‌اند» over a table that also holds choices and data of a maker.
- "Seen in 45 of 50 patients": say that all 50 had the disease.
- A curve drawn for one material and a caption that names the crossing of another.

## Nicknames for `picture-words.yml`

| Nickname | Term |
|---|---|
| چرخش مشترک؛ خطای مشترک | چرخش منظم مکعب‌ها |
| هزینه (of field) | کاهش میدان |
| دوقطبی … خوب می‌شود | تقریب دوقطبی دقیق می‌شود |
| خمیدگی … صفر | مشتق دوم |
| تراوایی | نفوذپذیری |
| استوانه پر | استوانه با دیواره یکپارچه |
| مکعب تنها؛ آهنربای تنها | منفرد |
| برنامه … را دیده است | هدف بهینه‌سازی … بوده است |
| گرمای نایکنواخت | دمای نایکنواخت |

(«هزینه» and «تراوایی» need a run on the whole book first.)

## Not checked

- Sources and web pages: none opened. Row 21 rests on `outline/facts/physics-clinical.md`, which says that only the abstract was read.
- The physics of the program. I compared printed numbers with its output files and recalculated the crossing temperatures of row 6 only.
- The second sentence of row 16 (metal implants, splinters) is from memory: the expert must confirm it.
- The use of «پسماند» for hysteresis in school books (row 37) is from memory.
- References to other chapters (`?@sec-…`), and the web edition.
