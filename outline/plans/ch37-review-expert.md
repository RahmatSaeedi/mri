# Chapter 37: expert review (RF safety, dosimetry, computational electromagnetics), 2026-12-24

**Counts: WRONG 4, MISLEADING 8, UNCLEAR 5, WISH 4.**
Own programs: `_render/review-ch37-expert/` (nothing imported from the companion). `fw.cpp`/`fw.py`: own field program in time
(C++, prescribed coil currents, metal tube); `qs.py`: quasi-static solver with cells of 10 and 5 mm; `heat.py`: own heat balance;
`nums.py`, `ports.py`: hand numbers, studio, ports.

## Answers to the special questions

**1. Opening answer.** The arithmetic is right. My own full-wave program with the same body shape and coil gives:

| 2.0 W/kg whole body | chapter | mine |
|---|---|---|
| hottest 10 g, no contact | 23.1 | 20.1 |
| contact 2 x 2 cm | 116.4 | 118.1 |
| contact 4 x 4 cm | 29.7 | 29.7 |
| rise 15 min, no contact / contact | 5.0 / 18.4 K | 4.7 / 18.7 K |
| contact without blood / flow x 3 | 23.7 / 12.0 K | 24.1 / 12.2 K |
| B1 in the belly | 1.83 uT | 1.86 uT |

This confirms the program, not the body: I used the chapter's shapes, so shape faults are shared. What decides:

| Change | Hottest 10 g at the contact | How |
|---|---|---|
| landmark: same contact moved to the middle of the coil | 118 -> **40** | full wave |
| 1 cm of fat across the contact | 118 -> 91, but hottest cell 138 -> 222 | full wave |
| contact 2 -> 3 -> 4 cm wide | 1 : 0.31 : 0.13 | quasi-static, 5 mm |
| cells 10 -> 5 mm | +22 % | quasi-static |
| tissue bridge 2 cm -> 0.5 cm long | -19 %, hottest cell +42 % | quasi-static, 5 mm |

The quasi-static solver has no waves and gives 3.5 times too much at the contact; I use it only for ratios.
Heat with fine cells (2.5 mm, scaled to the full-wave contact): 18 to 22 K with muscle flow, 13 to 15 K with skin flow after 15 min.

Published, opened: Tang 2021 (1.5 T, 1.3 cm2, 2 mm cells) 180 W/kg at the coil edge, and by position 29 to about 180; 52 degC after about 1 min.
Steckner and Chen, ISMRM 2017, abstract 2640: calves touching, hottest place over whole body = 86 (the chapter: 58), about 53 degC after 22 min
at 1 W/kg, 4.5 min at 1.5 W/kg and 1.5 min at 3 W/kg. They modelled a real case: Knopp 1996, third-degree burns at the
calves, 1.5 T, within the limits. Chen and Steckner, ISMRM 2018, abstract 4077: clasped hands above the head did NOT raise the hottest place.
So 116 W/kg is a fair middle value. The **time** is not: published models reach the same temperature about 3 to 15 times sooner (M1).

**2. Limits.** Table, partial body, 10 s, 25 degC, 120 W min/kg all agree with MHRA 2026. The text says that the IEC text was not seen. Two gaps: M2, M3.

**3. Two ports.** The 71:29 split is right for the **absorbed** watts of the two field directions (mine 70.7:29.3; an ellipse of 34 x 22 cm alone gives
(17/11)^2 = 2.4, that is 70:30). "16.6 kW in one port" is an **artefact** of two assumptions: W1 and W2. **Chapter 35 must not change**:
with ports placed symmetrically to the body, quadrature needs 11.7 kW per port, 12.0 with reflection. The sentence is in W2.

**4. Rules.** Correct as far as they go and marked as not sufficient. Missing: clothing with metal fibres, patches, tattoos, damp pads (M6).

**5. Supervision.** Agrees with 35 and 38 in substance, but the lesson never points to @sec-ch38 (U1).

**6. Low field.** Right: 10.3 V/m and 0.027 W/kg in the peak recalculated; 1.1 W/kg head mean at 47 mT is in Parsa and Webb. One WISH.

**7. Studio.** All printed SAR and T_R values recalculate. The port powers do not survive W1, and the recommended answer then breaks its own 12 kW limit.

**8. Data and handover.** At the end.

## WRONG

**W1 (WRONG)** `_37-s-studio.qmd`, data list and answer 3. Now: «فرض می‌کنیم اتلاف کابل و سیم‌پیچ هم به همین نسبت تقسیم شود.»
Problem: the loss in the copper follows the current of each port, not the heat in the body. In quadrature it is equal in both ports.
How I know: body share 0.60 (0.154) and 0.80 (0.110, from 1-(0.110/0.243)^2), equal coil resistance in both ports, `ports.py`:

| kW at the amplifier, 23.4 kW case, ports along the field directions | port 1 | port 2 | chapter |
|---|---|---|---|
| quadrature | 15.6 | 7.8 | 16.6 / 6.8 |
| most even | 8.2 | 11.4 (12.9 with reflection) | 8.8 / 9.9 |
| least heat | 4.8 | **13.5** (15.2 with reflection) | 5.1 / 11.8 |
| port 2 only | 0 | 22.0 | 19.2 |

So «کمترین گرما» needs more than 12 kW, and the recommended decision («با هر دو بازده در ۱۲ کیلووات جا می‌گیرد») is false. Correct together with W2.

**W2 (WRONG)** `_37-s-studio.qmd` answer 3 («ربعی 16.6 ... ممکن نیستند»), the other accepted answer, and scoring. Problem: it assumes that the two connectors lie exactly on the
front-back and left-right directions. Chapter 33 only says that they are 90 degrees apart. If both connectors sit 45 degrees from the
front-back line, a left-right symmetric body loads them equally: Q_body = [[0.28, 0.12], [0.12, 0.28]], quadrature 50:50. (That real coils
are often fed this way is from memory; the symmetry argument needs no source.)

| kW at the amplifier, connectors at 45 degrees | 11.9 kW case | 23.4 kW case |
|---|---|---|
| quadrature | 6.0 / 6.0 | 11.7 / 11.7 (12.0 with 3 % reflection) |
| most even | 10.1 / 0.3 | 19.5 / 0.2: not possible |
| least heat | 5.8 / 4.3 | 10.6 / 7.7 (10.9 / 8.0) |
| port 2 field only | 6.3 / 6.3 | 11.0 / 11.0 (11.5) |

Ready to paste, into the data list instead of the second bullet:
«درگاه ۱ و ۲ این فصل دو **راستای میدان**اند، نه لزوماً دو کابل. اگر دو کابل را ۴۵ درجه از خط جلو–پشت، یکی در هر سو، وصل کنیم، بدنی که دو پهلویش قرینه است هر دو را یکسان بار می‌کند. آنگاه راندن ربعی از هر تقویت‌کننده نصف توان را می‌خواهد. توان قله هر کابل، با اتلاف سیم‌پیچ که با مربع جریان متناسب است، در جدول آمده است.»
Then print the table above as data. Sentence for chapter 37 (h or studio) that settles chapter 35:
«سهم ۷۱ به ۲۹ درباره گرمای بدن در دو راستای میدان است. با دو کابل قرینه نسبت به بدن، همان راندن ربعی توان را ۵۰ به ۵۰ تقسیم می‌کند و دو تقویت‌کننده ۱۲ کیلوواتی @sec-ch35 درست به مرز می‌رسند، بدون حاشیه.»
New answer 3: with 23.4 kW, least heat fits (10.9), quadrature stands exactly at 12.0, most even does not fit. The recommended decision survives **only** with connectors at 45 degrees.
«یکنواخت‌ترین» must then lose its place as an accepted answer, or be limited to a smaller peak: 15 x sqrt(12/19.5) = 11.8 uT in the worst case.
«فقط درگاه ۲» does fit in power; it stays weak because it is not more even. Correct «نه در بدن بزرگ توان کافی دارد».

**W3 (WRONG)** `_37-j-answer.qmd` item 3 and answer 2 of its self-test, `_37-z-closing.qmd` summary. Now: «تماس کمتر از یک وات از ۱۳۵ وات را می‌گیرد».
The chapter's own model says 116 W/kg in ten grams = 1.16 W; the whole bridge region takes 1.5 W in mine. Only the hand calculation (0.7 W) is below one watt.
Correct: «تماس فقط حدود یک وات از ۱۳۵ وات را می‌گیرد.»

**W4 (WRONG)** `_37-n-examples.qmd` first example. Now: «در $110/0.89\approx123$ وات». 110 x 8.4/7.46 = 123.8. Correct: «$110\times8.4/7.46\approx124$ وات».

## MISLEADING

**M1 (MISLEADING)** `_37-f-degrees.qmd`, `_37-j-answer.qmd` item 2, summary. «۱۸ کلوین در ۱۵ دقیقه» and «حدود ۵ دقیقه به ۴۳» are the headline; that published models are far faster stands in one half-sentence. A reader can keep "five minutes are left". The 10 mm cells smooth the hottest point.
Add after the time to 43 in f and repeat the last sentence in the summary:
«این زمان را نباید مهلت دانست. خانه‌های ۱۰ میلی‌متری داغ‌ترین نقطه را صاف می‌کنند. در شبیه‌سازی‌های ریزتر، نقطه تماس بسیار زودتر به حدود ۵۲ درجه رسید: در یکی پس از حدود یک دقیقه با ۲ وات بر کیلوگرم [@tang2021contact].»

**M2 (MISLEADING)** `_37-b-averages.qmd`, «سیم‌پیچ فرستنده موضعی: سیم‌پیچی که کنار یک ناحیه می‌نشیند و خودش می‌فرستد». By this a head or knee transmit/receive coil is "local". MHRA A2.1.7 says the opposite: a *volume* coil includes the body coil «and most head and extremity local transmit/receive coils»; local means other coils, such as surface transmit coils.
Also «فقط» is too strong: section 3.3.3 of the same guide says that for the body coil whole-body and head SAR are limited «in combination with either the partial body SAR or local SAR».
Correct: «ولی جدول راهنما این حدها را زیر عنوان **سیم‌پیچ فرستنده موضعی** می‌آورد، مانند سیم‌پیچ سطحی‌ای که خودش می‌فرستد. سیم‌پیچ تنه و بیشتر سیم‌پیچ‌های فرستنده سر و زانو در این تعریف حجمی‌اند. متن همان راهنما در جای دیگری از SAR موضعی در کنار سیم‌پیچ تنه هم نام می‌برد؛ متن خود استاندارد را ندیده‌ایم و این اختلاف را داوری نمی‌کنیم.»

**M3 (MISLEADING)** f, j, z. The chapter ends in degrees but never says that limits in degrees exist. MHRA table A2.6: local tissue 38 (head), 39 (trunk), 40 degC (limbs), the same in Normal and First Level. `standards-safety.md` section 4 has the row; the data section mentions only the core rise. Add to f:
«همان راهنما برای دمای موضعی بافت هم حد می‌آورد: سر ۳۸، تنه ۳۹ و اندام‌ها ۴۰ درجه سلسیوس، در هر دو حالت کاری [@mhra2026mri]. کنسول این دما را اندازه نمی‌گیرد. در مدل ما، زیر بغل اسکن نخست از ۳۷ به ۴۲ می‌رسد؛ مدل ساده است و این داوری درباره یک دستگاه نیست، ولی نشان می‌دهد که ۲٫۰ روی کنسول جای این حد را نمی‌گیرد.»

**M4 (MISLEADING)** f and table of the answer: «جریان خون سه برابر» is presented as the reaction of the body. The contact is skin, and resting skin already has 106 ml/min/kg in the same database, 2.9 times muscle. So the row "x3" is also resting skin; mine with 2.9: 12.5 K.
Add: «پوست در حال استراحت هم تقریباً سه برابر ماهیچه خون می‌گیرد؛ پس برای تماس، بازه ۱۲ تا ۱۸ کلوین از یک عدد درست‌تر است.» Print «۱۲ تا ۱۸» in the answer and the summary.

**M5 (MISLEADING)** `_37-e-body.qmd` and scene: "contact of 2 x 2 cm" is in truth a **bridge of tissue 2 cm long** between hand and thigh, almost exactly ten grams, which gives the ten-gram mean its largest value. Lesson c says so, lesson e does not. The landmark is missing too, and it decides more than the tissue.
Add under the table: «تماس در مدل پلی از بافت است: ۲ سانتی‌متر دراز و $2\times2$ سانتی‌متر پهن، نه دو پوست که فقط به هم رسیده‌اند. جای آن هم مهم است: این تماس ۱۹ سانتی‌متر پایین‌تر از مرکز سیم‌پیچ و نزدیک حلقه انتهایی است. در حسابی مستقل، همان تماس در مرکز سیم‌پیچ فقط ۴۰ وات بر کیلوگرم گرفت.»
Better: the writer calculates the last case with the chapter's program as a row of the table. Tang 2021 also finds the largest value at the coil edge.

**M6 (MISLEADING)** `tbl-ch37-staff`. The named source has more: conductive fibres in clothing (5.3.5), medicinal patches (5.3.7, 5.5), tattoos (tell staff at once), regular checks of patients who cannot report. The review of Tang adds that a damp pad protects less. An engineer will take the table for the list. Add three rows:
«لباس | الیاف رسانا، قطعه فلزی | لباس مناسب که مرکز می‌دهد» ; «چسب دارویی، خالکوبی | چسب با لایه فلزی؛ نادیده گرفتن گرما در خالکوبی | روش مکتوب مرکز؛ بیمار فوری خبر دهد» ; «بیمار بیهوش یا آرام‌بخش‌گرفته | تکیه بر خبر دادن بیمار | وارسی دقیق‌تر کارکنان».
And below: «بالشتک خیس کمتر محافظت می‌کند [@tang2023rfreview].»

**M7 (MISLEADING)** `_37-z-closing.qmd`, Homann 2011 cited only for "5 mm is enough". The same abstract says that separating fatty tissue, water-rich tissue and lung is **essential** for the current paths, which our uniform body does not do. Correct:
«پژوهشی برای SAR موضعی خانه ۵ میلی‌متری را کافی، ولی جدا کردن چربی، بافت پرآب و ریه را ضروری دانسته است [@homann2011individual]؛ مدل ما هیچ یک را ندارد.»

**M8 (MISLEADING)** e and z: the capacitors are said to be absent, but only as a remark about power. They also make an electric field of their own at the end rings, where the contact lies; Tang names it as the main cause at the coil edge. Add to «آنچه این وارسی نشان نمی‌دهد»:
«میدان الکتریکی خازن‌های حلقه انتهایی هم در مدل نیست؛ تماس ما نزدیک همان حلقه است، پس گرما در دستگاه واقعی می‌تواند بیشتر باشد.»

## UNCLEAR

**U1** `_37-g-console.qmd`, last lesson part: no link to @sec-ch38. Add: «در @sec-ch38 این پایش به خط توقف سیمی وصل می‌شود، در کنار حد ۱۰ میلی‌ثانیه برای هر پالس. با ۲۴ کیلووات، حد ۱۰ ثانیه پس از ۰٫۲۶ ثانیه پر می‌شود. این نگهبان جلوی فرمان نادرست را می‌گیرد؛ سوختگی تماس در اسکنی عادی و زیر حد رخ می‌دهد و او آن را نمی‌بیند.» (0.26 s recalculated: 40/152.5.)

**U2** `_37-c-contact.qmd`: the hand circuit has only resistances. Displacement current lowers its impedance (364 to 296 ohm) and the loop adds about 120 ohm of reactance; together 83 becomes about 120 W/kg. The agreement "83 against 116" is therefore partly luck. Add: «القاوری حلقه و جریان جابه‌جایی را کنار گذاشته‌ایم؛ این حساب فقط مرتبه بزرگی را می‌دهد.»

**U3** e: a real case is missing; all three studies are simulations. Add (abstract opened): «یک مورد واقعی: در ۱٫۵ تسلا، بدون هیچ رسانای بیرونی و درون حدهای مجاز، تماس دو ساق سوختگی درجه سه ساخت. نویسندگان آن را بسیار نادر خواندند.» Source: Knopp and others, Radiology 1996;200(2):572-575, doi 10.1148/radiology.200.2.8685360 (needs `add_ref.py`).

**U4** c: «هیچ اندازه‌ای از تماس را نباید پذیرفتنی فرض کرد» is right, but the reader learns "smaller is always worse". Tang found less in ten grams for a one-cell contact. Add: «این رابطه تا جایی درست است که جریان ثابت بماند؛ تماس بسیار کوچک خود جریان را هم کم می‌کند، ولی نقطه‌ای کوچک را بسیار داغ می‌کند.»

**U5** `_37-h-ports.qmd`: «درگاه ۱/۲» is used for field directions. One sentence at first use: see W2.

## WISH

1. Bench: add the comparison that carries the idea: same train of 128 echoes at 47 mT, hottest ten grams 2.9 W/kg with 10 us pulses and 0.03 with 1000 us (Parsa and Webb, table 2, opened).
2. A stuck transmitter at the contact: 24 kW for 0.26 s gives about 0.7 K there; minutes, not milliseconds, make the burn.
3. The plan places numerical dispersion in lesson d; it is not in the text. One sentence (cells per wavelength) or correct the inventory.
4. Not every closed loop heats: hands clasped above the head, outside the coil, did not (ISMRM 2018, 4077). Useful after «حلقه», with the warning that this is no permission.

## Data: smallest set

Six files, 15.3 MB. `inside` can be rebuilt by `body()`. Only `touch` and `apart` need maps (figures of bodies, rise, sweep, points). Store four real numbers per cell as float16 (0.39 MB per body; quadrature values change by 0.03 % of the largest) and B1+ only in the belly (`plus` of the whole body costs 0.92 MB).
For the four other bodies store what the tables use: mean matrix, watts supplied, belly B1+ and a set of matrices that bounds the ten-gram maximum. That is about **1 MB**; all six maps in the short form are about 2.7 MB.
The test of ten grams by counting uses `touch` only; the watt balance needs only the mean matrix and `supplied`.

## Dropped from the old text, and handover

Rightly dropped or corrected: local limits for the body coil, edition 3, "ten-gram cube = thermal length", 2 uT for all implants, openEMS listing that cannot run. Not found again here: Second Level mode (belongs to 63), core-temperature limits (14 has them), IEC 62704-1 (never opened, rightly out).
`handover.json` has no value for these, which later chapters need:
- 33, 35: absorbed split 0.71 by field direction, 0.50 with connectors at 45 degrees; 12.0 kW per port. No change of 35 needed. 33 could say where its connectors sit.
- 34: nothing new; a receive coil that fails to detune is a source of burns and is not named in this chapter. One clause with @sec-ch34 in the cable lesson.
- 55, 58: test list: each port alone, both with two phases, "zero watts during a pulse is a fault", trip of the 10 s mean, trip of the watchdog.
- 56: hazards for the risk file: contact, cable, wrong weight, wrong body share, dead sensor, one port lost.
- 63: partial-body formulas, 10 s factor, 25 degC rule, 120 W min/kg, local tissue 38/39/40 degC, definition of volume and local coil. Its old table and its 39/40 row are wrong (`standards-safety.md`).
- 68: calibration of the coupler and of the power sensors per port.

## Not checked

- Errors of the slice test (1.51, 1.21, 1.14) and the count of 17 virtual observation points; muscle and wide body with my full-wave program; full wave with 5 mm cells (the machine was fully loaded).
- «سهم بدن» in the shell phantom taken from chapter 33. IT'IS values, Dempsey's table and Murbach's «۴ دقیقه» against abstracts only (they agree). IEC text not accessible.
- Papers read only as abstracts: Murbach (both), Yeo, El-Sharkawy, Homann, Eichfelder, de Greef, Knopp; all say what the chapter says, except the omission in M7. Tang 2021, Tang 2023, MHRA: text opened and searched, not read in full.
- Print: scene page and two overview sheets only.
- My contact at the coil middle was made by shifting the body 19 cm; the lower legs then leave the grid (65 kg instead of 67.6).
