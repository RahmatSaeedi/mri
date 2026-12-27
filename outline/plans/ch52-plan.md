# Chapter 52: plan

## The chapter in four lines
- Two preamplifier boards with one circuit diagram and the same parts: A is quiet, B shows a line of 8 times the noise of one image column at 2126.4 kHz.
  **Which path for the unwanted current exists in B that the diagram does not show, and how is the line calculated from the shape of the copper?**
- Clues that exclude rivals: frequency moves by 5 x (converter); swapped parts, cable and converter: line stays with the board; three samples of each: not solder; equal gain; 50 ohm instead of the coil, outside the magnet: not pickup.
- Answer (j-answer): a slot of 37 mm in the ground plane; both return currents go round its end. Transfer impedance 1.06 -> 54.4 mohm. 1.16 mA x 31.1 mohm / 9.4 ohm x 54.4 mohm = 148 nV rms against 18.4 nV: 8.0. Board A: 0.16.
- Final design: whole plane, converter outside the magnet with a choke, linear regulator on the board, no ferrite, no nickel, can with a capacitor at the wall.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-trace | What does a copper line add? | resistance and inductance | the diagram is the circuit | layout |
| b-return | Where does the current come back? | least resistance, then least inductance | the shortest way; ground is zero volts | three calculated maps |
| c-slot | What does a slot do? | two returns share the end of the slot | cut the ground to separate circuits | maps A and B |
| d-cap | Where does the 2 MHz current come from? | a capacitor is a loop | more microfarads, a second small one | impedance |
| e-loops | What does the gradient induce? | area; a ground wire may shrink or make a loop | more ground is better | table |
| f-shield | What does a box do? | nothing at 50 Hz, much at 2 MHz; wires carry noise in | shielding is a metal box | wire through the wall |
| g-magnet | What may sit beside the coil? | moment / distance cubed | every trace of nickel is a disaster; ferrite always saturates | tables |
| h-safe | Where does the group stop? | two distances; no mains, no person | one safe distance; a battery makes it safe | two distances |
| i-make | What does the rules check see? | connections and widths, not the return path | the check says the board is good | section |
| j-answer | Answer, final design, order of tests | | | tables |
| k-line (suppl.) | When is a trace a transmission line? | edge against travel time | clock frequency decides | table |

## Provisional numbers
None of chapters 31 or 39 is used. Handover values used by name: ch08 skin depth, ch11 Larmor frequency, ch29 slew rate and gradient, ch32 loop resistance, ch33 coil voltage and current, ch36 noise and bandwidth.

## Contradicted suggestions of the task
- "Ferrite saturates at 50 mT": depends on shape; compact core 150 mT, long rod parallel to the field near saturation. Taught with a table.
- "Eddy currents in the plane spoil Q": for the bench solenoid (96 ohm) Q stays 47; the tuning moves by about 1 kHz.
- KiCad project left out: no kicad-cli and no running Docker here; commands are printed as not run.

## Knowledge inventory
See ch52-coverage.yml, rows x1 to x9. Dropped: pcbnew script (interface deprecated), QFN and cavity resonance of via fences (no use at 2 MHz), power target impedance formula (replaced by the current chain), scan-time argument (chapter 34).

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| IPC-2221 formula, inner traces factor one half, as the rule | later measurements found inner traces cooler | fit to IPC-2152, called an estimate | brooks2019ipc2152, brooks2018internal |
| return current is under the trace at high frequency, crossover R/2 pi L | no distribution, no number for a real board | calculated maps, share 0.12 / 0.33 / 0.75 | program |
| star ground and multi-point ground as recipes | advice without calculation | whole plane, separation by placement; loop size decides | program, iida2012split, xiao2007split |
| gradient loop of millivolts "thousands of times the noise" | compares two frequency bands | operating point and ground-loop current are the danger | e-loops |
| slot adds "about 10 nH" | guess | own loop +3.3 nH, mutual 4.1 nH | program |
| 100 nF beside the large capacitor helps; value on the part | no gain at 2 MHz, peak at 6.5 MHz; value falls with voltage | loop first | program, adi_dcbias |
| aperture rule lambda/20 and shielding formula at any distance | source is in the near field at 2 MHz | no use here; current paths decide | f-shield |
| ENIG and nickel: "catastrophe" at 2 cm | not calculated | table of moments; 0603 part about 1 Hz at 3 cm | program |
| KiCad 7/8 commands, pcbnew script | out of date | 10.0.9, commands of the manual | kicad2026, kicad10cli |
| class 3 of IPC-A-610 suits MRI; other values without source | not supported | removed | |

## Terms taught here
printed circuit board, ground plane, return current, via, transfer impedance, decoupling capacitor, design rule check, creepage distance, electrical clearance, reflow soldering.
