# Chapter 41: plan

## The chapter in four lines
- Opening puzzle: Hadi's control program runs against a simulated console. Same sequence file in the morning and after lunch; another object. Morning right, afternoon image half as bright with the same noise, no error message. After a restart of the program, same file, same object: right.
  **Why did the image become dark, why did the program report no error, and what must change in the program?**
- Clues that exclude rivals: noise equal (not the receiver gain); restart cures it (not the object, not the file); the number of the morning used on the second object would make the image 1 % brighter, not dark (angle 80 degrees); an empty buffer leaves a mark. The stop key was pressed once during preparation.
- Facts that decide it: the number for 90 degrees is not in the file; limits ask only "too large?"; playing back uses the same number; an answer comes after its pulse, also after a stop; a series that was cut has no top.
- Answer: stop emptied the list of pulses; the late third answer found the list empty and declared the series finished with 6000 instead of 22000: 24.5 degrees, 47 % of the brightness. Repair: named states, run number on every answer, validity tied to the object, top must lie inside the series.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-translate | Is the file the table? | physical units + data of machine and object -> numbers | the software passes the file on | two inputs, one table |
| b-limits | What does the check before the first pulse see? | only the questions on its list; also sums over the train | green means right | ramp / rotated axes |
| c-layer | How do we find faults of the translator without a machine? | same commands, two consoles; play the table back | simulated = tested | layer |
| d-deadline | How late may the computer be? | worst response < content of the buffer | a faster processor | time line of three jobs |
| e-react | Follow the breathing | the delays add up; error = speed x delay | average delay counts | true and late path |
| f-ninety | Which number gives 90? | the top is flat: fit the whole curve; series must contain the top | the largest signal | curve |
| g-order | In which order? | a change makes later settings invalid | any order | chain |
| h-states | What is the program doing now? | state x event table | arrows of the normal way | state diagram |
| i-orders | Stop before the answer, or after? | same events, other order; run number; test all orders | test it a few times | two time lines |
| j-answer | Answer | | | right image |
| k-lock (suppl.) | Why does the urgent job wait for the unimportant one? | priority inheritance | more important = first | time line |

Order: before the scan (a to c), during (d, e: computer lateness as suspect falls), preparation and memory of the program (f to i), answer. The table of the afternoon was not stored, so nobody can simply compare it.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| three layers, clock hierarchy, deadlines | ch38; d |
| compiler stages, IR analogy | a, b; companion compiler.py |
| rounding drift | ch38; a one sentence; c (fault "waits rounded") |
| slew, ramp, trapezoid | a |
| RF energy, FSE 65 units | ch14, 37; b names who watches |
| event budget, streaming, loops | ch38, 39; a, d |
| hardware abstraction, two implementations | c |
| state machine, code | h, i |
| prescan: frequency, transmit gain | f, g |
| latency, jitter, schedulability | d |
| Liu-Layland bound | replaced by the response time of each job (exact for this case) |
| causes of lateness in Linux, tuning, cyclictest | d (short list with the kernel's own document) |
| RTOS product list | dropped: survey of products |
| priority inversion, Pathfinder | k |
| latency chain, two-level buffer | e |
| gating | ch39 (pulse of the heart); e |
| navigator, prospective correction | e; rotation matrix in b; ch45 |
| adaptive SAR | ch37 |
| bSSFP budget | exercise |
| open stacks, Pulseq | ch40, 42 |
| AI in the loop, CUDA graphs | dropped: no opened source; one exercise on worst case |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| gradient raster of Pulseq 1 us, RF 0.1 us | 10 us and 1 us are the usual values | bench: 10 us and 1 us | pulseqspec, ch39 |
| dwell = 1/(2 BW) with BW = +-64 kHz: 7.8 us | with +-64 kHz the bandwidth is 128 kHz, dwell 1/128 kHz = 7.8 us is right only if 2 BW is that; symbol ambiguous | not repeated | hand |
| amplitude of transmitter 16 bit clamped at 65535 for 32767 scale, silent | silent clamping hides a wrong pulse | refuse, never clamp | compiler.limits |
| old compiler turns the switch one tick after the pulse, ignores diodes and delays | wrong order of ch35/38 | gain off with the pulse, delays subtracted | ch38 |
| old state machine: calibration has no stop; PRESCAN + abort raises an error; emergency_stop sets FAULT without waiting for the outputs | the very case of this chapter | table with stop from calibration and run, state "stopping" | states.py |
| "from every state a way to the safe state is proved" | code shows a command, not the reply of the hardware | separate state until outputs report off; wired stop does not depend on it | h |
| transmitter calibration "maximum of the signal" | flat top: usual error 7 % for one point, 0.8 % for the fit | fit | prescan.py |
| feedback delay "at least the worst lateness of the host" as a fundamental bound | only for commands that queue behind the buffer | sum of the chain; short separate path | e |
| cyclictest table (3, 40, 250 us ...) | no source, invented | measured values of ch38 and Adam 2021 | adam2021linux |
| gating simulation with 20 us deadline | nobody needs 20 us for a heart beat | error in mm from speed and delay | e |
| PREEMPT_RT "patch" to be installed | in the main kernel since 6.12 (x86), a build option | stated with the version | linux2026rt |
| Pathfinder: "bug caused repeated resets", fixed by inheritance | right; added: seen before launch, not reproduced | | reeves1997mars |
| flocra | renamed marga | not named here | facts |

## For other chapters
- 42: file -> table needs the number for 90 degrees and the machine data; store them with the image. 43: answers carry run, object and row number. 45: breathing numbers. 58 to 62: list of all orders of events, Therac-25.
