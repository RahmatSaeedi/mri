# Chapter 39, student review

Printed page = image number minus 1. All 35 chapter pages (7 to 41) read in order, once. Guesses and self-tests were answered before
the page with the answer was opened. **Counts: WRONG 2, MISLEADING 3, UNCLEAR 9, WISH 4.**

Two departures from a pure student reading: (a) I had opened `outline/readability-standard.md` before noticing that the student should not read it;
(b) after the reading I opened `companion/ch39/` (`sequencer.v`, `player.v`, `firmware.py`) to settle W1, W2, M1, M2 and U3, and ran a small
script, `_render/review-ch39-student/end_addr.py`. No plan, source or other review was read.

## The five special questions

1. **Everything at once on each tick: after p. 10**, thanks to the swap (p. 9) and "two halves of a tick" (p. 10). I could predict a table myself
   on **p. 11**: my filled table (6: 0, no, on; 7: 1, no, off; 8: 2, no, off) was right. A table with a memory in it I could
   predict only after table 39.2, p. 14.
2. **Verilog: about two thirds.** `swap` and `counter3` read completely except the `[3:0]` notation. The four wires on p. 16 read well because each is
   put into Persian below. From p. 17 on there is no such reading. List of lines below.
3. **Hesitation: after p. 28**, first two subsections (hill, then "later than due"). **Mixing of old and new bits: also p. 28**, with 1886 → 768, and firmly with
   the figure on p. 29. The missing link is why the limit is just 0.1 ns; that is said only on p. 29 (U5).
4. **Two registers: a reason.** Formula, then the graph, then "do nothing after the first register except pass it on". The guess on p. 30 works. One thing stays
   recipe: why the second register may not hesitate too, and why 6.9 ns (U6).
5. **Simulated / modelled / never run: clear on p. 18 and pp. 39 to 41, not clear in between.** Up to p. 39 I believed the 9 hours was an observation and
   that the wrong pulse came out of a simulation of the hesitation. See M2.

### Verilog I could not read from the text

| Page | Line or sign | What is missing |
|---|---|---|
| 9, 12 | `[3:0]`, `[2:0]` | never said: four bits, numbered 3 to 0 |
| 9 | `module`, `input`, `output` | guessable; one half-sentence would do |
| 14 | `start ? 3'd0 : due ? … : …` | a choice inside a choice; only the simple form is explained (p. 12) |
| 14 | `mem[next]` | `mem` is not declared in the printed part; `start` is not introduced |
| 15 | `age <= start ? 4'd0 : due ? 4'd1 : …` | why 0 at the start but 1 at an event; the reason comes on p. 23 |
| 15 | `due && !start` | `&&` and `!` never explained; `\|\|` on p. 17 neither |
| 16 | `q[127:96]` | cutting out bits; I guessed it from table 39.3 |
| 16 | `ready` | rows written, one tick late: explained only on p. 19, which sends me back to 39.5, where nothing is said |
| 17 | `1'b0`, `1'b1` | b instead of d |
| 17 | `if … begin … end else begin` | that a register not named in the chosen branch keeps its value |
| 17 | `out <= SAFE` | SAFE is described, not shown as a constant |
| 20 | `localparam signed [32:0] STEP = 33'sd51538` | all of it; 51538 is not connected with 0.79 (U4) |
| 20 | `{target, 16'd0}` | joining bits |
| 20 | `assign value = pos[31:16]` | `assign`; that this drops the fraction |
| 26 | `32'hFFFFFFFF` | hexadecimal, "largest number" |
| 26 | `arm`, `edge_seen` | `edge_seen` appears on p. 30, `arm` never |
| 26 | `open <= …`, `start <= open && arm && !start && !accept && …` | only the counter `since` is explained |
| 30 | `(* ASYNC_REG = "TRUE" *)` | explained on p. 31: fine |
| 33 | `reg [7:0] table_cos [0:15]`, `table_cos[angle[31:28]]` | two brackets; the first four bits choose the cell |

## Findings

**W1 (WRONG)** p. 28, `_39-i-answer.qmd` lines 24 to 30. Now: «اجرای پیش در ردیف پایان ایستاده است، نشانی ۱۸۸۶ … این نشانی هشت بیت یک دارد، پس ۲۵۵ ترکیب نادرست ممکن است؛ ۲۵۲ تای آن‌ها …».
Problem: by the line printed on p. 16, `next = go ? 0 : fire ? addr + 1 : addr`, the end row also raises the address when it fires. The address then
stands at **1887**, not 1886. How I know: I followed the printed line by hand, then played `sequencer.v` with `minisim.py`: a table whose end row is at address 4 stops with
`addr = 5`. 1887 has nine ones, so 2⁹−1 = 511 wrong combinations, of which 503 lie in rows 2 to 1880 (same limits as `firmware.py`). 768 is still possible, so the story holds.
`firmware.py` takes `len(rows) - 1` as the stop address and must change too; also `expected/i_hesitate.txt`. Corrected:
«در اجرای پیش، ردیف پایان در نشانی ۱۸۸۶ بود و با اجرای آن، نشانی یکی زیاد شد و روی ۱۸۸۷ ایستاد. در شروع، همه بیت‌ها باید صفر شوند. اگر دو بیت خبر را نبینند، از این نشانی این می‌ماند:»
`11101011111_2=1887\quad\longrightarrow\quad 01100000000_2=768`
«… این نشانی نُه بیت یک دارد، پس ۵۱۱ ترکیب نادرست ممکن است؛ ۵۰۳ تای آن‌ها ردیفی در میانه شکل پالس‌اند.»

**W2 (WRONG)** p. 18, `_39-d-sequencer.qmd` line 55. Now: «هر تغییر خروجی درست در گامی رخ داد که معادله ۳۹٫۱ می‌گوید، از وصل بهره در ۴۰۷۸۸ تا پایان در ۱٬۱۳۲٬۴۷۶.» Problem: equation 39.1 with waits 0 and 40788 gives
2 + 40788 = **40790**. The page before does add the 2 for the pulse (43290). How I know: by hand; `expected/d_row.txt` says "wanted tick + 2". Corrected:
«هر تغییر خروجی درست در گامی رخ داد که @eq-ch39-instant می‌گوید، از وصل بهره در گام ۴۰٬۷۹۰ تا پایان در گام ۱٬۱۳۲٬۴۷۸.»

**M1 (MISLEADING)** p. 14 and p. 18 against table 39.4, p. 19. Now, p. 14: «عیبی که فقط با انتظار یک‌گامی دیده می‌شود، در آزمون با جدولی معمولی پنهان می‌ماند»; p. 19: the stale address is seen by «همه، جز جدول خالی», and it is the *one* fault that
the ordinary table finds. The two lessons say the opposite. How I know: played with the stale memory, waits 2, 3, 4, 2 give the right result, and waits 0, 5, 4, 6 go wrong at once. The reason is the first wait of
0: the old row, with wait 0, is still in hand and fires again. Add below table 39.4: «این همان عیب @sec-ch39-c-memory است که آنجا در جدول معمولی پنهان ماند. اینجا دیده شد، چون انتظار ردیف اول صفر است: ردیف کهنه یک گام دیگر در دست می‌ماند و با انتظار صفر فوراً دوباره اجرا می‌شود.»

**M2 (MISLEADING)** p. 28 last lines against p. 30, and caption 39.1. P. 28: «همین را با مدار بازی کردیم»; p. 30: the simulation knows no hesitation and gave a healthy start for every edge. How, then, was the wrong pulse
played? In `firmware.py` the address 768 is put in by hand. P. 7 also gives the 9 hours as something seen; p. 29 calls it the highest rate of a model; only p. 39 says that the story is invented. Corrected, p. 28:
«شبیه‌سازی خودِ تردید را نمی‌سازد. پس نشانی ۷۶۸ را با دست در مدار گذاشتیم و ادامه را بازی کردیم: بهره پس از ۱ میکروثانیه وصل شد …». And one sentence on p. 8, before the map: «ماجرای هادی ساختگی است: مدار این فصل را فقط در رایانه بازی کرده‌ایم و عدد «هر ۹ ساعت» از یک مدل می‌آید، نه از اندازه‌گیری.»

**M3 (MISLEADING)** pp. 23 to 25. P. 23 calls memory → comparison → address «سنگین‌ترین مسیر» with margin 0.69 ns, and p. 24 defines the critical path as the one with the least margin. P. 25 then reports 0.1 ns on another path, from the start
pulse to the memory address. So the first is not the critical path of Hadi's circuit, and I went back to look for my mistake. Corrected, p. 25: «حساب بالا برآورد مسیر درون توالی‌ساز بود. در مدار ساخته‌شده هادی، مسیر دیگری کمترین حاشیه را داشت: از ثبّات شروع تا نشانی حافظه، فقط ۰٫۱ نانوثانیه (فرض این داستان).»

**U1 (UNCLEAR)** p. 14, "age starts at 1". The first place where I could only believe. The reason stands nine pages later (p. 23). Move here: «سن از ۱ آغاز می‌کند، نه از صفر، چون خود گام رویداد هم یک گام از انتظار بعدی است.»

**U2 (UNCLEAR)** p. 17, the code block of 20 lines with one paragraph after it. This is the densest place and where I would have stopped. Read it in Persian like the four wires on p. 16. Ready to paste:
«نشانه‌های `&&`، `||` و `!` یعنی «و»، «یا» و «نه». `1'b1` یعنی عدد ۱ در یک بیت. ثبّاتی که در شاخه اجراشده نامی از آن نیست، مقدار خود را نگه می‌دارد.» Then:
«سطر `age`: تا مدار اجرا نمی‌شود صفر، در رویداد ۱، وگرنه یکی بیشتر. شرط اول: توقف، ردیف نرسیده یا ردیف پایان، مدار را به حالت امن می‌برد. وگرنه شروع، `run` را روشن می‌کند و رویداد، ردیف آماده را به خروجی می‌برد. دو نشانه `empty` و `late` تا شروع بعدی می‌مانند.»

**U3 (UNCLEAR)** three ways to count the start. Equation 39.1: start in interval 0, age 0 in interval 1. Table 39.2: age 2 in interval 2, so age 0 in interval 0. Exercise 39.9: by the equation I predicted 5, 6, 10, 12; the answer is 4, 5, 9, 11 (the program does print these).
Add to the caption of table 39.2: «فاصله صفر، فاصله پس از گام شروع است.» and to exercise 39.9: «برنامه فاصله‌ها را مانند جدول ۳۹٫۲ می‌شمارد: سن در فاصله صفر برابر صفر است.»

**U4 (UNCLEAR)** p. 20, `ramp`. 0.79 units per tick and 51538 stand side by side without a link. Add:
`\frac{30\times8\times10^{-9}}{0.010}\times32767=0.786,\qquad 0.786\times2^{16}\approx51538` and «عبارت `{target, 16'd0}` شانزده صفر به سمت راست هدف می‌چسباند، و `pos[31:16]` همان شانزده بیت کسری را دور می‌اندازد.»

**U5 (UNCLEAR)** p. 28: why some destinations see the news and others do not. Add after «هنوز صفر را می‌بینند»: «بلندترین مسیر فقط ۰٫۱ نانوثانیه حاشیه دارد؛ اگر `s1` بیش از این دیر کند، آن مقصد خبر را در این گام نمی‌بیند.»

**U6 (UNCLEAR)** p. 31: «از ۸ نانوثانیه حدود ۶٫۹ می‌ماند» cannot be reached from the lesson; 0.53 and 0.11 are first met in exercise 39.4. Nor is it said that the second register can hesitate too. Add:
`8-0.53-0.5-0.11=6.86\ \mathrm{ns}` (بیرون آمدن از ثبّات، سیم، آماده‌سازی) and «ثبّات دوم فقط وقتی مردد می‌شود که اولی پس از این همه وقت هنوز مردد باشد.»

**U7 (UNCLEAR)** p. 25: 5.59 and 2.86 ns are given without the sum, and together they make 8.45, not 7.31. I found the parts only by working back from example 39.2. Show:
`2.46+4\times0.13+5\times0.5+0.11=5.59,\qquad 0.53+2\times0.13+3\times0.5+0.57=2.86` with «ثبّات میانی خودش زمان می‌برد و یک سیم را دو تکه می‌کند؛ پس جمع دو نیمه از مسیر کامل بیشتر است.»

**U8 (UNCLEAR)** p. 7: «۳۴۵ میکروثانیه زودتر از موعد», but in figure 39.1 the peak has moved by about 1100 µs. Corrected: «پالس ۳۴۵ میکروثانیه زودتر از موعد آغاز می‌شود، و چون نیمه اول شکل را ندارد، قله آن حدود ۱۱۰۰ میکروثانیه زودتر می‌رسد.»

**U9 (UNCLEAR)** self-test 39.4 no. 3, p. 15: «اگر چیزی را عوض نکنیم» does not say which design. I answered 3 ticks (first design); the answer 2 is for the second. Corrected: «در طرح دوم، حافظه را با حافظه‌ای عوض می‌کنیم که پاسخ را دو گام بعد می‌دهد …».

**H1 (WISH)** p. 12, figure 39.4: the top row is labelled «شماره گام»; table 39.1 calls the same numbers «فاصله شماره». Use «فاصله» in both; the lesson lives on this difference.
**H2 (WISH)** p. 11 and p. 14: the answer stands directly under the guess. Put figure or table and answer after a page break or after one more sentence.
**H3 (WISH)** p. 30: the guess is never closed with its number. Add: «از ۰٫۱ تا ۱ نانوثانیه، خطا حدود ۲۰۰ میلیون بار کمتر می‌شود.» (e^(900/47) = 2.1×10⁸.)
**H4 (WISH)** p. 26: figure 39.8 comes after the code and its numbers. Show the figure first; then the code has a picture to be read against.

## The story in six sentences

A circuit plays the table of events without fault for a day, but with an outside start one pulse in many hours begins in the middle. In a circuit all registers change together, and a
result is seen one tick later. A sequencer is a memory, a counter and a comparison, and it is trusted only if its tests catch circuits broken on purpose. One tick of error matters only if the wave itself is counted from it.
The timing report and the simulation both assume that inputs change with the clock. The outside edge does not, so a register hesitates, some address bits miss the start, and a second register gives it time to settle.

No break in the story; the disagreements are W1, M1, M2, M3. The opening question carries me to 39.10, and each lesson removes a suspect. It is weakest in 39.7, where the rare pulse is absent until the last paragraph.

## Lessons

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 39.2 | the text describes wires; all registers change together | `[3:0]` | yes |
| 39.3 | wire now, register one tick later; "reached or passed" | none | yes, own table right |
| 39.4 | give the memory the next address | age starts at 1 | yes, except question 3 |
| 39.5 | one row writes all outputs; three ways to one safe state | code p. 17 | times yes; changing the code no |
| 39.6 | test the test with broken circuits | row 2 of table 39.4 | yes |
| 39.7 | constant error harmless, changing error not | none | yes |
| 39.8 | slowest path sets the tick | 5.59 and 2.86 | yes |
| 39.9 | edge, delay, ignore time, limit | `open`, `start` lines | rules yes, code no |
| 39.10 | give the register time before anybody looks | 6.9 ns | yes, exercise 39.8 right |
| 39.11 | simple circuit, complicated software | the cosine table line | partly |

**Self-tests and exercises:** all answered before looking. Different from the printed answer: 39.4 no. 3 (U9) and exercise 39.9 (U3). "Your step" 39.1 to 39.3 all right.
**Figures before words:** yes, except 39.8 (H4) and table 39.4, whose faults are named only inside the table. **Numbers hide the idea:** p. 25 (halves) and p. 20 (ramp). **Too dense:** p. 17, p. 26.
**Too short:** `ready` on p. 19, Gray code on p. 31 (no example of the code; 0100 → 1100 for 7 → 8 would do). **Repetition:** none that disturbs.
**Where I would have stopped:** p. 17, at the long code block.

## Ten changes that help most

1. Stop address 1887 and its counts (W1). 2. Read the code of p. 17 in Persian (U2). 3. A small table of signs on p. 12 or 16: `[3:0]`, `&&`, `||`, `!`, `1'b0`, `q[127:96]`, `{ , }`, choice inside a choice.
4. Say how the wrong pulse was played, and say early that the story is invented (M2). 5. Settle the stale address: hidden or found (M1). 6. 40790 (W2). 7. Why age starts at 1, on p. 14 (U1).
8. One counting of the start (U3). 9. Which path has the least margin (M3). 10. Where 6.9 ns comes from, and the 0.1 ns link (U5, U6).

## Not checked

Citations and data-sheet numbers; the constants 2 ps and 47 ps; whether a standard Verilog simulator accepts the files; the sections of chapters 36 and 38 other than their closing files; the other tables of the test set; whether real
high-school readers stop at the same places.
