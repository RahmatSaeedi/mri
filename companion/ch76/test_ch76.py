"""Chapter 76: sums by hand, a second route for every formula, the printed claims."""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import business as b  # noqa: E402

U, F = 36000, 120000


def test_costs_by_hand():
    assert 20000 + 1000 + 250 * 40 + 3000 + 2000 == b.unit_cost() == U
    assert 40000 + 26000 + 30000 + 24000 == b.fixed_cost() == F


def test_break_even_by_selling_one_after_the_other():
    for price in (37000, 40000, 48000, 58000, 60000):
        money, n = -F, 0
        while money < 0:
            money, n = money + price - U, n + 1
        assert b.break_even(price, U, F) == n
    assert b.break_even(24000, U, F) is None and b.break_even(U, U, F) is None
    assert [b.break_even(p, U, F) for p in (40000, 48000, 58000, 60000)] == [30, 10, 6, 5]


def test_lowest_price_closes_the_account():
    for sold, built in ((10, 10), (8, 8), (8, 10), (5, 5)):
        p = b.lowest_price(sold, U, F, built)
        assert math.isclose(sold * p, F + built * U)
    assert b.lowest_price(8, U, F) == 51000 and b.lowest_price(8, U, F, 10) == 60000


def by_dates(price, deposit, n, delay=0, parts=1.0, wage=1.0):
    """Second route: a list of dated payments, added up afterwards."""
    last = max(24 + delay, 13 + delay + n)
    pay = [(m, -(56000 + 40000 * wage) / 12) for m in range(1, 13)] + [(m, -1000) for m in range(1, last + 1)]
    pay += [(m, -3200 * wage) for m in range(13, 13 + delay)]
    for m in range(13 + delay, 13 + delay + n):
        pay += [(m - 2, -21000 * parts), (m - 2, deposit * price), (m, -5000 - 10000 * wage), (m + 1, (1 - deposit) * price)]
    return [sum(v for t, v in pay if t <= m) for m in range(last + 1)]


@pytest.mark.parametrize("price,deposit,n,more", [
    (60000, 0, 10, {}), (60000, .5, 10, {}), (58000, .5, 8, {}), (58000, .5, 8, {"delay": 6}),
    (58000, .5, 8, {"delay": 6, "parts": 4 / 3}), (58000, .5, 8, {"delay": 6, "wage": 4 / 3})])
def test_account(price, deposit, n, more):
    assert b.account(price, deposit, n, **more) == pytest.approx(by_dates(price, deposit, n, **more))


def test_end_of_the_account():
    assert b.account(60000)[-1] == pytest.approx(10 * (60000 - U) - F)
    assert b.account(58000, .5, 8, delay=6)[-1] == pytest.approx(8 * (58000 - U) - F - 25200)


def test_deepest_points():
    assert b.summary(b.account(60000))[:3] == pytest.approx((-187000, 13, 21))
    assert b.summary(b.account(80000))[:2] == pytest.approx((-187000, 13))         # the price does not change it
    assert b.summary(b.account(60000, .5))[:2] == pytest.approx((-97000, 13))
    assert min(b.account(60000, pace=2)) == pytest.approx(-265000)


def test_the_offer():
    delay, loan, total, price = b.cautious()
    assert delay == 25200 and round(loan, -2) == 12400 and round(total, -2) == 157600
    assert round(price, -2) == 55700 < b.PRICE == 58000
    assert b.break_even(b.PRICE, U, total) == 8 and b.break_even(b.PRICE, U, F) == 6
    low = min(by_dates(58000, .5, 8, 6))
    assert low == pytest.approx(-(96000 + 19000 + 63000 + 15000 + 19200) + 3 * 29000) == pytest.approx(-125200)
    assert b.summary(b.account(58000, .5, 8, delay=6))[1:3] == (19, 26)
    assert abs(74000 * .08 * 25 / 12 - loan) < 100                                 # estimate by hand in the text
    assert [round(sum(b.need(**k)[:2]), -3) for k in ({}, {"parts": 4 / 3}, {"wage": 4 / 3}, {"parts": 4 / 3, "wage": 4 / 3})] == [138000, 162000, 164000, 189000]
    assert b.lowest_price(3, U, F) == 76000 and 3 * (58000 - U) - F == -54000
    dear = (F + delay + b.need(parts=4 / 3)[1]) / 8 + U + 7000
    assert round(dear, -3) == 63000


def test_learning():
    assert math.isclose(b.hours_of(8), 350 * .85 ** 3) and round(b.hours_of(100)) == 119
    assert abs(b.mean_hours(10) - 250) < 1.5
    assert round(b.unit_cost(b.hours_of(100)), -2) == 30800 and b.unit_cost(b.hours_of(1)) == 40000
    assert 350 * 40 * .85 ** math.log2(100) + 26000 == pytest.approx(b.unit_cost(b.hours_of(100)))
    assert round(40000 * .85 ** math.log2(100), -2) == 13600


def test_supplier_and_service():
    stock, delay, mean, equal = b.supplier()
    assert (stock, delay, round(mean)) == (800, 25200, 2520) and round(equal, 3) == 0.032
    one, both = b.both_fail()
    assert round(one, 4) == 0.0975 and round(both, 3) == 0.052
    assert b.service() == (2600, 1400, 25)


def test_hospital():
    assert b.per_year("portable")[1:] == (130000, 130) and b.per_year("fixed")[1:] == (450000, 90)
    for r in (.035, .10):
        assert math.isclose(b.annuity(r, 10), sum((1 + r) ** -k for k in range(1, 11)))
    x = lambda r: 300 + 30 * b.annuity(r, 10) - 380 - 18 * b.annuity(r, 10)
    assert x(0) == 40 and x(.08) > 0 > x(.082)


def test_published_figures():
    revenue, cost, running, left_over, left, need = b.hyperfine()
    assert round(revenue, 3) == 13.563 and round(cost, 3) == 6.810 and round(running, 3) == 43.838
    assert round(left_over, 1) == -37.1 and abs(left - 0.1485) < 1e-4 and round(need) == 288
    assert 3000 + 5000 + 200 + 500 + 1000 + 300 + 50 + 1000 + 2000 + 100 == 13150


def test_sensitivity():
    r = {n: (x, y) for n, x, y in b.sensitivity()}
    assert r["parts and waste"] == pytest.approx((41000, 55000))
    assert r["wage of one hour"] == pytest.approx((36000 - 3333.33 + 12000 - 1333.33, 52666.67), abs=1)
    assert [round(v) for v in r["machines sold (13 or 7)"]] == [45231, 53143]
    assert r["preparation"] == (44800, 51200) and r["room"] == (47200, 48800)
    assert 2 / 3 * U == 24000                                                      # every cost one third lower
    for hours, price, share in ((2000, 56000, .14), (3000, 60000, .20), (4000, 64000, .25)):
        p = b.lowest_price(10, U, F + 40 * hours)
        assert p == price and round(1 - 48000 / p, 2) == share


def test_present_value_of_an_examination():
    a = b.annuity(.035, 10)
    assert round(300 / a + 100) == 136 and int((1600 / a + 290) / 5) == 96


def test_systems_of_2026():
    assert 10 + 12 + 14 == 36
