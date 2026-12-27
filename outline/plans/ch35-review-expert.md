# Chapter 35, expert review

**Counts:** WRONG 6, MISLEADING 8, UNCLEAR 2, WISH 4. Own programs: `_render/review-ch35-expert/own.py` (nothing imported from the companion).
The arithmetic is sound: every number I recalculated agrees (list at the end). The faults are in what the numbers are said to mean, and in which power was used.

## WRONG

**W1 (WRONG)** `_35-a-quarter`, `_35-b-bias`, `_35-i-reflect`, `_35-j-size` (table tbl-ch35-sheet, closing paragraph), `_35-z-closing` (summary). Now: the switch, diodes, coupler and cable are calculated with 5970 W per port; the order is then two ports of 12 kW. «هنگام پالس، دو خط ربع‌موج و دو دیود روشن ۶ کیلووات را به نیم میلی‌وات می‌رسانند.»
Problem: the case that decides 24 kW (15 uT in the poor body) sends 11.7 kW through each port. The switch is never checked for the amplifier that is ordered.
How I know, same circuit, per port:

| | 5970 W | 11 976 W |
|---|---|---|
| peak voltage, current | 773 V, 15.5 A | 1094 V, 21.9 A |
| heat of the first diode in the peak | 36 W | 72 W |
| charge per half period | 38 nC | 55 nC (stored 1000: ratio 18) |
| at the preamplifier, two ideal stages, 50 ohm | 0.51 mW | 1.0 mW |
| largest voltage with total reflection | 1545 V | 2190 V |
| isolation down to 79 mW | 48.8 dB | 51.8 dB; 57.8 dB with total reflection |

Corrected, for the end of `_35-j-size` (and put 1 mW, not 0.5, in the sheet and the summary): «اکنون باید کلید را با تقویت‌کننده تازه دوباره بسنجیم. هر درگاه تا ۱۲ کیلووات می‌فرستد، نه ۶: ۱۰۹۴ ولت و ۲۱٫۹ آمپر. در مدل آرمانی، پیش‌تقویت‌کننده ۱ میلی‌وات می‌گیرد و دیود اول در قله ۷۲ وات گرما می‌سازد. بار هر نیم دوره ۵۵ نانوکولن است، هنوز بسیار کمتر از ۱۰۰۰. اگر سیم‌پیچ قطع شود، ولتاژ در بدترین نقطه کابل تا ۲۱۹۰ ولت می‌رسد. کلید، کابل و دیودها را با این عددها برمی‌گزینیم، نه با عددهای پالس معمول.»

**W2 (WRONG)** `_35-i-reflect` line 48. Now: «در هر سطر حالت امن یکی است: تقویت‌کننده خاموش، دیودهای حفاظت در حالت فرستادن.»
Problem: a PIN diode is on only while its supply gives current. After loss of the supply, a broken bias wire or an open diode the diodes CANNOT be kept on; row 1 of the same table is exactly that fault. What is safe in every fault is only the blocked amplifier, and this must follow from the absence of a signal.
How I know (5970 W, 0.30 ohm + 1 nH, preamplifier 50 ohm): last diode open 1.7 W (22 times the limit); FIRST diode open 6.8 W (85 times), and the two lines are then half a wave, so the second diode shorts the coil, carries 30 A and reflects 98 % of the power; no diode of the two on: kilowatts reach the preamplifier.
Corrected: «در هر سطر، نخستین کار یکی است: تقویت‌کننده خاموش می‌شود. مدار را چنان می‌سازند که نبود فرمان یا نبود تغذیه هم تقویت‌کننده را خاموش کند. تا وقتی تغذیه دیودها سالم است، آن‌ها در حالت فرستادن می‌مانند تا موج باقی‌مانده به پیش‌تقویت‌کننده نرسد. ولی اگر خود جریان دیودها قطع شده باشد، دیگر نمی‌توان آن‌ها را روشن نگه داشت: با قطع دیود اول، در مدل ما ۶٫۸ وات به پیش‌تقویت‌کننده می‌رسد و دیود دوم سیم‌پیچ را اتصال کوتاه می‌کند. برای این حالت دو چیز لازم است: وارسی جریان هر دیود پیش از پالس و در طول آن، و محدودکننده‌ای کنار پیش‌تقویت‌کننده که بدون تغذیه کار کند.»

**W3 (WRONG)** `_35-j-size` line 24, `_35-z-closing` line 5. Now: «۱۵ میکروتسلا در بزرگ‌ترین بدنی که مدل حساب کرده است»، «بزرگ‌ترین بدن مدل ۲۳٫۴ کیلووات می‌خواهد».
Problem: 0.110 belongs to a round muscle cylinder of 15 to 17 cm radius (note of `efficiency_range_body`). 15.1 cm is the cross-section of the ORDINARY abdomen of chapter 33 (38 x 24 cm). Chapter 33 also calculates a «large body» of 44 x 30 cm (18.2 cm), without giving its power. So this is not the largest body, neither of the model nor of real patients.
How I know: own 2-D wave solution (shielded current sheet, one cylinder), fitted only at 15.1 cm (0.124) and the empty coil (0.243):

| radius, muscle | field per root watt | 15 uT, amplifier | the same over 1.45 |
|---|---|---|---|
| 15.1 cm | 0.124 | 18.4 kW | 12.7 kW |
| 17 cm | 0.114 | 21.7 kW | 15.0 kW |
| 18.2 cm (44 x 30) | 0.109 | 24.0 kW | 16.5 kW |
| 20 cm | 0.101 | 28.0 kW | 19.3 kW |

Corrected: «**۱۵ میکروتسلا برای کمترین عددی که @sec-ch33 داد: استوانه‌ای از ماهیچه با شعاع حدود ۱۷ سانتی‌متر.** بیمارهای بزرگ‌تر از این هم هستند.»

**W4 (WRONG)** `_35-e-silence` line 37, sheet row «جداسازی لازم هنگام دریافت: دیودهای سری». Now: «نوفه تقویت‌کننده بسیار کمتر از ۰٫۷ ولت است و دیودها در برابر آن خاموش می‌مانند.»
Problem: an off diode is a capacitor; the chapter itself says so for 3 T seven lines earlier. The bench machine needs blanking too, and the source it cites blanks its amplifier.
How I know: 5 pF for a pair (assumed) is 15 kilo-ohm at 2.129 MHz: 43 dB. An amplifier of 5 W with 37 dB of gain and a noise figure of 10 dB (assumed) gives -127 dBm/Hz, so -170 behind the diodes, against a floor of -172.7: SNR divided by 1.6. With 2 pF it is still divided by 1.13.
Corrected: «در دستگاه رومیزی دیودهای سری کمک می‌کنند، ولی کافی نیستند. جفت دیود خاموش هنوز چند پیکوفاراد ظرفیت دارد؛ با ۵ پیکوفاراد جداسازی حدود ۴۳ دسی‌بل است. نوفه یک تقویت‌کننده ۵ واتی معمول پس از آن هنوز هم‌اندازه نوفه گیرنده است. پس تقویت‌کننده رومیزی هم بلنکینگ می‌خواهد.» Sheet: «بلنکینگ و دیودهای سری».

**W5 (WRONG)** `_35-a-quarter` line 65 and `_35-l-examples` line 18. Now: «کلید ربع‌موج معمول در ۵ تسلا فقط حدود ۱۹ تا ۲۴ دسی‌بل داشت و طرح بهترشده … ۳۹ تا ۴۶ دسی‌بل».
Problem: these are not ranges. The abstract (PubMed 41830839) gives 19.0 dB while SENDING and 23.6 dB while RECEIVING for the usual switch; 38.8 and 46.2 for the new one. Only the first of each pair protects the preamplifier. The example takes the receiving value, 24 dB, for one sending stage.
It also decides more than the text admits: 38.8 dB leaves 0.8 W of 5970 W, ten times the damage limit.
Corrected: «کلید ربع‌موج معمول در ۵ تسلا هنگام فرستادن فقط ۱۹ دسی‌بل جداسازی داشت و هنگام دریافت ۲۴؛ طرح بهترشده آن‌ها ۳۹ و ۴۶ دسی‌بل [@chen2026switch]. با ۳۹ دسی‌بل هم از ۵۹۷۰ وات ۰٫۸ وات می‌ماند، ده برابر حد آسیب. کلید دیگری برای ۷ تسلا هنگام فرستادن ۶۷ دسی‌بل داشت [@brunner2014switch]. پس هدف طرح را عدد می‌نویسیم: دست‌کم ۶۰ دسی‌بل، اندازه‌گیری‌شده روی خود کلید، و یک محدودکننده پشت آن.» Example: use 19 dB per stage: two stages 38 dB, 0.63 W, six times over its limit; the conclusion turns round.

**W6 (WRONG)** `_35-j-size` line 28. Now: «دستگاهی ۳ تسلایی با فرستنده ۳۰ یا ۳۶ کیلوواتی به بازار آمده است».
Problem: in K253780 the new device has 36 kW; 30 kW is the older PREDICATE device (K193282). The same mistake is in `_33-f-power` («با تقویت‌کننده ۳۰ و ۳۶ کیلوواتی») and in `outline/facts/hardware-software.md` line 46.
Corrected: «سند مجوز یک دستگاه ۳ تسلایی در سال ۲۰۲۶ توان قله ۳۶ کیلووات را برای آن و ۳۰ کیلووات را برای دستگاه پیشین همان سازنده می‌نویسد [@fda2026k253780]».

## MISLEADING

**M1 (MISLEADING)** `_35-j-size`: what is inside the 24 kW, and is it enough?
- Inside: 1 dB of cable, 0.2 dB of combiner, the muscle cylinder. NOT inside: any reserve for compression (each module already stands at its 1 dB point), for mismatch, for a dead module, for 2 dB of cable. 24.0 against 23.4 kW is 0.1 dB. The text names these reasons as weighing for more power, and then adds nothing for them.
- Counted on the other side: the same model overstates the power of the measured phantom by 45 % (chapter 33 says so). 23.4 / 1.45 = 16 kW. And the whole body is muscle; with 0.3 S/m the model of chapter 33 needs 5.9 kW at the coil, 7.4 at the amplifier.
- Other plausible inputs: 2 dB of cable 29.5 kW; a reflection of 0.43, 23 % more, 28.7 kW; 18 to 20 cm of muscle 24 to 28 kW.
- Opened data: 36 and 30 kW (K253780); «35 KW at 3T» (Scott 2014); 35 kW rated, search extract only, for one commercial 3 T amplifier (page itself refused).
- Defensible: **16 to 30 kW for 15 uT; 24 kW is a reasonable middle, not a worst case.** «چون هدف ما ۱۵ میکروتسلاست» as THE reason for being below the products is a guess: neither source gives its field.

Corrected: «۲۴ کیلووات عددی میان دو خطاست. مدل، توان فانتوم اندازه‌گیری‌شده را ۴۵ درصد بیشتر از واقعیت نشان داد؛ اگر در بدن هم چنین باشد، ۱۶ کیلووات بس است. از سوی دیگر، ۲ دسی‌بل کابل یا بازتاب ۰٫۴۳ نیاز را به حدود ۲۹ کیلووات می‌رساند، و ماژول‌ها در این طرح تا مرز فشردگی کار می‌کنند. پس بازه پذیرفتنی حدود ۱۶ تا ۳۰ کیلووات است و ۲۴ انتخابی در میانه آن. دستگاه‌های تجاری ۳۰ تا ۳۶ کیلووات دارند؛ سندها نمی‌گویند برای چه میدانی.»

**M2 (MISLEADING)** opening, `_35-a-quarter`: the preamplifier is taken as 50 ohm, but the very part whose 19 dBm is quoted has an input of 2.7 ohm (same data sheet; chapter 34 needs that low value).
With 2.7 ohm behind two ideal stages it takes 7 mW, not 0.5; its input current is 73 mA, against 107 mA when a 50 ohm source offers 19 dBm. The margin is 3 dB, not 22 dB. At 12 kW it is 103 mA: no margin. (How the maker defines 19 dBm at this input is not stated.)
Add: «این حساب برای پیش‌تقویت‌کننده‌ای با ورودی ۵۰ اهمی است. قطعه‌ای که حد آن را آوردیم ورودی ۲٫۷ اهمی دارد؛ با آن، جریان ورودی در مدل ما فقط حدود ۳ دسی‌بل کمتر از جریان حد آسیب است. پس محدودکننده لازم است، حتی با دو طبقه.»

**M3 (MISLEADING)** dead time, `_35-d-wait`, sheet and summary. Now: 11 to 36 us and about 130 us, «تا لحظه‌ای که گیرنده می‌تواند سیگنال را بی‌خطا ثبت کند».
Problem: by that definition the filters of chapter 36 belong to it and are not mentioned. They need 32 us (3 T) and 320 us (bench) to be filled with clean samples. The first clean output is centred on the dead time plus half of this: 27 to 52 us at 3 T, about 290 us at the bench. The delay itself (16 and 160 us) is a shift of the time stamp and must NOT be added as lost signal.
Recovery of the preamplifier is named only on the last page. Chapters 16, 34 and 36 use no dead time of 100 us, so there is no conflict there; the 100 us stands in unfinished chapters 42 and 55 as time BEFORE the pulse.
Corrected: «این عددها زمان مرده مدار آنالوگ است. فیلترهای @sec-ch36 هم باید با نمونه‌های پاک پر شوند: ۳۲ میکروثانیه در ۳ تسلا و ۳۲۰ در رومیزی. پس نخستین خروجی پاک به لحظه‌ای حدود ۲۷ تا ۵۲ میکروثانیه، و در رومیزی حدود ۲۹۰ میکروثانیه، پس از پالس تعلق دارد؛ مگر فیلتر کوتاه‌تری برگزینیم. بازیابی پیش‌تقویت‌کننده هم در هیچ یک نیست.»

**M4 (MISLEADING)** order after the pulse, `_35-d-wait` lines 32 to 37 against `_35-e-silence` line 41. In the list the diodes are released in step 2 and the amplifier is blanked in step 4; the next lesson has the right order. Releasing the diodes under a live amplifier removes the protection. Blank first, then release. «۳۶» is this safe sequence with a slow gate; «۱۱» holds only when the gate (0.8 us) runs inside step 1. The patent's 25 us is moreover a rise and fall time from 10 to 90 %, not the whole delay.
Corrected, step 1: «پالس تمام می‌شود و فرمان بلنکینگ بی‌درنگ می‌رسد. تا وقتی تقویت‌کننده خاموش نشده و توان سیم‌پیچ از ۷۹ میلی‌وات کمتر نشده، دیودها نباید باز شوند.»

**M5 (MISLEADING)** noise, `_35-e-silence` line 12. The limits come from a patent for **5 to 25 MHz**, about 900 W for each push-pull pair; the text says only «برای تصویربرداری». They are requirements, not measurements.
My own route: noise = -174 + noise figure + gain. The patent's 27 dB of noise figure and -80 dBm/Hz imply 67 dB of gain. For 24 kW from 0 dBm the gain is 74 dB; with a noise figure of 10 dB (assumed) this is -90 dBm/Hz: 10 dB better, needing 100 dB instead of 110. The conclusion stands; «۱۱۱» is not a property of the 3 T design, and its agreement with the 115 dB of Lagore is chance.
Corrected: «این حدها از یک ثبت اختراع برای ۵ تا ۲۵ مگاهرتز است، نه برای ۱۲۷٫۷. با حساب خودمان، نوفه خروجی برابر $-174$ به‌اضافه عدد نوفه و بهره است: با بهره ۷۴ و عدد نوفه ۱۰ دسی‌بل، $-90\ \mathrm{dBm}$ در هر هرتز. جداسازی لازم ۱۰۰ دسی‌بل می‌شود، نه ۱۱۰؛ نتیجه همان است.»

**M6 (MISLEADING)** trip, `_35-i-reflect` line 36: «پس حفاظت باید در کمتر از ۱۰۰ میکروثانیه عمل کند.» 100 us is the length of ONE test at 108 MHz, not a limit. The section itself says that the voltage appears in under 1 us; no trip of 100 us protects against that, only the ruggedness of the part. Old text: under 1 us.
Also: a trip only on the RATIO 0.6 lets 36 % of 12 kW, 4.3 kW, return for ever, and fails to see a broken coil behind 2 dB of cable (true value 0.63, reading from 0.50). Add a second limit on the absolute reflected power.
Corrected: «آزمون سازنده ۱۰۰ میکروثانیه بود؛ درباره زمان بلندتر چیزی نمی‌دانیم. پس این عدد سقف است، نه هدف: مدار را تا حد ممکن سریع‌تر، در چند میکروثانیه، می‌سازند. در برابر جهش ولتاژ، که پیش از هر قطعی می‌رسد، فقط تحمل خود ترانزیستور حفاظت می‌کند. آستانه دوم روی خود توان برگشتی است، نه فقط روی نسبت آن.»

**M7 (MISLEADING)** `_35-c-bench` line 165: «سوم، کلید فعال: … با MOSFET … تأخیر آن حدود ۱۰ میکروثانیه بود». In the source this MOSFET takes the TRANSMIT COIL out of resonance; its transmit/receive switch is passive. The 400 us of `_35-d-wait` are likewise the wait before the GRADIENTS start.
Corrected: «همان گروه برای خارج کردن سیم‌پیچ فرستنده از تشدید از MOSFET استفاده کرد، با تأخیر حدود ۱۰ میکروثانیه؛ کلید فعال هم با چنین قطعه‌ای ممکن است.» and «… ۴۰۰ میکروثانیه پس از پالس صبر می‌کند و سپس گرادیان‌ها را آغاز می‌کند».

**M8 (MISLEADING)** `_35-b-bias`: limits of the diode that are left out. The data sheet also gives 1 kW continuous incident power, 175 °C and 1100 V reverse. The pulse is six (twelve) times 1 kW; only the short pulse and the small mean permit it, and this is not said. Total reflection doubles the current: 31 A, 141 W (at 12 kW 287 W).
For chapter 33: its off-state trap diode sees 860 to 1250 V, which this 1100 V part could not hold; there the diode must be another one or two in series.
Add: «برگه داده توان پیوسته را ۱ کیلووات و ولتاژ وارونه را ۱۱۰۰ ولت محدود می‌کند. پالس ما از ۱ کیلووات بیشتر است؛ آنچه آن را ممکن می‌کند کوتاهی پالس و میانگین کوچک است، و باید با منحنی گرمایی خود دیود وارسی شود.»

## UNCLEAR

**U1 (UNCLEAR)** `_35-b-bias` line 117: «چون حلقه تنظیم‌مانده بیمار را می‌سوزاند». Write «می‌تواند بیمار را بسوزاند».

**U2 (UNCLEAR)** `_35-j-size` line 32: «حد قله و میانگین در کنسول و پایشگر … جداگانه اعمال می‌شود». The separation from chapter 37 is otherwise right and clear. Add one sentence: «قطع بازتاب، بیمار را حفاظت نمی‌کند و پایشگر گرمای بدن، ترانزیستور را؛ هیچ یک جای دیگری را نمی‌گیرد.»

## WISH

**S1** Dropped and not in the plan's inventory: the **passive limiter** (crossed diodes) at the preamplifier, which the old text called the last layer because it needs no supply. It was right, it is needed (W2, W5, M2), and the bench lesson already explains the part. Two sentences and one symbol in fig-ch35-switch are enough. Also dropped: «blank در نبود سیگنال».
**S2** `_35-g-shape`: the data sheet has a figure of the gain for 50 to 600 mA of quiescent current. One curve at 600 mA would show how much of the «one eighth» outside the slice is due to the starved bias (100 mA).
**S3** 108 MHz used at 127.7 MHz is acceptable: the maker's table gives 1.5 to 2.2 kW from 41 to 352 MHz. The gain should be about 1 to 1.5 dB lower (my estimate); the shape is what matters. Say it in one sentence.
**S4** Safety sentences are good. Add to the opening box that the 65 V supply is dangerous through its CURRENT (burns, arcs) although 65 V sounds harmless; «ولتاژ کشنده» is said only of the mains.

## Checked and right
Isolation 44.5 / 35.4 / 70.7 dB (own matrices; 0.1 dB of line loss per stage changes nothing), 0.86 ohm, 39 cm, 23 m, 3.74 uH and 1.50 nF, 38 and 9 nC, 25 / 9.7 / 1.3 us, ring-down 3.1 and 127 us, noise 110.4 and 36.4 dB, 220 000 and 470, class efficiencies, combiner 0.69 and 1.7 kW, coupler ranges, 67 mF and 141 J, 14 ms, 33 % on-time against 0.73 % of peak (both right and well kept apart), mean diode heat, table tbl-ch35-size, the worked examples and exercises 1 to 7 and 9, except the 24 dB of W5.
Sources opened and agreeing: MACOM (both), Ampleon, Brunner 2014, Myer (note: measured at 447 MHz), Scott, Sappo, Landes, Lagore abstract (115 dB, 0.6 and 1.7 us).

## What later chapters need from the handover
Present and good: `preamp_input_limit`, `diode_*`, `ring_down_*`, `amplifier_peak_power(_per_port)`, `module_*`, `reflection_trip`, `bench_line_*`.

| Chapter | Add or change |
|---|---|
| 37 | `amplifier_b1_at_full_power` 21.2 uT (0.154) and 15.2 uT (0.110): what a command fault can send; `coupler_directivity` 20 dB, `coupler_error` 0.1 of the amplitude; a note that `reflection_trip` protects the amplifier only |
| 38, 39 | `sequence_order` (diodes on, current checked, unblank, pulse, blank, diodes off, receive); `diode_lead_time` 32 us; `unblank_lead_time` 20 us (bench source); `dead_time_clinic` [11, 36] us and `dead_time_bench` 127 us, «analogue, without the filter»; `first_clean_sample_clinic` [27, 52] us, `_bench` 287 us; `safe_state` = blanked when the signal is absent |
| 40 | the bench values above; `bench_blanking_needed` true; `bench_preamp_leak` 4.9 mW |
| 54 | `amplifier_noise_on` and `_blanked` with «5 to 25 MHz, requirement» in the note; `isolation_needed_*`; carrier 127.7 and 2.129 MHz |
| change | `switch_isolation_two_stages`: add `switch_isolation_required` 60 dB, measured, sending; `mismatch_trip_time`: «length of one test, upper bound»; `gate_time`: «rise or fall, 10 to 90 %»; add `switch_power_rating` 12 kW per port; `amplifier_need_15uT_poor_coil`: not «poorest body», and add the range 16 to 30 kW |

## Finished chapters that must change
- **33** `_33-f-power`: 36 kW is the new device, 30 kW the predicate (W6); same correction in `outline/facts/hardware-software.md` line 46. Give the power of the 44 x 30 cm body, or say that 0.110 is not the largest body. Reverse voltage of the trap diode against 1100 V (M8).
- **14, 16, 32, 34, 36**: nothing contradicts them. 36 could name @sec-ch35 where the filter must fill after the dead time.
- **38, 40, 42, 55** (not yet rewritten): old values to replace: 10 uT per root kilowatt (38), 50 us of bench dead time (40), `adc_dead_time` 10 and 20 us (42, 55).

## Not checked
- Full text of Chen 2026, Lagore 2026 (abstracts only, through a fetching tool that summarises); Brunner 2016 (JMR), Zanchi, Gudino, Twieg, Lu and the NXP notice were not opened by me.
- Curves of figures 1 and 5 of the transistor were not read again from the drawing; I used the printed table and limits. The Bloch slices of lessons c and g, exercise 10, and the module heat over the protocol (97 W, 20 K) were not recalculated.
- Assumed by me or from memory: noise figure 10 dB, bench gain 37 dB, 5 pF for a diode pair, trips of a few microseconds as practice.
- My body model is 2-D and fitted at one point; it shows the trend with size, not the absolute power. At 17 cm it gives 21.7 kW where chapter 33 has 23.4.
- Print looked at only as contact sheets of the first 20 chapter pages, one page in full; no fault of figure against text seen there.
