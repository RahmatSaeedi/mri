# Volume 1, consistency review: what chapters 1 to 10 say about each other

Paths are relative to `chapters/`. Nothing in the chapters was edited.

## Counts

- 266 references from one chapter to another (found by script). No label is missing.
- 165 point to chapters 1 to 13 or 22: judged against the target text. 101 point to other chapters: only the title in `outline/chapters.yml` was judged; all titles fit.
- Findings: 2 WRONG, 6 MISLEADING, 7 UNCLEAR, 3 single WISHES and one table of 40 more exact targets.

## WRONG

### W1. Is the bench machine built or not?

| Place | Present text |
|---|---|
| `07-classical-em-maxwell.qmd:3` | «آهنربای دستگاه رومیزی هنوز ساخته نشده است، ولی هادی، مهندس الکترونیک گروه، می‌خواهد گیرنده را همین هفته آزمایش کند.» |
| `11-nuclear-magnetism-resonance.qmd:3` | «مریم روی تخته آزمایشی را می‌کشد که گروه می‌خواهد روزی با دستگاه رومیزی انجام دهد.» |

**Problem.** Five earlier chapters already use the finished machine, so for the reader the story runs backwards.

**Evidence.** `02-complex-numbers-rotating-frame.qmd:3` (receiver tested with a water tube, three readings), `03-linear-algebra.qmd:3` (two tubes in the machine), `04-fourier-sampling.qmd:3` («بار دیگر لوله آب را در دستگاه رومیزی گذاشته است»), `05-differential-equations-numerics.qmd:3` (its gradient coil), `06-probability-noise-estimation.qmd:5` (images of parts). `outline/story.md:12`: built step by step, first signal in Ch 55. Chapter 13 avoids the problem (`13-signal-formation-kspace.qmd:3`: Maryam's program computes the signal).

**Smallest repair** (coordinator decides, since it settles the story for the whole book): say once, in chapter 1, that the chapters are not in the order of building, and mark chapter 7 as a look back.

1. `01-calculus-vector-calculus.qmd:19`, add at the end of the paragraph «گروه.»:
   «فصل‌ها به ترتیب ساخت دستگاه نیامده‌اند. در بعضی فصل‌ها، مانند @sec-ch02، دستگاه رومیزی کار می‌کند؛ ماجرای بعضی دیگر، مانند @sec-ch07، به پیش از ساخته شدن آن برمی‌گردد.»
2. `07-classical-em-maxwell.qmd:3`, first sentence:
   «ماجرای این فصل به پیش از ساخته شدن آهنربای دستگاه رومیزی برمی‌گردد. هادی، مهندس الکترونیک گروه، می‌خواهد گیرنده را همین هفته آزمایش کند.»
3. `11-nuclear-magnetism-resonance.qmd:3`, first sentence:
   «مریم روی تخته آزمایشی با دستگاه رومیزی را می‌کشد.»

### W2. Hadi has forgotten in chapter 10 what he did in chapter 6

- **Place:** `10/_10-j-noise.qmd:3`
- **Present:** «هادی ورودی یک تقویت‌کننده را به مقاومتی ساده وصل می‌کند که نه باتری دارد و نه آنتن. نوسان‌نما با این حال ولتاژی نامنظم نشان می‌دهد. آن را با مقاومتی گران‌تر عوض می‌کند، ولی چیزی تغییر نمی‌کند. وقتی مقاومت را در نیتروژن مایع فرو می‌برد، ولتاژ کم می‌شود. این ولتاژ از کجاست؟»
- **Problem:** the noise is presented as a new riddle.
- **Evidence:** `06/_06-d-thermal.qmd:27-31`: Hadi himself computed $4k_BTRB$, put a resistor in place of the coil and read 13.5 nV. The chapter 10 lesson admits this only at line 29.
- **Corrected:** «در @sec-ch06-d-thermal هادی به جای سیم‌پیچ گیرنده مقاومتی ساده گذاشت و نوفه گرمایی آن را اندازه گرفت. اکنون آن را با مقاومتی گران‌تر، با همان مقدار اهم، عوض می‌کند، ولی نوفه تغییر نمی‌کند. وقتی مقاومت را در نیتروژن مایع فرو می‌برد، نوفه کم می‌شود. چرا دما در این ولتاژ اثر دارد، ولی جنس مقاومت نه؟»

## MISLEADING

| # | Place | Present text | Problem and evidence | Corrected text |
|---|---|---|---|---|
| M1 | `05/_05-h-diffusion.qmd:76` | «این معادله زمان واپاشی جریان‌های گردابی را تعیین می‌کند (@sec-ch08).» | The main lesson of ch 8 says the opposite for the bore wall: the decay is set by the current **around** the tube, hundreds of times slower than diffusion through the thickness (`08/_08-h-tube.qmd:10-38`, `08/_08-z-closing.qmd:5`). | «این معادله زمان گذشتن میدان از ضخامت یک ورق فلزی را تعیین می‌کند (@sec-ch08-g-skin). در لوله نازک، زمان کم شدن جریان گردابی از راه دیگری به دست می‌آید (@sec-ch08-h-tube).» |
| M2 | `02/_02-m-examples.qmd:24` | «در @sec-ch16 دنباله‌ای را می‌بینید که با پالس دوم، این اختلاف فاز را در لحظه خواندن صفر می‌کند.» | This is the spin echo, taught in ch 12 (`12/_12-e-echo.qmd:22`). «دنباله» is also not the book's word («توالی»). | «در @sec-ch12-e-echo می‌بینید که پالس دوم چگونه این اختلاف فاز را در لحظه اکو صفر می‌کند.» |
| M3 | `08/_08-g-skin.qmd:69` | «جواب کامل پس از پله، جمع جمله‌های $\sin(n\pi x/d)$ با $n=1,3,5,\dots$ است (@sec-ch04).» | Ch 4 has the sine series, not the modes of the diffusion equation or their decay. Ch 5 has both, with the same factor 9 (`05/_05-h-diffusion.qmd:60-74`; derivation 6, `05/_05-z-closing.qmd:193`). | «جواب کامل پس از پله، جمع جمله‌های $\sin(n\pi x/d)$ با $n=1,3,5,\dots$ است؛ مانند مدهای دما در @sec-ch05-h-diffusion.» |
| M4 | `08/_08-b-susceptibility.qmd:43` | «میان تیغه‌های نازک استخوان اسفنجی مرزهای بسیار هست و $T_2^*$ در آنجا به همین سبب کوتاه می‌شود (@sec-ch12).» | Ch 12 says nothing about spongy bone or susceptibility; it only defines $T_2^*$ and links it to field spread (`12/_12-d-t2star.qmd`). | «میان تیغه‌های نازک استخوان اسفنجی مرزهای بسیار هست و $T_2^*$، ثابت زمانی افت سیگنال در میدان نایکنواخت (@sec-ch12-d-t2star)، در آنجا به همین سبب کوتاه می‌شود.» |
| M5 | `04/_04-k-functional.qmd:55` | «ولی نوفه پیکسل‌های همسایه دیگر مستقل نیست (@sec-ch06).» | No lesson of ch 6 shows this; it is only exercise 3 (`06/_06-z-closing.qmd:35-37`), and `06/_06-e-magnitude.qmd:11` points back here. | «ولی نوفه پیکسل‌های همسایه دیگر مستقل نیست (@exr-ch06-3).» |
| M6 | `06/_06-d-thermal.qmd:21` | «مقاومت خود سیم‌پیچ با بسامد تغییر می‌کند (@sec-ch32).» | The change is derived two chapters later, with numbers for 2.129 and 127.7 MHz (`08/_08-k-wire.qmd:5-38`), not first in ch 32. | «مقاومت خود سیم‌پیچ با بسامد تغییر می‌کند (@sec-ch08-k-wire).» |

## UNCLEAR

| # | Place | Present text | Problem and evidence | Corrected text |
|---|---|---|---|---|
| U1 | `08-em-in-matter-quasistatics.qmd:15` | «درس‌های تکمیلی عدد مختلط را هم لازم دارند (@sec-ch02).» | Main lesson `08/_08-g-skin.qmd:23` relies on the heat equation, and time constants run through the chapter; ch 5 is not named. | «معادله دیفیوژن و ثابت زمانی از @sec-ch05 نیز به کار می‌آید. درس‌های تکمیلی عدد مختلط را هم لازم دارند (@sec-ch02).» |
| U2 | `08/_08-g-skin.qmd:23` | «شکل آن همان معادله رسانش گرما و دیفیوژن مولکول‌هاست.» | No reference, though the reader has solved this equation. | «شکل آن همان معادله رسانش گرما و دیفیوژن مولکول‌هاست (@sec-ch05-h-diffusion).» |
| U3 | `06-probability-noise-estimation.qmd:21` | «تبدیل فوریه (@sec-ch04) فقط در یک تمرین لازم می‌شود.» | It is also used in a main lesson (`06/_06-e-magnitude.qmd:11`, noise after the transform). | «از تبدیل فوریه (@sec-ch04) یک نتیجه را می‌پذیریم و یک تمرین نیز به آن نیاز دارد.» |
| U4 | `10-thermo-stat-mech-cryo-physics.qmd:18` | «احتمال و آمار لازم را در جای خود می‌گوییم.» | The studio uses the loop field, skin depth and coil noise (`10/_10-s-studio.qmd:37-41`); chapters 6 to 8 are not named. | «احتمال و آمار لازم را در جای خود می‌گوییم. استودیوی پایان فصل نتیجه‌هایی از @sec-ch06، @sec-ch07 و @sec-ch08 را نیز به کار می‌برد.» |
| U5 | `09/_09-a-results.qmd:7` | «گشتاور $\boldsymbol\mu$ در میدان $\mathbf B$ انرژی $-\boldsymbol\mu\cdot\mathbf B$ دارد.» | The prerequisite line sends the reader to ch 7, but ch 7 gives only the torque (`07/_07-c-force.qmd:50-53`). The energy, on which the Hamiltonian also rests, is never justified. | «گشتاور $\boldsymbol\mu$ در میدان $\mathbf B$ انرژی $-\boldsymbol\mu\cdot\mathbf B$ دارد: گشتاور نیروی $\mu B\sin\theta$ (@sec-ch07-c-force) در برابر دور کردن آن از راستای میدان مقاومت می‌کند، و کار لازم برای رسیدن از ۹۰ درجه به زاویه $\theta$ برابر $-\mu B\cos\theta$ است.» |
| U6 | `10/_10-s-studio.qmd:86` | «نوفه خارجی و اتلاف خازن‌های تنظیم در این حساب نیست و هر دو سود واقعی را کمتر می‌کنند.» | In ch 6 outside noise was 40 % of the variance (`06/_06-d-thermal.qmd:31`, `06/_06-f-snr.qmd:64`). The reader will ask why it is left out of a decision about the same receiver. | «نوفه خارجی و اتلاف خازن‌های تنظیم در این حساب نیست و هر دو سود واقعی را کمتر می‌کنند. نوفه خارجی در @sec-ch06-d-thermal چهل درصد واریانس بود؛ پس باید نخست آن را با روش @sec-ch06-g-channels کم کرد.» |
| U7 | `03/_03-f-squares.qmd:71` | «این کار در @sec-ch06 و @sec-ch18 می‌آید.» | In ch 6 it is only derivation 6 (`06/_06-z-closing.qmd:136`), hard to find from a chapter link. | «این کار در @sec-ch06-derivations و @sec-ch18 می‌آید.» |

## WISH

1. **Mean energy per mode.** `06/_06-z-closing.qmd:106`: «نیمی الکتریکی و نیمی مغناطیسی (@sec-ch10)». The equal halves are in the noise lesson of ch 10 (`10/_10-j-noise.qmd:14`). Corrected: «نیمی الکتریکی و نیمی مغناطیسی (@sec-ch10-j-noise)».
2. **Hermitian symmetry.** `04/_04-c-rules.qmd:54`: «در @sec-ch18 از این تقارن برای کوتاه کردن زمان تصویربرداری استفاده می‌شود.» Ch 13 now has its own lesson. Corrected: «در @sec-ch13-h-hermitian از این تقارن برای کوتاه کردن زمان تصویربرداری استفاده می‌شود.»
3. **`outline/chapters.yml`, `prereqs`** differ from the printed lines: ch 5 has [1, 3], text 1, 2, 3; ch 6 has [3, 4], text 1, 2, 3; ch 8 has [7], text 7, 2; ch 10 has [6], text 1, 5. The only tool found reading the field is `tools/gen_stubs.py:56`.

**More exact targets.** The present reference is true; only the target changes. All new labels exist.

| Place | Now | Better |
|---|---|---|
| `01/_01-b-rules.qmd:55` | `@sec-ch07` | `@sec-ch07-d-loop` |
| `01/_01-b-rules.qmd:91` | `@sec-ch12` | `@sec-ch12-b-transverse` |
| `01/_01-f-flux.qmd:27` and `:29` | `@sec-ch11` | `@sec-ch11-b-precession` |
| `01/_01-h-circulation.qmd:49` | `@sec-ch07` | `@sec-ch07-d-loop` |
| `01/_01-i-curl.qmd:111` | `@sec-ch07` | `@sec-ch07-j-displacement` |
| `01/_01-j-potential.qmd:13` | `@sec-ch07` | `@sec-ch07-f-ampere` |
| `01/_01-z-closing.qmd:188` | `@sec-ch06` | `@sec-ch06-b-gauss` |
| `02/_02-c-exponential.qmd:33` | `@sec-ch05` | `@sec-ch05-b-first-order` |
| `02/_02-d-turning.qmd:13` | `@sec-ch11` | `@sec-ch11-b-precession` |
| `02/_02-d-turning.qmd:47` | `@sec-ch11` | `@sec-ch11-d-resonance` |
| `02/_02-d-turning.qmd:57` | `@sec-ch12` | `@sec-ch12-d-t2star` |
| `02/_02-e-frame.qmd:66` | `@sec-ch11` | `@sec-ch11-h-signal` |
| `02/_02-f-sum.qmd:7` | `@sec-ch11` | `@sec-ch11-i-shift` |
| `02/_02-f-sum.qmd:39` | `@sec-ch04` | `@sec-ch04-h-dft` |
| `02/_02-j-residue.qmd:52` | `@sec-ch04` | `@sec-ch04-b-transform` |
| `03/_03-d-basis.qmd:65` | `@sec-ch02` | `@sec-ch02-f-sum` |
| `03/_03-e-eigen.qmd:67` | `@sec-ch05` | `@sec-ch05-g-stiff` |
| `03/_03-h-condition.qmd:69` | `@sec-ch06` | `@sec-ch06-c-average` |
| `04/_04-a-series.qmd:31` | `@sec-ch02` | `@sec-ch02-f-sum` |
| `04/_04-b-transform.qmd:69` | `@sec-ch02` | `@sec-ch02-j-residue` |
| `04/_04-c-rules.qmd:44` | `@sec-ch02` | `@sec-ch02-e-frame` |
| `04/_04-e-record.qmd:44` | `@sec-ch12` | `@sec-ch12-d-t2star` |
| `04/_04-f-ringing.qmd:13` | `@sec-ch13` | `@sec-ch13-c-equation` |
| `04/_04-h-dft.qmd:21` | `@sec-ch02` | `@sec-ch02-f-sum` |
| `04/_04-i-space.qmd:45` | `@sec-ch13` | `@sec-ch13-e-readout` |
| `05/_05-g-stiff.qmd:22` | `@sec-ch03` | `@sec-ch03-e-eigen` |
| `06/_06-i-echo.qmd:5` | `@sec-ch12` | `@sec-ch12-e-echo` |
| `06/_06-l-prior.qmd:21` | `@sec-ch03` | `@sec-ch03-i-regular` |
| `07/_07-m-power.qmd:7` | `@sec-ch11` | `@sec-ch11-d-resonance` |
| `08/_08-l-tissue.qmd:13` | `@sec-ch07` | `@sec-ch07-j-displacement` |
| `09/_09-g-ensemble.qmd:7` | `@sec-ch10` | `@sec-ch10-b-boltzmann` |
| `09/_09-g-ensemble.qmd:13` | `@sec-ch11` | `@sec-ch11-c-polarization` |
| `09/_09-i-coupling.qmd:7` | `@sec-ch12` | `@sec-ch12-e-echo` |
| `10/_10-f-conduction.qmd:12` | `@sec-ch05` | `@sec-ch05-h-diffusion` |
| `10/_10-j-noise.qmd:29` | `@sec-ch06` | `@sec-ch06-d-thermal` |
| `10/_10-s-studio.qmd:37` | `@sec-ch07` | `@sec-ch07-d-loop` |
| `10/_10-s-studio.qmd:38` | `@sec-ch08` | `@sec-ch08-g-skin` |
| `10/_10-s-studio.qmd:82` | `@sec-ch05` | `@sec-ch05-d-resonance` |
| `05/_05-b-first-order.qmd:3` and `:31` | plain «فصل ۲» | `@sec-ch02-c-exponential` |

## Taught twice in full

| Subject | Where | Which place keeps it |
|---|---|---|
| Thermal noise | `06/_06-d-thermal.qmd` with Nyquist's proof (`06/_06-z-closing.qmd:102-110`); `10/_10-j-noise.qmd` with the capacitor proof | Both, with separate jobs: ch 6 keeps formula, bandwidth and noise budget; ch 10 keeps the origin (equipartition), cooling and noise temperature. W2 makes this visible. The sentence on 128 MHz and $2\times10^{-5}$ stands in both (`06/_06-d-thermal.qmd:21`, `10/_10-j-noise.qmd:29`); delete it in ch 10. |
| Matrix exponential | `03/_03-z-closing.qmd:189-203`; again as new, in bold, `05/_05-z-closing.qmd:184` | Ch 3. In ch 5, replace «**نمایی ماتریس** را با سری تابع نمایی تعریف می‌کنیم:» with «نمایی ماتریس (@sec-ch03-derivations) را با سری تابع نمایی می‌نویسیم:». Ch 5 keeps the constant input. |

The short recalls of divergence and curl in ch 7 are not repetition: they are one sentence each.

## Endings and beginnings

No chapter from 1 to 10 makes a promise that the next one breaks. Links that name the next chapter hold: 1 → 2 (complex numbers), 3 → 4 (Fourier), 7 → 8 (matter, skin effect, eddy currents), 9 → 10 (proof of the Boltzmann factor, `10/_10-b-boltzmann.qmd:18-33`). The others name later chapters only.

## Checked and found right

References whose target delivers what the sentence says (a better target may still be listed above):

| Chapter | References | Judged against text | Judged by title | With a WRONG, MISLEADING or UNCLEAR finding |
|---|---|---|---|---|
| 1 | 21 | 16 | 5 | 0 |
| 2 | 28 | 18 | 10 | 1 (M2) |
| 3 | 29 | 15 | 14 | 1 (U7) |
| 4 | 32 | 21 | 11 | 1 (M5) |
| 5 | 25 | 13 | 12 | 1 (M1) |
| 6 | 23 | 13 | 10 | 2 (M6, U3) |
| 7 | 33 | 20 | 13 | 0 |
| 8 | 34 | 18 | 16 | 2 (M3, M4) |
| 9 | 21 | 21 | 0 | 0 |
| 10 | 20 | 10 | 10 | 0 |

Also right:

- Names and jobs of the four people, in all ten chapters.
- Numbers that return: 50 mT and 2.129 MHz; 0.38 mV, 0.58 µV and their ratio 654 (ch 7, 9, 11); $P=1.74\times10^{-7}$ and $9.89\times10^{-6}$; $2.8\times10^{23}$ protons; $T_2^*$ 7.46 ms (ch 4, 12); 434 Hz (ch 2, 8, 11); 45 mT/m and 200 T/m/s; ring-down 20 µs (ch 2, 5).
- Clinical magnet against `companion/ch22/expected/handover.json`: 88.45 H, 500 A, 3143 kg, 4714 kg, 6.04 K. The 9.3 ppm agrees with the text of ch 22.
- Prerequisite lines of chapters 1, 2, 3, 4, 5, 7 and 9.

## Not checked

- The text of chapters 14 to 21 and 23 to 77, including those in work: titles only.
- Plain-text mentions of other chapters, except those in ch 5.
- Correctness of the physics and the numbers inside a chapter; figures, companion programs and rendering.
- Whether the corrected sentences render: no build was run.
