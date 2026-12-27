# Chapter 35, review: student

Read: `_render/accept-ch35/p-p08.png` to `p-p44.png` (build of 24 Dec, 10:54), once, in order. Page numbers below are the PRINTED ones
(image number minus 1). Not read: plan, ledger, sources, other reviews. The chapter source was only searched for the numbers of W1 and U1, after the reading.

**Counts: WRONG 1, MISLEADING 4, UNCLEAR 8, WISH 4.**

## Findings

**W1 (WRONG)** p. 31 (table 35.12), p. 32, p. 35. Now: «دو درگاه 12 کیلوواتی» and, in the same column, «0.5 میلی‌وات، محاسبه با قطعه آرمانی»; p. 32
«دو خط ربع‌موج و دو دیود روشن ۶ کیلووات را به نیم میلی‌وات می‌رسانند».
Problem: the amplifier was doubled, the switch was not recalculated. The final sheet joins the new power to the protection of the old one. In the body for
which the 24 kW was chosen, each port really carries 11.7 kW.
How I know: the chapter's own steps with 12 kW: 1095 V, 21.9 A in the first diode, 18.8 V, then 0.32 V, 1.0 mW. Charge per half period 55 nC (ratio 18, not 26); diode heat
at the peak 72 W, not 36 W. The design survives, but the reader must be told.
Corrected, table: «1 میلی‌وات با ۱۲ کیلووات در هر درگاه، محاسبه با قطعه آرمانی». Corrected, p. 32:
«پرسش دوم هم پاسخ خود را گرفت، ولی کلید را باید با توان تازه دوباره حساب کنیم. با ۱۲ کیلووات در هر درگاه، جریان دیود اول از ۱۵٫۵ به ۲۲ آمپر می‌رسد. بار ذخیره‌شده هنوز ۱۸ برابر باری است که موج در نیم دوره جابه‌جا می‌کند، و توان روی پیش‌تقویت‌کننده در محاسبه ۱ میلی‌وات است، نه نیم میلی‌وات. هر دو هنوز پذیرفتنی‌اند.»
The summary on p. 35 needs the same change: «پالس ۱۲ کیلوواتی هر درگاه را، در محاسبه، به ۱ میلی‌وات می‌رسانند».

**M1 (MISLEADING)** p. 11, the paragraph under figure 35.3, and p. 31. Now: 71 dB is ideal, real switches gave 19 to 24 dB, improved ones 39 to 46 dB, «باید اندازه‌گیری شود».
Problem: the isolation that is NEEDED is never stated in the lesson, so I did not see that every measured value quoted there is too small for this design. The opening
question "what protects the preamplifier" is answered only by an ideal calculation. The needed value appears first in the answer to exercise 9 (p. 37), for another machine.
How I know: 10·log10(5970/0.0794) = 48.8 dB; with 12 kW 51.8 dB.
Corrected, add after the citation: «این طرح چقدر لازم دارد؟ از ۵۹۷۰ وات تا ۷۹ میلی‌وات ۴۹ دسی‌بل است، و با ۱۲ کیلووات در هر درگاه ۵۲ دسی‌بل. پس ۷۱ دسی‌بل محاسبه حاشیه دارد، ولی هیچ یک از این عددهای اندازه‌گیری‌شده به‌تنهایی کافی نیست.»
Add a row to table 35.12: «جداسازی لازم هنگام پالس | ۵۲ دسی‌بل، باید اندازه‌گیری شود». (The expert should check whether the published values are for one stage or a whole switch.)

**M2 (MISLEADING)** p. 22, start of 35.8. Now: «قله پالس درست ۱۲٫۰۷ میکروتسلا باشد … تقویت‌کننده در این نقطه در همان ۲۰۹۰ وات هر ترانزیستور کار می‌کند».
Problem: until here six modules per 12 kW gave 15 µT. The slice pulse then needs 7.7 kW, not the full power. Three pages later (p. 25) the same pulse takes 675 W per module. I went back twice.
How I know: table 35.11, 0.154 row: 7.7 kW for 12.07 µT; 12.1 kW only in the 0.123 row.
Corrected: «برای اینکه اثر را در بدترین حالت ببینیم، فرض می‌کنیم تقویت‌کننده کوچک انتخاب شده است: قله پالس برش همه توان آن را می‌خواهد، یعنی ۲۰۹۰ وات از هر ترانزیستور.»

**M3 (MISLEADING)** pp. 16 and 17 against pp. 19 and 29: order after the pulse. The list puts the diodes second and the amplifier fourth, and p. 17 says «اگر خاموش شدن تقویت‌کننده کند باشد و پس از آن‌ها بیاید».
Page 19 gives «تقویت‌کننده خاموش، دیودها خاموش», and p. 29 calls the other order a mistake.
Problem: two opposite orders; the first is the dangerous one, and it is the one that is numbered.
How I know: compared the pages. The totals survive: 25 + 9.7 = 35 µs, 0.8 + 9.7 = 10.5 µs.
Corrected list: «۱. پالس تمام می‌شود و تقویت‌کننده خاموش می‌شود: ۰٫۸ میکروثانیه در یک محصول، حداکثر ۲۵ میکروثانیه در یک طرح قدیمی‌تر. ۲. در همین فاصله نوسان سیم‌پیچ از حد ۷۹ میلی‌وات پایین‌تر می‌رود: ۰٫۸ میکروثانیه با بیمار، ۲٫۰ میکروثانیه با سیم‌پیچ خالی. ۳. فقط پس از این دو، بار دیودها بیرون کشیده می‌شود: ۹٫۷ میکروثانیه. ۴. نوسان سیم‌پیچ تا این لحظه به زیر نوفه رسیده است.»
Then: «مجموع، با تقویت‌کننده سریع حدود ۱۱ و با تقویت‌کننده کند حدود ۳۵ میکروثانیه است.» (36 also occurs on pp. 17, 31, 35.)

**M4 (MISLEADING)** p. 24. Now: «حدود یک‌هشتم آنچه درون برش هست از بیرون آن می‌آید».
Problem: says that part of the inside comes from outside. The table gives outside divided by inside.
How I know: table 35.8, second row, 12 to 13 percent.
Corrected: «مجموع مغناطش بیرون برش حدود یک‌هشتم مجموع مغناطش درون آن است. این سهم از بافتی می‌آید که نباید در این برش دیده شود، و مغناطش برش‌های همسایه را هم مصرف می‌کند.»

**U1 (UNCLEAR)** p. 8 and table 35.3 (p. 16). «درگاه سیم‌پیچ … ۵۹۷۰ وات می‌گیرد», but the coil row has 66.8 dBm = 4.8 kW. The 1 dB of cable is the difference, explained only on p. 39.
Corrected, p. 8: «برای هر درگاه ۵۹۷۰ وات از تقویت‌کننده بیرون می‌آید. کلید را با همین عدد حساب می‌کنیم؛ پس از ۱ دسی‌بل اتلاف کابل، ۴٫۸ کیلووات به خود سیم‌پیچ می‌رسد.»

**U2 (UNCLEAR)** p. 9, equation 35.1: **the first place where I could only believe.** The wave story gives "large voltage, no current" at the coil end, but not I₂ = V₁/Z₀, on which all four numbered steps rest. The proof is on p. 38 and nothing points to it.
Corrected, before the equation: «در سر سیم‌پیچ دو ولتاژ هم‌جهت‌اند، پس $V_1=2V^+$. در سر دیود دو جریان هم‌جهت‌اند، پس $I_2=2V^+/Z_0$. یعنی $I_2=V_1/Z_0$. برای هر بار دیگر، اثبات در بخش ۳۵٫۱۷ است.»

**U3 (UNCLEAR)** p. 13, equation 35.3 falls from the sky, also proved on p. 38 without a pointer.
Corrected, before it: «بار هم با جریان وارونه بیرون می‌رود و هم خودبه‌خود با ثابت زمانی $\tau$ کم می‌شود. از این دو با هم به دست می‌آید (اشتقاق در بخش ۳۵٫۱۷):»

**U4 (UNCLEAR)** pp. 21, 25, 26: twelve modules and «تقویت‌کننده ۲۴ کیلوواتی» are used before section 35.11 (p. 30) finds them. This gives away the main result and contradicts the six modules of p. 21, where "per port" is not said.
Corrected, p. 25: «در درس ۳۵٫۱۱ خواهیم دید که طرح نهایی به جای شش ماژول دوازده ماژول دارد، شش ماژول برای هر درگاه؛ گرما را با همان حساب می‌کنیم.» Better: move section 35.9 numbers that need 24 kW behind 35.11.

**U5 (UNCLEAR)** p. 28 and figure 35.11: from |Γ| ± δ I get 0.69 to 0.89 for the open coil and at most 0.44 for the empty one; the page prints 0.64, 0.97, 0.46. The exact formula is on p. 39, without a pointer.
Corrected: «وقتی بازتاب بزرگ است، کمی از موج برگشت هم به درگاه موج رفت نشت می‌کند و بازه پهن‌تر می‌شود: از $(|\Gamma|-\delta)/(1+\delta|\Gamma|)$ تا $(|\Gamma|+\delta)/(1-\delta|\Gamma|)$. برای ۰٫۷۹ این بازه ۰٫۶۴ تا ۰٫۹۷ است.»

**U6 (UNCLEAR)** p. 30: three more things "make this side heavier" (2 dB cable, falling gain, a dead module), then 24 kW is chosen, only 0.6 kW above 23.4. I expected them to be included; they are not. With a 2 dB cable the largest body needs 29.5 kW.
Corrected, after the bold result: «این ذخیره فقط خطای عدد سیم‌پیچ را می‌پوشاند. اگر کابل ۲ دسی‌بل اتلاف داشته باشد یا یک ماژول خراب شود، در بزرگ‌ترین بدن به ۱۵ میکروتسلا نمی‌رسیم.»

**U7 (UNCLEAR)** p. 19: «۱ درصد» becomes «۱۷ دسی‌بل» with no step; it is found only in the answer on p. 36.
Corrected: «نسبت سیگنال به نوفه با جذر توان نوفه کم می‌شود؛ پس ۱ درصد کاهش یعنی ۲ درصد توان نوفه بیشتر، و $10\log_{10}0.02\approx-17$ دسی‌بل.»

**U8 (UNCLEAR)** pp. 18 and 19: "isolation" was coil to preamplifier during the pulse (71 dB); now it is amplifier to receiver during reception (40, 37, 111 dB). I first asked why 71 had become 40.
Corrected, p. 18: «این جداسازی دیگری است: از تقویت‌کننده تا گیرنده، هنگام دریافت که دیودها خاموش‌اند. فرض کنید ۴۰ دسی‌بل باشد.»

**H1 (WISH)** p. 17, figure 35.6: a logarithmic axis has no zero, so bars that start "at the end of the pulse" start at 0.3 µs and lengths cannot be compared; the 25 µs bar is not placed so that the total can be read. Two linear strips (0 to 40 µs for 3 T, 0 to 140 µs for the bench) would show both the order and the longest part.

**H2 (WISH)** p. 14: the guess on the series diodes is answered directly under its box, on the same page; the eye falls on it. Same on p. 18. Move figure 35.5 between question and answer.

**H3 (WISH)** p. 12: say where the charge goes. «بار در نیمه وارونه از دیود بیرون نمی‌رود مگر ۴ درصد آن، و لایه میانی پر از حامل می‌ماند؛ لایه پر رساناست، در هر دو جهت.»

**H4 (WISH)** p. 14, p. 24: «مجموع مغناطش عرضی دورتر از ۴ میلی‌متر، نسبت به درون آن» is the key measure of two lessons and is never introduced. Give it once as a named quantity: «سهم بیرون برش: مجموع مغناطش عرضی دورتر از ۴ میلی‌متر از مرکز، تقسیم بر مجموع آن در فاصله کمتر از ۴ میلی‌متر.»

## The four questions

**Two opening questions.** I kept both to the end of 35.6. From 35.7 to 35.10 (nine pages) only the kilowatts live; the receiver returns as one short paragraph on p. 32. The kilowatts are answered where the map promises, p. 30, clearly.
The protection is explained in 35.2 to 35.6, but closed on p. 32 with the old power (W1) and without the needed isolation (M1). The opening does carry me to the last main lesson, 35.11.

**In my own words, after two lessons.**
- Quarter wave. I said: "The diode forces the voltage to zero, so the wave comes back upside down. There and back is half a wavelength, which turns it over again. At the coil it adds to the voltage and its current cancels the outgoing current. Voltage without current is an open circuit." Missing: why the current at the diode is V₁/Z₀ (U2), and why Z₁ = Z₀²/Z₂ holds for a load that is not a short.
- Diode. I said: "The direct current fills the thick middle layer with 1000 nC. In one half period the wave moves only 38 nC, 4 percent, so the layer never empties. Charge counts, not current." Missing: why a filled layer conducts in both directions (H3), and that at 2.1 MHz the same current would need more charge than there is (I had read it but forgot to say it).

**Dead time, from memory.** Coil ringing, removing the diode charge, switching the amplifier off. Longest at 3 T: I said "diode", 9.7 µs, but with the slow amplifier it is the amplifier, 25 µs; the chapter gives both and I could not choose one. Bench: coil, 127 µs, without hesitation. I gave the order wrongly, as p. 16 has it (M3).

**12 to 24 kW.** The factor was given away on pp. 25 and 26 (U4), the reason was not. I would have made Hadi's mistake: I took 0.154 as a property of this coil and never asked who had measured it. The question from Maryam is the best moment of the chapter.

## Guesses and self-tests (answered before opening the answers on pp. 36 and 37)

| Place | My answer | Result |
|---|---|---|
| p. 8 guess | thousands of ohms (the heading hints at it) | right |
| 35.2 | 1: not open, about 50 Ω reactive; 2: 26 dB; 3: what leaks through the series diode reaches the preamplifier | right |
| 35.3 | 1: 50 against 38 nC, no; 2: longer; 3: less charge, more resistance | right |
| p. 14 guess | slice changes too | not a fair guess, answer visible (H2) |
| 35.4 | 1: no; 2: no, 100 and 25 Ω; 3: small parts stay cut | right |
| 35.5 | 16 µs; 7.8 µs; the preamplifier would burn | right |
| p. 18 guess | hundreds | right |
| 35.6 | 1: 5 dB less; 2: blanking; 3: yes, coupling | 2 half right: the answer accepts either |
| 35.7 | 38 %; 0.64; little power, so little heat | right |
| p. 23 guess | outside the slice (known from the bench lesson) | right |
| 35.8 | 5.6 %; almost nothing; no | right |
| 35.9 | 51 K; both; case temperature unknown | right |
| p. 28 guess | less than 1, 0.79 | right |
| 35.10 | 0.1 to 0.3; 12 %; cable loss and coupler error | right |
| 35.11 | 14.5 kW; 8 modules; peak is reserve | right |
| 35.12 | 23 W; V or I is zero; no | right |
| Examples | 44 dB; about 12 µs, switch decides; 4 modules | right |

Exercises 1 to 10 were read with their answers, not worked first.

## The story in six sentences

Hadi orders 12 kW, and Maryam asks what saves a preamplifier that 79 mW can burn. Two quarter-wave lines with diodes turn a short into an open circuit, and stored charge keeps the diodes on. After the pulse one must wait for coil, diodes and amplifier, and a silent input is not a silent amplifier.
The kilowatts come from transistors that are efficient only near full power and that bend the pulse. Heat and reflections set limits, watched by a coupler inside the amplifier. The coil number was borrowed, so the honest answer is 24 kW. Breaks: M2, M3, U4, W1.

## Lesson by lesson

| Lesson | Idea as I understood it | First stop | Can I do something new? |
|---|---|---|---|
| 35.2 | a short looks open a quarter wave away | eq. 35.1 | yes, design a stage |
| 35.3 | charge, not current, keeps the diode on | eq. 35.3 | yes |
| 35.4 | L and two C replace the cable; diodes cut weak parts | "sum outside relative to inside" | yes |
| 35.5 | the slowest step decides | 66.8 dBm; order of steps | yes, not the order |
| 35.6 | an amplifier with zero input still makes noise | which isolation; 17 dB | yes |
| 35.7 | efficiency follows output voltage | none | yes |
| 35.8 | gain that depends on power widens the slice | 2090 W at 12.07 µT | partly; the correction is only described |
| 35.9 | peak heat and average heat are two numbers | twelve modules | yes |
| 35.10 | forward power alone proves nothing | 0.64 | yes |
| 35.11 | choose for the worst acceptable coil | what the reserve covers | yes |
| 35.12 | amplifier on the coil: gains and costs | none | only repeat |

- **Figures before words:** figures 35.1, 35.4, 35.11 come in time. Figure 35.2 comes after a page of calculation with "coil end" and "diode end"; it should stand before the numbered steps on p. 9.
- **Numbers hide the idea:** p. 9 bottom (1.7 W, 22 times, 13.2 V, 0.86 Ω in three lines), p. 24 (two paragraphs on how the curve was continued), p. 26 (33 %, 0.7 %, 14 %, 72 % together).
- **Too dense:** p. 24, p. 26. **Too thin:** how the correction table is made; the coupler (sum and difference in one sentence, no drawing).
- **Where I would have stopped reading:** p. 24, after table 35.8. Nothing there is needed for the kilowatts, and I had already seen the same effect on the bench.

## The ten changes that help most

1. Recalculate the switch at 12 kW per port (W1).
2. State the needed isolation, 49 and 52 dB, beside the measured ones (M1).
3. One order after the pulse: amplifier off, then diodes (M3).
4. Explain the full-power assumption of 35.8 (M2).
5. Two lines that give I₂ = V₁/Z₀, and pointers to 35.17 (U2, U3).
6. Do not use 24 kW before 35.11 (U4).
7. Say what the reserve does not cover (U6).
8. Put figure 35.2 before the numbered steps on p. 9.
9. Linear time strips for figure 35.6 (H1).
10. Shorten p. 24; name the "share outside the slice" once (M4, H4).

## Not checked

Sources and citations; anything in chapters 14, 32, 33 and 34 that this chapter leans on; the Bloch results; curves read from data sheets; the programs. My checks are hand calculations from printed numbers.
Page images were opened in small groups, so a next page was sometimes loaded together with a question; the answers on pp. 36 and 37 were not.
