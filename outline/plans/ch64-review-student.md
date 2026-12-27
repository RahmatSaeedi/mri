# Chapter 64, student review

Print read: `_render/accept-ch64/p-p08.png` to `p-p39.png` (files of 13:49), once, in order. Page numbers below are IMAGE numbers (printed page = image minus 1).
Not opened: plan, sources, standard, other reviews. I am an AI playing the reader; this finds gaps, it does not prove that people learn.

**Counts: WRONG 0, MISLEADING 5, UNCLEAR 9, WISH 4.**

## The story in six sentences

A bench cabinet stands on rubber feet and its body shows 115 V to earth, 3.4 V with a second, low-resistance meter. Harm depends on current, path and time; a fault
current is a closed loop, and a good protective conductor makes it large so that the breaker acts. The residual current device compares go and return, so it is blind to a voltage that
drives no current. The filter capacitors send 0.34 mA to the body without any fault. Switched off is not empty, so isolation must be proved. The protective conductor inside
the cabinet is broken: the capacitors hold the body at half the mains, and after one more fault it would silently be at 230 V.

I found no contradiction in the main story. The opening question carries me to 64.9. The DC lesson (64.5) and the lessons 64.7 and 64.8 are not needed for the answer; 64.7 and 64.8 are held by "before opening the cabinet", 64.5 only by a linking question.

## Answers to the special questions

**1. Opening.** My guess on p08: "the earth wire inside was not put back after the fan was changed". The fan sentence gives this away, which did not hurt: I could not say why *half*. Reason for the
missing earth: p14 (self-test 3) and p15 ("a live body with no path"). Reason for the half: p18, Fig. 64.7, two equal capacitors with the middle on the body. So I had the full answer 7 pages before it was
given, and p25 confirmed it. That felt good. Did I believe the voltage was real? Yes, because of "pulled plug, both zero" and the two meter tests. But until p25 I half believed Hadi: nothing
between p09 and p25 returns to 3.4 V.

**2. The four cases.** Yes, all four:
- healthy: 0.34 mA, phase, phase capacitor, body, protective conductor, source; body about 0 V (Fig. 64.7);
- insulation fault: 343 A, phase, fault, body, protective conductor, source; body 55 V until the cut;
- broken conductor: no current to earth; phase, two capacitors, neutral; body 115 V;
- both: no current to earth; body 230 V; a person who touches body and earth closes the loop with 230 mA at 1000 ohm.

The healthy case is missing in Fig. 64.11; I had to go back to p18 for it.

**3. To a friend.** Breaker: protects the wire against heat, and people only if a good protective conductor makes the fault current large. Residual current device: does not prevent the shock or limit its size; shortens it when current
returns by another way. Protective conductor: holds the body near earth and makes the fault loud. None protects against: phase-to-neutral through a person, circuits behind an isolating transformer,
charged capacitors, a loose series joint, or a live body that has no path yet. I had to collect this list from p13, p15, p21, p26 and p31 (see X1).

**4. Stored energy and time.** Energy: only because I remembered ½CU² from school; the chapter never prints it before the answers (U1). Time: no; 237 s is given, and the exponential comes on p33 and p36.
With it I get 60 s × ln(2600/50) = 237 s. I never took the result for a permission to touch: p21 says so beside the number, in the caption of Fig. 64.9 and again on p33. This is the best-guarded part of the chapter.

**5. Sentences that tempted me.**
- p20 «برای پاسخ قطعی باید درون کابینت را دید» (strongest: open it and look);
- p26 «میان پایه زمین دوشاخه و بدنه، که باید حدود دو صدم اهم باشد» (I have a multimeter and a kettle);
- p22 «خازن را لحظه‌ای اتصال کوتاه می‌کنند» (sounds like normal practice);
- p26 «۱۱۵ ولت خود خطر بزرگ نبود» (tempts to touch, not to measure).

**6. Where I stopped.** Table 64.2 on p16 (last column), then p19 (Table 64.3 with B, BF, CF). I would have put the book down on p16, since the open question was not touched there. Lesson I would miss least: 64.5; from it I would keep only
"the first fault in an unearthed circuit is silent". Second: 64.10.

**7. Making it dead, from memory.** (1) Know every source, or a second feed stays; (2) switch off, then isolate with the proper device, because a button only commands; (3) lock, own key, so nobody restores
it; (4) tag, so others know why; (5) release stored energy, because isolation only stops the inflow; (6) prove absence of voltage with a tester checked before and after, because a dead tester also reads zero;
(7) keep watching, because voltage can return; each person has a lock of their own. The order is my reconstruction: Table 64.5 says that it does not give the order. That is honest, and the row order is sensible.
Who may do it: yes, very clearly, on p08, p24 (box) and p28: a trained and authorised person, with the maker's procedure and local law.

## Findings

**M1 (MISLEADING)** p21, p34 (answer 3 of «انرژی مانده»), p36 derivation 3. Now: «دستگاه پیش از خاموشی هیچ نشانه‌ای نداده بود، چون در کار عادی منبع ولتاژ را نگه می‌دارد.» Problem: the text says only
that two halves are in series. If the supply feeds the ends of the series pair, one open resistor does not leave 1300 V + 1300 V. The good resistor slowly empties its own half (time constant 2.5 kΩ × 48 mF = 120 s) and
the other half climbs to the full 2600 V, before switch-off. Then nothing decays at all, and Fig. 64.9 is a different curve. The chapter's result needs each half to be held at 1300 V by its own feed or a
connected midpoint. How I know: direct current cannot pass the half without a resistor, so in the steady state the half with the resistor has zero volts. Corrected, if chapter 31 has separate feeds:
«بانک ما دو نیمه سری دارد، هر کدام ۲۴ میلی‌فاراد. فرض می‌کنیم منبع هر نیمه را جداگانه در ۱۳۰۰ ولت نگه می‌دارد و هر نیمه مقاومت ۲٫۵ کیلواهمی خود را دارد.»
If it has not, the numbers and the figure must change. The expert should decide.

**M2 (MISLEADING)** p26. Now: «پس ۱۱۵ ولت خود خطر بزرگ نبود؛ نشانه نبودن حفاظت بود.» Problem: this is the sentence a reader remembers, and it reads as "115 V on a case may be touched". The harmless part was known only
after the second meter, and p18 has just said that this same current can kill through a wire to the heart. Corrected:
«پس این ۱۱۵ ولت پیش از هر چیز نشانه نبودن حفاظت بود. کم‌توان بودن آن را هم فقط پس از سنجش دوم دانستیم؛ از خود عدد ۱۱۵ پیدا نبود، و برای بیماری با سیمی در قلب همین جریان هم می‌تواند کشنده باشد.»

**M3 (MISLEADING)** p26 case 1 and Fig. 64.11 (p27). Now only the breaker acts at 343 A. Problem: in the figure the red return passes outside the ring, so the residual current is 343 A and that device must act too.
I noticed it myself and thought I had misunderstood 64.4. p28 says it correctly for Table 64.7. Corrected, p26:
«۱. رسانای حفاظتی سالم است و فاز به بدنه می‌خورد. ۳۴۳ آمپر می‌گذرد. کلید خودکار جریان زیاد را می‌بیند و کلید جریان باقی‌مانده نابرابری را؛ برق زود قطع می‌شود. خطا خود را فریاد می‌زند.»
In the figure: «هر دو کلید خطا را می‌بینند» for «قطع خودکار».

**M4 (MISLEADING)** p22. Now: «۲٫۵ درصد از ۲۶۰۰ ولت، ۶۵ ولت است.» Problem: 2.5 % belongs to a ceramic, 2600 V to the gradient bank. The reader concludes that this bank returns to 65 V. With the film numbers on the same line it is
1.3 to 2.6 V. The text does not say which kind the bank has. Corrected:
«اگر خازنی از آن نوع سرامیک تا ۲۶۰۰ ولت پر شده بود، ۲٫۵ درصد یعنی ۶۵ ولت؛ برای فیلم پلی‌پروپیلن ۱٫۳ تا ۲٫۶ ولت. اینکه خازن یک دستگاه از کدام نوع است، از بیرون پیدا نیست.»

**M5 (MISLEADING)** p22, first sentence of the same lesson. «خازن را لحظه‌ای اتصال کوتاه می‌کنند…» describes, without comment, something that can injure at these energies. Corrected:
«فرض کنید خازنی لحظه‌ای تخلیه شود و ولتاژ آن به صفر برسد. پس از چند دقیقه ولتاژ دوباره پیدا می‌شود. (اتصال کوتاه کردن خازن پر با سیم یا ابزار خود می‌تواند قوس و سوختگی بسازد؛ تخلیه کار شخص مجاز با وسیله ویژه است.)»

**U1 (UNCLEAR)** p20 to p22, p33. Self-test 1 of 64.7 asks for the energy, but ½CU² appears first in its answer on p34. The discharge law appears first on p33. Neither is in Table 64.9. Add before Table 64.4:
«انرژی خازن $E=\tfrac12 CU^2$ است: $0.5\times0.012\times2600^2\approx41$ کیلوژول.» and after «۲۳۷ ثانیه تا ۵۰ ولت»:
«ولتاژ با $U=U_0e^{-t/RC}$ پایین می‌آید؛ $RC=60$ ثانیه است و $60\ln(2600/50)=237$ ثانیه.» Add both as rows of Table 64.9, with the condition «فقط اگر مقاومت تخلیه سالم باشد؛ زمان انتظار نیست».

**U2 (UNCLEAR)** p25, the key step of the chapter. "3.4 V / 10 kΩ = 0.34 mA, the same leakage" is stated, not explained. With two capacitors in series I expected half the current, 0.17 mA. The reason is only in derivation 1 (p35-36).
Add after «همان نشتی معادله 64.4»:
«تصادفی نیست: ۳٫۴ ولت در برابر ۲۳۰ ولت ناچیز است، پس بدنه باز نزدیک زمین است، خازن فاز تقریباً همه ۲۳۰ ولت را دارد و همان جریان را می‌فرستد. این بار جریان به جای سیم زمین از سنجه برمی‌گردد.»

**U3 (UNCLEAR)** p12 and p13. The guess "zero, a few, or tens of volts?" is already answered: Fig. 64.4 on the page before prints 55 V at the protective conductor, and 343 A. I did not guess, I remembered.
Remove currents and voltages from Fig. 64.4 (keep the resistances), or put them in a second state of the figure after Eq. 64.2.

**U4 (UNCLEAR)** p10 and p11. Text and Fig. 64.3 use c₁ and c₃ a page before the figure; curve b is explained nowhere. Point پ is only "found later". Add to the caption:
«$b$: از این مرز به بعد گرفتگی عضله محتمل است.» Put the figure before «نقطه‌های الف و ب».

**U5 (UNCLEAR)** p16 and p19. The text warns that B on a residual current device is not B on a breaker. Three pages later comes a third B, for applied parts, without a warning. Add below Table 64.3:
«این B سومین B فصل است و با نوع کلیدها ربطی ندارد.»

**U6 (UNCLEAR)** p16, Table 64.2, last column «جریان یکسوی هموار، افزوده بر آن», values «تا 6 mA». Up to 6 mA of what: seen, or tolerated? Better heading:
«تا چه اندازه یکسوی هموار، کار کلید را مختل نمی‌کند» and for type B «خود آن را هم می‌بیند». The expert should confirm the meaning.

**U7 (UNCLEAR)** p19, Fig. 64.8. «رهایی» stands near 16 mA; the text on p10 gives 6 and 22 mA only. «حد عادی» at 10 µA is used before Table 64.3 explains it. Give the let-go mark as a bar from 6 to 22 mA and write «حد نوع CF، دستگاه سالم».

**U8 (UNCLEAR)** p20. «برای پاسخ قطعی باید درون کابینت را دید؛ و پیش از باز کردن هر کابینتی باید پرسید…» reads as an invitation. Corrected:
«برای پاسخ قطعی، سرویس‌کار مجاز باید درون کابینت را ببیند. او پیش از باز کردن می‌پرسد چه چیزی در آن هنوز زنده است.»

**U9 (UNCLEAR)** p38. «یک منبع انرژی در این فصل فقط نام برده شد: میدان و هلیوم آهنربا» names two things, and helium was not named in the chapter before this. Corrected:
«دو چیز آهنربا بیرون از این فصل ماند: میدان آن، که فقط نام برده شد، و هلیوم. هیچ قفل برقی آن‌ها را نگه نمی‌دارد.»

**X1 (WISH)** After Fig. 64.11: one small table, three protections against six dangers (sees / does not see). It would answer "what protects me from what" at once.

**X2 (WISH)** Fig. 64.11: add state 0, healthy: body about 0 V, 0.34 mA to earth, nothing trips. Move the figure to the page of its text: p25 is half empty and p27 holds only the figure.

**X3 (WISH)** p38: the reader's own building may be a network where the fault returns through soil. This limit comes on the last page; one sentence belongs on p12 beside «در شبکه این داستان».

**X4 (WISH)** p26, continuity value. After «هیچ اتصالی نیست»: «(این آزمون هم کار همان شخص صلاحیت‌دار است.)»

## One row per lesson

| Lesson | What I understood | First stop | New ability |
|---|---|---|---|
| 64.2 | the same current with another duration is another danger | c₁, c₃ before the figure | read a point in the time-current chart |
| 64.3 | earth does not swallow current; a good conductor makes the fault loud | none | calculate loop, current, body voltage |
| 64.4 | the device subtracts, it does not measure size | none; best figure (64.5) | say what the test button does not test |
| 64.5 | smooth direct current blinds a simple device | Table 64.2 | repeat only |
| 64.6 | current without a fault; the path decides the limit | B, BF, CF | calculate leakage |
| 64.7 | time does not prove emptiness | missing formulas; the series bank | judge a waiting time |
| 64.8 | each part answers one mistake | none | find the gaps in a report (exercise 8) |
| 64.9 | a silent first fault | equal 0.34 mA | rule out other causes |
| 64.10 | one wire, two frequencies | «خط توقف», known only from Ch 62 | repeat, estimate C dU/dt |
| 64.11 | normal current can burn a joint | none | calculate I²R |

- **First place where I could only believe:** p13, "0.4 s" from the standard; for a result of the chapter itself, p25 (U2).
- **Where numbers hide the idea:** p10 to p13, where 6, 22, 40, 55, 150, 183, 230, 300 come within four pages; p19, Table 64.3.
- **Too dense:** p16, p19, derivation 2 (p36). **Too thin:** the stored-energy calculation, the step on p25.
- **Repetition:** little; "the button does not test the protective conductor" comes four times, which helped.

## Self-tests and exercises

Done before opening the answers. All self-tests agreed with the printed answers, except that I needed the remembered energy formula. Exercises: 1 (115 A, 7.2×), 2, 3 (115 V; 0.159 mA, 1.6 V), 4 (232 A, 112 V), 6 (1 %, 5 %), 7, 8, 9 (0.766 Ω)
agreed. Exercise 5 I could not do without reading derivation 2, which stands after the answers. Steps of Examples 64.1 (252 A), 64.2 and 64.3 agreed.

## The ten changes that help most

1. M1, how the series bank is fed. 2. M2, the sentence on 115 V. 3. U2, why again 0.34 mA. 4. M3, both devices see case 1. 5. U1, the two missing formulas. 6. M4 and M5, the returning voltage.
7. U3, do not give the guess away. 8. X2, the healthy state in Fig. 64.11. 9. X1, table of protections. 10. U5 and U6, or shorten 64.5.

## Not checked

Sources and citations, standards and their editions, the companion program (exercise 9 done on paper only), the chapters referred to (31, 35, 54, 62, 63), and whether chapter 31 feeds the two halves separately (decides M1).
The reference list after p39 was not read.
