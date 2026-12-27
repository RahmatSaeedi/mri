# Chapter 16, review "language" (Persian editor)

**Counts:** 54 findings: 6 WRONG, 22 MISLEADING, 22 UNCLEAR, 4 WISH. Then glossary, print faults, recurring faults, nicknames.
Files are `chapters/16/_16-X-*.qmd`, written `a:59` = lesson file a, line 59; `main` = `chapters/16-core-sequences-contrast.qmd`.
Print page = printed number. "Calc" = my own short calculation from the numbers printed in the chapter.

## WRONG

**R1** c:17, z:219. Now: «$q=0.95$ یعنی ۹۵ درصد مغناطش وارونه شده است.» Problem: if 95 % is inverted and 5 % is not, the net value is $-0.90$. In @eq-ch16-ir the pulse turns $M_z$ into $-qM_z$ (put $T_I=0$), so $q=0.95$ gives $-0.95$. Corrected:
«$q$ نسبت اندازه مغناطش طولی پس از پالس وارونگی به اندازه آن پیش از پالس است. $q=1$ وارونگی کامل است. با $q=0.95$، مغناطش طولی پس از پالس $-0.95$ برابر مقدار پیش از پالس است.» In z:219: «ضریب وارونگی $q$ | ۰٫۹۵ | فرض».

**R2** d:3. Now: «پالس ۹۰ درجه پس از هر ۱۰ میلی‌ثانیه تقریباً چیزی برای بازگشت باقی نمی‌گذارد.» Problem: the opposite. After a 90° pulse *all* of $M_z$ still has to recover; what is missing is time (calc: $1-e^{-10/840}=1.2$ %). Corrected:
«ولی پالس ۹۰ درجه مغناطش طولی را صفر می‌کند و در ۱۰ میلی‌ثانیه فقط حدود ۱ درصد آن برمی‌گردد.»

**R3** d:42 (key idea). Now: «برای کنتراست $T_1$ زاویه بزرگ‌تری لازم است، چون باید اثر مخالف محتوای آب نیز جبران شود. وقتی $T_1$ دو بافت به هم نزدیک است، هیچ زاویه‌ای آن را جبران نمی‌کند.» Problem: d:32 itself says that with EQUAL water the best angle is 13.7°, still above the Ernst angle of 8.8°. Water moves 13.7 to 16.6; it is not the reason for "larger than Ernst". «آن را» has no clear owner, and "near" is not the condition: the ratio is. Corrected:
«زاویه ارنست سیگنال یک بافت را بیشینه می‌کند، نه اختلاف دو بافت را. بیشترین کنتراست $T_1$ در زاویه‌ای بزرگ‌تر از زاویه ارنست است، و محتوای آب بیشتر ماده خاکستری این زاویه را باز هم بزرگ‌تر می‌کند. اگر نسبت $T_1$ دو بافت کمتر از نسبت محتوای آب آن‌ها باشد، بافت با $T_1$ کوتاه‌تر در هیچ زاویه‌ای روشن‌تر نمی‌شود.»

**R4** m:42. Now: «نوفه با جذر زمان تغییر می‌کند.» Problem: read as "noise grows with the root of time". Also «جذر» is not the book's word. Corrected:
«نسبت کنتراست به نوفه با ریشه دوم زمان خوانش متناسب است.»

**R5** c:47. Now: «FLAIR هر آب آزادی را خاموش می‌کند، نه فقط مایع سالم را.» Problem: contradicts the key idea of the same lesson (a $T_1$ is removed, not a substance) and its own next number (0.11, not 0). A liquid with another $T_1$ stays visible. A reader could take it as a clinical rule. Corrected:
«FLAIR سیگنال هر مایعی را که $T_1$ آن نزدیک $T_1$ مایع مغزی-نخاعی باشد کم می‌کند، حتی اگر آن مایع درون یک ضایعه باشد. برای مثال، سیگنال حفره‌ای با $T_1=4000$ و $T_2=1500$ میلی‌ثانیه فقط ۰٫۱۱ برابر سیگنال ماده سفید است.»

**R6** a:41. Now: «$T_R$ کوتاه‌تر ما را به زیر خط می‌برد و ضایعه تاریک می‌شود». Problem: point «ب» (800, 30) already lies below the line, as @fig-ch16-zero shows (calc: at $T_E=30$ the line is at $T_R\approx874$). Also the guess asks to change ONE time, but the answer changes both (400/15 and 4000/100). Calc from @eq-ch16-se: 400/30 gives 0.92; 800/60 gives 1.11; 800/100 gives 1.31. Corrected:
«پاسخ حدس، $T_E$ طولانی‌تر است. نقطه «ب» کمی زیر خط است. اگر فقط $T_R$ به ۴۰۰ برسد، از خط دورتر می‌شویم و سیگنال ضایعه ۰٫۹۲ برابر ماده سفید می‌شود. اگر فقط $T_E$ به ۶۰ برسد، از خط می‌گذریم و این نسبت ۱٫۱۱ می‌شود.» (Then, if wanted, the two points of the figure.)

## MISLEADING

**M1** c:11, 19–24, 51, 55, 60, 64; h:13, 46; m:24; z:12, 28; glossary STIR. Now: «زمان صفر». Problem: a Persian reader takes it as $t=0$, the moment of the inversion. It stands in a key idea, a table header and the summary. Corrected everywhere: «زمان عبور از صفر» (first use: «زمان عبور از صفر، یعنی فاصله پالس وارونگی تا لحظه‌ای که $M_z$ بافت صفر است»).

**M2** a:55. Now: «این نام‌ها سه چیز را نمی‌گویند:» and then «تصویر با وزن $T_1$ نقشه $T_1$ نیست …». Problem: "the names do not say" + three negative sentences = the reader can conclude that the image IS a map. Corrected: «درباره این نام‌ها سه نکته را به یاد داشته باشید:»

**M3** a:45–53. «وزن» alone, «وزن $T_1$» and «تصویر با وزن $T_1$» are never defined; only «وزن‌دهی کنتراست» is. The reader takes a weight as an amount of $T_1$, and is not told which tissue is bright. Corrected (replace a:45):
«**کنتراست** یعنی اختلاف سیگنال دو بافت. **وزن‌دهی کنتراست** ([contrast weighting]{.ltr}) یعنی انتخاب زمان‌ها به شکلی که بخش بزرگ‌تر این اختلاف نتیجه تفاوت دو بافت در یک ویژگی باشد. اگر آن ویژگی $T_1$ باشد، می‌گوییم «تصویر با وزن $T_1$». در این تصویر، اگر محتوای آب برابر باشد، بافت با $T_1$ کوتاه‌تر روشن‌تر است. در تصویر با وزن $T_2$، بافت با $T_2$ طولانی‌تر روشن‌تر است.»

**M4** a:58–59. Now: «وزن، ویژگی توالی به‌تنهایی نیست.» / «وزن یک ویژگی به‌تنهایی ممکن نیست.» Two near-identical riddles. Corrected: «وزن‌دهی فقط به توالی وابسته نیست، به بافت هم وابسته است.» / «هیچ تصویری فقط به یک ویژگی وابسته نیست.» And a:61 «تنها ویژگی‌ای که می‌توان تقریباً تنها دید» → «فقط محتوای آب را می‌توان تقریباً جدا از دو ویژگی دیگر دید.»

**M5** g:13. Now: «افت $T_2$ … فضای $k$ را وزن می‌دهد». Second meaning of the chapter's main word. Corrected: «چون سیگنال در طول قطار با $T_2$ افت می‌کند، سطرهای مختلف فضای $k$ در ضریب‌های متفاوتی ضرب می‌شوند و تصویر هر نقطه پهن می‌شود.»

**M6** a:65 (key idea). Now: «در بافت آسیب‌دیده این سه ضریب در دو جهت مخالف اثر می‌گذارند. پس زمان‌هایی وجود دارد که …». Problem: said of every damaged tissue; true for a lesion with more water and longer $T_1$ and $T_2$. Read alone it is a medical statement. Corrected: «در ضایعه‌ای که آب بیشتر و $T_1$ و $T_2$ طولانی‌تر دارد، بازگشت طولی کمتر سیگنال را کم می‌کند و دو ضریب دیگر آن را زیاد می‌کنند. پس با بعضی زمان‌ها سیگنال ضایعه و بافت سالم برابر می‌شود.» (Same change in z:3.)

**M7** c:51. Now: «نگه داشتن فاز سیگنال علامت را برمی‌گرداند.» «برگرداندن علامت» = to invert the sign, in a lesson on inversion. Corrected: «اگر فاز سیگنال را نگه داریم، علامت $M_z$ معلوم می‌ماند.»

**M8** c:11 and z:86. Now: «از مقدار کمتری آغاز می‌کند»; «از مقدار منفی کوچک‌تری». A smaller negative number is further from zero; the text means nearer. Corrected: «و پس از وارونگی از مقداری نزدیک‌تر به صفر آغاز می‌کند.» (both places)

**M9** c:11, 21, 55; m:24, z:12 against g:7 and the glossary. «طول قطار اکو» is DEFINED as the number of echoes, but in lesson c, its key idea and example 2 it is a duration ($T_{\text{train}}$). Corrected: «مدت قطار اکو» for $T_{\text{train}}$ in all these places; c:11: «با قطاری از اکوها به مدت $T_{\text{train}}$»; z:12: «مدت قطار ناچیز».

**M10** g:7. Now: «زمان $N_y/16$ برابر $T_R$ می‌شود.» Read: "the time $N_y/16$ becomes equal to $T_R$". Corrected: «با ۱۶ اکو، زمان اندازه‌گیری از $N_y\,T_R$ به $(N_y/16)\,T_R$ می‌رسد.»

**M11** h:21. Now: «زمان دو تصویر در ۳ تسلا ۲٫۳۰ و ۱٫۱۵ میلی‌ثانیه است.» Read as the time needed for an image. Corrected: «در ۳ تسلا زمان اکوی تصویر هم‌فاز ۲٫۳۰ و زمان اکوی تصویر مخالف ۱٫۱۵ میلی‌ثانیه است.» In h:15 «سهم آب $W$ و سهم چربی $F$» → «سیگنال آب $W$ و سیگنال چربی $F$» (a share has no whole here).

**M12** h:40. Now: «میدان مجاز آهنربای رومیزی … ۱۶۰۰ در میلیون یا حدود ۳۴۰۰ هرتز تغییر می‌کند.» "The permitted field" changes? Corrected: «در آهنربای رومیزی، میدان در حجم تصویر می‌تواند تا ۱۶۰۰ در میلیون تغییر کند (@sec-ch20). این تغییر برابر با حدود ۳۴۰۰ هرتز و ۴۷۰ برابر جابه‌جایی شیمیایی چربی است. پس با این آهنربا هیچ پالسی نمی‌تواند چربی را از روی بسامد انتخاب کند.»

**M13** h:46 (and h:9, 27, 40, 42). Now: «جابه‌جایی کوچک یک فایده هم دارد: چربی در تصویر جابه‌جا نمی‌شود.» One word for the frequency shift and for the displacement in the image; the sentence seems to deny itself, and «نمی‌شود» is too strong. Corrected: «جابه‌جایی شیمیایی کوچک یک فایده هم دارد: جابه‌جایی مکانی چربی در تصویر ناچیز است.» For the shift write «جابه‌جایی شیمیایی» (term of @sec-ch11) in the whole lesson.

**M14** h:27, 34 against @fig-ch16-fat. Now: «چربی زیر قله آب». The figure shows the small fat peak BESIDE the water peak (about +75 Hz), and «زیر» reads "below, smaller". Corrected: «حدود ۸٫۶ درصد سیگنال چربی بسامدی نزدیک بسامد آب دارد و پالس اشباع آن را حذف نمی‌کند.» Table: «حدود ۹ درصد سیگنال چربی، با بسامدی نزدیک آب، باقی می‌ماند؛ …».

**M15** h:50 (key idea). Now: «STIR … در هر میدانی کار می‌کند». A promise. The table of the lesson asks for a uniform inversion, and h:36 excludes the use after the agent. Corrected: «STIR چربی را از روی $T_1$ حذف می‌کند و به جابه‌جایی شیمیایی نیاز ندارد. ولی وارونگی باید در همه تصویر یکنواخت باشد، و سیگنال هر بافت دیگری با همان $T_1$ هم حذف می‌شود.»

**M16** i:47 (key idea). Now: «تصویربرداری اکوپلنار کنتراست توالی پیش از خود را نشان می‌دهد.» Read: the contrast of the previous sequence in the examination. Corrected: «کنتراست تصویربرداری اکوپلنار را پالس‌هایی تعیین می‌کنند که پیش از خوانش آمده‌اند.» (i:32 is good as it is.)

**M17** i:9. Now: «پذیرفتاری آن دو در میلیون با بافت فرق دارد». Garden path: «آن دو» = "those two". Corrected: «کره‌ای به شعاع یک میلی‌متر در نظر می‌گیریم که سیگنالی ندارد. اختلاف پذیرفتاری کره و بافت ۲ در میلیون است.» Same in z:221: «اختلاف پذیرفتاری ۲ در میلیون».

**M18** l:28. Now: «این داروها در مغز سالم از رگ خارج نمی‌شوند. روشن شدن یک ناحیه نشان می‌دهد دارو به آنجا رسیده است». Too absolute: some healthy regions (pituitary, choroid plexus) have no such barrier (from memory; the expert should confirm). A reader can conclude "bright = ill". Corrected: «در بیشتر بخش‌های مغز سالم، این داروها از رگ وارد بافت نمی‌شوند. چند ناحیه سالم، مانند غده هیپوفیز، این سد را ندارند. روشن شدن یک ناحیه فقط نشان می‌دهد که دارو در آنجا هست، نه اینکه بیماری وجود دارد یا کدام بیماری است.»

**M19** l:43. Now: «خطر کلیوی به نوع عامل وابسته است. … عامل‌های کم‌خطر گرفته بودند، هیچ موردی دیده نشد؛ حد بالای خطر ۰٫۰۷ درصد بود». Problems: «خطر کلیوی» = danger to the kidney, but fibrosis is meant; «کم‌خطر» is a verdict of safety; an upper limit without its kind (confidence limit). Corrected: «خطر فیبروز سیستمیک نفروژنیک به نوع عامل وابسته است. یک مرور، ۴۹۳۱ بیمار با نارسایی شدید کلیه را بررسی کرد که عامل‌های «گروه دو» گرفته بودند. هیچ موردی از این بیماری دیده نشد. این به معنای خطر صفر نیست: حد بالای بازه اطمینان ۰٫۰۷ درصد بود [@weinreb2021].» (Expert: confirm the group name and the level of the interval in the source.)

**M20** l:36–41. The four bullets are a summary of a label but read as the book's instructions («عملکرد کلیه باید … بررسی شود»). «تزریق در مایع نخاعی … مجاز نیست» also uses another name for the fluid. Corrected: before the list «خلاصه برچسب رسمی … چنین است. این خلاصه جای برچسب کامل و تصمیم پزشک را نمی‌گیرد:»; third bullet «برچسب از پزشک می‌خواهد پیش از تزریق عملکرد کلیه را بررسی کند.»; fourth «دارو نباید به مایع مغزی-نخاعی تزریق شود. این کار می‌تواند کشنده باشد.»

**M21** l:47. Now: «اینکه مقدار کمتر پیامد کمتری دارد یا نه، هنوز اندازه‌گیری نشده است.» "Nobody has measured" without a search. Corrected: «این دو برچسب نشان نمی‌دهند که مقدار کمتر پیامد کمتری دارد.»

**M22** main:25, j:58, j:29, figure ch16-answer. Now: «پنج لوله با زمان‌های واهلش مشابه» = similar to EACH OTHER; and the tubes are then called «سفید، خاکستری …», so the reader sees a white tube (the one named «سفید» is the darkest of its row in both pictures). Corrected: «پنج لوله داریم. زمان‌های واهلش محلول هر لوله نزدیک زمان‌های واهلش یکی از بافت‌ها در ۵۰ میلی‌تسلاست، و هر لوله را به نام همان بافت می‌خوانیم.» Caption: «ردیف بالا از راست: لوله‌های ماده سفید، ماده خاکستری و ضایعه؛ ردیف پایین از راست: لوله‌های مایع مغزی-نخاعی و چربی.» In j:56 «همه بافت‌های دیگر» → «$M_z$ چهار لوله دیگر هنوز منفی است».

## UNCLEAR

**U1** «سفید» and «خاکستری» alone (b:3, b:23, d headings, e:22, f:16, j:16, all figure labels). In a chapter on bright and dark they read as colours: «آنجا خاکستری در هر زاویه روشن‌تر می‌ماند» (d:34), «سفید … تاریک». Add to main:15: «در این فصل «سفید» و «خاکستری» کوتاه‌شده ماده سفید و ماده خاکستری‌اند، نام دو بافت‌اند و رنگ آن‌ها در تصویر نیستند.» Write the full name in captions, key ideas, questions and the summary (b:23, c:67, d:7, e:37, j:69 table, z:32, z:57).

**U2** «مایع» for cerebrospinal fluid and for any liquid (c:3, 11, 47; j:20, 27, 45; z:45). Add at first use in lesson c: «در این فصل «مایع» به‌تنهایی یعنی مایع مغزی-نخاعی.» Then every other liquid gets its own name: c:47 «حفره‌ای پر از مایعی دیگر», «برعکس، مایع مغزی-نخاعی‌ای که …»; j:27 «مایع درون یک حفره» stays with its complement.

**U3** «تفاوت» (34 times) and «اختلاف» (21) for the same quantity. Contrast is defined as «اختلاف»; lessons d, e, f, j and the answers use «تفاوت». House rule: a difference of values is «اختلاف». Write «اختلاف سیگنال», «اختلاف نسبی», «زاویه اختلاف صفر»; keep «تفاوت» only for properties (h:7).

**U4** «اختلاف/تفاوت نسبی» is never defined (e:22, j:23). Put it into main:21: «اختلاف نسبی یعنی اختلاف دو سیگنال تقسیم بر سیگنال بزرگ‌تر.» Without it «۲۸ درصد» has no whole.

**U5** Three meanings of «آماده‌سازی»: dummy pulses «پالس‌های آماده‌ساز» (d:38), preparation of the magnetization (e, title and map), setting up the patient (j:14 «بدون آماده‌سازی و جابه‌جایی»). The first two stand one page apart. Dummy pulses → «پالس‌های بدون ثبت داده»; j:14 → «بدون زمان جای‌دهی بیمار و تنظیم دستگاه».

**U6** Turbo spin echo has four names: «اکوی اسپینی توربو» (g), «قطار اکو، وزن $T_2$» (j:11), «اکوهای پیاپی» (figures map and answer), «قطار سریع» (g:49). Use the taught term in the table and in both figures: «اکوی اسپینی توربو، با وزن $T_2$». «قطار» is used in b:41 and c:32 before it is explained in g: add in b «(قطار اکو: چند اکوی پیاپی پس از یک برانگیزش)».

**U7** «تصویر وزن $T_2$» beside «تصویر با وزن $T_2$» (j:16, 31; z:5, 165; j:52 «زمان‌های وزن $T_2$»). One form: «با وزن $T_2$».

**U8** c:32. Now: «$T_E=100$ هم وزن $T_2$ را اضافه می‌کند.» Read «هم‌وزن $T_2$» (as heavy as $T_2$). → «زمان اکوی ۱۰۰ میلی‌ثانیه نیز به تصویر وزن $T_2$ می‌دهد.»

**U9** c:45. Now: «هزینه آن هم روشن است.» «روشن» is the word for bright on this page. → «این کار بهایی دارد: سیگنال سفید و خاکستری تقریباً برابر شده است.»

**U10** c:1, c:30, c:3, h:1, map; z:83. «صفر کردن یک بافت», «خاموش کردن مایع», «سرکوب», «حذف»: four words for one act, and a tissue is not set to zero. Heading c:1 → «وارونگی و حذف سیگنال یک بافت»; c:30 → «حذف سیگنال مایع مغزی-نخاعی»; j:56 «چربی صفر است» → «مغناطش طولی چربی صفر است»; c:55 «وارونگی یک $T_1$ را حذف می‌کند» → «وارونگی سیگنال هر بافتی را حذف می‌کند که $T_1$ معینی دارد، از هر نوع که باشد.»

**U11** c:64. Now: «در FLAIR لبه تاریک بطن در یک برش روشن است.» Dark and bright at once. → «در FLAIR باید لبه بطن تاریک باشد، ولی در یک برش روشن است. دو علت فیزیکی نام ببرید که نشانه بیماری نیستند.»

**U12** c:28. Now: «حدود ۱۲ درصد سیگنال مایع را باقی می‌گذارد.» Per cent of what, and for which case? Calc: 12 % holds for $q=1$ without the train; with the conditions of the last row ($q=0.95$, 170 ms), which the text then chooses, it is 15 %. → «اگر در این شرایط $T_I=2981$ را به کار ببریم، $M_z$ مایع هنگام برانگیزش ۱۵ درصد مقدار تعادل است، نه صفر.»

**U13** b:13. Now: «$\kappa$ نسبت سیگنال به نوفه آب خالص در وکسل …». Reads "noise of pure water". → «$\kappa$ نسبت سیگنال آب خالص به نوفه است، برای وکسل یک میلی‌متر مکعبی و یک ثانیه خوانش.» b:17: «سیگنال ۱ نسبت ۳۰۸ می‌دهد» → «برای بافتی با $S=1$ نسبت سیگنال به نوفه ۳۰۸ است»; «فقط یک انحراف معیار است» → «فقط برابر یک انحراف معیار نوفه است».

**U14** b:25. Now: «ماده خاکستری آب بیشتری دارد و همین اختلاف $T_1$ را پس می‌زند.» «همین اختلاف» is read together. → «آب بیشتر ماده خاکستری سیگنال آن را زیاد می‌کند و بخشی از اثر $T_1$ را از بین می‌برد.»

**U15** d:18. Now: «مغناطش طولی به سرعت بازگشت وابسته می‌شود». «به سرعت» = quickly. → «مقدار مغناطش طولی به آهنگ بازگشت آن وابسته است». Also l:5, 7, 24, 32, 52; z:139–140: a rate $1/T_1$ is «آهنگ واهلش», not «سرعت».

**U16** d:34. Now: «اگر نسبت $T_1$ها کمتر از نسبت آب‌ها باشد». Which over which? → «اگر $T_{1G}/T_{1W}$ کمتر از $\rho_G/\rho_W$ باشد، مخرج منفی است و ماده سفید در هیچ زاویه‌ای روشن‌تر نمی‌شود.» Then «این دو نسبت در ۳ تسلا …».

**U17** e:31, e:33. «حتی بهترین زاویه بدون وارونگی، یعنی ۱۴ درجه» reads "without inversion, that is 14 degrees", and lesson d gave 16.6 (there $T_R=10$). → «بدون وارونگی، حتی اگر با همین $T_R=7$ میلی‌ثانیه بهترین زاویه، ۱۴ درجه، را انتخاب کنیم، اختلاف فقط ۰٫۰۰۷۳ است.» e:33 «ترتیب سطرها میان کنتراست و شکل لبه انتخاب می‌کند» → «با ترتیب سطرها انتخاب می‌کنیم که کنتراست بیشتر مهم است یا شکل درست لبه‌ها»; «سطرهای بیرونی، بزرگی دیگری پیدا می‌کنند» → «سطرهای بیرونی در ضریب دیگری ضرب می‌شوند».

**U18** f:50 (key idea). «گرادیان ثابت» reads "steady gradient" or "gradient constant in time". → «گرادیانی که سطح آن در همه دوره‌ها یکسان است، …». f:24 «با گرادیان تنها» → «فقط با گرادیان».

**U19** g:29. «نخستین اکو در این حالت ۰٫۷۵ و دومین اکو ۰٫۹۴ می‌شود» has no base, and in the next figure the same echoes are 0.66 and 0.77. → «بدون واهلش، نخستین اکو در این حالت ۰٫۷۵ و دومین اکو ۰٫۹۴ برابر اکوی پالس‌های ۱۸۰ درجه است.» g:49 «در یک اکوی اسپینی تنها» ("only in") → «در توالی با یک اکو در هر برانگیزش».

**U20** g:53 (key idea), e title and key idea. «پالس کوچک‌تر از ۱۸۰ درجه», «پالس‌های کوچک»: small in amplitude, duration or angle? → «پالسی با زاویه کمتر از ۱۸۰ درجه»; «پالس‌های با زاویه کوچک»; title e «آماده‌سازی مغناطش پیش از پالس‌های با زاویه کوچک». First sentence of g:53 → «با قطار اکو، تعداد برانگیزش‌ها و زمان اندازه‌گیری بر تعداد اکوها تقسیم می‌شود.»

**U21** j:3, j:25, j:37, j:52, j:66. (a) «هر چهار شرط آغاز فصل»: there are four PAIRS. → «هیچ تصویری به‌تنهایی هر چهار جفت را با معیارهای آغاز فصل جدا نمی‌کند.» (b) «اگر بیمار حرکت کند … پاسخ اصلی به دست آمده است» promises too much → «اگر آزمایش پس از دو توالی نخست قطع شود، هر چهار جفت ثبت شده‌اند.» (c) «میانگین‌های ۱۰۶۶ و ۱۵۷۸» → «برای $T_1$ بافت اطراف دو نوع تومور …» (expert: name the two groups); «میان این دو، تفاوت صفر می‌شود» → «پس برای ضایعه‌ای با زمان‌هایی میان این مقدارها اختلاف صفر است». (d) «$T_2^{*}$ چند میلی‌ثانیه‌ای میدان ناهمگن، تصویر … را از بین می‌برد» → «چون میدان ناهمگن است، $T_2^{*}$ فقط چند میلی‌ثانیه است و با $T_E=20$ سیگنالی برای اکوی گرادیانی باقی نمی‌ماند.» (e) «همان گروه» (also h:44 «گروهی») → «همان پژوهشگران»: «گروه» is the team of the book.

**U22** m:34. The question asks for grey matter AND the lesion; the answer gives only grey. Calc: lesion 0.59 (before 0.70). → «با $T_1=1300$، مغناطش ضایعه ۰٫۵۹ و با $T_1=1330$، مغناطش ماده خاکستری ۰٫۵۸ برابر مقدار تعادل است. در $T_I=2481$ و $T_R=9000$ این دو ۰٫۷۰ و ۰٫۶۹ بودند.» And the title m:22 «FLAIR کوتاه‌تر» → «FLAIR با $T_R$ کوتاه‌تر».

## WISH

**S1** i:3, i:54: «نقطه کم‌رنگ», «کم‌رنگ‌تر می‌کند» in a grey image → «نقطه‌ای کمی تاریک‌تر از اطراف»; «چرا در وکسل کوچک‌تر، لکه کمتر تاریک است؟». i:7: «این پخش‌شدگی را برمی‌گرداند. اکوی گرادیانی برنمی‌گرداند» → «پالس ۱۸۰ درجه این اختلاف فاز را در لحظه اکو صفر می‌کند. در اکوی گرادیانی چنین پالسی نیست و اختلاف فاز باقی می‌ماند.»
**S2** i:42: «خون را از کلسیم تشخیص داد» («تشخیص» = diagnosis) → «ماده پارامغناطیسی، مانند خون مانده در بافت، را از کلسیم دیامغناطیسی جدا کرد».
**S3** l:61: «ضایعه‌ای … روشن نشده است. آیا می‌توان گفت سالم است؟» A lesion was defined as damaged tissue. → «ناحیه‌ای پس از تزریق روشن نشده است. آیا می‌توان گفت بافت آن سالم است؟»
**S4** main:3: «سر عددی روی میز» is odd, and «روی میز» is this book's bench. → «سه تصویر آزمایشی از یک فانتوم عددی سر دارد؛ یعنی مدلی از سر که برنامه رایانه‌ای تصویر آن را حساب کرده است.» The abbreviations SE, GRE, IR of the chapter title are never explained in the text: one sentence in the map.

## Glossary changes

- **inversion null**: new row «زمان عبور از صفر»; correct the STIR row, which says «زمان صفر چربی».
- **dummy pulses**: «پالس‌های بدون ثبت داده» (U5). I found no other chapter that uses the present term.
- **lesion**: no row, though «ضایعه» is bold in main:3 (without its English name). «ضایعه | بخشی از بافت که با بافت سالم اطراف فرق دارد و ممکن است آسیب دیده باشد».
- **contrast weighting**: «سوگیری» reads "bias"; [PD] is not explained → «انتخاب زمان‌های توالی به شکلی که بخش بزرگ‌تر اختلاف سیگنال نتیجه تفاوت بافت‌ها در یک ویژگی باشد: $T_1$، $T_2$، $T_2^{*}$ یا چگالی پروتون.»
- **MPRAGE**: «$T_1$-وزنی آماده‌سازی‌شده» is not Persian → «توالی سه‌بعدی با وزن $T_1$: وارونگی، قطاری از پالس‌های با زاویه کوچک و زمان بازگشت.»
- **FLAIR**: the definition has no $T_E$ and names no time → «وارونگی با زمان عبور از صفر مایع مغزی-نخاعی، همراه با زمان اکوی طولانی.»
- **gadolinium contrast**: «ماده حاجب» is a second name, and $T_2$ is missing → «دارویی با یون گادولینیوم که $T_1$ و $T_2$ آب نزدیک خود را کوتاه می‌کند.»
- **relaxivity**: «سرعت واهلش» → «آهنگ واهلش». The row SBM says «واهلش‌زایی عوامل حاجب»: use «واهلش‌افزایی عامل‌های کنتراست».
- **echo train length**: correct (a number); the chapter must follow it (M9).

## Print faults

1. **Percent signs.** In every table cell with a Latin number the sign prints on the LEFT: «% 31» (table 16.5), «(% 28) 7.2» (table 16.11), «% 9» (16.8), «% 80» (16.9 header). Put the unit into the header («اختلاف نسبی (درصد)») and only the number into the cell; in 16.11 say it in the caption: «عدد داخل پرانتز، اختلاف نسبی به درصد است»; in 16.8 and 16.9 write «۹ درصد» and «۸۰ درصد».
2. p. 42, answer 16.8: «**تمرین 16.8.** ۴۰ میلی‌ثانیه» prints as «۴۰ .16.8». Begin the answer with a word: «در ۱٫۵ تسلا ۴۰ و در ۷ تسلا …».
3. Fig 16.7: the caption says pulse 113, line and tick stand at 112. «خاکستری» lies just above the green curve of the fluid, «سفید» between the curves of fat and white matter. Move both labels.
4. Fig 16.5 and its caption say 2461, table 16.3 says 2462 for the same case (calc: 2461.5). The caption does not say that the 170 ms train is included; with $T_R=9000$ alone the table gives 2481. Add «و قطار ۱۷۰ میلی‌ثانیه‌ای».
5. Fig 16.9: the dashed line (part that goes on without change) is not explained in the caption. Fig 16.14: the solid curve has no «خط پر:» although the other label begins with «خط‌چین:».
6. Fig 16.3: «400/15» has no meaning in the picture → «$T_R=400$، $T_E=15$».
7. Fig 16.8: «$117^\circ$» floats below the curves without a line to its point; the caption does not give the conclusion: add «گام‌های برابر با کسرهای ساده ۳۶۰ درجه قله دارند».
8. z:40 (exercise 5): «فاز نه پالس نخست را … بنویسید» reads "not" → «فاز ۹ پالس نخست را». «جذر» at b:21, m:42, z:227 → «ریشه دوم». «تخمین» at h:30, j:66, z:217 → «برآورد». k:26 «شیم بهتر» → «شیم‌بندی بهتر».
9. The answers are numbered with Latin «1. 2. 3.», the questions with Persian «۱. ۲. ۳.».

The mixed names MPRAGE, FLAIR, STIR and TSE print in the right order everywhere, also at the start of a line.

## New recurring faults for all writers

- «زمان صفر» is $t=0$; the null of a tissue is «زمان عبور از صفر».
- «این نام‌ها … را نمی‌گویند:» before a list of negative sentences turns their meaning round. Introduce warnings with «به یاد داشته باشید».
- In a chapter about images, «روشن» and «سفید» are not free: no «روشن است» for "is clear".
- «هم» directly before a noun joins it («هم وزن», «هم فاز»). «به سرعت …» reads "quickly".
- «آن دو» before a unit reads "those two": write the digit.
- A tissue is not zero, a sequence does not know, a pulse does not save: name the signal or the magnetization.
- The «چون» of a key idea is tested against the lesson's own special case (R3).
- «کم‌خطر», «در هر میدانی کار می‌کند», «پاسخ به دست آمده است»: a verdict or a promise; write the measured fact and its condition.
- Percent signs never stand in a table cell with Latin digits.
- A length of a train is a number OR a duration: two terms.

## Nicknames for `picture-words.yml`

| word | term |
|---|---|
| زمان صفر | زمان عبور از صفر |
| خاموش کردن مایع؛ مایع را خاموش | حذف سیگنال مایع مغزی-نخاعی |
| پالس‌های کوچک؛ پالس کوچک | پالس با زاویه کوچک |
| مغناطش را مصرف (e:33) | کاهش مغناطش طولی بر اثر پالس |
| مسیرهای پنهان (g:27) | مسیرهای اکوی برانگیخته |
| گرادیان فراموش نمی‌کند (f:10) | اثر گرادیان واهم‌فازساز بر مغناطش باقی‌مانده |
| سیگنال قدیمی؛ مغناطش قدیمی | مغناطش عرضی باقی‌مانده از دوره‌های پیش |
| سیگنال یک لحظه را نجات | اختلاف فاز را فقط در لحظه اکو صفر می‌کند |
| میز کار (as a name of the machine) | دستگاه رومیزی ۵۰ میلی‌تسلا |
| نام ماده را نمی‌داند (h:36) | فقط به $T_1$ وابسته است |

## Not checked

- No source was opened (role without web). M18, M19 and U21c need the expert's look at the source or at the anatomy.
- Numbers: only those marked "calc" were recalculated.
- The print of lesson k is older than the file: line k:7 (the English name of balanced SSFP) was changed after the rendering; I read the file, not its print.
- The web edition was not seen.
