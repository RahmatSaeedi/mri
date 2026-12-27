# Chapter 68: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity: two parts with the same mean life (24 months) are both exchanged every year. Failures of the pump fall from 52 to 8, failures of the board go from 52 to 55. Which part should go on being exchanged early? Quantity: down hours a year and machine.
- The fact that decides it: whether the failure rate rises with age (lesson a), read from ages and not from dates (b).
- The answer on the last page: pump at about one year, 28.1 to 10.2 h; board after failure, 28.1 instead of 34.4 h; together 56.2 / 44.6 / 38.3 h.
- Later chapters need: hours of one exchange, best age, heater level, interval of the maker, waits (handover ch68).

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-age | Does an old part fail more easily than a new one? | rate = failures / months at risk, in each class of age; it can fall, stay, rise | everything wears | three rates |
| b-record | Can the log tell which part is which? | dates are alike, ages are not; sound parts count | look for a rhythm in the dates | dates and ages |
| c-same | Same mean, same day: what does exchange do? | exchange cuts long lives; it only gains if young parts fail less | same mean, same gain | ten bars cut at 12 months |
| d-best | At which age? | minimum of hours; flat; mean life is late | mean life, or 80 per cent of MTBF | curve of hours against age |
| e-harm | Can maintenance make failures? | each exchange brings its own | more is better | split bars |
| f-check | How often to look? | shortest plausible warning time minus preparation; hidden: half the interval | once a year for everything | sign and checks |
| g-head | What is read each day? | heater falls months before the level | the level is the sign | heater against months |
| h-stop | How long without cooling? | compare the hold time at the level of that day (70 per cent: 5.6 days) with the wait for the part | little helium, little maintenance | bars on a logarithmic axis |
| i-calendar | What about the rest? | four questions (harm or fixed interval, hidden, sign, age) choose the method; a named person for each test | a calendar is a plan | four questions |
| j-answer | the opening question | | | hours of three plans |

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Three ways of maintenance | concept | f, i, j |
| Weibull reliability and rate | result | a in words; derivations |
| Best interval, renewal reward, numerical search | derivation | c, d, derivations, program |
| MTBF, MTTR, three availabilities | result | duplicate of chapter 67 |
| Boil-off from level, hold time | result | g, h with the numbers of chapter 25 |
| Helium-free magnets | state | h |
| RPN table | method | dropped: numbers were invented; hazards belong to 62 |
| Cold-head sheet, steps | procedure | dropped (safety); a record to read in i |
| Master table | data | i, as an example without invented intervals |
| Image tests and tolerances | data | chapter 60 |
| Repair entries | data | chapter 70, 71 |

## Statements of the old text that were corrected

| Old | Now |
|---|---|
| Costs, revenue, life 18 000 h and shape 2.5 of an adsorber without source | hours, named as assumptions |
| Adsorber inside the cold head | in the compressor; not used |
| Best age 7280 h used as support for "yearly service" | the best age follows from assumptions only |
| 6 % times 10 L = 60 L | loss in litres and in watts |
| 800 L last 16 days at 1.5 W | 10 days (6 to 18), chapter 25, with the shield warming |
| MTTR with waiting time called repair time; "inherent availability" | chapter 67 |
| Most MRI magnets have pulse tubes; HTS made low-helium magnets possible | removed; the sealed magnets sold are NbTi (25) |
| Targets of 95 and 98 to 99 % without source | removed |
| Steps on the cold head and compressor | removed |

## Programs and second routes
`companion/ch68/interval.py`; tests: closed forms, condition of the optimum, event by event, random signs.

## Not done, and why
No published failure rate against age of MRI cold heads was found (web search, makers' pages, patents, 2026-12-24); the chapter says so. No study with a count of failures before and after preventive exchange on MRI was found.
