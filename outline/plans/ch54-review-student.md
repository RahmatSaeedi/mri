# Chapter 54: student review

Read once, p08 to p44 (image numbers; printed page = image minus 1). Every guess, self-test and unfinished step was answered before its answer page was opened.
**Counts: WRONG 0, MISLEADING 2, UNCLEAR 9, WISH 4.**

## The six special questions

1. **Opening.** My guess on p08: the wire is an antenna, catching outside and radiating inside; "about 30 dB left", a number without a reason. I could give a reason on **p21-22** (wire and pipe form a coaxial cable, no cutoff). Why the amount is so bad came on p25. My number was too kind (16).
   Rivals: one sentence excludes them all: the wire is pulled out, the corridor wave is still there, the line is gone. Door, window and pipe were not changed, so none of them is the cause. The thermometer as a source falls because the same wave, at the same moments, is seen in the corridor. One gap: the wave switches on and off by itself. Putting the wire back would close it (N1).
2. **Decibels.** Not always. I was stopped four times: p10 step 1 (24.1 dB is a power ratio, and eq. 54.3 on the same page is 20 log of a field ratio, without a word about it); p23 (-16.3 dB from a squared bracket: power); **p25 (2700 times, but 59 dB; I get 69)**; p30 (-10 log(1-ρ²)). The levels in dBm were always recognisable by their unit. See M1, U1.
3. **The pipe.** Yes, without looking back: d = 8 cm, L = 25 cm, 64 MHz. f_c = 1.841·3e8/(π·0.08) = 2.2 GHz, far above 64 MHz; S = 32·25/8 = 100 dB. Best lesson of the chapter. Exercise 54.5 later asked for exactly this and agreed.
4. **List from memory** (written after p38): air, gas hose, metal-free fibre: through a pipe with L of about 3d, joined to the wall all round; large vent: many narrow pipes; shielded cable: shield joined all round where it passes; any other conductor: feed-through filter, body joined all round; gradient cables: the maker's own filter; water and salt water: count as conductors; window: two meshes, edges joined; door: contacts every 1-2 cm; every new crossing: report and test again.
   What I missed when I compared: mains, lamps, bell, fire alarm (they are in half a sentence on p27); the pressure outlet as a hole (p34); the helium vent pipe. For the vent pipe, a large metal tube through the copper, **the chapter never says how it is treated**. The list has to be collected from p20, 21, 22, 27 and 34 (N2, U8).
5. **Magnetic and building part.** 54.9 is the same story: the body is the wire in the pipe, a real surprise. 54.11 has a link (tight for waves is also tight for gas), but it is stated only in the closing box. 54.10 reads as a second chapter: copper plays no part, and most numbers come from Ch 20, 22, 24 and 28. The text says honestly that these are supplementary, so I was not deceived, but the pull ends on p27.
6. **Least missed:** 54.10. Inside 54.9, the part on the reference receiver (p29-30): right, but another subject. I would miss 54.4, 54.6 and 54.8 most.

## The story in six sentences

A room that passed at 100 dB shows a line some weeks later. A steady wave must be compared with the noise of one column, so 85 dB is needed. Copper gives far more, at any practical thickness. What leaks is the length of a slot, so doors need close contacts. An empty narrow pipe stops the wave, but a wire in it makes a coaxial cable and leaves 16 dB. Only a filter joined all round, or no conductor at all, repairs it. No break up to p27; one contradiction later (M2).

## Lessons

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 54.2 | compare the wave with the noise of one pixel width | p10, step 1 and 3 (4RP taken from Ch 32) | yes, exercises 1, 2 |
| 54.3 | thin copper already reflects enough | none; near source is short | yes, exercise 3 |
| 54.4 | current must go round the length | p16, eq. 54.7; p17, eq. 54.8 | yes, but not self-test 3 (U2) |
| 54.5 | contacts turn a seam into short slots | p20: two meshes 100, not 112 (U3) | yes |
| 54.6 | below cutoff 32 dB per diameter; a wire removes cutoff | none | yes, own pipe |
| 54.7 | attenuation is a difference of two readings, at one place, on one day | p24, exponential law | yes, exercise 7 |
| 54.8 | the wire carries the field past the copper | p25, 5.2 µA and 59 dB | partly: I cannot find the current myself |
| 54.9 | the body is the wire | p29-30, u, v, ρ close together | formula only |
| 54.10 | look both ways: out of and into the magnet | p32, "good" and "worse" steel | no |
| 54.11 | the room is also closed to gas | none | yes, exercise 9 |

**First place where I could only believe:** p16, eq. 54.7. The step from l³ to the exact form is sent to p40, and there it is "known from the solution" with elliptic integrals. The l³ argument before it is good enough to carry on.

## Findings

**M1 (MISLEADING)** p25. Now: «۲۷۰۰ برابر مقدار مجاز ۰٫۲۰. توان خط ۵۹ دسی‌بل بالاتر از نوفه یک پیکسل است.» Problem: 20 log 2700 = 69, so the two sentences seem to disagree. How I know: the allowed power was set 10 dB below the pixel noise on p09; 69 - 10 = 59. Ready to paste:
«میدان معادل در محل سیم‌پیچ ۵۴۰ میکروولت بر متر است؛ ۲۷۰۰ برابر مقدار مجاز ۰٫۲۰، یعنی ۶۹ دسی‌بل بالاتر از آن. مقدار مجاز خود ۱۰ دسی‌بل پایین‌تر از نوفه یک پیکسل بود؛ پس توان خط ۵۹ دسی‌بل بالاتر از این نوفه است.»

**M2 (MISLEADING)** p32, under Table 54.8. Now: «مس در برابر دو سطر اول کمکی نمی‌کند، چون تغییر آن‌ها بسیار آهسته است». Problem: row two is vibration of chillers and pumps, an alternating change, and p13 says that at 50 Hz only 0.40 of the field remains. That is not "no help", and not "very slow". How I know: eq. 54.5 with the chapter's sphere gives 0.91 at 10 Hz and 0.40 at 50 Hz. Ready to paste:
«مس در برابر سطر اول کمکی نمی‌کند، چون تغییر آن بسیار آهسته است. در برابر سطر دوم هم نمی‌توان به آن تکیه کرد: معادله ۵۴.۵ در ۱۰ هرتز نسبت ۰٫۹۱ و در ۵۰ هرتز ۰٫۴۰ می‌دهد، و مس لرزش خود آهنربا را کم نمی‌کند.»

**U1 (UNCLEAR)** p10, before step 1. Problem: field ratios, power ratios and levels appear on one page without a rule. Ready to paste:
«در این فصل سه نوع عدد دسی‌بلی هست. نسبت دو توان با `10 log` و نسبت دو میدان با `20 log` حساب می‌شود؛ چون توان با مربع میدان متناسب است، هر دو برای یک موج یک عدد می‌دهند. عددی با یکای dBm نسبت نیست: توانی است که با ۱ میلی‌وات سنجیده شده است.»
On p23 add after the Friis line: «این نسبت دو توان است، پس `10 log` آن را می‌گیریم.»

**U2 (UNCLEAR)** p18, self-test 3 of 54.4. Problem: the answer (p38) needs a 1/r³ term that the lesson never shows. I answered "k² is smaller" and knew that 3 m is not far, but could not go on. Ready to paste after eq. 54.8 on p17:
«اگر $r$ بسیار کمتر از $\lambda/2\pi$ باشد، $1/r^3$ جای $k^2/r$ را می‌گیرد: $H/H_\text{موج} \approx \alpha/(\pi r^3)$. در این فاصله، میدان به بسامد بستگی ندارد.»

**U3 (UNCLEAR)** p20. Now: «دو لایه توری با فاصله ۵ سانتی‌متر ۱۰۰ دسی‌بل می‌دهد». Problem: 56 + 56 = 112; the reader thinks of a misprint. Ready to paste:
«دو لایه توری با فاصله ۵ سانتی‌متر ۱۰۰ دسی‌بل می‌دهد، نه ۱۱۲: فاصله آن‌ها بسیار کمتر از طول موج است و موجی که میان دو لایه باز می‌گردد بخشی از تضعیف را از میان می‌برد.»
(The expert should confirm the reason; my own two-sheet calculation gives 100.)

**U4 (UNCLEAR)** p26. Now: «راه جریان به دیوار ۳۹ اهم مقاومت پیدا می‌کند». Problem: 40 and 1.25 invite the sum 41. Ready to paste:
«مقاومت القایی سیم و مقاومت خازن علامت مخالف دارند؛ پس راه جریان به دیوار ۴۰ − ۱٫۲۵ یعنی ۳۹ اهم مقاومت پیدا می‌کند، نه ۱٫۲۵.»

**U5 (UNCLEAR)** p25, step two. The answer of the chapter hangs on 5.2 µA, which comes from the program without a warning that it cannot be found by hand. Ready to paste:
«این جریان تنها عدد این سه گام است که با دست به دست نمی‌آید: برنامه برای این سیم، با شعاع ۲ میلی‌متر، در دهانه درونی لوله ۵٫۲ میکروآمپر می‌دهد.»

**U6 (UNCLEAR)** p21. The radius of the wire is never stated in the lesson; it can only be guessed from ln(25/2), and it is given on p42. Ready to paste: «مقاومت موجی آن برای سیمی به شعاع $a = 2$ میلی‌متر:»

**U7 (UNCLEAR)** p19. The letter s is the distance between contacts, and half a page later the width of a mesh strip. Use another letter, for example w, in eq. 54.9, on p20 and in derivation 5 (p41).

**U8 (UNCLEAR)** p34. The helium vent pipe is a large metal pipe through the copper, exactly what p27 forbids without contact, and nothing is said. Needs one sentence from the expert. By the chapter's own rule: «خود لوله تخلیه نیز رساناست و باید در محل عبور دورتادور به دیوار وصل باشد؛ جزئیات آن را سازنده تعیین می‌کند.»

**U9 (UNCLEAR)** p32. Now: «با فولاد خوب ۰٫۸۵ و با فولاد بدتر ۱٫۱۶». Good in what? Ready to paste (check against Ch 28): «با فولادی که میدان را بهتر در خود جمع می‌کند ۰٫۸۵ و با فولادی ضعیف‌تر از این نظر ۱٫۱۶ میلی‌تسلا شد.»

**N1 (WISH)** p08. Close the last gap in the opening: «سیم را بیرون می‌کشند. موج راهرو هنوز هست، ولی خط از تصویر ناپدید می‌شود. سیم را بازمی‌گردانند و خط هم بازمی‌گردد.»

**N2 (WISH)** p27, after «قاعده دیوار». One table for the whole chapter:

| آنچه از دیوار می‌گذرد | کار لازم |
|---|---|
| هوا، گاز، فیبر نوری بی‌فلز | لوله رسانای خالی، متصل به دیوار؛ برای ۱۰۰ دسی‌بل طول حدود سه برابر قطر |
| هوای زیاد و خروجی فشار | صدها لوله باریک کنار هم |
| کابل محافظ‌دار | اتصال دورتادور محافظ در محل عبور |
| برق، چراغ، زنگ، سیم سنجش | فیلتر عبوری برای هر رسانا |
| کابل گرادیان | فیلتر سازنده دستگاه |
| شلنگ آب | مانند رسانا؛ نه از لوله هوا |
| نور پنجره | دو لایه توری، لبه‌ها متصل به دیوار |
| افراد، از در | تماس‌های فنری نزدیک به هم |

**N3 (WISH)** p33, opening of 54.11: put the link first: «پوسته‌ای که برای موج بی‌درز ساخته شد، برای گاز هم بسته است.»

**N4 (WISH)** p28-30: move the reference receiver to its own short heading at the end of 54.9, after «محل دستگاه رومیزی», marked as optional.

## Figures, density, stopping

- Figure 54.4 comes a page after the words that need it (p14, then p15). I read the paragraph twice. The figure itself is the best one. Figures 54.7 and 54.10 come before their words, which helped.
- Too dense: p24 (room modes, exponential law, standard, survey of 51 rooms on one page), p28 (nine measured numbers in two paragraphs), p30.
- Too thin: near source on p13; the three-part filter in Table 54.5 (117 dB, no reason why a coil between two capacitors helps).
- Numbers hide the idea on p28: 85, 1.25, 55, 25, 1.2. Two pairs (85 to 1.25; 55 to 1.2) would do.
- The opening question carried me to p27 without effort. I would have stopped on p30, or skipped to the summary.

## The ten changes that help most

1. M1. 2. U1. 3. N2. 4. M2. 5. U2. 6. U5 with U6. 7. U3 and U4. 8. Figure 54.4 beside its paragraph. 9. Shorten 54.10 and N4. 10. N3.

## My answers

- Guesses: 54.2 transmitter, about 40 dB more (printed 77: right direction, far too small). 54.3 over 200 dB (236). 54.4 slot, far more than ten times (78). 54.11 an outward door is not enough (agrees).
- Self-tests: all agree with p38-39 except 54.4 no. 3 (U2).
- Steps in the examples: 2.7 cm; one third; 91 dB. All agree. Exercises 1 to 9 all agree.

## Not checked

Sources, companion programs, the wire model (5.2 µA, 16 dB, 10-64 dB), filter values, the field lines of 54.10, safety rules. Other chapters were not opened, so U9 needs Ch 28. The images were re-rendered at 13:11, while I was reading; the contact sheets have the same byte sizes as before, so I take the pages to be unchanged.
