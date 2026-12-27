# Chapter 39: plan

## The chapter in four lines
- Opening puzzle: a sequencer on the desk plays the table without a fault for a day when it starts itself. When an instrument with its own clock starts each row, about once in nine hours a pulse begins in the middle of its shape. Simulation and the timing report of the tool say: no fault.
  **What makes this rare wrong pulse, why do simulation and the timing report not show it, and what must change?**
- Clues that exclude rivals: with internal start never (so not the table, not a slow path); the wrong pulse begins at a row in the middle (so not an extra start from noise or bounce, which would play from row 0); rare and irregular.
- Facts that decide it: registers change together only if their inputs are at rest around the tick; one hesitating register feeds 14 others over different ways; margin 0.1 ns.
- Answer: two registers in line, nobody else looks at the first; the settling time grows from 0.1 to about 6 ns and the rate falls by e^(-dt/tau).

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-together | Program or circuit? | everything at once at each tick | HDL is a fast program, line by line | swap; parts of the chip |
| b-counter | What does a counter do tick by tick? | result of a register one tick later; >= not == | lamp on at 5 | table to fill; wave diagram |
| c-memory | Who asks for the next row, and when? | the memory needs the next address | read address, get row at once | two tables |
| d-sequencer | The complete circuit | few signals decide, all outputs in one row | complicated state machine | block diagram |
| e-tests | Which test finds which fault? | break the circuit on purpose; safe state | an ordinary table is a test | table faults/tests |
| f-tick | What does one tick cost? | constant harmless, changing harmful, only where phase is counted from it | 8 ns is always nothing | table |
| g-path | Why not faster? | longest path between two registers; margin | faster chip = more in a tick | path with parts |
| h-outside | How does the heart start a row? | edge, delay, ignoring time, time limit | connect the wire | time axis |
| i-answer | Answer | hesitation, exponential, two registers | noise | fan-out; curve |
| j-more (suppl.) | loops or full table; oscillator; published firmware | | | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| determinism, jitter | ch38; f |
| setup, hold, longest path, constraints | g, derivation 2 |
| processor and programmable part | a |
| event word 64 bit, sequencer Verilog | d (rewritten; the old one stops after its first event) |
| VHDL twin | dropped: the same circuit and the same fault in a second language; one sentence in a |
| gradient player, slope | e (ramp.v) |
| memory budget | d, j |
| oscillator, tuning word, spurs, CORDIC, dither | ch36; j keeps table and one-tick delay |
| RF spoiling accumulator | ch16; j one sentence (phase as offset in the table) |
| gating: R-R, T wave, delay, retrospective | h; ch17, 45 |
| input circuit, debounce, edge | h, i |
| MTBF | i, derivation 3 |
| clock domain crossing table, toggle | i |
| latency budget, parallel engines | d, j |
| phase noise integral | ch36 |
| verification: random, assertions, formal, hardware in loop | e, j |
| testbench | companion |
| present state | j |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| sequence_engine and its printed output | takes the old row one tick after the event, then waits for a past instant: only the first event | next address goes to the memory | companion c_memory, old/sequence_engine.v |
| time counter stops while fetching | one tick lost per event | age counts through | d_row: 15.1 us in one row |
| comparison with == | a missed value waits 2^32 ticks | >= and a flag | b_counter, e_tests |
| outputs not cleared at the end | last values stay | one safe state for end, stop, empty | e_tests |
| "10 us is larger than the whole readout of 1.024 ms" | false | left out | hand |
| MTBF with tau 0.05 ns presented as the chip's | assumed | measured on an older chip, table of three values | polzer2013 |
| MaRCoS 125 MS/s, Python server on the board | 122.88; server in C++ | corrected | marcos2023 |

## Method
The printed files are read and played by `minisim.py` (small subset, refuses what is ambiguous); `model.py` states the rules without Verilog. Round two: `check_yosys.py` (optional, Yosys 0.72) reads all files, compares the gates of sequencer.v and gate.v with the rules and proves named properties.

## Terms taught here
FPGA, hardware description language, Verilog, look-up table, longest path, slack, setup time, pipelining, metastability, synchronizer, block memory, Gray code.
