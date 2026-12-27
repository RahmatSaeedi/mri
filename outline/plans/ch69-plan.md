# Chapter 69: plan

Title: «پایش وضعیت و علت ریشه‌ای: از روند یک کمیت تا جلوگیری از خرابی بعدی».

## The chapter in four lines
- Opening: a bought, closed supply module of the bench machine failed at 71 weeks; the second and third lived 12 weeks each; the fourth runs.
  **What role has each of four things: cause, result, or only at the same time, and can this be shown by an experiment before the fourth failure?**
- Rivals in the log: weak transistor, neighbour's oven, warm afternoon, new software version.
- Answer: one setting of the new version (output off between scans: shown; by way of the swing, 20 K instead of 6 K: likely). Effect 1.48 +- 0.29 K a week, oven 0.11 +- 0.29; after the correction 0.08 +- 0.10.
- Hardest picture: the band of possible dates (e-date).

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess |
|---|---|---|---|
| a-early | Which reading changes before the failure? | a controlled output changes last; measure the reserve under equal conditions | the output voltage falls |
| b-limit | Where is the limit? | two errors traded; less scatter lowers both | three sigma is never reached |
| c-rare | What is an alarm worth? | rare failures: most alarms are false; cost sets the limit | an alarm that never sounded wrongly is good |
| d-line | How fast? | slope from all points, with its uncertainty | last minus first |
| e-date | When? | a band, decided from its early end, tested on past cases | one day |
| f-rivals | Which change is the cause? | order, size, absence; chance matches | more data shows the cause; it worked after the repair |
| g-test | How are two changes separated? | each without the other, response = slope | switch both off |
| h-why | How far to ask why? | each link is a guess until tested | the burnt part is the cause |
| i-proof | Does it not come back? | silence is weak evidence, the reading is strong | twelve quiet weeks prove it |
| j-answer | the opening question | | |
| k-learned (suppl.) | Can a learned model do it? | no example, no name for the failure; accuracy misleads | |

## Inventory of the old chapter
| Item | New home |
|---|---|
| Telemetry record, data rate, min and max in the averaging window | a, exercise 7 |
| Trend line, remaining life, uncertainty | d, e, derivations 1 and 2 |
| Bayes and alarm probability | c, derivation 3 (taught in 6) |
| Five whys, corrective action | h, i |
| Mahalanobis distance of two readings | example of the twins (difference); general form belongs to 60 |
| Shewhart, EWMA, CUSUM, run length, Hotelling | 60 |
| Weibull, bathtub, age replacement | 67, 68 |
| Fault tree, FMEA, risk number | 62, 70 |
| Repair-entry template | 71 |
| Helium slope, cold head | 25, 68; one row of a table in a |
| Arrhenius, thermal cycling | h (swing against mean), without a life formula |
| Reflected power | exercise 6 |
| Kalman and particle filters | dropped: no use in the chapter |
| Learned anomaly detection | k |
| Maturity levels, retention table, prices | dropped: invented |

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| Prices, lives, failure rates, alarm probabilities, retention times | no source | deleted, or named as story |
| CUSUM and EWMA tens of times faster than Shewhart | own numbers give about four times | not repeated; 60 |
| Three points in a row: probability squared, for minute readings | slow quantities are not independent | independence named each time; exercise 3 |
| Long right tail of the inverse Gaussian means an earlier failure | the right tail is later | early end of the band decides |
| Remaining life as one number | no test on past cases | band, and two finished lives |
| Better detection lowers the risk number, so the risk | detection does not lower the severity | not used |
| Every maker has a cloud platform (with citations) | the citations do not say it | one claim of one maker, named as a claim |
| Heat ages: mean temperature | swing can matter more | h |
| Firmware called میان‌افزار | settled word of the book | not needed |

## Sources opened 2026-12-24
Keaveney 2024 (page of the journal), Kuhnert 2020 (full text), DeVoto 2017 (full text), Beyer 2017 (page), GE HealthCare 2024 (page), Card 2017 (only the annotation of PSNet), Rücker 2021 (full text), Nelson 2024 (text of the conference abstract).
Not accessible: full text of Card, Duke thesis on coil control. Not found: a reviewed study with true and false alarms for cold head, helium or gradient amplifier of clinical MRI.

## Not done
Security of remote access: four sentences in k, pointer to chapter 75.
Proposed story facts: keys `sign_*`, `cause_*`, `failures_story` in `companion/ch69/expected/handover.json`.
