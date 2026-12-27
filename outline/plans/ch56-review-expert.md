# Chapter 56, expert review (quality engineering, bonding, small samples)

Counts: WRONG 6, MISLEADING 10, UNCLEAR 4, WISH 4. Scripts: `_render/review-ch56-expert/src/cube.py` (own dipole model of the magnet; only ring radii and cube numbers retyped), `check.py` (all statistics, chain, studio), `rec.py`, `strip.py`. Nothing imported from the companion.

## WRONG

**W1** `_56-a-hidden`, @eq-ch56-stress and the paragraph after it; repeated in `_56-z-closing` data («۲۳ برابر تنش»), ledger A-1122.
Now: the largest force 12.6 N gives 0.09 MPa, a fresh joint is «بیش از صد برابر», so the joint «باید تقریباً همه استحکامش را از دست داده باشد».
Problem: the load that turns a cube is the torque, not the force. Chapter 26-g: up to 0.26 N m, and the chapter itself says the cube turns under it. On one 12 mm face this gives an edge stress of 6M/a³ = 0.92 MPa, ten times the printed value. My model for ring 14: largest 0.23 N m (0.81 MPa), inner row up to 0.15 N m (0.53 MPa). Consequences: (a) the 2 MPa requirement is 2.2 times the load, not 23; (b) with 0.09 MPa the story does not work, because aged joints with cubes پ (1.1 to 1.3 MPa) would still hold 12 to 15 times the load. With the torque it does work: witnesses of 0.1 to 0.4 MPa fail.
Assumption (mine and the text's): one glued face, linear bending stress; peel at a corner is worse.
Ready to paste, instead of the formula and the paragraph after it:
«نیروی مغناطیسی روی یک مکعب حداکثر ۱۲٫۶ نیوتن است و اگر بر یک وجه ۱۲ در ۱۲ میلی‌متری پخش شود، فقط ۰٫۰۹ مگاپاسکال تنش می‌سازد. ولی مکعب را گشتاور نیرو می‌چرخاند: حداکثر ۰٫۲۶ نیوتن متر (@sec-ch26). اگر چسب فقط روی یک وجه باشد، این گشتاور نیرو یک لبه آن را می‌کشد و لبه دیگر را می‌فشارد:
$$\sigma=\frac{6M}{a^3}=\frac{6\times0.26}{(0.012)^3}\approx0.9\ \mathrm{MPa}$$
اتصال تازه در این داستان حدود ۱۰ مگاپاسکال تحمل می‌کند، یازده برابر این مقدار. پس اتصالی که رها شده بیشتر استحکامش را از دست داده است.»
Then: «خواسته ۲ مگاپاسکال، حدود دو برابر بیشترین تنش محاسبه‌شده». The team should say whether a factor of 2 is enough; a requirement of 3 or 4 MPa also separates ب from پ, but changes 12/19.

**W2** `_56-d-proof`, window 70 to 90 °C, 45 to 90 min; @fig-ch56-window; @tbl-ch56-links («یک ساعت در ۸۰ درجه»).
Problem: chapter 26-b sets 80 °C as the limit «در ساخت، انبار و حمل» and says that during building it must be much lower. Chapter 51-g: PETG has a glass transition at 81 °C, heat deflection at 75 °C, and «حفره‌ای را که مکعب در آن است نباید داغ کرد». Two of the four corners therefore damage magnet or holder. Also, the window does not name the other side of the demand (the magnet).
Ready: «زهره بازه‌ای تعیین می‌کند: ۶۰ تا ۷۰ درجه، ۹۰ تا ۱۸۰ دقیقه، با دماسنج روی خود حلقه. حد بالا را چسب تعیین نمی‌کند: مکعب‌ها نباید از ۸۰ درجه گرم‌تر شوند (@sec-ch26) و نگه‌دارنده چاپی از حدود ۷۵ درجه زیر بار تغییر شکل می‌دهد (@sec-ch51). پس چسبی لازم است که در این دما کامل سفت شود.» (numbers invented; setting 65 °C, 2 h; change figure, guess box and table with it.)
Coordinator: chapter 26-b («یک ساعت در گرمای ۸۰ درجه») and chapter 51-g contradict each other already. One of them needs a sentence.

**W3** `_56-i-answer`, «پس احتمال اینکه نوبت ساخت آن ضعیف بوده باشد حدود ۶۳ درصد است» and the 0.99 for magnet 8.
Problem: every session left its own witness, and all 19 have just been broken. The joints of the sessions of ring 251 and of magnet 8 are therefore **known**; nobody needs the average of the others. In the companion list, read in session order as the text does for ب, magnet 8 has 0.9, 0.4, 2.0, 0.9, 2.5 (three of five below 2) and the last value, ring 251, is 3.3 MPa: a strong witness. The text hides its hardest case. The arithmetic is right (63 %, 38 to 84; 0.993; 0.908).
Ready: «هر نوبت نمونه خود را دارد. از پنج نوبت آهنربای ۸، سه نمونه کمتر از ۲ مگاپاسکال است. نمونه نوبت حلقه ۲۵۱ محکم است: ۳٫۳ مگاپاسکال. آیا آهنربای ۳ را باز نکنیم؟ یک اتصال درباره ۱۲۶ مکعب آن حلقه کم می‌گوید، و همین مکعب‌ها با همین شست‌وشو در ۱۲ نوبت از ۱۹ نوبت ضعیف بودند (۶۳ درصد، بازه اطمینان ۳۸ تا ۸۴). علت در این حلقه هست؛ پس آن را عوض می‌کنیم.» Ring size depends on place 9: use the number of chapter 26 or «مکعب‌های آن حلقه». The coordinator must fix the order of the list in `series.py`.

**W4** `_56-j-standard`, @tbl-ch56-rest, row «قطعه نامنطبق» → @sec-ch56-c-sheet. That lesson says nothing about where a part outside the limit is kept or who decides. Row «شکایت» → @sec-ch66: chapter 66-h treats near misses inside an MRI site, not complaints to a manufacturer.
Ready: «قطعه نامنطبق | … | همین درس» plus, below the table: «قطعه بیرون از حد برچسب می‌خورد و جدا نگه داشته می‌شود تا کسی با نام و دلیل بنویسد: دور انداخته شود، دوباره ساخته شود یا با همین وضع پذیرفته شود. باقی‌مانده مکعب‌های پ هم از روز کشف عیب چنین وضعی دارد.» For complaints refer to @sec-ch75 (old 75 has post-market surveillance).

**W5** `_56-s-studio`, «باند جست‌وجوی آب | ۲۰۸۲ تا ۲۱۷۶».
Problem: this is only the building spread (±46.8 kHz). Chapter 55-g defines the search width as ±52 kHz (spread plus temperature): **2077 to 2181 kHz**. The verdicts stay: 500 kHz fails (4th: 1800 to 2200), 600 kHz passes (1890 and 2280).
Ready: «۲۰۷۷ تا ۲۱۸۱ کیلوهرتز»; same in answer 6 and `f0 ± 46.8` in `series.py`.

**W6** `_56-h-change`, @tbl-ch56-retest «نبود خط در باند آب (@sec-ch52)», and the studio's «آیا نقشه قبلی این خواسته را برآورده می‌کرد؟».
Problem: chapter 52 never asks for «no line». Its demand is a **height**: at most one third of the noise of a column, reached by layout, filter and a converter outside the magnet. See special question 7.
Ready (table): «خط تغذیه در هیچ ستونی بیش از یک‌سوم نوفه نباشد (@sec-ch52)». Ready (studio requirement): «هیچ هارمونیکی در باند جست‌وجوی آب نیفتد؛ خواسته تازه دستگاه یازدهم، افزون بر حد یک‌سوم نوفه در @sec-ch52».

## MISLEADING

**M1** `_56-a-hidden`, @tbl-ch56-stages «تغییر زیر نوفه». 44 ppm is above the noise of the difference (28), only below the five-fold limit of **one point**. A fit of the known pattern of one cube to 200 points gives about 4.8 times the noise (4.3 to 7.7 in my model, white noise only). Drift (60 ppm in chapter 27) and probe place make it worse in practice. Ready: «تغییر کمتر از مرز اعتماد در یک نقطه»; and one sentence: «برازش الگوی یک مکعب به همه ۲۰۰ نقطه حساس‌تر است، ولی رانش و جای پراب هم الگو می‌سازند.»

**M2** `_56-a-hidden`, «شش مکعب همسایه … به ۳۷۵ می‌رسند». True for the chosen six (mine: 378). For any six neighbours of the inner row the range is 149 to 407, median 366. Add: «برای شش مکعب دیگر همین ردیف میان ۱۵۰ و ۴۱۰».

**M3** `_56-g-cause`: do the data exclude the rivals? Glue: yes, twice (experiment, and ب with second glue in four sessions). Oven, day, operator: **only if** the four pairs were made on the same days in random order; the text does not say so and exercise 6 shows that it matters. Ready, after «هر کدام ۱۲ اتصال»: «هر چهار ترکیب را در هر نوبت و به ترتیب تصادفی می‌سازد، تا روز، کوره و دست سازنده میان آن‌ها فرقی نگذارد.» After the result: «پس مکعب پ به‌تنهایی برای ضعیف شدن کافی است. اینکه روز بدی هم در حلقه چهاردهم سهم داشته باشد رد نشده است.»

**M4** Same lesson: a second condition is missing. In chapters 26 and 51 the plastic screw presses the cube against two walls. A cube can turn the full 0.95° only if that screw has lost its force too (stress relaxation, chapter 50-h). The glue is one cause; the screw that no longer presses is another, common to all ten magnets. Ready: «چسب تنها نگه‌دارنده نبود. پیچ پلاستیکی باید مکعب را به دو دیواره می‌فشرد و پس از ماه‌ها نیرویش کم شده است (@sec-ch50). با چسب سالم این پنهان می‌ماند. پس اقدام اصلاحی، پیچ را هم در بر می‌گیرد.»

**M5** `_56-i-answer`, magnet 6: «سهم زیر خواسته کمتر از ۱۰ در میلیون است» from four joints. Numbers right (index 4.23, bound 1.43, 8 per million). But lesson f says that ten parts show nothing about the tail; here four parts are used for parts per million. Each value is one joint for five rings (over 600 cubes); scatter inside a session is not seen. Ready: «هر چهار عدد بیش از چهار برابر خواسته‌اند و پراکندگی‌شان کم است. این عیب همگانی را در این چهار نوبت رد می‌کند. درباره یک مکعب چرب میان صدها مکعب چیزی نمی‌گوید.» Drop the per-million figure.

**M6** `_56-d-proof`, witness: by the chapter's own rule it must share the fate of the product. It lies unloaded in the workshop's air; the ring carries torque in another laboratory. Ready: «این نمونه ساخت را نشان می‌دهد، نه عمر را: بار ندارد و هوای آزمایشگاه گیرنده را ندیده است.»

**M7** `_56-d-proof`, @tbl-ch56-iq. Surface washing is placed under IQ. The guidance (5.3) puts calibration, cleaning schedules and surroundings there; washing as a process step, and the **raw material specification**, belong to OQ (5.4). This matters: the story failed on a surface that no corner of the window varies. The guidance also asks for revalidation after changes (6.2 to 6.4) and names a changed raw-material supplier; the chapter never says so. Ready (OQ row): «چهار گوشه، و بدترین سطح مجاز؛ هر کدام چند نمونه». Ready (after the table): «صحه‌گذاری یک بار برای همیشه نیست. راهنما پس از تغییر فرایند، محصول یا ماده اولیه می‌پرسد کدام بخش آن باید تکرار شود [@ghtf2004validation].» Otherwise IQ, OQ, PQ and the decision tree agree with the source.

**M8** `_56-d-proof`, Goglio 2014. The source did not age closed joints. One epoxy layer on **carbon steel** was exposed open, dried, then joined to the second part; the interface failed because the **steel rusted**. Nickel-coated cubes do not rust like that. Ready: «پژوهشگرانی در تورین لایه اپوکسی روی فولاد را، پیش از چسباندن قطعه دوم، یک تا پنج هفته در رطوبت ۱۰۰ درصد و ۵۰ درجه نگه داشتند. شکست از درون چسب به مرز چسب و فولاد رسید، چون فولاد زیر چسب زنگ زد، و استحکام پیوسته کم شد [@goglio2014moisture]. پوشش مکعب فولاد نیست؛ این منبع فقط نشان می‌دهد چنین راه خرابی وجود دارد.»

**M9** `_56-f-capability`, «$25\times22.02=550.5$ … پس جا می‌شود». The mean of ten has its own uncertainty, which is the point of the lesson. One-sided 95 % limit of the stack: 551.30 mm, over 551; chance of not fitting roughly 14 to 18 %. The studio applies this reasoning to the second printer but the lesson does not. Ready: «برآورد ۵۵۰٫۵ است و جای قاب ۵۵۱. ولی میانگین ده قطعه هم خطا دارد: با اطمینان ۹۵ درصد فقط می‌دانیم جمع از ۵۵۱٫۳ کمتر است. پس پیش از بستن، ۲۵ نگه‌دارنده را روی هم می‌گذارد و یک‌جا اندازه می‌گیرد.»

**M10** `_56-j-standard`, certificate and MDSAP. The FAQ sentence is right. The next sentence leaves the reader believing that the joint audit does not count either; the cited FDA page says FDA may accept MDSAP reports as a substitute for **routine** inspections. Ready: «سازمان غذا و داروی آمریکا ممکن است گزارش این ممیزی را به جای بازرسی معمول خود بپذیرد [@fda2026mdsap]؛ ولی آن هم ممیزی سازنده است، نه آزمون محصول.»

## UNCLEAR

**U1** `_56-i-answer`: the repair ends with «عوض می‌شود». Nothing is said about after. New rings bring new errors (chapter 26: ring place 0.2 mm costs about 1500 ppm), so field map, shims and release are needed again. This holds for ring 9 of magnet 3 too. Ready: «آهنربای بازشده دیگر همان آهنربای پذیرفته‌شده نیست. پس از تعویض حلقه، نقشه میدان و شیم‌بندی تکرار می‌شود و نقشه تازه مبنای مقایسه بعدی است.»

**U2** Same lesson: no immediate step. Four laboratories hold suspect magnets for days or weeks. Ready: «همان روز به چهار آزمایشگاه خبر می‌دهند: آهنربا را باز نکنید، جابه‌جا نکنید و تا بررسی به کار نبرید. باقی‌مانده مکعب‌های پ هم کنار گذاشته می‌شود.»

**U3** `_56-f-capability`, idea box, «به احتمال زیاد از ۰٫۸ بیشتر است»: a confidence bound is not a probability of the true value. Ready: «با اطمینان ۹۵ درصد، شاخص واقعی دست‌کم ۰٫۸۲ است.» Exercise 4: the exact bound is 0.99, so «دست‌کم ۱٫۰۰» is just too high; write «حدود ۱٫۰».

**U4** `_56-s-studio`: «هماهنگ» for harmonic; `outline/decisions.md` fixes «هارمونیک», and chapter 52 uses it. In the cable row add the starting value: «یک سیم، تضعیف را از ۱۰۰ به ۱۶ رساند»; next to «۳۲ دسی‌بل» it reads as 32 to 16.

## WISH

**S1** Studio, cabinet on the stand: only the natural frequency is checked (32.9 Hz, right). Bringing 20 kg of cabinet closer also touches the field map (steel), the ferrite cores of the converter (52-g) and noise. Add to risk table: «نقشه میدان با کابینت در جای تازه، پیش و پس».
**S2** Change table against 50, 53, 62. Screw: chapter 50 says no single test shows the material; add density, and strength or preload (53). Printer: add heat and creep. In the five boxes add «اگر اشتباه کنیم چه کسی آسیب می‌بیند؟ (@sec-ch62)», plus old stock and which documents change.
**S3** Safety, one box in lesson d or i: solvents (vapour, fire, gloves), uncured epoxy (skin sensitisation), pulling cubes apart (brittle splinters, eye protection, the freed cube jumps to the next one), implants. The ban on people is clear and repeated; good.
**S4** UDI: the outside form of the ring line. The eCFR text already cited says the UDI must be recorded for each device or batch (820.35(c)). One sentence in lesson j is enough; MDR details to 75.

## Special questions, short

1. **Numbers.** Magnets 3, 7, 8, 9, 10; 1+15+25+25+25 = 91; date rule 90; glue rule 111 rings; ب 80 rings, 20 with second glue: all confirmed. One cube 30/44/81 ppm (text max 82), six 378 (375), limit 141: confirmed. Rivals: M3, M4.
2. **Bonding.** Changed washing is a realistic cause: a residue can leave fresh strength intact and weaken the wet interface. No source for exactly this on nickel-coated NdFeB was found; the chapter says honestly that it is an assumption. The shop's own washing step should be named, because it did not remove the film. A proof torque on every cube would find weak fresh joints but not these. The spare ring is traced correctly; what follows the repair is missing (U1).
3. **Statistics.** Table of zero faults, 19 of 20, plans, 36 %, 95 %, bounds 0.55/0.82/1.04/1.15/1.22, needed 2.43/1.69/1.34/1.22/1.15, effects −7.3 ± 0.5 and −0.3 ± 0.5, interaction ± 0.9, 1.9, 1.1, 32 %: all confirmed. Exceptions: W3, M5, M9, U3.
4. **IQ/OQ/PQ**: M7.
5. **Law, pages opened 2026-12-24.** ISO 13485:2016: edition 3, stage 90.93, confirmed 2025-10-31; the page shows no amendment and no revision project: true. ISO 9001:2026: edition 6, 16 September 2026: true. ISO 2859-1:2026: edition 3, 22 January 2026: true. QMSR in force 2 February 2026: true; service record list matches 820.35(b). DHF, DMR, DHR gone: comment 31 supports the sentence and the table. Technical amendments (90 FR 55978, 4 December 2025, 179 sections in 18 parts, in force 2 February 2026, no new requirements): not in the chapter; they only change references in other parts (e.g. 801.45(e) «design history file» → «design and development files»). Optional. Wording: «قانون متن استاندارد را…» should be «این مقررات». MDR/UDI: the chapter makes no statement, so nothing is false; search results (not the legal text) say four EUDAMED modules are mandatory since 28 May 2026: a fact for chapter 75, to be checked there.
6. **Change control**: S2, M7.
7. **Studio.** Solvable; 35 h, 45 h, 343 = 251 + 91 + 1, 552.0 (at least 551.57), 32.9 Hz, 45 %, 2.7 and 1.1 confirmed. **The converter claim is true**: 5 × 425.28 = 2126.4 kHz lies in the band, 2.5 kHz below nominal. Chapter 52 knew this and accepted it by height; chapter 55 saw it only because the thermometer cable carried it in. Correct: here W5, W6; **chapter 52** needs no number changed, but its self-test 3 (420 kHz) could name the wider band of chapter 55; chapter 55 nothing; chapter 54 does not mention the converter line.
8. **Safety**: S3, U2, W2.
10. **Deleted old text.** Documents: enough, except that obsolete copies must leave the workbench and the valid version must be at the place of work; add to rule 1 or 2 of lesson c. Suppliers: the plan says «supplier classes, audits → h», but h has no classes, no approved list, no audit. The old 61, 71 and 75 do not teach it either, so it is lost. Two sentences in h: control grows with what the part can do (cube, resin, relief valve against label); approve before the first purchase, look again after each fault. Complaints and audits: a table row each is enough if W4 is repaired and 75 takes complaints. ALCOA and Part 11 return in 61.

Outside this chapter: `chapters/47/_47-k-evidence.qmd:17` sends SSIM to @sec-ch56; SSIM is not here.

## References (special question 9)

| key | record | claim |
|---|---|---|
| iso13485_2016, iso9001_2026, iso2859_1_2026 | right | right |
| fda2026qmsr | right (read through a page summariser) | right |
| fda2026qmsrfaq | right | right (question 13) |
| fda2026mdsap | right | incomplete, M10 |
| ecfr2026part820, ecfr2026part11 | right, version 2026-12-01 | right |
| fda2024qmsrrule | right | right, comment 31 |
| ghtf2004validation | right, copy on another site | right; see M7 |
| fda2024z0945 | 12 records, 4371 devices, «Process control» | right; status still open |
| fda2021z2341 | 7 records, 102 units, 42 and 3.75 psi | say «احتمالاً»: the firm was still to inspect which units had the wrong valve |
| goglio2014moisture | right | M8 |

## Not checked
The paid texts of ISO 13485, 9001, 2859-1; the MDR text on EUR-Lex; the whole final rule (only comment 31, 63 and the rule text); strength of real glue on coated cubes. Edge stress assumes one glued face; no finite elements. My field model uses dipoles without recoil (agreement 1 %). Of the print I looked only at one contact sheet; layout is not reviewed (printed page 25 is half empty). The companion was read, not run. Residue on nickel and epoxy sensitisation: from memory.
