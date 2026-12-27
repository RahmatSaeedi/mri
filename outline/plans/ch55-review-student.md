# Chapter 55, student review

Read: images p08 to p42 of `_render/accept-ch55/` (files dated 24 Dec, 14:42), once, in order. Page numbers below are **image** numbers
(printed page = image minus 1). No plan, source, other review or standard was opened.

**Counts: WRONG 2, MISLEADING 3, UNCLEAR 7, WISH 5.**

## Findings

**W1 (WRONG)** p23, below table 55.4. Now: «به ترتیب احتمال تقسیم بر زمان پیش بروید. اگر سه مشکوک اول سالم باشند، چهارمی آزمون نمی‌خواهد. با این ترتیب میانگین زمان ۶٫۲ دقیقه است.»
Problem: with the rule "the fourth needs no test", this order is not the best one. The slow pulse test (10 min) should be the one that is never done.
How I know: all 24 orders calculated. Frequency, cable, preamplifier, (pulse) gives 0.35×1 + 0.20×2 + 0.10×7 + 0.35×7 = **3.9 min**; the printed order gives 6.15.
p40, step 4 even warns "compare the last two rows separately", but the lesson does not do it, and p42 says all 24 orders were compared.
Corrected: «اگر همه مشکوک‌ها آزموده شوند، ترتیب احتمال تقسیم بر زمان کمترین میانگین را می‌دهد. اینجا چهارمی آزمون نمی‌خواهد: اگر سه مشکوک اول سالم باشند، عیب در چهارمی است. پس دو ردیف آخر را جداگانه مقایسه می‌کنیم. اگر پالس سوم باشد، میانگین ۶٫۲ دقیقه است؛ اگر پیش‌تقویت‌کننده سوم باشد و پالس آخر بماند، ۳٫۹ دقیقه. اگر از پالس شروع کنیم ۱۱ دقیقه می‌شود، با آنکه پالس هم به اندازه بسامد مشکوک است.»

**W2 (WRONG)** p24, section 55.8. Now: «چند صد هرتزی که هادی گشته بود حدود یک درصد این راه است.»
Problem: Maryam asks what percentage of the possible places was searched. One record sees up to 25 kHz on each side (p15), and p16 says one record already covers 52 percent of the magnet spread. Moving the reference by a few hundred hertz therefore still searched about half, not 1 percent. I stopped here: the two pages contradict each other.
How I know: about 50 of 104 kHz from the chapter's own figures 55.5 and 55.10.
Corrected: «یک ثبت خودش تا حدود ۲۵ کیلوهرتز از هر طرف را می‌بیند، یعنی نزدیک نصف این پهنا. چند صد هرتز جابه‌جایی تقریباً هیچ جای تازه‌ای به آن اضافه نکرده است. نصف دیگر هنوز دیده نشده است.»

**M1 (MISLEADING, safety)** p17, pickup loop. Now: «حلقه را می‌چرخانیم و بزرگ‌ترین مقدار را می‌خوانیم.» (also p38, exercise 55.2: «اول حلقه را بچرخانید»)
Problem: the loop is at the phantom's place inside the bore, and the voltage exists only during the pulse. I pictured my hand in the bore, turning the loop and watching the oscilloscope. The box on p13 forbids exactly that.
Corrected: «حلقه را فقط وقتی می‌چرخانیم که فرستنده خاموش است. بعد دست را بیرون می‌آوریم، پالس می‌فرستیم و عدد را می‌خوانیم. این کار را در چند جهت تکرار می‌کنیم و بزرگ‌ترین عدد را نگه می‌داریم.» On p38: «اول، با فرستنده خاموش، جهت حلقه را عوض کنید.»

**M2 (MISLEADING)** p21, main idea box. Now: «قله‌ای که با تغییر فاز یا ولتاژ پالس هیچ تغییری نکند سیگنال آب نیست.»
Problem: the phase of the first-night peak *does* change from record to record (0, 332, 355, 221 …). Read literally, the rule does not catch it. What matters is that it does not *follow* the pulse. The empty cells of figure 55.8 (p20) have the same problem, because the caption defines a coloured cell as "the peak changes".
Corrected: «قله‌ای که فاز آن از فاز پالس پیروی نکند، یا با ولتاژ صفر پالس بماند، سیگنال آب نیست.» Caption, add: «در ردیف اول، خانه رنگی یعنی فاز قله از فاز پالس پیروی می‌کند.»

**M3 (MISLEADING)** p10 and figure 55.3. Now: «پس سیگنال ۵۵۱ پله است و نوفه ۰٫۶ پله.»
Problem: just above, signal over noise was 650. I divided 551 by 0.6, got 918 and thought I had made a mistake. The signal is given as an amplitude and the noise, it seems, as an effective value: 551/√2/0.6 = 649.
Corrected: «پس دامنه سیگنال ۵۵۱ پله است و مقدار مؤثر نوفه ۰٫۶ پله. برای مقایسه با معادله ۵۵.۱، دامنه را هم به مقدار مؤثر تبدیل کنید: 551/√2 = 390 و 390/0.6 ≈ 650.»

**U1 (UNCLEAR)** p10, p11. «قله» is the line in the spectrum (the hero of the chapter) and also the amplitude of a voltage («قله ۱۱۳ میلی‌ولت», «قله ۶۷ میکروولت»). On p27 it is a third thing, the top of the calibration curve. For the voltage write «دامنه»: «یعنی دامنه ۱۱۳ میلی‌ولت روی ۵۰ اهم», also in figure 55.3.

**U2 (UNCLEAR)** p15, p25. The console takes 40 thousand samples per second, so I expected to see only ±20 kHz; the text says 25. Where does a line at +25 appear in the spectrum? From the sampling chapter I would say at −15, a wrong place. Nothing says so. Proposed, if the expert agrees: «خطی که بیش از ۲۰ کیلوهرتز از مرکز دور باشد، ضعیف و در جای نادرست طیف دیده می‌شود: ۲۵+ در ۱۵−. پس مرکز ثبت را روی جای خوانده‌شده بگذارید. اگر جای واقعی باشد، قله در وسط می‌ماند و بلندتر می‌شود.»

**U3 (UNCLEAR)** p23, equation 55.5 arrives without a derivation. I got it only by working backwards. Add before it: «اگر عیب در محل اول باشد یک آزمون لازم است، در محل دوم دو آزمون، و همین‌طور تا محل یازدهم. اگر در محل دوازدهم باشد هم یازده آزمون کافی است. میانگین: (1+2+…+11+11)/12 = 77/12 = 6.4.»

**U4 (UNCLEAR)** p23, equation 55.6. The first place where I could only believe the *form* of a formula: why a logarithm, why this sum? The decision needs only "3 against 3 is better than 1 against 5". Either drop the formula or add: «هر نصف کردن یک بیت است؛ لگاریتم در پایه ۲ تعداد نصف کردن‌ها را می‌شمارد.»

**U5 (UNCLEAR)** p39, step 2: «پراکندگی بسامد σ = 89 هرتز». On p15 the inhomogeneity was 1.4 kHz. Where does 89 Hz come from? Without it I cannot repeat the 1900. It needs its source and one sentence saying that 1.4 kHz is the difference between the two extremes, while σ describes most of the water.

**U6 (UNCLEAR)** p38, answer 3 of 55.10. I got 8.5 kHz (0.2 × 42.58); the answer says 9.4. The warming is missing. Corrected: «آب ۸٫۵ کیلوهرتز به علت میدان و ۰٫۸۵ کیلوهرتز به علت گرم شدن آهنربا پایین‌تر بود، در مجموع حدود ۹٫۴ کیلوهرتز، و …»

**U7 (UNCLEAR)** p14, table 55.2. «نشت 4.9، حد 79 mW» and «برچسب 167 μs دیرتر» are notes, not sentences; the first number has no unit beside it. Corrected: «نشت 4.9 mW؛ حد مجاز 79 mW» and «زمان ثبت‌شده 167 μs دیرتر از زمان واقعی است».

**S1 (WISH)** p15, guess box: it asks what fraction of the spread is visible before either the spread or the visible width is given, so I could only gamble. Move it after equation 55.2 and add: «یک ثبت تا حدود ۲۵ کیلوهرتز از هر طرف را می‌بیند.»

**S2 (WISH)** p27: figure 55.11 prints «یک‌سوم ولتاژ» directly under the guess "90 or 270?". It gives the answer away. Put the figure after the answer, or remove the label.

**S3 (WISH)** p18, question 3 (pull the coil cable during the noise test). Add «فرستنده خاموش و قطع است», because p13 says the amplifier must never be on without a coil.

**S4 (WISH)** p31, table 55.8 is the reward of section 55.2, but one line should name the clue: «عدد ۵۰ از همان برگه آمده بود، با کلمه «اسمی» کنارش.» I had to turn back to p08 to enjoy it.

**S5 (WISH)** p26, table 55.5 says the coil is retuned at every place; p31 does the search without retuning. One sentence on p31 should say that the time and height of the table therefore do not apply exactly.

## The special questions

1. **The peak.** On p08 I guessed interference carried in by the thermometer cable: two things left the bore together, and the peak shrank to one eighth like the noise, which a signal locked to the pulse would not do. My test, chosen on p08: record without a pulse. The chapter names it on p19 (voltage zero) and prefers phase cycling. The full reason was mine by p20; p30 confirms it. The opening is excellent.
2. **Hand calculation.** Repeated without help: −73.4 dBm, 650, 28.0 dBm, 113 mV, 8.0 V, 67 μV, 41 mV, 47 kHz, 52 kHz, the number of places. Only believed: the two starting numbers from chapter 36, the coil efficiency, the filter values, σ = 89 Hz (U5). Stumbled: 551 against 0.6 (M3). So 1900 is the number I could not rebuild from the body of the lesson.
3. **Where the water is.** 30.6 kHz lower. The sheet gave homogeneity and a *nominal* field, never the measured mean. The clue stands on p08 («اسمی»), then p12, p13 and p15, long before p31. Fair. Figure 55.9 (p22) with «میدان ۱٫۴ درصد کمتر» almost tells it early; I liked that.
4. **The order.** Yes. To a friend: if everything is connected at once, an empty screen accuses everything; if one part is added to proven parts, it accuses the new part and its interface. The stop chain is first because its failure makes every other fault more dangerous. Figure 55.4 is enough for this.
5. **Halving.** Yes: unequal test times, feedback loop, two faults, intermittent fault. The first case is the best idea, and its number is wrong (W1).
6. **Flip angle.** Understood from the chapter alone. Start low and take the first maximum; or divide the voltage by 3: half the signal means it was 90, nearly the same signal means 270.
7. **Safety.** Yes, once clearly: turning the loop in the bore (M1). Weakly: pulling the coil cable (S3). The other warnings are clear, and none reads as a promise.
8. **Stops.** First stop p10 (551 and 0.6), then p23 (entropy), p24 (one percent). I would have put the book down at p25 and p26: pulse, filter, coil, a logarithmic figure and a six-row table within two pages. Least missed: 55.11, above all the three published nights; inside the main lessons, equation 55.6.

## Does the opening carry to the end?

Yes, to p32. Each lesson removes one doubt about the same peak. Weakest link: 55.9 (echo, profile, image) comes *before* the water is found, so for three pages I worked with a signal the story does not have yet.
Figures come before or beside their words, except figure 55.11 (S2). Numbers hide the idea on p10 (last two paragraphs) and p25. Too dense: tables 55.2 and 55.5. Too thin: the image step on p29.

## The lessons in one sentence each, and what I could newly do

| Lesson | Idea as I understood it | New use? |
|---|---|---|
| 55.2 | Write the expected number for every point first | yes, another bottle |
| 55.3 | Each step rests only on proven steps | yes, exercise 55.7 |
| 55.4 | Two good parts can disagree; an interface may be one number | yes |
| 55.5 | Noise proves the receiver, a loop proves the pulse | yes |
| 55.6 | Change only the claimed cause | yes, example 55.2 |
| 55.7 | Ask how much is missing, then split the probability | partly (W1) |
| 55.8 | Width from ignorance, step from pulse, filter, coil | width yes, step only by copying the table |
| 55.9 | Five successes prove five different things | yes |
| 55.10 | The peak was the supply; the water was 30.6 kHz away | yes |

## Tests from memory, in order

1. Stop chain: every broken link leads to the safe state.
2. Supplies and ground: voltages right under load, one ground path.
3. Console on the bench: level, time and phase are known.
4. Transmitter on a test resistor: 8.0 V, so the pulse has the right size.
5. Receiver noise: right height, so it is alive and connected to the coil.
6. Magnet: homogeneity *and* mean field with temperature, so the frequency is known.
7. Loop in the coil: 41 mV, so the pulse reaches the place of the water.
8. Phantom, phase cycling: the peak is made by the pulse, or it is not.
9. Only the phantom out: the peak is from the phantom, not from the holder or the coil.
10. Voltage curve: the 90 degree voltage.
11. Echo with the second pulse moved: it is an echo (twice the shift), and the constant rest is the delay.
12. One profile per axis: scale, sign and axis of the gradient.
13. Image of an asymmetric phantom: everything together.

(I forgot the reference frequency shift of 500 Hz, which separates the console's own leak from an outside line; it stands only in a figure and on p30.)

## The ten changes that help most

W2, W1, M1, M2, M3, U1, U2, U5, U3 with U4, S1 with S2.

## Not checked

Chapter references print as `?@sec-…`, so numbers taken from other chapters were believed. Not checked: the simulated values (238, 227, 193, 433, 128), table 55.5, the filter values, the three published reports, the companion program. U2 is my own reasoning from the sampling chapter, not a calculation with the chapter's receiver. If the fresh render replaced pages after I read them, I have not seen the new ones.
