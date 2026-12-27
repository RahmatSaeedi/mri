"""What must a small maker ask for one machine, and how much money must it have before the first sale?

    python companion/ch76/business.py                              all numbers of chapter 76
    python companion/ch76/business.py --price 58000 --deposit 0.5  the account for one price
    python companion/ch76/business.py --fixed 200000 --machines 20  your own project

All sums of the story are assumptions in euros, before tax, without profit. Sums of real makers are
their own published figures. No investment advice.
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

DAY = "2026-12-24"
SERVICE = {"fee": 4000, "parts": 800, "travel": 600, "hours": 30}   # one contract, EUR and hours a year
PERSON_HOURS = 1600                          # paid working hours of one person in a year
BOARDS, WAIT_MONTHS, IDLE_HOURS, RATE = 10000, 6, 80, 0.08    # ten boards in EUR; delay; idle hours a month; interest
WAGE = 40                                    # EUR for one paid hour, all taxes and insurance included
PARTS, WASTE, SHIP, WARRANTY = 20000, 0.05, 3000, 2000       # EUR for one machine; waste: share of the parts
FIRST_HOURS, CURVE = 350, 0.85               # hours of machine 1; hours left after each doubling
MEAN_HOURS = 250                             # rounded mean of the first ten
DESIGN_HOURS, TOOLS, OUTSIDE, ROOM = 1000, 26000, 30000, 1000  # hours, EUR, EUR, EUR a month
MONTHS, FIRST_DELIVERY = 24, 13              # length of the project, month of the first delivery
TEN = int(read("ch56", "series_magnets"))


def fixed_cost(months=MONTHS, extra=0, wage=1.0):
    """Belongs to the whole project; does not grow with the number of machines."""
    return DESIGN_HOURS * WAGE * wage + TOOLS + OUTSIDE + ROOM * months + extra


def unit_cost(hours=MEAN_HOURS, parts=PARTS, wage=1.0):
    """Paid again for every machine; waste is 5 per cent of the parts."""
    return parts * (1 + WASTE) + hours * WAGE * wage + SHIP + WARRANTY


# [start: break_even]
def break_even(price, unit, fixed):
    """Least number of sales that covers the fixed cost, or None."""
    left = price - unit                      # what one sale leaves
    return math.ceil(fixed / left - 1e-9) if left > 0 else None


def lowest_price(sold, unit, fixed, built=None):
    """Price at which the sold machines pay for everything, unsold ones included."""
    return (fixed + unit * (built or sold)) / sold
# [end: break_even]


# [start: account]
def account(price, deposit=0.0, machines=TEN, pace=1, delay=0, parts=1.0, wage=1.0):
    """Balance at the end of each month. Parts are paid and the deposit
    arrives 2 months before a delivery, the work is paid in its month,
    the rest of the price arrives 1 month after it. A delay follows the
    preparation: rent and idle wages go on, everything else waits."""
    first = FIRST_DELIVERY + delay
    end = max(MONTHS + delay, first + (machines - 1) // pace + 1)
    flow = [0.0] * (end + 1)
    for m in range(1, end + 1):
        flow[m] -= ROOM
        if m < FIRST_DELIVERY:
            flow[m] -= fixed_cost(0, wage=wage) / (FIRST_DELIVERY - 1)
        elif m < first:
            flow[m] -= IDLE_HOURS * WAGE * wage
    bought = PARTS * parts * (1 + WASTE)
    for i in range(machines):
        m = first + i // pace
        flow[m - 2] += deposit * price - bought
        flow[m] -= unit_cost(parts=PARTS * parts, wage=wage) - bought
        flow[m + 1] += (1 - deposit) * price
    balance = [0.0]
    for f in flow[1:]:
        balance.append(balance[-1] + f)
    return balance
# [end: account]


def summary(balance):
    """Deepest balance, its month, first month after it with a balance of zero or more, the end."""
    low = min(balance)
    month = balance.index(low)
    back = next((m for m in range(month, len(balance)) if balance[m] >= -1e-6), None)
    return low, month, back, balance[-1]


def interest(balance, rate=0.08):
    """Simple interest on the money that is missing at the end of each month."""
    return -sum(min(b, 0) for b in balance) * rate / 12


def hours_of(n, first=FIRST_HOURS, curve=CURVE):
    return first * curve ** math.log2(n)


def mean_hours(n, first=FIRST_HOURS, curve=CURVE):
    return sum(hours_of(i, first, curve) for i in range(1, n + 1)) / n


def annuity(rate, years):
    """Value today of 1 paid at the end of each of the years."""
    return years if rate == 0 else (1 - (1 + rate) ** -years) / rate


def service():
    """What one contract leaves before the wage, and the contracts that pay one whole person."""
    left = SERVICE["fee"] - SERVICE["parts"] - SERVICE["travel"]
    return left, left - SERVICE["hours"] * WAGE, math.ceil(PERSON_HOURS * WAGE / left)


def supplier(chance=0.10):
    """Interest on boards bought a year early, loss of a delay, its mean, the chance that makes them equal."""
    stock, delay = BOARDS * RATE, WAIT_MONTHS * (ROOM + IDLE_HOURS * WAGE)
    return stock, delay, chance * delay, stock / delay


def both_fail(own=0.05, shared=0.05):
    """Two suppliers, each with its own cause of failure and one cause in common."""
    return 1 - (1 - own) * (1 - shared), shared + (1 - shared) * own ** 2


HOSPITAL = {  # assumed: price, room, years, service, people, other a year, examinations a year
    "portable": (300000, 0, 10, 30000, 60000, 10000, 1000),
    "fixed": (1200000, 400000, 10, 100000, 150000, 40000, 5000)}


def per_year(name, scans=None):
    price, room, years, service, people, other, n = HOSPITAL[name]
    parts = {"machine": price / years, "room": room / years, "service": service, "people": people, "other": other}
    total = sum(parts.values())
    return parts, total, total / (scans or n)


# Hyperfine, its own figures for 2025, million USD
HY = {"systems": 38, "device": 11.398, "service": 2.165, "device_cost": 5.755, "service_cost": 1.055,
      "rnd": 17.451, "general": 16.253, "selling": 10.134}


def hyperfine():
    running = HY["rnd"] + HY["general"] + HY["selling"]
    revenue, cost = HY["device"] + HY["service"], HY["device_cost"] + HY["service_cost"]
    left = (HY["device"] - HY["device_cost"]) / HY["systems"]
    need = (running - (HY["service"] - HY["service_cost"])) / left
    return revenue, cost, running, revenue - cost - running, left, need


PRICE, SOLD, DEPOSIT = 58000, 8, 0.5         # the offer of the group, chosen
OPEN_SAVED = 120000                          # assumed: 3000 design hours that the open design saves


def cautious(price=PRICE):
    """Eight sales, six months of delay: cost of the delay, interest, fixed cost, lowest price."""
    delay = WAIT_MONTHS * (ROOM + IDLE_HOURS * WAGE)
    loan = interest(account(price, DEPOSIT, SOLD, delay=WAIT_MONTHS))
    total = fixed_cost() + delay + loan
    return delay, loan, total, lowest_price(SOLD, unit_cost(), total)


def need(parts=1.0, wage=1.0, price=PRICE):
    """Deepest balance of the cautious case and the interest of the same account."""
    b = account(price, DEPOSIT, SOLD, delay=WAIT_MONTHS, parts=parts, wage=wage)
    return -min(b), interest(b), b[-1] - interest(b)


def sensitivity():
    """Lowest price for ten sold machines; one assumption one third lower or higher; EUR."""
    a, b = 2 / 3, 4 / 3
    u, f = unit_cost(), fixed_cost()
    low = lambda unit=u, fixed=f, sold=TEN: lowest_price(sold, unit, fixed)
    return [("parts and waste", low(unit_cost(parts=PARTS * a)), low(unit_cost(parts=PARTS * b))),
            ("wage of one hour", low(unit_cost(wage=a), fixed_cost(wage=a)), low(unit_cost(wage=b), fixed_cost(wage=b))),
            ("machines sold (13 or 7)", low(sold=13), low(sold=7)),
            ("hours for one machine", low(unit_cost(MEAN_HOURS * a)), low(unit_cost(MEAN_HOURS * b))),
            ("preparation", low(fixed=f - 32000), low(fixed=f + 32000)),
            ("transport", low(u - SHIP / 3), low(u + SHIP / 3)),
            ("room", low(fixed=f - 8000), low(fixed=f + 8000)),
            ("guarantee", low(u - WARRANTY / 3), low(u + WARRANTY / 3))]


def text():
    f = "{:<58}{}".format
    e = lambda v: f"{v:,.0f}".replace(",", " ")
    u, o = unit_cost(), fixed_cost()
    lines = ["ONE MACHINE AND THE PROJECT (assumed, EUR)", f("cost of one machine", e(u)), f("fixed cost of the project", e(o)),
             f("24 000: left by one sale, ten machines", f"{e(24000 - u)}  {e(10 * (24000 - u) - o)}")]
    for p in (24000, 40000, 48000, 58000, 60000):
        lines.append(f(f"break-even at {e(p)}", break_even(p, u, o) or "never"))
    lines += [f("lowest price, ten sold", e(lowest_price(10, u, o))),
              f("lowest price, eight sold, built on order", e(lowest_price(8, u, o))),
              f("lowest price, ten built, eight sold", e(lowest_price(8, u, o, 10))), "",
              "ACCOUNT, ten machines, one a month: deepest, month, back at zero, end"]
    for p, d in ((60000, 0), (60000, .5), (PRICE, 0), (PRICE, .5)):
        b = account(p, d)
        s = summary(b)
        lines.append(f(f"{e(p)}, deposit {d:.0%}", f"{e(s[0])}, {s[1]}, {s[2]}, {e(s[3])}; interest 8 %: {e(interest(b))}"))
    c = cautious()
    lines += ["", "CAUTIOUS CASE: 8 sold, half in advance, 6 months of delay (EUR)",
              f("delay, interest, fixed cost, lowest price", "  ".join(e(v) for v in c)),
              f("break-even at the offer: cautious, without delay and loan",
                f"{break_even(PRICE, u, c[2])} ({c[2] / (PRICE - u):.2f}), {break_even(PRICE, u, o)} ({o / (PRICE - u):.2f})")]
    b = account(PRICE, .5, 8, delay=6)
    s = summary(b)
    below = [-v for v in b if v < 0]
    lines += [f("deepest, month, back, end", f"{e(s[0])}, {s[1]}, {s[2]}, {e(s[3])}"),
              f("months below zero, mean missing", f"{len(below)}, {e(sum(below) / len(below))}")]
    for n, k in (("as assumed", {}), ("parts +1/3", {"parts": 4 / 3}), ("wage +1/3", {"wage": 4 / 3}), ("both +1/3", {"parts": 4 / 3, "wage": 4 / 3})):
        d = need(**k)
        lines.append(f(f"need {n}: deepest, interest, end after interest", "  ".join(e(v) for v in d)))
    b3 = account(PRICE, .5, 8)
    lines += [f("the offer, 8 sold, no delay: deepest, month, back", ", ".join(e(v) for v in summary(b3)[:3])),
              f("three sold: lowest price, result at the offer", f"{e(lowest_price(3, u, o))}  {e(3 * (PRICE - u) - o)}")]
    lines += ["", "LEARNING (350 hours, 85 % after each doubling)"]
    for n in (1, 2, 4, 8, 10, 100):
        lines.append(f(f"machine {n}: hours, cost EUR", f"{hours_of(n):.0f}  {e(unit_cost(hours_of(n)))}"))
    lines += [f("mean of ten, hours", f"{mean_hours(10):.1f}"),
              f("wrong: 85 % on the whole cost, machine 100", e(unit_cost(350) * .85 ** math.log2(100))),
              f("mean of ten with 80 %, 90 %, 100 %", "  ".join(f"{mean_hours(10, curve=c):.0f}" for c in (.8, .9, 1))), "",
              "HOSPITAL (assumed, EUR a year; EUR for one examination)"]
    for n in HOSPITAL:
        lines.append(f(n, f"{e(per_year(n)[1])}  {per_year(n)[2]:.0f}"))
    lines.append(f("fixed machine with 1000 examinations", f"{per_year('fixed', 1000)[2]:.0f}"))
    a = annuity(.035, 10)
    lines.append(f("examination with interest 3.5 %: portable, fixed", f"{(300 / a + 100):.1f}  {(1600 / a + 290) / 5:.1f}"))
    lines.append(f("lowest price for ten, open design saves 2000, 3000, 4000 h",
                   "  ".join(f"{e(lowest_price(10, u, o + h * WAGE))} ({h * WAGE / 10 / lowest_price(10, u, o + h * WAGE):.0%})" for h in (2000, 3000, 4000))))
    for r in (0, .035, .10):
        a = annuity(r, 10)
        lines.append(f(f"interest {r:.1%}: factor, 300+30 a year, 380+18 a year",
                       f"{a:.3f}  {e(300000 + 30000 * a)}  {e(380000 + 18000 * a)}"))
    lines += ["", "SERVICE AND SUPPLIERS (assumed)",
              f("one contract: before wage, after wage; contracts", "  ".join(e(v) for v in service())),
              f("stock, delay, mean loss at 10 %; equal at", "  ".join(e(v) for v in supplier()[:3]) + f"; {supplier()[3]:.3f}"),
              f("two suppliers: one fails, both fail", "{:.4f}  {:.4f}".format(*both_fail()))]
    h = hyperfine()
    lines += ["", "HYPERFINE 2025, own figures, million USD",
              f("revenue, cost of sales, running costs, balance", "  ".join(f"{v:.3f}" for v in h[:4])),
              f("left by one system; systems for zero", f"{h[4]:.4f}  {h[5]:.0f}"), "", "LOWEST PRICE FOR TEN, one assumption 1/3 lower or higher (EUR)"]
    lines += [f(n, f"{e(a)}  {e(b)}") for n, a, b in sensitivity()]
    return lines


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--price", type=float)
    p.add_argument("--deposit", type=float, default=0.0)
    p.add_argument("--machines", type=int, default=TEN)
    p.add_argument("--fixed", type=float)
    a = p.parse_args()
    if a.price or a.fixed:
        fixed = a.fixed or fixed_cost()
        price = a.price or lowest_price(a.machines, unit_cost(), fixed)
        print(f"one machine costs {unit_cost()}, fixed {fixed:.0f}; price {price:.0f}: "
              f"break-even {break_even(price, unit_cost(), fixed) or 'never'}")
        if not a.fixed:
            low, month, back, end = summary(account(price, a.deposit, a.machines))
            print(f"deepest {low:.0f} in month {month}; back at zero in month {back}; end {end:.0f}")
        return
    write_output(__file__, "business", text())
    write_csv("ch76-account.csv", ("m", "plain", "deposit"),
              [(m, x / 1000, y / 1000) for m, (x, y) in enumerate(zip(account(60000), account(60000, .5)))])
    write_csv("ch76-learning.csv", ("n", "bought", "total", "wrong"),
              [(n, unit_cost(0) / 1000, unit_cost(hours_of(n)) / 1000, unit_cost(350) * CURVE ** math.log2(n) / 1000) for n in range(1, 101)])
    rec = lambda v, unit, note, tag="computed": {"value": v, "unit": unit, "note": note, "tag": tag,
                                                 "source": "companion/ch76/business.py", "retrieved": DAY}
    publish("ch76", {
        "bench_parts_cost": rec(PARTS, "EUR", "parts of one bench machine, assumption of the story", "assumed"),
        "bench_unit_cost": rec(unit_cost(), "EUR", "cost of one bench machine with work, rejects, transport and guarantee; all assumed"),
        "bench_once_cost": rec(fixed_cost(), "EUR", "fixed cost of the project of ten machines, without delay and interest; all assumed"),
        "bench_lowest_price_ten": rec(lowest_price(10, unit_cost(), fixed_cost()), "EUR", "lowest price if all ten are sold, no profit, no interest"),
        "bench_price_offer": rec(PRICE, "EUR", "price offered in chapter 76, chosen above the lowest price of the cautious case", "assumed"),
        "bench_orders_before_start": rec(SOLD, "", "signed orders that the group wants before the preparation begins; three universities have asked", "assumed"),
        "bench_fixed_cost_cautious": rec(round(cautious()[2]), "EUR", "fixed cost with six months of delay and interest, eight sales, half in advance"),
        "bench_deepest_balance_offer": rec(-round(need()[0]), "EUR", "deepest balance at the offered price: eight sales, half paid 2 months before delivery, six months of delay, without interest")})


if __name__ == "__main__":
    main()
