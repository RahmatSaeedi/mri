# Chapter 48, student review

Read: images p08 to p42 of `_render/accept-ch48/` (files of 24 Dec, 14:20), once, in order; every guess and self-test answered before its answer.
Page numbers below are the PRINTED ones (image minus 1). After reading I did pencil sums, and one timing test of my own for W1 and M1.

**Counts: WRONG 1, MISLEADING 4, UNCLEAR 9, WISH 5.**

## The story in six sentences

A tube at 50 mm/s is 59 mm behind in the image. Computing 17 times faster only brings that to 43 mm. Counting from the middle line shows that 766 of
1177 ms belong to acquisition, not to the computer. Memory order, preparation, queue, card, number of bits and chip are examined for the computing part.
Then even zero computing time is seen to miss the goal, so the acquisition must change: 32 lines, middle line last. The result is 183 ms, 9.2 mm.
**Breaks:** pp. 13 to 26 (sections 48.4 to 48.9) improve the part that p. 11 has already shown to be nearly irrelevant; and the final picture is never shown.

## Findings

**W1 (WRONG)** p. 13, «بسته ۶۴ بایتی». Now: «وقتی به ستون بعد می‌رسیم، بسته‌های پیشین از حافظه نهان بیرون رفته‌اند، چون ۶۴ مگابایت در ۳۲ مگابایت حافظه نهان این رایانه جا نمی‌شود.»
Problem: the next column needs only the packets of the previous column again: 4096 × 64 bytes = 0.26 MB. That fits in 32 MB more than 100 times. The size
of the whole table is not the reason.
How I know: the sum above, then a test (numpy, float32, one thread, 9 repeats, busy machine, median ms):

| table | rows | columns | ratio |
|---|---|---|---|
| 4096 × 4096 | 40 | 536 | 13 |
| 4096 × 4112 | 55 | 130 | 2.4 |
| 4100 × 4100 | 51 | 138 | 2.7 |
| 2048 × 2048 | 12 | 74 | 6 |
| 2048 × 2064 | 15 | 33 | 2.2 |

16 more columns, the same number of additions per number and the same packets: most of the effect disappears. So most of the «۹ برابر» belongs to the row length
being a power of two. The likely mechanism (from memory, not tested; expert to confirm) is that such addresses compete for the same few places in the cache.
The heading «همان جمع، ۹ برابر زمان», table 48.2, self-test 1 and 3 with their answers (p. 36) and «تا ۱۶ بار» all lean on the wrong reason.
Corrected, ready to paste (if 4096 stays; expert to confirm the second reason):
«به ترتیب ستون، عدد بعدی یک ردیف پایین‌تر و در بسته‌ای دیگر است. یک ستون به ۴۰۹۶ بسته نیاز دارد، یعنی ۰٫۲۶ مگابایت. این مقدار در حافظه نهان جا می‌شود، ولی نه در سریع‌ترین بخش آن. طول ردیف هم توانی از دو است و بسته‌های یک ستون بر سر چند جای محدود حافظه نهان رقابت می‌کنند. پس بسیاری از بسته‌ها پیش از ستون بعد بیرون می‌روند و باید دوباره بیایند: هر بسته تا ۱۶ بار.»
Better: measure again with 4096 × 4112, print that ratio (about 2 to 3), and give the power of two as a second, separate row.

**M1 (MISLEADING)** p. 13, table 48.2, first row. Now: «برای جدول کوچک ترتیب تقریباً بی‌اثر است» with 35 and 41 ms, explained by the cache.
Problem: 200 × 4096 = 0.8 million numbers take 35 ms, while 16.8 million take 110 ms. The table that «stays in the cache» is over 6 times SLOWER per number.
The row measures the 12 800 calls of `.sum()`, not memory. How I know: the same loop with rows of ONE number instead of 64 took 26 ms, against 25 ms for 64.
So the row cannot show that order is harmless. Correction: do the loop in a compiled function, or use a middle size (1024 × 1040: 3.6 and 3.9 ms in my test, few calls and
a real comparison). Minimum text: «در جدول کوچک، بیشتر زمان صرف فراخوانی تابع می‌شود، نه خواندن عددها؛ پس این ردیف درباره حافظه چیزی ثابت نمی‌کند.»

**M2 (MISLEADING)** p. 25, «زمان». Now: «کارت همین جمع را همراه با همه تبدیل‌ها در ۰٫۵ میلی‌ثانیه انجام داد… پس یک نسخه از مدار سریع‌تر از کارت نیست.»
Problem: p. 20 taught me never to use the card's bare computing time. With start-up and copying the card needs 5.0 or 8.9 ms, and the circuit 4.2 ms. By the chapter's own rule the
circuit wins, or at least the comparison is open. Corrected: «محاسبه خالص کارت، همراه با همه تبدیل‌ها، ۰٫۵ میلی‌ثانیه بود؛ با راه‌اندازی و کپی، ۸٫۹ میلی‌ثانیه. مدار فقط جمع را در ۴٫۲ میلی‌ثانیه انجام می‌دهد و تبدیل‌ها و رساندن داده به آن در این عدد نیست. پس از این عددها نمی‌توان گفت مدار سریع‌تر است.»

**M3 (MISLEADING)** p. 29, figure 48.11. The red line stands at 200 ms after the middle line, but the lower bar begins at −20. Its real length is 169 ms, not the 149 that I read at its end, so
the margin looks 20 ms too large. Correction: start both bars at zero and put the 20 ms as a first piece, named «پیرتر دیده شدن لوله». Say in the caption that these are means and that the goal is judged by the largest value, 183.

**M4 (MISLEADING)** pp. 28 and 29, the answer. The goal says «همیشه»; the last row is the largest of 70 images on a computer that was busy. The margin paragraph on p. 29 admits this, but
«ردیف آخر جدول هدف را برآورده می‌کند» comes first and without condition, and the summary on p. 35 has no condition. Corrected: «ردیف آخر جدول 48.8 در این ۷۰ تصویر هدف را برآورده کرد.» In the summary add «در ۷۰ تصویر آزمایش».

**U1 (UNCLEAR)** One reconstruction of 128 lines has six times: 335 (p. 9), 347, 104 and 24 (p. 16), 50.3 (p. 12), and 20 or 8.9 for the card (pp. 7, 20). The reason for 20 against 8.9 comes only on
p. 39. I never learned which program table 48.1 timed. Add to its caption which program and which part. On p. 16 after table 48.3: «زمان ۳۳۵ در زنجیره زنده سنجیده شد و ۳۴۷ در تکرار پیاپی.» On p. 20 after 8.9: «در زنجیره زنده همین مرحله ۲۰ میلی‌ثانیه بود، چون گرفتن سطرها از کابل هم در آن است و کارت میان دو تصویر بیکار می‌ماند.»

**U2 (UNCLEAR)** p. 16, table 48.3, row «برنامه تازه، همه کار پس از سطر آخر»: 104 ms. My sum from the other rows is 128 × 0.10 + 24 = 37. For a quarter of the lines: 32 × 0.12 + 7.8 = 11.6, printed 22. What fills the rest? One sentence is missing.

**U3 (UNCLEAR)** p. 28: the extra age is 26, 20 and 12 ms for 25, 50 and 100 mm/s. Why it depends on speed is not said; here I could only believe. Give the reason, or say openly «علت این وابستگی را در این فصل بررسی نمی‌کنیم».

**U4 (UNCLEAR)** Noise. p. 27 says 2.7 times on average, p. 38 says 0.02 with all lines: that gives 0.054, but p. 22 uses 0.060 (3 times). Say what 0.060 is (a rounded upper value? another region?).

**U5 (UNCLEAR)** p. 21: «5.0 + 30 × 2 × 0.18». 0.18 appears from nowhere; the only computing time I know is 0.52. Add: «محاسبه خالص کارت با یک‌چهارم سطرها ۰٫۱۸ میلی‌ثانیه بود» (if that is what it is).

**U6 (UNCLEAR)** p. 14: the array in the cache took 12 instead of 48 ms, that is about 4.4 billion operations per second, still a sixth of P = 25. By equation 48.3 I expected the processor limit. Say why it is not reached. Also 25/5.3 is 4.7, printed 4.8.

**U7 (UNCLEAR)** p. 19, «میانگین کافی نیست» is six lines for an idea on which the answer depends. I learned THAT the largest value counts, not what one late image does. Add an example: «با میانه ۷٫۸ میلی‌ثانیه لوله ۰٫۴ میلی‌متر جلو می‌رود و با ۲۱ میلی‌ثانیه ۱٫۱ میلی‌متر. اگر حاشیه هدف فقط ۰٫۵ میلی‌متر باشد، میانه می‌گوید هدف برآورده شده و همان یک تصویر آن را می‌شکند.»

**U8 (UNCLEAR)** Code. p. 15: `64:192`, `sign_sample`, `sign_line` are not explained. p. 24: a full page of circuit code; only three points are explained (p. 25) and I skipped the rest. pp. 19 and 20: the card program is cut by the page break.

**U9 (UNCLEAR)** Guesses given away: the heading of 48.4 says «۹ برابر» above the question whether it is 1, 2 or about 10. The guess on p. 12 uses «رشته اجرا» before its definition.

**H1 (WISH)** No image of the final chain. The chapter opens with two pictures and ends with a table. Show 32 lines, middle line last, beside figure 48.1: the reader sees the shorter distance and the price in noise.
**H2 (WISH)** p. 35: «بیشترین سن میانگین» reads as a contradiction. «۲۸ درصد سن تصویر درست پیش از تصویر بعد (با زمان‌های میانگین)».
**H3 (WISH)** p. 11: after «پردازنده‌ای بی‌نهایت سریع بیش از ۱۹ میلی‌ثانیه دیگر کم نمی‌کند» tell me why six more lessons on computing follow: with fewer lines the computing part becomes the largest that can still be shortened, and without it the queue grows.
**H4 (WISH)** p. 17, figure 48.7: the lower curve lies on the axis. Write its value beside it.
**H5 (WISH)** p. 33: the self-test box is cut by the page break.

## The eight questions

1. **Opening.** I guessed that 128 lines × 4 ms = 512 ms is the large part, plus the wait for the next image. The numbers on p. 7 are enough for that. The exact reason, counting from the middle line, I could give on p. 9 before the sum. Good opening; it carries me to 48.11, with a long loss of tension from p. 13 to p. 26.
2. **Age with pencil.** Yes. 64 lines, linear: 31 × 4 + 2 = 126, + 0.5 + 16.7 + 256 = 399, as in table 48.7. Middle line first, 32 lines: 126 + 0.5 + 16.7 + 128 = 271 ms, about 13.6 mm without computing. Only the shift by the neighbouring lines I could not calculate.
3. **Only believed:** the cache reason (and it was wrong, W1), P = 25, groups of work items (p. 21), the circuit code. **Could explain to a friend:** prepare before, do each line on arrival, start-up cost shared by a batch, why a bigger number swallows a one.
4. **Slowest case.** Partly: the word «همیشه» makes it clear, the lesson itself is too thin (U7).
5. **Measured, calculated, simulated.** Mostly yes. Not at: 104 (U2), 0.18 (U5), 0.060 (U4). «سنجیده‌شده» for figure 48.7 needs «با اسکنر شبیه‌سازی‌شده»: the clock is real, the scanner is not. The explanation on p. 39 comes too late.
6. **Answer.** It followed: table 48.7 shows 207 > 200 even with zero computing, so the order of lines has to change. The price in noise, 2.7 times, is told on pp. 27 and 29, but never shown (H1).
7. **Stopping.** I would have stopped at p. 24 (circuit code), after slowing down on p. 21. I would miss 48.9 least, then 48.8; 48.12 is good but belongs to another question. Its main result fits in half a page.
8. **Order from memory.** Draw all the stages with their times; take the share of each and ask what zero would give; ask what really has to wait for the end; do the rest earlier or once; look at how data is read; only then more threads or a card; at last look at the largest time, not the mean. This order I will keep: the chapter teaches it.

## Lessons

| lesson | what I understood | new use? |
|---|---|---|
| 48.2 | age counts from the middle line and goes on until the next image | yes |
| 48.3 | the untouched part sets the limit | yes |
| 48.4 | bytes, not additions, can set the time | only repeat; reason wrong |
| 48.5 | compute each thing as early as its data exists | yes |
| 48.6 | images per second and age are two numbers; a slow program makes a queue | yes |
| 48.7 | short work on a card is mostly start-up and copying | yes |
| 48.8 | compare rounding with noise; overflow is another kind of error | yes |
| 48.9 | the chip's gain is a certain time, not speed | the count yes, the circuit no |
| 48.10 | even zero computing is not enough; middle line last | yes, except U3 |
| 48.11 | three changes, in order of effect | yes |
| 48.12 | a few reference times bring the fast transform back | repeat only |
| 48.13 | in a real device reconstruction was under 10 percent | yes |

Self-tests and exercises: my answers agreed with the printed ones. The four-row guess on p. 12 I missed (I said 6).

## Ten changes that help most

1. Correct the cache reason (W1). 2. Replace the small table (M1). 3. Show the final image (H1). 4. Compare circuit and card fairly (M2). 5. One name and one origin for each time of the same reconstruction (U1, U2).
6. An example for the slowest case (U7). 7. Move the circuit code to the companion or cut it to the few lines that are discussed (U8). 8. A bridge on p. 11 (H3). 9. Correct figure 48.11 (M3). 10. Condition beside the answer (M4).

## Not checked

Sources and citations; the companion programs; the times of the chapter on its own computer state (my test ran on this machine under unknown load); the cause of the power-of-two effect, which I give from memory; whether 0.18 is what I suppose.
