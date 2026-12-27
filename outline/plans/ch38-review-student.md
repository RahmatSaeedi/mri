# Chapter 38, review by the student

Read once, p07 to p41 (printed page numbers), page images only. Guesses, self-tests and unfinished steps were answered before the answers were opened, except the self-test of 38.4, for which I wrote nothing down.

**Counts:** WRONG 1, MISLEADING 2, UNCLEAR 9, WISH 5. Self-tests: 27 of the 27 answered agree with p36. Unfinished steps: 3 of 3. Exercises: 1 to 4 tried, 4 of 4.

## Answers to the special questions

**Opening.** Yes, I wanted to know. On p07 I guessed the cause from chapters 14 and 36: frequency offset, oscillator that runs on, random start. The half-repaired image (Figure 38.6: sharp, but 32 mm too low) is the best moment of the chapter. It kept the question alive and gave me a number to explain. Before p28 I predicted 8515.5 × 0.5 = 4257.75 turns, so a quarter of the field of view.

In my own words, without looking: "The 20 mm slice needs a pulse 8515 Hz above the receiver's frequency. The two oscillators run on between lines, so the angle between them depends on the moment of the pulse. The magnetisation takes this angle over. Random moments give a random phase per line, and the image smears. Exact moments give the same step per line, and the image shifts. In the centre the difference is zero. Cure: count the angle from the centre of each pulse."

Missing in my explanation, and in the text: why the angle is still there at the echo (U1). Also, the numbers for the fourth line do not give the phase in the figure (W1).

Ruling out together: only partly. The computer, the clock and the delays are cleared in their own lessons, but nobody says so. On p28 only the gradients are named as suspects, and the slice gradient is cleared because "in the simulation it was the same". The test on p30 (cure 3 with the irregular computer) is what convinced me.

**Tolerances, from memory.** Phase of transmitter against receiver: 0.1 ns at 3 T, about 8 ns on the table-top machine. Length of the phase-encoding pulse and start of reception: 0.07 to 0.16 µs at 3 T, 0.6 to 1.6 µs table-top. Start of a whole line, centre slice: 50 ms; slice at 20 mm with a free oscillator: 1.9 µs. Why: time = 0.1/(2πf). This stayed with me; only the f of the first two rows did not (U2).

**One table, three delays.** Yes. The solution of Example 38.2 stands directly below its question, so I saw it at once, but every step was clear and I did the unfinished step alone. What I could not get was the time 4278.0 in the body (U4).

**Ordinary computer.** Explained, not only stated: shared processor, "ready" is not "running", a measurement, worst case against median. Two gaps: the guess is given away (U5) and "هسته" is not explained (U6).

## Story in six sentences

Hadi's console on paper starts each line from an ordinary computer, up to 38 ms late. The centre slice is good, the slice at 20 mm is smeared. Inside a line microseconds count, so a counter must play a table prepared before. With the counter the smear goes, but the object sits 32 mm too low. Clock, pulse, delays, interfaces and stop chain are put in order, and the shift stays. The cause is the transmitter oscillator that runs at another frequency between pulses; counting its angle from each pulse centre cures it.

Break: from p17 to p28 the shifted object is mentioned once (p19, last sentence of the lesson part). Lessons 38.8 and 38.9 are useful but do not belong to the question.

## Lessons

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 38.2 | Fast is not punctual; the worst case counts | the 1.6 µs line in Figure 38.3 | yes |
| 38.3 | Tolerance = 0.1/(2πf); late against what? | first row of Table 38.2 | yes |
| 38.4 | Computer writes, counter plays; round times, not waits | none | yes |
| 38.5 | One clock and one zero | the 3.2 lines | yes |
| 38.6 | Two numbers give amplitude and phase; turning them changes frequency | direction of rotation | partly |
| 38.7 | Write in body time, subtract the delay | caption of Table 38.4 | yes |
| 38.8 | Absence of the signal must mean safe | the table, all of it | yes |
| 38.9 | A circuit must not be its own only guard | 0.26 s | yes |
| 38.10 | Phase of an offset pulse depends on its moment | fourth line, 37.30 | yes |
| 38.11 | Data rate matters only near a limit | none | yes |

## WRONG

**W1 (WRONG)** p29, below equation 38.3. Now: «سطر چهارم ۴۳۸۱ میکروثانیه دیر بود: ۳۷٫۳۰ دور.» Problem: φ = −2πδt_p needs the moment of the pulse, but only its lateness is put in. For the first line the two are the same; for the fourth they are not: the three intervals of 0.5 s add 3 × 0.748 turns. How I know: 37.306 + 3 × 4257.748 leaves 0.55 turn, so −198°, that is +162°. The fourth point of Figure 38.12 (right) is near +160°; with 0.30 turn it would be −108° or so. The first point, −28°, agrees. The next lesson part then uses 0.748 per line as if it were new. Corrected: «سطر چهارم باید در ۱٫۵ ثانیه شروع می‌شد و ۴۳۸۱ میکروثانیه دیر بود. پس مرکز پالس آن در $t_p = 1.504381$ ثانیه است. از دورها فقط کسر آخر، ۰٫۵۵ دور، می‌ماند. دیرکردها نامنظم‌اند، پس فازها عملاً تصادفی‌اند.»

## MISLEADING

**M1 (MISLEADING)** p17, «یک میلیونیم چقدر است؟». Now: «پس از ۳٫۲ سطر، فاصله از ۱٫۶ میکروثانیه بیشتر می‌شود.» Problem: 1.6 µs is the limit for errors that are random from line to line, as p12 says in bold. A drift of 0.5 µs per line is not random. How I know: at the edge the phase grows by 2π × 10⁴ × 0.5·10⁻⁶ = 0.031 rad per line, a linear phase, which by the chapter's own p29 is a shift: 0.005 of the field of view, a third of a pixel. So after 3.2 lines nothing is spoiled, and the reader learns the wrong use of the rule. A long scan shows the need better: 300 µs after 5 minutes, 6 samples of 50 µs. Corrected: «پس از یک سطر نیم‌ثانیه‌ای، ۰٫۵ میکروثانیه از هم فاصله گرفته‌اند و پس از ۶۴ سطر، ۳۲ میکروثانیه. این خطا تصادفی نیست و در آغاز فقط تصویر را کمی کج می‌کند. ولی پیوسته بزرگ می‌شود: پس از ۵ دقیقه ۳۰۰ میکروثانیه است، یعنی ۶ نمونه از ۶۴ نمونه خوانش.» The same comparison stands on p15 («بیشتر از زمان مجاز خوانش رومیزی», 2.7 µs after 1000 pulses). The expert should confirm both.

**M2 (MISLEADING)** p20, caption of Figure 38.9. Now: «خط‌چین: هر ۱ میکروثانیه.» Problem: I see no dashed curve; it lies under the solid one at 60 mm and on zero elsewhere. So the comparison the figure is made for is invisible. Corrected, if the figure stays: «منحنی عدد تازه هر ۱ میکروثانیه (خط‌چین) در ۶۰ میلی‌متری زیر خط پر پنهان است و در ۱۹۰− میلی‌متری صفر می‌ماند.» Better: two panels, one above the other.

## UNCLEAR

**U1 (UNCLEAR)** p29, «دو عقربه». Now: «مغناطش با همان فاز آغاز می‌کند.» Problem: this is the first place in the main argument where I could only believe. The slice was excited at f₀ + δ. Why does its phase not go on running at δ until the echo? Add: «پس از پالس، گرادیان برش خاموش می‌شود و مغناطش این برش هم با $f_0$ می‌چرخد، درست مانند مرجع گیرنده. پس زاویه‌ای که هنگام پالس گرفته است تا اکو می‌ماند.»

**U2 (UNCLEAR)** p12, Table 38.2, rows 1 and 2. The column says «اختلاف بسامد», and for the clocks of transmitter and receiver it gives 127732 kHz. But the two have the same frequency; the difference is zero, and a few lines below the text itself says f = 0 for them. This is the first place in the chapter where I could only believe. Add below the table: «در دو سطر ساعت، $f$ خود بسامد موج است: اگر لبه یکی از دو ساعت به اندازه $\Delta t$ جابه‌جا شود و دیگری نه، فاز موج به اندازه $2\pi f\,\Delta t$ عوض می‌شود. وقتی هر دو با هم جابه‌جا شوند، $f=0$ است.»

**U3 (UNCLEAR)** p19, equation 38.2. «حاصل، یک موج با دامنه ۰٫۶ است» is stated, not shown, and the direction of rotation is then justified by a convention from another chapter. One line gives both. Corrected: «با $I = A\cos\varphi$ و $Q = A\sin\varphi$ حاصل $v(t) = A\cos(\omega_0 t - \varphi)$ است: یک موج با دامنه ۰٫۶ و فاز ۳۰ درجه. اگر $\varphi$ با زمان کم شود، $\omega_0 t - \varphi$ تندتر زیاد می‌شود؛ پس بسامد بالاتر یعنی چرخش پیکان در جهت کم شدن فاز.»

**U4 (UNCLEAR)** p22, before Table 38.4. The readout gradient rises at 4278.0 in the body, but reception starts at 4400. The rise time of 122 µs is not given, so this one row cannot be calculated. Add: «گرادیان خوانش در ۱۲۲ میکروثانیه به مقدار نهایی می‌رسد، پس رشد آن در ۴۲۷۸ آغاز می‌شود.»

**U5 (UNCLEAR)** p09, guess box. The answer was given on p07 («بیشترین دیرکرد ۳۸ میلی‌ثانیه است»), so there is nothing to guess. Corrected question: «برنامه به جای خوابیدن، پیوسته به ساعت نگاه می‌کند. میانه دیرکرد آن از یک میکروثانیه کمتر می‌شود. بدترین دیرکرد در ۱۵۰۰ بار چطور: آن هم حدود یک میکروثانیه، یا هنوز ده‌ها میلی‌ثانیه؟»

**U6 (UNCLEAR)** p09, last paragraph. «با هسته معمولی ... و با هسته بی‌درنگ»: in this book «هسته» is the nucleus. Corrected: «هسته سیستم‌عامل (kernel)، یعنی بخشی از آن که زمان پردازنده را تقسیم می‌کند، دو نوع دارد. با هسته معمولی بیشترین زمان پاسخ ۳۳۰ تا ۳۸۰ میکروثانیه بود و با هسته بی‌درنگ ۹۰ تا ۱۶۰.»

**U7 (UNCLEAR)** p22, caption of Table 38.4. «برای نمونه، «لحظه فرمان» یعنی ...» reads as "for example". It means the sample in the last row. Corrected: «در سطر آخر، «لحظه فرمان» یعنی لحظه‌ای که عدد از فیلتر بیرون می‌آید.»

**U8 (UNCLEAR)** p29, «چرا شمارش دقیق ...». The product is printed as 4257.75 and the rest as 0.75; three lines later it is 0.748 and the phases are 91, −178, −88. With 0.75 I get 90, 180, −90, and I looked for my mistake. Corrected: «$8515.496 \times 0.5 = 4257.748$ ... ۰٫۷۴۸ دور می‌ماند.»

**U9 (UNCLEAR)** p27, «پس از ۰٫۲۶ ثانیه». The cable loss is not given, so the number cannot be reached, and the 152 W/kg that belongs to it appears first in Example 38.3. Corrected: «با بیشترین توان تقویت‌کننده، پس از کم کردن تلف کابل، ۱۵۲ وات بر کیلوگرم جذب می‌شود و زمان به $40/152 = 0.26$ ثانیه می‌رسد.»

## WISH

**S1** p10, Figure 38.3: the line at 1.6 µs has no explanation until p11. Add to the caption: «خط عمودی، زمان مجاز شروع دریافت رومیزی است که در بخش بعد حساب می‌شود.»
**S2** p28, «مظنون‌ها»: start with a short list of who is already cleared and by what: computer (Figure 38.6: shift remains), clock (one crystal), fixed delays (same phase in all lines). Then the ruling out is done with the reader.
**S3** p28, «یک درصد خطا ۲۹ درجه می‌سازد»: say over which time. I get it only with half the pulse, 940 µs. Add «در نیمه دوم پالس، ۹۴۰ میکروثانیه».
**S4** p37, answer 6: the question asks to which side, the answer says "one side" and "the other". Corrected: «برش ۱۵+ به اندازه ۰٫۳۱ میدان دید بالاتر و برش ۱۵− همان اندازه پایین‌تر دیده می‌شود.»
**S5** p25, Table 38.5: eight rows of four phrases at once. Work through one row (permission for the gain) before the table; explain «رمز وارسی».

## Figures, numbers, density

- Before their words: Figure 38.3 (S1). Figures 38.4, 38.10 and 38.12 stand alone on nearly empty pages after their text; I turned back twice for 38.12.
- Numbers hide the idea on p20 (14 bit, 8191, 5260, 290, 12.9, 24, 86, 76, 190 in two paragraphs) and on p27.
- Too dense: p20, p25, p27. Too short: the third cure on p30, which is the answer of the chapter and has no worked number. One pulse at two different starts, with the same I and Q, would do.
- I would have stopped reading at Table 38.5 (p25): the image question is far away and the table asks for chapters 29, 35 and 36 at once.

## Ten changes that help most

1. W1, the phase of the fourth line. 2. U1, why the phase stays until the echo. 3. U2, what f is for two clocks. 4. M1, drift is not a random error. 5. S2, the list of cleared suspects. 6. A worked number for the third cure. 7. U3, one line for A cos(ω₀t − φ). 8. U5, a guess that is open. 9. U4 and U7, Table 38.4 can be recalculated. 10. One row worked out before Table 38.5, and one sentence at the start of 38.8 that the shift is still open.

## Not checked

Sources, cross-references (printed as `?@sec-…`), the companion programs, values taken from other chapters (24 kW, 9490 W, 0.6, 32 µs), the safety content, exercises 5 to 9 (answers read, not solved first). W1 and M1 rest on hand calculation; the point in Figure 38.12 was read by eye.
