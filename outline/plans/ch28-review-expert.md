# Chapter 28: review of the subject expert (2026-12-24)

**Counts: WRONG 2, MISLEADING 8, UNCLEAR 6, WISH 4.** The opening answer stands: 823 is mesh error, the plate adds 2.6 to 2.7 ppm.
Own programs: `_render/review-ch28-expert/` (nothing imported from companion/ch28; in `h_mag.py` the cube positions of ch 26 are read as data).

## 1. The opening: confirmed by three programs of mine

| Case | Chapter | Mine | Route |
|---|---|---|---|
| design, 45 / 40 cm | 9.3 / 3.3 | 9.30 / 3.30 | own loop sum |
| plate as disc, 10 mm | 2.65 (FE), 2.52 (sheet) | 2.60 (2.598, 2.602, 2.603 on three meshes; box 20 or 40 m the same) | axisymmetric, bilinear, reduced scalar potential |
| the same disc | | 2.62 | 3D |
| real wall, 10 mm | 2.67 | 2.72, 2.66, 2.65 on three meshes | 3D elements in air, plate as membrane |
| with plate, 45 / 40 cm | 11.7 / 5.4 | 11.70 / 5.36 | 3D |
| linear part removed | 9.5 / 3.5 | 9.50 / 3.46 | 3D |
| gradient, mean | 17.6 µT/m, 7.0 ppm | 17.4 (also 1.4 vertical), 6.9 | 3D |
| corridor 10 mm; steel with 2 x H | 0.85; 1.16 mT | 0.855 to 0.861; 1.159 | 3D |
| corridor 20 mm; 2 x H | 0.78; 1.04 | 0.76; 1.04 | 3D |
| wall at 4.7 m; plate 5 mm | 0.2; 2.35 ppm | 0.21; 2.41 | 3D |
| no plate, cells 8, 4, 2, 1, 0.5 cm | 3150, 810, 270, 88, 40 | 3145, 813, 265, 85, 37 | own triangles, own mesh lines |

Other steels, 10 mm, my 3D program (added / total / without gradient, ppm; corridor, mT):

| Steel | added | total | without gradient | corridor |
|---|---|---|---|---|
| half the H | 3.5 | 12.5 | 9.6 | 0.69 |
| TEAM 13 | 2.7 | 11.7 | 9.5 | 0.86 |
| twice the H | 1.6 | 10.7 | 9.4 | 1.16 |
| four times the H | 0.85 | 10.0 | 9.4 | 1.40 |
| ideal thin sheet of this size | 6.1 | 15.0 | 9.8 | not usable |

- **The image decision does not depend on the steel**: 9.4 to 9.8 ppm after the gradient is removed.
- **Saturated:** cannot happen at this wall (0.02 to 0.1 T inside, up to about 0.2 T at the floor edge). If the plate were forced to 2 T everywhere it would add 89 ppm, 16 ppm after the gradient. The text is right to reject «saturated».
- **Asymmetric:** the wall is already asymmetric (1.0 m below, 1.9 m above the axis); this gives 1.4 µT/m vertically and changes nothing. A door of 1.0 x 2.1 m in the middle gives 2.2 ppm added and 9.5 after the gradient; a plate that ends 0.2 m above the floor 2.6 and 9.5. A plate displaced sideways was not solved.
- **Hysteresis is the open point**, see M3.

## 2. Findings

**W1 (WRONG)** `_28-j-software.qmd:24`. Now: FEMM «۲۰۱۹». The project's download page (femm.info/wiki/Download, opened 2026-12-24 through the fetch tool) lists stable binaries of **22 October 2023** above those of 21 April 2019; a mirror's change list (github.com/cenit/FEMM, seen in search results only) has the same date. SourceForge, which the chapter cites, was not kept up to date. A direct download of the page was refused (406), so open it once in a browser. Paste: `| [FEMM]{.ltr} | ۴٫۲، ۲۰۲۳ | …`. Change `femm2019`: title «release 22Oct2023», year 2023, url https://www.femm.info/wiki/Download.

**W2 (WRONG)** `_28-g-answer.qmd:23`. Now: «مریم می‌خواهد پاسخ را از راهی بیابد که هیچ چیز مشترکی با این برنامه نداشته باشد.» `sheet.py` takes from `room.py` and `steel.py` the coils, the wall and the steel curve. This is the main lesson of the chapter, so it must be exact. Paste: «مریم می‌خواهد پاسخ را از راهی بیابد که نه شبکه‌ای در هوا داشته باشد، نه مرزی دور و نه صفحه تقارن. فقط فهرست سیم‌پیچ‌ها، جای دیوار و منحنی فولاد میان دو راه مشترک است؛ پس اشتباه در این سه را راه دوم هم نشان نمی‌دهد.»

**M1 (MISLEADING)** `_28-h-heat.qmd:38-51`, the decision for aluminium. Three things decide it and are not said:
1. *Most of the effect is a gradient*, exactly as for the plate. I put the temperature field on the 3126 cubes: 1083 ppm (chapter 1040, good), of which 325 remain without the linear part. The gradient is 0.28 mT/m, removable by a small current if it is measured again as the magnet warms.
2. *3.6 W is not what the machine does.* Chapter 29 gives 1.1 W for the readouts of the STIR sequence: 0.56 K, about 330 ppm, sum 990, below 1600 without any metal.
3. *660 + 1040 is the worst sum, not the expected one.* Chapter 27 prints a median of 790, not 1230, for 1 K. With 400 random residuals of 660 ppm I get a median of 1400 for 1040 ppm, and about 2 % above 1600.

The layer is still a sound choice, but not a forced one. Paste after the sentence «در بدترین حالت …»: «این بدترین حالت است، نه حالت معمول: @sec-ch27-j-answer برای ۱ کلوین میانه ۷۹۰ ppm داد، نه مجموع دو عدد. توان ۳٫۶ وات هم حد بالاست؛ خوانش‌های توالی رومیزی فقط ۱٫۱ وات می‌دهند و اثر آن حدود ۳۲۰ ppm است. بیشتر این انحراف، مانند اثر صفحه فولادی، یک گرادیان است. اگر پس از گرم شدن دوباره اندازه گرفته شود، با جریان کوچکی در سیم‌پیچ گرادیان حذف می‌شود و حدود ۳۲۵ ppm می‌ماند. لایه فلز این اندازه‌گیری پی‌درپی را کمتر لازم می‌کند.»

**M2 (MISLEADING)** `_28-h-heat.qmd:22, 58`. $h=15.4$ comes from putting the whole 12 W/K on the outer face (0.78 m²). Chapter 26 has 12 W/K = 8 W/(m² K) x 1.5 m², all faces. With 8 on the outer face only, the loss is 6.2 W/K, the difference 2.4 K instead of 1.8 and the effect 1500 ppm; with 1 mm of aluminium 1.06 K. Paste after «کل بدنه برای هر کلوین ۱۲ وات به هوا می‌دهد.»: «این ۱۲ وات را، که در @sec-ch26 از همه سطح‌ها می‌رود و تابش را هم در بر دارد، در این مدل یکجا به سطح بیرونی داده‌ایم. اگر فقط سطح بیرونی با ۸ وات بر متر مربع کلوین گرما بدهد، اختلاف به جای ۱٫۸ حدود ۲٫۴ کلوین می‌شود.» (That radiation is inside the 8 is my reading of its size: check with ch 26.)

**M3 (MISLEADING)** `_28-g-answer.qmd:76`, three conditions. A fourth is missing. Hysteresis is mentioned only in the scope. In the plate $H$ is 100 to 200 A/m, the size of the coercive field of ordinary structural steel (from memory), so the state after a quench or a new ramp can differ by a part of the 2.7 ppm. Paste: «**برای تصویر، صفحه می‌تواند در طرح بماند، به چهار شرط:** پیش از شیم‌بندی نصب شده باشد، پس از آن جابه‌جا نشود، گرادیان آن حذف شود، و پس از هر کوئنچ یا روشن کردن دوباره، میدان از نو اندازه گرفته شود. دلیل شرط چهارم پسماند است: فولاد پس از تغییر بزرگ میدان دقیقاً به حالت پیشین برنمی‌گردد، و مدل ما آن را ندارد.» Also in the studio (answer 2) and the summary.

**M4 (MISLEADING)** `_28-e-far.qmd:35-37`, corridor. 1.89 (box 5 m) against 2.06 (box 15 m) mixes two errors: moving the box also moved the coarse lines near the corridor, and 5 m looks right by accident. With the same fine lines up to 4.4 m I get, cells 2 cm: box 5 m **1.70**, 10 m 1.85, 15 m 1.86, 30 m 1.86 mT; loops 1.857. Paste: «**راهرو.** میدان راهرو در ۳٫۶ متری مرکز است. با خانه‌های ریز تا نزدیک دیوار، مرز ۵ متری $1.70$ میلی‌تسلا می‌دهد و مرز ۱۵ متری $1.86$؛ جمع سهم حلقه‌ها نیز $1.86$ است. پس مرز ۵ متری در اینجا ۹ درصد خطا دارد، هرچند برای یکنواختی کافی بود.» and replace the next paragraph by: «اگر خانه‌ها نزدیک راهرو درشت باشند، خطای شبکه میدان را زیاد و مرز نزدیک آن را کم می‌کند. این دو خطا ممکن است یکدیگر را بپوشانند و عددی تصادفاً درست بسازند. پس هر بار فقط یکی را تغییر دهید، و هر دو را برای همان نقطه‌ای وارسی کنید که عدد آن را می‌خواهیم.»

**M5 (MISLEADING)** `_28-d-mesh.qmd:32-46`, square law. (a) The energy steps are 0.208, 0.120, 0.039, 0.011: ratios 1.7, 3.1, 3.5. The text extrapolates before showing that its own rule holds. Add after «۰٫۰۱۱ افزایش»: «سه تغییر آخر $0.120$، $0.039$ و $0.011$ است، با نسبت‌های $3.1$ و $3.5$؛ به ۴ نزدیک می‌شود.» (b) For the field the last ratio is 2.6, order 1.35. With it 1 ppm needs about 0.4 mm, not 0.9, and some 9 million nodes, not 2. My own mesh gives ratios 3.9, 3.1, 3.4, 2.7. Paste for the last sentence: «پس عدد ۰٫۹ میلی‌متر خوش‌بینانه است: اگر نسبت $2.6$ ادامه یابد، حدود ۰٫۴ میلی‌متر و نزدیک ۹ میلیون گره لازم است.»

**M6 (MISLEADING)** `_28-s-studio.qmd:64, 84`, why B. The best estimate of the exercise itself fails room B: 72 against 37 nT, and chapter 20 demands at least 15 m. The reader must hear why B is still defensible. Chapter 20 has the reason: the authors of the measurement find more than 10 m usually enough, because direction and reaction of the magnet lower the disturbance about ten times. The opposite effect: at 12 m the fringe field is 13 µT, a quarter of the earth's field. Paste in answer 3: «این برآورد اتاق ب را رد می‌کند، و @sec-ch20-f-disturb نیز حداقل ۱۵ متر خواسته بود. ولی همان درس می‌گوید اثر واقعی در مرکز آهنربا ممکن است حدود ده برابر کمتر باشد. پس ب فقط به شرط اندازه‌گیری انتخاب می‌شود.» and in answer 5: «اگر گروه نخواهد به نتیجه یک اندازه‌گیری وابسته باشد، الف انتخاب محکم‌تری است: همه عددهای آن معلوم است و در شش هفته آماده می‌شود.»

**M7 (MISLEADING)** `_28-s-studio.qmd:36, 72, 78, 84`, pipe. 50 kPa is the opening pressure of one patent's relief valve, not an allowed pressure, and 51 kPa is not that exact: gas at 10 K gives 26, at 50 K 128; if the density is allowed to follow the pressure, 51 becomes 42 and 70 becomes 55 (mine, isothermal). So «هیچ مجهولی …» for A and «تنها عدد نامعلوم» for B are too strong: the 250 mm pipe is open in both. Paste in the table, A: «آسانسور دور است و قطعه سردساز به‌موقع می‌رسد؛ لوله را سازنده باید تأیید کند». In answer 5: «دلیل این است که عدد نامعلومی که میان الف و ب تفاوت می‌گذارد، پیش از امضای قرارداد اندازه‌گرفتنی است. لوله ۲۵۰ میلی‌متری در هر دو به تأیید سازنده نیاز دارد.»

**M8 (MISLEADING)** `_28-s-studio.qmd:60, 78`, width of the strip. 0.66 and 1.06 m are measured from the inner face of the wall. The corridor begins 0.10 m farther: 0.56 m (chapter 20: «حدود نیم متر») and 0.96 m of corridor. Paste in answer 1: «از سطح داخلی دیوار … دیوار ۱۰ سانتی‌متر است؛ پس در خود راهرو ۰٫۵۶ متر و در کوئنچ ۰٫۹۶ متر.» and in the table «پهنای نوار بسته در راهرو کمتر از ۰٫۹۶ متر».

**U1 (UNCLEAR)** `_28-c-axis.qmd:15`: «خطایی میان ۵ و ۱۷ درصد». Not in the companion output or tests. For a uniform field I get 11 % in the cell on the axis and 1 % in the next. Paste: «در خانه کنار محور خطایی حدود ۱۰ درصد پیدا می‌شود», or publish the calculation.

**U2** `_28-h-heat.qmd:26`: 571 ppm/K belongs to 1 K over the whole height with a straight profile, 1.82 K is a difference of quarter means. The product is right only by luck (direct: 1083). Add: «محاسبه مستقیم با دمای هر مکعب حدود ۱۰۸۰ ppm می‌دهد.»

**U3** `_28-g-answer.qmd:91`: «بزرگ‌ترین مقدار نزدیک کف است» holds for 10 mm. For 20 mm of the good steel my maximum is at the upper edge (0.76 mT). Write «در صفحه ۱۰ میلی‌متری … نزدیک کف».

**U4** `_28-j-software.qmd:46`: the second half about risk and evidence is not on the FDA page, which says only "risk-informed"; the document was not read. Keep, but open the document or end with «این راهنما چارچوبی متناسب با خطر پیشنهاد می‌کند».

**U5** `_28-j-software.qmd:26`: Elmer 26.2.1 (29 April) follows 26.2 and changes one citation file. «۲۶٫۲» may stay.

**U6** `_28-g-answer.qmd:74`: a vertical part of 1.4 µT/m exists too. Write «تقریباً همه آن گرادیان است، ۱۷٫۶ میکروتسلا بر متر در امتداد محور».

**X1 (WISH)** Table of steels: add «نصف $H$»: 3.5 ppm and 0.69 mT. It shows that a *better* steel is worse for the image and better for the corridor.
**X2** One sentence from the old chapter is missing and is true: at a sharp steel corner the field in the model does not converge. Paste in lesson f: «در گوشه تیز فولاد، میدان مدل با ریز شدن شبکه پیوسته بزرگ‌تر می‌شود و به عددی نمی‌رسد؛ عدد را دور از گوشه بخوانید یا گوشه را گرد کنید.»
**X3** The observed order $p=\log_2$(ratio) was dropped; one line in the derivations would serve M5.
**X4** Iterative solution (conjugate gradients) for 3D models: one sentence is enough; the rest of the old section was rightly dropped.

## 3. The method

Right: energy and weak form, element matrix, by-hand example (1/3, 5/4, 11/12, 17/24; series 0.29469, mean 0.14058), $\psi$ form, load share, Richardson, image magnet, crossing time, coil formula (4.1274 T; my elements 4.115, 4.1235, 4.1260). Uniform mesh 3.657 MA and 2.44 T: the same with mine. Boundary table: my -3095, -691, -167, -38.2, -4.9, -1.3 ppm. Curve of TEAM 13: all 27 pairs compared with the figure of the source, equal. Sheet of checks: honest; «این فهرست همه اشتباه‌ها …» must stay.
Wall currents, by my own network of rings through the thickness: 49.7, 48.9, 48.8, 48.8 % for 5, 10, 20, 40 mm against 49.8, 48.9, 48.8, 48.7; steel 91.4. Confirmed. Heat, by own finite volumes: 1.82, 0.87, 0.57, 0.43 K; outside 1.56; k 0.2 to 2: 3.5 to 0.9; balance 79.7 + 24.0 kJ. Confirmed.

## 4. The corridor

Numbers right, limit right (0.9 mT, IEC as given by MHRA), refusal honest. Even the good steel leaves only 5 %. For the steel with 2 x H about 1.5 m² of the corridor plane is above 0.9 mT; 30 mm of it still gives 0.94. So a thicker plate of unknown steel is no way out.
**Openings decide it even with the good steel** (my 3D program): a gap of only 0.2 m at the floor gives 0.95 mT, a door in the middle 1.75 mT behind the opening. Paste in lesson g after «این لبه را نداشت.»: «با همان فولاد خوب، اگر صفحه ۲۰ سانتی‌متر بالاتر از کف تمام شود، میدان به ۰٫۹۵ میلی‌تسلا می‌رسد؛ پشت یک در باز در وسط صفحه به ۱٫۷ می‌رسد.» (The companion must reproduce both before they are printed.)

## 5. The disagreements with closed chapters

**a. Chapter 29, 3.6 W: no error in 29, one clause to add.** It says «اگر بسامد هیچ‌گاه دوباره تنظیم نشود» and names uneven heat as the main limit in the next paragraph. My values: 1.8 K, 1080 ppm, 325 without the gradient. In `_29-l-bench.qmd`, after «… ۵۷۰ [ppm]{.ltr} بیشتر می‌شود (@sec-ch26).» add: «این حد ۳٫۶ وات برای گرم شدن یکسان است. اگر همه گرما از بالای تونل وارد شود، همین توان بالا را حدود ۱٫۸ کلوین گرم‌تر از پایین می‌کند (@sec-ch28-h-heat).»

**b. Chapter 22 lesson j: the writer is right, but the cause is not the mesh.** (5 mm is the cell size, not a displacement.) I rebuilt both elements on the same mesh. With $1/r$ taken at the Gauss points, as chapter 22 does: 2.9791, 2.9939, 2.9982 T. With $1/r$ at the middle radius of the cell: 2.9999, 2.9999, 3.0000 T. So 600 ppm is a true output of that program and comes from the treatment of the axis. Replace in `_22-j-fem.qmd:17` «میدان مرکز در ریزترین شبکه حدود ۶۰۰ ppm با مقدار درست فاصله دارد. این خطا برای انرژی مهم نیست، ولی با این شبکه نمی‌توان …» by: «میدان مرکز در ریزترین شبکه این برنامه حدود ۶۰۰ ppm با مقدار درست فاصله دارد، بیشتر به سبب رفتار ضریب $1/r$ در خانه‌های کنار محور. @sec-ch28-c-axis راهی بهتر نشان می‌دهد که این خطا را به حدود ۵۰ ppm می‌رساند. این خطا برای انرژی مهم نیست، ولی با هیچ یک از این دو نمی‌توان …»

**c. Chapter 24, 51 against 50 kPa: the writer is wrong to see a contradiction.** 24 prints 51 itself (11.8 kg/s, 20 K; I get 50.9) and calls the table no guide for buying a pipe. The difference of 1 is far below the uncertainty (M7). Only a silence remains: 24 judges 150 and 200 mm, not 250. Optional, in `_24-i-helium.qmd` after «… به همان ۱۴۰ کیلوپاسکال می‌رسد.»: «لوله ۲۵۰ میلی‌متری با گاز ۲۰ کلوین نزدیک فشار باز شدن شیر است و با گاز ۵۰ کلوین از آن بیشتر می‌شود؛ پس آن هم بدون محاسبه سازنده پذیرفته نیست.»

## 6. The studio

Every number is right (72 and 511 nT; 70 and 31 kPa; 103 for 21.6 kg/s; 0.66 and 1.06 m). All three rooms are accepted with reasons. C with the 5-day contract agrees with chapter 25. B with A as fallback is a defensible plan because 10 weeks remain for 6 weeks of work, but it is not the best without M6: A is the only room that meets every published requirement today. I would let A and B stand as equal answers.

## 7. Programs

Opened today: Gmsh 5.0.0 (18 December 2026), Elmer 26.2.1, GetDP 3.5.0 (13 May 2022), scikit-fem 12.0.2 (5 June 2026), COMSOL page, Opera page ("exceeds parts per million": the text gives it as the maker's claim, right), FDA page (final, November 2023). All agree except FEMM (W1). «این ابزارها را برای این فصل اجرا نکرده‌ایم» is said clearly.

## 8. Dropped from the old text, and the handover

Rightly dropped: unrun Lua, Elmer and GetDP scripts, 1.5 T magnet of 4 MJ, invented convergence data, news of head gradients. Kept elsewhere: passive shims and sensitivity matrix (27), stray field law (20, 22). Lost and worth a line: X2, X3. Not traced: stress and sound of the gradient coil (check in 29, 30).

Published now: nine keys. Please add: `clinical_wall_plate_gradient` (17.6 µT/m), `clinical_wall_plate_force` (about 9 N, only in the output file now), `bench_top_bottom_ppm` (1040, or 1080 direct) and `bench_top_bottom_ppm_after_linear` (about 325).
- 29: sentence 5a. 30: the 1.8 K / 0.44 K pair, slit in the aluminium layer, time constant 7.1 ms if it is closed.
- 50: permeability in weak field and the curve of the real sheet as an item to buy. 53: nothing found missing.
- 54: plate, both corridor values, the four conditions; the plate gives no permission. 55, 57: remeasure the field when warm; field map after every ramp.
- 56 (and 61): the six checks as a record; verification is not validation.

## Not checked

The «straight body» value 2.895 T, the one-layer column of the wall table, the 60 % iteration history (mine needed other steps), a sideways plate, behaviour of the plate in a quench, side walls and ceiling. Coercive field of structural steel is from memory. The rest of the page images was only looked at in part (about 17 pages). Two early programs of mine failed and are not used: `c_wall.py` (prisms, did not converge on the curve) and `f_tube.py` (replaced by `f2.py`).
