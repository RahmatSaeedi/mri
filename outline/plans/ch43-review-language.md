# Chapter 43, language review

Counts: WRONG 9, MISLEADING 24, UNCLEAR 16, WISH 3 (52 rows). Read: every sentence of the main file and the 15 lesson files, the 12 `.tex` files, print p08 to p45, the glossary rows, the task file and checker of the studio.
Place = letter of the file in `chapters/43/` and line (`i:3` = `_43-i-side.qmd`, line 3; `m0` = main file; `m` = storage lesson). Where a word is replaced everywhere, the table under the row gives all places or the row says "everywhere".

**Title.** Now «اکتساب داده، شبکه، DICOM و ذخیره‌سازی»: a list of four nouns, the English title translated. The network is a supplementary lesson, "acquisition" is chapters 36 and 38, and the real subject (labels, place of a pixel) is missing. Proposed, for `outline/chapters.yml` and the heading of `m0`: **«مسیر داده: از خوانش تا پرونده [DICOM]{.ltr} و بایگانی»** (manner of 36, 38, 44). Second choice: «برچسب‌های داده: از خوانش تا جای پیکسل در بدن».

## WRONG

**W1** g:13, figure `axes`. Now: «راست: برش عرضی … چپ: همان محورها از پهلوی چپ بیمار.» Problem: the two pictures are named the wrong way round. In print (p21) and in the `.tex` the SIDE view stands on the right of the page (`shift={(86mm,0)}`) and the axial slice on the left. This is the figure that defines left and right for the chapter. Corrected caption (names, not sides): «دستگاه مختصات بیمار در دو نما. **برش عرضی، از سوی پا:** رادیولوژیست آن را چنین می‌بیند و چپ بیمار در سمت راست تصویر است. **نما از پهلوی چپ بیمار:** سر در بالا و پشت بیمار در سمت راست تصویر است.» Also: $+y$ is green in one view and blue, the colour of $+x$, in the other; give each axis one colour (`ch43-axes.tex`, second scope: `draw=c1` → `draw=c3`).

**W2** g:3. Now: «پیکسل روشن در ستون ۴۷ و سطر ۲۶ است.» Problem: in the image that Niloofar sees the pixel is in column **17**; the same lesson says so («در تصویر داستان، سطر همان ۲۶ است ولی ستون ۱۷»). 47 is the value from the drawing. Corrected: «پیکسل روشن در ستون ۱۷ و سطر ۲۶ است. این کجای جسم است؟»

**W3** «راستا» for the two unit vectors: heading of h, h:12, key idea of h, table of errors in i, s:41, marking table, z. Problem: settled rule: «راستا» is a line, «جهت» has a sense. A line cannot be reversed, and the whole lesson is about reversal («وارونه بودن یک پیکان»). Corrected: heading «جهت تصویر در بدن»؛ «برچسب **جهت تصویر** ([image orientation]{.ltr}) همین شش عدد است: اول $\mathbf u$، سپس $\mathbf v$»؛ «جهت سطر و جهت ستون جابه‌جا نوشته شده‌اند»؛ s:task 5 «جهت سطر، جهت ستون»؛ key idea of g «… در **جهت** سطر … در **جهت** ستون»؛ d table «مرکز برش و سه جهت». «در راستای خوانش» and «هم‌راستا با $x$» may stay.

**W4** s:38, s:76, marking table. Now: «سطح» = strength of the gradient in mT/m, «مساحت» = area. Problem: exactly the reverse of the book: since chapter 15 «سطح» IS the area of a gradient pulse (`writer-brief.md`: «سطح», never «مساحت»). A reader of chapter 15 calculates another quantity. Corrected: task 2 «**اندازه گرادیان‌ها.** اندازه گرادیان بازفازساز برش و گرادیان پیش‌فاز خوانش را، بر حسب میلی‌تسلا بر متر، چنان بیابید که …»؛ answer «**۲. اندازه گرادیان‌ها.** سطح هر گرادیان میانی، با بالاروی و پایین‌روی ۲۰۰ میکروثانیه‌ای، برابر است با اندازه آن ضرب در $1700-700=1000$ میکروثانیه.»؛ «اندازه لازم $9.39\times610/1000$ …»؛ marking table «اندازه سه گرادیان، با در نظر گرفتن بالاروی و پایین‌روی». Glossary: «گرادیان پیش‌فاز», not «پیش‌فازساز» (3 times); figure `studio` «کدگذاری فاز» → «کدگذاری فازی».

**W5** i:47, heading and step 1 of derivation 3 in z, n:54. Now: «چرخش بدن همیشه **دو** علامت را عوض می‌کند.» Problem: false as said. A small rotation changes no sign and mixes the axes; lying on the side exchanges $x$ and $y$ (the scope says so); and the converse is suggested although the table above shows a two-sign row that is no rotation of the body (Fourier sign). Corrected: «میان این چهار حالت، هر تغییر وضعیت نیم دور چرخش است و درست **دو** علامت را عوض می‌کند. اگر فقط یک علامت عوض شده باشد، علت آن وضعیت بیمار نیست … . عکس این قاعده درست نیست: دو علامت عوض‌شده علت دیگری هم می‌تواند داشته باشد، مانند ردیف تبدیل فوریه.» Heading in z: «چرا هر تغییر میان چهار حالت دو علامت را عوض می‌کند».

**W6** Key idea of e. Now: «شناسه‌های یکتا هر تصویر را به سری، مطالعه و **بیمار** خود وصل می‌کنند.» Problem: the lesson itself gives unique identifiers for study, series and image only; the patient is known by name and number (figure `tree`). Corrected: «شناسه‌های یکتا هر تصویر را به سری و مطالعه خود وصل می‌کنند؛ بیمار با نام و شماره‌اش مشخص می‌شود، که یکتا بودن آن در جهان تضمین نشده است.»

**W7** e:34. Now: «خواننده‌ای که معنی نشانی را نداند، با طول آن از رویش می‌پرد … به همین دلیل پرونده‌های بیست سال پیش هنوز باز می‌شوند.» Problem: (a) «خواننده» is a person; (b) the consequence is turned round: skipping unknown elements lets OLD programs read NEW files; (c) «طول آن» is the length of the value, not of the address. Corrected: «برنامه‌ای که نشانی یک عنصر را نمی‌شناسد، طول مقدار را می‌خواند، از روی آن می‌گذرد و به عنصر بعد می‌رسد. به همین دلیل برنامه‌ای قدیمی می‌تواند پرونده‌ای را بخواند که عنصرهای تازه دارد.»

**W8** Table e:27, z:88. Now: «بایت کوچک در آغاز». Problem: in the printed bytes 28 00 the "small byte", 00, stands at the END; the reader learns the reverse. Corrected: «بایت کم‌ارزش در آغاز» (both places). And nowhere is it said that the pairs are hexadecimal, so $\mathtt{40\ 00}=64$ and self-test 2 cannot be solved. Add before the display: «هر جفت رقم یک بایت است که در مبنای ۱۶ نوشته شده؛ پس $\mathtt{40}$ یعنی $4\times16=64$.»

**W9** m0:5. Now: «متخصص تصویربرداری». Problem: `story.md` and chapters 13, 27, 38: «کارشناس تصویربرداری». «متخصص» is read as the radiologist, who appears separately in g. Corrected: «نیلوفر، کارشناس تصویربرداری، …».

## MISLEADING

### Whose left, which end

**M1** Owner missing. Rule for the chapter, to stand in m0 after the first paragraph: «در این فصل «چپ» و «راست» همیشه چپ و راست **بیمار** یا جسم است. جای چیزی در تصویر را با «سمت راست تصویر» و «سمت چپ تصویر» می‌گوییم.» Then these places still need a change:

| Place | Now | Whose? | Write |
|---|---|---|---|
| m0:3 | «۳۰ میلی‌متر به سوی چپ» | object, not said | «به سوی چپ **جسم**» |
| m0:7 | «راست: … چپ: …» = page, over labels «راست / چپ» = object | two owners in one figure | «نقشه زهره و پرونده بازشده. حرف‌های زیر هر دو، چپ و راست **جسم** را نشان می‌دهند. در نقشه کپسول در چپ جسم است و در پرونده در راست آن.» |
| m0:9 | «به سوی **راست**» | viewer's text, object meant | «به سوی **راست جسم**» |
| m0:11 | «چپ در تصویر همان چپ جسم» | the left side of the image is NOT the left of the object | «آنچه پرونده چپ می‌نامد، همان چپ جسم است» (also in the summary) |
| a:12 | «راستای چپ و راست» | | «راستای چپ–راست جسم» |
| a:14, figure `lost` | «راست / وسط / چپ» | page | names under the pictures: «شماره‌های درست: … شمارش وارونه: … شماره‌های گم‌شده: …» |
| g:15 | «به سوی چپ» | | «به سوی چپ جسم» |
| g:26 | «بالا و چپ تصویر» | image, clear | keep; it is the model |
| g:46 | «از پشت مرکز به جلوی آن» | centre of what? | M7 |
| h:3 | «سمت چپ صفحه» | page or screen | «سمت چپ تصویر» (also h, self-test 1) |
| h:59 | «چپ» and «راست» beside the image | clear | keep |
| i:11 | «چپ جای راست را» | | «سمت چپ شما به جایی می‌رود که سمت راستتان بود» |
| i:25 | bare | | «راست جسم، جلوی جسم، سوی پا» |
| n:44 | «۱۲ میلی‌متر پایین‌تر» | down in the image, in the room, or to the feet? | «۱۲ میلی‌متر نزدیک‌تر به پا» |
| z:41 | «ستون‌ها به سوی چپ بیمار زیاد می‌شوند» | | «شماره ستون به سوی چپ بیمار زیاد می‌شود» |

In this chapter the house rule "a caption with two pictures begins with «راست:»" should be suspended: it uses the very words that the chapter defines.

**M2** «سر» = head and = end: i:3 («روی یک **سر** آن نوشته است «پا»»؛ «این **سر** آن اول وارد می‌شود»), «از سر دیگر» (a twice, i, figure `numbers`), «پشت سر هم», «سر وقت». Problem: "on one head of it is written «foot»": the sentence on which the answer depends reads as "this head enters first". Corrected i:3: «روی یک **انتهای** آن نوشته است «پا». او می‌پرسد: «نگه‌دارنده فقط از یک طرف در آهنربا جا می‌شود و همین انتها، یعنی انتهای «پا»، اول وارد می‌شود. در برگه اسکن چه نوشته‌اید؟»» «شمارش از سر دیگر» → «شمارش وارونه»؛ «خوانش‌ها وارونه شماره خورده‌اند»؛ «پشت سر هم» → «پیاپی»؛ «سر وقت‌اند» → «به‌موقع‌اند».

**M3** Head first, feet first: three wordings («سر جلو», «با سر وارد شده», «اول وارد می‌شود»; «پا جلو», «با پا وارد شده», «ورود با پا»). «سر جلو» can also be read "head bent forward", and «جلو» means "front of the body" in g. One wording each: label **«ورود با سر»** / **«ورود با پا»**, verb «با سر / با پا وارد شده است». Codes: «`HFS` یعنی ورود با سر، رو به بالا؛ `FFS` یعنی ورود با پا، رو به بالا». Change m0 none, i, n, s, z, figure `lying`. «رو به بالا» / «رو به پایین»: say once «صورت رو به بالا»؛ then short.

**M4** «روبه‌رو» for the front of the body (m0:3, g, i, z, figure `axes`). Problem: «۱۲ میلی‌متر به سوی روبه‌رو» reads "toward the opposite side"; the word is also the name of the coronal slice, and g uses «جلو» for the same direction. Corrected: direction **«جلوی بدن»** (free after M3), opposite «پشت بدن»؛ «روبه‌رو» only in «برش روبه‌رو». Slices with the English name once in h: «**برش پهلو** ([sagittal]{.ltr})»، «**برش روبه‌رو** ([coronal]{.ltr})»، in g «**برش عرضی** ([axial]{.ltr})». One name: «برشی از پهلو» → «برش پهلو».

**M5** i:7. Now: «$Z$ از دهانه به درون آهنربا می‌رود». Problem: the bore has two openings; and everywhere else in the book $z$ is the direction of $B_0$, while in the bench magnet $B_0$ lies ACROSS the bore (`story.md`). Corrected: «$Z$ از دهانه‌ای که تخت وارد آن می‌شود، در طول تونل به درون آهنربا می‌رود و $Y$ به سوی زمین. در دستگاه رومیزی $B_0$ عمود بر تونل است؛ پس $Z$ در این فصل محور تونل است، نه جهت $B_0$.»

**M6** i:63, table of the summary, exercise 8. Now: «سه فاصله برابر نباشند»؛ «سه فاصله نابرابر». Problem: $(20,20,30)$ satisfies "the three are not equal", and exercise 8 calls it unsuitable. «از هر سه محور فاصله» is also the distance from an axis, not a coordinate. Corrected: «هیچ‌یک از سه مختصه نشانه صفر نباشد و اندازه هیچ دو مختصه‌ای یکسان نباشد.» Summary: «نشانه‌ای که اندازه سه مختصه آن دوبه‌دو متفاوت است».

**M7** g:46: see M1. Corrected: «پیکسل ۹ میلی‌متر به سوی چپ بیمار جابه‌جا شد و $y$ آن از ۵ به $-1$ رسید: از پشت صفحه $y=0$ به جلوی آن.»

### Promise and permission

**M8** Key idea of i and z:7. Now: «نشانه‌ای با جای معلوم …، و نگاه به وضعیت واقعی پیش از اسکن، آن را **آشکار می‌کنند**»؛ «**اطمینان** از بیرون محاسبه می‌آید». Problem: a promise. A marker in a phantom scan says nothing about the sheet of the next patient (the lesson's own point 5), and a person who looks can be wrong. Corrected key idea: «… هیچ محاسبه‌ای که فقط همین داده‌ها را دارد، خطای آن را پیدا نمی‌کند. نشانه‌ای با جای معلوم فقط خطای **همان اسکنی** را نشان می‌دهد که در آن بوده است. پیش از هر اسکن دیگر، وضعیت واقعی باید دیده و با برگه مقایسه شود؛ این کار خطر را کم می‌کند، ولی آن را صفر نمی‌کند.» Summary: «**آزمون باید از بیرون محاسبه بیاید:** …».

**M9** k:36 (key idea). Now: «رونوشت دستگاه را پس از پذیرش نگهداری پاک کنید.» Problem: an instruction to delete images of patients. Corrected: «تا پیش از پذیرش نگه‌داری، رونوشت دستگاه را **نباید** پاک کرد. زمان پاک کردن پس از آن را قاعده بیمارستان تعیین می‌کند.» Same in the lesson: «می‌تواند … پاک کند» → «فقط پس از آن اجازه پاک کردن رونوشت خود را، طبق قاعده بیمارستان، دارد».

**M10** l:5, column «کار لازم», caption and key idea. Problem: a closed list of five with "the required work" reads as a complete recipe; the reservation of the standard comes later and belongs to the standard. Corrected: «دست‌کم این پنج جا را باید وارسی کرد؛ فهرست کامل نیست:»؛ column «کاری که دست‌کم لازم است»؛ key idea, add: «انجام هر پنج کار هم ناشناس بودن را تضمین نمی‌کند.» l:21: «این درس مجوز انتشار نیست. داده بیمار، حتی پس از هویت‌زدایی، **نباید** بدون اجازه کمیته اخلاق و رعایت قانون محل منتشر شود.»

**M11** m:16. Now: «پس تصویر **برای همیشه** ارزان است … انتخاب ما: همه تصویرها». Problem: reads as permission to keep patient images for ever; two sentences later the law decides. Corrected: «پس نگه‌داری تصویرها ارزان است، ولی نگه‌داری داده خام تصمیم می‌خواهد. مدت نگه‌داری هر دو، و اینکه اصلاً مجاز است یا نه، تابع قانون محل است. در این مثال فرضی: همه تصویرها؛ …».

**M12** a:16. Now: «این خطا خطرناک نیست، چون همه آن را می‌بینند.» Problem: a verdict on safety. Corrected: «این خطا پنهان نمی‌ماند: هر بیننده‌ای می‌فهمد که تصویر خراب است.»

**M13** f:33. Now: «اگر نبود، نگویید مقدار یک است؛ بگویید معلوم نیست.» Problem: «مقدار» in this lesson is $v$; meant is the slope, one line earlier «مقدار» is the slope too. Corrected: «بعضی **ضریب** را در عنصر خصوصی می‌گذارند. اگر ضریب در پرونده نبود، آن را یک فرض نکنید؛ بنویسید «ضریب مقیاس معلوم نیست».»

**M14** m0:15 (warning box). «هیچ برنامه این فصل را» can be read "none, this chapter's program". Corrected: «هیچ‌یک از برنامه‌های این فصل را نباید به دستگاه یا شبکه بیمارستان وصل کرد و نباید با آن‌ها تصویر کسی را ساخت یا تغییر داد.» Heading that names the danger: «این برنامه‌ها برای تصویر بیمار نیستند».

### One word, two meanings

**M15** «نشانه» (37 times): the capsule in the phantom AND a flag in the data («نشانه اعتبار», «نشانه «خوانش نوفه»», «**نشانه بگذارید**»). In z: «آزمون نشانه همه را رد کرد». Rule: bare «نشانه» only for the physical marker, defined in i: «**نشانه** ([marker]{.ltr}): جسم کوچکی که جای آن از پیش اندازه‌گیری و نوشته شده است». The flag always with its noun, as chapter 38: «نشانه اعتبار». c:27 → «**نامعتبر ثبت کنید.** خوانش گم‌شده با شماره خود و نشانه اعتبار «نامعتبر» ثبت می‌شود.»

**M16** «برچسب» / «نشانی» / tag. «برچسب» is used consistently for metadata; no sticker occurs. But the DICOM tag is called «نشانی» without its English name, and the map figure says «**سه نشانی** در پرونده» where g says «سه برچسب». A reader who knows "tag = برچسب" is lost. Corrected in e: «هر عنصر یک **نشانی** ([tag]{.ltr}) دارد: شماره گروه و شماره عنصر. در نوشته‌های دیگر گاهی خود [tag]{.ltr} را «برچسب» ترجمه می‌کنند؛ در این کتاب «برچسب» معنی داده را می‌گوید و «نشانی» جای آن در فهرست را.» Map: «سه برچسب در پرونده».

**M17** «کار» as the name of a label (figure `row`, its caption, key idea of d, answer to exercise 7) beside «کار» = task (table k, «کار لازم», «کار درست», «فهرست کار»). «هر خوانش شماره، زمان، **کار** و اعتبار خود را» is a riddle when read alone. → **«نوع خوانش»** («جسم» or «نوفه»). Caption: «برچسب «نوع» می‌گوید خوانش به کدام گام بازسازی می‌رود.» In the figure, column «نوع», cells «جسم» and «نوفه» (now «خوانش / نوفه», though both are readouts).

**M18** «نسخه» = version (d:39, m:16) and = copy («سه نسخه», «نسخه پشتیبان»); beside it «رونوشت», «ویرایش», «نسل», «انتشار». Rule: version **«ویرایش»** (as already «ویرایش [2026e]»), copy **«رونوشت»**, «نسخه» only in the fixed term «نسخه پشتیبان». → «عمیق‌تر: ویرایش‌های قالب»؛ «ویرایش برنامه بازسازی»؛ «سه رونوشت، روی دو نوع رسانه، و یکی بیرون از محل».

**M19** «آزمون» = test and = examination of a patient (d:30, k:9, m:7: "a hypothetical test"). The same lesson m has «آزمون بازگرداندن». → **«معاینه»** as chapter 17: «پیش از هر معاینه»؛ «معاینه‌ای فرضی با دستگاه ۳ تسلا»؛ «هر سال ۵۰۰۰ معاینه: ۲۰ معاینه در هر یک از ۲۵۰ روز» (now «۲۰ آزمون در ۲۵۰ روز» = twenty in all).

**M20** «اندازه» = magnitude and = size. a:18: «در **اندازه تصویر** هیچ اثری نیست»؛ a:20: «**اندازه پیکسل‌ها** ثابت می‌ماند». Both read "size" («اندازه تصویر» is its size: brief, after chapter 15). → «در **تصویر اندازه** هیچ اثری دیده نمی‌شود»؛ «ولی اندازه عدد مختلط هر پیکسل عوض نمی‌شود». z, derivation 2: «همان تصویر اندازه، با شیب فاز».

**M21** «ایستگاه» stands only in the opening question and the summary, never defined; the map speaks of «سه جا», the answer («پیش از نخستین نمونه») is at none of the three boxes, though the caption says «پاسخ در یکی از آن‌هاست». → question «در کدام **مرحله** مسیر»؛ caption «سه جا که معنی عدد ممکن است گم شود.» Answer: «… در برگه اسکن، یعنی در نخستین مرحله مسیر، نادرست بود».

**M22** e:36. Now: «همه اشتباه این فصل در همین کمتر از هزار بایت است.» Reads "all mistakes of this chapter", and gives away half of the answer three lessons early (against «یا در پیکسل‌هاست، یا در برچسب‌ها»). → «معنی همه آن ۸۱۹۲ بایت در همین کمتر از هزار بایت است.»

**M23** The machine «هنوز ساخته نشده است» (m0), but i:3 takes the holder from a shelf, i:17 «فانتوم با پا وارد **شده است**», summary «وارد شده بود». The holder may exist, an entry into the magnet has not happened. → i: «در نقشه نگه‌دارنده، که هادی شبیه‌سازی را از روی آن نوشته، فانتوم با پا وارد می‌شود.» Summary: «در شبیه‌سازی، فانتوم با پا وارد شده بود». c, d, k: «آزمایش» of programs is fine.

**M24** Studio: see the section below (tasks 1, 2, 5; conditions not printed).

## UNCLEAR

**U1** i:13. «خود کد برای محاسبه **جا نیست**» reads "there is no room for the calculation". → «استاندارد می‌گوید جای پیکسل را نباید از خود کد حساب کرد».
**U2** Caption e:11. "Only does not identify itself". → «هر پرونده، افزون بر شناسه خود، شناسه سری و شناسه مطالعه‌اش را هم دارد.»
**U3** h, whole lesson: «پیکان» is a picture word for the taught term «بردار یکه» (Ch 1, 3), also in the heading and the key idea; h:12 «سهم آن در راستای» (a component is not a share). → «دو **بردار یکه** به جای دو محور»؛ «هر بردار سه مؤلفه دارد: به سوی چپ، پشت و سر بیمار».
**U4** a:3. «خوانش» is already the ACT of recording (Ch 13, glossary) and gets a second bold definition; b uses the old sense («هنگام خوانش ۲۰۵ مگابایت»). → «در این فصل **یک خوانش** یعنی همه نمونه‌هایی که در یک بار خواندن ثبت شده‌اند، یعنی یک سطر اندازه‌گیری‌شده فضای $k$.» No bold, no English.
**U5** a:28. «اکنون کدام گرادیان … روشن بوده است»: "now … was", and it is always the same gradient. → «فقط آن می‌داند هر خوانش با کدام گام کدگذاری فازی گرفته شده است» (also answer a2).
**U6** Table b: header «ذخیره پایان می‌یابد در» breaks over two lines and ends in a loose «در» (p11, p12) → «لحظه پایان ذخیره»؛ caption b:30 «خوانش هفتم به بافر پر می‌رسد»: with numbering from 0 (lesson a) number 7 is the eighth → «خوانش شماره ۷ هنگامی می‌رسد که بافر پر است».
**U7** b:52 → «برنامه ذخیره حداکثر چه مدت می‌ایستد؟»؛ «بدترین توقف» → «طولانی‌ترین توقف» at least in the key idea.
**U8** c:29 «باید آن را هم نوشت»: write what? → «باید در پرونده نوشت که این خوانش دیرتر از بقیه گرفته شده است». Table caption: «میانگین مربع» → «میانگین مجذور», as in z.
**U9** d: «شبح نیم میدان دید» → «شبحی با جابه‌جایی نیم میدان دید»؛ d:36 «چنان که می‌بینیم» → «چنان که در درس‌های بعد خواهیم دید»؛ «خوانش بی‌پالس» → «خوانش بدون پالس». «**سرآیند**» is bold without English and without a glossary row → «**سرآیند** ([header]{.ltr})». One meaning only in the chapter: good.
**U10** Caption i:9. «**درست** دو علامت» (correct / exactly) → «دقیقاً دو علامت». Same table lower: header «تنها خطا» ("only error / lonely error") → «خطایی که به تنهایی وارد شده»؛ «یک راستای تنها» → «جهت سطر یا جهت ستون». Row «رو به پایین بوده» → «با سر و رو به پایین وارد شده».
**U11** «بسته»: «محورها به بیمار بسته‌اند», «می‌بندد», «پرسش فصل بسته شد», «بسته‌های ismrmrd». g:7 → «محورها را نسبت به بدن بیمار تعریف می‌کند، نه نسبت به اتاق یا آهنربا»؛ h:75 → «محورهای پرونده نسبت به **بیمار** تعریف شده‌اند، ولی گرادیان‌ها نسبت به **دستگاه**»؛ packages → «کتابخانه‌های».
**U12** Headings that do not name their subject. g «راستاها از بیمار شمرده می‌شوند» → «محورها نسبت به بدن بیمار»؛ i title «چگونه چپ همان چپ می‌ماند» → «وضعیت بیمار و آزمون چپ و راست»؛ «درمان» (in a medical text!) → «اصلاح برچسب»؛ a title «عدد بی‌برچسب» → «برچسب هر خوانش»؛ b «یک جدول» → «پر شدن بافر، لحظه به لحظه»؛ k title «راه بایگانی بیمارستان» → «فرستادن تصویر به بایگانی بیمارستان».
**U13** h:3 «نه ما را به چپ بیمار، بلکه به پشت او می‌برد» → «ما را نه به چپ بیمار، بلکه به پشت او می‌برد». n:30 «سطرها به سوی چپ بیمار **می‌روند**» → «در طول سطر، هر گام به سوی چپ بیمار است و در طول ستون، به سوی پشت و کمی به سوی سر».
**U14** l:9 «جانشین **یکنواخت**» (reserved for homogeneity) → «جانشینی با مقداری که در همه پرونده‌ها یکسان است»؛ row 2 «به شخص می‌رسند» → «با جست‌وجوی آن‌ها در بایگانی بیمارستان می‌توان شخص را یافت».
**U15** m:22 «این بخش را همه فراموش می‌کنند … فقط امید است»: false as a statement about everybody, and a picture word. → «این بخش آسان فراموش می‌شود. تا وقتی بازگرداندن آزموده نشده، نمی‌دانیم نسخه پشتیبان به کار می‌آید یا نه.»
**U16** «برگه اسکن» carries the answer and is never defined; it appears first in i. → at i:3: «برگه اسکن، یعنی فرم تنظیم‌هایی که کاربر پیش از هر اسکن پر می‌کند».

## WISH

**S1** «نگهداری» (12) beside the settled spelling «نگه‌داری». The two differ by an invisible sign; do not use the spelling to separate storage from maintenance. One spelling, «نگه‌داری», also in «پذیرش نگه‌داری».
**S2** i:69: after the vitamin capsule add «این گزارش پژوهش است، نه دستور کار بیمارستان».
**S3** «لحظه» for a point in time (rule after Ch 38): «زمان خروج منهای ۱۶۷» → «لحظه خروج منهای …» in c, s and the summary table.

## Studio of volume 5 (M24)

1. **Conditions are missing.** The text asks for a table with «همه شرط‌های زیر», but below stands only a table of quantities. The checker (`studio.py`) also demands: the slice gradient is constant during the whole pulse; the middle gradients begin only when the slice gradient is zero; the readout gradient rises only when they are zero; it is constant from the first to the last sample; the receiver goes off only after the last sample has left. Add as a list «شرط‌ها»: «گرادیان برش در تمام مدت پالس ثابت باشد. سه گرادیان میانی پس از صفر شدن گرادیان برش آغاز شوند و گرادیان خوانش پس از صفر شدن آن‌ها. گرادیان خوانش از نخستین تا آخرین نمونه ثابت باشد. گیرنده پس از خروج آخرین نمونه خاموش شود. مدت گرادیان‌های میانی را خودتان انتخاب کنید.»
2. **Task 1.** «روشن و خاموش شدن» in the task, «رشد می‌کند / کم می‌شود» in the answer: a reader may give the instant when the gradient has REACHED zero. Add: «لحظه «روشن شدن» یعنی آغاز بالاروی و «خاموش شدن» یعنی آغاز پایین‌روی.» Use the same two words in the answer.
3. **Twelve commands, eleven rows.** The task insists that «قطع بهره ردیف جداگانه‌ای است و نباید فراموش شود», and the answer table puts it into one row with «پایان پالس». Split the row: «پایان پالس | $490$ | $500-10$» and «قطع بهره | $490$ | هم‌زمان با پایان پالس؛ حداکثر ۲۰ پس از آن».
4. **The form is in English without a key.** `slice_up`, `lobes_up`, `rephase`, `first_x`, `row_x`, `col_y`, `label_minus` … are explained nowhere, nor that `rephase` and `prephase` are entered WITHOUT sign in mT/m (a negative number fails). Add a table name / Persian meaning / unit.
5. **Task 3** «بنویسید اگر بافر پر شد چه رخ می‌دهد»: happens (loss) or should be done? The answer gives the second. → «بنویسید اگر بافر پر شد، برنامه چه باید بکند».
6. **Task 6** «دفاع» names no task. → «**خطای برگه اسکن.**»
7. Answer: s:74 «همه لحظه‌ها عدد صحیح میکروثانیه‌اند، یعنی ۱۲۵ گام» → «هر میکروثانیه ۱۲۵ گام ساعت است، پس همه لحظه‌ها عدد صحیحی از گام‌اند»؛ «با ۱۰ واحد فاصله» → «۱۰ میکروثانیه زودتر»؛ s:94 «ضخامت برش نشانه را در بر دارد» (no thickness is given) → «نشانه درست در صفحه میانی برش است».
8. Two or three quantities in one cell with one unit («$9.39$؛ $3.67$ mT/m»): order is right in print, but one row per quantity is safer.

The sentence «طرحی که برنامه وارسی می‌پذیرد، مجوز روشن کردن هیچ دستگاهی نیست» is good.

## Words asked about

| Word | Finding | Rule |
|---|---|---|
| برچسب | one meaning (metadata); no sticker | keep; tag = «نشانی» with English, M16 |
| سرآیند | one meaning (raw data file) | English and glossary row, U9 |
| شیء | does not occur | «جسم» stays the scanned object |
| نسخه | version and copy | M18 |
| شناسه | one meaning (UID); patient has «شماره» | keep, W6 |
| بایگانی | one meaning (PACS) | keep |
| ایستگاه | undefined | «مرحله», M21 |
| بافر | one meaning; the buffer of the event table is named as such | keep |
| بسته | bound, closed, package | U11 |
| نشانه، کار، آزمون، اندازه، سر، سطح | two meanings each | M15, M17, M19, M20, M2, W4 |

## Glossary

Wrong or broken definitions: **unique identifier** («هیچ دو چیز در جهان یکی از آن را مشترک ندارند») → «رشته‌ای از رقم و نقطه، حداکثر ۶۴ نویسه، که به یک چیز داده می‌شود و نباید برای هیچ چیز دیگری به کار رود.» **backup** («که بازگرداندن آن آزموده شده است»: then an untested one is none, against the lesson) → «رونوشتی از داده، جدا از داده اصلی، برای بازگرداندن پس از خرابی یا پاک شدن.» **rescale slope** (forgets the constant) → «عددی که مقدار ذخیره‌شده پیکسل در آن ضرب و سپس با عدد ثابت جمع می‌شود تا مقدار پیکسل به دست آید.» **raw data**: «فضای فوریه» → «فضای k»; the old row «raw k-space data / داده خام فضای‌کی» goes. **buffer overrun**: the name means "full", the definition "loss" → «رسیدن داده تازه هنگامی که بافر پر است؛ آن داده از دست می‌رود.» «دایکام» in four definitions → DICOM, as in the text. **metadata**: «برچسب هر عدد» good.

```csv
tag,نشانی عنصر,,دو شماره گروه و عنصر که جای یک عنصر داده را در فهرست استاندارد معین می‌کنند.,43
header,سرآیند,,بخش آغازین پرونده که ابعاد و تنظیم‌های مشترک همه داده‌ها در آن نوشته شده است.,43
patient position,وضعیت بیمار,,کد ورود با سر یا پا و جهت صورت بیمار؛ کاربر آن را در برگه اسکن وارد می‌کند.,43
image orientation,جهت تصویر,,دو بردار یکه در دستگاه مختصات بیمار: جهت سطر و جهت ستون تصویر.,43
marker,نشانه,,جسم کوچکی با جای از پیش معلوم که چپ و راست و سر و پای تصویر را با آن وارسی می‌کنند.,43
```

## Print

(Page = image file.)

- **Reversed:** p13, b:63: «در @sec-ch44، ۶٫۲ گیگابایت»: the number of the chapter and «۶٫۲» meet and change places. → «حجم داده خام MPRAGE برابر ۶٫۲ گیگابایت است (@sec-ch44) و …».
- p41: «گام شما در مثال 43.1. ۱۰۰۱ خانه»: two numbers meet. → «… . بافر ۱۰۰۱ خانه می‌خواهد، یعنی ۱۳۱ مگابایت.» p28 i:23: «سطر ۲۶ برش $Z=-20$» → «سطر ۲۶، در برش $Z=-20$».
- Figure `row`: `--` in the number column prints two minus signs; use «—».
- Tables split over two pages: buffer table (p11/p12) and the answer of the studio (p37/p38). Key idea of b is split (p13/p14). p09, p16, p24, p25, p38 end up to half empty.
- Checked at higher magnification and right: byte groups in the display, the table, self-test 2 and exercise 4; $(0028,0010)$; $5\backslash2$ and $0.8\backslash1.1$; all vectors with signs in text, lists, tables and captions; $+x$, $-x$ beside Persian words; the signs in figures `axes`, `lying`, `grid`; the semicolon cells of the studio (first value on the right, as its name); brackets of citations that break over a line. No further reversed code span was found: the remaining ones are single words (`US`, `HFS`, `C-STORE`).

## New recurring faults for all writers

1. In a chapter that defines left and right, captions do not call pictures «راست» and «چپ»: name them. Compare every such caption with the page, not with the order in the `.tex` file.
2. «سر» is head, end and "on": with a patient or phantom only the head.
3. A direction that can be reversed is «جهت», never «راستا».
4. "Delete after …" is an instruction to delete: write «پیش از … نباید پاک کرد».
5. A list of places to clean, check or protect says that it is not complete.
6. «سطح» of a gradient is its area; its strength is «اندازه».
7. «بایت کوچک» → «بایت کم‌ارزش». Say once that the digits are hexadecimal.
8. A design task prints every condition that its checker tests, and a key to the names in its form.
9. `@sec-…، ۶٫۲` is reversed in print also when a comma stands between.

## For `picture-words.yml`

«سر جلو|پا جلو» → ورود با سر / با پا؛ «از سر دیگر» → وارونه؛ «بایت کوچک» → بایت کم‌ارزش؛ «پیش‌فازساز» → گرادیان پیش‌فاز؛ «اندازه تصویر (?:هیچ|دیده)» → تصویر اندازه؛ «فقط امید است» → آزموده نشده است. Run each on the whole book first.

## Not checked

No web: what the standard and the cited papers say (W6, W7 and M16 rest on the chapter's own text and on my general knowledge of the format). Numbers were not recalculated, except the columns in W2 and the count of commands. The programs were read (`studio.py`), not run. The web edition was not seen. The student's review existed while I worked; I did not read it. In other chapters words were searched, not read.
