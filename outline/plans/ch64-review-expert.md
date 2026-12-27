# Chapter 64: expert review

Counts: WRONG 4, MISLEADING 8, UNCLEAR 4, WISH 4. My own programs and the opened sources: `_render/review-ch64-expert/` (`calc.py`, `dl/`).
"Memory" marks what I did not read in an opened source.

## Verdict on the special questions

1. **Puzzle: right.** Own node analysis: 114.9 V with 10 Mohm, 3.39 V with 10 kohm, 0.340 mA through a 1000 ohm body, 230 V after the next insulation fault. All devices really stay silent: U1 for TN and TT.
2. **Body:** numbers agree with the opened sources. One label reads like a safe zone: M1.
3. **Leakage: the chapter is right, the facts file is wrong.** See the row below.
4. **Stored energy:** arithmetic right, circuit not defined: W1. Dielectric absorption: W2.
5. **Making dead:** explained, never instructed. Earthing and neighbouring live parts are missing (W3). First aid is absent (M2).
6. **Medical location:** too thin (M7). One sentence disagrees with chapter 54 (M6).
7. **Arc flash:** what is printed is right and supported by HSG85, paragraph 5. Not complete: H3.
8. **References:** table at the end. No false citation found.

## WRONG

**W1 (WRONG)** `_64-f-stored.qmd:11, 32-38`, `@fig-ch64-bank`, `_64-n-examples.qmd:28-36`, `_64-z-closing.qmd:66, 120-123`, ledger A-1403.
Now: «بانک ما دو نیمه سری دارد … دستگاه پیش از خاموشی هیچ نشانه‌ای نداده بود، چون در کار عادی منبع ولتاژ را نگه می‌دارد.»
Problem: the result (one half stays at 1300 V, the other reaches 25 V after 237 s) holds only if **each half has its own supply**. The chapter never says so, and "two halves in series" suggests the other circuit.
How I know, own time-step calculation, one bleeder open:

| Circuit | While the machine is on | After switching off |
|---|---|---|
| each half with its own supply (what ch64 calculates) | 1300 V and 1300 V | open half stays 1300 V, 20 kJ; sound half 25 V at 237 s |
| supply only across the two ends | the midpoint drifts, time constant 2500 x (24+24) mF = 120 s: 2122 / 478 V after 2 min, 2493 / 107 V after 5 min, 2591 / 9 V after 10 min | open half stays near **2600 V, 81 kJ**; the sound half was already near zero |

In the second circuit nothing decays after a long run, and a half made for 1300 V carries 2600 V. The total ideal energy doubles from 41 to 81 kJ.
Chapter 31: `_31-c-steps.qmd:15` divides the bank into «دو بانک ۱۳۰۰ ولتی جدا», one at each of two bridges in series, and `companion/ch31/amplifier.py` says "24 mF at each bridge". Such stacked bridges need separate floating supplies (TU Delft paper, doi 10.3390/electronics13224390, opened: an isolated DC/DC converter for each stage). Chapter 31 itself **never states how the banks are fed**; its program lumps them into one 12 mF bank with one 20 kW supply.
So ch64's numbers fit chapter 31's design. The assumption must be printed. Corrected, ready to paste (line 32):
«بانک @sec-ch31 در واقع دو بانک جداست، هر کدام ۲۴ میلی‌فاراد در ۱۳۰۰ ولت و کنار پل خود. ۲۶۰۰ ولت جمع آن‌هاست. فرض می‌کنیم هر بانک منبع تغذیه جدا و مقاومت تخلیه ۲٫۵ کیلواهمی خود را دارد. اگر یکی از این مقاومت‌ها بسوزد و قطع شود، چه می‌ماند؟»
After line 36 add:
«این حساب به منبع‌های جدا وابسته است. اگر یک منبع فقط به دو سر دو خازن سری وصل باشد، وضع بدتر است: مقاومت سالم در همان حال کار، خازن خود را خالی می‌کند و خازن دیگر در چند دقیقه به نزدیک ۲۶۰۰ ولت می‌رسد، دو برابر ولتاژی که برای آن در نظر گرفته‌اند. پس از خاموشی هم آن ولتاژ می‌ماند. پس باید دانست بانک چگونه تغذیه می‌شود؛ پاسخ در سند سازنده است.»
Table row 11: «دو بانک گرادیان، یک محور، ۳ تسلا روی کاغذ | $2\times1300\ \mathrm V$ | $41\ \mathrm{kJ}$».
Caption of `@fig-ch64-bank`: replace «ولتاژ دو سر بانک» by «جمع ولتاژ دو بانک، با منبع‌های جدا»; axis label «جمع ولتاژ دو بانک».
Example 3: add «هر نیمه منبع جدا دارد.» Self-test answer 2: «۱۳۰۰ ولت در هر بانک، جمعاً ۲۶۰۰ ولت».
Ledger A-1403: add "each half has its own supply". Coordinator: one sentence on the feed is also needed in chapter 31.

**W2 (WRONG)** `_64-f-stored.qmd:42`. Now: «و برای نوعی سرامیک ۲٫۵ درصد است. ۲٫۵ درصد از ۲۶۰۰ ولت، ۶۵ ولت است.»
Problem: the ceramic is class X7R, a small-capacitor material; no 24 mF bank is made of it. The voltage is also wrong: each bank has 1300 V. The right film value gives 0.65 to 1.3 V per bank.
Large aluminium electrolytics do recover voltage. Chemi-Con's technical note, section 7 (opened), confirms the effect, says larger screw-terminal types may recover more, and shows a peak after 10 to 20 **days**. It gives no percentage for a bank like ours.
Corrected: «در جدول یک سازنده، این بخش برای فیلم پلی‌پروپیلن ۰٫۰۵ تا ۰٫۱۰ درصد است [@wima2026dielectrics]: از ۱۳۰۰ ولت، حدود یک ولت. در خازن الکترولیتی بزرگ ممکن است بیشتر باشد؛ یک سازنده می‌نویسد ولتاژ برگشتی آن تا روزها بالا می‌رود [@chemicon2026technote]. نوع خازن بانک خود را تعیین نکرده‌ایم، پس عددی برای آن نمی‌دهیم. صفر بودن در یک لحظه، صفر ماندن را ثابت نمی‌کند.»
New reference: Nippon Chemi-Con, *Technical Note, Aluminum Electrolytic Capacitors*, CAT. No. E1001A, 2026, https://www.chemi-con.co.jp/products/relatedfiles/capacitor/catalog/al-technote-e.pdf

**W3 (WRONG by omission, safety)** `_64-g-isolate.qmd:15-26`. The table has no row for **earthing and short-circuiting**, nor for **neighbouring live parts**.
How I know: HSG85 paragraph 57, the chapter's own source, calls earthing "essential for high-voltage apparatus and stored energy equipment (eg capacitors)", applied only after proving dead. Paragraph 59 requires protection against other live parts nearby. This chapter is about exactly such capacitors.
Corrected, two rows after «اثبات نبودن ولتاژ»:
«| زمین کردن و اتصال کوتاه، پس از اثبات نبودن ولتاژ | ولتاژی که از خازن برمی‌گردد، یا برقی که کسی به اشتباه وصل می‌کند |»
«| پوشاندن یا جدا کردن بخش‌های برق‌دار نزدیک | دست یا ابزاری که به مدار همسایه می‌خورد |»
And below the table: «راهنمای بریتانیا زمین کردن را برای تجهیز پرولتاژ و خازن‌ها ضروری می‌داند [@hse2013hsg85]. چگونگی و جای آن را فقط دستورکار سازنده تعیین می‌کند؛ در خازن‌های سری، زمین کردن یک سر کافی نیست.»

**W4 (WRONG)** `_64-z-closing.qmd:37-39, 85, 117`, exercise 5. The exercise applies $k=143$ to the cabinet's cord.
Problem: 143 is for heating from 30 to 160 °C, a protective conductor laid separately. A core inside a loaded cable starts near 70 °C. The chapter's own formula then gives $k=115$, not 143.
How I know: own calculation, 142.9 and 115.0. A cable-engineering page citing IEC 60364-5-54 (opened) gives 115 for PVC from 70 to 160 °C. That 143 belongs to the separate conductor: a search extract and memory; the standard was not opened.
Result: 1.89 and 0.94 mm² (not 1.52 and 0.76). The 1.5 mm² core bears 343 A for 0.25 s, not 0.39 s.
Corrected, line 117: «… از ۳۰ تا ۱۶۰ درجه، برای رسانایی که جدا از کابل کشیده شده، $k=143$ است. رسانای درون کابلی که زیر بار گرم شده، از ۷۰ درجه آغاز می‌کند و $k=115$ دارد.»
Exercise 5: «رسانای حفاظتی درون کابل است، پس $k=115$ بگیرید.»
Answer: «۱٫۸۹ و ۰٫۹۴ میلی‌متر مربع. رسانای ۱٫۵ میلی‌متر مربعی کابل این جریان را حدود ۰٫۲۵ ثانیه تاب می‌آورد، پس خطا باید زودتر از آن قطع شود؛ این را باید با منحنی خود کلید نشان داد.»

## MISLEADING

**M1** `@fig-ch64-zones`, print p. 10. Label «معمولاً بی‌آسیب» fills everything left of curve $b$. It reads as a safe area, against the warning «هیچ عددی مرز بی‌خطری نیست». Point پ (0.34 mA) stands in it, though section e says the same current can kill inside the heart.
BEAMA's words are "Usually no physiological effects", for the path left hand to feet only.
Corrected label: «معمولاً بدون آسیب ماندگار؛ نه بی‌خطر». Add to the caption: «این نمودار برای جریانی نیست که مستقیم به قلب برسد (@sec-ch64-e-leakage).»

**M2** First aid is absent from the whole chapter. Chapter 66 has resuscitation in general, not the electric accident. Put a box at the end of `_64-a-body.qmd`:
«::: {.callout-warning}
## اگر کسی دچار برق‌گرفتگی شد
به او دست نزنید تا مطمئن شوید از برق جداست؛ وگرنه خود شما هم در مسیر جریان قرار می‌گیرید. اگر می‌توانید بی‌خطر، برق را قطع کنید و با اورژانس تماس بگیرید. به مدار پرولتاژ یا بانک خازن نزدیک نشوید؛ قطع کلید آن را خالی نمی‌کند. اگر شخص نفس عادی ندارد، کسی که آموزش دیده احیا را آغاز می‌کند و دفیبریلاتور می‌خواهد. در اتاق آهنربا، دفیبریلاتور را به اتاق نمی‌برند؛ شخص را بیرون می‌برند (@sec-ch66). کسی که حالش خوب به نظر می‌رسد هم باید معاینه شود. این جعبه جای دوره کمک‌های نخستین را نمی‌گیرد.
:::»
Sources opened: St John Ambulance (https://www.sja.org.uk/first-aid-advice/electrocution/), Electrical Safety First (https://electricalsafetyfirst.org.uk/guidance/safety-around-the-home/first-aid). The capacitor sentence follows from this chapter. Electrical Safety First also says that effects may not be immediately obvious (heart rhythm, deep burns); that everyone should be examined is from memory, so confirm it before printing.

**M3 (coordinator's point 2)** `_64-b-loop.qmd:40-44`, `_64-h-answer.qmd:35`, `@fig-ch64-answer` state 1. Only the breaker is named. The whole 343 A returns through the protective conductor, so it is also the residual current: 11 400 times 30 mA. A sound residual-current device **must** act too, in at most 40 ms (BEAMA; ABB's RCD guide gives 0.04 s for the general type at 5 times and above).
Which is first? **It cannot be decided from the data.** The breaker is far inside its magnetic range (21 times, limit 10) and typically opens in about 10 ms (memory); the residual-current device typically needs a few tens of ms, with 40 ms as the ceiling. Usually the breaker, often both. Do not print an order.
Corrected, after line 44 of b-loop: «در این خانه کلید دومی هم هست که در درس بعد می‌آید. همه این ۳۴۳ آمپر از راه رسانای حفاظتی برمی‌گردد، پس آن کلید هم باید در حداکثر ۴۰ میلی‌ثانیه قطع کند. اینکه کدام زودتر باز شود به خود دو کلید بستگی دارد. حساب ما نشان می‌دهد که حتی بدون کلید دوم هم خطا قطع می‌شود.»
h-answer line 35: «۳۴۳ آمپر می‌گذرد. کلید خودکار و کلید جریان باقی‌مانده هر دو آن را می‌بینند و مدار بی‌درنگ قطع می‌شود.» Figure state 1: «هر دو کلید می‌بینند».

**M4** `_64-b-loop.qmd:44`. The 0.4 s is given for «شبکه‌ای با ۲۳۰ ولت». Table 41.1 (preview, opened) gives 0.4 s for **TN** and **0.2 s for TT**.
Corrected: «استاندارد نصب برای چنین مداری، در شبکه‌ای که نول و رسانای حفاظتی به یک نقطه زمین‌شده منبع می‌رسند، … ۰٫۴ ثانیه می‌خواهد؛ اگر جریان خطا از خاک برگردد، ۰٫۲ ثانیه.»

**M5** `_64-h-answer.qmd:9` and `_64-z-closing.qmd:5`: «درست در نیمه ۲۳۰ ولت». Only for equal capacitors. With the ordinary tolerance of ±20 % in opposite directions the enclosure stands at 92 to 138 V.
Add: «خازن‌های واقعی کمی نابرابرند؛ با رواداری ۲۰ درصد، بدنه جایی میان ۹۲ و ۱۳۸ ولت می‌ایستد. نصفِ دقیق شانس داستان ماست، ولی «نزدیک نصف» نشانه همیشگی این خرابی است.»

**M6** `_64-i-emc.qmd:27`. Now: «در اتاق محافظ، همه زمین‌ها در یک نقطه به هم می‌رسند». Chapter 54 (`_54-b-sheet.qmd:37`) says something narrower: the **shield** is isolated from the building and joined to its earth at one place.
Corrected: «به همین دلیل پوسته اتاق محافظ فقط در یک محل به زمین ساختمان وصل می‌شود (@sec-ch54-b-sheet)، و هیچ رسانای حفاظتی برای کم کردن نوفه حذف نمی‌شود.»

**M7** Medical location, `_64-d-direct.qmd:28` and `_64-e-leakage.qmd`. Equipotential bonding, a lesson of the old text (`_first_draft`, line 256), was dropped and is kept nowhere; I searched all chapters. The old text is not wrong there. Its 5 mA alarm threshold has no source: leave that out.
Paste in e-leakage before «چرا بیمار را به زمین وصل نمی‌کنیم؟»:
«دو دستگاه سالم هم ممکن است بدنه‌هایی با ولتاژ اندکی متفاوت داشته باشند. کسی که هر دو را لمس کند این اختلاف را روی بدن خود دارد. در محل درمان، بدنه‌ها و لوله‌های فلزی اطراف بیمار را با رساناهای کوتاه به هم وصل می‌کنند تا اختلاف کوچک بماند: **هم‌بندی هم‌پتانسیل** ([equipotential bonding]{.ltr}). این کار جای رسانای حفاظتی را نمی‌گیرد. شرط‌های آن را استاندارد مکان‌های پزشکی تعیین می‌کند که نخوانده‌ایم.» (Physics; the practice is from memory.)

**M8** `_64-n-examples.qmd:20`. Fifty machines give 17 mA, and the text says one more machine «ممکن است آن را قطع کند». A 30 mA device need only stay closed up to **half** its rating, 15 mA (Schneider FAQ, search extract; memory of IEC 61008). At 17 mA it may already trip.
Corrected: «با پنجاه دستگاه ۱۷ میلی‌آمپر است. این از نصف ۳۰ میلی‌آمپر گذشته است و کلید سالم هم اجازه دارد قطع کند.»

## UNCLEAR

**U1** Which network? The chapter mentions this only in its last section. My check:
- **TN:** all as printed. The current of 0.17 mA through the two capacitors returns through the neutral, so the residual current is zero and the breaker sees nothing.
- **TT:** the silence is the same and the reading stays near 115 V. But a loop test of 0.63 ohm is a TN value; through soil it is usually tens of ohms. The breaker then would not act even with a sound conductor.
- **Networks with two live conductors of opposite phase, or without earth:** the half-voltage argument does not apply.

Add in b-loop line 7: «عدد ۰٫۶۳ اهم هم همین را نشان می‌دهد؛ اگر راه برگشت از خاک بود، معمولاً ده‌ها اهم خوانده می‌شد.»

**U2** Opening, line 3. The cabinet «فقط با فیبر نوری به رایانه می‌رسد», but it also feeds coils. A careful electrician asks at once whether a coil cable or shield joins the enclosure to an earthed frame; then 115 V could not stand.
Add: «هیچ کابل دیگری بدنه آن را به فلز زمین‌شده‌ای وصل نمی‌کند.»

**U3** The electrician's other objection: for a class I appliance the **first** test is continuity from the plug's earth pin to the enclosure, and it was due right after the fan repair. The chapter says this only at the end of h-answer. Let the opening admit it: «پس از تعویض پنکه کسی آزمون برقی نگرفته بود.» This gives the clue without the answer. Also, an ordinary high-current loop test would trip the 30 mA device; say «با سنجه‌ای که کلید را قطع نمی‌کند» (memory).

**U4** `_64-z-closing.qmd:142`, IEC 61010-1. «متن تازه‌ای در حال انتشار» can be exact. The catalogue data show **Amendment 2 to edition 3**, stage BPUB, forecast **22 January 2027**. It is not a fourth edition. For IEC 60601-1 the catalogue shows edition 4.0 in preparation with forecast 6 April 2029.
Corrected: «در ۲۴ دسامبر ۲۰۲۶ ویرایش ۳٫۱ هنوز ویرایش جاری بود. همان صفحه اصلاحیه ۲ را در مرحله انتشار، با تاریخ پیش‌بینی‌شده ۲۲ ژانویه ۲۰۲۷، نشان می‌داد؛ پیش از استفاده دوباره نگاه کنید.»

## WISH

**H1** `_64-e-leakage.qmd:23`. Swerdlow's main finding is missing: continuous capture stops the pulse **below** the fibrillation threshold (minimum 32 µA; at or below 50 µA in 9 of 40 patients with the two-electrode path). Add: «پیش از فیبریلاسیون هم، از ۳۲ میکروآمپر به بالا، جریان ضربان قلب بعضی بیماران را چنان تند کرد که فشار خون فرو ریخت.»

**H2** `_64-f-stored.qmd:18`. The same SLAC source gives **100 J below 100 V**. One RF module holds 141 J at 65 V, so it is over the threshold. This is stronger than the present general sentence.

**H3** `_64-j-fire.qmd:31`. Say what the arc energy depends on: «شدت آن به جریان اتصال کوتاه، مدت تا قطع و فاصله شخص بستگی دارد؛ پس تابلوی اصلی از پریز بسیار خطرناک‌تر است.» (Memory; standard physics.) The invented $5It$ formula is rightly gone.

**H4** `_64-j-fire.qmd:35`. The cited MHRA section 4.4.3 also says a superconducting magnet must be quenched if the emergency services need to enter with ferromagnetic equipment. The present text stops just before this fact. One clause with @sec-ch66 is enough.

## Row for `outline/facts/standards-safety.md`, section 7 (replaces both rows)

- Earth leakage, IEC 60601-1:2005, 8.7.3 d: **5 mA normal, 10 mA single fault**, for all types. Permanently installed equipment on a supply circuit of its own: **a higher value is allowed, no number given** | text of the standard, partial copy [@iec60601_1_2005] | 2026-12-24 | ch 64: same, right. Delta's "500 µA / 1 mA, and 5 / 10 mA if permanently installed" does not agree with the 2005 text (memory: it is the scheme of the second edition). Do not use it.
- Touch current, 8.7.3 c: 100 / 500 µA. Patient leakage a.c., table 3: B and BF 100 / 500 µA, CF 10 / 50 µA; d.c. 10 / 50 µA for all types. Total for several applied parts, a.c.: B and BF 500 / 1000 µA, CF 50 / 100 µA. Any leakage, any frequency: at most 10 mA | same | 2026-12-24 | same
- Single fault for earth leakage is one interrupted **supply** conductor. An open protective conductor counts for touch and patient current, except in permanently installed equipment | same, 8.1 b and 8.7.2 | 2026-12-24 | new
- Amendments: the limits as amended were **not opened**. The contents list of IEC TR 62348:2012 shows that amendment 1 changed 8.7.3 for current in a **functional** earth conductor. No source seen changes the values above. Amendment 2: nothing found, so write "2005 text".
- National versions may be stricter, for example in the United States (memory).

The caption of `@tbl-ch64-limits` is therefore correct and careful. Keep it.

## References

| Key | Result |
|---|---|
| fish2009conduction | right: 100 kohm, 300 ohm, 6 mA, 22 mA all in the text |
| beama2020rcd, beama2017types | right: 1000 ohm, 40 / 300 ms, test button, 6 / 10 mA, "not for DC supply systems" |
| iec60479_1_2018 | right: 300 against 80 mA at 10 s; animals; falls and heat |
| iec60364_4_41 | right, but see M4 |
| iec60601_1_2005 | right: limits, 0.01 perception, 0.01 fibrillation. The bib note still describes another chapter's use; add 8.1, 8.7.3, table 3 and the leakage rationale |
| swerdlow1999leakage | title, authors, 99(19), 2559-2564, 1999 agree with the DOI record. Abstract only |
| bgmcb2026, wima2026dielectrics | values right; use of WIMA see W2 |
| doe2013electrical | right: series capacitors, separate bleeders, dielectric absorption |
| slac2025thresholds | right; see H2 |
| hse2013hsg85 | right; the text leaves out paragraphs 57 and 59 (W3) |
| ge2011hoses | right: 800 V peak to peak, 150 V d.c., three models |
| fda2024terminal | right: Z-2041-2024, terminal block, arcing, smoke, fire |
| mhra2026mri | right; section 4.4.3 is missing in the bib note |
| iet2019rcd, graceport2026nfpa, intertek2026_60601ed4 | right |
| osha1910_147 | OSHA's page refused my request; the same regulation at Cornell has the push-button sentence |
| iec60601_1_2020, iec60601_1_2_2020, cispr11_2024, iec61010_1_2017 | editions agree with the catalogue; see U4 |

## Recalculated and right

Leakage 0.340 mA; wires 0.138 + 0.023 = 0.161 ohm; loop 0.625 and 0.671 ohm; 343 A; 55 V; whole table of weak connections; 1.44 and 0.766 ohm; 188 A and 82 V; 165 A hot; 252 A; 232 A and 112 V; 153 V; 1.6 V; 1352 W; 237 s; 39.5 min; 41 kJ, 1.7 kJ, 17 J; 128, 0.26 and 784 W; 677 kohm; crossing at 1.08 MHz; 3700 ohm; 6.5 A; 3.3 V. The capacitor value of 4.7 nF is ordinary for such filters (memory).

## Not checked

- IEC 60479-1 zones beyond the redrawn figure; IEC 60364-5-54 and 7-710, 60898-1, 61008-1, both amendments of 60601-1: not opened.
- Swerdlow beyond the abstract.
- Real opening times of the two switches.
- The companion's tests were not run. Of the pictures I looked at printed pages 7, 9 and 10 closely, pages 19 to 30 only as thumbnails, some others only in their TikZ source.
- Iranian and Afghan rules for electrical work.
