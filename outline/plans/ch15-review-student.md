# Chapter 15: student review

Counts: WRONG 1, MISLEADING 4, UNCLEAR 13, WISH 5. Page = printed page number.

Read once, in order, printed pages 7 to 43. Guesses, self-tests and exercises done before their answers. Numbers marked
"my calculation" are by hand from the printed inputs.

## 1. The story

1. The group wants a 64 × 64 head image after one excitation, but a real gradient cannot jump, so Hadi's first pulse reaches only 107 instead of 143 cycles per metre.
2. The shortest pulse of a given area is a triangle and, above the critical area, a trapezoid; from such pulses one line is built, and extra pulses remove unwanted signal.
3. The readout time is a choice between displacement, noise and decay; in EPI, sampling on the ramps shortens the line to 0.374 ms.
4. The nerve limit allows a peak of 36 mT/m left to right (23.5 ms); the group takes 30 (23.9 ms), and 45 is worse in every way.
5. A delay of 2 µs makes a second head half a field of view away; two extra lines measure and remove it; spiral has no ghost but blurs, so EPI stays.
6. With fat removed, the delay measured and distant slices corrected, the image is usable, at the price of some blur and 2.6 times the noise.

The opening question does carry the reader to the last main lesson, and the answer is stated plainly. Breaks:

- "Usable" has two conditions on p. 7 and more on p. 32 (M4).
- "The whole head" on p. 7 is one slice in the calculation (M2).
- Lesson 3 (p. 11, 12) forbids `Gy` during recording; lesson 6 does exactly that without a word (M3).
- Lessons 4 and 5 (spoiler, knee) leave the story of the 64 lines. The knee is announced as another case, and the last sentence of p. 17 brings me back. Lesson 4 has no such sentence.

## 2. Lessons

| Lesson | Idea as I understood it | Opening answered? | First stop | New use? |
|---|---|---|---|---|
| 15.2 shortest pulse | Only area counts; go up and down at full rate, cut at `Gmax` | Yes; the ceiling argument is the best page of the chapter | p. 8, units of 3.355; then the second row of 15.1 | Yes: exercise 15.1 right (0.551 ms) |
| 15.3 one line | Work back from the readout; the ramp area counts too | Yes | p. 11, «6.11/(0.34+0.28)» | Yes: exercise 15.2 right |
| 15.4 spoiler, crusher | Spoiler: vectors remain, their sum is zero. Crushers: the echo sees both and survives, the new signal sees one | Yes | p. 14, where the 0.17 comes from | Yes: exercise 15.10 right |
| 15.5 bandwidth | Take the smallest allowed `b`; best time is T2* only if the readout starts at once | Yes | p. 16, my result for the guess contradicts the text (W1) | Yes |
| 15.6 fastest line | Record on the ramps too; displacement follows total readout time | Yes | p. 18, "why 30?"; p. 20, "14 percent" | Yes: example 15.2 and exercise 15.4 right |
| 15.7 nerve | Same rate, longer reversal, lower limit | Yes, both questions | p. 21, why longer is worse; p. 22, line 15.7 | Yes: self-test 2 and example 15.3 right |
| 15.8 delay, ghost | Opposite phases of odd and even lines = correct image + alternating part | Yes | p. 25, why alternating sign moves by half a field of view | Yes: exercise 15.6 right |
| 15.9 four trajectories | The trajectory decides the shape of the error | Yes | p. 27, "34 percent" | Partly: 15.7 needs equation 15.12, four pages after the exercise |
| 15.10 field errors, answer | Ruler error depends on place; concomitant field on slice distance and on 1/B0 | Yes | p. 32, "2.6 times" | Yes |
| 15.11 flow | Zero area does not give zero phase for moving blood | Only in the answers (U10) | p. 33, `A(0) − 2AΔ + A(2Δ)` | Partly |

My guesses: p. 9 "somewhat shorter" (wrong, and a good surprise); p. 16 "about the same as now, not double" (the text says less: W1); p. 21 "the larger one" (right, but I could not say why: U2).

**First place where I could only believe:** p. 14, 0.17 and 0.99 ("a numerical calculation shows"). The first one with no route at all: p. 20, "14 percent more noise".

## 3. Findings

### WRONG

**W1 (WRONG)** p. 16. Now: «چهار برابر کردن آن، نسبت را از مقدار فعلی کمتر می‌کند.» Problem: false with equation 15.3 and the chapter's own numbers, and it is the answer to the guess box. How I know: relative SNR = √(T/T2\*)·e^((1−T/T2\*)/2), T2\* = 7.1 ms. T = 3.2: 0.884; 6.4: 0.997; 12.8: 0.899. So four times longer is slightly better (90 against 88 percent), and Figure 15.6 shows the same at 1.8. Corrected: «چهار برابر کردن آن نیز نسبت را فقط به ۹۰ درصد بهترین مقدار می‌رساند. پس پاسخ حدس این است: نسبت سیگنال به نوفه دو برابر نمی‌شود و تقریباً تغییری نمی‌کند، ولی جابه‌جایی چهار برابر می‌شود.»

### MISLEADING

**M1 (MISLEADING)** p. 14. Now: «از مغناطش طولی سیگنال تازه‌ای به اندازه sin 170° = 0.17 می‌سازد» and «بدون کراشر، سهم سیگنال تازه 0.17 است». Problem: after the 90° pulse (Figure 15.5) there is no longitudinal magnetization, as chapter 12 taught me. So 0.17 of what? It holds only where the full longitudinal magnetization is present at the 180° pulse. Corrected (first place): «اگر زاویه واقعی آن ۱۷۰ درجه باشد، از مغناطش طولی موجود در آن لحظه سیگنال تازه‌ای می‌سازد. اندازه آن sin 170° = 0.17 برابر همان مغناطش طولی است. پس از پالس ۹۰ درجه کامل، این مغناطش در آغاز صفر است و با T1 بازمی‌گردد؛ بنابراین 0.17 بدترین حالت است.» In the second place: «در بدترین حالت، سهم سیگنال تازه 0.17 است».

**M2 (MISLEADING)** p. 7 and p. 32. Now: «تصویری از همه سر، پس از فقط یک برانگیزش» and «در عوض همه تصویر در کمتر از ۲۵ میلی‌ثانیه گرفته می‌شود». Problem: 64 × 64 after one excitation is one slice; I expected the whole head in 24 ms. The time is also the readout only, without excitation, fat removal and the first pulse. Corrected p. 7: «تصویری از یک برش کامل سر، پس از فقط یک برانگیزش». Corrected p. 32: «در عوض همه داده یک برش در کمتر از ۲۵ میلی‌ثانیه خوانده می‌شود».

**M3 (MISLEADING)** p. 11, 12 against p. 19, 20. Now: «ولی در زمان ثبت، Gy باید صفر باشد تا سطر افقی بماند» and the main idea on p. 12; then «این پالس کوتاه را بلیپ می‌نامند … و در زمان برگشت جا می‌شود». Problem: with ramp sampling, data are recorded during the reversal, so the blip runs while recording. Figure 15.7 shows it. I thought I had misunderstood one of the two lessons. My calculation: in half a blip (0.023 ms) `kx` moves ½·200·0.023² = 0.052 mT ms/m, half a grid step. Corrected, after «جا می‌شود»: «گیرنده در این زمان هم روشن است، ولی گرادیان خوانش نزدیک صفر است و مسیر در طول نیمه بلیپ فقط نیم گام شبکه پیش می‌رود. پس فقط انتهای سطر کمی مورب می‌شود.» If the blip is widened, this is no longer true; «آن را پهن‌تر هم می‌توان ساخت» needs that price.

**M4 (MISLEADING)** p. 7 against p. 32. Now, p. 7: two conditions define «قابل استفاده». Table 15.6 is titled «در برابر شرط‌های آغاز فصل» but has six rows; fat and the concomitant field were never conditions, and then fat decides («وگرنه تصویر قابل استفاده نیست»). Corrected p. 7, after the two conditions: «در راه با خطاهای دیگری هم روبه‌رو می‌شویم. هر کدام که نقطه‌ای را بیش از یک پیکسل جابه‌جا کند، باید حذف یا اصلاح شود.» Corrected title: «وارسی خوانش انتخاب‌شده: شرط‌های آغاز فصل و خطاهایی که در راه پیدا شدند.»

### UNCLEAR

**U1 (UNCLEAR)** p. 21, 22. Now: «خروجی‌های هم‌زمان با ریشه جمع مربع‌ها ترکیب می‌شوند.» Problem: the blip runs front to back at rate 200 during every reversal. By this sentence I got √(32² + 40²) = 51 T/s against 35.2: not allowed. That would overturn the chapter's answer. The program on p. 42 combines the *ratios*, each with its own `ts`. My calculation that way: the blip swings 4.6 mT/m in 0.023 ms, limit about 267 T/s, ratio 0.15; together √(0.91² + 0.15²) = 0.92. Coordinator: check the rule in the standard, then say it. Proposed: «اگر دو محور هم‌زمان تغییر کنند، نسبت خروجی به حد را برای هر محور جدا حساب می‌کنیم و ریشه جمع مربع‌ها را می‌گیریم. بلیپ بسیار کوتاه است و نسبت آن فقط حدود 0.15 است. پس نسبت کل از 0.91 به 0.92 می‌رسد.»

**U2 (UNCLEAR)** p. 21. Now: «تغییر کوتاه‌تر باید تندتر باشد تا عصب را تحریک کند.» Problem: this repeats the formula. Why a longer reversal at the *same* rate is worse is the heart of the lesson, and I could only believe it. Proposed, before equation 15.6: «میدان الکتریکی، غشای عصب را کم‌کم باردار می‌کند. در برگشت طولانی‌تر، همان میدان زمان بیشتری برای این کار دارد. پس با نرخ یکسان، برگشت بزرگ‌تر به آستانه نزدیک‌تر است.»

**U3 (UNCLEAR)** p. 22, equation 15.7. Now: «معادله 15.6 را در ts ضرب کنید.» Problem: `w`, `r`, 16 and ΔG appear at once; the needed step is only on p. 41, without a pointer. Corrected: «در برگشت با نرخ ثابت، S = ΔG/ts است. پس خروجی وزن‌دار w r ΔG/ts است و نباید از 0.8 × 20(1 + 0.36/ts) بیشتر شود. دو طرف را در ts ضرب کنید:»

**U4 (UNCLEAR)** p. 22. Now: «کوتاه‌ترین سطر مجاز چپ به راست با قله ۳۶ به دست می‌آید». Problem: Figure 15.8 shows that a slower reversal may have a larger peak. Why is that not faster? This number is the answer of the chapter, and only p. 42 mentions a search. Proposed: «با نرخ کمتر، قله بزرگ‌تری مجاز است، ولی برگشت طولانی‌تر بیش از سود آن زمان می‌برد. جست‌وجوی مستقیم روی قله و نرخ نیز همین را نشان می‌دهد.»

**U5 (UNCLEAR)** p. 18. Now: «با ۳۰ میلی‌تسلا بر متر» and «با حد ۳۰ میلی‌تسلا بر متر». Problem: the machine has 45 and the triangle needs 36.6; 30 looks arbitrary until p. 22. Proposed: «قله را فعلاً همان ۳۰ فرمان هادی می‌گیریم. در درس بعد می‌بینیم که حد عصب نیز انتخابی نزدیک به آن می‌خواهد.»

**U6 (UNCLEAR)** p. 8, 9, 11, the trapezoid. Three steps are missing for a reader who must design one. (a) 142.9/(42.577 × 10⁶) is not 3.355 as printed: «حاصل 3.355 × 10⁻⁶ تسلا ثانیه بر متر است، یعنی 3.355 mT ms/m». (b) The second row of 15.1 has no derivation: «سطح ذوزنقه برابر قله ضرب در (بخش ثابت + یک بالاروی) است. پس بخش ثابت و یک بالاروی با هم A/Gmax طول می‌کشند و بالاروی دیگر Gmax/S است.» (c) With this sentence, 6.11/(0.34 + 0.28) on p. 11 is also clear.

**U7 (UNCLEAR)** p. 11, 12. The benchtop line starts from 3.67 mT/m, 3.2 ms and 250 cycles per metre, without field of view, pixel or number of samples; then «1.3 گام شبکه» cannot be checked. I had to work back: 10.2/1.3 = 7.8 per metre. Add one sentence with the three numbers from chapter 13.

**U8 (UNCLEAR)** p. 25. Now: «از دید تبدیل فوریه، این ضریب تصویر را نیم میدان دید در راستای y جابه‌جا می‌کند.» Problem: this is the reason for the *place* of the second head, and it is one clause. Proposed: «فاز نقطه‌ای در مکان y0، از هر سطر به سطر بعد به اندازه y0/FOV دور تغییر می‌کند. تغییر علامت یعنی نیم دور در هر سطر، و نیم دور متعلق به نقطه‌ای است که FOV/2 دورتر باشد. پس بازسازی این بخش را نیم میدان دید دورتر رسم می‌کند.»

**U9 (UNCLEAR)** p. 20 and p. 32. «۱۴ درصد» and «۲٫۶ برابر» have no route. The first follows from numbers already in the chapter: √⟨G²⟩/⟨G⟩ = 20.45/17.96 = 1.14. The second: √(64 × 2/23.9) × 1.14 = 2.6. Proposed p. 32: «زمان ثبت ۶۴ خوانش آرام ۱۲۸ میلی‌ثانیه است، یعنی ۵٫۴ برابر. ریشه آن ۲٫۳ است و نمونه‌برداری نابرابر، ۱۴ درصد به آن می‌افزاید: ۲٫۶ برابر.»

**U10 (UNCLEAR)** p. 33, flow. Alone it is understandable for *one* speed, but the opening asks why the vessel is dark. One speed gives a phase, not a dark vessel; the reason (different speeds inside a voxel) is only in the answers on p. 38. Proposed after «حدود ۷۷ درجه است»: «سرعت خون در وسط رگ بیشتر و کنار دیواره کمتر است. پس فاز درون یک وکسل پخش می‌شود و جمع بردارها کوچک می‌شود. به همین دلیل رگ تاریک است.» Also, before `A(0) − 2AΔ + A(2Δ)`: «برای هر پالس متقارن، M1 برابر سطح ضرب در زمان مرکز آن است. زمان را از مرکز پالس اول می‌سنجیم.»

**U11 (UNCLEAR)** p. 28. Table 15.5: 22 percent for EPI and 20 for spiral look equally bad, although the lesson is that they differ in kind; the number hides the idea, and Figure 15.11, which shows it, comes a page later. «101» is not explained. Self-test 3 asks for a property in the table which is not there (the 17 percent wider edge is only on p. 27). Proposed: figure before table; for 101: «برای پر کردن لبه دایره، π/2 × 64 یا ۱۰۱ خط لازم است»; self-test 3: «حذف آن‌ها چه اثری بر لبه تصویر دارد؟»

**U12 (UNCLEAR)** p. 24. Now: δk = γ̄Gτ with 30 mT/m. Problem: two lessons earlier, 80 percent of the line was on the ramps, where `G` is smaller. Is the shift smaller there? Proposed: «این مقدار برای بخش ثابت است. روی بالاروی و پایین‌روی، G و در نتیجه جابه‌جایی کمتر است.» The text should also say whether Figure 15.9 was made with a constant gradient.

**U13 (UNCLEAR)** p. 13, equation 15.2, and p. 27, «۳۴ درصد بالاتر». The first comes without a reason: «جمع بردارهایی که فازشان یکنواخت روی n دور پخش است، چنین است» and a pointer to the earlier chapter would do. The second cannot be reproduced from the lesson; say which duration and which limit were used.

### WISH

**S1 (WISH)** p. 21, direction factors. 1.0, 0.8, 0.7 are only listed. One clause on why front to back is worst, if the source gives it, would make the choice «چپ به راست» more than a table lookup.

**S2 (WISH)** p. 9. The words triangle and trapezoid come a page before the first drawing. A small sketch with `Gp`, `Gp/S` and the flat part beside the formulas would help more than a third number.

**S3 (WISH)** p. 30. The caption puts the edge of the head at 10 cm; p. 25 has it at 85 mm. Use one, or write «نزدیک لبه میدان دید».

**S4 (WISH)** p. 28, 29. Table columns run from right to left (line by line first), the figure from left to right. Same order in both, please. Pages 19 and 29 are more than half empty and separate the figures from their text.

**S5 (WISH)** p. 31. «اندازه‌گیری ۱۴ دستگاه», but the title in the reference list says 15 scanners. Please check the source.

## 4. Used before explained

`Gp/S` as the length of a side (p. 9); «گام شبکه» (p. 12); «خروجی» of the gradient (p. 21); `w` (p. 22, before its sentence); «تاری حلقه‌ای» (p. 28). «حالت عادی» in the bold question on p. 7 is explained only on p. 21: a half-sentence is enough, «حالت عادی، یعنی حدی که بدون نظارت پزشکی اضافی مجاز است».

## 5. Repetition, too thin, too dense

- Repetition: none that disturbs. The nerve line is derived twice (p. 22, 41); move the good version forward (U3).
- Too thin: why a longer reversal is worse (U2); why half a field of view (U8); the dark vessel (U10); usable (M4).
- Too dense: p. 25 (ghost, measurement, accuracy, causes); p. 27 (path length, acceleration, nerve, arms, density, noise, edge in one page); p. 31 (sound has seven numbers and no decision).
- Numbers hide the idea: p. 11 (rounding of ramps between me and "the ramp area counts"), p. 27, p. 31.

## 6. Where I would have stopped reading

p. 27. After the clear ghost lesson, seven results come with little reason. Hadi's question ("why does not everybody use spiral?") kept me going; the answer is on p. 28 and is good.

## 7. The ten changes that would help most

1. Correct the answer to the guess (W1).
2. Say why a longer reversal stimulates sooner (U2).
3. Settle the blip in the nerve calculation (U1).
4. Explain the blip during recording (M3).
5. Make "usable" the same at both ends (M4), and "one slice" instead of "the whole head" (M2).
6. Repair the 0.17 (M1).
7. Three missing steps of the trapezoid, with a sketch (U6, S2).
8. The reason for half a field of view (U8).
9. Why 36 is the fastest (U4) and the step to 15.7 (U3).
10. The dark vessel in the text, not in the answers (U10).

## 8. What worked

The ceiling argument (p. 10); the forgotten ramp that nobody notices (p. 12); the crusher figure; Figure 15.8; the measurement of the delay with two lines; the honest answer that "allowed" does not mean "feels nothing" (p. 21, 23).

## 9. Not checked

Sources and standard texts; the combination rule for two axes (U1); simulated values (0.99, 11 ns, 34 percent, the percentages of Table 15.5, 17 percent); the companion program; references to other chapters; whether chapter 13 gives the benchtop numbers of U7.
