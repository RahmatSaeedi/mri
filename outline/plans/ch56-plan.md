# Plan of chapter 56: records and rules of work for a series

Title: «مدیریت کیفیت: ده دستگاه از یک نقشه» (old: «مدیریت کیفیت و ISO 13485: پرونده طراحی، اعتبارسنجی فرایند و کنترل تأمین‌کننده»; the standard is now one supplementary lesson).

## Opening question and answer
Ten bench magnets from the same drawings (imagined, calculated). All passed the final test. After five months six cubes in ring 14 of magnet 7 have come loose.
**Which of the other nine must be opened, how many rings, and which written line answers this in an hour?**
Answer (last main lesson): magnets 3 (one ring), 8, 9, 10; with magnet 7 itself 91 of 250 rings. The cause is the coating of the third delivery of cubes, not the new batch of glue (which would also have opened magnet 6). The line is «ring - cubes delivery - glue batch - magnet», kept for repairs too; the date rule misses magnet 3.
Fact that decides: cubes C and glue G2 always came together in magnets 8 to 10; only B with G2 (magnets 6, 7) and the test C with G1 separate them (g).

## Wrong beliefs
| belief | lesson |
|---|---|
| quality is the last inspection | a |
| traceability = keep every receipt | b |
| quality is paper | c |
| no fault in ten = no faults | e |
| a certificate says the product is good | h, j |

## Lessons
| file | question | idea | figure | guess |
|---|---|---|---|---|
| a-hidden | why did the last test not see it? | a test finds only the faults that change what it measures | hidden | no |
| b-chain | which record joins machine and batch? | one line at the moment the two meet; search both ways | chain | yes |
| c-sheet | how does a sheet show that something is missing? | expected number and empty box before the work; old value stays legible | sheet | no |
| d-proof | how do we trust a joint nobody can test? | prove the process at its edges beforehand, leave a witness piece every session | window | yes |
| e-zero | what do ten good parts say? | zero of n leaves up to 3/n; draw for scattered faults, change the test for common ones | oc | yes |
| f-capability | is 1.39 good enough? | an index of ten parts has a wide lower bound | capability | no |
| g-cause | glue or cubes? | separate two causes that always came together | cause | yes |
| h-change | what must be tested again? | follow the change along the demands it touches; hidden changes at the supplier | change | no |
| i-answer | the opening question | grid of 250 rings | grid (same form as chain, with repair) | no |
| j-standard (supplementary) | what do the standard, the certificate and the law say? one table for the rest | - | none | no |
| n examples (3), s studio of volume 7, z closing | | | | |

## Inventory of the old chapter
| old item | new home |
|---|---|
| tour of clauses 4 to 8 of ISO 13485 | j, one table |
| DHF, DMR, DHR as present terms | j, as history: the terms left the US rule on 2026-02-02 |
| design inputs/outputs, verification, validation | c (chain demand to record); 57 to 61 own the tests |
| process validation IQ/OQ/PQ | d |
| supplier classes, audits | h |
| document control, electronic records | c |
| CAPA, 5 whys, fishbone | g |
| Cpk reader | f, with the bound |
| rule of three, p0 test of effectiveness | e, g |
| cost rule 1:10:100 | removed, no source found |
| "industry custom" Cpk limits | removed |
| clinical validation on volunteers | removed: no person in any machine of this book; 61, 75 |
| MDSAP | j, one row |
| EU transition dates | 75 |
| SNR, ghosting, 5 gauss, helium limits as examples | removed; owned by 57 to 60, 20, 25 |

## Corrected
| old statement | what is wrong | new | source |
|---|---|---|---|
| QMSR "will become effective"; 21 CFR 820.30, DHF, DMR, DHR as current law | in force since 2026-02-02; subparts replaced; terms removed | present state | eCFR, FR 2024-01709 comment 31 |
| "special process" is the name in ISO 13485 | not checked in the standard itself (closed text); GHTF speaks of validation when output cannot be fully verified | describe the idea, no clause wording | GHTF N99-10 |
| (1-p0)^N <= 0.05 shows that the root cause is removed | shows only that the rate is below p0 with 95 % confidence | e, g | derivation |
| Cpk without uncertainty | ten parts: 1.39 may be 0.82 | f | noncentral t, simulation |
| 1:10:100 cost rule | no measured source | removed | - |
| ACR requires SNR >= 90 | invented | removed | - |
| firmware called میان‌افزار | that is middleware | removed | glossary |
| ISO 9001:2015, ISO 2859-1:1999 | new editions in 2026 | j | committee.iso.org |
| ISO 13485 nearly opens all markets | certificate is not required by FDA and does not replace its inspection | j | FDA FAQ |

## Programs, second routes
`companion/ch56/series.py`; chain against a slow search of 250 places; binomial bounds by sums; capability bound by simulation; effects by least squares.

## Not done, and why
Text of ISO 13485 (paid): only catalogue pages and public rules were opened. No costs of quality: no source found. Regulation and market: 75. Repair: 71.


## Changed in round two (2026-12-24)

Deliveries are called alef, jim, dal, sin in the text (A, B, C in the program). Demand for a joint 4 MPa; edge stress from the torque 0.9 MPa; cure 35 to 50 C, 4 to 8 h. All 19 witnesses of dal are below the demand, so no share or probability is printed. Answer: magnets 3, 8, 9, 10, 76 rings; 91 with magnet 7. See `ch56-rulings.md` for the log.
