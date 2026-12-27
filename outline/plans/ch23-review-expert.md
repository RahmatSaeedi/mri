# Chapter 23, review by the subject expert (builder of superconducting magnets)

**Counts: WRONG 3, MISLEADING 9, UNCLEAR 3, WISH 3.** The answer of the chapter (the slip, not the 0.5 mm) stands, under conditions that must be printed.
Own scripts: `_render/review-ch23-expert/` (`field.py`, `pos.py`, `map.py`, `slip.py`, `rest.py`, `former.py`); nothing imported from the companion.
Every turn is a loop at its real place. Sources, with raw text searched (no page-extraction tool): folder `dl/`.

## 1. Calculated again

| Quantity | Chapter | My route |
|---|---|---|
| 0.5 mm axial: peak to peak; without order 1; 1-2; 1-4 (ppm) | 403; 85; 28; 10 | 403; 85; 28; 10 |
| Orders 0 to 4 | -321, -211, -56, 5, 11 | -321, -211, -56, 5, 11 |
| Radius +0.5 mm; 95 turns x 10 um; last turn 1.5 mm; 2 mm axial | 157; 354; 558; 1600 | 157; 354; 558; 1611 |
| Outer layer; one turn 0.5 mm; one turn 0.04 mm; both ends 0.1 mm in | 7.2; 0.13; 0.01; 30 | 7.2; 0.13; 0.010; 30 |
| Displaced shield, axial (kN/mm) | 13.2 | 13.16 |
| Heat to the sharing temperature, 500 / 480 / 430 A (mJ/m) | 20.5 / - / - | 20.1 / 22.4 / 28.6 (own heat capacity of copper) |
| Table of formers, tension, band | - | all entries agree within 0.1 |
| Shorted turn, corner / middle, high-frequency limit | 19 / 39 % | 18.8 / 38.8 % |
| Resistances, L of main 3, 30 pieces, switch 5 W, 22 kJ, 8.5 L | - | agree |

Energy balance, short answers. **Force:** 2560 N/m is the largest force, right in size, but see M1 for its direction. **Work:** all of I·B·δ does become heat; the share η is
right as an idea, and about one half is natural for two similar surfaces. **Cooling:** neglected, which is fair for a wire in resin and a slip of about 0.1 ms.
**Chapter 21:** 0.0205 J/m is the same wire, field and temperature. But it is the heat to the END OF THE MARGIN, not the minimum quench energy (0.61 mJ in 2.0 cm, that is
0.031 J/m). Chapter 23 calls the first the condition for a quench. This is W1.

## 2. WRONG

**W1** `_23-j-training`, "نتیجه به فرض گرما چقدر حساس است؟"; `_23-b-slip`, conditions; table 23-sites. Now: «اگر فقط یک‌چهارم کار به سیم برسد … فقط یک کوئنچ در ۴۸۰ آمپر می‌ماند. در هر سه حالت، لغزش است که جلوی رسیدن به ۵۰۰ آمپر را در شارژ نخست می‌گیرد.»
Problem: true only for a long piece and for "margin spent = quench". Least slip (um) for a quench:

| | margin (ch. 23), η = 1 / 0.5 / 0.25 | smallest zone (ch. 21), 1 / 0.5 / 0.25 | own heat equation, η = 1, length 1 / 2 / 5 / 10 cm |
|---|---|---|---|
| 430 A | 15 / 30 / 60 | 21 / **41** / 82 | 84 / 47 / 21 / 16 |
| 480 A | 9.5 / 19 / 38 | 14 / 28 / **55** | 47 / 23 / 13 / 10 |
| 500 A | 7.8 / 16 / 31 | 12 / 24 / **47** | 37 / 18 / 10 / 8 |

(Heat equation: one wire, adiabatic, pulse 0.1 ms; steps of 12 % in the slip, 2.5 mm mesh. For another η divide by η.) So at η = 0.25 there is NO quench by chapter 21's own number, and
at 430 A with η = 0.5 the case is on the edge unless the piece is about 10 cm long. With 10 cm and η = 0.5 the story holds (32 um at 430 A, 20 at 480 A). Give the length.
Paste in b, second condition: «تکه لغزنده باید به اندازه کافی بلند باشد. گرمای لازم در @tbl-ch23-slip فقط سیم را به پایان حاشیه دمایی می‌رساند. برای کوئنچ باید ناحیه عادی از حدود ۲ سانتی‌متر بلندتر شود؛ کمترین انرژی آن در ۵۰۰ آمپر حدود ۰٫۶ میلی‌ژول برآورد شد (@sec-ch21-e-copper). در تکه‌ای ۱۰ سانتی‌متری، گرمای دو سر اثر کمی دارد و عددهای جدول به کار می‌آیند. در تکه‌ای یک‌سانتی‌متری، لغزش لازم چند برابر بزرگ‌تر است.»
Paste in j, story: «هر تکه را ۱۰ سانتی‌متر می‌گیریم.»
Paste in j, sensitivity: «اگر همه کار به سیم برسد، باز هم کوئنچ‌ها در ۴۳۰ و ۴۸۰ آمپر رخ می‌دهند. اگر فقط یک‌چهارم کار به سیم برسد، لغزش در ۴۳۰ آمپر بی‌اثر و در ۴۸۰ آمپر مرزی است: ممکن است آهنربا در همان شارژ نخست به ۵۰۰ آمپر برسد. پس خطرناک بودن لغزش ۴۰ میکرومتری به سهم گرمای سیم و طول تکه بستگی دارد. چون این دو را در کارگاه نمی‌دانیم، سیم را چنان نگه می‌داریم که لغزش آن از چند میکرومتر بیشتر نشود.»
(The last sentence has a source: Parizh 2017 asks for frictional movements limited "to a several-micron level".) Add 10 cm to ledger A-464 and to the table of data.

**W2** `_23-h-tests`, impulse test, figure 23-short, main idea, exercise 11. Now: «عیبی که در مقاومت ۰٫۰۲ درصد بود، اکنون ده‌ها درصد است.»
Problem: main 3 is no longer an inductor at the frequencies where this is true. 48 layers with 0.1 mm of insulation (relative permittivity 2.5 to 4.5) give an equivalent 6 to 10 nF; with 28.2 H the coil's own resonance is at
**about 300 to 400 Hz, below the 510 Hz of the turn**. An added capacitor lowers it further. There the inductance falls by 5 to 7 % (corner) or 10 to 15 % (middle), not 19 and 39; the frequency
of the ringing changes by half of that. The damping changes clearly, and Kirby 2014 indeed judges by the decay of the signal. The pulse test is still the right test.
Paste after the figure: «این منحنی فقط القاوری را نشان می‌دهد. سیم‌پیچ ۴۸ لایه ظرفیت خازنی هم دارد و با برآورد ما نزدیک ۳۰۰ تا ۴۰۰ هرتز خودش نوسان می‌کند. در این بسامد، یک دور معیوب القاوری را فقط ۵ تا ۱۵ درصد کم می‌کند، ولی چون در آن گرما تولید می‌شود، نوسان زودتر میرا می‌شود. این تغییر هنوز صدها برابر تغییر مقاومت است. پس هم بسامد و هم میرایی نوسان را با سیم‌پیچ قرینه سالم مقایسه می‌کنند.»
Exercise 11: use 100 and 104. Answer: «القاوری سیم‌پیچ دوم $(100/104)^2=0.92$ برابر است. کاهش ۸ درصدی با اتصال کوتاه یک دور سازگار است؛ میرایی دو نوسان نیز مقایسه و سیم‌پیچ پیش از رزین بررسی می‌شود.»

**W3** `_23-d-tension`, after figure 23-grip. Now: glass-epoxy is set aside because «در طرح ما با همان کشش، تنش لایه بیرونی اصلی ۱ و ۲ به ۱۱۷ و ۱۱۰ مگاپاسکال می‌رسد، بالاتر از حد».
Problem: "with the same tension" is an unfair test, and the conclusion for steel does not follow. With 40 MPa the glass-epoxy former gives 97, 90, 76 MPa in the three main coils and leaves 9.9, 11.0, 13.3 (1e-4): below the limit and MORE
grip than steel at 60 MPa (2.5, 3.4, 5.6). The shielding coil with a 10 mm steel band: 92 MPa, 9.5. The cited patent does the same: its coils are held "mostly by a stainless steel wire overwrap".
Paste: «این قالب نرم‌تر است و با کشش ۶۰ مگاپاسکال، تنش لایه بیرونی اصلی ۱ و ۲ به ۱۱۷ و ۱۱۰ مگاپاسکال می‌رسد. ولی چون با سرد شدن محکم‌تر می‌شود، به این کشش نیاز ندارد: با ۴۰ مگاپاسکال، تنش سه سیم‌پیچ اصلی کمتر از ۱۰۰ می‌ماند و ذخیره آن‌ها از قالب فولادی بیشتر است. در همان ثبت اختراع، بیشتر نیروی حلقوی را سیم فولادی پیچیده روی سیم‌پیچ تحمل می‌کند. گروه فولاد را انتخاب می‌کند، چون در برابر نیروی محوری ۳٫۹ مگانیوتنی سفت‌تر است؛ شیشه–اپوکسی نیز انتخابی ممکن است.»

## 3. MISLEADING

**M1** `_23-b-slip`, «کار نیرو در یک لغزش». At the point of 5.12 T the field is almost axial (Bz 5.03, Br 0.96 T; chapter 22, `f_conductor.txt`). So 97 % of the force presses the wire OUTWARDS, into 47 other layers. It can move 40 um along that force only if there is a gap. An axial slip there
does only 0.019 J/m, below 0.0205 even at η = 1. The places that are really loose, the ends of the layers, have |B| = 3 to 5 T; there the least slip along the full force is 10 to 25 um at η = 1 (median 15). The answer survives, as an upper estimate.
Paste after the 0.102: «این بیشترین کار ممکن است: در قوی‌ترین نقطه، نیرو سیم را به بیرون و روی لایه‌های بعدی می‌فشارد، پس سیم فقط وقتی در جهت آن می‌لغزد که پشتش فضای خالی باشد. در لبه لایه‌ها، که چنین فضایی محتمل‌تر است، میدان ۳ تا ۵ تسلاست و لغزش زیان‌آور تا سه برابر بزرگ‌تر می‌شود.»

**M2** The 430 and 480 A. It IS said in lesson j that they are assumed («این جریان‌ها فرض گروه‌اند») and in the data table. It is NOT said in the caption of figure 23-training, in the summary or in the main idea. As a picture of training it is fair in two points (each place slips and sits; the current climbs)
and too tidy in three: real places slip more than once, in steps; a quench itself warms and strains the winding and can loosen others; the next current is not always higher.
Caption: «آهنربا پس از دو کوئنچ، در شارژ سوم به ۵۰۰ آمپر می‌رسد. جریان لغزش هر تکه فرض گروه است، نه نتیجه محاسبه، و هر تکه پس از لغزش در جای تازه می‌ماند.»
Add after the figure: «آموزش واقعی این‌قدر منظم نیست: یک تکه ممکن است چند بار بلغزد، گرمای کوئنچ می‌تواند جای دیگری را سست کند و جریان کوئنچ بعدی گاهی کمتر از قبلی است.» (Toral 2015 shows such a step back for its small coil after warming.)

**M3** Joints, 31 against 26. **31 is right** for the coils of chapter 22 with pieces of at most 3 km. 26 is 76 km / 3 km rounded up: one string cut without regard to coils, and a ring without a switch. No set of eight separate coils can have it. But 31 is not a good design either:
Parizh 2017 says that in layer-wound coils "no more than two conductor pieces per coil can be used", and 3 km makes 6 in main 3. Two pieces per coil, up to 7.8 km, give 12 pieces and **13 joints**. The chapter states the rule and then keeps 31 in its sheet.
Paste in c: «پس ۳۱ یک برآورد بدبینانه برای بودجه مقاومت است. برای ساخت، گروه قطعه‌های حدود ۸ کیلومتری سفارش می‌دهد تا هیچ سیم‌پیچی بیش از دو قطعه نداشته باشد: ۱۳ اتصال.» Sheet: «۱۳ اتصال با قطعه‌های ۸ کیلومتری؛ حداکثر ۳۱ با قطعه‌های ۳ کیلومتری».
Chapter 21, ready changes (no conclusion changes): section 6.

**M4** Vacuum impregnation with a cure below 120 °C. Parizh 2017, the chapter's own source, warns that formvar may be precluded in vacuum-impregnated coils because they are "typically cured at temperature close to 200 °C"; formvar is allowed only if the epoxy stays at or below 120 °C. The decision is possible (Berkeley 1978 cured at 60 and 80 °C), but the reader must know that it excludes the usual resins.
Paste after the decision: «این انتخاب رزین را محدود می‌کند: مرور ۲۰۱۷ می‌گوید رزین‌های آغشتن در خلأ معمولاً نزدیک ۲۰۰ درجه پخته می‌شوند و لاک پلی‌وینیل فرمال آن را تحمل نمی‌کند [@parizh2017conductors]. یا باید رزینی با پخت کم‌دما برگزید، مانند رزین برکلی که در ۶۰ و ۸۰ درجه پخته شد، یا سیمی با عایق بافته.»

**M5** Switch of 20 ohm. The number is in US 5394130 ("a typical resistance of superconducting switch 10 is twenty ohms at 10K"), but for a switch of **Nb3Sn tape with bronze or brass, in a magnet without liquid helium**. The same sentence gives 0.5 W. The chapter puts it on a NbTi switch in helium and then explains the CuNi wire of the other patent (2.2 ohm).
20 ohm is reachable: by the data of US 4904970 (two parallel wires of 1.04 mm, 70/30 CuNi, 11.9 m each: 2.2 ohm, checked) it needs about 107 m of each.
Paste: «برای ولتاژ ۱۰ ولت، کلید ۲۰ اهمی را فرض می‌کنیم. ثبت اختراعی همین مقدار را برای کلیدی از نوار [Nb₃Sn]{.ltr} در آهنربایی بدون هلیوم مایع نام می‌برد [@us5394130switch]. با سیم مس–نیکل ثبت اختراع سال ۱۹۹۰، رسیدن به ۲۰ اهم حدود ۱۱۰ متر از هر یک از دو سیم موازی می‌خواهد.» Tag of `switch_open_resistance`: "assumed", note "Nb3Sn tape switch".

**M6** Place of the switch in the budgets. 5 W is far above the 0.4 to 0.75 W margin of the cooler of chapter 25, so during charging helium boils; nobody says so. One charge: switch 8.5 L, leads 1.9 L (chapter 25), wire losses up to 8 L (chapter 21, 21 kJ, upper estimate), heater not counted.
Paste in g after the table: «توان ۵ وات از حاشیه سردساز @sec-ch25 بسیار بیشتر است؛ پس هنگام شارژ هلیوم تبخیر می‌شود. کلید ۸٫۵، رابط‌های جریان حدود ۲ و گرمای خود سیم حداکثر ۸ لیتر تبخیر می‌کنند، بدون گرمای گرم‌کن. در برابر حدود ۱۵۰۰ لیتر موجودی این مقدار کم است. در کار عادی گرم‌کن خاموش است و کلید گرمایی نمی‌سازد.»
Chapter 24 must hear: 10 V stands on any protection path during charging, so that path must not conduct at 10 V; and 20 ohm x 500 A = 10 kV without it.

**M7** `_23-f-joint`: "smallest resistance 3e-15 ohm, 700 times better". This needs readings that repeat to 0.1 % of 12.5 mT, that is 12.5 uT. The same lesson demands a background field of 1 T; there it is 12.5 ppm of what the Hall sensor sees, for 10 hours. Not realistic with one Hall sensor.
Paste: «این عدد برای میدان زمینه صفر است. در میدان زمینه یک تسلا، ۰٫۱ درصد میدان حلقه فقط ۱۲٫۵ قسمت در میلیون میدانی است که حسگر می‌بیند؛ پس تغییر میدان زمینه و رانش حسگر حد واقعی را بدتر می‌کنند و باید جداگانه سنجیده شوند.»

**M8** `_23-e-resin`, volume of resin 0.84 and 5 mm³. Same slip as W1: 0.205 mJ is the margin of 1 cm, a quench needs about 0.6 mJ. Volumes 2.5 and 15 mm³, and only if ALL the elastic energy reaches one wire.
Paste: «برای کمترین انرژی کوئنچ، حدود ۰٫۶ میلی‌ژول، انرژی $2.5\ \mathrm{mm^3}$ رزین کافی است … با آن عدد، حجم لازم حدود ۱۵ میلی‌متر مکعب است. در عمل فقط بخشی از انرژی به سیم می‌رسد، پس حجم ترک‌خورده باید بزرگ‌تر باشد.» Drop the grain of rice.

**M9** Aluminium. «قالب آلومینیمی پیش از رسیدن به جریان کامل از سیم‌پیچ جدا می‌شود» is right for this model, 20 mm and 60 MPa, and robust: with a winding contraction of 0.280 to 0.315 % main 3 keeps -4.9 to -1.4. But the steel result of the shielding coil is not: -1.8 to +1.7, which is one more reason for the band.
The reader must not conclude that aluminium is unusable: US 4682134 names aluminium for the form, at 138 to 276 MPa of tension.
Paste: «این نتیجه برای قالب ۲۰ میلی‌متری و کشش ۶۰ مگاپاسکال است. با کشش بیشتر یا نوار بیرونی، قالب آلومینیمی نیز به کار رفته یا پیشنهاد شده است [@us4682134winding].»

## 4. UNCLEAR

**U1** Contraction 0.299 % of the winding: value of Toral's table 2, along the wire, for a smeared winding with 94 GPa; 125 GPa is the bare wire (table 1). Using 125 on the metal area is consistent; say so in the data table: «۱۲۵ برای خود سیم؛ سیم‌پیچ با عایق، ۹۴».
**U2** Strength 90 MPa of resin at 77 K: the source ASSUMES twice the room value, and elsewhere says it "can exceed 100 MPa". «برآورد» is there; add «و در جای دیگر بیش از ۱۰۰ را ممکن می‌داند».
**U3** Cosmus 2011 says joints below 1e-11 ohm "are required", not that good joints have it. Write: «در صنعت برای هر اتصال مقاومتی کمتر از ۰٫۰۱ نانواهم می‌خواهند»، as chapter 20 does.

## 5. WISH, and safety

**S1 Safety (the most important of the wishes).** Good: resin, tensioned wire, lifting, 154 V and the sudden cut of 0.5 A, switch. Too weak: «این کارها با فلز مذاب، سرب یا اسید انجام می‌شود». Hydrofluoric acid is named in the table without a word on its danger, and vacuum is missing. Paste as a warning box in f:
«**سرب، فلز مذاب و اسید.** سرب و بیسموت مذاب در حدود ۴۰۰ درجه می‌سوزاند و دود و گرد سرب سمی است؛ کار زیر هود، با حفاظت چشم و پوست و بدون غذا در محل انجام می‌شود. قطره آب در فلز مذاب آن را پرتاب می‌کند. اسید هیدروفلوئوریک از پوست می‌گذرد و سوختگی آن، حتی اگر در آغاز دردی نداشته باشد، می‌تواند کشنده باشد. این اسید فقط در آزمایشگاهی با آموزش، پادزهر و برنامه امداد ویژه خودش به کار می‌رود. این فصل دستور هیچ یک از این کارها نیست.»
In e, resin box, add: «قالب زیر خلأ بار فشار جو را تحمل می‌کند و ممکن است فرو بریزد؛ رزین داغ زیر فشار نیز از نشتی بیرون می‌پاشد.» (Both from memory, standard practice.)
In h, high voltage: add «پیش از دست زدن، دو سر سیم‌پیچ و خازن را به هم و به زمین وصل می‌کنند و وصل نگه می‌دارند.»

**S2** Buckling of the former: a long steel tube of 20 mm at 0.49 m buckles at about 3.7 MPa, below the 4.8 MPa of the text. The coil is short, the pocket walls stiffen it, and a wound-on wire does not press like a fluid, so this does not condemn the design; but «باید کمانش نکند» deserves: «لوله‌ای بلند با این ضخامت زیر فشار سیال حدود ۴ مگاپاسکال کمانش می‌کند؛ پس دیواره شیارها باید قالب را تقویت کنند.»

**S3** Graded tension (old text) is kept in one sentence; enough.

## 6. Neighbouring chapters: ready text

**Chapter 21**, `_21-g-index`, table: count «31 | 257», total resistance «$<3.1\times10^{-10}$ | $6.4\times10^{-6}$», drift «$<0.013$ | 260». Add below: «هر سیم‌پیچ قطعه‌های خودش را دارد و کلید جریان پایا نیز یک جزء حلقه است؛ شمارش در @sec-ch23-c-winding است.»
`_21-m-examples`: «۲۹ اتصال دیگر»; $R=2\times2\times10^{-9}+29\times10^{-11}=4.29\times10^{-9}$; $1.7\times10^{-7}$ stays; «۳۰ اتصال دیگر» in the step. Answer in `_21-z-closing`: $R=2.30\times10^{-9}$ and 0.094 ppm/h; «فقط به اندازه ۶ درصد حد». Read the count by name (`clinical_joint_count`).

**Chapter 25 (closed)**, `_25-f-leads`: no number is wrong, but «برای ۱٫۲ ساعت شارژ، بهای کمی است» counts only the leads. Replace by: «برای ۱٫۲ ساعت شارژ حدود ۲ لیتر است. کلید جریان پایا و خود سیم نیز هنگام شارژ گرما می‌سازند (@sec-ch23-g-switch)؛ همه با هم حدود ۲۰ لیتر، در برابر موجودی ۱۵۰۰ لیتری مقدار کمی است.»
**Chapter 22 (closed):** nothing wrong found for this chapter; forces, stresses, coil lengths and 10 V agree.

## 7. Sources

Opened in raw text and in agreement: US 4904970, 4584547, 4800354, 4682134, 9324486 (one to six quenches; also 2000 L of helium per training, worth a mention), Toral, Kirby, Daly, Bertsch, Green, Boulant, Cosmus, Jimeno (`manso2022accessible`: several hundred ppm), OSHwiki (gloves). Parizh through the open text of PMC: tolerance 10 um, half a turn, 1 T for 3 T magnets, 130 °C, two pieces per coil: all there.
More than the source: M4, M5, U3. A patent proves a claim, not a practice; the chapter says so.

## 8. Not checked

Brittles thesis, Mousavi, Wilson slides, Chen, SuperPower: not opened by me; so $10^{-13}$ ohm at 468 A, the 400 °C limit of the filaments and "training may be lost on warming" (Wilson) rest on the writer. The lateral force: only by Laplace from my axial value. Slip simulation: one wire, no neighbours, no insulation layer, copper resistivity in field approximated.
Capacitance of main 3: estimate for a dry layer winding, permittivity from memory. Pages were seen only as overview sheets 1 and 2, not at full size; the code of `coil.py` was read, not run. Hazards of lead and hydrofluoric acid: from memory.
