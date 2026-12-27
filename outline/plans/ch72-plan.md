# Chapter 72: plan (writer, 2026-12-24)

**Title proposed:** «قطعه یدکی، سفر سرویس‌کار و پایان عمر دستگاه».

**Question:** eight scanners in four hospitals, 45 units of money, a log of four years: which parts, how many of each, how many waiting hours a year does it save?
**Answer:** one each of fan, supply, chiller pump, control board, RF module (44 units); 1301 to 224 h a year, 1077 h saved (about 1040 after 33 h of travel). "Most failures" 609 h, "highest price" 107 h. Four parts are robust, the RF module in 66 per cent of 1000 random rates.
Why a hospital group and not two laboratories: with two bench machines all rates are assumed, and no counted log exists to teach the uncertainty of few failures.

## Lessons

| Lesson | Question | Wrong guess | Figure |
|---|---|---|---|
| a saving | What does one part save? | the part that fails most | area |
| b second | Is a second one worth it? | half as much as the first | copies |
| c shared | Four shelves or one? The part that is repaired | ten times the loop, ten times the loss | pool |
| d few | Zero failures counted | rate zero | few |
| e shelf | Is the part on the shelf good and the right one? | bought good = good | dormant |
| f last | Nobody makes it any more | buy the mean demand | last |
| g visit | Leave at once or read first? | leaving at once is faster | visit |
| h worth | When does repair no longer pay? (asked by ch 71) | repair is eight times cheaper | repair |
| i end | What must be handed over? | without power it is harmless | end |
| j answer | The purchase, robustness, the old machine | | answer |
| k moving (supplement) | Transport and law | | air |

Then examples (stock for 40 machines and reorder point; order quantity; boards of the laboratory), studio of volume 10 (one year of service with ten units, joins 67 to 72), closing.

## Inventory of the old chapter

| Old item | New home |
|---|---|
| cost of downtime, availability kinds | refer to 67; hours only (cost: 76) |
| ABC/VED, RPN | dropped as names; the consequence is the share w (a) |
| failure rate, MTBF | refer to 67 |
| Poisson stock, service level | b, tbl stock, example 1 |
| ROP, safety stock | example 1, with the limit of the Gaussian |
| order quantity | dropped in round two (length, by ruling) |
| marginal spare | b (gain of the s-th copy), derivation 2 |
| Palm, repair loop | c, derivation 2; test with scattered times |
| pooling | c, exact, not the square-root law |
| obsolescence, last buy | f |
| helium generations, boil-off, hold time | 25, 68; one paragraph in a and in k |
| oxygen, expansion ratio | 65 |
| field service, first-time fix | g |
| reverse logistics | c (repair loop), e (label) |
| transport, vessels, customs | k; customs dropped: no source, differs by country |
| decommissioning in stages | i: who and which evidence; the procedure removed |
| knowledge-base entry | 71 |
| state of the art 2026 | f, i, k with dates |
| Python lab, exercises | companion, six new exercises |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| typical 30-50 % remote fixes, 85 % first-time fix, 95-99 % availability, table of MTBF and lead times | no source found | invented numbers marked as story | search 2026-12-24 |
| square-root law and order quantity for rare parts | holds for Gaussian safety stock and steady use | exact Poisson; order quantity dropped | derivation 2, example 1 |
| last buy with Gaussian and separate sigma | variance of the Poisson count ignored, rate taken as known | Poisson and negative binomial | derivation 3 |
| marginal rule multiplies the chance per cycle by a cost | no cycles per year | 8760 P(X ≥ s) hours a year | derivation 2 |
| helium lasts 25 days at 0.5 L/h | warm shield forgotten | 134 h at 70 per cent | ch 25, 68 |
| magnet with 5 V, 30 H | not the magnet of the book | 11 MJ, ch 22 | ch 22 |
| step-by-step ramp-down and quench | not for an owner | authorised service; five statements of a certificate | MHRA 2026 |
| low-helium magnets use HTS | they use NbTi | refer to 25 | ch 25 |
| WEEE named only | no scope, date or state | table of law, proposal of 15 Dec 2026, magnets from 2029 | sources opened |
| disks "formatted" | not sanitization | NIST SP 800-88 Rev. 2, 2025 | opened |
| scrap value, copper ratio | no source | about 2900 kg copper from ch 22 | own estimate |

The old Python program ran (exit 0); its output was not compared line by line with the old text.

## Terms

After the table in `ch71-review-language.md` (stock, delivery time, shortage, shelf life, last order, ...). New rows by `add_term.py`; «توزیع پواسون» is introduced here (round two), chapter 6 does not teach it.
