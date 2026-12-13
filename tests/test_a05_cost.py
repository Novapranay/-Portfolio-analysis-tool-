"""A5: the waterfall adds up; exit load only on young lots; liquidation break-even beats naive."""
from agents import a04_products as a4, a05_costs as a5
from agents.a04_products import exit_load_rate


def test_waterfall_sums(p0, book, settings):
    pf, models, ctx = p0
    ids = [h.id for h in pf.holdings if h.proposal.action != "retain" and not h.locked]
    sw = a5.switch_today(pf, models, book, "new", ids)
    wf = sw["waterfall"]
    assert abs(wf[0][1] + sum(v for _, v in wf[1:-1]) - wf[-1][1]) < 0.01
    t = sw["totals"]
    assert abs(t["gross"] - t["net"] - t["cash_cost"]) < 0.01


def test_exit_load_only_on_young_lots(p0, book):
    pf, models, ctx = p0
    m = models["ci_active_largecap"]
    sw = a5.switch_today(pf, models, book, "new", ["ci_active_largecap"])
    young = sum(l.value for l in m.h.lots if (pf.as_of - l.buy_date).days < 365)
    assert abs(sw["rows"]["ci_active_largecap"]["exit_load"] - 0.01 * young) < 1
    assert exit_load_rate("one_pct_1y", 400) == 0.0 and exit_load_rate("one_pct_1y", 10) == 0.01


def test_endowment_reproduces_brief(p0):
    pf, models, ctx = p0
    e = models["ci_endowment"]
    assert abs(e.irr - 0.05) <= 0.0025
    assert len(e.premium_dates) == 12


def test_fd_post_tax_rate(p0):
    pf, models, ctx = p0
    fd = models["ci_fd"]
    assert abs(fd.rate * (1 - fd.m_slab) - 0.0482) < 0.0002


def test_liquidation_break_even_shorter_than_naive(p0, book, settings):
    pf, models, ctx = p0
    _, out, log = a5.run(pf, models, ctx, book, settings, "test", None, "new")
    assert not log.failed
    assert out["liquidation_break_even_months"] / 12 < out["naive_break_even_years"]


def test_break_even_means_stays_ahead():
    import numpy as np
    from agents.a05_costs import first_cross
    stay = np.array([100, 100, 100, 100, 100.0])
    assert first_cross(stay, np.array([90, 101, 102, 103, 104.0])) == 1
    assert first_cross(stay, np.array([90, 101, 99, 103, 104.0])) == 3       # dips behind in month 2
    assert first_cross(stay, np.array([90, 101, 102, 99, 98.0])) is None      # ahead early, behind later
    assert first_cross(stay, np.array([90, 95, 97, 99, 98.0])) is None


def test_gold_etf_switch_has_no_break_even(p0, book, settings):
    pf, models, ctx = p0
    _, out, _ = a5.run(pf, models, ctx, book, settings, "test", None, "new")
    g = out["per_holding"]["ci_gold_physical"]
    assert not g["switch_worth_it"] and g["break_even_months"] is None
