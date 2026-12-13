"""A2 tests: hand-worked cases must match to the rupee (tests first for money logic)."""
import datetime as dt

import pandas as pd
import pytest

from agents.a02_tax import Incomes, Sale, TaxBook, compute_case, load_tax_cases

BOOK = TaxBook("tax_FY2026-27.yaml")
CASES = load_tax_cases()


@pytest.mark.parametrize("row", [r for _, r in CASES.iterrows()], ids=list(CASES["case_id"]))
def test_hand_cases(row):
    got = compute_case(BOOK, row)
    assert got == pytest.approx(row["expected_tax"], abs=1.0), row["working"]


def test_exemption_used_once_per_fy():
    """Two LT equity sales in one FY share one 1.25 lakh exemption; a sale in the next FY gets a fresh one."""
    buy = dt.date(2020, 1, 1)
    sales = [Sale("a", dt.date(2026, 12, 20), buy, "equity", 200_000, 100_000),
             Sale("b", dt.date(2027, 1, 20), buy, "equity", 200_000, 100_000),
             Sale("c", dt.date(2027, 4, 5), buy, "equity", 200_000, 100_000)]
    rows, summary = BOOK.tax_on_sales(sales, "new", 45, Incomes(salary=3_000_000))
    fy1, fy2 = summary
    assert fy1["exemption_used"] == pytest.approx(125_000)
    assert fy2["exemption_used"] == pytest.approx(100_000)
    # FY 2026-27: 2L gain, 1.25L exempt -> 75,000 taxable at 12.5% + cess
    assert fy1["incremental_tax"] == pytest.approx(75_000 * 0.125 * 1.04)
    assert fy2["incremental_tax"] == pytest.approx(0.0)
    assert sum(r["exemption_used"] for r in rows) == pytest.approx(225_000)


def test_debt_fund_after_april_2023_is_slab():
    cat, rid, _ = BOOK.classify("debt_specified", dt.date(2023, 6, 1), dt.date(2030, 6, 1))
    assert cat == "slab" and rid == "CG_DEBT_SPECIFIED"
    cat_old, _, _ = BOOK.classify("debt_specified", dt.date(2022, 6, 1), dt.date(2026, 6, 1))
    assert cat_old == "ltcg_other"


def test_equity_holding_period_boundary():
    buy = dt.date(2025, 12, 13)
    assert BOOK.classify("equity", buy, dt.date(2026, 12, 13))[0] == "stcg_equity"   # exactly 12 months
    assert BOOK.classify("equity", buy, dt.date(2026, 12, 14))[0] == "ltcg_equity"   # more than 12 months


def test_grandfathering():
    s = Sale("g", dt.date(2026, 12, 13), dt.date(2015, 6, 10), "equity", 25_000, 10_000, fmv_31jan2018=15_000)
    assert BOOK.cost_of_acquisition(s) == 15_000
    s2 = Sale("g2", dt.date(2026, 12, 13), dt.date(2015, 6, 10), "equity", 12_000, 10_000, fmv_31jan2018=15_000)
    assert BOOK.cost_of_acquisition(s2) == 12_000   # FMV capped at sale value: no artificial loss


def test_insurance_exempt():
    ok, _ = BOOK.insurance_payout_exempt(135_000, 2_000_000, dt.date(2019, 1, 20))
    assert ok
    bad, _ = BOOK.insurance_payout_exempt(300_000, 2_000_000, dt.date(2019, 1, 20))
    assert not bad


def test_surcharge_cap_on_equity_marginal_rate():
    rate = BOOK.marginal_rate("new", 40, Incomes(salary=25_000_000), "ltcg_equity")
    assert rate == pytest.approx(0.125 * 1.15 * 1.04, rel=1e-6)


def test_both_rulebooks_agree_on_hand_case():
    old = TaxBook("tax_FY2025-26.yaml")
    a = BOOK.incremental_tax("new", 45, Incomes(salary=3_000_000), Incomes(ltcg_equity=900_000))
    b = old.incremental_tax("new", 45, Incomes(salary=3_000_000), Incomes(ltcg_equity=900_000))
    assert a == pytest.approx(b) == pytest.approx(100_750)
