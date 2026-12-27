# Chapter 60, student review

Read: all printed pages 6 to 37 (p-p07 to p-p38), then the source. Page numbers below are the printed ones.
**Counts: WRONG 3, MISLEADING 6, UNCLEAR 10, WISH 5.**
The answer sections, the plan and other reviews were not used before my own guess. After my guess and after the reading
I opened the plotted data (`diagrams/data/ch60-days60.csv`) and looked at the head of `companion/ch60/expected/`.

## My beliefs, lesson by lesson (question 1)

| After | What I believed | What changed it |
|---|---|---|
| Figure 60.1 only (p6) | Day 36, give or take 5; cause: the machine itself | after day 35 the high points are gone; «دستگاه دیگر همان دستگاه نیست» told me the cause was not bottle or person |
| 60.2 | same; one step of 2 is nothing | 1.96 % |
| 60.3 | Zohreh is wrong; Hadi may be right | 94 against 86 |
| 60.4 | day 26 is chance. The change is after 35 | «روزهای ۲۷ تا ۳۵» (too early, see M3) |
| 60.5 | day 37, between 34 and 42 | last zero 36, alarm 42 |
| 60.6 | same; I trust the rule, 0.5 false alarms a year | Table 60.6 |
| 60.7 | **temperature, or the magnet on day 41** | «آهنربا ۲٫۵ درجه گرم شده»، «در روز ۴۱ چیزی در آهنربا» (see M1) |
| 60.8, 60.9 | no new belief about the case | nothing in them concerns it |
| 60.10 | only the ratio changed, so receiver chain? | Table 60.10, row 1 |
| 60.11 | the cable, or its contact | event of day 36, then 2.3 ± 0.6 against 1.1 |

I could follow everywhere, with one stop to re-read (U5). The opening question carried me to 60.6, was silent in 60.7 to 60.9, and came back in 60.10.

## WRONG

**W1 (WRONG)** p27 Table 60.11 and p28 «آنچه ما می‌دانیم»; `_60-j-answer.qmd` lines 18 and 61. Now: the cable was refitted on day 36; «برنامه از **روز ۳۶** نسبت را کم کرده بود … برآورد گروه یک روز دیرتر بود».
Problem: p6 says that the test is done «پیش از هر کار دیگر». Then the reading of day 36 comes before the refit, and the first affected reading is day 37. The story and the program disagree by exactly the one day that is called the group's error.
How I know: the two sentences side by side. Ready to paste (table row): «میز پیش از آزمون تمیز شد؛ کابل سیم‌پیچ گیرنده جدا و دوباره وصل شد»

**W2 (WRONG)** p17, `_60-e-price.qmd` line 38. Now: «در داستان، تغییر و هشدار حداکثر ۹ روز فاصله دارند.»
Problem: from day 34 to day 42 is 8 days. It is 9 **readings**, counting both ends, and the paragraph counts readings. Ready to paste: «در داستان، هشدار حداکثر با خواندن نهم پس از آغاز تغییر آمد (روز ۳۴ تا روز ۴۲).»

**W3 (WRONG, small)** p33, answer 1 of 60.4. Now: «$250 \times 0.046 = 11$». The calculator gives 11.5. With the unrounded 0.0455 it gives 11.4, which fits the 11 in Table 60.6. Ready to paste, question: «احتمال بیرون افتادن ۰٫۰۴۵۵ است»; answer: «$250\times0.0455=11.4$، یعنی حدود ۱۱»

## MISLEADING

**M1 (MISLEADING, the most important)** p19, `_60-f-known.qmd` line 3. Now: «در داستان این درس، آهنربا در ۶۰ روز حدود ۲٫۵ درجه گرم شده … در روز ۴۱ چیزی در آهنربا بسامد را ۶۰۰ هرتز کم کرده است».
Problem: same people, same machine, same 60 days, and day 41 lies inside the window 34 to 42 that I had just learnt. I was sure that this was the cause. 2.5 degrees times 0.7 % is also 1.8 %, more than half of the drop, while p27 says that the room was only 0.4 degree warmer. The answer never mentions day 41 or the 2.5 degrees.
Ready to paste, before the numbers: «برای این درس داده‌ای جدا ساخته‌ایم. این ۶۰ روز، همان ۶۰ روز @fig-ch60-scene نیستند و روز ۴۱ آن به پرسش فصل ربطی ندارد. در این داده، آهنربا در ۶۰ روز حدود ۲٫۵ درجه گرم شده و بسامد چند کیلوهرتز پایین رفته است. افزون بر آن، در روز ۴۱ چیزی در آهنربا بسامد را ۶۰۰ هرتز کم کرده است (@fig-ch60-frequency، چپ).» A different length, for example 80 days, would separate the two even better.

**M2 (MISLEADING)** 2.5 % is the program's secret, but it is used as known: p16 «همان تغییر», p18 «افت دستگاه همان ۲٫۵ درصد است» and «افت داستان» in Figure 60.5, p28 «باید اختلافی حدود ۲٫۵ درصد ببینیم» and «۴٫۹ درصد توان». The group knows only the 3.1 % of its chart and later the 2.3 % of the test. p12 brings 2.5 in as «فرض کنید».
How I know: no printed calculation before p28 gives 2.5. Ready to paste:
- p18: «فرض کنید دستگاه ۲٫۵ درصد افت کرده باشد. اگر روش خواندن بدتر باشد، همان افت بر حسب انحراف معیار کوچک‌تر است:»; label in Figure 60.5: «افت ۲٫۵ درصد»
- p16: «برنامه ۴۰۰۰ سری تازه با افتی به اندازه ۲٫۵ درصد می‌سازد»
- p28: «باید بیشتر افت ۳٫۱ درصدی نمودار را در اختلاف دو کابل ببینیم.»
- p28: «برای افت ۲٫۳ درصد، تلف شدن ۴٫۵ درصد توان کافی است.» (1 − 0.977² = 0.0455)

**M3 (MISLEADING, gives the answer away)** p12, `_60-c-point.qmd`. Now: «میانگین ۹ روز پس از آن، روزهای ۲۷ تا ۳۵، دوباره ۱۰۰٫۰ است.»
Problem: why nine days and not ten? Because the writer knows that the change comes at 36. This tells the date one lesson early, and a reader who notices sees the interval chosen after the result. Days 27 to 31 give 99.6, which serves as well.
Ready to paste: «میانگین پنج روز پس از آن، روزهای ۲۷ تا ۳۱، ۹۹٫۶ است، با عدم قطعیت $2/\sqrt5=0.9$. نشانه‌ای از تغییری بزرگ و ماندگار نیست.» On p27 the nine days can stay: the window is known there.

**M4 (MISLEADING)** p6. Now: «دستگاه دیگر همان دستگاه نیست و تا روز ۶۰ هم درست نشده است», then the question whether the cause is «دما، بطری، کسی که آزمون را انجام می‌دهد، یا خود دستگاه». The first sentence already answers the second.
Ready to paste: «ولی از یکی از این روزها به بعد، چیزی عوض شده است و تا روز ۶۰ هم به حال پیش برنگشته است.» And in the bold question: «**تغییر از کدام روز آغاز شده است؟**» The same on p13: «ولی می‌دانیم چیزی عوض شده است.»

**M5 (MISLEADING)** p24. Now: «پنج عدد، با حد سه انحراف معیار، سالی ۳٫۴ هشدار بی‌دلیل دارند.»
Problem: on p17 the group chose the double rule, 1.1 a year for each number. Five numbers then give about 5.5, not 3.4. The reader plans with the wrong price. Ready to paste: «پنج عدد، هر کدام با قاعده دوگانه @sec-ch60-e-price، سالی حدود $5\times1.1=5.5$ هشدار بی‌دلیل دارند.»

**M6 (MISLEADING)** p11. Now: «اگر فقط حد ۸۶ را داشته باشیم، دستگاه می‌تواند ۱۰ درصد نسبت خود را از دست بدهد و کسی خبردار نشود.»
Problem: at 90 the limit 86 is only two standard deviations away, so 2.3 % of the readings fall below it, about one in 44. Ready to paste: «… دستگاه می‌تواند ۱۰ درصد نسبت خود را از دست بدهد و هفته‌ها کسی خبردار نشود.»

## UNCLEAR

**U1** Nothing says what happens to $S$ after an alarm or a repair. This is the step I missed when I tried the method on my room. Ready to paste after p16 «بین روز ۳۴ و روز ۴۲»: «پس از یافتن و رفع علت، مجموع از صفر آغاز می‌شود. اگر مبنا هم عوض شده باشد، $m$ و $s$ تازه لازم است. تا علت پیدا نشده، مجموع را صفر نمی‌کنیم.»

**U2** «حد» and «هشدار» come before they are explained: p8 «حد سه انحراف معیار» and Table 60.1 «هشدار در سال», but «حد هشدار» is defined on p10 and «هشدار بی‌دلیل» on p12. Ready to paste on p8: «از هر مبنا دو حد می‌سازیم: میانگین منهای سه انحراف معیار و میانگین به اضافه آن. عدد بیرون از این دو حد را هشدار می‌نامیم.»

**U3** «حد هشدار» then has two meanings: 94 for one reading and 10 for the sum (p14, Figure 60.4). Ready to paste on p14: «مجموع هم حد خودش را دارد. آن را **حد مجموع** می‌نامیم: $h=5s=10$.» Same label in Figure 60.4.

**U4** p17 Table 60.6: the headings «$0.5s$، $1.25s$، $3s$» are sizes of the change, while «حد $3s$» in the rows is a limit. I read the table wrongly at first. Headings to paste: «خواندن تا هشدار، افت $0.5s$»، «افت $1.25s$»، «افت $3s$». The last row, «میانگین وزن‌دار», is explained only after the table; the rule of 8 readings is never discussed.

**U5** p16: from «برآورد بین ۷ روز زودتر و ۳ روز دیرتر» to «روز درست بین ۳۴ و ۴۴» the direction turns round, and I had to stop. Ready to paste: «اگر برآورد ۳ روز دیرتر از روز درست باشد، روز درست $37-3=34$ است. اگر ۷ روز زودتر باشد، روز درست $37+7=44$ است.»

**U6** p28: «عدم قطعیت این مانده حدود ۰٫۷ درصد است» cannot be obtained from the page. I get $2/\sqrt{24}=0.41$ and 0.56, together 0.69; but the baseline mean has its own $2/\sqrt{20}=0.45$, and all three give 0.82. Ready to paste: «عدم قطعیت این مانده از سه جا می‌آید: میانگین ۲۴ روز (۰٫۴۱)، میانگین مبنا (۰٫۴۵) و آزمایش کابل (۰٫۵۶). روی هم حدود ۰٫۸ درصد است.»

**U7** p27: Table 60.10 teaches me to ask which numbers changed together, but the answer never uses it. Was the voltage of the 90° pulse unchanged? Ready to paste if the author accepts it as part of the story: «ولتاژ پالس ۹۰ درجه و طول بطری در این روزها هشدار نداده‌اند. فقط نسبت سیگنال به نوفه عوض شده است. @tbl-ch60-pattern نخست زنجیره گیرنده را پیشنهاد می‌کند.»

**U8** p35: «ولتاژ نوفه با $\sqrt{TR}$». For this reader $TR$ is the repetition time, and «تکرار توالی» stands in the same paragraph. $R$ is not named. Ready to paste: «ولتاژ نوفه با $\sqrt{T\,R_{\text{coil}}}$ متناسب است؛ $R_{\text{coil}}$ مقاومت سیم‌پیچ است.»

**U9** p34, answer 3 of 60.11: «حدود شش انحراف معیار». From the printed 96.9: (96.9 − 86)/2 = 5.45. Ready to paste: «بیش از پنج انحراف معیار».

**U10** p37 and exercise 60.8: that neighbouring days may resemble each other raises the false alarms about tenfold (0.5 to 5), yet no lesson says it. For room temperature it is the first thing that goes wrong. Ready to paste in 60.6: «این عددها برای روزهای مستقل است. اگر عدد امروز به عدد دیروز شبیه باشد، مانند دمای اتاق، مجموع انباشته بسیار بیشتر بی‌دلیل هشدار می‌دهد (@exr-ch60-8).»

## WISH

**H1** A recipe of six lines at the end of 60.6 or in the summary (see question 4).
**H2** Print the numbers of days 33 to 42 beside Figure 60.4. Then I could do the real alarm by hand and not only the ten invented numbers: 102.0, 101.2, 101.2, 99.0, 97.5, 99.0, 97.9, 94.2, 97.6, 96.3. $S$: 2.1, 0, 0, 0, 1.5, 1.5, 2.6, 7.4, 8.8, 11.5.
**H3** Hardest picture: Figure 60.6, right half. Two sets of points lie on each other and the jump of one hides in the other. I would draw two panels below each other with the same axis, each with two horizontal lines: mean before and after day 41.
**H4** Can go: the EWMA paragraph on p17 with its table row, or move it to 60.12; the third derivation on p35 (hidden time), which no exercise uses.
**H5** 60.7 to 60.9 do not touch the opening question. One sentence at the start of each would hold me, for example 60.7: «آیا دما می‌تواند افت پس از روز ۳۷ را توضیح دهد؟ نخست باید بدانیم اثر دما را چگونه کم می‌کنند.»

## Question 2: calculator

Agree: 1.77; 1.96; 100 ± 6; 0.7 a year; 10 % in 40 days; Table 60.4; Table 60.5, every row; the whole running sum of days 21 to 60 (from the plotted data: 6.4 on day 26, last zero 36, 11.5 on day 42); means 100.0, 96.9, 96.9, 96.9; 24 of 24 below 100; 1.23 and 0.96; 0.66 degree, 1700, 5100, 3400 Hz; 8 %; 1.94; 0.71; 0.40 and 0.56; 0.3 % and 4.4 degrees; −0.0071; examples 60.1 to 60.3.
Disagree: 11 (W3), «۹ روز» (W2), 0.7 (U6), «شش» (U9).
Only from a program, and the text says so: Tables 60.1, 60.6, 60.8, the 81 % and 90 %. Without a source on the page: 180 Hz, slopes −2772 and −2519, 108 Hz (p19, p20). A short «در شبیه‌سازی» there would be enough.

## Question 3: where I only believed

1. p14: $h=5s$ («پیشنهاد معمول کتاب‌های آمار»). $k$ is explained, $h$ is not. First place of belief. Table 60.6 shows its price later; one sentence pointing there would help.
2. p17: all of Table 60.6. I accept it, since I know what each number means.
3. p22: the column «تنظیم فقط بیرون از حد هشدار».

Words: baseline and running sum are explained before use and keep one meaning. Limit, alarm and false alarm: U2 and U3.

## Question 4: my room temperature, from memory

Same place and hour each day; 20 ordinary days; $m$ and $s$; limits $m\pm3s$; $k=0.5s$, $h=5s$; two sums, up and down; write the rule down before looking; on an alarm record first, repeat all steps, look at the event log inside the window, change one thing.
Missing in the text: when the sum returns to zero (U1), and the check that neighbouring days are independent (U10).

## Question 5: given away too early

p6 (M4) and p12 (M3). The guess boxes are fair. No heading, figure or caption gives the day or the cause away; M1 gives a false one.

## Question 6: self-tests and exercises

I solved all self-tests and exercises 60.1 to 60.7 before the answers; for 60.8 I only predicted (more false alarms). Disagreements: W3 and U9 only.

## Ten changes that help most, in order

M1, W1, M2, M3, M4, U1, M5, U10, U4, H1.

## Not checked

Sources and citations; the simulations behind Tables 60.1, 60.6 and 60.8; whether the frequency data are meant as the same 60 days; references to chapters 57, 59 and 62.
