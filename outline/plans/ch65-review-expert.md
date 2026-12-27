# Chapter 65, expert review (2026-12-24)

**Counts:** WRONG 2, MISLEADING 9, UNCLEAR 4, WISH 6. Own programs: `_render/review-ch65-expert/` (`own.py` pipe and leak, `warm.py` heating against the maker's table, `room.py` layers, jet, door, sensor). Opened sources: `_render/review-ch65-expert/dl/`.

The arithmetic is right: I reproduce every main number. What needs work is what the numbers are said to mean: the time of the pressure peak rests on one heat transfer formula used outside its range, the CERN test nearest to the story is left out, one reference points to a different paper, and two safety matters (the trapped person, the pressure on the door) are missing or can be misread.

## Answers to the nine questions

**1. The answer: confirmed.** Own program (other energy step, own steel heat capacity):

| | chapter | own |
|---|---|---|
| peak in the vessel, clear / 30 % covered / half covered | 80 / 129 / 228 kPa | 79.7 / 129.0 / 227.5 |
| leak, clear / covered | 4.7 / 6.5 kg | 4.66 / 6.46 |
| share, volume, mean oxygen | 3.5 %, 39 m³, 15.9 % | 3.49 %, 38.8 m³, 15.9 % |
| below 18 % at 2.6, 1.5, 0.5 m; alarm | 5, 13, 23; 17 s | 4.9, 13.2, 23.2; 17.4 s |

Other plausible inputs, one at a time (30 % covered): sharp edge 0.62 → 7.5 kg; no contraction → 5.4; discharge 0.8 → 8.6; weaker heating → 6.6 to 7.4; joint at the magnet → 7.7; at 10 m → 5.2. So **about 5 to 9 kg, 30 to 50 m³, 14.5 to 17 %** for the same opening. The size of the opening matters more than all of these.

The hidden fault is realistic. Real records: water frozen in a bend, bore too small (Scotland 2003), burst disk not to specification (Philips 2018). MHRA asks for gas-tightness of all joints, "including the connection to the magnet". I found no published report of a displaced sleeve; the chapter does not claim one. The opening is small: the maker's joint has a gap of 10 to 32 mm all round, 80 to 250 cm² for a 250 mm pipe. The story opens 4 to 13 % of it.

**2. The pipe.** Both are right for their assumptions; Ch 24 gives a lower figure because its gas does not warm. The direction (warm pipe costs more) is safe. **The value 80 kPa and "3 s before the largest flow" are not** (M1). No choking at the outlet in the base case (252 m/s against about 390 m/s at the peak). Friction matters little (f 0.015: 76 kPa). Wall 0.89 to 3.18 mm: 63 to 104 kPa. The losses of neck, valve and burst disk are not in the model, so the real vessel pressure is higher.
Does it endanger the vessel? **The book cannot say**: Ch 25 gives buckling pressures of the vacuum shells, but nowhere the permitted pressure of the helium vessel. 80 kPa lies above the 50 kPa valve and below the 140 kPa disk of the patent quoted in Ch 24. Texts for Ch 24, 25 and 28 are below.

**3. The room.**

| Survives | Only an example |
|---|---|
| mean oxygen about 14.5 to 17 % for this opening | 13, 17 and 23 s |
| the jet is dangerous from the first second, whatever the pressure | the reach of 10 m: 7 to 13 m (M4) |
| the lagging monitor sounds after the layer of the opening is below 18 % | the order ceiling, nose, floor: depends on height and direction of the opening (M3) |
| fresh cold mixture is within about 6 % of the density of air, 5 to 20 % oxygen | 0.003 m²/s, "nearly still": impossible beside this jet (M3) |

Density and fog are told rightly: 40.5 K for equal density, mixture 0.96 at 15 % oxygen, −41 °C, all confirmed. Pure cold helium sinks, the mixture spreads, warm mixture rises. MHRA adds that the fog "eventually clings to the ceiling". Measurements: M2.

**4. Boil-off: same case.** 98 L/day × 0.7494 = 73.4 m³/day. Ch 25 multiplied a rounded 100 L. Change Ch 25, `_25-j-hold.qmd:80`: «روزی حدود ۷۵ متر مکعب» → «روزی حدود ۷۳ متر مکعب».

**5. Oxygen.** Effects agree with EIGA table 1; 18, 19.5 and 20 % with MHRA; fatality factor 10⁻⁷ at 18 % and 1 at 8.8 % with SLAC. The helium error of the monitor is **understated** (W1). One place reads as a permission: exercise 6a (U1).

**6. The button.** Supported by a maker. The GE notice behind the Medsafe record describes a test of battery and of heater circuits A and B, each with its own lamp, separate from the button. But it is a **test by hand, done by the site**, not a continuous alarm (M7). The text of IEC 60601-2-33 is not open; the preview says only that edition 4 has rules for the unit. The chapter does not cite IEC here, which is right. It agrees with Ch 24 and 62. For the trapped person it does not yet agree with Ch 24 and with M6 of the Ch 63 review (M5).

**7. Dangerous sentences:** M5, M6, U1. No procedure for filling, discharging or entering was found. Missing: pressure on the door, and that patients who cannot walk need a plan for **this** magnet room before the first scan (named once, in a callout; enough with Ch 66). Nitrogen: V2.

**8. Bench magnet: agrees with Ch 26** (85 N, 610 N, 0.60 m, 1.32 m, implants, dust), except one unlike comparison (M8).

**9. References:** table at the end.

## WRONG

**W1 (WRONG)** `_65-g-monitor.qmd:17` and `@oldham2004sensors`. Now: «پژوهشی در آزمایشگاه [Oak Ridge]{.ltr} هم در برخی حسگرها همین جهت خطا را دید … [@oldham2004sensors]». Problem: the link `stacks.cdc.gov/view/cdc/196424` opens a NIOSH paper on **carbon monoxide at Lake Havasu** (Dunn et al.). The words Oldham, helium and oxygen sensor are not on the page, and a search for the title did not find the abstract. A better, open source exists: Mahoney et al., PAC 2001, pp. 636-638, doi 10.1109/PAC.2001.987590, https://www.osti.gov/servlets/purl/791555 (I read all three pages). In a real helium spill at Jefferson Lab the fixed ceiling monitors never went below 18 %, while portable ones read about 16 % beside them. On the bench the capillary cells erred **more** than the square root rule: exponent 0.65, not 0.5.
What changes (own calculation, exponent 0.65): true 19.5, 18, 16, 14, 12 → reading 20.3, 19.6, 18.5, 17.4, 16.2; a reading of 19.5 then means **17.9 %**, not 18.5 %; a reading of 18 means about 15, not 16.
Corrected: «آزمایشگاه [Jefferson]{.ltr} همین خطا را در یک آزمایش رهاکردن هلیوم دید: حسگرهای مویین ثابت سقف هیچ‌گاه کمتر از ۱۸ درصد نشان ندادند، در حالی که حسگرهای همراه، در همان محل، حدود ۱۶ درصد نشان می‌دادند. در اندازه‌گیری بعدی، خطای این حسگرها از قاعده بالا هم بزرگ‌تر بود [@mahoney2001helium].»
And line 25: «وقتی چنین حسگری ۱۹٫۵ نشان می‌دهد، در هوا فقط حدود ۱۸ تا ۱۸٫۵ درصد اکسیژن مانده است: ۱۸٫۵ با قاعده سازنده و ۱۷٫۹ با اندازه‌گیری آزمایشگاه [Jefferson]{.ltr}.» Follow in the summary table, the data table, self-test 2 («حدود ۱۵ تا ۱۶ درصد») and example 3 (add «با قاعده سازنده»). Delete `oldham2004sensors`.

**W2 (WRONG)** `_65-c-warm.qmd:65`. Now: «آن آهنربا، جریان هلیوم آن و روش سازنده با ما یکی نیست و سازنده جریان را ننوشته است.» The notes under the same table give it indirectly: 13 MJ, and 90 % of the helium assumed out within 30 s. That is a mean of about 5.6 kg/s for 1500 L; our flow has a mean of about 9 and a peak of 11.8. With our flow stretched to that duration my program gives 36 kPa, so 46 from the table is of the same size.
Corrected: «آن آهنربا با ما یکی نیست. سازنده فرض کرده است که ۹۰ درصد هلیوم در ۳۰ ثانیه بیرون می‌رود؛ برای ۱۵۰۰ لیتر، این میانگینی حدود ۵٫۶ کیلوگرم بر ثانیه است، در حالی که جریان ما در اوج ۱۱٫۸ است. حجم هلیوم آن آهنربا در نقشه نوشته نشده است.»

## MISLEADING

**M1** `_65-c-warm.qmd`, figure caption, table, key idea; `_65-z-closing.qmd` summary. Now: «بیشترین فشار ۳ ثانیه پیش از بیشترین جریان می‌آید». The Dittus-Boelter formula is for walls not much hotter than the gas. Here the ratio of the temperatures is 29 at the inlet. The usual correction for strongly heated gas is a power of T_wall/T_gas between about −0.3 and −0.5 (from memory; NASA and later papers found in a search confirm that a correction is needed and that its exponent is not universal). Results:

| heating | clear: kPa at s | covered: kPa, kg | growth of the loss per metre, 1st to 3rd zone |
|---|---|---|---|
| chapter | 80 at 5.5 | 129, 6.5 | 3.3 |
| × 0.65 | 71 at 6.3 | 114, 6.8 | 2.9 |
| exponent −0.3 | 66 at 7.0 | 106, 7.0 | 2.7 |
| exponent −0.5 | 53 at 8.0 | 85, 7.4 | 2.05 |
| maker's table | | | **2.7** |

The maker's own table fits the weaker heating better. With the weakest one the peak comes only half a second before the largest flow. What holds in every row: more than twice the 24 kPa of cold gas, peak not after the largest flow. The answer in the room hardly changes.
Corrected, after the table of the pipe: «این عدد به ضریب انتقال گرما وابسته است. رابطه‌ای که به کار بردیم برای دیواره‌ای است که کمی گرم‌تر از گاز باشد؛ اینجا دیواره در آغاز ۲۹ برابر گرم‌تر است و گرما احتمالاً کندتر می‌رسد. با گرمای کمتر، در حساب ما، بیشترین فشار ۵۰ تا ۷۵ کیلوپاسکال می‌شود و نیم تا دو و نیم ثانیه پیش از بیشترین جریان می‌آید. دو نتیجه در همه این حالت‌ها می‌ماند: فشار بیش از دو برابر مقدار گاز ۱۰ کلوین است، و دیرتر از بیشترین جریان نمی‌آید.»
Key idea, last sentence: «افت فشار با دمای ورودی، برای چنین لوله‌ای، فشار را به نصف یا کمتر از یک‌سوم نشان می‌دهد.»

**M2** `_65-f-room.qmd:58`. Now: «نشت داستان، تا ۰٫۵ کیلوگرم بر ثانیه، میان دو آزمایش [CERN]{.ltr} است.» The paper has **three** tests, and the omitted one (0.32 to 0.34 kg/s, helium at 15 K) is the nearest: the story leaks 0.35 kg/s on average. There the oxygen fell by no more than 2 points except beside the release (about 10 points), and stayed above 18 % near the floor; the authors speak of a "safe" volume there. The reader must hear this, and why it does not carry over: the tunnel had 18,000 m³ of fresh air an hour, 5 m³/s.
Corrected: «در آزمایش سوم، با حدود ۰٫۳۴ کیلوگرم بر ثانیه و گاز ۱۵ کلوین، اکسیژن فقط کنار محل خروج زیاد کم شد، حدود ۱۰ واحد درصد، و نزدیک کف بیشتر از ۱۸ درصد ماند. این آزمایش از نظر جریان به داستان ما نزدیک‌تر است، ولی در تونل هر ساعت ۱۸ هزار متر مکعب هوای تازه می‌گذشت: ۵ متر مکعب در ثانیه. اتاق بسته ۱۴۲ متر مکعبی چنین هوایی ندارد. پس از این آزمایش نمی‌توان نتیجه گرفت که هوای نزدیک کف اتاق امن است.»

**M3** `_65-f-room.qmd`, table of times and key idea. The five rows look equally possible. They are not. The jet carries a momentum flow of about 106 N (0.52 kg/s at 205 m/s) and draws in 10 to 16 kg of air per second within 3 to 5 m; that is all the air of the room in 11 to 18 s. Mixing near 0.003 cannot exist beside it; 0.3 to 1 is likelier than the 0.1 of the story (my estimate). Then the nose falls below 18 % at about 11 s, only 2 to 5 s after the ceiling. Also the first place depends on where the opening **points**: one on the underside of the pipe blows at the heads of people.
Corrected, after «هر حرکتی در اتاق آن را پایین می‌آورد»: «خود جت هم چنین حرکتی می‌سازد: در اوج نشت، در ۳ تا ۵ متر نخست، هر ثانیه ۱۰ تا ۱۶ کیلوگرم هوا را با خود می‌کشد، یعنی همه هوای اتاق در کمتر از ۲۰ ثانیه. پس ردیف‌های پایین جدول محتمل‌ترند و ردیف نخست فقط یک مرز حساب است. جهت روزنه را هم نمی‌دانیم: اگر رو به پایین باز شود، نخستین جای خطرناک ارتفاع سر افراد است، نه سقف.»

**M4** `_65-f-room.qmd`, jet. Now: «ضریب ۰٫۲۴ میانه مقدارهای گزارش‌شده، ۰٫۲۱ تا ۰٫۲۷، است» and «تا ۱۰ متری کمتر از ۱۸ درصد». The same table 2 gives **0.313 and 0.316 for helium jets from a hole in the side wall of a pipe**, which is exactly our case; the range quoted is for nozzles, plates and straight pipes. With 0.313: 14 to 15 % at 3 m (not 13), 18 % reached at 7 to 9 m (not 11). Own check from mass and momentum: effective diameter 5.2 cm against 5.9, same size.
Corrected: «ضریب ۰٫۲۴ برای جت از نازل یا لوله راست است (گزارش‌ها: ۰٫۲۱ تا ۰٫۲۷). برای روزنه‌ای در دیواره لوله، همان پژوهش حدود ۰٫۳۱ یافت: جت زودتر رقیق می‌شود.» and «پس روی خط میانی، از همان ثانیه‌های نخست تا ۷ متر یا بیشتر، اکسیژن کمتر از ۱۸ درصد است؛ اتاق ۷ متر طول دارد.»

**M5 (dangerous if followed)** `_65-i-button.qmd:23`. Now: «پاسخ به هلیوم نیست. اگر گاز به اتاق آمده یا هشدار اکسیژن روشن است، دکمه گاز بیشتری می‌سازد. پاسخ، بیرون رفتن همه است.» A reader may hold back while a person is pinned and the oxygen alarm sounds. MHRA: danger to life or limb, press. ACR: "when in doubt" quench.
Corrected: «**پاسخ به هلیوم نیست.** اگر گاز به اتاق آمده یا هشدار اکسیژن روشن است و کسی به آهنربا گیر نکرده، دکمه فقط گاز بیشتری می‌سازد؛ پاسخ، بیرون رفتن همه است. **اگر جان یا اندام کسی به سبب میدان در خطر است، این جمله دلیل نزدن دکمه نیست:** دکمه را باید زد و رویه نجات مرکز را اجرا کرد (@sec-ch24-j-button).»

**M6 (danger missing)** The pressure on the door is nowhere in the chapter, though it can stop people from leaving. Own numbers for the story: about 0.9 m³/s of air must leave the room. Through 0.05 m² of gaps that needs about 600 Pa, 1200 N on a door of 2 m²; through 0.25 m², 24 Pa and about 50 N. Ready, for lesson f before the last callout:
«##### در اتاق {.unnumbered}
گاز تازه هوای اتاق را بیرون می‌راند: در داستان تا حدود ۰٫۹ متر مکعب در ثانیه. اگر راه خروج هوا فقط چند درز با سطح ۵۰۰ سانتی‌متر مربع باشد، فشار اتاق حدود ۶۰۰ پاسکال می‌شود و بر دری ۲ متر مربعی ۱۲۰۰ نیوتن نیرو می‌آورد. دری که رو به داخل باز می‌شود دیگر باز نمی‌شود. با خروجی فشاری به سطح ۰٫۲۵ متر مربع این نیرو حدود ۵۰ نیوتن است. به همین علت راهنما می‌خواهد در تا بیرون رفتن آخرین نفر باز بماند [@mhra2026mri]، و اتاق خروجی فشار جدا از در لازم دارد (@sec-ch54-j-people). اندازه آن را سازنده تعیین می‌کند.»
Add a row to the new report table: «خروجی فشار اتاق و باز شدن در | راه بسته هوا، دری که با فشار گیر می‌کند».

**M7** `_65-i-button.qmd:32` and the row in `_65-j-answer.qmd`. Now: «هر نقص را با هشدار خبر دهد. روش آزمون هر دستگاه را سازنده آن تعیین و خدمه او اجرا می‌کنند.» In the maker's own notice the fault shows only when someone tests, and the **site** is asked to run the four steps; if a lamp stays dark, stop using the system and call. Between two tests the fault stays hidden: the lesson of the chapter again. Source: GE Healthcare, notice 60876, https://moph.gov.lb/userfiles/medical_care/MRUConnection.pdf (opened).
Corrected: «واحد یک سازنده برای باتری و هر یک از دو مدار گرم‌کن کلید آزمون و چراغ جدا دارد، و سازنده از خود مراکز خواست این آزمون را انجام دهند و اگر چراغی روشن نشد، دستگاه را کنار بگذارند و خبر دهند [@ge2015mru]. این آزمون دکمه خاموش کردن میدان نیست. ولی میان دو آزمون، خرابی باز هم پنهان است. این که چه کسی، با چه روشی و هر چند وقت آزمون می‌کند، در دستور سازنده همان دستگاه است.» Ch 24 (`_24-j-button.qmd:7`) says «خدمه سازنده باید … دوره‌ای»: add «و مرکز، هر جا که دستور سازنده از آن می‌خواهد».

**M8** `_65-l-bench.qmd:22`. Compares two different lines: 0.60 m is the 0.9 mT line, 1.32 m the 0.5 mT line. Corrected: «اگر همه مکعب‌ها هم‌جهت در جعبه باشند، خط ۰٫۵ میلی‌تسلا تا ۱٫۳۲ متر می‌رسد؛ برای آهنربای کامل همین خط در ۰٫۶۶ متری است.»

**M9** `_65-d-leak.qmd` and the range table. (a) 129 kPa over the atmosphere is 230 kPa absolute, **just above the critical pressure of helium, 227 kPa**. There is no boiling or latent heat there, so the flow of Ch 24 (power over a constant latent heat) no longer holds. (b) The row «جریان هلیوم دو برابر» with the covered outlet means about 350 kPa in the vessel; a disk set for 140 would have burst long before.
Ready, after the paragraph on the half-covered outlet: «در ۱۲۹ کیلوپاسکال بیشتر از فشار جو، فشار مطلق مخزن حدود ۲۳۰ کیلوپاسکال است؛ نزدیک فشار بحرانی هلیوم، ۲۲۷ کیلوپاسکال، که بالاتر از آن مایع و بخار از هم جدا نیستند. جریان @sec-ch24 با گرمای نهان ثابت حساب شده است. پس در این حالت و بالاتر از آن، عددها فقط بزرگی را نشان می‌دهند.» Under the range table: «در ردیف جریان دو برابر، فشار مخزن در مدل به حدود ۳۵۰ کیلوپاسکال می‌رسد؛ مخزن شاید پیش از آن آسیب ببیند.»

## UNCLEAR

**U1** Exercise 6a gives 19.8 %, above the alarm level, and stops; a reader can take it as "fan on, room fine". Add to the answer: «۱۹٫۸ هشدار نمی‌سازد، ولی اجازه ورود هم نیست: راهنما ورود به کمتر از ۲۰ درصد را توصیه نمی‌کند، این عدد میانگین است و نشت هنوز ادامه دارد.»

**U2** The story puts the isolating joint 3 m from the magnet. The maker quoted for it allows only one joint in the magnet room, **at the magnet interface**. Add: «در نقشه آن سازنده، این اتصال درست کنار آهنرباست؛ در داستان ۳ متر دورتر است. در محل آهنربا فشار بیشتر است و همین روزنه ۷٫۷ به جای ۶٫۵ کیلوگرم گاز می‌داد.»

**U3** Stooping. The chapter rightly calls no height safe, but MHRA and ACR both tell people to keep low **while leaving**, and Ch 24 repeats it. Without a word the chapters seem to disagree. Add in lesson e, after «هیچ ارتفاعی را نباید ایمن دانست»: «راهنما می‌خواهد افراد هنگام بیرون رفتن خم شوند [@mhra2026mri]. این کار شاید هوای بهتری بدهد، ولی فقط برای راه خروج است و ماندن را ایمن نمی‌کند.»

**U4** «فشار مخزن» in all tables is pipe plus inlet loss. Add to the caption of the warm-pipe table: «افت فشار گلوگاه، شیر و صفحه پاره‌شونده در آن نیست؛ فشار واقعی مخزن بیشتر است.»

## WISH

- **V1** Say how small the opening is: «در آن نقشه، فاصله دو لوله زیر غلاف ۱۰ تا ۳۲ میلی‌متر است. اگر همه غلاف بیفتد، سطح باز ۸۰ تا ۲۵۰ سانتی‌متر مربع می‌شود: ۸ تا ۲۵ برابر روزنه داستان.»
- **V2** Nitrogen vessels are not mentioned, though MHRA names nitrogen with helium: «ظرف نیتروژن مایع همین خطر را دارد. گاز سرد آن سنگین‌تر از هواست و در جاهای پایین جمع می‌شود.» (EIGA 5.3 for cold gas in low places.)
- **V3** After a long loss of power a bath magnet can quench by itself, perhaps after a week (ACR manual). It belongs beside the paragraph on the failed cooler.
- **V4** SLAC takes the **lowest** oxygen reached, not the mean. Good support for the chapter: «این راهنما کمترین اکسیژن را به کار می‌برد، نه میانگین را.»
- **V5** RAE also says that a sudden **fall** in temperature makes its sensor read high for a short time: a second error in the dangerous direction.
- **V6** «به احتمال زیاد هنوز هلیوم مایع در آن مانده بود»: the source reports this as the opinion of service engineers, before the official investigation. Write «به گمان مهندسان سرویسی که منبع از آن‌ها نقل می‌کند».

## Text for other chapters

- **Ch 24, after the pipe table:** «چگالی را در این جدول ثابت گرفتیم. در آغاز کوئنچ لوله هنوز گرم است و گاز در راه گرم می‌شود. حساب @sec-ch65-c-warm برای لوله ۲۵۰ میلی‌متری، بسته به آهنگ گرم شدن گاز، ۵۰ تا ۸۰ کیلوپاسکال می‌دهد؛ پس ستون ۱۰ کلوین برای این لوله کمترین برآورد است، نه برآورد محتاطانه.»
- **Ch 25:** 73 instead of 75 m³ a day. One sentence that the permitted pressure of the helium vessel is not given in the book: «فشار مجاز مخزن هلیوم را این کتاب تعیین نمی‌کند؛ بدون آن نمی‌توان گفت لوله تخلیه کافی است.»
- **Ch 28, `_28-s-studio.qmd:73`:** the 300 mm pipe of 40 m is called a good starting point with 31 kPa. With gas that warms on the way I get 49 to 80 kPa, no longer below 50; 350 mm gives up to 45. Add: «این حساب گرم شدن گاز در راه را ندارد. با آن (@sec-ch65-c-warm) افت فشار لوله ۳۰۰ میلی‌متری ۴۰ متری به حدود ۵۰ تا ۸۰ کیلوپاسکال می‌رسد و دیگر کمتر از ۵۰ نیست.»

## References

| Key | Result |
|---|---|
| mhra2026mri | right; every use found (4.4.5, 4.4.6, 6.2.3 to 6.2.6, A1.1, A1.3) |
| di_quenchpipe, medsafe_ge_mru, fda2023panorama | right |
| philips2018burstdisk | right; the notice adds that the vent path was impeded at the same time |
| ge2026architectplan | right on wall, materials, joint, table (46 kPa and 2.7 confirmed); W2, U2 |
| ge2024venting | right (241.4 kPa, 34 m³/min, no corrugated pipe) |
| dufay2015spill | record right; content M2 |
| theilacker2005diffusion | right; opened as PDF |
| soleimaninia2018jets | title, authors right; content M4. Also published: Experiments in Fluids 2020, doi 10.1007/s00348-020-2902-3 |
| eiga2018oxygen, slac_odh, nih2022oxygen | right |
| rae2000oxygen | right; its 78 % leaves oxygen out of the mean molar mass, the chapter's table includes it (difference 0.15 points at 19.5 %) |
| **oldham2004sensors** | **link opens another paper: W1** |
| duthil2014materials | right; key says 2014, arXiv 2015, CERN-2014-005, pp. 77-95 |
| smrt2015decommission | right; see V6 |
| rb2024pietersburg | page refuses automated reading (403); place, 20 August 2024, three injured and decommissioning confirmed at health-e.org.za |

Proposed: `mahoney2001helium` (details in W1); `ge2015mru` = GE Healthcare, Urgent medical device correction: MRU connection, GEHC ref. 60876. The copy is undated; the recall is of February 2015.

## Not checked

- The text of IEC 60601-2-33 on the emergency unit (not open).
- The exponent of the correction for strongly heated gas (from memory; no open source gave it for helium at 10 K).
- No measurement or simulation of a helium release into an **MRI room** was found, only tunnels.
- Real-gas density near the critical point; liquid carried into the pipe.
- The NIST steel page answered but I did not reread its coefficients (own constants from memory gave the same result). The NIST helium page was not reopened.
- Figures were seen on the overview sheet of pages 19 to 30, not page by page; numbers in the drawing of the room were read in the TeX source.
- The old draft was not compared line by line; I checked the plan's inventory and its table of corrections only.
