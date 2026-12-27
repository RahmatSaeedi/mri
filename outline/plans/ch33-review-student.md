# Chapter 33, review by the student

Read once in order, printed pages 7 to 47 (image = page + 1). Page numbers below are printed pages.
Counts: WRONG 2, MISLEADING 3, UNCLEAR 11, WISH 3.

## The four questions, and the design question

| Question | Could I explain it? | In my own words / what is missing |
|---|---|---|
| Why does a cosine current give a uniform field? | Yes, after drawing it myself | Two full cylinders with opposite currents, slightly shifted; inside, the two fields differ by an amount set only by the shift. The thin current left at the rim is thick at the sides and zero in between: a cosine. The page has no drawing, and it says "proportional to distance" without the direction (U1). |
| Why is only one mode useful? | Yes | Only m = 1 has one full wave of current around the ring. m = 2 has zero field on the axis, m = 0 has a field along B0. That m = 2 gives zero on the axis I had to work out from (r/a)^(m−1) two pages earlier. |
| Why does quadrature need half the power? | Yes, the best lesson | One port wastes half its field in the wrong sense. Two ports at half amplitude give the same useful field, a quarter of the power each. |
| Why is the abdomen dark in two places? | Half | Waves in phase at the centre are out of phase about a quarter wavelength away: yes. Why front and back, not left and right: no, I can only repeat it (U2). |
| Microtesla to watts for a new coil? | Yes | (B/η)², η measured with a load, then the cable loss. Example 33.1 made this safe. |
| Microtesla to volts for a new birdcage? | No | I need 0.643 µT/A and the ring/rod ratio 1.54. Both come only from the program (U3). For the solenoid on p. 38 I can do it alone. |

## Findings

**W1 (WRONG)** p. 42, answer to «گام شما», example 33.2. Now: «تکه‌ای رسانا یا خازنی کوچک را … نوبتی به موازات خازن هر محل نزدیک کنید و ببینید در کدام، دو اوج به هم نزدیک می‌شوند.»
Problem: a small capacitor at the opposite place also brings the peaks together, so the test does not separate the places. The pattern that moved has equal ring current at both, and the chapter's own derivation (33.19, part 2) uses only the square of that current.
How I know: I solved the ladder of p. 12 with one capacitor 15 % too small. The gap is 0.71 MHz. With 5 % added at the wrong capacitor it is 0.45; at the opposite place 0.52; on the other end ring at the same angle 0.52. All three come closer. (My ladder has equal loop currents in both rings and no stray capacitance.)
Also, there are four candidates, not two: two places on each of two rings. The question on p. 39 should say so.
Corrected answer: «جریان حلقه در دو محل روبه‌رو، و در هر دو حلقه انتهایی، تقریباً هم‌اندازه است؛ پس چهار خازن نامزدند. افزودن یک خازن کوچک در هر یک از این چهار محل دو اوج را به هم نزدیک می‌کند و آن‌ها را از هم جدا نمی‌کند. فرستنده را جدا کنید، یک سر هر یک از این چهار خازن را باز کنید و ظرفیت آن را جداگانه اندازه بگیرید.»
Question, p. 39: «چرا این آزمون نمی‌گوید کدام خازن در این دو محل نادرست است؟ چه آزمون ساده‌ای آن را معلوم می‌کند؟»

**W2 (WRONG)** p. 22, bridge to 33.8. Now: «۷٫۷ کیلووات باید از کابل به سیم‌پیچ برسد».
Problem: p. 20 and figure 33.9 say 7.7 kW leaves the amplifier and 6.1 kW reaches the coil. This undoes the point the lesson has just made.
Corrected: «تقویت‌کننده ۷٫۷ کیلووات می‌دهد و ۶٫۱ کیلووات آن باید به سیم‌پیچ برسد، بدون بازتاب و بدون آنکه خود کابل بخشی از سیم‌پیچ شود.»

**M1 (MISLEADING)** pp. 12 and 13, end-ring mode. Equation 33.4 with the printed Le = 28.6 nH and C = 42.2 pF gives 145 MHz for m = 0. Text and figure 33.6 give 157. For m = 2 the same formula gives the printed 100, so I trusted it and thought I had made an error. The figure also says «دو مد حلقه‌های انتهایی» while the text has one.
Corrected, after «نزدیک ۱۵۷ مگاهرتز است»: «معادله 33.4 با همین عددها ۱۴۵ مگاهرتز می‌دهد. Le و Lr برای مد کار تنظیم شده‌اند و برای مد m = 0 دقیق نیستند؛ ۱۵۷ از محاسبه کامل است. این مد دو شکل دارد، چون جریان دو حلقه می‌تواند هم‌جهت یا مخالف باشد.» (The last sentence is my guess at the meaning of "two modes": the writer must confirm it.)

**M2 (MISLEADING)** p. 31. Now: «بالشتک ضخیم‌تر یا با گذردهی بیشتر لزوماً بهتر نیست.» Both pads in table 33.11 are 20 mm thick. The table shows permittivity only, so nothing here supports "thicker".
Corrected: «بالشتک با گذردهی بیشتر لزوماً بهتر نیست.» Or add a row with another thickness.

**M3 (MISLEADING)** pp. 16 and 17. In table 33.4, P is the power of **linear** drive, and each quadrature port takes P/4. In figure 33.7 each port gets P/2, because P there is the total quadrature power. One turn of the page makes a quarter into a half.
Corrected, add to the caption: «در این شکل P توان کل راندن ربعی است، نه P جدول 33.4.»

**U1 (UNCLEAR)** p. 9, «چرا کسینوس». The central idea has no figure, and figure 33.3 shows only the result. "Two fields proportional to two distances" does not give a constant difference unless direction is included.
Corrected sentence: «میدان درون هر استوانه بر خطی که نقطه را به محور آن وصل می‌کند عمود است و با طول این خط متناسب است. پس تفاضل دو میدان بر جابه‌جایی دو محور عمود است و فقط با آن متناسب است: در همه نقطه‌ها یکسان.»
Add a small drawing: two shifted circles, + and −, the crescents at the rim, and one arrow in the common part.

**U2 (UNCLEAR)** p. 28, «چرا دو ناحیه، نه یک حلقه؟». This is the third part of the opening question. The text says the waves «هم‌اندازه و هم‌فاز نمی‌مانند», which would fit dark places at the left and right equally well.
I tried four damped waves by hand (19 cm from the sides, 12 cm from front and back). At 6 cm I got 0.74 of the centre towards the front and 0.77 towards the side: no real difference. So the simple picture does not choose the direction.
Corrected, if no short reason exists: «تصویر ساده موج‌ها فقط می‌گوید چرا بیرون از مرکز ناحیه تاریک پیدا می‌شود. اینکه این ناحیه‌ها جلو و پشت‌اند و نه در پهلوها، از حل عددی معادله‌های ماکسول در بیضی به دست می‌آید.»

**U3 (UNCLEAR)** pp. 18 and 21, amperes per microtesla. Equation 33.8 is easy, but its inputs 0.643 and 1.54 are program output. State this, and give the reader a way to a new power level:
«دو عدد ۰٫۶۴۳ و ۱٫۵۴ از برنامه فصل‌اند و فقط برای این سیم‌پیچ درست‌اند. برای سیم‌پیچ دیگر باید دوباره حساب یا اندازه‌گیری شوند. در یک سیم‌پیچ معین، ولتاژ خازن با B₁⁺ و با ریشه توان متناسب است.»

**U4 (UNCLEAR)** p. 15, «بار روی رساناها»: the first place where I could only believe. How does charge on the strips lower the ring current from 2.56 to 1.54 times the rod current, and why can no capacitor tune the low-pass coil? «برای همین» is the whole reason given.
Suggested: «این بار مانند خازن‌هایی میان نوار و پوشش است. بخشی از جریان از راه این خازن‌ها به پوشش می‌رود و دیگر از حلقه انتهایی نمی‌گذرد.» (The expert should confirm it.)

**U5 (UNCLEAR)** p. 18, equation 33.6. The value for our coil is never printed. It is 1 − (36/38)² = 0.10, one tenth, and the next line says one seventh. I stopped to ask which is right.
Corrected: «برای a = 36 و b = 38 سانتی‌متر این رابطه ۰٫۱۰ می‌دهد. محاسبه کامل، با طول محدود و ۱۲۷٫۷ مگاهرتز، … یک‌هفتم.»

**U6 (UNCLEAR)** pp. 20 and 22, quality factor. «آن را از حالت خالی به دست آوردیم، ۱۵۴» stands beside the efficiency 0.154, and two pages later the empty coil has Q = 145. I read 154 as a misprint for one, then for the other.
Corrected p. 20: «این ضریب کیفیت، که فقط اتلاف‌های دیگر را نشان می‌دهد، از حالت خالی ۱۵۴ به دست آمد (شباهت آن به بازده ۰٫۱۵۴ تصادفی است).» On p. 22 say what lowers 154 to 145.

**U7 (UNCLEAR)** p. 26, figure 33.11. One capacitor 25 % smaller gives peaks about 1.5 MHz apart. Equation 33.10, one page earlier, gives 1.0. My ladder gives 1.35. Two curves are both named «خالی».
Corrected, add to the caption: «معادله 33.10 برای خطای کوچک است و اینجا فاصله را کمتر از مقدار واقعی می‌دهد.» Rename the dashed curve «یک خازن نادرست، خالی» and the dotted one «یک خازن نادرست، با بیمار».

**U8 (UNCLEAR)** pp. 26 and 27, equation 33.12 falls from the sky. The double-angle formula is derived and this one is not. Add the start, or write «اثبات در @sec-…», or «این رابطه را بدون اثبات می‌آوریم.»

**U9 (UNCLEAR)** p. 35, «برآورد». Letters change meaning: b was the shield radius and the target field and is now a rotating field; L was inductance and is now a length. R is not given, so "about 40" cannot be repeated. Use other letters and print R.

**U10 (UNCLEAR)** p. 33, transmission-line element. Z = 112 appears without unit, name or origin, and I could not continue from there. Corrected, before the equation: «امپدانس مشخصه این نوار روی پوشش، از ابعاد آن، حدود ۱۱۲ اهم است.» The text has four series capacitors and figure 33.14 draws three.

**U11 (UNCLEAR)** p. 36. The heading says «دو خطای متفاوت», the table below it «سه خطا» and has three rows. Corrected heading: «سه خطای متفاوت».

**S1 (WISH)** p. 18. «مقاومت تابشی … ۱۶۱۸ اهم» hides the idea. The comparison 0.16 with 0.23 is enough; say first in words that the unshielded coil sends its power into the room.

**S2 (WISH)** p. 22. A worked path from B to P to I to V for a **second** coil, with its two program numbers given, as example 33.4.

**S3 (WISH)** p. 9. The answer to the guess is the next line under the box. One sentence between them would stop the eye.

## My guesses and self-tests, answered before turning the page

- Guesses: 16 equal currents: zero on the axis (right). Half and half: not uniform (right). Shield: I said the unshielded coil needs less power (wrong, a very good surprise). One capacitor 5 % off: far less than 2.5 % (right). Damping only: darkest at the centre, does not fit the map (right).
- Self-tests: cosine 0.1 %, zero, same field and better uniformity. Modes: half; no capacitor in the ring path; the probe on the axis sees nothing. Capacitor: 2.5 % down, more, 84 pF and half the voltage. Quadrature: 3 and 12 kW, half, swap the cables. Shield: 0.19, higher, the wave travels. Power: 2.5 kW, four times, same angle with a quarter of the power and half the energy. Cable: 115 and 87 Ω, current on the outside, body loop. Test: 45°, the sign is lost, the pattern that moved. Waves: 3.1 cm, short wavelength in water, 128°. Shimming: 0.70 and 0.74, two numbers, local heat. 7 T: 14 and 46, return in the shield, the minimum. Detuning: parallel trap, the mode turns, 60 times. Tabletop: same power and half the voltage, one direction only, Q/ω. All agree with p. 41 and 42; for the last I had missed the factor 2.
- Unfinished steps: 33.1, 0.8 (right). 33.2, I could find no test with a small capacitor, which led to W1. 33.3, 95° (right).
- Exercises: I did not solve them before opening the answers. Afterwards I recalculated 33.2, 33.3, 33.4 and 33.7: the printed answers are right and the text gives what is needed. I did not run 33.8.

## The story and the lessons

A map shows two dark places in a belly, although the coil is perfect in oil. A cosine current makes a uniform field, and resonance in a ladder makes that current. Two ports save half the power. Efficiency with a patient turns microtesla into kilowatts and volts. In the body the wavelength is shorter than the belly, so waves cancel. Two channels raise the darkest angle from 13° to 18°, and a perfect answer does not exist.

- **Opening question:** it carries me to 33.11, and the answer there is honest. For four lessons (33.4, 33.6, 33.8, first half of 33.9) the belly is not mentioned; one reminder sentence in 33.7 would help.
- **First place I could only believe:** p. 15 (U4).
- **Figures before words:** good for figures 33.1 and 33.12. Missing for the cosine (U1). Figure 33.4 shows capacitors before their lesson, but says so.
- **Numbers hide the idea:** p. 15 (three effects), p. 18 (1618 Ω), p. 31 (756, 108, 0.61, 1.34).
- **Too dense:** p. 15, p. 31, pp. 33 to 35. **Too thin:** the direction of the dark places (p. 28), table 33.2 (low-pass and band-pass formulas without a line of reasoning), the least-squares loop on p. 31.
- **Where I would have stopped:** p. 15. In the main path nothing after it. In the supplements, p. 33 at Z = 112.
- **Best:** the power table for quadrature, the shield surprise, the two-point table for shimming, the warning that a load hides a fault, the hole in the "best" 7 T answer.

## The ten changes that help most

1. Correct the test in example 33.2 (W1).
2. 6.1 kW reaches the coil, not 7.7 (W2).
3. Say why the dark places are front and back, or that only the numerical solution shows it (U2).
4. Draw the two shifted cylinders and give the direction of the field (U1).
5. Explain 145 against 157 MHz (M1).
6. Say which numbers in the volt calculation come from the program, and add a second coil (U3, S2).
7. Rewrite the third effect on p. 15 as a current path to the shield (U4).
8. One meaning of P in table 33.4 and figure 33.7 (M3).
9. Print one tenth beside one seventh for the shield (U5), and separate 154 from 145 (U6).
10. Names and small-error limit in figure 33.11 (U7).

## Not checked

Citations and any statement about a source; program output (capacitor values, body maps, tables 33.7, 33.9 and 33.11), beyond my small ladder and hand sums; references to other chapters, which print as `?@sec-…`. The Persian wording was read only as a reader, not edited.
