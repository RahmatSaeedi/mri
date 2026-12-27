# Chapter 36: rulings of the coordinator (2026-12-24)

Sources: `ch36-review-student.md` (S), `ch36-review-expert.md` (E), `ch36-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **The number that decides the 3 T answer (E-W1, E-M5).** Replace the abstract by the full paper `gabr2009range` (already in `refs.bib`). Open it yourself (PMC2873084) and check its definition. I derived the conversion again: twice the peak over the noise of one channel, against the ratio of powers of this chapter, is 9.0 dB; so 87.6 becomes 78.6, and 80 dB stays as the design value. Never print 87.6 without this conversion. Convert the 2D, heart and spine values too (self-test 2 of lesson j). Table 36.8 shows both values of the 16-bit sheet (80.1 and 75.0) and one row with 10 dB of extra reserve. The answer becomes: 14 bits with one gain is just enough and has no reserve; 16 bits has 6 to 11 dB, and the authors' advised 10 dB is almost, not surely, covered. Tell also that the scanner of that paper used 14 bits with less gain near the centre: it is evidence for lesson e, and corrects «آنچه کنار گذاشته شد».
2. **The echoes by distance from the centre (E-W3, E-W2 = S-W1).** Calculate table 36.4, figure 36.6 and self-test 1 with the field of one loop, with your own program (static field of the loop times the ball); show the uniform sensitivity as the second column or curve. Check that the step of 20 dB at radius 8 still holds; if it leaves about 2 dB, choose a smaller step or a larger radius and carry the change through text, handover and answers. State that wave effects are left out. The edge echo is smaller than a step, not smaller than the noise, in the opening too; recompute its number with the loop.
3. **Which bits, which noise (E-M3, E-M1, S-U1, S-U2).** (a) "Each missing bit" is an effective bit; print the comparison with bits on the box (0.3 dB for two). (b) The 5 % criterion is redefined everywhere, opening included, as the loss through **the noise of the converter**; one paragraph says that cable and amplifiers take about 0.8 % more and narrow every range by about 0.7 dB. (c) S's table of three gains in steps stands before the formula of the lowest gain. (d) Say why two channels come out.

## Decisions

- **Title** «گیرنده دیجیتال: از ولتاژ سیم‌پیچ تا داده فضای k». Glossary changed and extended after L (dynamic range, register, overflow, direct sampling, quantization noise, quantization step, sampling clock).
- **Terms** as in L's table: «گستره مجاز بهره», «گستره دینامیکی» for D, «بیشینه ورودی مبدل», «تأخیر گروهی», «ثبّات», «گام بهره», «لرزش زمانی».
- **Start error of one sample (E-W4, S-M1, L-W3):** L's sentence plus E's "1 ns is 46 degrees at 3 T".
- **Safety (E-M4, L-M19):** both texts. E's ban stands directly after the opening question and, shortened, in the scope section and in lesson l.
- **Handover (E-M2):** nothing reads this chapter yet, so rename `clinical_gain_total` to `clinical_gain_ball_centre` and add `clinical_gain_human`, `clinical_variable_gain_min`, `clinical_variable_gain_max`, `*_converter_full_scale`, `*_converter_snr`, `*_seen_frequency`, `*_register_bits`, `*_fir_taps`, `*_filter_fill_time`, `clinical_channels`, each with a note on what it contains. First search the repository for readers of the old key.
- **116 dB (L-U20):** say where your number comes from; if it is 103.1 + 12.7, use L's text.
- **S-H1** (one row from the coil to the complex number, then one sentence to the pixel): yes. **S-H2:** yes. **E-H1** (centre field 0.8 % off): yes, chapter 20 promised it. **E-H2:** one line on sigma-delta converters in m, nothing on half-band filters.
- **S-U7, U3, U4, U5, U6, U8:** accepted. **S's split of page 26** (why average, how to make it cheap, overflow): yes.
- **Product sentence (L-M17):** L's text; no recommendation.

## Refused

- L-S6: the sentence is accepted, but as a requirement on others' work, in the scope section, once.
- No new market survey.

## Frame

At most 42 pages with references. Program and numbers first, then figures, then text. End with `accept.py 36`, view every page, write the log below.

## Log of the writer, round two (24 Dec 2026)

**Done.** All three biggest items, all decisions, all accepted rows of E, S and L except those under "Not done". Order: program, figures, text. New program parts: static field of one loop (elliptic integrals) times the ball, 3-D Fourier transform on 384^3 points; three-gain table; nominal bits; loss with cable and amplifiers; conversion of the range. 6 new tests by other routes (wire pieces, direct Fourier sum, counted rounding, random numbers for the two definitions); 26 pass.

**Gabr 2009.** Read in the copy of PMC2873084 that the expert had saved (`_render/review-ch36-expert/src/g09`); my own download got only a captcha page. Definition confirmed: 20 log(2 S0/sigma), sigma of one channel; head array 87.6 dB, 29 to 200 kHz; 2D below 82; 14 bits at 80 MHz with extra attenuation near the centre; 10 dB margin "advisable". Conversion 9.03 dB, also tested with random numbers.

**Where my numbers differ from a ruling or a review**
- Second gain: beyond radius 8 the loop leaves 22 dB, so a step of 20 dB had 2 dB of room. New: lines nearer than 12 (437 lines, 0.67 %), largest echo outside -29.0 dB; 14 bits + 22 dB (95.2 %, 7 dB of room), 16 bits + 14 dB (96.5 %).
- Self-test 1: with radius 2 the first lines outside are at -6 to -7 dB, not -11 (E's value belongs to distance 3). The question now asks for radius 4: about 14 dB.
- Edge echoes: with the loop not all are below a step. At distance 124 to 128 the largest is 1.3 steps, the medians of the three readout directions are 0.14, 0.14 and 0.26. Printed: "most echoes at the edge are smaller than a step", and in the opening "some thousands to tens of thousands of times smaller".
- Filter fill time is twice the delay: 320 and 32 us (E: about 310 and 31).
- Row with 10 dB of reserve: 87.6 - 9.0 + 10 = 88.6 dB, not 90.

**Left out or changed for the frame of 42 pages:** figure `ch36-mixer` (deleted; lesson k points to the zone figure, which shows the same thing); table of the rates in the two receivers (one sentence instead); listing of the two budget functions (named only); RFSoC bullet and the sentence on Nexus in m; summary row on the mirror image; simulation sentence in b; exercise 8 (its answer now stands word for word in lesson l after L-M18), so S-H2 is exercise 9; two lines of the list of checks. The row of S-H1 is one sentence. Several figures are a little smaller.

**Not done.** No own market survey, no recommendation (rulings). Wave effects are not in the echoes of the loop (said in the text). Reber 2016 (0.54 ps), Lu 2017 and MaRCoS taken as the expert read them.
