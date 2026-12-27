# Chapter 42: plan

## The chapter in four lines
- Opening puzzle: one file, five slices, eight echoes for each excitation. The simulator that reads the file gives five good images. The table that Hadi's interpreter writes, played in the simulated console and fed to the same simulator, gives good images at 0 and 15 mm and dark, ghosted ones at 5, 10 and 20 mm. **Which number of the file did the interpreter read differently, and how would it have been found on the desk, before a magnet?**
- Clues that exclude rivals: the blocks of the slices differ only in the columns frequency and phase (so not the gradient delay, not eddy currents, not the receiver); 15 mm is healthy and 5 mm is not (so nothing that grows with the distance); the single-echo file is good everywhere (so the slice lies in its place); the long loop test of chapter 40 passes (phase alike in all rows, so not an oscillator that runs freely); limits not broken; slices measured one after the other (no cross-talk).
- Fact that decides: the file counts the angle of the offset frequency from the START of the shape and the author has put -2 pi offset x (start to centre) into the phase column; the interpreter counts from the CENTRE (the rule of chapter 38 for the group's own tables). Error 2z/5 turns (90 pulse, whole for contiguous slices, hidden) and 2z/7.5 turns (refocusing): 1.33, 2.67, 4, 5.33 turns.
- Answer: refocusing pulses turned by 120 degrees against the condition of CPMG; first echo unchanged (0.78), second 0.55 instead of 0.87, image 0.53 of the brightness. Repair in the interpreter, not in the file (test_two_repairs).

## Disagreement with the coordinator's proposal
Free-running oscillator against phase from the pulse start (idea 2 of the task) is already the opening puzzle of chapter 38, with cure, and lesson f of chapter 40 tests for it. A second telling would teach nothing. The new puzzle uses both finished rules (38: count from the centre; Pulseq: count from the start): each right alone, wrong together. That is the subject of the chapter: a contract, not a calculation.

## Heart
A newcomer believes that a file which runs in the simulator and passes the timing check does the same on a machine. The file is a list of physical wishes with units, zeros and rules of counting in a specification. Clock, calibration, delays, limits and the filter of the receiver come from the machine. The test that finds a wrong translation compares the recorded output with the wish, event by event, by a second reader.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-owner | What does the file fix, and who decides the rest? | wishes with unit and zero; machine numbers are absent on purpose | everything is in the file | three sources into one table | sequence interpreter |
| b-line | What happens to one line of the file on its way to the coil? | five steps by hand: 390625 Hz/m to 16427 | the interpreter copies | one ramp in 31 steps | |
| c-clock | Where do 0.2 ticks go? | round instants, not waits; edge, centre of a step | too small to matter | lateness against time | |
| d-units | Which numbers are missing for volts and amperes, and which limits must be checked again? | scale of today; PyPulseq knows only what it was told; heat, memory | passed there, passed here | table | |
| e-delays | Three delays: what does each spoil, how is it measured? | area between command and current; late gradient is no shift but a phase, in a train a loss | a late gradient shifts the image | command and current | |
| f-receive | From sample back to the echo: where is zero? | time of a sample from the dwell of the filter that was used | the console delivers what the file orders | one axis, four rows (hardest picture) | |
| g-record | Which test sees a wrong translation without magnet? | ladder; record against wish; what each does not see; choose the place | the long loop test is enough | ladder, matrix | |
| h-answer | Answer | two rules of counting | gradient delay | two straight lines of angle, echoes | |
| i-read (suppl.) | What is stored how, what must a reader refuse? | shape as differences, version, required extensions, signature | | table | |
| j-state (suppl.) | Who could read what in December 2026? | table with date | "runs everywhere" | table | |

## Knowledge inventory (old chapter)
| Item | New home |
|---|---|
| Hz/m, Hz as units, block pulse | b; 19 |
| structure blocks/events, example of a file | a, i; 19 |
| table of sections, versions | i, j |
| compression of shapes, example ramp | i |
| raster, dead times | c, d |
| extensions, labels, rotation, soft delay | i |
| signature | i |
| gradient echo in PyPulseq, TE budget, slice gradient, spoiling | 14, 16, 19; here the train's author program, d |
| check_timing, report, definitions | d, g |
| six tasks of the interpreter | a to f |
| delay, echo shift, FIR and CIC | e, f |
| calibrations gradient, transmitter | d; 41 |
| 122.88 MHz, absolute against cumulative | c |
| MaRCoS script | j (the old one called arguments that do not exist: removed) |
| table of symptoms | e, g (matrix, calculated) |
| bipolar echoes, eddy currents | e (link 15, 45) |
| first signal, linewidth, order of bring-up | 55; ladder in g |
| ISMRMRD, SNR, Rayleigh, NEMA | 43, 56, 60: one link |
| state and history | j |
| what is not in the format | a |
| receiver phase follows the pulse (RF spoiling) | examples |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| format 1.4 is current | 1.5.0 Feb 2025, 1.5.1 Aug 2025, 1.5.2 April 2026 | j | specification |
| trapezoid times "in ns", 100000 | they are microseconds: factor 1000 | b | specification |
| a flag marks compressed shapes | none: uncompressed if the stored count equals the number of samples | i | specification |
| rotation as 3 x 3 matrix | quaternion | i | specification |
| signature protects | finds accidental change only | i | own reasoning; specification |
| `"\n".join(report)` | fails: entries are no strings | not printed | run with 1.5.0.post2 |
| MaRCoS script with `adc_pad`, `orientation`; grad_max in Hz/cm | arguments do not exist; Hz/m | removed; marga_pulseq named with date | source of marga_pulseq 0.2.2 |
| "the same file runs unchanged everywhere" | version, frequency offsets, extensions, raster, limits | a, j | sources of three interpreters |
| gradient delay shifts the image | constant delay: linear phase in line-by-line imaging | e | chapter 38, calculation |
| 125 MHz board with 122.88 MHz clock | two boards | c | chapter 40 |
| Kellenberger 2016 as origin of Pulseq | Layton 2017 | j | opened abstract |
| gamma 42.576 | 42.577; PyPulseq's default 42.576 must be set | d | data/constants.yml, Opts() |
| delay of the filters as one constant of the console | depends on the dwell: 160 us at 50 us, 64 us at 20 us | f | chapter 36, receiver_setting() |

## Programs, and the second route
make_files.py (author), interpreter.py (reader, table, limits, replay, wish), train.py (Bloch), compare.py (record against wish, faults), bench.py (hand numbers). wish() is written from the specification and shares no function with translate(); both share the reader and the numbers of the machine (said in the text). Angles also by formula 2z/thickness.

## Not done, and why
Nothing ran on a console. No first signal (55). No quality checks of data (56), no storage (43).
