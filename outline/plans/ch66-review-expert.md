# Chapter 66, expert review (2026-12-24)

**Counts:** WRONG 6, MISLEADING 10, UNCLEAR 4, WISH 5. Own programs in `_render/review-ch66-expert/`: `net.py` (all chains listed, own random numbers), `force.py` (force between the parts of the bench magnet), `maude.py` (FDA records). Safety comes first in each group.

The network arithmetic is right. The dangerous places are elsewhere: the guard at the open door (W1), the ban on entering that leaves the patient in the bore (W2), and the lesson of the separating screw, which is built on a force of the wrong sign (W3).

## Answers to the nine questions

**1. Cardiac arrest.** Compared with ACR 2026 (Medical Code, pp. 105-106) and MHRA 2026 (4.4.2):

| Statement of the chapter | Guides |
|---|---|
| MHRA: start at once, remove at the same time | right. MHRA 5.x adds that resuscitation "should not normally take place" in the room |
| ACR: if removal is delayed by more than a few seconds, start in the room | right. ACR's first sentence is: remove at once, then start outside. The chapter should say so |
| no ferromagnetic equipment to the patient | right in both. Exception: MR Safe or MR Conditional within its conditions |
| "both" say that this is no reason to quench | **wrong for MHRA** (W5) |
| condition for starting | missing: "does not breathe normally" (M1) |
| non-ferromagnetic trolley | both guides ask for it **only if the table cannot be undocked** (M3) |
| door secured afterwards | right in both |

AHA 2025 and ERC 2025, special circumstances: full texts refused or closed. The UK summary of the 2025 guidelines (opened) has no MRI rule. Its basic and advanced parts say: unresponsive with abnormal breathing means arrest; compress as soon as possible, with as few interruptions as possible. The statement "resuscitation does not wait until the patient is outside" is therefore right, with M1 and M2 added.

**2. Fire, vent, pinned person, power.** Pinned person: right, and in agreement with 24, 63, 65. Extinguisher: right. Fire: the stronger ACR sentence is missing (W4). Failed vent: W1, W2. Power: UPS is right; U1.

**3. Network.** All confirmed: 157, 52, 57, 70, 172, 82, 137, 72, slack 107 and 2, sum 225 and 77, both studio tables, 62 s and 36 %. The 62 s and 36 % are results of the assumed factor only (M4). Published times: M5.

**4. Accident 2023.** A better record exists: FDA MAUDE 2183553-2023-00001 (M6). Keep the accident.

**5. Screw.** W3. The weights 62 and 63 kg are only rounding (610 / 9.81 = 62.2; 614 / 9.81 = 62.6), but both chapters use the force wrongly.

**6. Local procedures and training:** yes, clear, in a box at the start and again in the scope. The box itself needs W2.

**7. Deleted contents:** right to delete the forgetting curve (invented constant), the drill targets without source, "resuscitate only outside", the lever and several people, CO2/halogen, SIL claims. Nothing needed was lost, except "undock the table" (M3) and "close the doors in a fire" (W4).

**8. References:** table at the end.

**9. Studio.** Solvable with 62 to 66. One wrong justification in the proposed answer (W6), one gap in compressions (M2). No sentence permits the bench machine on a person.

## WRONG

**W1 (WRONG, dangerous)** `_66-f-clocks.qmd`, list of roles; `_66-h-outside.qmd`, paragraph on the door; answers of h; studio answer 5 («یک نفر در»). Now: «**یک نفر کنار در** جلوی ورود دیگران را می‌گیرد. در باز می‌ماند تا گاز و فشار راه داشته باشند؛ نگهبانی به جای قفل می‌نشیند.» Problem: this places a person beside the opening through which helium flows out. MHRA 4.4.6: the room **and the surrounding area** must be evacuated at once; the door is propped open **until the room is evacuated**. ACR p. 104: open the door, and when the rescue is complete **close it** to stop the helium flowing into Zone III, then evacuate the area. Chapter 65 says the same («از اتاق و فضای اطراف آن»; «تا بیرون رفتن آخرین نفر»).
Corrected, list: «**یک نفر جلوی ورود دیگران را می‌گیرد**، ولی نه کنار در اتاق آهنربا: گاز از همان در بیرون می‌آید. جای او بیرون از فضای تخلیه‌شده است، مثلاً پشت در ناحیه ۳، و رویه مرکز آن را از پیش تعیین می‌کند. در اتاق آهنربا تا بیرون رفتن آخرین نفر باز نگه داشته می‌شود [@mhra2026mri].»
Corrected, lesson h: «در کوئنچ، در اتاق آهنربا **تا بیرون رفتن آخرین نفر باز** نگه داشته می‌شود تا فشار آن را نبندد [@mhra2026mri]. راهنمای آمریکا می‌گوید پس از بیرون آمدن همه، در بسته شود تا هلیوم به ناحیه ۳ نرود، و آن فضا هم تخلیه شود [@acr2026mrsafety]. جلوی ورود را از بیرون فضای تخلیه‌شده می‌گیرند، نه کنار در باز.»
Answer h(1): «پس از بیرون بردن بیمار، و در آتش، بسته؛ در کوئنچ باز، تا بیرون رفتن آخرین نفر.»

**W2 (WRONG, dangerous)** main file, warning box, against the caption of `tbl-ch66-first` and studio answer 4. Now: «پس از کوئنچ، گمان کوئنچ، مه سفید یا هشدار اکسیژن هیچ‌کس نباید وارد اتاق شود تا فرد صلاحیت‌دار …» The usual case is staff in the control room and a patient in the bore. Read literally, the box leaves the patient there; the table says «همه» includes the patient. MHRA: "stop the scan and, **if it is safe to do so**, evacuate anyone from the MR examination room as quickly and safely as possible". ACR foresees entering for the rescue and tells rescuers to stay low. Lesson f («هیچ‌کس برای کمک وارد نمی‌شود») has the same gap and does not name this difference, although the plan promises to.
Corrected, box: «پس از کوئنچ، گمان کوئنچ، مه سفید یا هشدار اکسیژن، همه از اتاق و فضای اطراف بیرون می‌روند و هیچ‌کس **برنمی‌گردد** تا فرد صلاحیت‌دار میدان و هوا را بسنجد و ورود را مجاز اعلام کند (@sec-ch65). اگر هنوز بیماری در اتاق است، راهنمای بریتانیا می‌خواهد هر چه زودتر بیرون برده شود، **فقط اگر انجام آن ایمن باشد** [@mhra2026mri]. چه کسی، با چه نشانه‌ای و تا کجا این کار را می‌کند، باید پیش از نخستین بیمار در رویه مرکز نوشته و تمرین شده باشد؛ این فصل آن را تعیین نمی‌کند.»
Add in lesson f after the last bullet: «در اینجا دو راهنما یکی نیستند. راهنمای آمریکا ورود برای نجات بیمار را پیش‌بینی کرده و خم ماندن را خواسته است [@acr2026mrsafety]. راهنمای بریتانیا شرط «اگر ایمن باشد» را می‌گذارد [@mhra2026mri]. هیچ یک نمی‌گوید نجات‌دهنده چگونه در آن لحظه ایمن بودن را بفهمد. پس مرکز باید پاسخ را پیش از حادثه داشته باشد.» Add this as a fourth difference in «راهنماها» of the data section.

**W3 (WRONG)** `_66-j-bench.qmd` (whole lesson), `fig-ch66-rig`, equation, self-tests, data table; also `_65-l-bench.qmd`. Now: «بزرگ‌ترین نیروی میان دو بخش آهنربا ۶۱۴ نیوتن است … اگر دستشان بلغزد شکاف دوباره بسته می‌شود»; the figure shows «کشش آهنربا، تا 614 N». **The 614 N is a repulsion.** `companion/ch26/expected/g_forces.txt`: "+ = repulsion … 9/10: 614"; every cut between two rings is positive. The expert review of ch 26 says the same. My own sum over the 3126 cubes gives +63 to +644 N, all pushing apart. This force opens a gap, it does not trap a finger. The rig in the figure pushes parts apart that already push themselves apart.
What does close by itself, from ch 26: two single cubes, 85 N; two neighbouring rings alone (154 and 176 mm), 91 N; during building from one end, the ring at −154 mm: +6 N at 20 mm, −44 N at 5 mm, −87 N in place. And the nuts, while a person tightens them against the repulsion.
(A cut **along** the tunnel, in one of the two directions, would attract, by the rough order of 1500 N in my dipole sum. The machine of the book is not divided that way.)
The idea of the lesson survives, and becomes better: a nut on **both** sides of the ring controls it in both directions. Corrected text for «دست کافی نیست»:
«دو بخش آهنربا، پس از کامل شدن، یکدیگر را **می‌رانند**: در بدترین برش با ۶۱۴ نیوتن، وزن حدود ۶۳ کیلوگرم (@sec-ch26). این نیرو انگشت را گیر نمی‌اندازد؛ خطر آن پرتاب قطعه‌ای است که مهره‌هایش باز شود. ولی همه قطعه‌ها چنین نیستند. حلقه‌ای که هنگام ساخت از یک انتها در ۱۵۴ میلی‌متری مرکز می‌نشیند، در فاصله اضافی ۲۰ میلی‌متر رانده می‌شود، در ۵ میلی‌متر با ۴۴ نیوتن و در محل خود با ۸۷ نیوتن **کشیده** می‌شود: وزن ۹ کیلوگرم، روی نوک یک انگشت، در شکافی که جای گرفتن ندارد. خود مهره‌ها هم، وقتی کسی آن‌ها را سفت می‌کند، می‌توانند انگشتی را میان دو حلقه بفشارند.
پس وسیله باید در هر دو جهت کار کند: روی هر میله راهنما، یک مهره در هر طرف حلقه. با چرخاندن آن‌ها حلقه نه ناگهان بسته می‌شود و نه ناگهان دور می‌پرد.»
Equation: $M=\frac{87\times1.25\times10^{-3}}{2\pi\times0.2}=0.087\ \mathrm{N\,m}$ to open against the pull; 0.61 N m in total, shared by all rods, to hold or close against 614 N. New figure: ring between two nuts on a rod; arrow of the force «جذب ۸۷ یا دفع تا ۶۱۴». Self-test 1: «چرا یک مهره در یک طرف حلقه کافی نیست؟» Answer: «چون نیرو در راه از دفع به جذب عوض می‌شود.» Self-test 2 with 1 mm: 0.069 N m. Bench table and studio answer 6: «حلقه» instead of «نیمه», «مهره‌های دو طرف حلقه» instead of «پیچ جداکننده». Summary row and data row follow.
Ch 65, `_65-l-bench.qmd:7`: «نیروی دو مکعب ۱۲ میلی‌متری ۸۵ نیوتن است و بعضی حلقه‌ها در چند میلی‌متر آخر با نیرویی به همین بزرگی به هم کشیده می‌شوند. در آهنربای کامل، دو بخش یکدیگر را با نیرویی تا ۶۱۴ نیوتن، وزن حدود ۶۳ کیلوگرم، می‌رانند. دست هیچ یک از این دو را مهار نمی‌کند.» Ch 26, `_26-g-forces.qmd`: write «نیروی **دفع** میان دو نیمه» once. Story file: "largest force between two parts 614 N, **repulsion**".

**W4 (WRONG)** `_66-h-outside.qmd`, «آتش: دو راهنما، دو جمله», data section «راهنماها», row fire of `tbl-ch66-first`. The chapter reports only ACR's general sentence ("must seriously be considered"). In its section **Fire** (p. 105) ACR says: if a fire in the magnet room cannot be contained and the fire department needs access, the emergency magnet off "**should be engaged**". So for fire the two guides nearly agree. ACR also asks to close **all** doors in a fire; the chapter knows only two states of the door.
Corrected: «برای آتشی در اتاق آهنربا که مهار نمی‌شود و آتش‌نشان باید وارد شود، هر دو راهنما خاموش کردن میدان پیش از ورود را می‌خواهند: راهنمای بریتانیا با «باید» [@mhra2026mri]، راهنمای آمریکا با «توصیه می‌شود» [@acr2026mrsafety]. برای امدادگر غربالگری‌نشده در حادثه‌های دیگر، راهنمای آمریکا می‌گوید این کار باید جدی بررسی شود. کارکنان [MR]{.ltr} دکمه را می‌زنند، پس از بیرون رفتن همه، نه آتش‌نشانی که اتاق را نمی‌شناسد. اگر آتش بیرون از اتاق آهنرباست، در این اتاق بسته و قفل می‌شود.» (The clause on who presses joins ACR's two sections; ACR names Level 1 and 2 MR personnel for the button.)
Table row: «خروج اضطراری همه، بستن درها پشت سر آخرین نفر، خبر به آتش‌نشانی».

**W5 (WRONG)** `_66-b-first.qmd`, after the table. Now: «و هر دو می‌گویند این حالت دلیل خاموش کردن میدان نیست». MHRA 4.4.2 does not say this; I searched the whole document. Only ACR does.
Corrected: «راهنمای آمریکا می‌افزاید که این حالت به‌طور معمول دلیل خاموش کردن میدان نیست، چون بیمار را می‌توان بیرون برد؛ پایین آمدن میدان ممکن است بیش از یک دقیقه طول بکشد و کوئنچ خطر خود را دارد [@acr2026mrsafety].»

**W6 (WRONG)** `_66-s-studio.qmd`, answers 3 and 7. Now: «خرابی آن‌ها با یک نگاه در آغاز هر نوبت دیده می‌شود، و با یک خرابی زمان وصل هنوز ۹۰ ثانیه است.» The worst single failure of پ+ت is the **defibrillator**, not the trolley: $55+30+15=100$ s, target missed. The task asks for the most harmful failure. And example 3 of the same chapter says that a defibrillator fails hidden, 0.3 a year: not visible at a glance.
Corrected, table row: «پ+ت | دفیبریلاتور ثابت کار نمی‌کند؛ دستگاه دیگر ۳۰ ثانیه دورتر است | 55 | 100». Answer 7: «هر دو وسیله ساده‌اند. نبودن برانکار با یک نگاه دیده می‌شود (۷۲ و ۹۰ ثانیه)؛ خرابی دفیبریلاتور نه، و با آن زمان وصل ۱۰۰ ثانیه است. پس این انتخاب فقط با وارسی دفیبریلاتور طبق دستور سازنده دفاع‌پذیر است.»

## MISLEADING

**M1 (safety)** `tbl-ch66-first`, row 1. «بیمار پاسخ نمی‌دهد» → start resuscitation, «چه غش باشد چه ایست قلبی». Compressions need both signs. Corrected sign: «بیمار پاسخ نمی‌دهد و نفس عادی ندارد»; third column: «بیرون از اتاق می‌توان با هر وسیله‌ای کمک کرد؛ برای بیماری که نفس عادی دارد هم بیرون بردن و خبر دادن درست است، ولی فشردن قفسه سینه نه».

**M2 (safety)** The chapter optimises the exit but never prints when somebody compresses the chest. From its own times: first sheet, possible from 28 s, a pause of 22 s, again from 157; new sheet, 28 to 30, pause of 22 s, then from 52. In the night plan the colleague is away for 30 s after the exit and Nilufar locks the door for 5 s: **nobody is assigned to compress**. The role card of «همکار» ends with «به اتاق برنگرد».
Add after `tbl-ch66-answer`: «این شبکه یک چیز را نشان نمی‌دهد: چه کسی و در کدام ثانیه‌ها قفسه سینه را می‌فشارد. در هر دو برگه، جابه‌جایی و بیرون رفتن ۲۲ ثانیه است و در این مدت فشردن دشوار است یا قطع می‌شود. راهنماهای احیا می‌خواهند وقفه تا حد ممکن کوتاه باشد. پس برگه واقعی باید برای هر لحظه نام این فرد را داشته باشد، هم در اتاق و هم در محل احیا. «زودتر بیرون» به تنهایی هدف نیست.» Studio data: «پس از بیرون رفتن، نیلوفر یا همکار بی‌درنگ احیا را ادامه می‌دهد؛ قفل کردن در و آوردن دفیبریلاتور نباید هر دو نفر را هم‌زمان از بیمار دور کند. ۵ ثانیه قفل کردن در این شبکه چنین وقفه‌ای است؛ آن را در برگه خود حل کنید.» Role card: «۴. بیرون برو و در محل احیا جای نفر قبلی را بگیر؛ به اتاق برنگرد.» Source to add: Resuscitation Council UK, 2025, adult basic life support.

**M3** The trolley is treated as always needed. On many machines the table itself is undocked and rolled out. Add after the main question: «تخت این دستگاه از آن جدا نمی‌شود. در دستگاهی با تخت جداشدنی، خود تخت بیرون می‌رود و شبکه دیگری دارد. راهنماها برانکار غیرآهنی را برای جایی می‌خواهند که تخت جدا نمی‌شود [@mhra2026mri; @acr2026mrsafety]؛ راهنمای بریتانیا درباره شوک دادن روی تخت جداشده هم احتیاط می‌خواهد.»

**M4** `tbl-ch66-random` and text. Own values for the new sheet:

| Factor | median | 5 to 95 % | up to 60 s |
|---|---|---|---|
| chapter, 0.7 / 1 / 1.8 | 62 | 53 to 73 | 36 % |
| triangular 0.7 / 1 / 1.3 | 53 | 48 to 58 | 99 % |
| lognormal, spread 0.3 | 56 | 45 to 73 | 67 % |
| lognormal, spread 0.5 | 62 | 42 to 95 | 45 % |
| 0.8 / 1 / 2.5 | 77 | 62 to 95 | 3 % |
| one common factor for all tasks | 59 | 43 to 83 | 52 % |

So 36 % says nothing about a real centre: 3 to 99 % with other plausible inputs. In every row the old sheet has a median of at least 157, about 2.7 to 3 times the new one: **that** is the conclusion. Corrected, replace «فقط در ۳۶ درصد اجراها …»: «این ۳۶ درصد به بازه ضریب‌ها وابسته است: با بازه‌های دیگری که آزمودیم از ۳ تا ۹۹ درصد می‌شود. نتیجه پایدار چیز دیگری است: در همه آن‌ها میانه برگه نخست بیش از دو و نیم برابر میانه برگه تازه است.» In the summary drop «میانه ۶۲» or add «با بازه‌ای که فرض کردیم».

**M5** Opening and data. 32 to 52 s and 41 s are best cases: rehearsed teams standing ready, 4 people and 11 to 25 people; in the second study the "outside" is the next room through automatic doors, and the end is «خروج ایمن یا نخستین شوک». An **unannounced** drill in an MRI trailer gives the other end: 45 s until the call was confirmed, patient inside the main building at 2 min 23 s, no compressions until 2 min 40 s, first shock at 6 min 37 s (Czekajlo and Dabrowska, Disaster Emerg Med J 2017; 2(3): 116-119, doi 10.5603/DEMJ.2017.0025, full text opened). It supports the 157 s and M2. Add: «در تمرینی اعلام‌نشده در یک دستگاه [MRI]{.ltr} درون تریلر، بیمار پس از ۲ دقیقه و ۲۳ ثانیه به ساختمان رسید و فشردن قفسه سینه تازه در ۲ دقیقه و ۴۰ ثانیه آغاز شد [@czekajlo2017insitu].» The assumed single durations have no published support; the text already calls them assumptions.

**M6** Accident of 2023, `_66-g-drill.qmd`. The report agrees with its source. Add the FDA record: «سازنده این حادثه را به سازمان غذا و داروی آمریکا گزارش کرد و علت را خطای کاربری نامید [@maude2023bed].» MAUDE 2183553-2023-00001 (key 16592842), event 23 February 2023; it names no hospital: date, bed and injured nurse agree, so write «گزارشی با همان تاریخ و همان شرح». The state authority Cal/OSHA fined the hospital 18,000 dollars for the door (KTVU; Palo Alto Daily Post, both opened). Its file of 327 pages is known to me only from search summaries of a trade podcast; the pages refused reading. They say that the technologist was unsure whether they were allowed to quench. Do not print this without the file. Last sentence: «همان خرابی نهفته» goes too far, because the source does not say why the alarm was silent. Corrected: «این که هشدار چرا به صدا درنیامد در گزارش نیامده است؛ ولی آزمون سالانه درست برای آشکار کردن چنین چیزی است.»

**M7** `_66-g-drill.qmd`: «۲۸ درصد کارکنان». It is 28 % of 29 persons who answered, of 48. Corrected: «۲۸ درصد از ۲۹ نفری که به پرسش‌نامه پاسخ دادند». «۷۱ به ۴۱»: add «یا نخستین شوک» instead of «وصل دفیبریلاتور».

**M8** `_66-h-outside.qmd`: MHRA «هر دو … به سازمان ملی گزارش شوند». MHRA 5.8: all are recorded and investigated; the national learning system is voluntary; equipment incidents "should" go to MHRA, near misses "may". Corrected: «راهنمای بریتانیا می‌خواهد حادثه و شبه‌حادثه هر دو ثبت و بررسی شوند، و حادثه‌های مربوط به دستگاه به سازمان ملی هم گزارش شود [@mhra2026mri].»

**M9 (safety)** Locks. The chapter says «قفل» about a dozen times and never that nobody may be locked in. ACR p. 22: the door of Zone IV must be openable from inside. Add to the new sheet: «پیش از قفل کردن، نیلوفر می‌بیند که هیچ‌کس در اتاق نمانده است؛ در باید همیشه از درون باز شود [@acr2026mrsafety].»

**M10 (safety)** `tbl-ch66-first`, row fog: «خروج اضطراری همه» without the surrounding area. Corrected: «خروج اضطراری همه از اتاق و فضای اطراف آن، بی‌درنگ» (as 65 and MHRA).

## UNCLEAR

**U1** Power failure. Say what the backup does: «برق پشتیبان، اگر باشد، چیزی را نگه می‌دارد که به آن وصل کرده‌اند: شاید رایانه، شاید پایش و چراغ. میدان به آن نیاز ندارد. اگر اکسیژن‌سنج یا هواکش بی‌برق است، پایشی وجود ندارد.» Also: the table may stop high; MHRA asks for MR Conditional steps, and for a plan to restart chiller and compressor.

**U2** `tbl-ch66-stops`: «تخت گیر می‌کند» can mean that the table does not move. ACR: something is caught. Corrected: «چیزی یا کسی میان تخت گیر می‌کند».

**U3** Lesson f: 13 s is for the horizontal jet; ch 65 gives 10 s for a jet downwards. Add: «با روزنه رو به پایین، ۱۰ ثانیه».

**U4** Threshold: add that pressing does not remove the risk of the pinned person: «این حساب فرض می‌کند که زدن دکمه به فرد گیرافتاده کمک می‌کند.»

## WISH

- **V1** A real case in which the button worked, the best missing example for lesson b: January 2010, a wheelchair pinned a technologist against the magnet, the second pressed the button, the pinned person was freed unhurt; in the confusion the patient slid from the table and broke a leg, found the next day (FDA MAUDE 8030405-2010-00004, key 1604473, opened). It also shows why somebody must stay responsible for the patient.
- **V2** The death of July 2025 near New York: manufacturer's report MAUDE 3002808157-2025-00019 (opened) beside `bbc2025mri`. It says only that the log shows no malfunction. Do not print a duration or a statement about the button.
- **V3** Sealed magnets without a vent pipe: one sentence that the row on fog does not fit them and that the field danger stays (ACR p. 104, MHRA 4.5.7).
- **V4** MHRA 4.4.1 asks for **more than one** contactable person for emergency access: cite it in example 2, it is exactly its lesson.
- **V5** Failure of the room door is an emergency of its own in MHRA (4.4.7) and is missing here.

## References

| Key | Result |
|---|---|
| mhra2026mri, acr2026mrsafety | sections read in full; W2, W4, W5, M8; all other uses right |
| muehling2006codeblue | abstract right: 30 runs, 3 teams, four persons, 32 to 52 s |
| cronin2021evacuation | full text; M5, M7 |
| arriaga2013checklists, elshafy2018closedloop, anderson2019training, chan2008delayed | abstracts right: every number confirmed |
| ktvu2023redwood | right; M6 |

New: `czekajlo2017insitu`, `maude2023bed`, optional `maude2010wheelchair`, and the Resuscitation Council UK basic life support page 2025 (www.resus.org.uk). MAUDE link form: `https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=16592842` (form from memory; I read the records through api.fda.gov).

## Not checked

- AHA 2025 part 10 (403) and ERC 2025 special circumstances (closed): whether they have a sentence on MRI.
- Cal/OSHA file and the state's statement on the 2023 accident: not found in the open.
- Force along the tunnel cut (1500 N): rough dipole sum that leaves out the cubes on the cut; use only the sign.
- Iranian rules. Page images only as an overview; figures checked in their source files.
