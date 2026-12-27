# Chapter 36: plan

## The chapter in four lines
- Opening puzzle: a ball of water in a hospital's 3 T machine (numbers of the model of chapter 34) gives an echo at the centre of k-space that is 103 dB, 143 000 times in voltage, above the noise of its own coil. Hadi finds a 14-bit board in a drawer: 16 384 steps.
  **Are 14 bits enough for the 3 T machine and for the bench machine, and what does each missing bit cost?** ("Enough" is defined: the noise of the converter costs at most 5 % of the SNR and the largest echo stays 3 dB below full scale.)
- Facts that decide it: noise makes signals below one step visible; the board has 10.2 effective bits, not 14; the converter noise outside the image band is filtered away (24 dB, 35 dB); only a few hundred lines near the centre are large.
- Answer (j-choice): bench: yes, gain 51 to 68 dB, 60 chosen, costs 0.7 %; three effective bits fewer would leave 72 %. 3 T, human images (measured range below 80 dB): a 14-bit chip just suffices (window 4.4 dB), the board of the drawer does not (window -5.7 dB, input filter 60 MHz, zone edge at 2.7 MHz). Ball: no converter of the table with a single gain; 16 bits with a second gain of 12 dB. Choice: 16 bits, 100 MS/s.
- Robustness: table of cases; with the 75.0 dB that the sheet prints for a full-scale tone at 128 MHz the 16-bit human case still keeps 98.8 %.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-levels | How large are the echo and the noise, in volts and steps? | one value followed from loop to pixel; dB add | 14 bits cover 84 dB, so 103 dB is lost | levels of both machines |
| b-step | What happens to a signal smaller than one step? | noise of half a step makes the mean true | it is lost | mean reading against input |
| c-bits | How many bits are really there? | effective bits; noise outside the band is removed | 14 bits are 14 bits | ladder of levels |
| d-gain | How much gain? | window between coil noise and overload | more gain is better | SNR against gain |
| e-centre | What if there is no window? | only the centre is large: second gain; overload is a halo | overload spoils only the centre | k-space levels; four images |
| f-zones | How does a 100 MS/s converter read 127.7 MHz? | zones fold; the filter chooses one | rate must be over twice the frequency | folded axis |
| g-clock | What does the clock cost? | error grows with the steepness; one clock for all | a good clock is a matter of the console | steep and flat wave; |
| h-convert | How do 100 million numbers become 400 thousand? | multiply, average, keep a few | averaging means throwing away signal | chain with spectra; filter response |
| i-delay | Where in time is the echo? | filters delay all by the same time; subtract it | filter delay blurs the image | echo before/after |
| j-choice | Answer | the window for each case | | two chains |
| k-mixer (suppl.) | What does a mixer add? | image frequency, mirror, DC, phase cycling | | |
| l-tests (suppl.) | How is a receiver accepted; whose line is this? | each test shows one thing; interference on the bench | | table |
| m-many (suppl.) | 64 or 128 channels | data rate after decimation; fibre, converters in the coil; products of 2026 | | table |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| overview from signal to numbers, three architectures | map, h, k |
| image frequency of the superheterodyne | k |
| what cannot be repaired digitally | d (overload), f (filter), key idea |
| coherent detection, factor 2, spectral view | h; derivation 3; chapter 2 |
| gradient and phase example | chapter 13 |
| I/Q imbalance, derivation, calibration | k; derivation 5; exercise |
| sampling theorem | chapter 4 |
| bandpass sampling, condition, inversion, example | f; derivation 4; example |
| jitter | g; derivation 2 |
| NCO, phase accumulator, spurious lines, phase dither | h, l; example |
| process gain | c; derivation 1 |
| CIC, bit growth, FIR half-band, droop | h; example; half-band named, not derived (no lesson uses it) |
| Friis, noise figure of the converter | d; chapter 34; exercise |
| noise floor of the coil, chapter 6 noise temperature | a; chapters 6, 34 |
| dynamic range, number of bits, gain steps, companding | c, d, e |
| data rate, 32 channels | m |
| digitising near the coil | m |
| Python chain | h, tools (new program) |
| Friis program | d (budget function) |
| Verilog core | chapter 39 |
| state of 2023 to 2026 | m |

## Corrected statements

Round two: the old process gain 10 log(f_s/B) was 3 dB too large (right: f_s/2B). Answer after round two: 3 T human, 14 bits with one gain just enough without reserve, 16 bits 6 to 11 dB; ball: second gain for 437 lines nearer than 12 (22 dB with 14 bits, 14 dB with 16).

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| proton frequency 123.2 MHz at 3 T, planned with 122.88 MS/s | the machine of the book has 127.7 MHz; both lie next to a zone edge of 122.88 or 125 MS/s, where no filter can be built | 100 MS/s, seen at 27.7 MHz | program; f-zones |
| Red Pitaya "122.88-14", 14 bits | SDRlab 122-16 has 16-bit input and 14-bit output | corrected | redpitaya_sdrlab |
| 14 bits give 86 dB, so bits decide | a real converter has 73 dB, the board 63 dB | effective bits | ltc2145, tourigny2018pll |
| typical range 80 to 100 dB "observed" | measured at 3 T in humans: at most 87.6 dB as 2 S0/sigma, 78.6 dB as a ratio of powers; 103 dB is a worst case of a model | both printed with their cases | gabr2009range |
| digital detection has exactly zero imbalance | true for the arithmetic; a mirror line of the converter remains from rounding | "no measurable mirror from the multiplication" | program |
| ghost at -k in k-space | the added term is the conjugate at the SAME k; the image is mirrored | stated so | derivation 5 |
| direct conversion has no image | it has the mirrored line of its own band | k | derivation 5 |
| RFSoC with tens of converters, a revolution for MRI | at most 16; no published MRI console found | possible, not shown | amd_rfsoc |
| 128-channel systems as the usual state | 64 in current head arrays | m | chapter 34 |
| old Python chain: takes the sample at 0, forgets the delay | output shifted by the filter delay against the reference in its own plot | delay calculated and subtracted | program |

## Terms taught here
quantization, dither, full scale, effective number of bits, process gain, overload, prescan, Nyquist zone, jitter, down-conversion, NCO, CIC, FIR, droop, group delay, mixer, image frequency, spurious line.
