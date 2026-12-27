# Chapter 52: review by the student

Read once, in order, `_render/accept-ch52/p-p08` to `p-p42` (render of 24 Dec, 12:54). Page numbers below are the PRINTED ones (image number minus 1).
Read before: only the task, the review brief and the reader line of `decisions.md`.

**Counts:** WRONG 2, MISLEADING 5, UNCLEAR 9, WISH 4.

## The six special questions

**1. Opening.** Guess on p. 7: the control track cut the copper on the back, the return of the 12 V current must go round it and gets into the input; the
line is the 5th harmonic of a converter at about 425.3 kHz (500 Hz per 100 Hz). Right. The harmonic had a reason at once; the detour was
only a guess until p. 13-14 (table 52.4); "eight times" could be calculated only on p. 29.
The clues exclude: converter alone, cable, transistor, bad soldering, gain, current in the control wire. **One rival stays:** the control strip itself. With both ends disconnected the copper is still
there and could carry the disturbance from one track to the other. Page 13 says the strip "is not calculated". Only the bridge test (p. 30) separates the two, and nobody says so (M1).

**2. Return current.** My drawing for the inverted U: at 50 Hz a wide, pale band, mostly straight between the two ends, because resistance decides and wide and short has the least. At 2 MHz a narrow
strip under the three sides, about ±3.5 mm for three quarters, because the reactance (630 against 930 mΩ) decides. I could do this from table 52.2.
I was stopped at three places: (a) *why* the current takes the lowest inductance: the text says that the way "wins", not what pushes the current there (U1); (b) "a current that satisfies all closed
loops" (p. 11, U2); (c) the left panel of fig. 52.3 shows almost nothing between the ends, so I had to believe the caption (U3).

**3. Dense lessons.** 52.11 (the line): yes, easily. Four multiplications in a table; the best page of the chapter. 52.5 (capacitors): with a second reading. The chain 1.16 mA → 36 µV → 3.8 µA is
clear, but about 30 numbers stand before and around it.
Would not miss: 4.7 µF / 1.53 / 3.4 / 0805 / 1206 (keep "a ceramic capacitor can lose more than half"); 1.1 to 2.5 nH; 32.5 mΩ; 120 → 590 mΩ (the figure shows it).
Must stay: 9.4, 40.1, 31 mΩ, 1 MHz, 36 µV, 9.4 Ω, 3.8 µA.
In 52.6 and 52.7 the ratios "ten times" and "75 times" cannot be reproduced where they stand (M3).

**4. A layout I have never seen.** My list from memory:
1. Show the ground layer alone. Any slit? Which tracks cross it?
2. Follow the return of every track with a finger, at low and at high frequency.
3. Which circuit carries much current, which is sensitive? How far apart, compared with h?
4. Capacitor loops: short, via beside the pad.
5. Track before matching: short and wide. Current tracks: wide enough for the heat.
6. Loops between cables; the capacitor at the wall of the box.
7. Nickel, ferrite, steel: how far from the object?
8. Where is mains voltage? (Not on this board.)
9. Fast edges: length against v·t_r/2.
10. The expected number before each test.

So yes, I could judge a simple board. Missing: this list is nowhere in the chapter; its parts are in six lessons, and only exercise 8 asks for a layout. I never had to find a fault in a drawing
that was not board A or B (W-1).

**5. Teaches or only gives rules.** Teaches: 52.2, 52.3, 52.4, 52.6, 52.11, the first half of 52.5, the magnetic part and the wire through the wall in 52.7, table 52.7, 52.12.
Rules: soldering and inspection (p. 28), ENIG (p. 23), table 52.10 and the list for the human body (p. 25-26), the KiCad commands (p. 27). Table 52.11 (what each check does not see) is the exception in 52.10: it teaches.

**6. Missed least.** 52.10 from «پرونده‌های ساخت» to the oven table. As a whole lesson: 52.12, which is marked as supplementary. I would not drop 52.9.

## The story in six sentences

Two boards have one diagram, but one shows a line. A track has resistance and inductance. Its current returns in the plane, spread out at 50 Hz and under the track at 2 MHz. A slit sends the returns of
two circuits round the same end, so one makes a voltage in the other. The converter's fifth harmonic, weakened by capacitor and cable, is still 3.8 µA, and times 54 mΩ this is eight times the noise.
The cure is a whole plane and less disturbing current, tested by injecting a known current. No contradiction in it. The opening question carries me to 52.6; in 52.7 to 52.10 it is
silent for eight pages, apart from two lines at the start of 52.10, and returns in 52.11.

## Lessons

| Lesson | Idea as I understood it | First stop | New ability |
|---|---|---|---|
| 52.2 | A track is a component; count squares | formula 52.1, fitted, in mils | yes: R of any track |
| 52.3 | Least R at low, least L at high frequency | why least L | yes: draw the return |
| 52.4 | A shared detour couples two circuits | "end exactly under the input track" | yes, for whole planes; with a slit only the program |
| 52.5 | A capacitor is a loop; its inductance decides | 1.16 mA | yes |
| 52.6 | Area times rate; connect grounds only if the loop shrinks | "ten times" | yes |
| 52.7 | Thin copper stops 2 MHz, not 50 Hz; the wires decide | "75 times" | yes |
| 52.8 | Moment and cube of the distance | shape factor N | yes for screws, repeat for ferrite |
| 52.9 | Two distances for two dangers | fig. 52.7 right | only repeat (intended) |
| 52.10 | Automatic checks do not see the return | the commands | partly |
| 52.11 | Four multiplications give 8 | none | yes |
| 52.12 | Compare the round trip with the edge | none | yes |

First place where I could only believe: the 24 nH on p. 9 ("the program gives"). First that matters: table 52.2, p. 11.
Figures and words: figs 52.2 to 52.6 come after or with their words. Fig. 52.8 names the solder mask («پوشش محافظ»), which the text never explains.
Where I would have stopped reading: p. 23 (ENIG and ferrite, two topics I need only as "none on this board"), then p. 27-28.

## Tests: my answers

All self-tests agreed with p. 35-36 except **52.6 (1)**: I had 11 mV, the book has 2.3 mV (W2). The three «گام شما» steps agreed. Exercises 1 to 7 agreed; exercise 8 (drawing) I
did not do; in exercise 9 I guessed that moving the input track changes M more; the book says the wider slit (7.6 against 6.3 nH).

## WRONG

**W1** p. 13, 52.4. Now: «انتهای شیار درست زیر مسیر ورودی است.» Problem: the slit is 37 mm long and the input track is at 31.5 mm; the slit goes on about 5.5 mm beyond the track.
How I know: fig. 52.4 right, the listing on p. 39 (`SLOT … 37`, `INPUT … 31`), and the sentence before it on the same page («هر دو مسیر … از بالای این شیار می‌گذرند»).
Ready to paste: «شیار از زیر مسیر ورودی هم می‌گذرد و حدود ۵ میلی‌متر بالاتر از آن تمام می‌شود.»

**W2** p. 19, self-test 1 of 52.6. Now: «حلقه‌ای ۵ سانتی‌متر مربعی در ۱۵ سانتی‌متری مرکز است.» Problem: this reads as a square loop with a side of 5 cm (25 cm², 11 mV). The answer uses 5 cm² (2.3 mV).
Ready to paste: «مساحت حلقه‌ای ۵ سانتی‌متر مربع است و حلقه در ۱۵ سانتی‌متری مرکز قرار دارد. ولتاژ آن در شیب گرادیان چقدر است؟»

## MISLEADING

**M1** p. 7 and p. 30. The control strip as a rival is never excluded in words. Problem: "disconnected at both ends" excludes a current from outside, not the copper strip itself.
Ready to paste, p. 30 after «توضیح ما نادرست است.»: «این آزمایش رقیب دیگری را هم می‌سنجد: شاید خود نوار مسی خط فرمان، که هنوز در شیار است، مزاحمت را از یک مسیر به دیگری می‌برد. پل روی لبه‌های شیار نوار را سر جایش
می‌گذارد و فقط راه بازگشت را عوض می‌کند.» (The bridge must then pass over the strip without touching it; the coordinator should check that this is possible as described.)

**M2** p. 25, fig. 52.7 right. The dashed "surface" path goes down one wall, crosses the open gap below the board through air, and goes up the other wall. A path along the surface cannot cross a gap that is cut through. It also
runs inside the insulator, not on its surface. A student learns that creepage may jump. Correction: draw a groove that does not go through the board, with the dashed line on its walls and floor; caption: «راست: شیاری که در
عایق بریده شده است، راه روی سطح را بلندتر می‌کند، چون این راه از دیواره‌ها و کف شیار می‌گذرد.» Or keep the through cut and show the path round its end in a view from above.

**M3** p. 16, 19, 20. 3.8 µA × 54.4 mΩ = 207 nV, which is 11.5 times 18 nV, not 8; 5.4 mA × 3.7 pH gives 15 times, not «ده برابر». The missing step is amplitude to RMS (1/√2), which first appears on p. 29. Whoever checks
concludes that the book is wrong. Ready to paste, p. 16, after «دامنه آن ۱٫۱۶ میلی‌آمپر»: «همه جریان‌های مزاحم این فصل با دامنه (مقدار قله) داده شده‌اند. نوفه مقدار مؤثر است؛ پس پیش از مقایسه با نوفه، دامنه را بر $\sqrt{2}$ تقسیم می‌کنیم.»

**M4** p. 29. Now: «مبدل، کابل، ترانزیستور و قطعه‌ها عوض شده‌اند». On p. 7 only the converter, cable and transistor were exchanged; the other parts are excluded by the three copies.
Ready to paste: «مبدل، کابل و ترانزیستور عوض شده‌اند، هر سه نمونه «ب» یکسان رفتار کرده‌اند و خط با برد «ب» مانده است.» The second sign on the same page: «مبدل، کابل و ترانزیستور عوض شدند و خط ماند: مس، نه قطعه.»

**M5** p. 9, fig. 52.2. The arrow «۲۳ میلی‌متر» ends well above the supply track; by the scale of the drawing it is about 16 mm long. Draw it from track to track and put the label of the supply track below it.

## UNCLEAR

**U1** p. 11. Why the lowest inductance wins is not said. Ready to paste after «القاوری کمتر می‌شود.»: «چرا جریان به این راه می‌رود؟ اگر بازگشت از مسیر دور شود، میان آن‌ها میدان بیشتری پدید می‌آید. میدان متغیر در صفحه ولتاژی القا
می‌کند که جریان را به سوی مسیر رفت می‌راند. هرچه بسامد بیشتر باشد، این ولتاژ بزرگ‌تر است.»

**U2** p. 11. Now: «سپس جریانی را می‌یابد که همه حلقه‌های بسته را برآورده کند». Loops cannot be satisfied. Ready to paste: «سپس جریانی را می‌یابد که با آن جمع ولتاژها در هر حلقه بسته صفر شود».

**U3** p. 12, fig. 52.3 and table 52.3. The colour scale serves the 2 MHz panel, so the 50 Hz panel is almost empty. And 0.12 means nothing without a comparison: an even spread over 40 mm would give 7/40 = 0.18.
Ready to paste under the table: «اگر جریان در همه پهنای ۴۰ میلی‌متری یکسان پخش می‌شد، این سهم ۰٫۱۸ بود. در ۵۰ هرتز کمتر از آن است، چون بیشتر جریان از پایین برد می‌گذرد.» Better still: some flow lines in the left panel.

**U4** p. 16. «دامنه آن ۱٫۱۶ میلی‌آمپر» comes from nowhere. For a symmetrical triangle I get 1.6 mA. Add: «(با ضریب کار ۰٫۴۵؛ محاسبه در بخش 52.17)».

**U5** p. 17. «وقتی آن را بر بهره تقسیم کنیم، در برابر نوفه ورودی ناچیز است.» The gain is given only on p. 31 (25 dB). 0.12 µV is seven times the noise before the division, so the number is needed here.
Ready to paste: «با بهره ۲۵ دسی‌بل، یعنی ۱۸ برابر، این ولتاژ در ورودی مانند ۷ نانوولت است و از نوفه ۱۸ نانوولتی کمتر.» (7 nV is an amplitude, about 5 nV RMS: "smaller", not "negligible".)

**U6** p. 18. «نوفه ورودی در یک ستون تصویر حدود ۱۸ نانوولت است» is first used here and calculated on p. 29. Add «(محاسبه در بخش 52.11)».

**U7** p. 20. «خطی ۷۵ برابر نوفه» from 1.4 fF and 2.2 V: the resistance at the input that turns the current into a voltage is not named. Name it, or drop the 75.

**U8** p. 23. N, «ضریب شکل», falls from the sky with a table of four rows. One sentence is enough: «در هسته کوتاه، دو سر مغناطیده آن میدان درون را ضعیف می‌کنند؛ در هسته دراز این دو سر دورند.»

**U9** p. 27, fig. 52.8. «پوشش محافظ» is not explained, and the chapter title uses «پوشش» for the metal shield; on p. 23 it is also the plating of the pads. Three things, one word.
Ready to paste in the caption: «پوشش محافظ لایه‌ای عایق روی مس است و با پوشش فلزی بخش 52.7 فرق دارد.»

## WISH

**W-1** A board C: one drawing of an unknown layout with four faults (slit under a clock track, capacitor far from its via, input beside the regulator, steel connector beside the coil), before the summary, with the check list of question 4 as
its answer. This is the one thing that would turn the chapter from "I understood A and B" into "I can judge a board".

**W-2** 52.5: move the measured capacitor values (0805, 1206) to the table of sources in 52.18; keep the statement.

**W-3** 52.10: move the commands and the oven table behind the lessons; keep table 52.11, the inspection list and the safety sentence.

**W-4** One sentence at the start of 52.7 or 52.8 that ties these lessons to the bright line, e.g. «آیا جعبه مسی خط برد «ب» را حذف می‌کرد؟» (My answer: no, the current comes in on the wire.)

## Repetition, thin, dense

Repeated without gain: the slit story in 52.11, in its main idea and in 52.14. Too thin: how a bridge is really put over the control strip; soldering for someone who has never done it. Too dense: 52.5, second and third part; p. 23.
Derivations: 1, 2 and 4 of 52.17 I could follow. In 3, step 3 («برای هر سوراخ بسته صفحه، یک حلقه بیشتر لازم است») I could only believe.

## The ten changes that help most

1. Board C with the list (W-1). 2. Peak and RMS said once, early (M3). 3. Why least inductance (U1). 4. The slit end (W1). 5. The 5 cm² loop (W2). 6. Fig. 52.7 right (M2).
7. The control strip as a rival (M1). 8. Fig. 52.3 left and the comparison 0.18 (U3). 9. Fewer capacitor numbers (W-2, U4, U5). 10. The production part behind the lessons (W-3).

## Not checked

The sources, the citations, the program, the numbers that only the program gives (table 52.4 with a slit, table 52.9), the safety values of table 52.10, the oven temperatures and the KiCad commands. The numbers I
recalculated by hand (tables 52.1, 52.6, the row "steel screw" of 52.7, table 52.13, the examples) agreed. I am an AI reading as a student; this does not prove that people learn from it.
