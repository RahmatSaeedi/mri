# Chapter 48: plan

Title: «بازسازی سریع برای جسم متحرک: سن تصویر، حافظه و پردازنده».

## The chapter in four lines
- Opening puzzle, one quantity: the calculation step falls to a seventeenth (335 to 20 ms), the tube lags 43 instead of 59 mm. Where is the rest of the time, and what makes the largest lag in the experiment less than 10 mm? Quantity: age of the image (lag = speed x age).
- Deciding fact: rest of the scan after the middle line and the time until the next image, 766 of 1177 ms (a, i).
- Answer: 32 lines, middle line last, work done before and during the scan: largest age 183 ms, 9.2 mm, without the graphics processor (j).
- Published: `companion/ch48/expected/handover.json`.

## Items of the book plan
See `ch48-coverage.yml`.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a | how old is an image? | five steps add up, from the middle line | the image shows "now" | time line | image age |
| b | which step pays? | Amdahl | twice the threads, half the time | curve | Amdahl's law, thread |
| c | why is the same sum ten times slower? | bytes and their places in the cache, not operations | operations decide | grid | cache, bandwidth, roofline |
| d | what must wait for the last line? | earliest possible moment | reconstruction starts after the scan | two rows in time | |
| e | is a fast program real-time? | throughput is not age | fast = real-time | queue | throughput, batch, Little |
| f | when does the graphics processor win? | collect + copy + start + calculation | always faster | bar | GPU, work item |
| g | how many bits? | rounding against noise | more digits, better image | table | floating, fixed point |
| h | and the FPGA? | ticks / clock | always faster | circuit | |
| i | can the scan be late with zero calculation? | order and number of lines | four times the images, a quarter of the age | two orders | sliding window |
| j | answer | scan first, then early work, then processor | | two time lines | |
| k (suppl.) | field map in the model | reference instants | | four images | time segmentation |
| l (suppl.) | real chains | reconstruction < 10 % of the delay | | table | |

## Knowledge inventory of the old chapter

| Item | New home |
|---|---|
| latency, throughput, jitter, soft and hard real-time | a, e; definitions of deadline and jitter: duplicate of 41 |
| percentiles, tail factor | e (largest value, not mean), j; factor deleted (no source) |
| Little's law, pipeline model | e, derivations 2 and 3 |
| roofline, intensity, worked pointwise product | c, example 2 |
| hierarchical roofline | c (cache against main memory) |
| intensity of gridding | f in words; numbers were not checked, deleted |
| occupancy, warps, blocks | f (groups); vendor vocabulary deleted |
| divergence, gather and scatter | f |
| NUFFT width and oversampling | duplicate of 44 |
| pinned memory, streams, overlap | e (stages at the same time); vendor calls deleted |
| kernel fusion | c, three products |
| Linux tuning, jitter | duplicate of 41 |
| why FPGA | h, table |
| fixed point, bit growth, cumulative noise | g, derivation 4 |
| FIR circuit | replaced by the weighted sum; filters: 36 |
| pipeline FFT, transpose memory | h (memory between the transforms) |
| case study, interventional budget | j, example 1, exercise 6, with measured numbers |
| state 2023 to 2026 | l, only opened sources |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| thresholds of 100 to 200 ms for interactive work | no source | measured effect of lag on people | mackenzie1993lag |
| tail factor 1.5 to 2.5 | no source | own scatter printed | measured |
| overlap of transfer and calculation "hides" the delay | it raises throughput; one image still passes all stages | said and calculated | e |
| cardiac budget | invented numbers | measured chain | j |
| FIR module: output `acc[39:24]` | wrong bits: 0.5 comes out as 32/32768 = 0.001 | circuit with rounding and end of scale | test |
| CUDA and CuPy listings | never run | OpenCL, run and tested | companion |
| slow column sum explained by the size of the table (round one of this rewrite) | one column fits in the cache; row length 4096 is a power of two | same sum with row length 4112: about 3 instead of about 10 times | measured |
| FPGA delay advantage as a general fact | one circuit needs 4.2 ms (calculated) for the sum alone, the whole way of the card 5 to 9 ms | table with ticks | h |
| list of products and trends | unsourced | three opened sources | l |
| Amdahl's law "from chapter 5" | not there | taught here | b |

## Programs, and the second route
`chain.py` (against the drawing at rest), `card.*` (against the processor), `combine.v` (against whole numbers and Yosys), field model (against the exact sum), age (clock against place of the tube). Stored clock values: `expected/measured.json`, only by hand with `measure.py`.

## Symbols
$T$ age, $v$ speed, $d$ lag (in k also data $d(t)$, chapter 46), $p,s,S$ Amdahl, $W,Q,P,B$ memory, $N,\lambda,T_{\mathrm c}$ Little ($T_{\mathrm c}$: time in the chain, not the age), $b$ images per batch, $b_l$ factors, $\sigma,q$ noise and rounding.

## Decisions against the task message
- This computer HAS a usable graphics processor (no NVIDIA card, but OpenCL), so its times are measured, not modelled.
- Goal judged by the largest age, not by the mean.

## Not done, and why
- 30 rounds of an iterative reconstruction on the card: estimated only, said so.
- Circuit not placed on a chip; randomised SVD (plan of chapter 3) not taught: no lesson needs it.
