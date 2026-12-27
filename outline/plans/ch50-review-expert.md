# Chapter 50, expert review (2026-12-24)

**Counts: WRONG 4, MISLEADING 7, UNCLEAR 4, WISH 6.** The answer of the chapter (titanium grade 2, tested on a balance) stands.
Own programs: `_render/review-ch50-expert/prog.py`, `prog2.py`; opened sources in `_render/review-ch50-expert/dl/`.

## What was recomputed (own cell model: 428 mutually magnetizing cells per screw, cube magnet as charge sheets)

| Quantity | Chapter | Own route |
|---|---|---|
| Four screws, head 1.8, thread 1.2 | 863 ppm | 833 |
| Data sheet 1.004 / uniform 1.2 / head 1.4, thread 1.05 | 9 / 436 / 403 | 9.1 / 420 / 396 |
| A4 1.015 / titanium | 35 / 0.4 | 34 / 0.42 |
| A4 at 130 and 140 mm | 20, 11 | 19.7, 11.2 |
| Same screws, all distances doubled | 11 | 10.3 |
| Left after removing orders up to 4 | 716 of 863 | 688 of 833 |
| Magnetization per field at 50 mT and 3 T against weak field | 84 %, 6 % | 84 %, 6 % |
| Cube at 20 mm; 0.5 mT line | 45 mT; 9 cm | 45.2 mT; 9.1 cm |
| Balance, head / tip: 1.8 and 1.2 | 2360 / 344 mg | 2297 / 341 |
| 1.015; 1.004; titanium | 64/25; 17/7; 0.8/0.3 | 59/25; 16/7; 0.7/0.3 |
| Plate; slowest time | 2.35 ms | 2.35 |
| Capacitor, Q, beam unit conversions, clamp force, creep ratio and 4.8 MPa | as printed | agree |

Spread of the 863 (own model, base 833): radius 117 / 127 mm gives 1226 / 593; seat at 50 / 70 mm gives 1199 / 572; screws
30, 60 or 90 degrees from the vertical give 790, 901, 996. The decision never changes. Direction of B0 (across the bore) and the
demagnetizing factors are right.

## WRONG

**W1 (WRONG)** `_50-e-conduct.qmd`, opening, table and self-test 2 with its answer. Now: «پرسش این است که در برابر عمق پوستی چه ضخامتی دارد» and, answer 2, «۱ میلی‌متر نصف عمق پوستی است».
Problem: for a wide sheet or a closed shell, shielding is decided by $\omega\tau$, not by thickness over skin depth. The chapter's own
@eq-ch50-plate for a carbon sheet 200 mm wide, 1 mm thick, $3\times10^4$ S/m gives $\tau=0.94$ µs, so $\omega\tau=12.6$ at 2.13 MHz: the
sheet still excludes most of a perpendicular RF field although it is half a skin depth thick. A closed tube of radius 150 mm lets
through about 3 % (5 % with half the conductivity). At 127.7 MHz $\omega\tau=756$. Chapter 8 says the opposite of this lesson in words:
`_08-h-tube.qmd:50`, «عمق پوستی برای لوله کافی نیست». A reader could conclude that carbon is half harmless in the bench machine.
How I know: own calculation, `prog2.py`; chapter 8.
Corrected, end of the opening paragraph: «پرسش این نیست که در برابر مس چقدر است. دو پرسش مهم است: ضخامت آن در برابر عمق پوستی چقدر است، و جریانی که در پهنای صفحه می‌چرخد در یک دوره موج چقدر دوام می‌آورد؟»
After the table: «در ۲٫۱۳ مگاهرتز، ضخامت ۱ میلی‌متر فقط نصف عمق پوستی است. ولی این به معنای شفاف بودن صفحه نیست (@sec-ch08). در صفحه‌ای به پهنای ۲۰۰ میلی‌متر، ثابت زمانی جریان گردابی از @eq-ch50-plate حدود ۰٫۹ میکروثانیه است و $\omega\tau\approx13$ می‌شود. پس صفحه پهن میدان عمود بر خود را در دستگاه رومیزی هم تا حد زیادی می‌بندد.» (Move this after @eq-ch50-plate, or refer forward.)
Self-test 2: «پوسته کربنی ۱ میلی‌متری در ۲٫۱۳ مگاهرتز نازک‌تر از عمق پوستی است. چرا صفحه پهنی از آن باز میدان را می‌بندد؟»
Answer: «(۲) جریان در همه پهنای صفحه می‌چرخد. ثابت زمانی با حاصل‌ضرب پهنا و ضخامت متناسب است و اینجا $\omega\tau\approx13$ است؛ جریان در یک دوره موج فرصت افت ندارد.»
Key idea: «اثر آن را عمق پوستی و زمان جریان گردابی با هم تعیین می‌کنند» .

**W2 (WRONG)** `_50-f-loss.qmd`, @fig-ch50-loss and «سه درس»; `choice.py` DIELECTRICS; row «پلاستیک‌های چاپی، ۵ تا ۵۰ مگاهرتز» in the data table.
Problem: the bars are for 2.13 MHz, but the two PLA values are taken from the 5 to 49.9 MHz column, while PETG and ABS come from the 1 to
4.9 MHz column. Table 2 of Pícha at 1 to 4.9 MHz gives silver PLA 3.12 and 0.85 %, green 3.45 and 0.74 %. The two colours then give
**96.5 and 96.6 %**, not 92 and 97. «رنگ فیلامنت مهم است» is therefore false at the bench frequency; it becomes true above it (1.99 against 0.76 %).
How I know: the paper, table 2; recomputed.
Corrected text: «نخست، بسامد و رنگ با هم اثر دارند: [PLA]{.ltr} سبز و نقره‌ای، از یک سازنده، در ۱ تا ۵ مگاهرتز عامل اتلاف نزدیک به هم داشتند، ۰٫۷ و ۰٫۹ درصد؛ در ۵ تا ۵۰ مگاهرتز ۰٫۸ و ۲٫۰ درصد [@picha2023dielectric]. پس عددی که برای یک بسامد و یک رنگ است، برای بسامد یا رنگ دیگر کافی نیست.»
Caption: «… دو سازنده یک لایه [FR-4]{.ltr} نتیجه یکسان نمی‌دهند؛ دو رنگ [PLA]{.ltr} در این بسامد تقریباً یکسان‌اند.» Redraw both bars (97, 97).
Data row: «پلاستیک‌های چاپی، ۱ تا ۵ مگاهرتز | $\varepsilon_r=3.1$ تا $4.2$، $\tan\delta=0.007$ تا $0.024$».

**W3 (WRONG)** `_50-b-steel.qmd` self-test 3 and its answer, and the missing row in @tbl-ch50-decision. Now: «چرا بازپخت همه پیچ‌ها … راه‌حل خوبی برای گروه نیست؟», «استحکام کم می‌شود …».
Problem: by the chapter's own numbers it IS a solution. An annealed screw has 1.004 and gives 9 ppm, below 20; the stress is 18 MPa, while
annealed austenitic steel yields near 200 MPa (class A2-50: 210 MPa, from memory, ISO 3506-1). Loss of strength is no reason at 18 MPa.
The real reasons are margin (9 against 0.4 ppm), a furnace process that must be controlled, scale and distortion.
Corrected answer: «(۳) از نظر میدان و استحکام شاید بپذیریم: ۹ [ppm]{.ltr} از سهم ۲۰ کمتر است و تنش فقط ۱۸ مگاپاسکال است. ولی نتیجه به کوره وابسته می‌شود: پیچ در هوا پوسته اکسیدی می‌گیرد، ممکن است تاب بردارد، رزوه آن باید دوباره وارسی شود و هر پیچ باز باید سنجیده شود. تیتانیم بی‌این کار ۰٫۴ می‌دهد.»
Question: «بازپخت پیچ‌ها کشش را از میان می‌برد. با عددهای جدول، آیا راه‌حل پذیرفتنی است؟ چه کاری به گروه اضافه می‌کند؟»
Decision table, new row: «فولاد [A2]{.ltr}، بازپخت‌شده | ۹ | بله، با استحکام کمتر | پوسته، تاب برداشتن، یکنواختی کوره | ممکن، پس از آزمون هر پیچ».

**W4 (WRONG)** `_50-e-conduct.qmd` first paragraph. Now: «رسانندگی بافته کربن و اپوکسی در راستای الیاف حدود $3\times10^4$ … گزارش شده است [@chen2024zpin]».
Problem: the source gives this for a **unidirectional** laminate (IM7/8552): 3e4 along, **3.5 across the fibres**, 0.8 S/m through the thickness. A fabric has about half
of its fibres in each direction, so about half (my estimate). The data table says «یک‌سو» correctly.
Corrected: «رسانندگی لایه کربن و اپوکسی با الیاف یک‌سو، در راستای الیاف، حدود $3\times10^4$ زیمنس بر متر گزارش شده است؛ در عرض الیاف ۳٫۵ و در ضخامت ۰٫۸ [@chen2024zpin]. بافته، که الیاف آن در دو راستاست، در هر راستا حدود نصف این مقدار را دارد (برآورد ما).» Table caption and head: «کربن، در راستای الیاف» instead of «بافته کربن».

## MISLEADING

**M1** `_50-c-balance.qmd`, acceptance limit. Now: «هر جور که مغناطش میان سر و رزوه تقسیم شده باشد، چهارتایی کمتر از ۲۰».
The limit is half derived, half chosen: with 25 mg all in the head four screws give 6 ppm, all in a **uniform** thread 19 ppm (own model), so 25 is just
at the edge and «هر جور» holds only for a uniform thread. If the magnetic part sits in the middle of the thread (8 to 10 mm from the seat), a
sum of 25 mg allows **55 ppm** for four such screws, because it is far from the magnet in both readings. The distance also matters: at 21 instead of 20 mm the sum
falls by 25 %, and a screw of 33 mg passes. Suggested: a third reading with the screw lying across, thread middle over the magnet; a stop good to 0.2 mm.
Corrected: «در مدل ما، اگر سر یکنواخت و رزوه یکنواخت باشد، چهار پیچ با این خوانش کمتر از ۲۰ [ppm]{.ltr} می‌سازند. بخش مغناطیسی در وسط رزوه از آهنربا در هر دو سنجش دور می‌ماند و می‌تواند تا حدود سه برابر این اثر را پنهان کند. پس پیچ را بار سوم خوابیده، با وسط رزوه رو به آهنربا، بسنجید. فاصله باید تا ۰٫۲ میلی‌متر ثابت باشد.» (The limit of the third reading must come from the program.)

**M2** `_50-j-choice.qmd`, brass nut. The advice «مهره از ماده دیگر» is sound, but the test limit was derived for screws only and no number is given for the nut. The nut sits at the tip, the
end nearest to the sphere: four M6 nuts (0.31 cm³ each) give 1.6 ppm per $10^{-3}$ of susceptibility, as much as the whole thread. The yellow brass with 0.2 would give about 300 ppm. A nut reading of 24 mg at 20 mm (one side) means about 10 ppm.
Add: «چهار مهره برنجی با پذیرفتاری ۰٫۰۰۱ حدود ۱٫۶ [ppm]{.ltr} و با ۰٫۲ حدود ۳۰۰ می‌سازند. معیار ۲۵ میلی‌گرم برای پیچ به دست آمده است و برای مهره باید دوباره حساب شود.»

**M3** `_50-b-steel.qmd`: «یک سازنده تجهیزات برای پیچ‌های ۳۰۴ که تصادفی برداشته بود حدود ۱٫۸ یافت». The page says "values … have been found in randomly selected 304 SS fasteners", without who or when. It may be the same measurement as Weber; do not count it as a second one.
Corrected: «در صفحه یک سازنده تجهیزات آمده است که در پیچ‌های ۳۰۴ تصادفی مقدار حدود ۱٫۸ دیده شده است، بی‌آنکه منبع آن را بگوید [@meyertool2026magnetic]».

**M4** Same section, bold row and caption «سر و رزوه اندازه‌گیری‌شده», and «مقدار واقعی حدود نود برابر». Weber: threads "about 1.2", heads "**up to** 1.8", bolts 1/4-20 (not M6), a hand indicator in weak field; other bolts had lower values. 1.8 for all four heads is the worst reported case, not the real value.
Corrected: row «بیشترین مقدار گزارش‌شده برای سر، با رزوه 1.2»; sentence «با بیشترین مقدار گزارش‌شده حدود نود برابر آن می‌شود».

**M5** `_50-j-choice.qmd` and data table: Sunderland. (a) «برنج‌هایی با آهن کمتر حدود ۰٫۰۰۱»: it is **one** red brass (0.068 % Fe), $10^{-3}$ after acid wash on one instrument and $1$ to $2\times10^{-4}$ on another. (b) «چند ده برابر»: hacksaw 0.02 against 0.001 after washing, about twenty times; the abstract says up to one order. (c) 0.2 was measured below 0.02 T.
Corrected: «در همان پژوهش یک برنج سرخ با آهن کمتر بین ۰٫۰۰۰۱ و ۰٫۰۰۱ داشت. بریدن با اره فولادی پذیرفتاری نمونه را تا حدود ۲۰ برابر کرد و شستن با اسید آن را برگرداند.»

**M6** `_50-f-loss.qmd`: «همان ورق پس از ۴۸ ساعت در آب به ۰٫۰۴۵ می‌رسد». The condition is D-48/50: water at **50 °C**. After 24 h at 23 °C the same sheet has 0.035, and the other maker only 0.018 (from 0.017).
Corrected: «همان ورق پس از ۴۸ ساعت در آب ۵۰ درجه به ۰٫۰۴۵ می‌رسد؛ ورق سازنده دیگر پس از ۲۴ ساعت در آب ۲۳ درجه تقریباً تغییر نکرد.» Also in the data table and the bar label.

**M7** Same section: «در ۳ تسلا همین تلف بزرگ‌تر است، چون توان با $\omega$ متناسب است». True at equal voltage; but the damping $\varepsilon_rC_0\tan\delta/C$ of @eq-ch50-quality contains no frequency. What grows is power in transmission; in reception at 3 T the body usually gives most of the noise and the former counts less.
Corrected: «در فرستنده ۳ تسلا، با ولتاژ برابر، توان تلف‌شده بزرگ‌تر است، چون با $\omega$ متناسب است. در گیرنده چنین نیست: سهم قالب در $1/Q$ به بسامد وابسته نیست، و کنار بدن در ۳ تسلا معمولاً نوفه بدن بزرگ‌تر است (@sec-ch32).»

## UNCLEAR

**U0** `_50-i-touch.qmd`, ISO 10993-1:2025: the sentences are **right**, the citation is weak. The ToxHub page supports 25 May 2026, partial recognition and the link to risk management, but not the sum of contact days or the full list of four contacts. The transcript of an FDA talk, https://www.fda.gov/media/194889/download, supports all of it: categories "intact skin, intact mucosal, breached or compromised surfaces and internal tissues other than blood, or circulating blood"; exposure "calculated by summing up all contact days"; partial recognition in May 2026. Add it with `tools/add_ref.py` and cite it here; then the claims do not exceed what was opened. (The exact day, 25 May, is on ToxHub only.)
The text mentions no EU recognition; I found none to cite either. No sentence reads as approval of a material for contact with a person; the two disclaimers (opening, scope) are clear.

**U1** Caption of @fig-ch50-scene and «منبعی … در ۲۸ میلی‌متری کره»: 28 mm is to the **axis** of the tip. The nearest metal is 25.5 to 26 mm away. Write «محور نوک پیچ حدود ۲۸ میلی‌متر» or «حدود ۲۶».

**U2** Galling: Carpenter says only that grade 2 "has a tendency to gall and is not recommended for wear". «جوش سرد … ممکن است دیگر باز نشود» is general knowledge; put the citation after «گیر کردن رزوه». Say also that a lubricant or slow tightening helps, and that a lubricant changes the friction and so the clamp force.

**U3** @tbl-ch50-sensitivity, first row: 100 ppm is the share of **all** parts in the bore, so it cannot be given to the screws alone. Use 40: «سهم پیچ‌ها ۴۰ به جای ۲۰» (A4 typical gives 35).

## WISH

1. **Glass and carbon dust.** The chapter prefers glass and epoxy, but the list of dusts omits it. «گرد شیشه و اپوکسی پوست، چشم و راه هوایی را آزار می‌دهد؛ گرد کربن رسانا هم هست و مدار را اتصال کوتاه می‌کند. با مکش موضعی ببرید.» (from memory). Sunderland adds that G10 is abrasive and takes iron from the tool: test cut G10 as well.
2. **Tools and carbide** (question 8): one mention of beryllium copper is too little. Add: «ابزار "غیرمغناطیسی" هم نامی است که باید آزمود. کاربید تنگستن معمولاً چسب کبالت دارد و آهنربا آن را می‌کشد. آچار فولادی را کنار آهنربا نبرید.» (from memory.) Magnetic brass itself is covered well.
3. **Cold steel turns magnetic.** Tobler, section on phase change: a 304L formed about 2 % martensite on cooling to 77 K, up to 90 % when also strained to fracture. One sentence links lessons b and g: «فولاد ۳۰۴ در سرما و زیر بار هم می‌تواند به مارتنزیت تبدیل شود [@tobler1979cryotunnel]؛ برای همین در کرایوستات رده‌های پایدارتر را ترجیح می‌دهند.» Also hexagonal metals can embrittle, but the behaviour of titanium depends on grade.
4. **Cracking by cleaners**: right, and honestly marked as without source. Name the usual victims: amorphous plastics such as polycarbonate, ABS and acrylic, often with alcohol (from memory).
5. Ten strips lying side by side influence one another: slowest time 0.29 ms, mean time in a uniform field 0.13 ms, against 0.24 for one alone. «حدود» is enough.
6. Creep: the curve before 170 h is a chosen shape (exponent 0.35 is the paper's); «روز نخست بیش از نیمی از افت» is a result of that shape (58 %), not a measurement. Say «در این منحنی ساخته‌شده».

## Values against an engineer's expectation

S-2 glass 45 GPa (6.53 msi) and carbon fabric 67.6 GPa (9.8 msi) match the sheet; both hold along the fibres only. Ordinary G10 or FR-4 plate is about 18 to 24 GPa (from memory): in the panel example glass then loses its lead over
aluminium (relative mass near 1.0), so the remark on two directions deserves this number. The printed-PLA 1.86 GPa is the maker's flexural value for printed parts; solid PLA is about 3.5 GPa (from memory). Assumed: the two composite densities (marked).
Wood appears only as a support, without data. Silver: 3 % in resistance and 1.4 % in signal to noise are right. Copper 5.96e7 in `choice.py` differs from the book's 5.80e7; the printed 45 and 5.8 µm do not change.

## References (question 7)

Crossref or first page checked; authors, year, pages and links right: weber1998, davis1995, chen2024, jafar2016, picha2023, bakerjarvis2001. Sentence found in the source: these six and assda, dguv, osha, nist2010teflon, nist2012foam, tobler, dorsey (0.255), fischbach, wapler (PLA 1.252 to 1.263), carpenter, hexcel, victrex, basf, acculam, norplex, alumeco (lead, iron), asm, allstar, eu2022, eu2026, meyertool, index: with the limits in M3 to M6, W4, U0, U2.
To correct in `refs.bib`:
- `nist2012foam`: "and others" becomes Matko, Kraemer, Davis, Gilman, Sung, Fox, Mehta; in *Fire and Polymers VI*, ACS Symposium Series 1118, 459–479, doi 10.1021/bk-2012-1118.ch029.
- `dorsey1995strip`: Physical Review B 51, 15329–15343, doi 10.1103/PhysRevB.51.15329.
- `wapler2014materials`: Journal of Magnetic Resonance 242, 233–242, doi 10.1016/j.jmr.2014.02.005.
- `fischbach2023creep`: in *Creep in Structures VI*, Advanced Structured Materials, 115–130, doi 10.1007/978-3-031-39070-8_7.
- `davis1995susceptometer`: only the first page (209) is given; the last is 225 according to the erratum in the file.
- `eu2026rohs8681`: the real title is "… as regards exemptions for lead **and cadmium** in certain electrical and electronic equipment"; ours is a paraphrase.
- `index2026stainless`: the page cites the standard for the steel classes, not for 1.8 and 1.015. Write «فروشنده» without «به نقل از ISO 3506-1».
- `jafar2016`: add that with two-channel transmission the loss fell from 89 to 39 % (spin echo); the 89 is the worst case.

## Not checked
Full text of ISO 10993-1:2025 and ISO 3506-1; the 2023 FDA guidance beyond its web page; EUR-Lex text of 2022/1632 (page came empty; the Council annex was read); fire rules; the strap ratio of chapter 25 and the 1.8 to 0.4 K of chapter 28 (taken as given);
only one contact sheet of the print was looked at, so figures against text were checked mostly from the source. Points marked "from memory" need a source before printing.
