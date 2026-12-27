# Chapter 37: rulings of the coordinator (2026-12-24)

Sources: `ch37-review-student.md` (S), `ch37-review-expert.md` (E), `ch37-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The four biggest items

1. **One quantity, one name (L-M1, L-M21, L-W3, S-W1, S-U2).** W/kg is «SAR», watts «توان جذب‌شده», joules «انرژی جذب‌شده», kelvins «افزایش دما». «بیشترین SAR ده‌گرمی» replaces «داغ‌ترین ده گرم» in text, tables, figures, captions and in the opening question, which then asks two things: how many times larger the SAR, how many degrees the rise. The names of the drives follow («کمترین SAR موضعی»).
2. **The numbers in degrees and minutes promise nothing (E-M1, E-M3, E-M4, S-M1, L-M2 to L-M6).** Print 12 to 18 K. Every time (1 minute, 5, 25, one hour) is followed by the sentence that it is no time allowed; published finer models are 3 to 15 times faster at the contact. 43 °C is no border; the local limits 38/39/40 °C stand in the lesson on temperature. The armpit of the scan WITHOUT contact reaches 39 from 34 and 42 from 37 in the model: say plainly that the "good" scan of the opening stands at or above this limit in the model as well, that the model is simple, and that this is no judgement on a machine. Nilufar's first word to the question about less power is «نه».
3. **Contact: where and what shape (E-M5, E-M8, E-U2, E-U4, S-U4, S-H1).** A bridge of tissue, 2 cm long, near the end ring. Calculate the case at the middle of the coil with your own program (E: 40 instead of 118) and print it as a row. The capacitor fields are missing in the model. The hand calculation gives an order of magnitude. Why cloth is not enough: S-H1; I recalculated 7.1 pF and 176 ohm; one sentence.
4. **The studio: port = cable (E-W1, E-W2, S-W2, S-M2, S-M3, L-W6, L-M13 to M15).** Connectors at 45 degrees to the front-back line on either side; copper loss follows the current squared. Recalculate all powers yourself. Quadrature then needs 11.7 kW per port (12.0 with reflection): chapter 35 stays as it is, and E's sentence on 71:29 against 50:50 goes into lesson h or the studio. The proposed decision gets a margin: T_R 4.5 s (S). «یکنواخت‌ترین» is accepted only with the smaller peak that fits 12 kW. Phantom test: each port alone, both at 0 and at 90 degrees. If model and measurement disagree, NO drive is used until the cause is found. The studio says that it checks the whole-body and ten-gram values only, and that nothing in it permits use on a person.

## Decisions

- **MR labels (L-W1):** as L writes it, with MR Safe and MR Conditional. Glossary done: «دارای شرط MR». Check the sentence against the MHRA text.
- **Limits (L-W2, W4, W7; E-M2):** accepted. «سیم‌پیچ فرستنده موضعی» by the definition of the guidance; the disagreement inside the guidance is named, not judged.
- **"Less than one watt" (E-W3, S-W3):** «حدود یک وات», three places. E-W4: 124 W.
- **Port 2 (S-M4, L-M15):** the warning stands directly below the table where the small value appears.
- **1.1 against 2.0 W/kg (S-U1, L-M24):** one sentence; first check with your numbers that body share, mass and shape explain all of it, and tell me if not.
- **Table for the staff (E-M6, L-M7 to M12):** three new rows; first the sentence that the list is neither complete nor a work instruction. L-M9: print the stop as our sentence if the guidance does not have it.
- **Real case (E-U3):** add Knopp 1996 with `tools/add_ref.py`, note "abstract"; without the word «نادر» as comfort: «نویسندگان آن را نادر خواندند؛ نادر بودن دلیل نادیده گرفتن آن نیست.»
- **Supervision (E-U1, L-M18):** link to chapter 38, 0.26 s; such a monitor does not see a contact burn.
- **Receive coil that fails to detune:** one clause with @sec-ch34 in the cable lesson.
- **E-WISH 1, 2, 4** and **S-H2, S-H3, S-H4**: one sentence each, if the page limit allows; 2 and S-H4 first. E-WISH 3: correct the inventory.
- **«سر» → «انتها» (L-M23), «حالت کاری» (L-M22), «توالی», «رسانش گرما», «حالت پایا», «بیمار»:** everywhere, also in the figures.
- **Data:** reduce `companion/ch37/data` to at most 3 MB (E gives the way); all tests must still pass and a reader's run must not need the long calculation.
- **Handover:** everything in E's list "Dropped ... and handover", with the condition of each value in its note. Do not rename a key that is read.
- **Split self-test:** make @fig-ch37-sweep smaller and shorten question 3; look at the result after the last text change.

## Refused

- Nothing is concluded about the IEC text, which nobody of us has seen.
- L-S3 (extra row 39 and 52 degrees) only if the row carries the starting temperature and the local limit; otherwise leave it out.

## Frame

At most 39 pages with references. Order: program and handover, figures, then text. At most 8 processes; programs about a minute except the field maps, which are stored. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 37`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

Done: the four biggest items and all decisions, in program, handover, figures and text. The wishes that found no room under 39 pages are listed at the end.

Calculated, and where it differs from a ruling or a review:
- Contact at the middle of the coil: 33 W/kg in my program (E: 40; E's body had lost its lower legs, 65 kg). The table prints 33.
- 1.1 against 2.0 W/kg is explained completely by two factors: absorbed watts x1.59 (134 against 84 W) and mass x1.11 (67.6 against 75 kg). Shape alone was not separated. The muscle cylinder of chapter 33 takes a share of 0.80, so the body model lies between.
- Rise after 15 minutes: 5 K without contact; with contact 12.0 K (blood flow x3), 18.4 (x1), 23.6 (none). Printed 12 to 18, no time allowed.
- Studio, cables at 45 degrees, kW sent at the lowest efficiency: quadrature 12.0/12.0, most even 19.5/0.8 (so 11.8 uT with 12 kW), least local SAR 10.9/8.0, direction 2 only 11.5/11.5. Agrees with E. The proposal has T_R 4.5 s. Chapter 35 stays. The estimate of the reflection takes the other cable as silent.
- Virtual observation points: 16, not 17 (rounding of the stored fields).
- "Stop the scan" at tingling is not in the MHRA text; printed as our own sentence.

Data folder 1.65 MB (was 15.3), short maps; all tests run on them, the long calculation is not needed by a reader.
Handover: no old key renamed; new keys with the condition of each value in its note.
Cut for the page limit: exercises 1 and 4 with answers, part of derivation 4, units in the data table (now in its caption). S-H4 and E-WISH 2 are in (answers on a new page; 0.7 K in 0.26 s).
Not done: E-WISH 1 and 4. L-S3 left out as allowed. `qian2013dosimeter` is in refs.bib and not cited.
Not checked: the IEC text; no measurement stands behind any map; Knopp, both Murbach, Yeo, El-Sharkawy, Homann, Eichfelder and de Greef were read as abstracts only; a contact two cells wide has no test with a known answer.

Checks: `accept.py 37` every check exit 0, 20 tests, 39 pages, 0 overflows, 0 lost glyphs; all pages viewed.
