# Chapter 39: review of the subject expert (2026-12-24)

**Counts: WRONG 4, MISLEADING 6, UNCLEAR 3, WISH 5.** Own programs: `_render/review-ch39-expert/` (`gates.py`, `seqgates.py`, `faults.py`, `more.py`, `levels.py`, `phase.py`, `out/fseq.v`, `out/fgate.v`); environment `_render/venv-ch39`.

## The missing check is done: Yosys 0.72 (yowasp-yosys 0.72.0.0.post1310)

- **Reading and synthesis.** All ten modules of the seven files, and the old `sequence_engine.v`, are accepted without a warning about the code; `check -assert` clean; **no latch**. `synth_xilinx -family xc7` gives for `sequencer` 30 RAMB36, 172 registers, 178 LUTs and 24 CARRY4; `gate` 38 registers; `ramp` 32 registers. The table goes into block memory as the text says (counted by hand: 32 blocks; Yosys also uses the parity bits).
- **Playing.** This build has no `sim` command ("No such command: sim"). I used another way: Yosys turns the unchanged file into gates, my own program evaluates only the gates, and my own rules (not `model.py`) give the expected instants. Three random power-up states, 243 runs each (13 named, 150 random, 80 with late rows): **no difference**. Zero wait at the start and inside, first and last row, empty table, no end row, stop with the start, stop on an event, two runs: as the chapter says. Counter, player tables, old engine (1 event), ramp 41,667 and 41,666, gate starts 83, 233, 383, 733, 883, `lost` 653 to 703, oscillator 4000 ticks: all equal.
- **Six faults:** `==` is found only by the zero inside; «one tick too early» only by the late rows; as in table 39.4. (My tables follow each other without a stop between them; then «second start» and «end row» are found by more tables. This does not contradict the table.)
- **Proof** (`sat -tempinduct`, memory contents free, so valid for every table), after one tick of `stop`: when `run` is 0 the output is SAFE; gain on only while `run` is 1; after `stop` always SAFE. For `gate`: `start` is never longer than one tick. All proven.
- **Not proven by this:** timing, placement, behaviour of the Zynq memory when a cell is read and written in one tick, hesitation, any real device. No vendor tool and no board were used.

## WRONG

**W1** `_39-i-answer.qmd` 24-30, `companion/ch39/firmware.py` (`full = len(rows) - 1`). Now: «اجرای پیش در ردیف پایان ایستاده است، نشانی ۱۸۸۶ … هشت بیت یک دارد، پس ۲۵۵ ترکیب … ۲۵۲ تای آن‌ها». Problem: when the end row fires, `next` is `addr + 1` like at every event. The circuit rests at **1887**, not 1886. Seen in the netlist: a table of five rows rests at 5, not 4. 1887 = 11101011111 has nine ones: 511 wrong combinations, 503 of them inside the pulse (rows 2 to 1880). Row 768 stays possible, so the story stands. Paste:

«اجرای پیش با ردیف پایان، نشانی ۱۸۸۶، تمام شده و نشانی مانند هر رویداد یکی جلو رفته است: ۱۸۸۷. در شروع، همه بیت‌ها باید صفر شوند. اگر دو بیت خبر را نبینند، از نشانی قبلی این می‌ماند: $11101011111_2=1887\longrightarrow 01100000000_2=768$ … این نشانی نه بیت یک دارد، پس ۵۱۱ ترکیب نادرست ممکن است؛ ۵۰۳ تای آن‌ها ردیفی در میانه شکل پالس‌اند.»

**W2** `sequencer.v`; `_39-d` «سه راه به حالت امن»؛ `_39-e` «جدول بی‌پایان». A completely full table (8192 rows) without an end row does **not** stop. `addr` has 13 bits and returns to 0, `ready` is 8192, so `missing` never comes. Played: after 8300 ticks `run` = 1, `empty` = 0, address 107: the table starts again by itself. This is the wrap-around fault the chapter itself warns of, and chapter 41 relies on 8192 rows. Correction, tested (243 tables × 3 without a difference; full table now ends SAFE with `empty`):

```verilog
reg  [13:0] addr;                                    // one bit more than the memory needs
wire [13:0] next = go ? 14'd0 : fire ? addr + 14'd1 : addr;
if (write && !have[13]) mem[have[12:0]] <= row;
q    <= mem[next[12:0]];
have <= clear ? 14'd0 : (write && !have[13]) ? have + 14'd1 : have;
```

Add the tenth test «حافظه کاملاً پر، بدون ردیف پایان» to table 39.4 (count of tests changes in the text) and one sentence in lesson e: «نشانی یک بیت بیشتر از نیاز حافظه دارد. با ۱۳ بیت، جدولی کاملاً پر و بدون ردیف پایان پس از ردیف آخر به ردیف صفر برمی‌گشت و بی‌پایان تکرار می‌شد.»

**W3** `_39-f-tick.qmd` 40-52, self-test 3, exercise 6 and both answers; caption of tables 39.5 and 39.8. Now: an outside edge falls anywhere in the tick, therefore with an oscillator restarted at each start the phase is random, 1.8° on the bench and 133° at 3 T. Problem: the place of the edge inside the tick never enters the circuit. After the start is noticed everything counts whole ticks. Calculated with 4000 irregular starts (`phase.py`):

| Oscillators | bench | 3 T |
|---|---|---|
| transmitter and receiver restarted by the same start | 0° | 0° |
| only the transmitter restarted, receiver runs free | all angles | all angles |
| each side has its own synchronizer and may notice the start one tick later | jumps of 6.1° | jumps of 460° = 100° |

Only the third case hides on the bench and shows at 3 T. It is also the case of self-test 3 of lesson i. Uniform /√12 describes none of them. Paste instead of «اگر شروع از بیرون بیاید …» with its equation:

«اگر فرستنده و گیرنده با **یک** پالس شروع با هم صفر شوند، دیر یا زود دیده شدن لبه اثری ندارد: پس از آن هر دو گام‌های یکسان می‌شمارند. خطر وقتی است که هر کدام لبه بیرونی را خودش بگیرد، مثلاً روی دو برد. آنگاه گاهی یکی از آن‌ها شروع را یک گام دیرتر می‌بیند و فاز همان سطر می‌پرد: ۶٫۱ درجه روی میز و ۴۶۰ درجه، یعنی ۱۰۰ درجه پس از یک دور، در ۳ تسلا. اگر این در نیمی از سطرها رخ دهد، انحراف معیار فاز ۳٫۱ درجه یا ۰٫۰۵ رادیان روی میز است، کمتر از مرز گروه، و ۵۰ درجه در ۳ تسلا.»

Caption of table 39.5: «سطرهای اول و دوم فقط وقتی مهم‌اند که فرستنده و گیرنده در لحظه‌های جداگانه از نو آغاز شوند.» Table 39.8: «درجه‌ها برای وقتی است که نوسان‌ساز فرستنده و گیرنده جدا از هم از نو آغاز شوند؛ در طرح ما چنین نیست.» The guess box and the sentence «یک گام در میان» need the same condition («نوسان‌ساز فرستنده هر بار با پالس از نو آغاز می‌شود و گیرنده با شروع سطر»). Key idea: «… که فرستنده و گیرنده آن لحظه را جدا از هم بشمارند.»
Self-test 3, answer: «پرش فاز آنجا فقط ۶٫۱ درجه است.» Exercise 6, add to the question «فرستنده و گیرنده روی دو بردند»; answer: «هر برد لبه نوار قلب را خودش می‌گیرد و نوسان‌سازش را صفر می‌کند. گاهی یکی شروع را یک گام دیرتر می‌بیند: ۶٫۱ درجه در ۵۰ میلی‌تسلا، ۱۰۰ درجه در ۳ تسلا. شروع داخلی با ساعت هر دو برد هماهنگ است و این اختلاف را نمی‌سازد. درمان: یک همگام‌ساز برای هر دو، و نوسان‌سازی که هرگز از نو آغاز نشود.» Replace «کاملاً پخش» by «پر از شبح».

**W4** `_39-j-more.qmd` table 39.6, first way, and `_39-d`. «نرم‌افزار ردیف‌ها را پیوسته می‌فرستد | مدار ساده» : the printed circuit cannot do this. After 8192 rows `have` never returns and rows can only be cleared when the run is over; it holds four image rows. Paste under the table: «مدار چاپ‌شده ما راه اول را فقط تا ۸۱۹۲ ردیف می‌تواند. برای ادامه، حافظه باید حلقه‌ای شود: مدار بگوید تا کدام ردیف را خوانده است و نرم‌افزار فقط روی خانه‌های خوانده‌شده بنویسد.»

## MISLEADING

**M1 (decides the opening)** `_39-g` 74, `_39-i` 22 and 38. The 0.1 ns belongs to the path «از پالس شروع به نشانی حافظه». With the chapter's own numbers that path is short: register, two LUTs, three wires, set-up: $0.53+2\times0.13+3\times0.5+0.57=2.86$ ns (the very «نیمه دوم» of lesson g). Margin **5.1 ns**, not 0.1; the rate would be once in about 10⁴³ years and the story would not happen. The netlist agrees: from `start` to the memory address there is one LUT. The slowest path is from memory to memory, which does not hesitate. The story needs three wires of 2.18 ns. That is possible (30 memory blocks spread over a small chip; from memory, not opened), but it must be said. Paste in lesson g:

«در مدار هادی کمترین حاشیه ۰٫۱ نانوثانیه بود، در مسیری که از پالس شروع به نشانی حافظه می‌رود. منطق این مسیر کوتاه است، ولی خبر باید به ۳۰ بلوک حافظه در سراسر تراشه برسد و ابزار، ثبّات ورودی را دور از آن‌ها گذاشته است: سه سیم، هر کدام حدود ۲٫۲ نانوثانیه. چون ۰٫۱ هنوز مثبت است، ابزار دلیلی برای کوتاه کردن آن‌ها نداشت.»

And in lesson i, where «بخت چیدن سیم‌ها» stands: «با سیم‌های ۰٫۵ نانوثانیه‌ای حاشیه همین مسیر حدود ۵ نانوثانیه بود و این عیب هرگز دیده نمی‌شد. عیب در طرح بود؛ چیدن سیم‌ها فقط آن را آشکار کرد.» Add to the list of teaching assumptions.

How sharp «۹ ساعت» is (one start per second, 2 ps, 8 ns): margin 0.05 ns 3.2 h; 0.1 ns 9.3 h; 0.2 ns 78 h; 0.3 ns 657 h. Window 1 or 3 ps: 19 or 6 h. τ 30 or 90 ps: 31 or 3.4 h. The formula and all printed numbers are right; «حدود» is right only for the assumed margin.

**M2** `_39-i`, «چرا کسی خبر نداد؟». «گزارش زمان‌بندی … پرسش دیگری را پاسخ می‌دهد» is right for the margin, but the tool is not silent. AMD's `check_timing` lists input ports without a stated delay (`no_input_delay`, UG835, opened), and the timing summary has a section of paths without a constraint (UG906, search text only). The reader must learn to look there. Paste: «همان ابزار فهرست دیگری هم دارد: ورودی‌هایی که زمان رسیدنشان به آن گفته نشده است. پین شروع در آن فهرست بود. حاشیه مثبت فقط درباره مسیرهایی است که ابزار زمانشان را می‌داند؛ هر دو فهرست را بخوانید.» Source: https://docs.amd.com/r/2024.1-English/ug835-vivado-tcl-commands/check_timing

**M3** `_39-i`: two effects are told apart only in self-test 2. (a) Several registers look at the raw wire themselves; ways differ by 0.5 ns: 0.5/8 = one bad start in 16, no hesitation needed. (b) One register hesitates and its late answer reaches some bits only: this makes the 9 hours. For (a) to give 9 hours the ways would have to agree to 0.24 ps. Paste after the table of the rate: «این با خطای دیگری فرق دارد. اگر خود سیم بیرونی، بدون ثبّات، به چند مقصد برود، هیچ تردیدی لازم نیست: کافی است لبه میان رسیدن به مقصد نزدیک و دور بیفتد. با نیم نانوثانیه اختلاف، از هر ۱۶ شروع یکی خراب می‌شود و همان ساعت اول دیده می‌شود. ثبّات اول مدار هادی این خطا را از میان برده بود و خطای نادر را گذاشته بود.»

**M4** `_39-i`, constants. Opened: Polzer, Virtex-4 (90 nm), figure 6.5, rising edge: first latch τ 46 to 48 ps with T_w 2.1 to 2.7 ps; second latch τ 87 to 92 ps with T_w 2 to 30 **femto**seconds; falling edge 36 to 42 ps, 0.14 to 0.45 ps. Resolution time counts from the normal clock-to-output delay, so putting the margin there is right, and P = T_w/T·e^(−t/τ) is the thesis's equation 2.1. Use is right. But the column 90 ps combines the slow τ with the window of the other latch, about a hundred to a thousand times too pessimistic: say so. The writer gives no reason why an older chip may stand for the board's. I found **no published τ for the 7 series**: the ASYNC 2016 slides on Kintex-7 show only normalized values and a larger spread from place to place than at 90 nm. Paste under table 39.7: «برای نسل تراشه این برد عدد منتشرشده‌ای پیدا نکردیم. ستون آخر عمداً بدبینانه است: کندترین $\tau$ را با پنجره بزرگ‌تر ترکیب می‌کند. در دما یا ولتاژ دیگر هم $\tau$ عوض می‌شود.»

**M5** `_39-i`, the cure is not complete. Missing: (1) the input must stay high longer than one tick, or the edge may fall between two ticks and be lost; (2) the synchronizer leaves one tick of uncertainty. Paste after the code: «دو شرط می‌ماند. پالس بیرونی باید از یک گام بلندتر باشد، بهتر است چند گام؛ پالس کوتاه‌تر ممکن است میان دو لبه بیاید و برود و هیچ‌گاه دیده نشود. و لحظه شروع تا یک گام نامعین می‌ماند: لبه بیرونی هر جای گام بیفتد، مدار آن را در لبه بعد یا یکی پس از آن می‌بیند. برای قلب یا نفس، ۸ نانوثانیه هیچ است؛ برای فاز هم، چون همه خروجی‌ها و گیرنده از همان لحظه می‌شمارند.» In `_39-h` change «همیشه سه است» to «برای همه لبه‌ها یکی است، اگر لبه را از نخستین گامی بشماریم که مدار آن را می‌بیند».

**M6** `sequencer.v`, power-up. «مدار پس از روشن شدن هم با فرمان توقف به همین حالت برده می‌شود»: until that command the outputs have no defined state in the text of the circuit. In my gates with random start values the gain bit was on in one of three. A Xilinx chip normally starts registers at 0 (from memory): gain off, but also **protection diodes off**, against `reset_state` of chapter 38 and the lesson's own SAFE. Write `output reg [95:0] out = 96'h2` and `run = 1'b0`; Yosys accepts an initial value. Paste: «مقدار آغازین خروجی هم در متن مدار همین حالت است. پیش از بار شدن سفت‌افزار هیچ‌کدام از این‌ها وجود ندارد؛ آنجا فقط مقاومت‌های روی برد و قطع بودن بهره در خود تقویت‌کننده می‌ماند.»

## UNCLEAR

**U1** `_39-e`, loss of the computer. An empty table stops the run, but if the computer fails after all rows are written the circuit plays on to the end row. Paste: «اگر رایانه از کار بیفتد، مدار ردیف‌های رسیده را تا آخر اجرا می‌کند و سپس می‌ایستد. توقف زودتر کار زنجیره سیمی است.» Order of gain and diodes in the table is right (diodes on before gain, gain off, diodes off after the ring-down).

**U2** `_39-g`, path of six LUTs. In the netlist: 5 LUTs and a carry chain of 3 cells; with 0.5 ns per wire and an assumed 0.5 ns for entering the chain 7.5 ns, against 7.31 printed. The estimate is good; with 1 ns per wire it is 11 ns. All DS187 values (2.46, 0.89, 0.13, 0.53, 0.11, 0.57, grade −1) are right. Paste: «ابزاری متن‌باز همین مدار را با پنج جدول منطقی و یک زنجیره کوتاه جمع ساخت؛ شش جدول برآورد خوبی است. طول سیم‌ها هنوز فرض است.» The report also subtracts a clock uncertainty, which the invented sample leaves out; half a sentence.

**U3** `_39-d` 78 and `_39-z` «آنچه این وارسی نشان نمی‌دهد», `_39-j` «آزمون‌های قوی‌تر». Now outdated: «هیچ شبیه‌ساز رایج یا ابزار ساخت مداری روی این پرونده‌ها اجرا نشده است». Paste when the coordinator has repeated it: «ابزار متن‌باز [Yosys]{.ltr} همه پرونده‌ها را بدون هشدار خواند و به دروازه‌های منطقی تبدیل کرد. همان ۲۴۳ جدول روی این دروازه‌ها هم با قاعده‌ها یکی بود. ابزار همچنین برای **هر** جدول ممکن ثابت کرد که پس از یک فرمان توقف، بهره بدون اجرا هرگز وصل نیست. چیدن روی تراشه، زمان مسیرها و رفتار برد واقعی همچنان وارسی نشده است.» The example of lesson j is then no longer a wish but a result. After W2 and M6 the runs must be repeated.

## WISH

- **S1** From the old text: tell the tool about the pin (a limited delay to the first register, not a blanket exception) and that the two registers must lie close together. One sentence beside `ASYNC_REG`. UG901 supports «زنجیره دست‌نخورده»; that it also places them together I did not read there.
- **S2** Dropped without a new home although the plan names lesson i: carrying a one-tick pulse to a slower clock (turn a bit over, look for the change), and a buffer between two clocks. Two sentences after Gray code; chapters 40 and 41 need them for processor to circuit. The inputs `delay`, `ignore`, `limit`, `row` come from the processor: say they must be at rest while `arm` or `write` is on.
- **S3** Trigger **output** (console starts another instrument) and retrospective sorting were in the old chapter and I found neither in 17, 41, 42 or 45. One sentence each in h.
- **S4** `marga`: the last commit (13 April 2026) only changes the licence to MIT; the one before is of January 2023. Write «باز و در دسترس است؛ آخرین تغییر، در آوریل ۲۰۲۶، فقط مجوز آن بود». The other statements (24 buffers, 122.88 MHz, no loops, zero handled apart, four registers, time limit and wait-for-ever) are in the files.
- **S5** Electrical side of the outside wire: level the pin tolerates, and separation from the patient's instrument is not the subject of this circuit. One sentence in h.

## Questions 4 to 7

- **Safety:** no sentence promises safety. The warning, «ناظر مستقل بیرون می‌ماند» and the clock sentence are good. Weak spots are only M6 and U1.
- **Constant and changing delay:** three constant ticks harmless, alternate ticks a ghost at half the field: right, under the condition of W3. Thin slice and shifted echo from 15 µs: right.
- **State of the art:** short, honest, only opened files. Old RFSoC, 7 T and head-gradient lists rightly gone.
- **Dropped rightly:** VHDL twin, «10 µs larger than the readout», the old engine (1 event of 3, confirmed), Python server, 125 MS/s.
- **Handover, add:** for 40: `sequencer_checks` (what was checked, what not), `loopback` of the outputs against equation 39.1, `trigger_edge_uncertainty` one tick; for 41: `table_words` = bit layout of table 39.3, `rows_max` 8192 with an end row always, `late` and `empty` must mark the data invalid, no second start before `run` is 0; for 42: first wait may be 0, others at least 1, events of one tick are one row, output 2 ticks after the start, gradient 1 more; for 55: `power_up_state`, test list of table 39.4 plus the full table, `external_inputs_rule` one synchronizer per wire and one fan-out point. `start_edge_uncertainty` says «earlier or later»: it is later only.

## Numbers recalculated and right

34.4 s; 0.52 ms; 6.1°, 460°, 0.025°, 0.029°, 0.36°; 15 µs, 0.8 %; 7.31, 0.69, −1.41, 5.59, 2.86, 2.41, 4.02, 2.09, 3.02 ns; 3.66 ns and 273 MHz; 1.93 MB, 128 KiB, four rows; 1/4000, 0.119, 3.0·10⁻⁵, 9 h; table 39.7 completely; 108 ps per factor ten; 1.04 million, 10 and 95 days, 12 h; 963 ps; 4.2·10⁻⁷, 660 h; 333 and 200 µs; example 1; 345 µs.

## Not checked

No simulator with undefined values, no vendor tool, no board. Beer 2010 (Xilinx τ of three generations) could not be opened. How AMD's report on clock crossings treats a bare input pin: not found in the opened pages. Prints seen as overview sheets and the first page only, pages 31 to 42 not looked at. The wrong start from row 768 I followed by hand (first change after 125 ticks, 1113 µs of pulse left), not in the netlist.
