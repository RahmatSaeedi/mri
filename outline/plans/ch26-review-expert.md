# Chapter 26, review by the subject expert (Halbach magnets for low-field MRI)

**Counts: WRONG 4, MISLEADING 7, UNCLEAR 3, WISH 4. Published values that must change: the paper and built homogeneity (W1),
`bench_magnet_halves_force` (W2), `bench_magnet_warmest` (W3), and the example column of `field_map.csv` (W1).**

Method: own scripts in `_render/review-ch26-expert/` (`h.py` model; `a.py`, `aniso.py`, `aniso2.py`, `reopt.py`, `last.py` reaction;
`b.py`, `b2.py` errors; `c.py`, `d.py` forces, stray field, inside of a cube; `small.py`). Only the ring table was taken from the
chapter. Cubes: dipoles, then point charges on the pole faces, then closed-form faces for the inside of a cube.

## 1. The magnet, calculated again

| Quantity | Chapter | My route |
|---|---|---|
| Cubes, mass | 3126, 40.5 kg | 3126, 40.51 kg |
| Dipoles: field, 20 cm sphere | 50.90 mT, 321 ppm | 50.90 mT, 314 ppm (1500 points) |
| Real cubes | 312 ppm | 305 ppm |
| With recoil 1.05 **in every direction** | 50.00 mT, 270 ppm | 50.00 mT, 269 to 273 ppm |
| With recoil 1.05 along, **1.15 across** | not calculated | 49.95 mT, **6170 ppm** (W1) |
| Spheres 10 / 15 / 22 / 24 cm | 3 / 15 / 1050 / 3800 | 2 / 15 / 1070 / 3870 |
| 25 equal rings; all cubes parallel | 63.5 mT, 45 800 ppm; 7.8 mT | 63.53 mT, 45 400 ppm; 7.83 mT |
| Two rings, sphere 0.3R | 37 000 ppm | 36 800 ppm |
| Reverse field at cube centres | 0.24 to 0.46 | 0.237 to 0.461; worst: rings at ±110 mm, inner layer, top and bottom on the B0 axis |
| Table of cube against dipole; table of segments | - | all entries the same |
| Common turn 0.1 / 0.5 / 0.95 degree | 1950 / 9200 / 17 500 | 1960 / 9290 / 17 580 |
| All errors, turn 0 / 0.1 / 0.2 / 0.4 / 0.95 (median) | 1830 / 2790 / 4450 / 7990 / 17 900 | 1900 / 2750 / 4410 / 8030 / 18 050 (300 magnets) |
| 5 to 95 % at 0.1 degree | 2180 to 3650 | 2180 to 3790 |
| One cube: largest torque | 0.26 N m | 0.29 N m (dipole estimate, all rings) |
| Two cubes in contact, 12 / 25 / 50 mm | 85 / 369 / 1475 N | 85.0 / 368.8 / 1475.3 N, also all gaps |
| Last ring; 12 against 13 rings | 480; 500 N | 477; 503 N |
| 0.5 mT and 0.9 mT, all directions | 0.66 and 0.60 m | 0.66 and 0.59 m, 20 degrees off the bore axis |
| Top 1 K warmer; one end 1 K warmer | 570; 400 ppm | 568; 399 ppm |

**Fit.** The cubes fit. Smallest distance of two centres 18.49 mm, diagonal of a cube 16.97 mm: at least 1.5 mm of wall between corners
in the worst position. Inner corners stand 4.5 mm outside the 150 mm bore radius. The steps 248, 65.8, 63.6, 50.9, 50.0 mT are right.

**The common turn is right in kind.** The torque has the same sign over a whole quadrant and changes sign four times per turn, the
same in every ring I printed (0, 6, 12). It does not turn "every cube to the same side of the room": «در جهت گشتاورشان» is correct. If the turn is
proportional to the torque (largest 0.1 degree) instead of equal, 0.1 degree gives 1110 ppm, not 1950. For loose pockets
the assumption matters little: leaving out cubes with torque below 0.05 N m gives 16 500 instead of 17 600.

## 2. Findings

**W1 (WRONG)** `_26-e` (recoil 1.05), `_26-f` («سه وارسی»), `_26-i` (answer), `_26-z` (data, sheet), handover, `field_map.csv`.
Now: «تراوایی بازگشت ۱٫۰۵، یکسان در همه راستاها», «با تراوایی بازگشت ۱٫۰۲ یا ۱٫۰۸ … انحراف کمتر از ۳۰۰ ppm است».
Problem: sintered NdFeB is softer ACROSS its magnetization. Bahrdt, «Permanent magnets including undulators and wigglers»
(arXiv 1103.1573, opened) gives 1.04 to 1.06 along and **1.17 across**; the abstract of Katter 2005 (IEEE Trans. Magn. 41, 3853; seen only through a search
summary) gives 1.12 to 1.17. The size also follows from remanence over anisotropy field, about 1.35/8 = 0.17 (8 T from memory). The transverse field of the
neighbours therefore tilts the magnetization inside a cube that has not moved, by up to 0.6 degree (median 0.3) more than the
chapter's model, **with the same sign as the torque in every cube**. It is a second common turn.

| Recoil across | Design (ppm) | Built, common turn 0.1 degree, median (5 to 95 %) | Loose pockets |
|---|---|---|---|
| 1.05 (chapter) | 270 | 2750 (2180 to 3790) | 18 050 |
| 1.12 | 4390 | 6770 (6160 to 7600) | - |
| 1.15 | 6170 | 8560 (7900 to 9490) | 24 000 |
| 1.17 | 7340 | 9760 (9090 to 10 620) | 25 300 |

The check with 1.02 and 1.08 could not find this: it changes both directions together, and that hardly changes the shape of the field. New ring radii do
not repair it: my linear program stayed above 5500 ppm, because the tilt varies around the ring, not along the bore.
**It is repairable in the design:** if each pocket is turned back by its calculated tilt, I get 285 ppm on paper. Zanovello et al. propose
the same for the mechanical turn («milling the magnet pockets at a slight angle in the opposite direction»). With pockets corrected for 1.15,
the built magnet has 2820 ppm (2140 to 3840) if the material has 1.15, but 3890 (3290 to 4900) if it has 1.17 and 1850 (1140 to 2990) if 1.12.
So the headline can stay near 2800 only with corrected pockets, and the interval must be wider.
Proposal: the companion uses 1.05 along and 1.15 across; the pocket angles are published; Ch 27 gets the new map.
Corrected, ready to paste (`_26-f`, in place of the second check): «وارسی دوم مشکلی را نشان داد. تراوایی بازگشت آهنربای نئودیمیم در راستای مغناطش حدود ۱٫۰۵ است، ولی عمود بر آن ۱٫۱۲ تا ۱٫۱۷. میدان عرضی همسایه‌ها مغناطش را درون مکعب کمی کج می‌کند، حتی اگر خود مکعب نچرخد. با مقدار ۱٫۱۵ انحراف همین طرح از ۲۷۰ به حدود ۶۲۰۰ ppm می‌رسد. تغییر شعاع حلقه‌ها آن را جبران نمی‌کند. ولی این کجی را می‌توان پیش از ساخت حساب کرد و جای هر مکعب را به همان اندازه، حداکثر حدود ۰٫۶ درجه، در جهت مخالف چرخاند. آن‌گاه انحراف روی کاغذ دوباره نزدیک ۲۸۰ ppm است.»
Answer (`_26-i`, summary), after a new run: «**حدود ۲۸۰۰ ppm، اگر زاویه جای مکعب‌ها برای کجی مغناطش اصلاح شده باشد و هر مکعب تا ۰٫۱ درجه ثابت بماند. بسته به تراوایی عرضی واقعی، میانه میان ۱۹۰۰ و ۳۹۰۰ ppm جابه‌جا می‌شود. بدون آن اصلاح، حدود ۸۶۰۰ ppm.**»

**W2 (WRONG, SAFETY)** `_26-g` and answer 2 of its self-test. Now: «حلقه‌ها یکدیگر را در امتداد تونل دفع می‌کنند», «دو نیمه آهنربا با نیروی ۵۰۰ نیوتن از هم دور می‌شوند. پیچ‌های سراسری باید این نیرو را … تحمل کنند».
Problem: not all of them. Rings 7 and 8 from the middle (154 and 176 mm) have very different radii and **attract** each other with 91 N. When the
magnet is built from one end, two rings are pushed away at first and **pulled in over the last millimetres**: the ring at −154 mm
(+17 N at 50 mm extra, +7 N at 20 mm, −44 N at 5 mm, −86 N in place) and the ring at +176 mm (−32 N in place). A person who expects
repulsion has fingers in that gap. The middle is also not the worst cut: between rings 9 and 10 the two parts repel with **615 N**
(587 N between 10 and 11, 579 N between 4 and 5). And repulsion is unstable sideways: a last ring 2 mm off centre is pushed further off with 82 N.
Corrected: «بیشتر حلقه‌ها یکدیگر را در امتداد تونل دفع می‌کنند، ولی نه همه. وقتی حلقه آخر به محل خود می‌رسد، ۴۸۰ نیوتن آن را به بیرون می‌راند؛ در فاصله اضافی ۲۰ میلی‌متر ۱۳۰ نیوتن و در ۸۰ میلی‌متر ۲۱ نیوتن. دو حلقه همسایه با شعاع‌های بسیار متفاوت، در ۱۵۴ و ۱۷۶ میلی‌متری مرکز، یکدیگر را با ۹۱ نیوتن جذب می‌کنند. هنگام سوار کردن، نیروی چنین حلقه‌ای در چند میلی‌متر آخر از دفع به جذب تبدیل می‌شود و شکاف ناگهان بسته می‌شود. دفع نیز در پهلو ناپایدار است: حلقه‌ای که ۲ میلی‌متر از محور دور باشد با ۸۲ نیوتن دورتر رانده می‌شود. اگر آهنربا را از میان هر دو حلقه‌ای جدا کنیم، نیروی میان دو بخش به ۶۲۰ نیوتن هم می‌رسد. این عدد فقط نیروی مغناطیسی طرح کامل است؛ نیروی مجاز پیچ‌ها و قاب را باید مهندس سازه با ضریب اطمینان تعیین کند.»
Bullet: «نیروی میان حلقه‌ها نباید در هیچ لحظه‌ای، چه در جهت دفع و چه در جهت جذب، رها شود.» Self-test 2: «بیشتر آن‌ها در امتداد تونل از هم دور می‌شوند؛ ولی جفت‌هایی که یکدیگر را جذب می‌کنند به هم می‌چسبند. هیچ حرکتی را نباید قطعی دانست.» Publish the largest cut (615 N) beside the 503 N.

**W3 (WRONG)** `_26-b`: «حد کار را به سمت امن گرد می‌کنیم: هیچ مرحله … گرم‌تر از ۱۱۰ درجه نباشد»; sheet, `bench_magnet_warmest`.
Problem: the criterion uses the field at the CENTRE of the worst cube (0.461). Inside that cube the reverse field has median 0.455, but 10 % of
the volume is above 0.60 and the largest value is 0.65. At 110 °C, 13.5 % of the volume of that cube is above 0.9 of the least coercivity and 1.9 % above the coercivity
itself; at 119 °C 14 %. The factor 0.8 is said to cover the corners; it does not. Here a loss of a few tenths of a per cent in some cubes is already
as large as the assumed strength error (0.5 % gives 800 ppm). At 80 °C the largest value is 0.76 of the coercivity.
Corrected: «معیار ۰٫۸ برای میدان مرکز مکعب نوشته شده است. نزدیک وجه‌ها میدان وارونه تا ۰٫۶۵ برابر $B_r/\mu_0$ می‌رسد. در ۱۱۰ درجه، بیش از یک‌دهم حجم بدترین مکعب از ۰٫۹ وادارندگی می‌گذرد و ممکن است بخشی از مغناطش خود را از دست بدهد. در ۸۰ درجه، این نسبت در هیچ نقطه‌ای از ۰٫۸ بیشتر نیست. پس گروه حد ۸۰ درجه را برای همه مرحله‌های ساخت، انبار و حمل می‌گذارد.» For N48 the conclusion becomes stronger: at 80 °C 30 % of the worst cube is above the coercivity.

**W4 (WRONG about the source)** opening scene and `_26-i`: «محاسبه آن‌ها ۲۶۶ ppm می‌داد»; «چرخش ۰٫۸ تا ۱٫۲ درجه در محاسبه ۱۴٬۷۰۰ تا ۲۳٬۲۰۰ ppm می‌دهد».
In the paper (arXiv 2509.11762, table I and section V) 266 ppm is the ideal dipole model only; the same design with a nonlinear material curve gives 1720 (dipoles)
or 2165 ppm (finite elements). The values 14 670 and 23 200 are cumulative: two kinds of cube with different material curves had already raised 1720 to 6960, and
measured ring positions gave 6520, before any turn. Their model also projects the field on the magnetization axis, so it leaves out the transverse effect of W1; part of
their fitted 1.2 degree may be that effect (my inference). Their orientations came from an optimization, not from the Halbach rule.
Corrected (opening): «محاسبه ساده آن‌ها ۲۶۶ ppm می‌داد و محاسبه کامل‌ترشان حدود ۲۰۰۰.»
(`_26-i`): «در آهنربای آن‌ها، تفاوت دو نوع قطعه و جای واقعی حلقه‌ها انحراف محاسبه‌شده را به ۶۵۰۰ ppm رسانده بود. با افزودن چرخش ۰٫۸ تا ۱٫۲ درجه در جهت گشتاور، محاسبه ۱۴٬۷۰۰ تا ۲۳٬۲۰۰ ppm می‌دهد و میدان‌سنج ۲۴٬۶۰۰ نشان داد. زاویه را اندازه نگرفتند؛ آن را از لقی ممکن برآورد کردند.»

**M1 (MISLEADING)** `_26-i`, «نیم درصد برای قدرت مکعب عددی واقعی است», angle 0.2 degree.
0.59 and 0.26 % are the source's values (20 and 10 samples), correct. But another published measurement (arXiv 2103.13691, table II, opened) finds 0.3 to 1.6 % for
strength and up to 1.0 degree for the direction of magnetization inside commercial cubes. A cube pressed perfectly to two walls keeps that angle error. With 1 % and 0.7 degree about both
transverse axes, common turn 0.1: **3510 ppm (2610 to 4560)**. Two delivered batches that differ by 0.5 %, one in each half of the magnet, give 3400 ppm
alone; the data sheet allows ±2.2 % between batches (1.32 to 1.38 T).
Add: «این پراکندگی درون یک محموله است. زاویه مغناطش درون خود مکعب نیز خطا دارد و فشردن مکعب به دیواره آن را اصلاح نمی‌کند؛ در مکعب‌های تجاری تا حدود یک درجه اندازه گرفته‌اند. اگر دو محموله فقط نیم درصد تفاوت داشته باشند و هر کدام در یک نیمه آهنربا نصب شود، همین به تنهایی ۳۴۰۰ ppm می‌سازد. پس مکعب‌های محموله‌ها را باید میان همه حلقه‌ها پخش کرد.»

**M2 (MISLEADING)** `_26-i` table of errors: only the axial place of a ring is given. A ring 0.2 mm off centre in the two other directions gives a median of
1690 ppm, more than the axial error (1450). Add the row «جای کل حلقه، عمود بر تونل، ۰٫۲ میلی‌متر در هر راستا | 1690 | 2820» and include it in the sum.

**M3 (MISLEADING)** «در ۹۰ درصد آهنرباهای شبیه‌سازی‌شده میان ۲۲۰۰ و ۳۷۰۰»: this is the scatter for one set of assumed errors, not the uncertainty of
the answer. Other plausible values move the median from about 1900 (material, W1) to 5500 (1 %, 0.7 degree, turn 0.2 degree, ring 0.2 mm in all directions). No published
magnet in the chapter's table is below 4700. Add after the bold answer: «این بازه فقط پراکندگی تصادفی را نشان می‌دهد. اگر فرض‌های ما درباره دقت ساخت نادرست باشند، خود میانه جابه‌جا می‌شود؛ با فرض‌های بدبینانه‌تر ولی ممکن به ۵۵۰۰ ppm می‌رسد.»

**M4 (MISLEADING)** summary: «پس شیم بخشی از دستگاه است و جای آن در تونل حفظ می‌شود»; `_26-i`: «شیم‌بندی در عمل انحراف را پنج تا بیست برابر کم کرده است».
(a) The shims need not stand in the bore. In the three magnets of the chapter's own source the trays are OUTSIDE the main array, and the authors give the reason: more space for gradient
coils and RF shield in the bore (arXiv 2608.22351, section 2.2). That is Zohreh's question. (b) Of the four shimmed magnets in the table only one (888) is clearly
below 1600; 1602, 1812 and 2400 are not. Corrected: «پس شیم بخشی از دستگاه است. جای آن می‌تواند درون تونل یا بیرون آهنربا باشد؛ در سه آهنربای منتشرشده، شیم را بیرون گذاشته‌اند تا فضای تونل برای سیم‌پیچ گرادیان بماند.»
and «شیم‌بندی انحراف را پنج تا بیست برابر کم کرده است، ولی از چهار آهنربای شیم‌شده این جدول فقط یکی به روشنی به کمتر از ۱۶۰۰ ppm رسیده است.»

**M5 (MISLEADING)** `_26-i`: «این خبر خوبی برای شیم‌بندی است». From the example column: removing order 1 leaves 2430 ppm, orders 1 and 2 leave **1450**, orders 1 to 3 leave 1120. The demand of 1600 is met by
the first two orders with almost no margin. Add: «با حذف کامل مرتبه‌های ۱ و ۲، حدود ۱۴۵۰ ppm می‌ماند: کمتر از ۱۶۰۰، ولی با حاشیه‌ای کوچک.» (Repeat after W1.)

**M6 (MISLEADING, SAFETY)** `_26-g`: transport by air is absent, although lesson b says «انبار یا حمل». US rule 49 CFR 173.21(d) (opened) forbids by
air a package with more than 0.00525 gauss at 4.5 m. My numbers: all cubes parallel give 0.12 gauss at 4.6 m, 23 times the limit; the finished magnet 0.0004 gauss. The maker's
page also names children who swallow magnets. Add a bullet: «**حمل هوایی قاعده جداگانه دارد.** میدان جعبه‌ای پر از مکعب‌های هم‌جهت در ۴٫۶ متری به ۲۳ برابر حد یک مقررات آمریکایی می‌رسد. بسته‌بندی و اعلام آن کار فرستنده آموزش‌دیده است و قاعده شرکت حمل باید پیش از سفارش پرسیده شود. آهنرباهای کوچک را باید دور از دسترس کودکان نگه داشت.»
The rest of the safety text is good: it says that it is no procedure, puts training first, and keeps implants out of the workshop and store. One caption promises too much:
«در آرایش هالباخ ناحیه خطر به نیم متری اطراف دستگاه محدود می‌شود» → «برای آهنربای کامل، در محاسبه و بدون آهن در اطراف، خط ۰٫۹ میلی‌تسلا تا ۰٫۶۰ متری مرکز می‌رسد. برای آهنربای نیمه‌تمام این شکل درست نیست.»

**M7 (MISLEADING)** `_26-h`: «آهنربای ساماریم‌کبالت به دما بسیار کم‌تر حساس است؛ … ۰٫۰۱۵ درصد بر درجه». The source used a special low-coefficient grade (Sm2Co17-22LTC). Ordinary grades have about −0.03 % per degree (old chapter, and my memory).
Corrected: «در یک دستگاه ۵۵ میلی‌تسلا رده ویژه‌ای با ضریب ۰٫۰۱۵ درصد بر درجه به کار رفت؛ در رده‌های معمولی این ضریب حدود دو برابر است، ولی باز هم کوچک‌تر از نئودیمیم.»

**U1 (UNCLEAR)** Field on the sheet «50.0». The remanence of a batch may be 1.32 to 1.38 T, so the centre field is 48.9 to 51.1 mT and the frequency 2.08 to 2.18 MHz. Ch 32 and 36 need that range. Add to the sheet: «میدان مرکز: 50.0، با رواداری محموله ±1.1».

**U2 (UNCLEAR)** Is a bore of 0.30 m enough? For a 20 cm sphere, yes, but tightly. My rough radial budget: 150 mm; gradient coil with former 10 to 12; shield tube with insulation 3 to 5; gap to the RF coil 10 to 15; coil and former 5: free radius about
113 to 122 mm, against 100 for the sphere. Shim trays in the bore (10 to 15 mm) use up almost all of the rest, and an actively shielded gradient coil has no place. The chapter should say so: «تونل ۳۰ سانتی‌متری برای سیم‌پیچ گرادیان بدون پوشش فعال، لوله سپر، سیم‌پیچ RF و کره ۲۰ سانتی‌متری کافی است، ولی اگر شیم هم درون تونل باشد تقریباً جایی نمی‌ماند.»
«تونل ۳ سانتی‌متر گشادتر» than Leiden: the paper calls 27 cm the clear bore and puts shims and gradients inside the magnet's bore; it does not say which of them is already subtracted. For Ch 8 (closed): its aluminium tube «برای دستگاه رومیزی» has radius 15 cm, exactly the bore wall. As an RF shield inside the gradient coil it cannot have that radius; the coordinator should decide.

**U3 (UNCLEAR)** `_26-i`: pressing with a «پیچ پلاستیکی». A torque of 0.26 N m needs about 22 N at 12 mm, for years, and plastics creep. 0.1 degree is 0.02 mm, less than the usual size tolerance of a cube (±0.05 mm, quoted by Zanovello). State it: «اینکه پیچ پلاستیکی و چسب این زاویه را سال‌ها نگه دارند فرض است و باید روی یک حلقه آزمایشی اندازه گرفته شود.»

**H1 (WISH)** Products at the end of 2026: MGNTQv0 (Multiwave), FDA K260616, November 2026: 0.048 T permanent magnet, opening 29 cm, magnet 140 kg, system 258 kg (510(k) summary, opened). It is the closest product to the bench machine; its file does not say "Halbach". Add a row to the table.
**H2 (WISH)** The old chapter's column of yoked clinical magnets of 0.2 to 0.4 T has disappeared. One sentence in `_26-j` is enough: «آهنرباهای یوغ‌دار دائمی ۰٫۲ تا ۰٫۴ تسلا سال‌هاست در بیمارستان‌ها برای تصویربرداری باز به کار می‌روند.» (from the old text and memory; needs a source).
**H3 (WISH)** The Arnold catalogue contradicts itself: the data pages give what the chapter prints (N48: 955 kA/m, −0.75 %/K; N45H: −0.605), the summary table gives N48 875 kA/m, −0.618 and N45H −0.572. Say «از برگه هر رده».
**H4 (WISH)** Handover, still missing by name: ring positions, radii and cube numbers (now only in `magnet.py`), least corner radius (154.5 mm), recoil along and across, pocket angles, largest force between two parts, tolerance of the centre field, extra ppm per kelvin of temperature difference, moment with all cubes parallel. Ch 28, 29 and 59 need them.

## 3. What later chapters receive

- `field_map.csv` agrees with the ring table (design column within 0.5 µT), 515 grid and 400 surface points, 272 and 2789 ppm on the surface; the grid alone shows only 2450 ppm, so Ch 27 must use the surface points. The order table is reproduced (1260, 1823, 602, 472). All of it must be made again after W1.
- Ch 20: mass, 0.5 mT line and the «اعلام شود» for 0.9 mT are met. The 1600 ppm demand is correctly left to Ch 27. Ch 7: 1.2 kW agrees. Ch 32: ratio 130 to 241 agrees. Ch 55, 65: 2.129 MHz, −2555 Hz/K are right.

## 4. Sources opened

Agree with the text: O'Reilly 2021 (23 rings, N48, 27 cm, 75 kg, 13 000 to 2400 ppm, 800 Hz per hour, 160 Hz in 12 min); Liu 2021 (29 x 70 cm, 88 and 750 kg, 0.95 T); Guallart-Naval 2025 (46 mT, 4700 ppm, no shims);
Kulikov 2026 (abstract and method); Yuen 2022 (abstract); O'Reilly 2022 (abstract, 327 ms); Cooley 2021 (abstract: 80 mT, 122 kg); Siemens; supermagnete; directive 2013/35/EU (0.5 and 3 mT, sources above 100 mT); Arnold (H3). Not as the text says: Zanovello 2025 (W4).

## 5. Not checked

Blümler 2023 could not be opened (only an error page), so «ده سانتی‌متر مکعب» is not confirmed. Bore of the Boston magnet (35 cm), Swoop V2 sheet and the LUMC program: not opened. Katter 2005: only a search summary. IEC 60601-2-33: 0.9 mT only as
quoted in Ch 20. The IATA text itself was not read. Sorting (1100 to 470 ppm) and the energy checks were not repeated. Frame heat capacity, 12 W/K and 75 kg are assumptions; the arithmetic (4470 s, 12 min) is right. I did not read every print page: only two contact sheets.
