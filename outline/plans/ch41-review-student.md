# Chapter 41, student review

**Counts:** WRONG 0, MISLEADING 4, UNCLEAR 8, WISH 5.

Page numbers are image numbers (`p-pNN`); the printed page is one less. I read each page once and wrote my guesses first, with
one slip: p33 opened before p31 and p32, because the images were being renewed. My prediction for lesson 41.10 was
already written. The file sizes before and after the new render are the same. After reading I opened only
`companion/ch41/states.py` and `expected/` (for M2, M3 and U2). My check program is `_render/review-ch41-student/chk.py`.

## The five special questions

**1. When did I know why the image is dark?**
- p08, my guess: "a 90-degree number was reused that does not belong here, from the first object or from the stopped run".
  Clues: stop and restart, «پاسخ هر پالس را کمی دیرتر برمی‌گرداند», equal background noise, correct after reopening.
- p11: the version "number of the first object" fell. 12,360 instead of 13,874 is 80 degrees, almost no loss. p25 says this well.
- p14: the box with 3784 instead of 13,874 gave the direct cause away (24.5 degrees). p16 and p17 say it openly. This is
  eleven pages before the lesson that asks where the number comes from (end of p25). It did not spoil the reading, because "where from?" stayed open.
- p25, my written prediction: a late answer of the stopped series falls into the **new** series and makes a false peak.
  Half right: the late answer is the cause, but the rule «فهرست خالی است، پس سری تمام شد» does the damage. I learned that
  only on p31 (rule) and p32 (table to fill in). The real surprise survives to its own lesson.
- Excluding everything else from the scene alone: receiver gain yes (noise equal); object and file yes (the repeat is correct);
  first object's number yes, after p11. **Slow computer no**: the needed fact, that an empty buffer gives a message, comes on p20.
  **Wrong frequency no**: never discussed for this image (U1).

**2. State machine and late answer, pages closed.** Yes. I drew six states with all arrows of the figure, plus the
interlock and "series bad" to fault. Order for the fault: pulse sent, stop, answer of that pulse, start. With stop after
the answer nothing happens. The table to fill in on p32 does this work; it is the best page of the chapter.
What I could not answer: what happens if the object changes **during** calibration (M2).

**3. Response time with other numbers.** Yes. Own case (3 every 12, 6 every 25, 20 every 80): 20, 32, 41, 44, 44; the second
job 6, 9, 9. A small program agrees. «گام شما» of example 41.3: 20, 26, 36, 42, 49, 52, 55, so it misses 50; same as the printed answer.
That a processor at exactly 100 percent misses the deadline was new and good. Only the first line on p19 made me stop (U4).

**4. Program lines I could not read with the explanation given.**
- p10 `- 1e-9` in `ramp_time`: not explained.
- p31 `return ..., (state, event) in NEXT`: why two results? The text never says the second means "known pair".
- p33 `self.height(obj, n)`: I expected the answer to **bring** the signal; here the program computes it. `self.run_numbers`,
  `key=lambda p: p[1]` and the final `[0]` are also unexplained.
- p44 last line of `top`: the formula of the parabola appears from nowhere.
- p45 `for _, c, every in jobs[:i]`: readable only because I knew the equation.
The table `NEXT`, `two_pulses` and `height(area, flat, ramp)` were easy.

**5. Which lesson would I miss least?** For the opening question, 41.6 (breathing): it removes no candidate. It is still
useful alone, and the sum of delays is a tool I can use. If something must be shortened, take «ضربان قلب» (p22) and the 3 tesla bank (p13).
The supplementary lesson is really dispensable: nothing after it needs it except half a sentence in example 41.3. I would keep it; it is short and clear.

## Story in six sentences

The same file gives a good image in the morning and a dark one in the afternoon, without an error. The file is only one of
three inputs of the table, so the pulse number can be wrong while the file is right. Limits and reading the table back do not see a
number that is too small. A late computer gives a message or ghosts, not even darkness. The 90-degree number 6000 explains the
darkness, and the morning's number does not. The answer of the third pulse came after the stop, the program took the emptied list for a finished series, and names for states, run numbers and
complete series repair it. No contradiction in this line; the question carried me to 41.11, with a dip in 41.6.

## Lessons

| Lesson | Idea as I understood it | Opening question answered? | First stop | Something new I can do |
|---|---|---|---|---|
| 41.2 | table = file + machine + object | yes | p10 `1e-9` | round a ramp and correct the height |
| 41.3 | limits ask "too much?", not "right?" | yes | p13, table 41.2 | worst case after rotation |
| 41.4 | a shared wrong input hides from two programs | yes | p16, 6000 and 22,000 | design a test with a deliberate fault |
| 41.5 | worst response counts, not speed | yes | p18, the guess | response time of any set of jobs |
| 41.6 | error = speed x all delays | yes | p21, speed formula | delay budget |
| 41.7 | fit all points, peak must be inside | yes | none | two-pulse estimate |
| 41.8 | order of settings; results expire | yes | p27, «۲٫۴ برابر» | list what to repeat |
| 41.9 | one named state, every cell decided | yes | p31, the two results of `step` | write a state table |
| 41.10 | the order of events makes the fault | yes | p33, the code | find a bad order |
| 41.11 | everything together | yes | none | explain why no check spoke |
| 41.12 | a lock ties the urgent job to the unimportant one | yes | none | draw the time line |

First place where I could only believe: p13, the voltages 2414, 2205, 1711. I can check the energy (20 kW x 0.3 s = 6 kJ), not the volts.
Figures before their words: fig. 41.4 stands above its paragraph, but its caption carries it. Numbers hide the idea only in table 41.2.
Where I would have stopped reading: p13 (3 tesla bank in a chapter about a 50 mT machine) and p22 (four topics on one page).
Too dense: p22, p33. Too thin: the link between the two pulse numbers (U3).

## Findings

**M1 (MISLEADING)** p33, program `answer`. Now: `best = max(self.points, key=lambda p: p[1])[0]`. Problem: this is the repaired
program, and it takes the number of the largest signal. Lesson 41.7 has just shown that this is the worst of three methods (1600 against 180), and its main idea says all points must be used. How I know: table 41.9. Add after
the program: «این مدل برای آزمودن ترتیب‌ها ساخته شده است و فقط عدد بزرگ‌ترین سیگنال را برمی‌دارد. در برنامه‌ای که واقعاً کالیبره می‌کند، در همین سطر باید سینوس از میان همه نقطه‌ها گذرانده شود (بخش ۴۱٫۷).»
(`Control` in `states.py` also uses only the maximum.)

**M2 (MISLEADING)** p31. Now: «پس حالت «آماده» معنایی دقیق دارد: سری کامل برای همین جسم تمام شده و از آن پس جسم عوض نشده است.» Problem: the table has an
arrow for «جسم تازه» only from «آماده». If the object is changed or moved during calibration, the state stays and the series ends as good, with points from two objects. How I know: `NEXT` has no pair
(CALIB, "new object"), and `new_object` in `states.py` does nothing in that state, so the test of all orders never tries it. The zero in table 41.15 does not cover it. Add on p31:
«این معنا یک شرط دارد: برنامه هنگام کالیبراسیون و اسکن دکمه «جسم تازه» را نمی‌پذیرد. اگر کسی جسم را بدون خبر دادن به برنامه جابه‌جا کند، هیچ حالتی آن را نشان نمی‌دهد.»
And on p34, after «آزموده نشده است»: «جابه‌جا شدن جسم در میانه کالیبراسیون هم در این مدل نیست.»

**M3 (MISLEADING)** p34, table 41.15. Now: «ترتیب‌های آزموده (میلیون)» beside «ترتیب‌هایی که قاعده را می‌شکنند». Problem: I read the second as a part of the first, so 383,688 of 26 million orders of 14 events. How I know:
`all_orders` stops an order at its first broken rule, whatever its length, and does not include it in the first column (its own output says "orders kept"). Header: «ترتیب‌های ۱۴ رویدادی بدون خطا (میلیون)».
Add to the caption: «هر ترتیب در اولین شکستن قاعده کنار گذاشته و یک بار شمرده شده است، حتی اگر هنوز به ۱۴ رویداد نرسیده باشد.»

**M4 (MISLEADING)** p27. Now: «اکوی ۹۰ درجه ۲٫۴ برابر بزرگ‌تر است و گیرنده را پر می‌کند». Problem: table 41.10, two pages earlier, gives 0.47 for the same two angles, so 2.1 times. 2.4 is 1/sin 24.5, true only after full recovery. How I know:
1/0.47 = 2.13; 1/0.415 = 2.41. Corrected: «اکوی ۹۰ درجه در همین توالی حدود ۲٫۱ برابر بزرگ‌تر است (جدول ۴۱٫۱۰) و می‌تواند گیرنده را پر کند».

**U1 (UNCLEAR)** p27 or p35. A wrong frequency also weakens the signal (last row of table 41.11: 0.39), and the reader has just learned this. Nobody says why it is not the cause in the scene. Add at the end of «اول بسامد»:
«آیا بسامد نادرست تصویر نیلوفر را تیره کرد؟ نه. در کنسول شبیه‌سازی‌شده هادی، بسامد جابه‌جا نمی‌شود.» A text search of `images.py` finds no frequency error, but I did not read that program in full.

**U2 (UNCLEAR)** p36, repair 2. Now: «هر پاسخ شماره اجرا و شماره جسم دارد.» Problem: the program on p33 compares only the run number; `obj` is used only to compute the simulated signal. Corrected: «هر پاسخ شماره اجرا دارد و هر اجرا فقط به یک جسم تعلق دارد.»

**U3 (UNCLEAR)** p11, p14, p16. The correct number for the second object is 13,874 on p11 and p14 and 22,000 on p16. I thought one was a mistake. The connection appears only in exercise 41.2. Add on p16 after «۹۰ درجه می‌سازد»:
«عدد درست این پالس کوتاه ۲۲,۰۰۰ است. قله پالس برش عدد دیگری دارد، ۱۳,۸۷۴، چون آن پالس بلندتر است و میدان کمتری می‌خواهد. نسبت خطا در هر دو یکی است.»

**U4 (UNCLEAR)** p19. The numbers 3 and 2 in the first line are not derived. Add before the lines: «در سطر اول R را ۳۰ می‌گیریم: 30/10 برابر ۳ است و 30/20 رو به بالا ۲ می‌شود. در سطر دوم همین کار را با ۴۶ می‌کنیم.»

**U5 (UNCLEAR)** p18, the guess. Now: «پر کردن بافر حداکثر چقدر منتظر می‌ماند؟» I answered 35 (waiting); the text gives 37 (waiting plus its own 2). Corrected: «پر کردن بافر حداکثر چند میلی‌ثانیه پس از درخواست تمام می‌شود؟»

**U6 (UNCLEAR)** p20 to p21. The text says 27, the formula 27.3, and the formula itself is not derived. Corrected: «محل برابر است با نصف جابه‌جایی ضرب در سینوس. بیشترین شیب سینوسی با دوره T برابر 2π/T است، پس بیشترین سرعت برابر π ضرب در کل جابه‌جایی تقسیم بر T است:» and 27.3 in the sentence above it.

**U7 (UNCLEAR)** p23, self-test 1. Now: «در ستون راست جدول ۴۱٫۷». The rightmost column holds the names of the stages. Corrected: «در ستون «رایانه معمولی» جدول ۴۱٫۷».

**U8 (UNCLEAR)** p31. The second result of `step` is unexplained. Add: «تابع دو چیز برمی‌گرداند: حالت بعدی، و اینکه آیا این جفت در جدول بود. اگر نبود، برنامه رویداد را فقط ثبت می‌کند.»

**S1 (WISH)** p08. Give the reader one fair clue. A full series takes 16 x 1.5 = 24 s, but in the afternoon the scan followed the second start at once. Add: «این بار اسکن بلافاصله پس از شروع آغاز می‌شود.»

**S2 (WISH)** p14. The number 3784 gives the direct cause away early. If the coordinator wants the suspense, use half: «عدد ۶۹۳۷ باشد» and in the answer «۶۹۳۷ از همه حدها کمتر است».

**S3 (WISH)** p10. Explain `1e-9`: «عدد 1e-9 جلوی خطای گرد کردن رایانه را می‌گیرد: بدون آن، 34.0000000001 به ۳۵ گرد می‌شود.»

**S4 (WISH)** p42, answer to exercise 41.3. 2280 V cannot be found from the chapter's lessons; the 12 mF stands only in table 41.18. Add the capacity to the exercise, or leave the volts out of the answer.

**S5 (WISH)** p15 and p17. «ماشین حالت» (fig. 41.5) and «عدد ۹۰ درجه» (self-test 3) come before their definitions on p29 and p23. In the figure: «کامپایلر، کالیبراسیون، وضع برنامه».

## The ten changes that help most, in order

M2, M1, M4, U3, M3, U1, U4, U8, U5, S1.

## Self-tests and exercises

My answers to the self-tests and all three «گام شما» agree with the printed ones, except the guess on p18 (U5) and half of my prediction for 41.10.
Exercises 1 to 6 agree; for 7 I had no "check the frequency again before continuing"; 8 I did not run.

## Not checked

The sources and what they say; the numbers of earlier chapters (0.71, 2390 V, 44 ms, 2.6 kHz per degree); tables 41.8 and 41.9 (simulation); the
images of the scene; the companion programs were not run. References to other chapters print as `?@sec-…`, so I could not follow them.
