# Chapter 62, student review

Read: `_render/accept-ch62/p-p08` to `p-p44` (render of 12:50, 24 Dec), in order; "p." = printed page (image minus 1).
Guesses, self-tests and unfinished steps were answered before the answer pages; exercises 1, 3 and 4 were worked before the answers, exercises 2, 5, 6, 7, 8 and 9 were only read.
Plan, sources, readability standard and other reviews not opened.

**Counts: WRONG 2, MISLEADING 5, UNCLEAR 8, WISH 5.**

## Findings

**W1 (WRONG)** p. 17, caption of Fig. 62.5. Now: «عددها سهم زمان بی‌پاسخ بودن‌اند.» Problem: false for the stuck pulse; its 0.004 is a probability per day (caption of Fig. 62.4 says so).
The supply is also 0.004, so 0.004 × 0.004 on this page looks like one quantity squared.
Corrected: «همان درخت، با منبع تغذیه. یک رویداد زیر هر دو شاخه است. عدد پالس گیرکرده، احتمال در یک روز است؛ عددهای دیگر سهم زمان بی‌پاسخ بودن‌اند. برابری دو عدد ۰٫۰۰۴ تصادفی است.»

**W2 (WRONG)** p. 30. Now: (40 − 7.9)/4.6 = 6.9 s. The printed line gives 32.1/4.6 = 6.98, so 7.0. Probably computed from unrounded inputs, but a reader who checks it finds an error.
Corrected: print 7.0 in the equation and «به جای ۰٫۲۶ ثانیه، حدود ۷ ثانیه: نزدیک ۲۷ برابر بیشتر», or print one more digit of the inputs so that 6.9 follows.

**M1 (MISLEADING)** p. 17, «درخت درست». The tree leaves out the other thing that both channels share: the stop line and the gain switch. Fig. 62.1 draws that line under both channels, and Table 62.7 has a row «خرابی خود کلید بهره».
{pulse, stop line} is also a two-member cut set. Table 62.4 excludes it only for those four mornings. The morning test, as described on p. 7, looks at the lamp, and p. 12 says the lamp is not enough; so the log cannot say how often the line was dead.
The «۹۹٫۹۵ درصد» therefore holds only for the events that were drawn, one page after the warning that a tree has only what its author thought of.
Corrected, after «تقریباً هیچ چیز عوض نمی‌شود»: «این درصد فقط درباره رویدادهایی است که در درخت نوشته‌ایم. خط توقف و کلید بهره هم میان دو کانال مشترک‌اند و مجموعه برش دوعضوی دیگری می‌سازند. دفتر احتمال خرابی آن‌ها را نمی‌دهد، چون آزمون صبحگاهی فقط چراغ‌ها را می‌بیند.»

**M2 (MISLEADING)** p. 32, step three, the number that reaches the target. The 90 percent is applied to the shared failures as well: 0.1 × 0.0003. But the shared causes the chapter still lists are temperature, ground, cabinet power and one technician's hand.
A technician who sets both thresholds wrongly (self-test 3 of 62.5) makes exactly the shifted threshold that the same page calls «هنوز نهفته».
How I know: if the shared part is not revealed, 0.1 × 0.003 + (0.9 × 0.0003)² = 3.0 × 10⁻⁴, three times worse than the target. The «بله» in Table 62.10 depends on this one unstated assumption.
Corrected, after «سه برابر بهتر از هدف»: «این حساب فرض می‌کند که خرابی‌های مشترک هم به همان نسبت ۹۰ درصد آشکار شوند. اگر هیچ خرابی مشترکی آشکار نشود، عدد نزدیک ۰٫۰۰۰۳ می‌ماند و به هدف نمی‌رسیم. پس نخست باید خرابی‌های مشترک را آزمود، مثلاً آستانه‌ای که یک نفر برای هر دو کانال نادرست تنظیم کرده است.»

**M3 (MISLEADING)** pp. 7–9 against pp. 40 and 42. I took the log for measured data until p. 40: «دفتر ۵۰۰ صبح … داستان؛ فرض آموزشی», and p. 42: «هیچ مداری ساخته یا آزموده نشده است». But p. 9 says of the desktop machine «که ساخته شده است».
Corrected, p. 8, after the sentence about 10,000: «دفتر و عددهای آن داستان این فصل‌اند، نه داده اندازه‌گیری‌شده؛ راه حساب واقعی است.» And p. 9: «دستگاه رومیزی، که در داستان کتاب ساخته شده است، و طرح ۳ تسلا، که در داستان هم فقط روی کاغذ است.»

**M4 (MISLEADING)** p. 27. Now: «هر ورودی را تصادفی در بازه‌اش انتخاب کردیم.» I understood an equal chance everywhere between one tenth and ten times. My own trial of 400,000 draws done that way gives a 90 percent range of 8 × 10⁻⁵ to 1.1 × 10⁻² and a median of 1.8 × 10⁻³.
Your range (5.5 × 10⁻⁷ to 1.1 × 10⁻³) comes only when the draw is even on a logarithmic scale.
Corrected: «پس ۴۰۰ هزار بار هر ورودی نامطمئن را در بازه‌اش تصادفی انتخاب کردیم، یکنواخت در مقیاس لگاریتمی: «یک‌دهم تا یک برابر» و «یک تا ده برابر» شانس یکسان دارند.»

**M5 (MISLEADING)** p. 26, Table 62.7, row «کنتاکت جوش‌خورده»: «برقرار / وصل می‌ماند». In Fig. 62.9 the two contacts are in series. If one is welded and both channels ask for a stop, the other contact opens and the gain is cut. The row holds only when the welded channel is the only one that asks.
Corrected, row: «کنتاکت جوش‌خورده، وقتی فقط همان کانال توقف می‌خواهد». Under the table: «اگر کانال دیگر هم توقف بخواهد، کنتاکت آن حلقه را باز می‌کند. ولی اتصال به تغذیه هر دو کنتاکت را با هم دور می‌زند.» This also answers self-test 1.

**U1 (UNCLEAR)** p. 20. «فقط ۲۹ دقیقه» comes before the rule that gives it. With what I had (half times half) I got 500 × 0.005 × 0.006 = 0.015 day = 22 minutes and thought I was wrong.
Corrected: move the sentence below Eq. 62.5: «با این رابطه، اگر همه خرابی‌ها نامربوط بودند، در ۵۰۰ روز فقط $500\times0.010\times0.012/3=0.02$ روز، یعنی ۲۹ دقیقه، بی‌حفاظت می‌ماندیم.»

**U2 (UNCLEAR)** p. 21, Table 62.5, first row. λT/2 with 30 days gives 0.12 and 60 days, not 61. The table seems to add the unrelated part (0.002 × 0.004 × 30²/3 = 0.0024). Also λT = 0.24 there, which is not «بسیار کوچک‌تر از ۱».
Corrected, caption: «… هر دو بخش، مشترک و نامربوط، جمع شده‌اند. در ردیف ۳۰ روز، $\lambda T=0.24$ است و تقریب خطی کمی زیاد می‌دهد.»

**U3 (UNCLEAR)** p. 12. Now: «آزمون باید به قدر کافی سخت باشد.» A "hard" test sounds like more power; the example needs less power, just above the limit.
Corrected: «**آزمون باید نزدیک حد باشد.** پالس آزمون هادی ده‌ها برابر حد توان دارد. پس آستانه‌ای که ده برابر زیاد شده هم در آزمون صبحگاهی قبول می‌شود.»

**U4 (UNCLEAR)** p. 16. 5 × 0.012⁴ ≈ 10⁻⁷: I could not say where the 5 comes from, and the exact count is three times smaller without a reason. This is the first place where I could only believe.
Corrected: «پنج راه هست که چهار صبح از پنج صبح را برگزینیم، پس احتمال حدود $5\times0.012^4\approx10^{-7}$ است. در شمارش دقیق، هر صبحی که به کار رفت از شش صبح کم می‌شود؛ نتیجه $3\times10^{-8}$ است.»

**U5 (UNCLEAR)** p. 22. «۱۵۲ وات بر کیلوگرم» cannot be rebuilt. Table 62.13 gives 24 kW and 0.6, and 24,000 × 0.6/75 = 192. The same for 4.6 W/kg from 1 kW on p. 30.
Needed: one line with all the factors, in the text or in Table 62.13. I cannot write it, because the missing factor is not in the chapter.

**U6 (UNCLEAR)** p. 23, Fig. 62.8. The caption says the circle is the arrival at a chosen state, but two circles are labelled «هنوز ولتاژ دارد» and «هنوز ۲۰ میلی‌تسلا». Table 62.6 then says that the safe state of the magnet is that the field stays. The left four decades are empty.
Corrected, caption: «دایره: لحظه‌ای که مقدار نوشته‌شده به دست می‌آید؛ این لحظه لزوماً حالت امن نیست. ضربدر: پر شدن حد ۱۰ ثانیه‌ای گرمایش.» Start the axis at 1 ms.

**U7 (UNCLEAR)** p. 33. «۵۰۰ صبح بی‌عیب فقط می‌گوید احتمال کمتر از ۰٫۶ درصد است.» The 95 percent is missing; it appears only in exercise 62.6 and the answers.
Corrected: «۵۰۰ صبح بی‌عیب، با اطمینان ۹۵ درصد، فقط می‌گوید احتمال کمتر از ۰٫۶ درصد است.»

**U8 (UNCLEAR)** p. 25. Fig. 62.9 shows the dashed bypass with «بهره می‌ماند» above the box that asks me to guess what the relay sees. I read the answer before the question.
Corrected: put the box before the figure, or draw the bypass in a second figure after the answer.

**S1 (WISH)** pp. 8–9. The goals («اثر بخش مشترک») and Fig. 62.2 («بخش مشترک») name the answer before the search. Goals: «نشان دهید چرا دو حفاظت ممکن است با هم از کار بیفتند، و اثر فاصله آزمون‌ها را حساب کنید»; in the figure: «چرا با هم؟».

**S2 (WISH)** p. 14. The log says two pulses stuck. I waited to hear what stopped them, and never did. One sentence: «هر دو بار کانال‌ها سالم بودند و بهره را قطع کردند.» (if that is the story).

**S3 (WISH)** p. 32, Table 62.10. The fourth row gives 0.00012, the same digits as Hadi's wrong product on p. 8. I looked for a link that does not exist. Use 50 or 70 percent (0.00015 or 0.00009).

**S4 (WISH)** pp. 17 and 22. English labels inside equations («pulse, supply», «own A, own B», «pulse limit», «watchdog»), while the figure beside them has Persian names. Use the names of the figure.

**S5 (WISH)** p. 36, example 62.3. «پالایه را … چقدر کوتاه کنیم» has no solution (30 + 0.1 > 30). It is a good trap, but I doubted my arithmetic. Add: «آیا اصلاً ممکن است؟»

## The special questions

1. **Opening.** After p. 7 I guessed the common stop line. After row 3 of Table 62.1 (nothing replaced, cabinet off and on) I changed to a shared supply that had locked itself. That was a guess from one clue.
   I could give a reason on p. 16: Table 62.4 removes the other candidates one by one, and fault injection on p. 17 shows that the supply can do it.
   It is a fair puzzle: only a product, a count and «انتظار ۰٫۰۶، دیده شد ۴» are needed. The four-of-five count (U4) is the only step beyond me. The goals and the map spoil part of it (S1).
2. **Rate to dead time.** Yes. With 0.008 per day and a test every 7 days: peak 0.056, mean 0.028, 14 days in 500, before I saw the table. Self-test (2.1 percent) and exercise 62.4 (0.11 percent) also came out right.
   The one third for two channels I could repeat, because the text says why both are large at the same time.
3. **Tree from memory.** Top: stuck pulse not cut. AND of: pulse sticks (0.004 per day); power channel dead = OR(own 0.001, supply 0.004); time channel dead = OR(own 0.002, supply 0.004), the same supply box under both.
   I would attack the supply first: it is in the two-member set that carries almost all of the sum, and ten times better channels change nothing. Then the pulse itself, which is in every set.
   I stopped at the stop line: I wanted to draw it as a second shared box and had no number and no permission from the text (M1).
4. **Words, with a gas cooker.** Hazard: gas. Sequence: the flame goes out and the valve stays open. Hazardous situation: a person in a kitchen full of gas. Harm: burn or poisoning. Risk: how likely that harm is, together with how bad.
   Residual risk: what remains after the flame sensor and the window. Interlock: no gas unless the sensor is hot. Safe state: valve closed, window open. All seven separated.
   Least sure: interlock against protective channel, because in 62.8 the channel's contact is a part of the interlock; and safe state for the magnet (U6).
5. **Learn or recite?** I learn from 62.3 to 62.6, 62.8 and 62.11. It recites in three places: p. 10, second half (benefit, intended use and foreseeable misuse in one paragraph, used little later); Table 62.2 on p. 11 (a contents list as questions); p. 24, single fault condition, first paragraph.
   The second paragraph there (a hidden first failure is no longer single) is excellent and could come first.
6. **Taken for measured, but assumed.** The whole log (M3); two stuck pulses; 0.1 for the common share at the desktop machine (a power-plant screening value, said on p. 18 but not repeated on p. 32); 90 percent revealed (said); 152 and 4.6 W/kg (model); 237 s and 23 s (model, said).
   Table 62.8 is clearly marked as assumption: good.
7. **Least missed.** 62.12, voting: correct and clear, but the story is finished. Of the main lessons, the middle of 62.7 (windowed watchdog).

## Lesson by lesson

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 62.2 | Hazard exists without any fault; risk is harm probability with severity | p. 10, «چنین شرطی نداشت» | yes, cooker |
| 62.3 | Ask of each part how it fails and who notices | p. 12, «سخت» | yes, slow clock |
| 62.4 | Tree goes from the event to combinations | none | yes |
| 62.5 | One shared cause sets the floor | p. 16, factor 5 | yes |
| 62.6 | Hidden failure lasts half an interval | p. 20, 29 minutes | yes |
| 62.7 | Four times must fit; "off" is not always safe | p. 22, 152; Fig. 62.8 | partly, densest lesson |
| 62.8 | Silence should mean stop | p. 26, welded contact | yes |
| 62.9 | A number without a range decides nothing | p. 27, how the draw was made | partly |
| 62.10 | Less power first, warning last | p. 30, 4.6 W/kg | yes |
| 62.11 | Separate, reveal, reduce; small numbers cannot be shown by waiting | p. 32, 90 percent | yes |
| 62.12 | Voting trades two errors | none | repeat only |

**Story in short.** Two channels die together far too often. The table finds silent failures, the tree finds combinations, the log finds the shared supply. Tests shorten the hidden time; a loop makes silence mean stop.
Numbers are uncertain, so reduce power first. The new design reaches the target in the model only. The question carries to 62.11. The two breaks are the jump to the 3 T design in 62.2 and in 62.7; the second is long enough that I forgot the supply.

**Figures before words:** Fig. 62.3 before its terms works well. Fig. 62.8 does not.
**Numbers hide the idea:** p. 23, the three bullets (2.45 ms, 12 ms, 41 kJ, 237 s, 50 V, 23 s, 20 mT) under a table that already has the idea.
**Too thin:** fault injection, two sentences, although the final answer rests on it. **Too dense:** 62.7.
**Would have stopped reading:** p. 24, after the windowed watchdog.

## Ten changes that help most

1. Say what the 90 percent means for shared failures (M2).
2. Put the stop line into the tree, or say why it is missing (M1).
3. Tell on p. 8 that the log is a story (M3).
4. Caption of Fig. 62.5 (W1).
5. «نزدیک حد» in place of «سخت» (U3).
6. State the logarithmic draw (M4).
7. Welded contact row (M5).
8. Move the 29 minutes below its equation (U1).
9. Shorten 62.7: windowed watchdog to a note, two of the seven numbers out.
10. Take the answer out of the goals and the map (S1).

## Not checked

Sources and citations; numbers taken from other chapters (24 kW, 152 W/kg, 264 T/m/s, 11 MJ, 23 s, 237 s, 0.66 W); the companion program was not run. `?@sec-…` marks were ignored as draft marks.
Recalculated by hand: the products, trees, Eqs. 62.3 to 62.5, Tables 62.5, 62.10 and 62.11 and the worked examples; by a short program: only the draw of 62.9.
