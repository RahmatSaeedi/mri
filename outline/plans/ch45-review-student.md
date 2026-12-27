# Chapter 45, student review

Read: `_render/accept-ch45/p-p08` to `p-p47` (render of 12:38, 24 Dec), in order; "p." = printed page (image minus 1).
Guesses, self-tests, unfinished steps and exercises were done before the answer pages. Four figures were afterwards looked at again at 2x.

**Counts: WRONG 1, MISLEADING 3, UNCLEAR 9, WISH 5.**

## Findings

**W1 (WRONG)** p. 10, caption of Table 45.1. Now: «هر چهار در راستای کدگذاری فاز دیده می‌شوند.» Problem: the first row says that the constant error shows nothing.
Corrected: «چهار الگوی خطا در سطرها. خطای ثابت دیده نمی‌شود؛ سه الگوی دیگر در راستای کدگذاری فاز دیده می‌شوند.»

**M1 (MISLEADING)** p. 12, wrap-around. Now: «اگر f_mT_R از نصف بیشتر شود، شبح از لبه میدان دید بیرون می‌رود …». Problem: whether the ghost crosses the edge
depends also on where the vessel is. How I know: with T_R = 450 ms, f_mT_R = 0.45 is below one half, d = ±115.2 mm. The vessel is at y = −34 mm, so one ghost is at +81.2 and the
other at −149.2, outside ±128; it returns at +106.8 mm. The text gives no rule for this second step, and Table 45.3 lists only d, never a place.
Corrected, after the table: «این جدول فاصله را می‌دهد. برای پیدا کردن جای شبح، فاصله را به جای رگ بیفزایید. اگر حاصل بیرون از میدان دید افتاد، یک میدان دید کم یا زیاد کنید. مثلاً با
$T_R=450$ میلی‌ثانیه، $d=\pm115.2$ میلی‌متر است. رگ در $y=-34$ است، پس یک شبح در $+81.2$ می‌نشیند. دیگری باید در $-149.2$ باشد که بیرون از لبه $-128$ است؛ با افزودن ۲۵۶ در $+106.8$ دیده می‌شود.»
And replace the first sentence by: «اگر $f_mT_R$ از نصف بیشتر باشد، عدد صحیح نزدیک را از آن کم کنید:»

**M2 (MISLEADING for the puzzle)** The answer is printed before the experiment.
- p. 30: Nilufar supposes that a program takes A «هم» for an artifact, and in Table 45.7 the correct model contains A. That tells me A is real, two pages before the test.
- p. 32: Table 45.9 is headed «لکه و علت» with «A، واقعی / B، شبح / C، چربی» and is introduced «با همان علتی که در پایان درست درمی‌آید». The lesson says she writes three possible causes
  per spot, but the rivals' predictions are never shown. So the reader checks an answer instead of finding one.
Corrected for p. 30: take another part of the body for the erased object (the dark circle, for example) and recalculate the row and self-test 2.
Corrected for p. 32: a table of rivals, calculated from equations 45.2 and 45.4 (mm):

| لکه | اگر چنین باشد | راستاها عوض | T_R = 150 ms | 400 Hz/px |
|---|---|---|---|---|
| A | واقعی | (−95, 35) | (−95, 35) | (−95, 35) |
| A | چربی | (−86, 26) | (−95, 35) | (−88, 35) |
| B | واقعی | (−30, −3) | (−30, −3) | (−30, −3) |
| B | شبح رگ | (12, −34) | (−30, 4) | (−30, −3) |
| B | چربی | (−21, −12) | (−30, −3) | (−23, −3) |
| C | واقعی | (−65, 53) | (−65, 53) | (−65, 53) |
| C | چربی | (−56, 44) | (−65, 53) | (−58, 53) |

Text: «شبح رگ همیشه هم‌ستون رگ است، پس A و C شبح این رگ نیستند. پیش از دیدن شکل بعد، برای هر لکه یک ردیف انتخاب کنید.»

**M3 (MISLEADING)** p. 40, exercise 45.7. Two spots half a field of view away, «یکی بالا و یکی پایین». +FOV/2 and −FOV/2 are the same place after wrap-around, as the answer itself says («به هم می‌رسند»), so one vessel gives one spot.
Corrected: «تصویری یک لکه اضافه در فاصله نصف میدان دید از یک رگ دارد.»

**U1 (UNCLEAR; the first place where I could only believe)** p. 14: «شبح‌ها … هر ۳۲ میلی‌متر تکرار می‌شوند». The lesson before taught that a sinusoidal change makes exactly two ghosts. Why
many here? The answer is only in derivation 2 (p. 42), with Bessel functions, and the lesson does not refer to it.
Add: «در درس پیش خود سیگنال سینوسی تغییر می‌کرد و فقط دو شبح پیدا می‌شد. اینجا جابه‌جایی سینوسی است، ولی آنچه در سطر ضرب می‌شود $e^{-i2\pi k_yD\cos(2\pi f_mt)}$ است. این ضریب بسامدهای $2f_m$ و $3f_m$ هم دارد، پس شبح‌ها در ۳۲، ۶۴ و ۹۶ میلی‌متری می‌نشینند (اشتقاق ۲).»

**U2** p. 33, Fig. 45.11, top right. A second new spot is seen at the edge of the liver, left of the vessel. It has no label and no sentence; I took it for a fourth object. It is the other ghost: −30 − 42.2 = −72.
Add to the caption: «لکه بی‌نام سمت چپ رگ، در $(-72,-34)$، شبح دیگر همان رگ است.»

**U3** p. 33, the arms appear from nowhere, and p. 34 explains only where they land. Why were they not in the first image?
Add on p. 34: «در تصویر نخست x راستای خوانش بود و گیرنده بسامدهای بیرون از میدان دید را حذف می‌کرد. در راستای کدگذاری فاز چنین صافی‌ای نیست.»

**U4** p. 34, «آنچه دیده شد» speaks of three images, the figure has four. The synchronised one (bottom left) is the strongest evidence for B and is never used.
Add: «در تصویر چهارم هر سطر در یک لحظه از ضربان ثبت شد و لکه B ناپدید شد، ولی A و C ماندند.»

**U5** p. 17, 24, 27, 37: «اختلاف ۳۹ درصد», «۴۰ به ۱۵», Table 45.6. Percent of what, over which pixels? Never said; the same for «ناهمگنی روشنایی» (0.010, 0.014, 0.038) on p. 14.
Define once at first use, on p. 17 (the writer must fill in the program's definition).

**U6** p. 17, Fig. 45.6, top middle («چرخیده»). I see a tilted, almost clean head, not a damaged image; the text gives 21.5 percent, which seems to be mostly the tilt. Beside it the rotation looks harmless.
Add to the caption: «در تصویر چرخیده بیشترِ اختلاف از کج شدن سر است، چون مرکز فضای k پس از حرکت ثبت شده است؛ رگه‌ها ضعیف‌اند.» An enlarged part or a difference image would show more.

**U7** p. 27 and 29: du/dz. Until here the direction was y, and z is not introduced; the figure only says that readout is horizontal.
Add: «راستای خوانش در این صفحه z است.»

**U8** p. 21: the sentence directly under the self-test begins «پاسخ پرسش سوم این است که …». It takes the question away.
Corrected: «در این درس همه سطرها در یک فاصله زمانی پس از برانگیزش خود ثبت می‌شدند. اگر همه سطرها پس از یک برانگیزش ثبت شوند، این شرط دیگر برقرار نیست.»

**U9** p. 34 and 35: one cause, two names: «تاخوردگی» (list of seven causes) and «آلیاسینگ» (Table 45.11). Use one, with the other in brackets once.

**S1 (WISH)** p. 9, guess box: the answer for «فقط سطرهای زوج» is never given. Add: «چرخاندن سطرهای زوج به اندازه ۵۷ درجه یعنی ۲۸٫۵ درجه مشترک و ±۲۸٫۵ درجه یک در میان. بخش مشترک دیده نمی‌شود؛ بخش دوم شبحی با ضریب $\sin 28.5^\circ=0.48$ می‌سازد.»

**S2** p. 13, correction of odd and even lines: described, but I could not do it. Add: «مثلاً فاز سطر مرجع زوج $+20$ و فرد $-14$ درجه است. بخش مشترک ۳ درجه و $\alpha=17$ درجه است. شبح $\sin17^\circ=0.29$ است. سطرهای زوج را $-17$ و سطرهای فرد را $+17$ درجه بچرخانید؛ شبح از میان می‌رود.»

**S3** p. 24, equation 45.6: one pixel with numbers. Add: «مثلاً $u$ از پیکسلی به پیکسل بعد از ۴ به ۳٫۵ می‌رسد. پس $1+du/dy=0.5$ است. اگر روشنایی در جای جابه‌جاشده ۲ باشد، مقدار درست $2\times0.5=1$ است.»

**S4** p. 21, «پهنای تصویر یک نقطه 1.21 پیکسل»: width measured how? Three numbers hide one sentence: the blur matters only if T2* is shorter than the readout. Keep that and one number.

**S5** p. 23, 28, 33: figures alone on pages with much white, away from their text. On p. 28 and 33 I had to turn back to compare.

## The special questions

**1. Three spots.** At the opening I took B for a ghost at once: the caption says that the vessel pulsates, and B stands in its column with a twin below. A or C I could not decide. B with a reason: p. 12
(30.7 mm; −34 + 30.7 = −3.3). C suspected on p. 19, after the fat ring, but A could be fat just as well. A with a reason: only on p. 33. The clues are fair: the ring shows that fat is displaced and does not say which spot is fat.
The puzzle is spoiled not by the clues but by p. 30 and Table 45.9 (M2).

**2. Own repetition time.** 800 ms: 0.8 − 1 = −0.2, ±51.2 mm; places +17.2 and −85.2. This worked from the text. 450 ms needed a second wrap that the text does not teach (M1).

**3. Images before captions.**
- Seen without help: 45.1 (dark gap left, bright rim right), 45.3, 45.5 (all four), 45.8 top row, 45.9 both, 45.10, 45.12.
- Not seen, or not understood: 45.6 top middle (U6); 45.6 top left, where I saw a blurred head but nothing that says "two slices"; 45.8 bottom right and bottom middle, where I saw bright and dark dots and did not know they are the unrecoverable place, because the caption says only «سه تصویر پس از اصلاح»; 45.11 top right (U2).
- 45.11 top left and bottom right: the movement of B and C is seen only thanks to the dashed circles.

**4. Table from memory.**

| Cause | Look | Change that separates it |
|---|---|---|
| pulsating signal | copies of the part, phase direction, fixed distance | T_R, synchronisation |
| breathing | copies of edges | T_R, breath-hold |
| odd and even lines | copy at half the field of view | reference lines |
| irregular | smear in phase direction | repeat |
| fat | gap on one side, bright on the other, readout | bandwidth, fat suppression |
| field error, line by line | the same shift, unequal | bandwidth; fat suppression does not change it |
| field error, echo-planar | stretch and pile-up in phase direction | reverse the order of lines |
| spark | stripes over everything | repeat |
| foreign wave | thin line | no excitation, receiver frequency |
| fold-over | part on the other side | larger field of view |

I forgot the dark border (echo time), Gibbs, bSSFP bands and dephasing. The middle two have only a row in Table 45.11 and no lesson here.
Missing in Table 45.11 itself: blur in spiral readout; the two slice patterns of p. 26; displacement by gradient non-linearity (does not change with bandwidth); one step of motion, whose ripples in Fig. 45.6 look like Gibbs ringing (separated by a repeat).

**5. Lists and order.** Only listing: the second half of 45.9 («آنچه این محاسبه ندارد», five effects, eight numbers), «پیشگیری» in 45.4, «آنچه فاز و چرخاندن برنمی‌گرداند» in 45.5, «میان برش‌ها» in 45.8.
The order (from line to line, along the readout, added) helps: I rebuilt the table above from it. It is disturbed by 45.5 and 45.9, which are about correction, and by 45.7, which goes back to the first group; its opening sentence does say so.

**6. Corrections.** With numbers I can do: shift by a phase, bandwidth, gating time, T_R, choice of bandwidth (example 45.3). Formula but no worked pixel: equation 45.6 (S3), equation 45.7. Procedure without numbers: odd and even lines (S2), rotation. Only named: ordering of lines, saturation band, PROPELLER, navigator, camera, combining two directions, non-rigid motion, neural network.

**7. Missed least.** 45.12 (spiral); it is marked as supplementary, and Table 45.12 gives me nothing to do. Of the main lessons: the second half of 45.9. Also Table 45.4 (misplaced heart pulses) interrupts breathing.

## Lessons, one line each

| Lesson | What I understood | New ability? |
|---|---|---|
| 45.2 | only the change from line to line is seen | yes, shift from a phase step |
| 45.3 | period gives place, amplitude gives strength | yes; the eight lines on paper are the best page of the chapter |
| 45.4 | displacement repeats edges | partly (U1) |
| 45.5 | shift = phase, rotation = place, unexcited signal is lost | yes for shift |
| 45.6 | frequency error = shift along the readout | yes |
| 45.7 | the slow direction decides | yes; the guess box works very well |
| 45.8 | one bad sample = stripes, one frequency = line | yes |
| 45.9 | a noisy map can make the image worse | yes from Table 45.6; then a list |
| 45.10 | calculate the data again and compare | repeat only |
| 45.11 | choose the setting that separates the predictions | yes, but the choice was made for me (M2) |
| 45.12 | no slow direction, so blur | repeat only |

- Story: the opening question carries to 45.11. The thread is thin from 45.7 to 45.9, where the three spots are not mentioned.
- Too dense: p. 29 (second half of 45.9) and p. 18. Too thin: PROPELLER, combining two directions.
- I would have stopped reading on p. 29: five effects in a row, no figure, no question.
- Exercises: my results agreed with the answers (exercise 45.7 see M3; 45.8 is open and I did not work it out).

## Ten changes that help most
1. Table of rival causes instead of Table 45.9 (M2). 2. Do not use A in 45.10 (M2). 3. Place of a ghost with wrap at the edge (M1). 4. Why breathing gives many ghosts (U1). 5. Name the second ghost and use the fourth image (U2, U4).
6. Say what the percentages are of (U5). 7. One corrected pixel and one corrected pair of lines with numbers (S2, S3). 8. Shorten the second half of 45.9 to a small table: effect, does it change with bandwidth, size.
9. Caption of 45.6 and 45.8: say where to look and what is lost. 10. Four rows more in Table 45.11.

## Not checked
Sources, the program and its simulated numbers (difference percentages, Tables 45.4, 45.6, 45.7, 45.10, 45.12), agreement with other chapters (references print as `?@sec`), the language as such. The plan, the readability standard and the other reviews were not opened.
The pages were rendered again at 12:40 during the reading; all 47 files have the same sizes as the 12:38 set.
