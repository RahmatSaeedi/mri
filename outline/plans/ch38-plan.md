# Chapter 38: plan

## The chapter in four lines
- Opening puzzle: on paper the computer starts each row, a card plays it, both oscillators run from one crystal. Start delays measured on a real computer go into a simulated scan: the central slice is perfect, the slice 20 mm higher is smeared.
  **Which part of the console spoils the slice at 20 mm, and what must change so that every slice is like the central one?** (Like the central one: object in its place, usual phase error from row to row at most 0.1 rad.) Position of the slice is always "at 20 mm", never "the 20 mm slice" (that is a thickness): «برش دور از مرکز».
- Facts that decide it: computer up to 44 ms late; permitted time 0.1/(2 pi f), f = difference of frequency of the two things that belong together; one clock does not keep two frequencies in phase.
- Turn in the middle (c-table): exact counting removes the smear, but the object is shifted by 32 mm; so lateness alone was not the cause.
- Answer (i-phase): the transmitter oscillator at f0 + delta ran freely; the pulse phase is -2 pi delta t_p. Reference stays at f0, the angle of delta is counted from the centre of each pulse. Test: with that, late starts do no harm to the image.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-late | How late is an ordinary computer? | worst case, not median | fast means punctual | share of later starts |
| b-tolerance | How late may each event be? | 0.1/(2 pi f) | one number for all | logarithmic axis |
| c-table | Who plays the sequence? | table and counter; round times | faster computer | slow and exact part; half repair |
| d-clock | Three good crystals? | one clock and one start pulse; constants cancel, changes do not; a steady drift is not judged by the limit for random errors | 1 ppm is nothing | clock tree |
| e-pulse | How do numbers become a pulse? | I and Q; rotation is frequency | more bits | arrow; second slice from stairs |
| f-axis | When must each command leave? | time in the body minus path delay | send all together | one time axis |
| g-contract | What does a cable promise? | absence of a signal must be safe | voltage range is enough | table |
| h-stop | What if the console errs? | two supervisors apart from the table, one common stop line; no promise of safety | software check | stop chain |
| i-phase | Answer | phase counted from the pulse centre; also refocusing pulse (twice), receiver offset, Pulseq (from the start) | the computer alone is guilty | three images with phases |
| j-data (suppl.) | When do data rates decide; what do published consoles do? | | | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| console blocks, slow and fast part | c, map |
| event table, event size, loops | c, j |
| Verilog sequencer | faults in h; new circuit in chapter 39 |
| clock tree, synchronization, multi-board alignment | d |
| DDS, tuning word | chapter 36; use in e |
| I/Q modulation, imbalance | e |
| latency compensation | f |
| phase coherence, frequency switching | i; derivation 3 |
| jitter | chapter 36; difference step/repeatability in d |
| digital receiver chain | chapter 36 |
| interface table | g |
| safety, interlock, watchdog | g, h |
| data rate, memory | j |
| open consoles, state of the art | j; chapter 40 |
| Python compile | c, tools |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| Verilog counter | wait 0 gives 2^32 - 1 ticks; outputs stay after the last event; reset leaves pulse and gradient | shown as a hazard; repaired in 39 | test_zero_wait_of_old_counter |
| Python table: `unblank` | the name was ambiguous: it is the line of the T/R switch and preamplifier, `tx_gate` is the amplifier; the old table was consistent | gain on, pulse, gain off, diodes off, receive, with the names of chapter 35 | f-axis |
| rephasing area of the slice gradient | four times too large | half of the plateau | program |
| readout prephase 1000 us for half a readout of 1280 us | echo 280 us early | not repeated | hand calculation |
| tuning word 4,315,099,955 of 32 bits for 123.456 MHz at 122.88 MS/s | larger than 2^32, above Nyquist | left to chapter 36 | hand calculation |
| event of 12 bytes | own field list gives 16 | 16 | j-data |
| CIC filter without linear phase | its coefficients are symmetric | chapter 36 | |
| channels must start within 0.11 ns of each other | a constant offset is in the sensitivity map | only changes count | d-clock |
| MaRCoS 125 MS/s; a console on RFSoC as turning point; MRI4ALL built in a few days | 122.88 MHz; no console found; overstated | corrected or left out | marcos2023 |

## Terms taught here
console, operating system, real-time, event table, sequencer, buffer, digital-to-analog converter, loopback test, interface, fail-safe, watchdog timer, interlock, phase coherence.
