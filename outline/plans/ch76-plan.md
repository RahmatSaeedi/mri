# Chapter 76: plan

Title proposed: «ساخت به‌عنوان کسب‌وکار: هزینه، قیمت، پول لازم و طرح متن‌باز»

## The chapter in four lines
- Opening: three universities ask for the bench machine (teaching, phantoms only). Zohreh proposes 24 000 EUR because the parts cost 20 000. **At which price and after how many machines is the money back, how much money is needed until then, and which part of this does the open design change?**
- Deciding facts: 36 000 EUR a machine, not 20 000 (a); 120 000 EUR once (b); money leaves before it comes (c).
- Answer: at 24 000 never; ten sold need 48 000; offer 58 000 with half in advance (round two), break-even at the eighth sale with six months of delay, account above zero in month 26, about 140 000 needed (careful: 165 000), eight signed orders before the preparation; the open design lowers the least price by one fifth (60 to 48), by our assumption.
- For later chapters: `bench_unit_cost`, `bench_once_cost`, `bench_price_offer` in companion/ch76/expected/handover.json.

## Lessons
| label | one idea | natural wrong guess | picture |
|:--|:--|:--|:--|
| a-parts | parts are one share of the cost of a machine | parts = cost | stacked bar with the price |
| b-once | break-even = once / left by one sale | more sales always help | two straight lines |
| c-account | deepest point of the account (hardest picture) | profit means enough money | balance by month |
| d-learning | only hours fall with each doubling | the whole cost falls | cost of the nth machine |
| e-supplier | a missing part costs the delay, not its price | two suppliers are independent | two paths, one chip |
| f-service | readiness costs too | service is pure income | table |
| g-hospital | total cost of ownership per examination | cheap magnet, cheap examination | two bars |
| h-open | the design is copied, not work, evidence, guarantee | open = free | one repository, three makers |
| i-company | capital is not income | 90 million = success | income and costs |
| j-answer | price, number, money, sensitivity | | bars of the lowest price |

## Inventory of the old chapter
Kept: cost of goods, margin/markup (example), one-time costs, break-even, cumulative cash flow, Wright curve with floor, second source and stock, runway and dilution (example), service contract, total cost of ownership, present value, licences, forks need their own evidence, 90 million round. Out: shares of cost of a 1.5 T and a 64 mT machine, funding table, price of Swoop, "most margins 50 to 70 per cent" (no source); risk index L/Lref·1/N·w (arbitrary); magnet cost with B0 squared (energy is not cost; chapters 20 to 22). Elsewhere: Poisson spares (72), availability (67), steps of permission (75), team of a company (no idea of its own; only the wage in the service lesson).

## Corrected (old → now)
| old | now | source |
|:--|:--|:--|
| 85 % on the whole cost, hundredth machine at one third | only hours: 40 000 to 30 800 EUR | hirschmann1964learning |
| 90 million USD in early rounds | Series D, February 2021 | hartford2021hyperfine |
| thousands of units assumed for a portable maker | 38 systems sold in 2025 | hyperfine2025fy |
| evidence of forks completely unshared | shared examples and templates exist, tests of one's own machine remain | osii2026commons |
| yearly and one-time costs mixed in one break-even | one-time costs for a project of stated length | |
| two sources halve the risk | common cause | |

## Programs, second route
business.py; tests sell one machine after another, add dated payments, sum ten terms.

## Not done
No price of helium for late 2026, no public cost of evidence for an MRI device, no published open build with recorded hours and all costs: none found.
