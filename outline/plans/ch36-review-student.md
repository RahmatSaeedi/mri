# Chapter 36: student review

Read: `_render/accept-ch36/p-p08.png` to `p-p49.png`, in order, once. Page numbers are the printed ones (7 to 48).
**Counts: WRONG 1, MISLEADING 1, UNCLEAR 8, WISH 3.**

## 1. The story in six sentences

1. Hadi says 143 thousand does not fit into 16 thousand, so a 14-bit board fails at 3 T and is enough for the bench machine; Maryam accepts the result for the bench but not the reasoning.
2. A signal below one step is not lost, because noise at the input makes the average of many readings right; so the converter's noise is the limit, not its step.
3. The board has 14 bits on the box and 10.2 effective ones, but the image needs only a narrow band, and the filter throws away the rest of the converter's noise.
4. Gain must lift the coil noise above the converter noise and keep the largest echo below full scale; the space between the two limits is the "window".
5. The wave may be sampled below twice its frequency if an analog filter clears the other zones; then multiplication, averaging and decimation give the complex number of k-space, late by a known delay.
6. Bench: 17 dB window, enough. Human at 3 T: 4 dB with a good 14-bit chip, not with this board. Sphere at 3 T: no converter of the chapter with one gain.

**Does the opening question carry?** Yes, to p. 32. Sections 36.7 to 36.10 are held only by the chapter map, but p. 31 uses the 60 MHz input and the rate, so they pay back.
**Break in the story:** W1 (the first paragraph and Figure 36.6 disagree).

## 2. The eight questions, in my own words

1. **14 bits, one missing bit: understood.** Bench: the echo is only 2600 times the noise, and the filter leaves 1/3125 of the converter's noise. At 3 T the echo is 10 000 times (human) or 143 000 times (sphere), and the filter leaves only 1/250. One effective bit less makes the window 6 dB narrower. It costs almost nothing while the window is open (0.99 to 0.97) and half the SNR when it is far closed (0.33 to 0.17). Table 36.9 is the best table of the chapter.
2. **Gain before the converter: understood, but through decibels (U2).** Gain enlarges echo and coil noise together; the converter's noise stays, so its share falls. Too much gain clips the largest echo.
3. **Nominal and effective bits: understood.** Nominal bits count steps. Effective bits say which ideal converter would be as noisy.
4. **127.7 MHz at 100 million samples: understood.** 1.277 turns between samples look like 0.277. Figure 36.8 shows why the filter must come first: 72.3 and 172.3 give the same numbers.
5. **Complex exponential: half understood.** It stops one of two opposite rotations, and the average removes the other. Why *two channels* come out I had to supply myself (U1).
6. **Filter and leaving out samples: understood.** Less converter noise and fewer numbers. Without averaging first, the noise of 625 bands falls on the image.
7. **Jitter: understood.** Time error times slope: 60 times worse at 3 T. It scales with the signal, so it hardly touches weak echoes. "Much smaller than the coil noise" (p. 24) I could only believe; no number is given.
8. **Overload and gain setting: mostly understood.** The centre is recorded too small, and the whole image changes. The bright background needs one more step (U4). The prescan without phase encoding finds the largest echo: clear.

**One number from loop to pixel, new values** (-50 dBm, 50 kHz, gain 50 dB): 1.0 mV, then 0.32 V, then 2590 steps, then a complex number of size 2590. There I stopped: the chapter never goes from this number to a pixel (H1).

## 3. Lesson by lesson

| Lesson | Idea as I understood it | First stop or re-read | New, or repetition? |
|---|---|---|---|
| 36.2 | Echo and noise in volts and steps | p. 9, bench signal of -61.4 dBm; Table 36.1 (U6) | New |
| 36.3 | Noise carries what is smaller than a step | none; the count of 300 in 1000 is excellent | New |
| 36.4 | Effective bits and process gain | p. 13, 100 instead of 125 million (U3) | New |
| 36.5 | Gain has a lower and an upper limit | p. 15, chain of signs in G_min (U2) | New, with the formula in hand |
| 36.6 | Few lines are large: second gain | p. 19, bright background (U4) | New |
| 36.7 | Zones and the analog filter | none | New (80 and 50 million) |
| 36.8 | Jitter; one oscillator | p. 24, "one full turn" (M1) | New |
| 36.9 | Multiply, average, leave out | p. 26, CIC paragraph | Four samples: new. CIC: repetition only |
| 36.10 | Filters delay, known in advance | none | New |
| 36.11 | The answer | p. 32, Figure 36.13 (U5) | New |
| 36.12 to 36.14 | Mixer; tests; many channels | p. 37, product list | 36.13 is very usable; 36.14 is a list |

Self-tests, "your step" and exercises were done before the answers. All agreed, except that in 36.13 no. 2 I named only one source, exercise 9 I did not work through, and exercise 10 I could do only with an assumed noise figure (H2).

**First place where I could only believe:** p. 9, «با اصل تقابل و میدان سیم‌پیچ … −61.4 dBm». The data are on p. 44, but nothing points there.
**Figures before their words:** no real case. Figure 36.10 shows «قرینه», which the text calls «چرخش مخالف»; the caption explains it.
**Too dense:** p. 26 (NCO, running sum, CIC, response, overflow on one page); p. 37. **Too thin:** the two channels (p. 25); from k-space number to pixel.
**Where I would have stopped:** p. 26, at the paragraph «میانگین ارزان». The four samples by hand just before it kept me going.

## 4. Findings

**W1 (WRONG)** p. 7 and p. 9 against Figure 36.6 (p. 18). Now, p. 7: «در لبه فضای k سیگنال از نوفه همان حلقه هم کوچک‌تر است»; p. 9: «نوفه باند تصویر فقط ۰٫۰۳ پله است. اکوهای لبه فضای k از این هم کوچک‌ترند.» Problem: in Figure 36.6 the curve of the echoes stays above the line of the coil noise up to line 128: -91 dB against -103 dB. How I know: read from the figure, and recalculated with the envelope 3/(kR)² of a 9 cm sphere and a field of view of 224 mm: -90.8 dB at line 128, that is 0.18 step against 0.03 step of noise; at the farthest corner in three directions still -100.4 dB. The echoes are smaller than one *step*, not smaller than the noise. Hadi's argument needs only the first. Corrected, ready to paste:
- p. 7: «در لبه فضای $k$ اکو حدود ۳۵ هزار بار کوچک‌تر از اکوی مرکز است، و جزئیات تصویر را همین اکوهای ضعیف می‌سازند.»
- p. 9: «نوفه باند تصویر فقط ۰٫۰۳ پله است. اکوهای لبه فضای $k$ هم از یک پله کوچک‌ترند: حدود ۰٫۲ پله.»

**M1 (MISLEADING)** p. 24. Now: «اگر گیرنده در هر سطر یک نمونه ۸ نانوثانیه‌ای زودتر یا دیرتر شروع کند، فاز در دستگاه رومیزی ۶ درجه و در ۳ تسلا یک دور کامل عوض می‌شود.» Problem: a full turn changes nothing, so I concluded that 3 T is safe, the opposite of what is meant. Also, the 3 T receiver of this chapter has samples of 10 ns, not 8 ns. How I know: 127.73 MHz × 8 ns = 1.022 turns, 8° left; × 10 ns = 1.277 turns, 100° left. Corrected: «اگر گیرنده در هر سطر یک نمونه زودتر یا دیرتر شروع کند، فاز عوض می‌شود. در دستگاه رومیزی، با نمونه‌های ۸ نانوثانیه‌ای، این تغییر ۶ درجه است. در گیرنده ۳ تسلا، با نمونه‌های ۱۰ نانوثانیه‌ای، موج ۱٫۲۸ دور می‌زند؛ دور کامل اثری ندارد، ولی ۱۰۰ درجه خطا باقی می‌ماند.»

**U1 (UNCLEAR)** p. 25 and 26. «هر دو کانال» appears on p. 26, but nobody has said that there are two. Problem: the main question "why two channels" is answered nowhere in the main lessons; the cosine and sine channels come only on p. 33, for the analog mixer. Add after the second four-sample example: «ضرب در $2e^{+i\omega t}$ در عمل دو ضرب است: یکی در $2\cos\omega t$ و یکی در $2\sin\omega t$. میانگین اولی بخش حقیقی و میانگین دومی بخش موهومی را می‌دهد. این دو عدد دو کانال گیرنده‌اند. یک کانال کافی نیست: در مثال دوم کانال کسینوس صفر است، هرچند موج همان دامنه را دارد.»

**U2 (UNCLEAR)** p. 15 and 16. This is where decibels hide the idea. In `-87.9 + 9.7 - (-129.7)` the thought "the converter's noise stays, the coil's noise grows" disappears among signs. Suggest a small table in steps before the formula (bench, board of the drawer; my numbers from the chapter's inputs):

| بهره (دسی‌بل) | بزرگ‌ترین اکو، دامنه (پله) | نوفه سیم‌پیچ در باند (پله) | نوفه مبدل در باند (پله) | نسبت سیگنال به نوفه باقی‌مانده |
|---|---|---|---|---|
| 40 | 220 | 0.06 | 0.07 | 0.63 |
| 60 | 2200 | 0.60 | 0.07 | 0.99 |
| 80 | 22000، بیرون از محدوده ۸۱۹۲ | 6.0 | 0.07 | اشباع |

Then: «نوفه مبدل در هر سه سطر یکی است. بهره فقط دو ستون پیش از آن را بزرگ می‌کند.» Two other places: p. 13, «۲۴ دسی‌بل» should also say «دامنه نوفه حدود ۱۶ برابر کوچک‌تر»; p. 31, «پنجره ۴ دسی‌بلی» should also say «بهره فقط ۱٫۷ برابر جای تغییر دارد».

**U3 (UNCLEAR)** p. 13. The board gives 125 million samples (p. 7), and here suddenly «با ۱۰۰ میلیون نمونه در ثانیه». The reason comes on p. 22. I looked back for an error of mine. Add: «برای ۳ تسلا نرخ ۱۰۰ میلیون را می‌گیریم؛ دلیل آن در بخش 36.7 می‌آید.»

**U4 (UNCLEAR)** p. 19. Now: «مقداری یکسان از همه پیکسل‌ها کم می‌شود. درون سر تاریک‌تر می‌شود و زمینه، که باید سیاه باشد، روشن می‌شود.» Problem: subtracting from black does not give bright; the step with the magnitude is missing. Corrected: «مقداری یکسان از همه پیکسل‌ها کم می‌شود. درون سر تاریک‌تر می‌شود. مقدار زمینه از صفر به عددی منفی می‌رسد و چون تصویر اندازه عدد را نشان می‌دهد، زمینه روشن می‌شود.»

**U5 (UNCLEAR)** p. 32, Figure 36.13. For the sphere the figure gives 25 + 2 = 27 dB, but p. 16 says at most 24.4 dB. I took it for an error. The reason is the 16-bit converter's larger input (2.8 V), which stands only in Table 36.13, p. 44. Add to the caption: «ورودی مبدل ۱۶ بیتی ۲٫۸ ولت است، نه ۲ ولت؛ پس بیشینه آن ۳ دسی‌بل بالاتر است و بیشترین بهره هم ۳ دسی‌بل بیشتر می‌شود.»

**U6 (UNCLEAR)** p. 9, Table 36.1. The echo is given as amplitude, the noise as rms. A reader who divides the two gets 202 thousand, not 143 thousand. Add below the table: «برای نسبت سیگنال به نوفه، دامنه را بر $\sqrt{2}$ تقسیم کنید: $759/\sqrt{2}/0.00375$ حدود ۱۴۳ هزار است.»

**U7 (UNCLEAR)** p. 10 to 12. The lesson averages a *constant* voltage. An echo swings 127 million times a second, so I asked: which thousand readings? The answer is the multiplication and averaging of 36.9, but neither place says so. Add at the end of «نوفه لازم از کجا می‌آید؟»: «اکو ولتاژ ثابت نیست. در بخش 36.9 نخست چرخش آن را با ضرب متوقف می‌کنیم و سپس میانگین می‌گیریم؛ آنگاه همین استدلال برای اکو هم درست است.»

**U8 (UNCLEAR)** p. 16, before equation 36.5. «دو رابطه را از هم کم می‌کنیم» skips the condition that makes an inequality. Corrected: «بهره مناسب فقط وقتی وجود دارد که $G_{\min} \le G_{\max}$ باشد. دو رابطه را در این نابرابری می‌گذاریم. بیشینه مبدل از دو طرف حذف می‌شود و این شرط می‌ماند:»

**H1 (WISH)** p. 31 or 39. Close the chain of 36.2 with one row per station for the bench echo: 0.27 mV at the coil, 0.27 V at the converter, 2200 steps, a complex number of size 2200 after the filters, and one sentence that a pixel is a sum over all such numbers (reference to the chapter on the Fourier transform). The title of 36.2 promises only "to the converter".

**H2 (WISH)** p. 41, exercise 10. The noise of the chain is not given, but the answer (43.0 to 57.0 dB) depends on it. Add: «عدد نوفه زنجیره را ۰٫۵ دسی‌بل بگیرید.» (My assumption of 0.5 dB gives the printed limits within 0.1 dB.)

**H3 (WISH)** p. 21, Figure 36.8. The filter curve reaches zero at 100 and 150 MHz; the filter of the text (two circuits with Q = 10) weakens these only by about 28 and 21 dB. Add to the caption: «شکل فیلتر طرح‌وار است.»

## 5. The ten changes that help most, in order

1. W1: edge echoes are smaller than a step, not smaller than the noise.
2. M1: one sample of start error at 3 T is 100°, not "a full turn".
3. U1: say why two channels come out.
4. U2: the table in steps before the gain formula.
5. U4: the magnitude step that makes the background bright.
6. U5: the larger input of the 16-bit converter in Figure 36.13.
7. U7: connect the constant voltage of 36.3 to the echo.
8. U3: announce the 100 million samples.
9. H1: carry the number to the pixel.
10. Split p. 26: first why average, then how to make it cheap; the overflow after that.

## 6. Not checked

Sources and citations, the companion program, the numbers taken over from Chapters 33 and 34, the simulated images of Figure 36.7, and the claim about jitter against coil noise (p. 24). Exercise 9 was only read. No plan, source or other review was opened.
