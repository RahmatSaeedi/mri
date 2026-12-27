# Chapter 40, student review

Read from the page images p08 to p40, in order. Page numbers below are the **printed** ones (image number minus 1).

**Counts:** WRONG 1, MISLEADING 5, UNCLEAR 8, WISH 4.

**Verdict:** a chapter to learn from, with one stretch of catalogue (p. 15 to 17). The opening question carries through to 40.10,
because 40.7 ends with a real contradiction («b» was checked, so «a» must be right, yet it is not).
The two weak points: the final summary tells the cause differently from the lesson, and the needs list of 40.2 is not fully tested at the end.

## Answers to the special questions

**1. The opening.** Before turning page 7 I guessed: the output has a series resistance, the console's input hardly loads it, the amplifier does, so half
the voltage is lost. That was a guess from general circuit knowledge; the opening does not give the input resistance. The first printed evidence is one row of
Table 40.2 (p. 10: 1 megohm). My guess was incomplete: I placed the doubling at the console's output. That it happens at the far end of the attenuator I learned only on p. 26.
A reader without the idea of output resistance cannot get it before p. 25, which is fair.

- Amplifier: excluded, by the generator swap. The generator «روی همان سطح» hides that its display assumes 50 ohm; p. 26 explains it.
- Coil: excluded, a dummy load is in its place, but the text does not say so.
- Software: not excluded, and rightly so: the wrong factor is stored there. The clue is present («ضریب خروجی را چنان تنظیم می‌کند»).

**2. Another load (calculated before the self-test).** Hadi's console after his adjustment has E = 115 mV: 100 ohm gives 77 mV, 25 ohm gives 38 mV. Set correctly for
50 ohm (E = 230 mV): 153 mV in 100 ohm, 1.33 times the requested value. The printed answer agrees. Equation 40.3 is enough to do this alone.

**3. The list of tests.** I could list all seven: short output-to-input (linearity, delay, phase); the same for a whole scan (slow drift); 50 ohm oscilloscope (absolute
level, clock, sign); known generator (receiver scale); 50 ohm noise; weak after strong; power-on, power-off and lost computer. I just read them, so this says little about a human's memory.
The least supported is the **known generator**: it has no lesson of its own (U1). Missing from the chapter's list, not only mine: gradient amplitude, offset and update time (M2).

**4. Catalogue places.** Table 40.3 and the Adelpha sentence (p. 15); Table 40.4 (p. 17), where the OCRA column is only «پیدا نشد»; the opening of 40.4 with two gradient boards (p. 12).
Not catalogue: «تاریخی که گمراه می‌کند» and «یک عدد را تا ته بخوانیم», which teach a way of reading.

**5. Table 40.4 for my own machine.** No. I tried 0.5 T (about 21 MHz) with four receive channels. Neither Table 40.2 nor 40.4 gives the highest frequency or the number of inputs, so
I could not exclude any console. The gain method (40.3, Example 40.1) does transfer to another machine.

**6. Lesson I would miss least.** 40.11, already marked supplementary. Among the main lessons, 40.5: its reading advice is worth keeping, its table is not needed for the answer.

## Findings

**W1 (WRONG)** p. 31, summary. Now: «خروجی به ورودی ۱ مگااهمی وصل بود و آنجا دو برابر ولتاژی را می‌ساخت که در ۵۰ اهم می‌سازد.»
Problem: p. 26 and derivation 1 say the opposite: the console's output saw about 50 ohm (51), and the open end was the attenuator's. A reader who learns the summary learns the wrong place.
Corrected: «ورودی ۱ مگااهمی به انتهای تضعیف‌کننده وصل بود. ولتاژ آنجا دو برابر مقداری شد که روی ۵۰ اهم می‌آمد، و عدد خوانده‌شده هم دو برابر شد.»

**M1 (MISLEADING)** p. 26, Figure 40.9, right half. It draws the console's output directly on 1 megohm and labels it «ورودی خودش». This is the picture a reader remembers, and it is not Hadi's circuit.
The caption only says that the attenuator was between them. Best repair: draw the attenuator's 50 ohm output end with 1 megohm. Smallest repair, caption:
«مدار راست حالت ساده بدون تضعیف‌کننده است. در آزمون هادی، تضعیف‌کننده میان این دو بود: منبع ۵۰ اهمی که به ۱ مگااهم وصل می‌شد، انتهای تضعیف‌کننده بود، نه خروجی کنسول.»

**M2 (MISLEADING)** p. 27 to 28. The seven tests are presented as the test of the needs list, but the gradient rows of Table 40.1 (14.1 A, 10 microseconds) have no test.
Lesson 40.4 calls maximum current and offset voltage decisive; neither returns. The frequency-shift row of Table 40.5 also has no fault in Figure 40.10. At least add to the paragraph on p. 28:
«این هفت آزمون، دامنه گرادیان، ولتاژ انحراف و فاصله ۱۰ میکروثانیه‌ای عددهای آن را نمی‌سنجند. برای آن‌ها هم باید خروجی گرادیان را روی مقاومت، با اسیلوسکوپ و مولتی‌متر سنجید.»

**M3 (MISLEADING)** p. 11 and 23. The receiver calculation uses dBm for a 14-bit board whose input is 1 megohm, and never says that this needs a 50 ohm terminator. It is the scene's own mistake.
My calculation: −1.4 dBm is 0.27 V in 50 ohm but 0.54 V on the open input, so the upper gain limit falls from 68 to about 62 dB. The gain of 60 dB still fits. The noise reading on p. 23 would also be 6 dB off.
Add after 40.10, where it does not spoil the answer: «همین قاعده برای گیرنده هم هست. عددهای dBm در بخش 40.3 برای ورودی ۵۰ اهمی‌اند. پس ورودی ۱ مگااهمی برد ۱۴ بیتی هنگام دریافت هم مقاومت پایانی ۵۰ اهمی می‌خواهد؛ بدون آن، ولتاژ دو برابر و بیشترین بهره ۶ دسی‌بل کمتر می‌شود.»

**M4 (MISLEADING)** p. 24 against p. 37. The text says the bench result for weak-after-strong must be near 160 microseconds, because the 287 also contains the coil's dead time.
The program accepts 160 + 127 = 287, which leaves no time for the coil. Choose one limit and print it; the caption of Figure 40.10 gives the level and noise limits but not this one.

**M5 (MISLEADING)** p. 28 to 29. Lesson 40.11 shows commands «0.46» and «2.128874» for the scene's pulse, but p. 15 said MaRCoS does not run on our 14-bit board. The change of board is only implied by «بیشینه ۰٫۲۵ ولت».
Add: «این برنامه روی برد ۱۶ بیتی اجرا می‌شود، نه روی برد ۱۴ بیتی هادی؛ پس عددها را برای بیشینه خروجی ۰٫۲۵ ولت نوشته‌ایم.»

**U1 (UNCLEAR)** p. 27. «مولد معلوم» is one of the seven tests, but no page says how to do it. In the opening the generator tested the amplifier, not the console's input. Add before Figure 40.10:
«در آزمون مولد معلوم، مولد سیگنال آزمایشگاهی را به ورودی کنسول، با مقاومت پایانی ۵۰ اهمی، وصل می‌کنیم. اگر مولد ۲۰− dBm بدهد، ورودی باید ۳۲ میلی‌ولت قله بخواند. این آزمون فقط گیرنده را می‌سنجد.»
(−20 dBm in 50 ohm is 31.6 mV peak.)

**U2 (UNCLEAR)** p. 11, **the first place where I could only believe.** «۹٫۷ دسی‌بل» has no reason, and −129.7 enters the equation without a name. I recovered 9.7 only by working back from a 5 percent loss. Corrected:
«کمترین بهره آن است که نوفه سیم‌پیچ را ۹٫۷ دسی‌بل بالاتر از نوفه مبدل ببرد؛ آنگاه فقط ۵ درصد نسبت سیگنال به نوفه از دست می‌رود. نوفه سیم‌پیچ پیش از بهره ۱۲۹٫۷− dBm است.»

**U3 (UNCLEAR)** p. 22. The scatter has a limit, the slope has none: «برای شیب، اختلاف فاز اول تا آخر اسکن را حساب کنید.» I did not know when to reject. The program and Exercise 40.4 use 0.1 rad. Corrected:
«برای شیب، اختلاف فاز اول تا آخر بلندترین اسکن را حساب کنید؛ این هم باید کمتر از ۰٫۱ رادیان باشد.»

**U4 (UNCLEAR)** p. 19 and 27. Table 40.5 has «چهار آزمون با یک کابل», one with ten amplitudes; p. 27 calls the short test «با دو پالس». Are there seven tests or ten? Corrected:
«آزمون کوتاه چهار سطر جدول 40.5 است و فاز را فقط میان چند پالس می‌سنجد؛ آزمون بلند همان کابل را به درازای اسکن به کار می‌برد.»

**U5 (UNCLEAR)** p. 17, Table 40.4. «حد 0.25 درصد» for timing: percent of what? «1.2 برابر نوفه گرمایی»: thermal noise of what? The row names also differ from Table 40.1, although the text says «فهرست نیاز را در برابر سه کنسول گذاشتیم».
Use the row names of Table 40.1 and write the whole of each percentage. The missing whole must come from the source; I did not open it.

**U6 (UNCLEAR)** p. 17. Which open console does Hadi run? By Table 40.3 it can only be OCRA on the 14-bit board, the column with no number at all. The chapter never says so, and never makes a choice.
Three exclusions are already proved: MaRCoS by the clock (p. 15), the 10 A stage for the tunnel axis (p. 14), the 16-bit board without an attenuator (p. 11). Collect them in one short paragraph after Table 40.4.

**U7 (UNCLEAR)** p. 19. «در ۰٫۵ ثانیه» appears without saying that this is the repetition time. Corrected: «زمان تکرار ما ۰٫۵ ثانیه است. در این زمان، این بسامد ۴۲۵۷٫۷۵ دور می‌زند.»

**U8 (UNCLEAR)** p. 25. «درون هر خروجی رادیویی معمولاً ۵۰ اهم …»: «هر» and «معمولاً» contradict each other. Corrected: «در بیشتر خروجی‌های رادیویی، ۵۰ اهم با منبع سری است.»

**H1 (WISH)** p. 17, Table 40.4. Add two rows, highest frequency and number of receive inputs, or say under the table that it cannot decide for another field or more channels. That sentence now comes only on p. 37.

**H2 (WISH)** p. 30, Example 40.2 repeats the wrap-around of Table 40.7, one page earlier, with the same numbers. There is nothing left to find. Use another fault, for example an amplitude that flattens near 0.8 (analogue saturation), and let the reader separate the two.

**H3 (WISH)** p. 12. The conclusion about three noise cases begins on p. 11 and ends after Figure 40.4: «پس ۵۰ دسی‌بل [figure] در هر سه حالت در گستره است.» Put the figure after the paragraph.

**H4 (WISH)** p. 19, Figure 40.6 is what a reader will copy at the bench, and it has no terminator. Caption, without giving the answer away: «سیم‌کشی آزمون هادی. در بخش 40.10 یک قطعه به آن افزوده می‌شود.»

## The story in six sentences

An open console passes every test in which it listens to itself, yet the amplifier gives half the voltage. We write what the machine needs and see that bits do not decide.
We learn that open source promises no testing, and that many published numbers were not measured on the console. One cable tests linearity, time and phase, but only the product of transmitter and receiver.
A long test finds a drift that two pulses hide, and silence and stopping need their own tests. The half voltage came from calibrating against an open input; seven tests, the absolute ones with an independent instrument, are needed.

Break: W1 contradicts p. 26 to 27 about where the voltage doubled.

## Lesson by lesson

| Lesson | Idea as I understood it | First stop | New ability? |
|---|---|---|---|
| 40.2 | Start from the wires, not the box | none | yes, a needs list |
| 40.3 | A board fits or does not fit a gain | −129.7 and 9.7 (U2) | yes, Example 40.1 done alone |
| 40.4 | Current and offset matter more than bits | source of 5 mV («شاید») | yes, phase error for other bits |
| 40.5 | A licence is no promise of quality | Table 40.3 | little: a reading habit |
| 40.6 | Ask who measured the number | Table 40.4 (U5) | yes, for reading a paper |
| 40.7 | The console is sender and judge | 0.5 s (U7) | yes |
| 40.8 | Test as long as the scan | limit of the slope (U3) | yes, the best guess of the chapter |
| 40.9 | Test silence, start and stop | 160 against 287 (M4) | yes |
| 40.10 | Voltage depends on the load | Figure 40.9 against its text (M1) | yes |
| 40.11 | Code shows what is not checked | which board (M5) | little |

## Guesses, self-tests and exercises

- p. 11 guess (16-bit board, same cable): I could say «clipping is likely» from the input limit in Table 40.2, but not decide it. The echo level appears only after the box. Put −61.4 dBm in the question.
- p. 21 guess: 1.8 degrees per pulse, not random, two slightly different frequencies, probably a rounded frequency word. Correct.
- Example 40.2: no real guess, because Table 40.7 had shown the answer.
- Self-tests: the answers agreed with mine except 40.2 no. 2, where I named only the stop row; the printed answer adds gain timing and update rate. 40.4 no. 3 can be read as 18 percent of 10 A or 22 percent of 8.2 A; the answer gives the whole, the question should too.
- Exercises 40.1 to 40.5: my numbers agree (73 and 37 mV; 42 dB; 0.105 rad; 0.21 and 0.04 rad; 3.3 dB and 83 percent). For 40.6 I found the contradiction. For 40.7 I chose the same necessary tests.

## Figures, density, stopping

- Figures come close to their words. The best are 40.7 and 40.10. Figure 40.9 is the one to repair.
- Numbers hide the idea on p. 11: about 25 numbers on one page before the picture that explains them. Show Figure 40.4 first.
- Too thin: the known-generator test (U1) and the choice of a console (U6). Too dense: p. 11 and Table 40.4.
- I would have stopped on p. 15 to 17: two tables of names, dates and «پیدا نشد», far from Hadi's problem. The last paragraph of p. 17 brings the story back; its first sentence would serve better at the start of 40.6.

## The ten changes that help most

1. Correct the cause in the summary (W1).
2. Redraw Figure 40.9 or correct its caption (M1).
3. Say which needs the seven tests do not cover (M2).
4. Explain the known-generator test (U1).
5. Apply the 50 ohm rule to the receiver as well (M3).
6. Give 9.7 dB its reason and −129.7 dBm its name (U2).
7. Put Hadi's exclusions together after Table 40.4 (U6).
8. Give the slope a limit, and one limit for weak-after-strong (U3, M4).
9. Say that 40.11 is for the 16-bit board (M5).
10. Replace the fault in Example 40.2 (H2).

## Not checked

- No source, repository, plan, other review or chapter file was opened. Dates, licences and product data are taken as printed.
- Cross-references print as `?@sec-…`, so I took values from other chapters (−61.4, −129.7, 287, 0.71) as given.
- The companion program was read on the page, not run.
- I am an AI reader: my early guess at the opening and my recall of the tests do not show what a school leaver would manage.
