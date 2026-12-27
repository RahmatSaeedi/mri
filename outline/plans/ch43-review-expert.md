# Chapter 43: review by the subject expert (2026-12-24)

**Counts: WRONG 5, MISLEADING 8, UNCLEAR 5, WISH 4.** Own programs: `_render/review-ch43-expert/recalc.py`, `g.py`, `t.py`; downloads in `dl/`, `dl2/`.

The central result is right. Head first written, feet first true: (30, -12, 20) is read as (-30, -12, -20). An error of the position code is always a rotation, never a mirror image. The chapter
says the second correctly; it goes too far in two places (W1, M1).

## WRONG

**W1 (WRONG; the coordinator's extra question)** `_43-i-side.qmd`, «چگونه مطمئن شویم؟», the main-idea box, and `_43-z-closing.qmd`, summary.
Now: «هیچ محاسبه‌ای نمی‌تواند بفهمد ورودی با واقعیت فرق دارد.» and «هیچ محاسبه بعدی خطای آن را پیدا نمی‌کند.»
Problem: the paper cited ten lines below does exactly this. Christensen et al. 2006 compute from the pixels of a 3-D head scan the centre of mass, the middle between the outer boundaries and the inertia axes, and compare the result with the label.
- In the sample group the centre of mass lies on average 7.1 mm towards the head and 7.5 mm towards the back.
- Test group: 146 people. 50 scans turned on purpose were all found (sensitivity 100 %); 2 false alarms (specificity given as 98 %).
- The chapter cites the paper only for the error, not for its main result.

Why it works, and it fits the chapter's own rule: a wrong position code is a rotation, so left/right never changes alone; front/back or head/foot changes with it, and these are easy to see in a head. The method does **not** need the small left/right difference of the brain. It therefore says nothing about a pure mirror image (one sign).
When the chapter's sentence holds: (a) the check looks only at file, bytes and labels, not at what is imaged; or (b) the object looks the same after the wrong rotation. Zohre's phantom without the capsule is case (b) for feet/head first (tubes in pairs left/right, nothing changes along z). It is **not** for face up/down: the tubes in front and behind differ in radius and place.
Corrected, first paragraph of «چگونه مطمئن شویم؟»:
«محاسبه‌ای که فقط برچسب‌ها و بایت‌ها را می‌بیند نمی‌تواند بفهمد ورودی با واقعیت فرق دارد. خود تصویر گاهی کمک می‌کند. خطای وضعیت بیمار چرخش است؛ پس چپ و راست هرگز تنها عوض نمی‌شود و سر و پا یا جلو و پشت هم با آن عوض می‌شود. در سر انسان این دو را می‌توان دید، حتی با برنامه [@christensen2006side]. ولی فانتوم ما بدون کپسول، پس از این چرخش درست مانند پیش از آن است، و تصویر آینه‌ای را هم این روش پیدا نمی‌کند. آزمون مطمئن‌تر چیزی را به کار می‌برد که از بیرون معلوم است: **نشانه‌ای در یک سوی جسم**، با جای نوشته‌شده.»
Replace the sentence «گزارش دیگری همین خطای ما را بررسی کرده است: …» by:
«گزارش دیگری همین خطای ما را بررسی کرده است: کد نادرست وضعیت بیمار. نویسندگان دو جراحی در سوی نادرست سر را از گزارشی پیشین نقل می‌کنند که پس از برچسب نادرست در [CT]{.ltr} رخ داده بود. برنامه آن‌ها از شکل سر در تصویر سه‌بعدی، هر ۵۰ تصویر عمداً چرخانده‌شده را پیدا کرد و در آزمون ۱۴۶ نفره دو هشدار نادرست داد [@christensen2006side]. چنین برنامه‌ای هشدار می‌دهد تا کاربر نگاه کند؛ جای نشانه و نگاه را نمی‌گیرد.»
Main-idea box: «جای پیکسل در بدن به برچسب وضعیت بیمار وابسته است و این برچسب را معمولاً انسان وارد می‌کند. وارسی بایت‌ها و برچسب‌ها خطای آن را پیدا نمی‌کند. نشانه‌ای با جای معلوم در یک سوی جسم، و نگاه به وضعیت واقعی پیش از اسکن، آن را آشکار می‌کنند.»

**W2 (WRONG)** `_43-z-closing.qmd`, «وارسی با راهی دیگر», first item. Now: «آن کتابخانه محورها را به سوی **راست** و **روبه‌رو** می‌گیرد؛ دو علامت باید عوض شود.»
Problem: not true for the reader that was used. How I know: I ran nibabel 5.5.0. `dicomwrappers` gives (30, -12, 20) directly, and its help text says «mm in the DICOM patient coordinate system». The chapter's own test also compares without any change of sign (its comment repeats the error). NIfTI files, and the images nibabel makes from them, do use right/front.
Corrected: «جای کپسول با خواننده [DICOM]{.ltr} کتابخانه‌ای که دیگران نوشته‌اند ([nibabel]{.ltr}) هم از پرونده خوانده شد و بی‌تغییر علامت با رابطه ما یکی بود. قالب پژوهشی [NIfTI]{.ltr} ولی $x$ را به سوی **راست** و $y$ را به سوی **روبه‌رو** می‌گیرد؛ هنگام تبدیل باید علامت $x$ و $y$ هر دو عوض شود.»

**W3 (WRONG)** `_43-f-value.qmd`, second slice. Now: «بزرگ‌ترین مقدارش ۱٫۰۵ است», hence 0.0002625, 3810 and 84 %.
Problem: 1.05 is typed by hand in `archive.py` (`("slice without it", 1.05)`), while the data table calls «همه تصویرها» a simulation. How I know: the same phantom without the capsule gives a largest value of **1.092** (overshoot at the edge). Then slope 0.000273, water stored as **3663**, difference **77 %**.
Best: compute it and change these numbers here, in the table, in the summary table and in the opening of the lesson. Otherwise write: «فرض کنید بزرگ‌ترین مقدار برش دوم ۱٫۰۵ باشد» and add it to the ledger as an assumption.

**W4 (WRONG)** `_43-l-privacy.qmd`, first paragraph. Now: «نرم‌افزار باید هر اسکن را میان عکس‌های همین ۸۴ نفر پیدا می‌کرد.»
Problem: the direction is reversed. Source (Schwarz 2019): the 84 faces made from MRI were the set, and the photographs of each person were matched against it.
Corrected: «نرم‌افزار باید برای عکس‌های هر نفر، اسکن او را میان همین ۸۴ اسکن پیدا می‌کرد. برای ۷۰ نفر، یعنی ۸۳ درصد، انتخاب اولش درست بود [@schwarz2019faces]. این عدد برای گزینش میان ۸۴ چهره است، …»

**W5 (WRONG)** `_43-s-studio.qmd`, task 1. Now: «قطع بهره ردیف جداگانه‌ای است و نباید فراموش شود.»
Problem: the proposed answer puts pulse end and gain off into **one** row (490), and @sec-ch38 teaches that two actions in one tick share a row. A reader who follows the task is contradicted by the answer. Corrected: «قطع بهره فرمان جداگانه‌ای است و نباید فراموش شود؛ اگر با پایان پالس در یک گام باشد، هر دو در یک ردیف می‌آیند.» In the marks table: «از جمله فرمان قطع بهره».

## MISLEADING

**M1** `_43-i-side.qmd`, after the table. Now: «چرخش بدن همیشه **دو** علامت را عوض می‌کند.»
True for the four positions of the figure only. I combined all 64 pairs of eight codes (with the four lying-on-the-side codes): every determinant is +1, but the marker is also read at (12, 30, 20), (-12, -30, 20), (12, -30, -20) and (-12, 30, -20), i.e. x and y exchanged. The scope section says so 300 lines later.
Corrected: «چرخش میان این چهار حالت همیشه **دو** علامت را عوض می‌کند. خوابیدن به پهلو $x$ و $y$ را هم جابه‌جا می‌کند، ولی آن هم چرخش است. اگر فقط یک علامت عوض شده باشد، تصویر آینه‌ای است و هیچ حالت دراز کشیدن آن را توضیح نمی‌دهد؛ …» Title of derivation 3: add «در این چهار حالت».

**M2 (safety)** `_43-i-side.qmd`, «درمان». The section ends with the corrected numbers. It says nothing about images already sent. This is the sentence that can spare a person an operation on the wrong side.
DICOM allows a correction of labels under the same identifier, with the old value recorded (PS3.3 C.12.1.1.9, Original Attributes Sequence). But then two files with one identifier and two different «left» exist in different places. The safer way is a new object; the standard has a code for withdrawing the old one: 113037 «Rejected for Patient Safety Reasons» (PS3.16 CID 7010).
Paste after the cure:
«**اگر تصویر پیش‌تر فرستاده شده باشد،** درست کردن رونوشت خودمان کافی نیست. در بیمارستان این کار را مسئول تصویربرداری و مسئول بایگانی با روش مکتوب انجام می‌دهند:
1. فوراً به پزشک گزارش‌دهنده، پزشک درمان‌کننده و همه گیرندگان خبر داده شود. تا پایان وارسی، هیچ تصمیمی درباره سوی بدن بر پایه این تصویرها گرفته نشود.
2. وضعیت واقعی با چیزی بیرون از پرونده ثابت شود. اگر ثابت نشد، اسکن تکرار شود؛ حدس نزنید.
3. همه سری‌های همان مراجعه وارسی شوند، چون همان برگه را به کار برده‌اند.
4. پرونده درست‌شده شناسه تصویر، سری و چارچوب مرجع تازه بگیرد، به پرونده قدیمی ارجاع دهد و بگوید چه چیزی، چرا و به دست چه کسی عوض شده است.
5. پرونده قدیمی در بایگانی «ردشده به دلیل ایمنی بیمار» نشانه‌گذاری شود، نه اینکه بی‌خبر پاک شود؛ رونوشت‌های بیرون از بایگانی هم پیدا شوند.
6. گزارش پزشکی و هر اندازه‌گیری که از تصویر نادرست گرفته شده است بازبینی شود.»
Then the box: «برچسب «چپ» روی تصویر به تنهایی دلیل کافی برای سوی درمان نیست.» The list of steps is my professional synthesis; only the two DICOM facts are quoted from the standard.

**M3** `_43-i-side.qmd`, «درمان». After «برچسب را درست کنید» the picture on the screen looks **the same**: the capsule stays at column 17 and only the letters change. Now $\mathbf u=(-1,0,0)$, so the patient's left is on the left of the screen, against the convention shown in @fig-ch43-axes. A reader used to the convention can again choose the wrong side.
Add: «پس از درمان، کپسول روی صفحه از جای خود تکان نمی‌خورد؛ فقط حرف‌های «چپ» و «راست» عوض می‌شوند. حالا چپ بیمار در سمت چپ صفحه است، برخلاف عادت رادیولوژیست. برنامه می‌تواند ترتیب ستون‌ها را وارونه کند، به شرط آنکه در همان گام $\mathbf p_0=(-62,\,-64,\,20)$ و $\mathbf u=(1,\,0,\,0)$ بنویسد. وارونه کردن پیکسل‌ها بدون برچسب، یا برچسب بدون پیکسل‌ها، تصویر آینه‌ای می‌سازد.» (Check: column 46: -62 + 92 = 30.)

**M4** `_43-i-side.qmd`, table of signatures. «دو ردیف آن امضای یکسان دارند». The program also computed a third one, «x and y with the other sign (RAS copied)»: (-30, 12, 20), and it was left out of the table. It is a common error between research and hospital programs. Add the row «$x$ و $y$ با قرارداد [NIfTI]{.ltr} (راست، روبه‌رو) رونویسی شده‌اند | $(-30,\,12,\,20)$» and write «سه ردیف».
Also say that the last row is not unique: with the true code feet first/face down and the written code head first/face down the result is the same, as it is for lying on the side, and for reversed wires of **both** the x and z gradients. Add: «همین امضا را هر اشتباه میان «سر جلو» و «پا جلو» می‌دهد، در هر حالت بدن.»

**M5** `_43-b-buffer.qmd`, 3 T. Now: «و بدترین توقف ۱۷۰۰ میلی‌ثانیه است، نه ۴۷.» The table caption is honest, this sentence is not. As a design value 1.7 s may **not** stand:
- it is one of 229 writes in 25 s on one computer; the second longest is 0.95 s. With no longer pause in 229 trials, the chance of a longer one per write may still be 1.3 % (95 %, rule of three). The MPRAGE has 26,880 readouts;
- the formula needs S < I. Here S = 47 ms and I = 7 ms for single readouts: no buffer smaller than the scan is enough;
- pauses are not single. I drew the measured times of 64-readout blocks at random into a 188 s scan: the one-pause rule asks for 4 blocks, the replay needed 7 (median) and up to 16 (235 MB) in 2000 runs.
So the decision (buffer = whole scan) is right, but the reason is not given. Corrected: «و بدترین توقفی که در ۲۵ ثانیه آزمون دیدیم ۱۷۰۰ میلی‌ثانیه بود. این عدد مبنای طرح نیست: اسکن بسیار طولانی‌تر است، توقف‌ها پشت سر هم می‌آیند، و نوشتن یکی‌یکی (۴۷ میلی‌ثانیه) از رسیدن خوانش‌ها (۷ میلی‌ثانیه) کندتر است. پس @eq-ch43-places اینجا به کار نمی‌رود.»

**M6** `_43-c-lost.qmd`. Now: «ردیف اول جدول خطرناک‌ترین است، چون کسی آن را نمی‌بیند.» 0.8 % at the edge is the smallest damage of the table. What is dangerous is damage that is both hidden and large enough. Corrected: «ردیف اول کمترین تفاوت را دارد، ولی پنهان‌ترین است: کسی آن را نمی‌بیند و پزشک نمی‌داند بخشی از تصویر اندازه‌گیری نشده است.» Self-test 1: «چرا گم شدن خوانش ۰ آسان‌تر از گم شدن خوانش ۳۲ پنهان می‌ماند؟»

**M7** `_43-e-file.qmd`, one element. The ten bytes are right only for one way of writing (explicit type, little end first). With implicit type the two letters are missing and the length takes four bytes; some types always have a four-byte length. The plan promises a sentence on this and on compression in lesson k; it is not there.
Add: «این ده بایت برای یکی از شیوه‌های نوشتن است. **شیوه انتقال** ([transfer syntax]{.ltr}) در آغاز پرونده می‌گوید نوع نوشته شده است یا نه، ترتیب بایت‌ها چیست و پیکسل‌ها فشرده‌اند یا نه. پس اول آن را بخوانید. اگر فشرده‌سازی چیزی را دور ریخته باشد، پرونده باید این را هم بگوید.»

**M8** `_43-e-file.qmd`, private elements. «معنی آن را فقط سازنده می‌داند» leaves out the practical trap: the block number is not fixed. PS3.5 7.8.1: a maker reserves a block by writing its name in an element (gggg,0010 to 00FF). Add: «هر سازنده نام خود را در عنصری از همان گروه می‌نویسد و یک دسته نشانی می‌گیرد. شماره این دسته در پرونده دیگر ممکن است فرق کند؛ اول نام سازنده را بخوانید.»

## UNCLEAR

**U1** `_43-d-raw.qmd`, box «نسخه قالب». «Successor» is **confirmed**: the project page of MRD v2 calls it «the next generation of the ISMRM Raw Data Format, superseding ISMRMRD v1». State: v2.2.1 of 17 March 2026. The first generation is still maintained (1.15.0 of 27 January 2026), so «کنار هم» is right too.
But the cited address (ismrmrd.readthedocs.io) is the page of v1 and does not mention v2. Add a reference to https://github.com/ismrmrd/mrd . The English name «MR raw data format» is not the one used there: write [Magnetic Resonance Data, MRD]{.ltr}.

**U2** `_43-b-buffer.qmd` and `_43-m-storage.qmd`: half-written files and the order of writing are missing; only the ring buffer is covered. Add to «آزمون بازگرداندن» or after the 3 T design: «پرونده را نخست با نامی موقت بنویسید. پس از آخرین خوانش، شمار خوانش‌ها و چکیده عددی را اضافه کنید، از سیستم‌عامل بخواهید همه را روی دیسک بنشاند، پرونده را دوباره بخوانید و مقایسه کنید؛ فقط آنگاه نام نهایی را بگذارید و حافظه را آزاد کنید. پس پرونده‌ای با نام نهایی هرگز نیمه‌کاره نیست.»

**U3** `_43-s-studio.qmd`: (a) the slice thickness is not given, but the answer says «ضخامت برش نشانه را در بر دارد»; since the marker is at z = -15, write «مرکز نشانه درست در صفحه برش است». (b) The program accepts only columns in the order of the machine axis. A learner who writes the equally correct file with reversed columns (first pixel -62, row +1, column 43) is refused. Add to the data: «ستون‌ها و سطرها به ترتیب زیاد شدن $X$ و $Y$ دستگاه ذخیره می‌شوند.»

**U4** `studio.py` accepts plans it should not: a start not on the 8 ns grid (700.003) and a readout gradient left on until 200 ms, past the next readout at 100 ms. Task 6 and the behaviour at overflow are neither tested by the program nor (task 6) in the marks. Say so: «برنامه پاسخ کار ۶ و رفتار هنگام پر شدن بافر را نمی‌سنجد»; give task 6 one of the three points of the commands.

**U5** `_43-g-pixel.qmd`: «پیکسل ۹ میلی‌متر جابه‌جا … شد» is only x; y also moves 6 mm (together 10.8 mm). «پیکسل ۹ میلی‌متر در راستای $x$ و ۶ میلی‌متر در راستای $y$ جابه‌جا شد.»

## WISH

**H1** `_43-f-value.qmd`, 16 bits. The rounding argument is right (half a step 0.00024). What can be lost is not said: scaling to the largest pixel lets **one** bright faulty pixel take the range. If it is 100 times water, water has only 40 steps. Add: «یک پیکسل خراب بسیار روشن همه گستره را می‌گیرد: اگر صد برابر آب باشد، برای آب فقط ۴۰ پله می‌ماند. و اگر ضریب هر برش گم شود، نسبت روشنایی برش‌ها دیگر بازیافتنی نیست.»

**H2** `_43-l-privacy.qmd`: free text (comments, description of the study) and separate layers with writing are a sixth place. Row: «متن آزاد و لایه‌های جدا | کاربر ممکن است نام را آنجا نوشته باشد | خواندن و حذف». Then «شش جا».

**H3** Exercise 6: the pairs lying on the side (head first against feet first, with suitable sides) give the same change of y and z. One half-sentence is enough.

**H4** The opening calls Nilufar «متخصص تصویربرداری»; `story.md` has «کارشناس تصویربرداری». «متخصص» can be read as a physician. In @sec-ch44 Zohre's phantom has one empty tube on one side, here four tubes and a capsule: say «فانتوم دیگری».

## Answers to the eight questions
1. Geometry: rebuilt with rotation matrices; right. See M1, M3, M4, W2. Image Position = «center of the first voxel transmitted», and Pixel Spacing = row spacing first (PS3.3 C.7.6.2, 2026e). Patient Position «is intended for annotation purposes only» (C.7.3.1.1.2): the chapter's sentence is right.
2. The cure is right but incomplete: M2, M3.
3. DICOM: the edition on the server is 2026e. No Modality LUT module in table A.4-1 of the classic MR object: confirmed; the enhanced object has the macro (C.7.6.16.2.9). UID: 64 characters, «shall not be "parsed"» (PS3.5, 9): confirmed. De-identification: the disclaimer is confirmed (PS3.15, E.1). Storage commitment (PS3.4, J): confirmed. M7, M8, H2.
4. Successor, in active state: U1.
5. 1.7 s may not stand as a design value: M5; order of writing: U2.
6. H1, W3.
7. Studio: solved by hand from the data table; all eleven rows, three levels (5.73, 6.28, 5.87 mT/m), 4 places, 170 us, first pixel (64, -64, -15), column 20, row 37 and (-24, 10, 15) agree. Gain on 20 us before the pulse command and off at its end agrees with chapter 38; overflow behaviour agrees with 38, 39 and 41. The changed delays are announced. Fairness: W5, U3, U4.
8. Privacy: no personal data found. Names in the files are TEST^OBJECT and SIMULATED-1; the disk files hold only times.

## Recalculated and right
Buffer table row by row; 6, 7, 14, 401 and 1001 places; 33, 190 and 300 ms; all five numbers of the lost-readout table (0.82, 6.33, 8.92, 79.5, 7.7 %); 2071 and slope 0.000483; both hand examples; tilted slice; exercises 3 to 6; one year of data (9.25 GB, 46.2 TB, 4.3 days); 48 distinct places of the marker. Glen 2020, Inati 2017 (four vendors) and CISA say what the text says.

## Dropped from the old text
Queue model, shared-memory details, vendor formats, storage tiers: rightly dropped or in 38, 41, 48. Lost without a home: transfer syntax and compression (M7).

## Not checked
No viewer, scanner or archive was used. `mrd_rows.py`, `send.py` and the disk measurement were not run. The replay of M5 draws the measured times independently, which real pauses need not follow. PS3.18 and the enhanced example of lesson e were not opened. The two wrong-side operations were read in Christensen, not in the report they quote (Schmidt and Odland 2004). Pages were looked at mostly in overview sheets, four at full size. The list in M2 needs a look by a radiology department.
