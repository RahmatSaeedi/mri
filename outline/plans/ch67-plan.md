# Chapter 67: plan

Title (round two): «قابلیت نگه‌داری: زمان ازکارافتادگی، مرز ماژول و قطعه یدکی».

## The chapter in four lines
- Opening: two drawings of one power cabinet (3 T, on paper), one invented list of failures for ten years. A: 40 failures, 93 days down. B: 46 failures, 48 days.
  **Where do the days go, and which ONE decision (with all that belongs to it) lowers the down time most?**
- Clues: counts per part, four differences of B. Rivals: better fans (most frequent failure), faster exchange, free access, self-test. Each is calculated.
- Answer: 80 % of the hours are waiting. One kind of module for the three gradient axes with one spare in the centre: 750 h of 2227 h. Condition: factory wait above 3.1 days (2.3 days if one message of ten is wrong). Beside it: three spares without a new drawing 725 h.
- Hardest picture: one bar per failure, both drawings at one scale, from the program (j-answer).

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess |
|---|---|---|---|
| a-parts | Exchange takes 2 h: when does imaging resume? | eight parts, repair is a small one | down time = repair time |
| b-share | 99 % is how many days? | up/(up+down), only means; failures and down time are symmetric | 99 % is nearly perfect; more reliable parts are the only way |
| c-mean | What does 50 000 h say? | rate of a population, no life | the fan lasts 50 000 h |
| d-tail | Mean or median? | few long failures make the hours; one year proves little | the typical failure tells the sum |
| e-name | What are two words in a message worth? | part and technician travel together; a wrong message costs | faster finding is the gain |
| f-reach | What stands in front? | sum over the predecessors; a healthy module moved is tested again | |
| g-cut | Two, seven or 24 modules? | tuning falls, contacts rise | the smaller the better |
| h-plug | Is all back in its place? | a test tests a plug only if the wrong plug changes it | a good picture proves it |
| i-spare | How many kinds does the drawing need? | one kind covers all places, if the spare is there | buy one spare |
| j-answer | Which change? | count times hours removed | the most frequent failure first |
| k-life (suppl.) | What must survive five years? | demand with start, end, condition, number; documents are part of the design | |

## Inventory
See `ch67-coverage.yml`. Moved: age replacement, Weibull, intervals (68); remaining life, trends (69); failure tree and causes (70, 62 done); repair-entry template (71); Poisson stock, obsolescence, decommissioning (72); quality system, change control (56, 75).

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| 70 to 80 % of life cost locked in design | no source that could be opened; disputed | said so; 49 % holds for our story only |
| prices, 7 to 10 % contract, 10 to 15 years life, 10 years support, causes 62/25/13 % | invented | deleted |
| granularity model: 4 failures of one machine and 50 installed machines in one sum, optimum 3.4 | mixes one machine with a fleet; contact failure costs labour only | one machine, hours only, optimum 6.8 with table of the contact rate |
| MTTR 8 h called repair time, contains notice and logistics, then "inherent" availability | contradiction | down time cut into eight parts; mean down time |
| availability derived for exponential times | only the means are needed | cycles, any distribution; tested with three |
| MTBF per calendar and operating hours mixed | two clocks | operating time between failures; basis stated |
| pair without repair of common cause | (lambda/mu)^2 ignores the shared part | recalled from 62 |
| (m+1)/2 exchanges | the last suspect needs no test | (n-1)(n+2)/2n, as in 55 |
| learned reconstruction lowers stress of the hardware; portable machine has a low repair time | no source | deleted |
| device master record called history of the device | wrong name | revision and record named in plain words |
| 5 gauss line | present value 0.9 mT | not needed here |
The two old programs were run and reproduce their printed values (availability 0.9968; age replacement at 4614 h, cost inputs invented). The first is replaced by `companion/ch67/service.py`; the second belongs to 68.

## Sources
Opened: CADTH 2024 (survey), Wroe 2020 (preprint), abstract of Bovaird 1961, three FDA records. Round two: Chu 2022 (one MRI system in Shanghai, 99 failures), Philips 2025 (uptime clause). Not found: failure rates or down times of a gradient module. Not opened: IEC 60050-192 definitions, Barton 2001 (blocked).
No text gives a permission, a waiting time or a procedure.

## Proposed story facts
Power cabinet of the paper 3 T machine, drawings A and B; keys `cabinet_*`, `down_time_parts`, `part_waits`, `recovered_hours_one_change` in `companion/ch67/expected/handover.json`.

## Proposed first words of volume 10
The eight parts: آگاهی، انتظار، جدا کردن انرژی، یافتن، دسترسی و بازگرداندن، تعویض، تنظیم، آزمون دوباره. The table of the language review holds for 67 to 72.

| English | Persian | Not |
|---|---|---|
| maintenance | نگه‌داری | نگهداشت |
| repair | تعمیر | |
| down time | زمان ازکارافتادگی | زمان توقف («توقف» is the safety stop) |
| mean down time (MDT) | میانگین زمان ازکارافتادگی | MTTR for the whole time |
| mean time between failures (MTBF) | میانگین زمان کار میان دو خرابی | عمر قطعه |
| availability | دسترس‌پذیری | |
| maintainability | قابلیت نگه‌داری | |
| module | ماژول | پیمانه، واحد |
| spare part | قطعه یدکی | |
| exchange | تعویض | |
| test point | نقطه آزمون | |
| built-in self-test | خودآزمایی | |
| keyed connector | اتصال‌دهنده کلیددار | |
| service person | سرویس‌کار | تکنسین |
| re-test after service | آزمون دوباره | |
| median | میانه | |
| lognormal distribution | توزیع لگ‌نرمال | |
