# Chapter 4, student review

Read once from the print (`_render/accept-ch04/p-p08.png` to `p-p53.png`). Page numbers are the **printed** ones (image number minus 1).
I read no plan, standard, source, code or other review.

**Counts:** WRONG 1, MISLEADING 3, UNCLEAR 12, WISH 4.

**Verdict.** The question of the second line did carry me to the last main lesson (4.11), and I could solve it myself before the answer was
printed. The path has one hole in its story (M1), one place where two lessons seem to contradict each other (M2), and three passages I could
only believe, not follow: the reconstruction formula (p. 30), the "practical" half of the DFT lesson (p. 33) and most of 4.12.

## 1. The story in six sentences

1. Hadi keeps one number in five of a water signal and sees a second line at 180 Hz; keeping one in four moves it to −320 Hz, while water stays.
2. He suspects the switching power supply, because a wave with jumps has harmonics that fall only as 1/n, so the 21st reaches 2.12 MHz.
3. The second line is as narrow as the recording allows (6 Hz), while everything in the tube decays fast and is wide, so it is not from the tube.
4. Samples only know the sum of shifted copies of the spectrum, so a line at f also appears at f + m·f_s.
5. The two files give two rows of candidates with one common member, 2180 Hz, which agrees with 21 × 101.265 kHz, and switching the supply off removes the line.
6. The cure is a low-pass filter before throwing numbers away, and moving the supply further off.

Breaks: M1 (why not look at the original 5000 numbers?), U1 (0.2 s appears only on p. 24). The orange, the edge ringing and Maryam's pulse are
side stories; only the orange is announced as one («پیش از بازگشت به خط دوم», p. 34), and that sentence helped.

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening question answered? | First stop or re-read | Something new, or only repeat? |
|---|---|---|---|---|
| 4.2 series | A repeating wave is a sum of whole-number harmonics; jumps make them fall slowly | Yes, well | p. 11, «جزءبه‌جزء انتگرال بگیرید» with no line shown | New: exercise 4.2 solved |
| 4.3 transform | Turn the signal back at a trial frequency and add; a big sum means a match | Yes | p. 15, the √3 | New: self-test 3 solved |
| 4.4 rules | Short in time is wide in frequency; delay changes only phase | Yes | p. 18, «تصمیم مریم» | New: self-test 3 and exercise 4.3 solved |
| 4.5 convolution | A blurred picture is a sum of shifted spots; its transform is a product | Yes | p. 21, "the converse is also true" | New: self-test 3 solved |
| 4.6 record length | Seeing two lines needs time, not more samples | Yes | p. 23, Figure 4.7, middle panel | New, but M2 later shook it |
| 4.7 Gibbs | Cutting the data makes a 9 % overshoot that more data moves but does not lower | Yes | p. 25, "image at x is the area of h from −∞ to x" | New: exercise 4.6 solved |
| 4.8 sampling | Samples know only the sum of the copies | Yes | p. 30, step 1 of the reconstruction | First half new; formula 4.23 only repeat |
| 4.9 DFT | Step is 1/T, span is f_s, second half is negative | Yes, on the first page | p. 33, circular convolution | New: self-test 3 solved |
| 4.10 FOV | The same copies, now of the picture | Yes | none | New: all three solved |
| 4.11 aliasing | Compare two rates, find the common candidate, filter first | Yes, fully | p. 38, «۱۱ درصد» | New: self-test 3 solved |
| 4.12 extra | Harmonics are perpendicular unit vectors; a pure tone needs a delta | Yes, at the end | p. 41, «کامل» and «فضای هیلبرت» | Repeat only |

## 3. Guesses, self-tests and exercises, tried first

- **Guesses.** 4.2: I said "no, because of the jump": half right, and the text treats that fairly. 4.4: I said "wider"; the figure shows wider *and*
  weaker, so the choices are not exclusive (U12). 4.6: I guessed duration, and about 140 ms from 1/7.2. Good question.
- **Self-tests.** Right on all but one. Failed: **4.8 no. 3** (which way to move the reference). I found 250 Hz but chose "raise". The reversed axis
  is stated on pp. 8 and 14, but no lesson lets me practise *changing the reference* before this question.
- **"Your step" in example 4.2.** Right (0.151 and 0.115 ms).
- **Exercises.** Solved: 1, 2, 3, 5, 6, 7, 8, 9, 14 (by reasoning). Partly: 4 (symmetry yes; "estimate a slowly varying phase from the centre" could
  not be found from the text), 10 (36 % yes; the reason for Hann only as a guess), 12 (sawtooth yes, not run), 13 (two rates yes; I did not think of
  switching off the pulse). Failed: 11. Nothing in the chapter speaks of timing error; I got it only after reading "phase error in turns is f·σ_t".

## 4. Findings

### WRONG

**W1 (WRONG)** p. 43, example 4.2. Now: «انتگرال مستقیم چهار تکه دارد.» Problem: I drew the pulse and found three pieces: rise, flat, fall. I lost time
looking for the fourth. How I know: 0.2 ms up, 1 ms flat, 0.2 ms down, zero elsewhere. Corrected, ready to paste: «انتگرال مستقیم سه تکه دارد.»

### MISLEADING

**M1 (MISLEADING)** pp. 7 and 37. Now: «گیرنده در هر ثانیه ۵۰۰۰ عدد مختلط می‌دهد» and later «تنها عضو مشترک ۲۱۸۰ هرتز است». Problem: the receiver's own
stream covers ±2500 Hz, so the line stands at its true place, 2180 Hz, in the spectrum of the numbers Hadi threw away. From p. 37 on I kept asking why
nobody plots them. The detective work then looks unnecessary. Either say that the originals were not kept, or let Hadi make that plot as the final
check. Ready to paste after «تنها عضو مشترک **۲۱۸۰ هرتز** است»: «هادی عددهای کنارگذاشته را نگه نداشته است؛ اگر داشت، طیف همه ۵۰۰۰ عدد خط را مستقیم در ۲۱۸۰ هرتز نشان می‌داد.»

**M2 (MISLEADING)** p. 23 against p. 27. Now, p. 23: «نخستین صفر هر خط روی مرکز خط دیگر است و دو خط جدا هستند»; p. 27, for the same distance (one
pixel, first zero on the other centre): «پس یک لکه می‌بینید، نه دو نقطه». Problem: the same sinc and the same spacing give "separate" in one lesson and
"one blob" in the next. I thought I had misunderstood one of them. The reason, the phase factor e^{−iπfT} of a record that starts at zero, is never
said; p. 23 only hints that phase shifts the limit «اندکی», but here it decides the result. Ready to paste on p. 27 after «نه دو نقطه»: «در شکل 4.7 همین
فاصله کافی بود، چون ثبت از لحظه صفر آغاز می‌شد و دو سینک در وسط با فاز مخالف جمع می‌شدند. در اینجا داده در دو سوی k = 0 است و دو سینک هم‌فازند.»

**M3 (MISLEADING)** p. 23, Figure 4.7, middle panel. The peaks stand near ±5 Hz, but the dotted true positions are ±3.6 Hz. Problem: the text says only that
the lines are separate, so I would read a distance of 10 Hz instead of 7.2. How I know: visible in the figure; my own sum of the two cut signals gives
±4.96 Hz. Ready to paste: «در ۱۳۸ میلی‌ثانیه دو خط جدا دیده می‌شوند، ولی قله‌ها هنوز از جای درست دورند؛ برای خواندن فاصله، ثبت بلندتری لازم است.» The same caution
belongs in example 4.1 (p. 42): with its numbers my sum puts the peaks 5.2 Hz apart, not 4.

### UNCLEAR

**U1** p. 24. «ثبت ۰٫۲ ثانیه بود» is the first mention of the length of Hadi's record, and the main clue rests on it. Give it on p. 7.

**U2** p. 7. The vertical axis is «اندازه طیف (ms)». A size in milliseconds stopped me on the first page; the reason comes on p. 14. One clause in the caption
would do: «دلیل یکای میلی‌ثانیه در بخش 4.3 می‌آید».

**U3** p. 30, reconstruction, step 1. «معادله 4.21 به صورت یک سری فوریه در f با دوره f_s نوشته می‌شود و ضریب‌های آن از معادله 4.20 همان نمونه‌هاست». I could not get this
from the lines before: it swaps the roles of time and frequency, flips the sign of the exponent and produces Δt, all in one sentence. Show c_n written
out once, or give 4.23 as a result and move the derivation to 4.17.

**U4** p. 38. «این فیلتر نوسان ۲۱۸۰ هرتز را فقط به ۱۱ درصد می‌رساند». With the chapter's own tool, sinc(fT) with T = 1 ms, I get 8 %. The 11 % is the average of five
separate numbers, not of a continuous interval (I checked both: 0.109 and 0.078). Ready to paste: «(میانگین پنج عدد جدا، نه میانگین پیوسته بخش 4.5 که ۸ درصد می‌دهد)».

**U5** p. 39. «دامنه نوفه هر عدد هم به ۰٫۴۴ مقدار بدون فیلتر می‌رسد» and the 1 % and 1/100000 figures arrive with no reason. I could only believe them. Say why noise falls (one
fifth of the band remains, and √(1/5) ≈ 0.45) or leave the noise figure out.

**U6** p. 15. «پهنای اندازه همین خط √3 برابر». Not derived, yet needed for the 74 Hz on p. 24. One line would do: |S| falls to half where 1 + (2πfT₂)² = 4.

**U7** p. 11. The rule for the derivative needs integration by parts, but only the result is given; the boundary term, which is the reason for «اگر موج پیوسته باشد», is not
mentioned. So I did not see why a jump breaks the rule.

**U8** p. 25. «تصویر در نقطه x، سطح زیر h از ∞− تا x است» and the ½ in 4.18. I needed the substitution in 4.12 and the fact that the total area of h is 1. That fact stands
only on p. 48. Bring it here: «سطح کل زیر h برابر ۱ است و نیمی از آن در هر سوی صفر».

**U9** p. 33, circular convolution. «نمونه شماره N همان نمونه شماره ۰ است» is stated, not shown, and has no figure and no use in the chapter. I could not redo it
with Table 4.2 without guessing.

**U10** p. 18, «تصمیم مریم». Gradient, edges of the sample, turning angle and pulse amplitude come together in five lines, with sinc(0.25) used for two pulses. I had
to read it three times. The numbers hide the idea: the pulse must be equally strong for all frequencies in the sample.

**U11** pp. 41–42. «کامل», «فضای هیلبرت», «یکانی», «ناهمبسته» and «واریانس» fall within one page. The last two belong to chapter 6, which I have not read. The white-noise passage was
closed to me.

**U12** p. 16, guess box. "Four times wider" and "only weaker" can both seem true, since the figure shows both effects. Ask for two things: «پهنای طیف چه می‌شود و ارتفاع آن چه می‌شود؟»

### WISH

**S1** p. 8. Say here that some lessons leave Hadi's line for a while. In 4.4, 4.5 and 4.7 I did not know whether I was still on the way to the answer.

**S2** p. 28. «این رابطه مهم‌ترین نتیجه فصل است» comes before any picture or number. Put one line first: 180 and 1180 Hz give the same numbers at 1000 samples per second. Figure 4.12
(p. 37) shows exactly this, eight pages too late for me.

**S3** p. 31, before self-test 3. One worked line on what moving the reference does to the axis; this is the only self-test I failed.

**S4** p. 26. Four windows with three columns: I used only two rows (none, Hann). Hamming and Blackman could go to chapter 44.

## 5. Words used before they are explained

- «اندازه طیف (ms)», p. 7, explained p. 14.
- «زاویه چرخش» and gradient during a pulse, p. 18: only a pointer to chapter 14.
- «دسی‌بل», in Table 4.3 on p. 26; explained on the next page, only by two examples.
- «نوفه», p. 21, used as known; noise in all frequencies, p. 38.
- «ناهمبسته» and «واریانس», p. 42.
- «انحراف معیار», p. 48.

## 6. Where numbers hide the idea

- p. 18, Maryam's decision (U10).
- p. 33, 256⁴ and 5.2 × 10⁵: the ratio 8200 alone is enough.
- p. 39, five performance figures of the filter in three lines; "passes the water, removes the line" is what matters.
- p. 27, 1.27, 1, 0.60 and 0.79 for two points: a small figure would say it at once.

Numbers that helped: the six pixels on p. 19, (1, i, −1, −i) on p. 31, and the two rows of candidates on pp. 37–38.

## 7. Motivation

- **High:** the opening, Figure 4.4 (the best picture of the chapter), the clue on p. 24, the orange, and pp. 37–39.
- **Low:** p. 30 (reconstruction), then p. 33. I would have stopped at p. 33: three topics in a row (leakage, circular convolution, counting multiplications)
  that Hadi does not need. The orange brought me back.
- **4.12:** I would have left after Table 4.5. It is honestly marked as extra, so this is no harm.

## 8. What could be shortened or left out

1. Circular convolution (p. 33): move to chapter 44, or cut to the zero-filling advice.
2. The multiplication count (p. 33): two sentences.
3. White noise (p. 42): move to chapter 6.
4. Hamming and Blackman (p. 26), and the sentence on far side lobes (p. 27).
5. The reconstruction derivation (p. 30): to 4.17; keep the formula and its meaning.
6. «در برنامه فصل … تا شش رقم درست بود» (p. 30): it says nothing to a learner.

Repetition: the 1.2/T width and "zero filling does not separate lines" each return several times, but at useful places. I would keep them.

## 9. The ten changes that would help most, in order

1. Close the hole with the original 5000 numbers (M1).
2. Resolve "separate" against "one blob" at the same spacing (M2).
3. Rework or move the reconstruction step on p. 30 (U3).
4. Lighten p. 33 (section 8, items 1 and 2).
5. Give the record length, 0.2 s, on p. 7 (U1).
6. Say that the peaks in Figure 4.7 are displaced (M3).
7. Put the numeric example of two equal sample sets before equation 4.21 (S2).
8. Explain 11 % against 8 % (U4), and the 0.44 (U5).
9. Rewrite «تصمیم مریم» around its idea (U10).
10. Correct "four pieces" (W1), and add the total area of h on p. 25 (U8).

## 10. What I could not check

- Whether chapters 1 to 3 teach integration by parts, Cauchy–Schwarz and unitary matrices as this chapter assumes; I judged from the reader's level only.
- The window table, the filter figures on p. 39 (except the five-number average) and all sources.
- The simulation exercises 4.12 and 4.14: reasoned, not run.
- My own calculations were small: two cut signals (Figure 4.7, example 4.1, self-test 4.6 no. 3) and the five-number average.
