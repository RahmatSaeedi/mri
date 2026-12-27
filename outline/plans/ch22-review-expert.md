# Chapter 22, review by the subject expert (superconducting MRI magnets)

**Counts: WRONG 3, MISLEADING 5, UNCLEAR 1, WISH 3. Published values that must change: none.**

Method: own scripts in `_render/review-ch22-expert/` (`calc.py`, `calc2.py`, `calc3.py`, `calc4.py`, `lp.py`). The only input is
the coil table (dimensions to 0.01 mm from `d_design.txt`). Field: direct Biot–Savart integral over the angle, with the length
integrated exactly and Gauss points in the radius. No elliptic integrals and none of the chapter's code. The linear program
was written again with a zonal series inside and a multipole series outside.

## 1. The magnet, calculated again

| Quantity | Chapter / handover | My route |
|---|---|---|
| Centre field; main, shield (T) | 3.000; 3.937, −0.937 | 2.99998; 3.9370, −0.9370 |
| Homogeneity 45 cm (ppm p-p) | 9.30 (dimensions to 0.001 mm) | 9.78 (dimensions to 0.01 mm; the chapter's program gives 9.79 for these) |
| 40 / 50 cm (ppm) | 3.30 / 31.4 | 3.71 / 31.4 (same rounding effect) |
| Z8, Z10, Z12, Z14 (ppm) | 6.00, −13.01, −0.65, 1.56 | 6.01, −13.01, −0.65, 1.56 |
| Energy, inductance | 11.06 MJ, 88.45 H | 11.056 MJ (virial integral of my field), 88.45 H |
| Energy in bore / windings / 60–95 cm / rest (MJ) | 3.85 / 2.31 / 3.21 / 1.69 | 3.85 / 2.31 / 3.22 / 1.67 |
| Peak field, end coil / shield (T) | 5.119 / 2.755 | 5.120 / 2.755, same places |
| 0.5 mT, axis / middle plane (m) | 4.71 / 2.742 | 4.710 / 2.742 |
| 0.9 mT, axis / middle plane (m) | 4.161 / 2.558 | 4.161 / 2.558 |
| Main coils alone at 3 T: 0.5 mT; 0.9 mT (m) | 12.60, 9.94; 10.37, 8.16 | the same |
| Moments, main / shield (MA m²) | 6.512 / −6.417 | 6.512 / −6.417 |
| Conductor length and mass | 76.00 km, 3143 kg | 75.996 km, 3143 kg |
| Mean hoop stress, four coils (MPa) | 50.8, 44.5, 31.6, 72.8; metal 79.8 | 50.8, 44.5, 31.6, 72.8; metal 79.8 |
| Axial force, four coils (MN, + = outwards) | −0.086, −0.421, −3.905, +1.080 | the same, signs too |
| Ic, load line, meeting point, sharing temperature | 1514 A, 0.672, 744 A / 7.62 T, 6.04 K | 1513 A, 0.672, 744 A / 7.62 T, 6.04 K |
| Charging at 10 V | 4420 s | 4422 s |
| Random errors 0.05 / 0.2 / 0.5 mm, median (95 %) | 94 (194) / 354 (751) / 882 (1873) | 94 (194) / 355 (761) / 876 (1865) |
| Least conductor volume, step 1 (m³) | 0.3940 | 0.3940; the same four groups appear |

Also correct: the solenoid table, all formulas and derivations (solenoid series, sum over loops, 2N−1 terms, dipole
condition, 1/r⁵, virial theorem, finite element functional and the signs of `eq-ch22-psi`), the three worked examples, and the
exercise answers except W1 below and the point named in section 5.

## 2. Is the design plausible? Yes

Cosmus and Parizh, "Advances in Whole-Body MRI Magnets", IEEE Trans. Appl. Supercond. 21(3), 2104–2109 (2011), Table I
(preprint: https://snf.ieeecsc.org/files/ieeecsc/slides/ST196.pdf) gives typical values for 3 T directly:

| | Typical 3 T | This design |
|---|---|---|
| Stored energy (MJ) | 10–15 | 11.1 |
| Current × length (kA km) | 35–60 | 38 |
| Length; outer diameter (cm) | 160–180; 190–210 | 180; 190 + about 20 = 210 |
| 0.5 mT line, axis × radius (m) | 5 × 3 | 4.7 × 2.7 |
| Whole magnet (t) | 5–10 | 4.7 cold, plus cryostat |

Copper: the same paper gives 80–90 % of the conductor; here 89 %. Current density: 95 A/mm² against 100–150 in the
parametric study of Parizh 2017 and 94 in Majoros 2022. Hoop stress: 50–100 MPa typical, 80 here. Load line: Parizh 2017 speaks
of about 70 % of critical current; 67 % here.

## 3. Findings

**W1 (WRONG)** `_22-z-closing.qmd:143`. Now: «شعاع آن بزرگ‌تر است و سیم‌پیچ نازک است؛ لایه‌های خارجی آن در میدان مخالف قرار ندارند.»
Problem: the outer layers of the shielding coil do lie in a reversed field. Bz goes from −2.7 T on the inner surface to +0.9 T on the
outer one; the mean over the length changes sign at r = 0.942 m, so the outer quarter of the layers is pushed inwards (−70 MPa in the
last layer). What differs is the share: in main coil 3 about half of the layers are reversed.
How I know: `calc4.py`. Corrected, ready to paste:
«شعاع آن بزرگ‌تر است. همچنین فقط حدود یک‌چهارم لایه‌هایش، در سمت خارج، در میدان مخالف قرار دارند؛ در سیم‌پیچ اصلی ۳ این سهم حدود نصف است و نیروی رو به داخل آن لایه‌ها میانگین را بسیار کم می‌کند.»

**W2 (WRONG)** `_22-d-optimize.qmd:63` (caption) and `:65`. Now: «در ۱۴۰ سانتی‌متر، با همین شعاع‌ها و همین $J$، انحراف به ۳۰ ppm می‌رسد.» and
«… سپس یکنواختی نیز از دست می‌رود».
Problem: the 30 ppm is a limit of *four pairs of rectangular coils*, not of the length, the radii and J. My linear program with
free cells (radii 0.50–0.66 and 0.90–0.95 m, same J, same stray limit) reaches ±2.8 ppm at 140 cm. With a limit of ±4 ppm it needs
64 kA km instead of 38, and coils with reversed current. The next source in the same paragraph (Majoros 2022, windings 1.367 m) also reports
10 ppm. Parizh 2017 says the same in words: ultra-short magnets may need more than eight coils. The true price of shortness is conductor, peak field and
complexity. Corrected, ready to paste:

- Caption: «با کوتاه شدن سیم‌پیچ‌ها از ۱۶۰ به ۱۴۰ سانتی‌متر، نخست بیشینه میدان روی رسانا بالا می‌رود و سپس چهار جفت سیم‌پیچ دیگر برای یکنواختی ۱۰ ppm کافی نیست.»
- Text: «در ۱۴۰ سانتی‌متر، چهار جفت سیم‌پیچ مستطیلی با همین $J$ به انحرافی کمتر از حدود ۳۰ ppm نمی‌رسد. اگر تعداد سیم‌پیچ‌ها آزاد باشد، هنوز می‌توان به ۱۰ ppm رسید، ولی سیم بسیار بیشتر و سیم‌پیچ‌هایی با جریان مخالف در شعاع داخلی لازم می‌شود.»
- For the published design add its conductor, because it is not NbTi: «در یک طرح منتشرشده ۳ تسلا با سیم [MgB₂]{.ltr} و سیم‌پیچ‌هایی به طول ۱٫۳۷ متر نیز …».

**W3 (WRONG)** `_22-i-tolerance.qmd:7`. Now: «بخش بزرگی از این تغییر در همه کره یکسان است و فقط میدان مرکز را عوض می‌کند. باقی‌مانده آن باید چند صد ppm باشد.»
Problem: not true for these coils. Mean change over the sphere against the peak-to-peak change, for 1 mm (ppm): main 1 axial 176 against 719;
main 2 radial 142 against 659; main 2 axial 504 against 500; main 3 axial 642 against 806. The uniform part is usually the smaller one.
How I know: `calc2.py`. Corrected, ready to paste:
«میدان هر سیم‌پیچ به همین مرتبه یا کمتر تغییر می‌کند. بخشی از این تغییر در همه کره یکسان است و فقط میدان مرکز را عوض می‌کند. بقیه آن از نقطه‌ای به نقطه دیگر فرق دارد و یکنواختی را خراب می‌کند. پس باید انتظار چند صد ppm داشته باشیم.»

**M1 (MISLEADING)** `_22-d-optimize.qmd:50–59`. The coil table is printed to 0.1 mm, and the next sentence says 9.3 ppm.
Problem: a reader who calculates with the printed table gets **35 ppm**, not 9.3, and will think that the program or the book is wrong. (To
0.01 mm: 9.8 ppm.) Energy, forces, peak field and stray lines do not suffer. Corrected: print the table to 0.01 mm
(500.84–542.84, 17.11–149.11; 500.00–552.50, 202.76–361.76; 500.46–584.46, 508.87–793.87; 918.50–950.00, 410.00–800.00) and add after «۹٫۳ ppm است»:
«این مقدار با ابعادی تا هزارم میلی‌متر حساب شده است. با عددهای جدول، که تا صدم میلی‌متر گرد شده‌اند، ۹٫۸ ppm به دست می‌آید و با گرد کردن تا دهم میلی‌متر ۳۵ ppm. درس نهم نشان می‌دهد چرا.»

**M2 (MISLEADING)** `_22-i-tolerance.qmd:21–31`. The simplification is not stated: only axial position and radius vary. Sideways
shifts and tilts are left out, and they create terms that depend on the angle around the axis, which the zonal series of lesson b cannot
describe. They are not small: 1 mm sideways gives 669, 373, 488 and 48 ppm peak-to-peak for main 1, 2, 3 and the shield
(`calc2.py`). So the table is a lower estimate. The first draft named the non-zonal terms; the new text lost them. Corrected, after the table:
«این شبیه‌سازی فقط خطای محل در راستای محور و خطای شعاع را در نظر می‌گیرد. سیم‌پیچ ممکن است به پهلو جابه‌جا یا کج هم بشود. آن‌گاه تقارن به دور محور از میان می‌رود و هارمونیک‌هایی پدید می‌آیند که به زاویه دور محور بستگی دارند و زونال نیستند. یک میلی‌متر جابه‌جایی به پهلو در سیم‌پیچ‌های اصلی ۳۷۰ تا ۶۷۰ ppm انحراف می‌سازد. پس عددهای جدول برآوردی خوش‌بینانه‌اند.»

**M3 (MISLEADING)** `_22-g-forces.qmd:37` and `:48`, key idea `:66`. Now: «اگر لایه‌ها با رزین به هم چسبیده باشند، لایه‌های خارجی بخشی از بار لایه‌های داخلی را می‌برند.»
Problem: here glue is not the reason. The inner layers are pushed outwards and the outer layers inwards, so the layers are
pressed together and share the load by contact. Resin matters for stopping small movements. Glue would be needed where layers are pulled
apart. Corrected, `:37`:
«در این سیم‌پیچ‌ها لایه‌های داخلی رو به بیرون و لایه‌های خارجی رو به داخل رانده می‌شوند. پس لایه‌ها به هم فشرده می‌شوند و بار را میان خود تقسیم می‌کنند. اگر همه لایه‌ها به یک نسبت کش بیایند، تنش مشترک تقریباً میانگین $JB_zr$ روی سطح مقطع است. این برآورد سهم قالب و نیروی محوری را در نظر نمی‌گیرد:»
`:48`, last sentence: «تفاوت دو ستون نخست نشان می‌دهد که چرا لایه‌ها باید محکم به هم تکیه کنند؛ رزین نیز جلوی حرکت‌های کوچک سیم را می‌گیرد.»
`:66`, last clause: «… و در سیم‌پیچی که لایه‌هایش به هم تکیه دارند، بار میان لایه‌ها تقسیم می‌شود.»

**M4 (MISLEADING)** `_22-h-energy.qmd:81–83`. Caption: «آهنرباهای تمام‌بدن حجم هم‌ارز ۳ تا ۶ متر مکعب دارند»; text: «حجم هم‌ارز طرح ما در پایین این گستره است، چون بهینه‌سازی فقط به کمینه کردن سیم توجه داشت.»
Problem: (a) commercial 1.5 T magnets of 2–3 MJ, quoted in the next sentence, have 2.2–3.4 m³, so 3 to 6 holds only for the
rows of this table, which are research magnets. (b) The cause was not tested. (c) The 3 T range is obtained by scaling although a published one
exists: 10–15 MJ (section 2), that is 2.8–4.2 m³. (d) Iseult: the cited paper itself gives **308 H**; 313 H is only 2W/I². Corrected:

- Caption: «حجم هم‌ارز آهنرباهای تمام‌بدن این جدول ۳ تا ۶ متر مکعب است و آهنربای مخصوص سر بسیار کوچک‌تر است. القاوری از انرژی و جریان گزارش‌شده حساب شده است؛ برای [Iseult]{.ltr} خود مقاله ۳۰۸ هانری گزارش می‌کند. در جای خالی، جریان گزارش نشده است.»
- Text: «آهنرباهای دیگر این جدول آزمایشی یا پژوهشی‌اند. برای آهنرباهای تجاری ۳ تسلا، مروری از سال ۲۰۱۱ انرژی ۱۰ تا ۱۵ مگاژول و ۳۵ تا ۶۰ کیلوآمپر کیلومتر سیم گزارش می‌کند [@cosmus2011advances]. طرح ما با ۱۱٫۱ مگاژول و ۳۸ کیلوآمپر کیلومتر نزدیک به پایین هر دو گستره است.»
- New reference for the coordinator (`tools/add_ref.py`), key suggested here: `cosmus2011advances`, data in section 2. Look up the DOI; I did not verify one.
- The facts file and `story.md` say that no published range for the energy of 3 T magnets was opened. This one can now be used: 1.5 T 2–4 MJ, 3 T 10–15 MJ, 7 T 50–90 MJ.

**M5 (MISLEADING)** `_22-a-solenoid.qmd:5`. Now: «هدف ما ۱۰ ppm است؛ این مقدار برای آهنرباهای تجاری ۳ تسلا معمول است».
Problem: note 2 of Table 1 in the cited review says that this uniformity "assumes fully-shimmed magnet". The chapter compares it with
9.3 ppm *before* shimming on paper. Corrected: «هدف ما روی کاغذ ۱۰ ppm است. همین مقدار، پس از شیم‌بندی، برای آهنرباهای تجاری ۱٫۵ و ۳ تسلا معمول است [@parizh2017conductors].»

**U1 (UNCLEAR)** `_22-e-shield.qmd:3, 39, 54–58`. The comparison "main coils alone at 3 T" (7.7 MJ, 12.6 m) uses a magnet that is not
uniform: without the shield the same main coils give 7700 ppm. A reader may ask whether the price is then real. It is: I designed an unshielded
magnet again with ±4 ppm, and it stores 7.4 MJ, with its 0.5 mT line at 12.3 m. Add after the list:
«سیم‌پیچ‌های اصلی این طرح بدون سیم‌پیچ پوششی یکنواخت نیستند. ولی اگر آهنربای بدون پوشش را از نو برای همین یکنواختی طراحی کنیم، انرژی آن حدود ۷٫۴ مگاژول است و نتیجه تقریباً همان می‌ماند.»

**S1 (WISH)** `_22-g-forces.qmd:52`. The end-coil force has two parts: −4.80 MN from the other main coils and +0.90 MN from the shielding coils;
the shielding coil gets +1.70 MN from the main coils and −0.62 MN from its partner. One sentence with the first pair would make the
explanation testable: «سیم‌پیچ‌های اصلی دیگر آن را با ۴٫۸ مگانیوتن به سوی مرکز می‌کشند و سیم‌پیچ‌های پوششی با ۰٫۹ مگانیوتن رو به بیرون می‌رانند.»

**S2 (WISH)** `_22-z-closing.qmd:265`, tbl-ch22-data. Give the sensitivity to the assumed Jc: at 2500 A/mm² the load line is 0.71 and the margin
1.6 K; at 3000 it is 0.67 and 1.8 K. «اگر این مقدار ۲۵۰۰ باشد، نسبت روی خط بار ۰٫۷۱ و حاشیه دما ۱٫۶ کلوین می‌شود.»

**S3 (WISH)** `_22-d-optimize.qmd:18`. With 1.8 m length and about 2.1 m outer diameter the design is at the upper edge of Table 1 of the review
(150–180 cm; 180–210 cm). Say «در لبه بالایی گستره» for length and diameter.

## 4. The four points the writer had not verified

1. **Cold mass = conductor + 50 %: acceptable as a rough estimate.** My own count: aluminium former and supports about 0.3–0.5 t, a steel
   helium vessel of 20 m² and 6 mm about 0.9 t, insulation about 0.05 t; together 1.3–1.5 t against the 1.57 t assumed. Range about 4 to
   5.5 t. With a vacuum vessel and shields (about 1.5 t) the magnet is 6 to 6.5 t, inside the published 5–10 t. Keep the label "estimate".
2. **Jc = 3000 A/mm² at 5 T, 4.2 K: reasonable for a good strand.** A wire-in-channel conductor for MRI is reported at about 3125–3208 A/mm²
   (ICEC/ICMC 2014 contribution). I saw this only as a search extract; the file was blocked, so do not cite it. The fit returns 2931, not 3000, at 5 T; known and harmless.
3. **Density of NbTi:** the rule of mixtures for 47 % titanium by weight (8.57 and 4.51 g/cm³) gives 6.02 g/cm³. Suppliers quote 6.4–6.5.
   Between 6000 and 6500 kg/m³ the conductor mass changes from 3139 to 3159 kg. 6100 can stay.
4. **Xu 2000:** catalogue abstracts confirm what the chapter says: linear programming, a globally optimal solution, and a
   shielded superconducting example. The full paper was not read by me either. The sentence in the chapter needs no more than that.

## 5. Sources opened, and what I could not check

- Confirmed: Parizh 2017 (full text: Table 1, at least eight coils, 50–100 MPa and shielding coils, 2–3 MJ, 15–20 kA km, peak above 3 T, +20 cm);
  Johnstone 2017 poster (468 A, 4.47 MJ, 1.494 T); CMRR pages (78.9 and 279 MJ); Boulant 2023 (1470 A, 338 MJ, 11.72 T, 308 H);
  Majoros 2022 (6.54 T, 1.367 m, 94.25 A/mm², MgB₂). Compact 7 T: the poster's 16.5 MJ and 448.1 A seen only as a search extract.
- Bottura 2000 and Derby 2010 were not opened again; for the NbTi fit I used the constants of the facts file.
- Not calculated again: the length sweep at 145–155 cm, the 1.5 T check case, and the 7.1 MJ magnet of exercise 12. The two causes named in
  that answer were not separated by any test; the chapter's own 1.5 T runs (longer windings, less energy) support the one about length.
- The finite element mesh was not run again. Its functional and its trend are right.
- Figures were checked from their sources and data, not from the page images.

## 6. Published values that must change

**None.** All values of `handover.json` that can be calculated agree with my route to the printed digits. Add to the note of
`clinical_homogeneity_45cm`: "needs dimensions to 0.001 mm; 9.8 ppm at 0.01 mm, 35 ppm at 0.1 mm". Chapters that quote it should say
"on paper, before building errors and shimming".
