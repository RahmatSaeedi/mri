# Chapter 2: student review

Read once, in order, from the page images `_render/accept-ch02/p-p08.png` to `p-p47.png`. Page numbers below are the
**printed** ones (image number minus 1). I searched the text of the printed chapter 1 only to see whether a word had
been introduced there.

**Counts:** WRONG 1, MISLEADING 2, UNCLEAR 14, WISH 4.
**Tasks:** 30 of 30 self-test questions and «گام شما» right, worked before I saw the answers. Exercises 2.1 to 2.9 worked before the
answers, all right, but 2.8 and 2.9 need a relation the chapter never states (U1); I had it from outside. Exercises 2.10 to 2.14 I
opened together with their answers, so for them I only checked the printed answers (they hold; 2.14 on paper, not programmed). The same is
true of the guess on p. 19, whose answer is on the same page. Exercise 2.14 also needs U2.

## 1. The story in six sentences

1. Hadi's receiver gives two numbers, I and Q; one grows, the other shrinks, and the question is how far, and in which direction, the water frequency is from the reference.
2. The two numbers are one arrow of constant length, and dividing two readings gives the angle between them: 45° clockwise in 0.5 ms.
3. Turning by any angle is multiplication by e^{iφ}, and the sign of the exponent is the direction, which one channel alone cannot show.
4. The receiver looks from a turning frame, so only the difference of two frequencies is left: 250 Hz, water higher.
5. Whole turns are invisible, so the reading at 0.1 ms is needed to exclude −1750 and 2250 Hz.
6. The same arrows explain water and fat cancelling, the first idea of k-space and the jumps in a phase image; three optional lessons take them to circuits, fields and line shapes.

The story holds and the summary (p. 39) really answers p. 7. No contradiction in it. Two weak joints:
p. 10 to 12, where the reason given for division did not convince me (M2), and p. 25, where k-space arrives all at once (U7).

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening answered? | First stop | New or repeat? |
|---|---|---|---|---|
| 2.2 complex number | Two readings are one arrow with a length and an angle | Yes | p. 10 «درس پنجم»: I had to count which section that is | New: phase of −2+2i |
| 2.3 multiplication | Lengths multiply, angles add; division gives the turn | Yes | p. 11, step 2, read twice with the figure, then clear | New: 2+i to −1+2i |
| 2.4 Euler | Many tiny steps at right angles make a turn | Yes | p. 13, «n بار در 1+x/n ضرب کنید»: taken on trust | New: cos 3φ, z⁴ = −16 |
| 2.5 turning arrow | Sign of the exponent is the direction; I alone hides it | Yes, both are partly right | p. 16 «از نوک میدان آهنربا» | New: where M is after a quarter period |
| 2.6 rotating frame | Multiply by e^{+iωt} and only the difference is left | Yes | p. 22, «نامزد بعدی ۱۰ کیلوهرتز» | New: exercises 2.7 and 2.11 |
| 2.7 sums, beat | The length of a sum depends on the angles | Yes | p. 25, k-space | Beat: new. k-space: only repeat |
| 2.8 phase image | Phase of two images gives frequency at each point | Yes, the dish is not cracked | p. 26/27: figure before c is explained | New: largest range for 2 ms |
| 2.9 phasor | d/dt becomes times iω | Yes, 559 pF and 16 kHz | p. 30, the change of the capacitor's share | New: exercise 2.9, once I had f₀ |
| 2.10 analytic function | A derivative must be one turn and one scale for every direction | Yes | p. 34, powers of x+iy | Partly: Gz yes, the rest repeat |
| 2.11 residue | Only 1/z leaves something on a closed loop | Yes | p. 35, equation 2.30 | Line width: new. Residue theorem: repeat |

Best places, please keep: the paper turned by a quarter (p. 10), figure 2.4, figure 2.5, figure 2.6 with the guess before it,
the box «علامت مثبت، چارچوب ساعتگرد» (p. 21), the argument that equal arrows sum to zero (p. 24), and the check of whole turns (p. 22).

## 3. Lines I could not get from the line before

- p. 13: that n steps of 1+x/n give e^x (stated, no reason and no pointer).
- p. 25: 0.64 and 0.90 for half and quarter turn (no way to get them is shown).
- p. 30: «اندازه سهم خازن به همین مقدار کم می‌شود» (U4).
- p. 33 to 34: from B_x − iB_y being analytic to a sum of powers (x+iy)^n (U6).
- p. 35: equation 2.30 (U5).
- p. 36: equation 2.33, why nothing is left at infinity (U8).
- p. 37: «هر قطب ساده s₀ یک جمله e^{s₀t} می‌سازد» from one example.

## 4. Findings

### WRONG

**W1 (WRONG)** p. 22, table 2.3. Now, as printed: «1750-», «315+», «63+», «45-», «9-», «405-», «81-». Problem: the sign stands to the
right of the number in every signed cell. In the running text («-۱۷۵۰») it is on the left, so I first took the table's sign for a dash.
This table is the one that decides the answer. How I know: enlarged the image. Corrected: set the signed cells as mathematics,
ready to paste: `$-1750$`, `$+315$`, `$+63$`, `$-45$`, `$-9$`, `$-405$`, `$-81$`.

### MISLEADING

**M1 (MISLEADING)** p. 8 and p. 29 to 30. Page 8 teaches that engineers write j for the imaginary unit. On p. 29, in the
engineers' own lesson, «v = R j» uses j for the current while i is the imaginary unit. I read «v = L dj/dt» wrongly the first time; the explanation comes after the
three formulas. One page later Q, until now the second channel, becomes the quality factor without a word.
Corrected, to put before the three bullets: «در این درس j شدت جریان است، نه واحد موهومی؛ واحد موهومی همچنان i است.» And on p. 30 after Q = ω₀L/R:
«این Q ضریب کیفیت است و با کانال Q گیرنده فقط هم‌نام است.»

**M2 (MISLEADING)** p. 10 and p. 12. Now: «راه کوتاه‌تری هست: خود عددها را بر هم تقسیم کنیم» and «این حساب به هیچ جدول مثلثاتی نیاز نداشت».
Problem: by hand the division was longer than 8.2 − 53.1, and no trigonometry was needed only because the two parts came out equal. In exercise 2.7
I needed arctan again. Corrected for p. 12: «چون دو بخش برابر شدند، زاویه بدون ماشین حساب پیدا شد. در حالت کلی یک بار atan2 لازم است، نه دو بار.»
For p. 10: «ولی می‌توان با یک عمل، هم نسبت اندازه‌ها و هم زاویه چرخش را به دست آورد: تقسیم دو عدد.»

### UNCLEAR

**U1** p. 17, 28, 40. The relation between field and Larmor frequency is never stated, and γ̄ appears on p. 25 as a bare number without
a name. Exercise 2.9 («پروتون در ۳ تسلا») cannot be started without it, and 2.8 needs it too. Chapter 1 has γ̄ only
inside an exercise. To paste on p. 17 after f₀: «این بسامد با میدان متناسب است: f₀ = γ̄B₀. ضریب γ̄ برای پروتون ۴۲٫۵۷۷ مگاهرتز بر تسلاست.»

**U2** p. 21 to 22, then p. 38. Example 2.2 speaks of «دو موج مرجع» with 90° between them, but the lesson knew only one reference wave and
a multiplication by a complex number. How does a device multiply a voltage by 2e^{iωt}? To paste on p. 22: «ضرب در این عدد مختلط
در عمل دو ضرب حقیقی است: I از ضرب ولتاژ در 2cos ω_ref t به دست می‌آید و Q از ضرب آن در 2sin ω_ref t. این دو موج مرجع ۹۰ درجه با هم اختلاف فاز دارند.»

**U3** p. 22. «نامزد بعدی ۱۰ کیلوهرتز فاصله دارد، که معادل ۴ درجه تغییر دمای آهنرباست». Two unexplained jumps: why 10 kHz, and what temperature has to
do with it (the coefficient is only in table 2.5, p. 45). To paste: «بسامدهایی که هر دو خوانش را می‌دهند، ۱۰ کیلوهرتز از هم فاصله دارند، چون یک دور کامل در
۰٫۱ میلی‌ثانیه همین مقدار است. میدان این آهنربا با هر درجه گرم شدن حدود ۰٫۱۲ درصد کم می‌شود؛ پس ۱۰ کیلوهرتز یعنی حدود ۴ درجه.»

**U4** p. 30. Why the capacitor's share falls by the same amount is not shown, nor why the current is 1/√2. To paste: «مشتق 1/(ωC) نسبت به ω برابر
−1/(ω²C) است و در تشدید مقدار آن −L می‌شود.» and «در این نقطه |Z| = √2 R است، پس جریان بر √2 تقسیم می‌شود.»

**U5** p. 35, equation 2.30. One line is missing: «f dz = (u+iv)(dx+i dy) = (u dx − v dy) + i(v dx + u dy)». With it the two brackets follow from
Stokes in the plane; without it I could only believe them.

**U6** p. 33 to 34. That «دو قانون میدان» are the Cauchy–Riemann equations of B_x − iB_y is said, not shown; the minus sign looks arbitrary. To paste:
«با u = B_x و v = −B_y، معادله نخست همان صفر بودن دیورژانس و معادله دوم همان صفر بودن کرل است.» The step to powers (x+iy)^n needs at least
«هر تابع تحلیلی در نزدیکی یک نقطه بسط تیلور دارد.»

**U7** p. 25. The k-space part packs gradient field, γ̄, turns per metre, ρ(x), an integral of a complex function, the Fourier transform and
Δk into one page, with no figure. Exercise 2.10 can be done only by copying the pattern of the numbers. A row of arrows along x for k = 0 and
for one larger k would have carried it.

**U8** p. 36, equation 2.33. To paste before the result: «پادمشتق آن −e^{−(1/T₂+iω)t}/(1/T₂+iω) است؛ در بی‌نهایت اندازه نمایی صفر می‌شود و در t = 0 برابر ۱ است.»

**U9** p. 26 to 27, figure 2.8. At x = 0 the frequency difference is 0, but the phase is about 40°. The reason (c, the coil's own phase) comes only
on p. 28, and the time of the phase image is not given in the figure. Add to the caption: «فاز سیم‌پیچ نیز در نمودار میانی هست؛ برای همین فاز در وسط نمونه صفر نیست.»
and the time of that image.

**U10** p. 7, 16. «مغناطش» is used from the first page and is never explained; chapter 1 only mentions the word. One sentence is enough: «آب درون آهنربا خودش
آهنربای بسیار ضعیفی می‌شود؛ این بردار را مغناطش می‌نامیم.» The same for «پالس» (p. 21, 23), which is the start of all times in 2.7 and 2.8.

**U11** p. 16. «از نوک میدان آهنربا نگاه کنید»: I did not know where to stand. Suggested: «از سویی نگاه کنید که پیکان میدان آهنربا به سمت شما بیاید.»

**U12** p. 21. «میدان آهنربا از دید او ضعیف‌تر به نظر می‌رسد» is not prepared and not needed here. I stopped on it; delete it or leave only the pointer to chapter 11.

**U13** p. 23, box on the analytic signal. It speaks of removing negative frequencies of any signal before the reader knows that a signal is a sum of
frequencies. The last sentence (conjugate) lost me. It would fit better after chapter 4, or wholly in section 2.16.

**U14** p. 29. The laws of coil and capacitor are quoted as known. Chapter 1 has neither self-inductance nor capacitor. One line per part
(«ولتاژ سیم‌پیچ با آهنگ تغییر جریان متناسب است») would do.

### WISH

**H1** p. 25: show where 0.64 comes from, (1/π)|∫₀^π e^{iθ}dθ| = 2/π. It is the first real use of integrating arrows and prepares k-space and 2.11.
**H2** p. 37: «قطب‌ها و پایداری» is one paragraph for a whole subject. s is now s(k), s(t) and a variable. Shorten to the example and the pointer.
**H3** p. 10: «درس پنجم» → «بخش 2.6».
**H4** p. 7: Maryam and Niloofar (p. 26) speak without an introduction; I knew only Hadi and Zohre from chapter 1.

## 5. Repetition, too thin, too dense

- Repetition: little. The clockwise convention is repeated often, and that helped.
- Too thin: what the receiver does physically (U2), the Larmor relation (U1), poles and stability (H2).
- Too dense: p. 25 (k-space), p. 33 to 35 (Cauchy–Riemann, fields, mean value, Wirtinger and the start of residues in three pages).

## 6. Where I would have stopped

Not in 2.2 to 2.6; the question pulled me through. First danger: p. 25. In the optional lessons I would have stopped at p. 34 to 35,
because several results in a row are only announced. The promise on p. 7 that they can be skipped made this harmless.

## 7. The ten changes that would help most

1. Correct the signs in table 2.3 (W1).
2. State f₀ = γ̄B₀ and name γ̄ before it is needed (U1).
3. Say that the receiver makes two real multiplications, by cosine and sine (U2).
4. Warn about j and Q where their meaning changes (M1).
5. Explain the 10 kHz and the 4 degrees (U3).
6. Give k-space a figure and more room, or less content (U7).
7. Explain magnetization and pulse in one sentence each (U10).
8. Give the true reason for dividing (M2).
9. Explain the phase at the centre of figure 2.8 in its caption (U9).
10. Add the missing lines in 2.9 to 2.11 (U4, U5, U6, U8).

## Could not check

- Facts taken from outside: 434 Hz, T₂ of brain at 50 mT, the magnet's temperature coefficient.
- References to other chapters print as `?@sec-…`.
- Whether the preface introduces the people of the story. The Python program was only read, not run.
