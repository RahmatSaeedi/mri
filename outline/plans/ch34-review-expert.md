# Chapter 34: review, expert

**Counts: WRONG 1, MISLEADING 10, UNCLEAR 4, WISH 2.**

Own programs: `_render/review-ch34-expert/` (`own.py`: loops on a ball, 4×4 boundary system for each order, resistance from the heat inside the ball;
`run1.py` to `run4.py`, `run3b.py`). Nothing imported from the companion. `run1.py` takes 3 minutes, the others about a minute each or more. Downloaded sources: `dl/` there.

## What was confirmed by an independent route

| Quantity | Chapter | Mine |
|---|---|---|
| 64 / 32 loops at centre, 4, 2, 1 cm | 1.00, 1.07, 1.27, 1.46 | 1.00, 1.08, 1.29, 1.48 (other placement of the loops: ±0.02) |
| 128 / 64 | 1.00, 1.02, 1.12, 1.25 | 1.00, 1.02, 1.12, 1.25 |
| the same, 64/32 and 128/64 at 2 cm, model resistance once | 1.32, 1.16 | 1.34, 1.16 |
| Q ratio 32, 64, 128, 256 | 8.0, 4.2, 2.4, 1.6 | 7.9, 4.2, 2.35, 1.55 |
| ultimate limit, 2 cm over centre; 8 loops at the centre | 10; 95 % | 10.4; 96 % |
| mean noise correlation, 64 loops | 0.14 | 0.134 |
| two loops at 7.25 cm | R 12.97, shared 3.75, 0.28 | 13.02, 3.81, 0.28 |
| four squares: 10.5; 0.81, 1.00; 3.9, 5.8, 1.7 | | 10.49; 0.81, 1.00; 3.9, 5.8, 1.7 |
| largest signal of one of 32 loops; noise in 200 kHz | −17, −120 dBm | −17.3, −120.5 dBm |
| bench: 8 and 16 loops over 5 turns | 1.18, 1.26, 1.36; 1.00, 1.24, 1.57 | 1.18, 1.26, 1.37; 1.00, 1.23, 1.58 |

By hand, all right: 30.7 / 24.7 dB; 3.4 ohm for 18 dB; X, C_m, L_d of the loop and of the example; Friis 0.57 and 3.5 dB (but see W1); 85 V, 6.3 A,
260 W, 40 µT; trap 1400 ohm, 40 dB, 23 mW, 2.5 W; S21; tables of weights and correlation; bias; the numerical exercises 1 to 9.

## WRONG

**W1** `_34-g-chain.qmd`, «پیش‌تقویت‌کننده در کابینت». Now: «$2.0+(0.122+0.018)\times2.0=2.26$». The added noise of the receiver is
5.31/631 = 0.0084, since no cable stands between preamplifier and receiver. 0.018 is wrong, and the printed line gives 2.28, not 2.26.
The result 2.26 and 3.5 dB is right. Paste:
«ضریب نوفه $2.0+(0.122+0.008)\times2.0=2.26$ است، یعنی ۳٫۵ دسی‌بل.»

## MISLEADING

**M1 (safety)** `_34-h-protect.qmd`, first section. «اگر هیچ کاری نکنیم» gives 6.3 A, but two lessons earlier the preamplifier in place reduced
the loop current 34 times. A careful reader concludes that the 1.5 ohm input already protects the patient (0.18 A, 0.2 W). It does not: with that input
in place about 3 A would flow into the preamplifier (some 8 W during the pulse, own calculation). It would be destroyed or driven far out of its linear range, and its input impedance is
then unknown. 6.3 A is the worst case, with nothing left in the path of the current. Say so, after the display:
«این بدترین حالت است: حلقه تنظیم مانده و چیزی جلوی جریان را نمی‌گیرد. شاید بگویید ورودی کم‌مقاومت پیش‌تقویت‌کننده جریان را ۳۴ برابر کم می‌کند. به آن نمی‌توان
تکیه کرد: در این حالت حدود ۳ آمپر از خود ورودی می‌گذرد و آن را می‌سوزاند، و امپدانس ورودی سوخته یا خاموش معلوم نیست. واهم‌بندی با پیش‌تقویت‌کننده وسیله حفاظت بیمار نیست.»

**M2 (the main answer)** `_34-i-count.qmd`, «پاسخ», and summary. The number 64 is robust against the resistance (3 and 4 times the model: 64/32 = 1.26 and 1.24;
128/64 = 1.10 and 1.09; capacitors of Q 300 with the model once: 1.27 and 1.14). It is **not** robust against size, distance and depth, and the page says the answer depends on «دو چیز» only. My values:

| Case, twice the model resistance | 64/32 at 2 cm | 128/64 at 2 cm | answer |
|---|---|---|---|
| chapter (9 cm, wires 1.5 cm away) | 1.29 | 1.12 | 64 |
| ball of 7.5 cm | **1.17** | 1.06 | **32** |
| ball of 10 cm | 1.34 | 1.18 | 64 |
| wires 1.0 cm away | 1.33 | 1.18 | 64 |
| wires 2.5 cm away | **1.18** | 1.07 | **32** |
| average brain, 0.55 S/m, 52 | 1.25 | 1.12 | 64 |
| loops on 65 % of the sphere only | 1.21 | 1.03 | 64, just |

| Depth (chapter's ball) | 1 cm | 2 cm | 3 cm | 4 cm |
|---|---|---|---|---|
| 32/16; 64/32; 128/64 | 1.66; 1.48; 1.25 | 1.47; 1.29; 1.12 | 1.30; 1.16; 1.05 | 1.18; 1.08; 1.02 |
| answer with the 20 % rule | **128** | **64** | **32** | **16** |

So «در عمق ۴ سانتی‌متر و بیشتر، ۳۲ حلقه کافی است» does not use the chapter's own rule: its own table prints 1.18 for 32 over 16. Replace the
sentence before the list, and the bullet on depth, by:
«این پاسخ به سه چیز وابسته است و باید آن‌ها را آزمود:»
«**عمق.** با همین مرز، پاسخ در عمق ۱ سانتی‌متر ۱۲۸، در عمق ۲ سانتی‌متر ۶۴، در عمق ۳ سانتی‌متر ۳۲ و در عمق ۴ سانتی‌متر ۱۶ حلقه است. هر بار شعاع حلقه‌ها نزدیک به
فاصله نقطه از صفحه حلقه‌ها، یا کمی کوچک‌تر، می‌شود.»
«**اندازه سر و فاصله حلقه‌ها.** برای گویی به شعاع ۷٫۵ سانتی‌متر، یا وقتی سیم‌ها ۲٫۵ سانتی‌متر از سطح فاصله دارند، رفتن از ۳۲ به ۶۴ حلقه در عمق ۲ سانتی‌متر فقط ۱۷ تا ۱۸ درصد
می‌افزاید و پاسخ ۳۲ می‌شود. پس قالب چسبیده به سر به اندازه تعداد کانال اهمیت دارد.»
(The «شعاع نزدیک فاصله» sentence: distances from the wires 2.5, 3.5, 4.5, 5.5 cm; radii 2.4, 3.3, 4.7, 6.7 cm. If the 6.7 cm disturbs, write «تقریباً هم‌اندازه فاصله … می‌شود».)
In the summary add after «**۶۴ کانال** می‌ارزد»: «؛ برای سر کوچک‌تر یا قالب دورتر، ۳۲ کانال».

**M3** `_34-i-count.qmd`, «دلیل دیگر برای کانال بیشتر». «پس برای تصویربرداری شتاب‌یافته، ۶۴ کانال در مرکز هم می‌ارزد» rests on one volunteer comparison. The chapter's
own kind of model gives much less: at the centre 64/32 = 1.03 (one direction, 3 times), **1.04 (4 times)**, 1.32 (5 times), 1.09 (3×3); field of view 19 cm, optimum SENSE. [@keil2013parallel] itself says that the sphere
models «show a smaller effect». The measured 1.2 at R = 4 is in the source. Paste instead of the «پس …» sentence:
«مدل گوی در شتاب ۴ برتری کمتری نشان می‌دهد، حدود ۴ درصد؛ در شتاب ۵ به حدود ۳۰ درصد می‌رسد. پس سود کانال بیشتر در مرکز به مقدار و جهت شتاب و شکل سر وابسته است.»

**M4** `_34-i-count.qmd`, comparison with built arrays. (a) Keil gives Q ratio 5.9 and 4.1 for a loop **alone**, and **5.1 and 3.6 with six neighbours**. The model has
the factor 2 for the copper of the neighbours (the closing section says so), so the second pair is the fair one; 4.2 lies in both. (b) 0.14 against 0.08 is not like with like: the
model leaves out the noise of the preamplifier (0.14/1.12 = 0.125), covers the whole sphere (65 % of it: 0.114) and uses 0.7 S/m (0.55: 0.121). Each explains a part; I did not test all together. The source is not consistent
either: 8 % in the results, 9 % in a caption, 13 % in the discussion. (c) The 32 and 64 loops of the source are on one former: a fair comparison, and 1.3 in the cortex agrees. The centre was +4 %. Paste:
«$Q_u/Q_\ell$ حلقه‌های آن آرایه برای حلقه تنها ۴٫۱ تا ۵٫۹ و میان شش همسایه ۳٫۶ تا ۵٫۱ اندازه گرفته شد؛ مدل ۴٫۲ می‌دهد. همبستگی نوفه در مدل بیشتر است: میانگین ۰٫۱۴ در برابر ۰٫۰۸.
بخشی از این اختلاف از آنجاست که مدل نوفه پیش‌تقویت‌کننده را در این ضریب نیاورده، سراسر گوی را پوشانده و رسانندگی بیشتری از مغز دارد.»

**M5** `_34-j-bench.qmd`, @tbl-ch34-bench. The rows do not hold equal copper: the eight loops need 1.8 times and the sixteen loops 2.5 times the wire of the five turns. With one channel and the same
wire diameter, series turns give (centre): 7 turns 1.17, 10 turns 1.37, 14 turns 1.59 (proximity effect neglected, as in the chapter). So one winding with the wire of the eight loops beats them at the centre with **one** preamplifier, and
the lead of sixteen loops near the skin (1.57) disappears too. This makes the chapter's point stronger, and «شانزده حلقه فقط نزدیک پوست سیب جلو می‌افتد» is an effect of more wire. Paste after that sentence:
«این مقایسه حتی به سود هشت حلقه است، چون سیم آن‌ها ۱٫۸ برابر سیم پنج دور است. اگر همین سیم اضافه را دورهای بیشتر همان سیم‌پیچ کنیم، با یک کانال به حدود ۱٫۳ در هر سه نقطه می‌رسیم. اثر مجاورت دورها این مقدار را کمتر می‌کند.»
(1.8 times the wire is nine turns: between 1.17 and 1.37, about 1.3.) At 3 cm the eight loops (1.36) stay slightly ahead; the word «هر سه نقطه» gives only the value of the winding.

**M6 (safety)** `_34-h-protect.qmd`, warning box. I opened the FDA page. Confirmed: SENSE XL Torso, 1.5 and 3 T, receive-only, 16 elements, most serious class, 12 injuries, no deaths,
letter of 31 May 2024. The page does **not** say why the coil heats, and it is a change of instructions, not a removal. Placed after the traps, the box reads as if detuning had failed. The new
instructions are what a radiographer needs. Paste:
«در سال ۲۰۲۴ برای آرایه‌های تنه یک سازنده، به علت گرم شدن سیم‌پیچ هنگام تصویربرداری، فراخوانی در بالاترین رده خطر اعلام شد. ۱۲ آسیب گزارش شده بود و مرگی گزارش نشده بود. صفحه فراخوان علت فنی گرم شدن را نمی‌گوید.
آرایه‌ها جمع‌آوری نشدند، ولی دستور استفاده تغییر کرد: پرهیز از پالس‌های پرتوان، تشک و لایه مخصوص همان سیم‌پیچ، دور نگه داشتن آن از دیواره تونل و آزمون حداکثر ۴۵ دقیقه‌ای [@fda2024torsocoil].»
The rest of the box agrees with MHRA (section on burns, p. 54 and 55). **No sentence of the chapter gives permission to build for people**; the last sentence of the box and the scope section are clear. One weak place is
exercise 9, which designs a knee array and ends «همه روی فانتوم»: add «این پاسخ طرح روی کاغذ است و برای ساختن آرایه‌ای برای انسان کافی نیست.»

**M7** `_34-c-shared.qmd` and `_34-d-rss.qmd`: σ. Chapter 34 takes σ as the deviation of **one part** (d-rss), but Ψ is measured from complex readings, whose variance is 2σ² (carry list from chapter 6). Without the «واحد کردن», @eq-ch34-opt
then gives a ratio √2 smaller than @eq-ch34-quad. Also, the entries of a measured Ψ are complex: cables and matching turn the phase of each channel. Paste after the definition of Ψ in c-shared:
«خوانش‌ها مختلط‌اند، پس واریانس هر خوانش دو برابر واریانس یک بخش آن است. اگر $\boldsymbol\Psi$ را از خوانش‌های مختلط بسازید و واحد نکنید، آن را بر ۲ تقسیم کنید تا $\sigma$ در @eq-ch34-quad و اینجا یکی باشد. در آرایه
واقعی درایه‌های بیرون از قطر هم مختلط‌اند، چون کابل و مدار فاز هر کانال را تغییر می‌دهند؛ در این مثال آن را حقیقی گرفته‌ایم.»
Chapters 6 and 32 need no change for this.

**M8** `_34-l-accept.qmd`, Siemens. «پانوشت همان صفحه عرضه آن را قطعی نمی‌داند» is literally on the page, but the footnote is an old one (the page asks for software D13). The US device register lists «Head/Neck 64 MR Coil 3T» as «In Commercial
Distribution», record of 2016, with K151579, K153343, K170396 (<https://accessgudid.nlm.nih.gov/devices/04056869015262>, opened today). As it stands the reader learns that no 64-channel product can be bought. Paste:
«سازنده دیگری آرایه‌ای با ۶۴ حلقه و ۶۴ پیش‌تقویت‌کننده درون آن دارد [@siemens2026head64] که در فهرست رسمی دستگاه‌های پزشکی آمریکا در وضعیت عرضه تجاری ثبت شده است.» (add the register as a reference)

**M9** `_34-j-bench.qmd`, end of «پول و وقت». The noise figure of the bench comes from the 3 MHz amplifier of [@nasonov2026lna], but its measured input is **3 ohm**, not 1.5. Then the factor is 17.7 and 0.54 remains, not 0.28. The source is a preprint; say so in the
text (now only in the data table). Paste: «ورودی ۱٫۵ اهمی آن را ۳۴ برابر کم می‌کند و هنوز ۰٫۲۸ باقی می‌ماند؛ با ورودی ۳ اهمی، که در همان پیش‌چاپ برای ۳ مگاهرتز اندازه گرفته شده است، ۰٫۵۴.» And at the first citation: «… در ۳ مگاهرتز در یک پیش‌چاپ گزارش شده است».

**M10** `_34-i-count.qmd`, ultimate limit. «آرایه‌ها به حد ذاتی می‌رسند» and «هشت حلقه به ۹۵ درصد» are results of a perfect model at 3 T. Measured against the limit of a sphere, the arrays of [@gruber2023array128] reached 62 % (32 and 64 channels) and 70 % (128) at the centre at 7 T.
Paste after the 95 % sentence: «این عدد مدل در ۳ تسلا است. در ۷ تسلا، نسبت اندازه‌گیری‌شده در مرکز سر برای آرایه‌های ۳۲ و ۶۴ کاناله ۶۲ درصد و برای ۱۲۸ کاناله ۷۰ درصد حد محاسبه‌شده برای گوی بود [@gruber2023array128].»

## UNCLEAR

**U1** `references/refs.bib`: `fda2026airhna`, `fda2017head48`, `fda2018air` cite a third-party copy. The primary PDFs open and say the same: <https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253738.pdf> (23 January 2026, receive-only),
`…/pdf16/K163205.pdf` (letter 13 January 2017, 48 elements, MEMS switch), `…/pdf18/K182590.pdf` (16 to 30 elements, preamplifier in each). Change the addresses and the notes.

**U2** Boundary with 32 and 33. Closed chapter 32 sends the reader to 33 for the detuning circuit of a **receive** loop, but it is taught here. In `_32-z-closing.qmd` replace «تا ساختن و آزمودن آن مدار (@sec-ch33)» by «تا ساختن و آزمودن آن مدار (@sec-ch34-h-protect)»; in `_32-g-measure.qmd` step 6
«مدارهای ایمنی @sec-ch33 و @sec-ch37» by «مدارهای ایمنی @sec-ch34 و @sec-ch37». The cable sentence of `_32-b-match.qmd` may stay on 33. Proposed split: 34 has the trap on the receive loop, the passive trap and the cable trap as a need; 33 has the transmit coil's own detuning during reception, the balun and how a cable trap is built, and refers here for the current in a loop that stays tuned.

**U3** `_34-l-accept.qmd`, table, and `_34-f-block.qmd`. Coupling of **next** neighbours is the reason for preamplifier decoupling and is not in the table: −6 to −25 dB [a], −5 to −22 dB [b]. Add the row
«| کوپلاژ همسایه‌های دورتر، $S_{21}$ | با فانتوم، بقیه خارج از تشدید | $-5$ تا $-25$ دسی‌بل [a, b]{.ltr} |». For the active trap the two arrays themselves give more than 42 dB [a] and about 40 dB [b]; more than 35 dB [c] is the target of the review.

**U4** `_34-d-rss.qmd`: «تصویر پخش با وزن زیاد»; the settled word is دیفیوژن. «تصویر دیفیوژن با وزن زیاد».

## WISH

**S1** Chapter 32 gives 1.8 cm as the best single loop for a point 5 cm away; here loops of 3.3 to 4.7 cm serve such points. Not a contradiction, but the reader will ask. After the table in i-count: «در @sec-ch32 بهترین حلقه **تنها** برای یک نقطه از این هم کوچک‌تر بود. در آرایه، همسایه‌ها سهم حلقه بزرگ‌تر را می‌سازند و کوچک کردن هر حلقه سود کمتری دارد.»

**S2** [@wang2023tradeoff]: «افزایش می‌یافت» can have its number: 10.8 dB more decoupling for 0.5 dB, shown with one amplifier.

## Neighbouring chapters

- **6 and 32 agree** with this chapter (loss model, capacitors of Q 1000, 13.5 ohm, x of the bench 9.5 to 9.7). My test with capacitors of Q 300 leaves the answer. Only the two references of U2 change.
- Sources opened and in agreement, apart from the points above: both Keil papers, Gruber, Wang, Lagore (note: measured at **200 MHz**; add «در ۲۰۰ مگاهرتز» if the numbers stay), Nasonov, Yang, MHRA, Philips, the converter page (0.5 V peak to peak, −2 dBm).
- `companion/ch34/expected/handover.json`. Published and right: noise figure, gain, chain, largest signal, 64 over 32, correlation. Missing for others: **37, 33**: `tuned_loop_current` 6.3 A, `tuned_loop_body_power` 257 W peak, both «worst case, 13.5 µT»; **35**: `trap_isolation` 40 dB and the bias of
  100 mA (switching time is promised to 35 in the plan: put it on the carry list); **36**: `noise_power_200khz` −120.5 dBm, to stand beside the largest signal; **18**: one array's covariance and sensitivities, or the fact that the g-factor example of the old chapter now belongs to 18; **38, 43**: 64 channels and the noise scan before each
  examination. The note of `channels_head_3t` says «10 to 20 %»: write «12 % (16 % with the model resistance)» and «9 cm ball, 2 cm depth, 20 % rule».
- Dropped from the old text and rightly so: noise circles, 64 dB decoupling, ATF parts, «90 % at the surface». The two-channel g-factor and its program must reappear in 18.

## Not checked

Coupling between the loops of the ball and uneven current around a loop (neither model has them). The acceleration test uses one point at the centre and four orientations. Full text of Roemer 1990, Nordmeyer-Maßner 2011 and Zhang 2018 (not opened by me). Passive trap: threshold not calculated. Clearance numbers in the device register were not opened one by one. Pages were seen only as a contact sheet (first half); figures were compared in their source files.
