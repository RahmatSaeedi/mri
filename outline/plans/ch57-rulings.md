# Chapter 57: rulings of the coordinator (2026-12-24)

Sources: `ch57-review-student.md` (S), `ch57-review-expert.md` (E), `ch57-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: physics, measurements and sources after E, wording after L. The puzzle was reproduced by E's own simulation (100, 50, 1.73 %, 98) and stays. A number in a proposed sentence comes from your own program before it is printed.

## The seven biggest items

1. **Two quantities, two names (E-M1, L-W1, W2, M11).** The opening says only that both divide a mean by a standard deviation: Maryam's over pixels, Niloofar's over images. The answer starts with the verdict (the demand of 80 is not met, for the purpose it was written for), then the names, binding for 58 to 61:
   - «نسبت سیگنال به نوفه تصویر» (as `@sec-ch06-f-snr`);
   - «نسبت سیگنال به نوسان زمانی»; say once that papers call it [temporal SNR, tSNR]{.ltr}. This replaces both L's long name and E's «نوفه زمانی»: the fluctuation is not noise.
   Then: the sheet did not say which of the two it wanted.
2. **The receiver gain (E-W3).** Change the program: the common factor multiplies signal AND noise. Recalculate everything, then add E's test with the empty background and the correlation your program gives. Say that the story put the factor there (L-M12).
3. **Safety (S-M; E-M2, M4; L).** Largest input power and attenuator; common grounds of the channels; the open-cable test of lesson f is done with the network analyser only, one sentence that separates it from the transmitter of the box. No sentence that reads as a permission.
4. **The tube (E-M5).** Found and accepted on the same data: say so, write the rule, take a new series.
5. **Examples (E-W1, W2; S-W).** The two-state method is derived here, with the excess ratio; 0.22; the −1.94 dB error cancels in the ratio (E-M7).
6. **The prediction of 1.7 per cent (S, L-M10).** Its arithmetic stands beside it, before the measurement. The equation of the scaled image multiplies the noise too (S on p. 28).
7. **Reversed meanings (L-W3 to W11).** All rows. L-W8: the power of a line does not depend on the filter; the displayed height is line plus noise.

## Decisions

- **Title:** «اندازه‌گیری و عدم قطعیت: ابزارها، فانتوم و تصمیم» (`chapters.yml` done; change the main file). Lesson headings after L-M19.
- **Terms:** L's table is binding; «عدم قطعیت» everywhere, never «تردید» (also in E's proposed sentences), «فیلتر», «آلیاسینگ», «دیفیوژن».
- **E-M3 (compensation of the probe), M6, M8, M9, U1 to U4:** accepted, short. U2: E's better argument (both directions) comes first.
- **L-W9:** 50 °C as an exercise, "not a safety limit".
- **L-M20, M21:** «نمونه» only for a sample of the signal; «صفحه نمایش», «صفحه مرجع».
- **Selection of the series (L):** how the shown series was chosen is said in one clause at the scene, with a pointer to the data section.
- **S on p. 12 (ten readings, no root of ten):** one sentence why.
- **S (stopped at the phantom list, p. 26):** the list becomes a table or begins with the question it answers.
- **E-H1, H2, H4:** accepted; H3 as pointers to Ch 31 and 34.
- **References:** I have corrected `iec62464_1_2018` (full title) and the note of `ogura2006vibration`.
- **Glossary:** done (five definitions). New rows through `tools/add_term.py`: acceptance limit «حد پذیرش», calibration «کالیبراسیون», temporal SNR «نسبت سیگنال به نوسان زمانی»; first chapter 57; look whether a row exists.

## Refused

- Nothing.

## Frame

At most 40 pages (37 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch57-*'`), its ledger; no shared files except the tool above, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 57` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Program first.** The common factor multiplies signal and noise. The first method now gives **100** (100.2), not the 99 of the rulings and reviews; s.d. of the difference 14.0 (was 14.1); background method 101 (was 98); prediction 1.69 % (reviews: 1.68); 88 % of the series with tube reach 92 (was 87). Correlation of the background with the bottle 0.82 (E expected 0.83); 0.02 when only the signal changes.
- **Handover, new keys:** `snr_with_reference_tube_new_series` 102.3, `background_correlation` 0.82, `temporal_snr_acceptance_limit` 92. 58 to 61 should quote 100 and 51.
- **Items 1 to 7 and the decisions:** done. The tube is accepted on the next series (seed 146, not selected): 102.
- **Ogura:** the text says the vibration "changed" the signal, as in the note of `refs.bib`, not "increased" as in E's sentence.
- **Not taken over:** connector torque (E wish 1), GUM-5:2026 and JCGM 101 (optional), a figure of the reference-tube result.
- **Correlated neighbours** (E-M6) stand in one sentence after the result, not as a table row, because the argument needs the 1.70.
- **Print:** 40 pages. Table 57.14 breaks over two pages; image page 34 ends with a white area before table 57.12.
- **accept.py 57:** 25 tests pass; lint, terms, figures, coverage, ledger, render clean. `check_handover` reports one error in chapter 47 (`fruit_share_measured`), not of this chapter.
