# Chapter 40: plan

**Round two (2026-12-24) changed:** the voltage doubles at the open end of the attenuator (console output 0 to 50 ohm, see A-840); eight tests, 14 faults; lessons d and e are one (`d-open`), eight main lessons and one supplementary; the statements below that differ are those of round one. See the log in `ch40-rulings.md`.

## The chapter in four lines
- Opening puzzle: Hadi's console (open-source, the 14-bit board of the drawer) passes every test with its output cabled to its own input: volts, straight line, phase, time. With the bench amplifier and a 50-ohm test resistor instead of the coil, the pulse has a quarter of the power: 90 degrees would become 45.
  **Why did a test in which everything was right not see this fault, and which tests on the desk prove, before amplifier and magnet are connected, that a console does what it says?**
- Clues that exclude rivals: the amplifier with a laboratory generator set to the same level gives the full power (so not the amplifier, not the resistor, not the meter); the input was checked with a battery and a multimeter (so not the input); the cable is short and the same.
- Facts that decide it: output resistance 50 ohm, input 1 Mohm, amplifier input 50 ohm; the output was adjusted until the input showed the wanted number. A loop shows only the product.
- Answer: half of the voltage. An independent instrument with 50 ohm. Seven tests; no single one finds everything.

## Heart
The newcomer chooses by bits and MHz and believes open means finished, free, tested. A console is chosen by what the machine needs against what was MEASURED, by whom and how; the rest is measured on the desk.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-needs | What must a console give this machine? | six connections, each with a number | more bits, more MHz | console and six wires |
| b-receive | Is the 16-bit board better here? | the cable gain fits one board, not "the best"; the finer board overflows | yes, always | two bars of allowed gain |
| c-gradient | How fine must the gradient steps be? | 14 bits already enough; range, offset, switch-on decide | 18 bits beat 16 | error against bits |
| d-open | What does "open" promise? | permission, not finish, not support; a date can lie | open = free, finished, tested | table |
| e-measured | What has been measured, by whom? | data sheet, measured on the board, not found: three different things | paper = tested | matrix |
| f-loop | How is the first cable connected, and what does the loop show? | calculate the voltage first; product, time, phase | plug in and look | wiring |
| g-long | How long must a test last? (reader finds the fault) | a test as long as the scan | two pulses are enough | phase against row |
| h-quiet | What does the console do when it does nothing? | noise, after a strong pulse, switch-on, cable out, computer stops | silent = safe | time axis |
| i-answer | Answer | load, product, independent instrument; table faults/tests | the amplifier | two circuits; matrix |
| j-more (suppl.) | Commands of one published console, read not run | | | listing |

## Knowledge inventory (old chapter)
| Item | New home |
|---|---|
| Red Pitaya boards, chips | a, b, e, data (names and ranges corrected) |
| OCRA, MaRCoS, history | d, e |
| gradient boards (OCRA1, GPA-FHDO) | c, h |
| server and client, sequence of flat events | j |
| installation, bitstream | j (present wiki, not the old commands); no step list that ages |
| CIC, oscillator, decimation | ch36; j one sentence |
| level diagram, noise, gain | b |
| dead time, ring-down | ch35; h |
| calibration of 90 degrees | ch41, ch55; here only the level |
| first signal from the magnet | ch55 (decision of the coordinator) |
| two boards, one clock | e, f, exercise |
| comparison with commercial | e (levels only); no prices |
| present state | d, e |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| Board "STEMlab 122.88-16", input to 50 MHz, ±0.5 V in one place, ±1 V in another | names and ranges mixed | SDRlab 122-16: 50 ohm, AC coupled, 0.5 Vpp; STEMlab 125-14: 1 Mohm, ±1 V | maker's pages |
| OCRA1 uses AD5791, 20 bit | wrong chip | four AD5781, 18 bit | ocra1_2020, wiki |
| MaRCoS consortium with a "Black Forest" group; server in C | invented; C++ | groups of the paper; C++ | marcos2023 |
| flocra-pulseq recommended for new work | last change June 2021 | named with its date | repository |
| MaRCoS runs on the 125 board | configuration says only 122.88 | said so | marcosclient2026 |
| commands /dev/xdevcfg, /opt/marcos | not in the present wiki | removed | marcoswiki2024 |
| SFDR 90 dBc as a property of the console | data sheet of the chip; authors say not measured | said so | marcos2023 |
| "quantization is never the bottleneck", 16 bit always better | depends on gain; with the bench cable the 16-bit board overflows | ranges 51 to 68 and 26 to 56 dB | own calculation |
| dead time 50 us | bench ring-down | 127 us, first clean sample 287 us | ch35 |
| "BW 5 kHz gives 10 dB free" | not free: longer readout | removed (ch16, 36) | |
| "price of a phone", "a few days" | no source, no date | removed | |

## Terms taught here
کنسول متن‌باز، پروانه نرم‌افزار، مخزن کد، مقاومت خروجی، مقاومت پایانی، اسیلوسکوپ، تضعیف‌کننده، مقاومت آزمون

## Proposals to the coordinator
- chapters.yml objective 2 ("acquire a first FID") belongs to ch55; here: "prove transmit, receive and stop behaviour on the desk".
- Title: the brand names age; «کنسول‌های متن‌باز: انتخاب و آزمون روی میز» would fit the content.
