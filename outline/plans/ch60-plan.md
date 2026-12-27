# Chapter 60: plan

## The chapter in four lines
- Opening puzzle: sixty daily readings of one number (image SNR of a bottle, bench machine, simulated). All lie above the acceptance limit 86. On one day a point lies far below the others and nothing is wrong; from another day on the machine is changed and no point stands out. Which day, how sure, and what did it?
- The fact that decides it: a lasting loss of 1.25 times the ordinary scatter does not show in one reading, but its losses ADD from day to day; chance losses cancel.
- The answer on the last page: running sum passes its limit on the alarm day; its last zero gives the day of the change with a few days of freedom; the log has one entry in that window (cable of the coil reconnected); new data, old and new cable in turn with the bottle untouched, show the cable.
- What later chapters need: handover `ch60` (mean 100, scatter 2.0, limit 94, rule 0.5 and 5, false alarms a year).

## Items of the book plan
| Item | Lesson |
|---|---|
| Daily, weekly, periodic QA with ACR/IEC phantoms and calibration | h few, k programmes; calibration against adjustment: g |
| Statistical process control for drift | a, b, c, d, e, f |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a scatter | How does a healthy number behave? | the ordinary scatter is measured on healthy days, fixed, never moved along | five days are enough | table of baseline days |
| b two limits | 86 or 94? | limit from the need and limit from the scatter answer different questions | one limit is enough | the sixty points with both limits |
| c one point | Is every point outside a fault? | a rule has a known number of false alarms | outside means broken | - |
| d sum | How do small losses show? | subtract, add up, never below zero | look for the lowest point | ten numbers; HARDEST: same points as single values and as sum |
| e price | Which rule is best? | false alarms a year against readings until the alarm | the most sensitive rule | days against size of the change |
| f known influence | May I correct for temperature? | only with a relation measured before, and a thermometer at the right place | fit it on all days | frequency raw, corrected, over-corrected |
| g adjust | Adjust after every deviation? | adjusting for scatter adds scatter; pays only if the machine really walks | keeps the machine better | left alone against adjusted |
| h few | Which numbers, how often? | a rule counts readings, not days; a test finds only what changes its number | more tests are safer | table |
| i alarm | What first? | write down, repeat, look at what is common, change one thing at a time | adjust | order |
| j answer | | | the lowest point; the new colleague; temperature | |
| k supplementary | What do published programmes read? | | | tables |

Rivals of the answer: chance; room temperature; bottle or its place; new colleague; the cable. Each has its own clue in j.
Selection conditions of the seed are printed in the data section and named in j.

## Knowledge inventory
| Old item | New home |
|---|---|
| Acceptance against periodic tests | main, b |
| "Change matters more than value", z = -13, probability 1e-38 | b, c; far-tail probability dropped |
| Layers daily/weekly/monthly/yearly | h, k (only published programmes) |
| Harm proportional to square of the interval | h: mean hidden time is half the interval plus the readings of the rule; the square is per interval, not per year |
| Phantom filling, relaxivity, temperature | 57 owns it; here one line in f and k (ageing) |
| ACR phantom, seven tests, their limits | 59 owns it; k says only what is read how often |
| Quantitative phantoms, low field | k |
| Centre frequency, transmit gain, gradient calibration | f (frequency), g (length), h (table) |
| Shewhart, Western Electric, CUSUM, EWMA, Cpk | c, d, e; Cpk dropped (tails of a Gaussian assumed) |
| Python logging program | rebuilt: rules.py, scene.py |
| Learned reconstruction | h, one paragraph; 59 owns the subject |
| Repair table | i; causes belong to 69 and 70 |

## Corrected statements
| Old | Corrected | Basis |
|---|---|---|
| ACR recommends daily tests | technologist tests at least weekly | acr2025mriqc |
| geometry 2 mm; ghost 2.5 %; low contrast 9 | 3 mm; 3.0 %; by field | 59, acr2022phantom |
| NEMA MS 9 is stability of EPI | phased-array coils | NEMA title |
| run length of CUSUM "465" and "168" without a word | two-sided; one-sided 930 and 336 | rules.py, NIST |
| T1 of every doped water changes 1 to 2 % per kelvin | sign and size depend on the ion | 57 |
| damage per year falls with the square of the interval | per interval; per year linear | derivation in h |
| limit from ten days | ten days give 0.04 to 13 false alarms a year | rules.py |
| 0.6 for nickel, typical SNR 180, exact catalogue values | dropped, no source | - |

## Terms
| Word | First | Meaning | Confused with |
|---|---|---|---|
| خط مبنا (baseline) | a | mean and scatter of healthy days, fixed | acceptance limit |
| حد هشدار (alarm limit) | b | from the scatter; as in 69 | حد پذیرش |
| مجموع انباشته (cumulative sum) | d | losses minus allowance, added, never negative | sum of readings |
| هشدار بی‌دلیل | c | alarm with nothing changed | - |

## Neighbours
Ch 6: scatter of an SD. Ch 57: two-image SNR, limit 86, phantom temperature. Ch 27: -2555 Hz/K. Ch 59: tests, m tests. Ch 69: false alarms and rare faults, trend, date: not repeated.
