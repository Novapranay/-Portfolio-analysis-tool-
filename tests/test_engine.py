"""Engine / A7: zero volatility = deterministic projection; percentiles ordered; FD taxed yearly."""
import datetime as dt

import numpy as np

from agents.engine import Household, Plan, Position, Returns, cma_log_returns, simulate


def hh(years=10, m_slab=0.3):
    T = years * 12
    z = np.zeros(T + 1)
    return Household(as_of=dt.date(2026, 12, 13), age=50, retirement_age=50 + years, end_age=50 + years,
                     monthly_saving=z.copy(), spending_real_monthly=0.0, streams_real_monthly=z.copy(),
                     streams_nominal_monthly=z.copy(), m_slab=np.full(T + 1, m_slab), r_equity=np.full(T + 1, 0.13),
                     r_other=np.full(T + 1, 0.13), spend_from_month=10 ** 9)


def test_fund_grows_at_cma_minus_ter(settings):
    cma = settings["cma"]
    p = Position(id="f", driver="equity", value=100.0, cost=100.0, ter=0.0, tax_kind="exempt")
    r = simulate(Plan("x", [p]), hh(10), Returns(1, constant=cma_log_returns(cma)), checkpoint_ages=[60])
    nominal = r.final_values["f"][0]
    assert abs(nominal / 100 - (1 + cma["equity"]) ** 10) < 1e-6


def test_fd_interest_taxed_every_year():
    p = Position(id="fd", driver="fixed", value=100.0, cost=100.0, rate=0.07, tax_kind="interest")
    const = {k: 0.0 for k in ("equity", "equity_active", "hybrid", "debt", "liquid", "gold", "arbitrage",
                               "inflation", "unlisted")}
    r = simulate(Plan("x", [p]), hh(10, 0.312), Returns(1, constant=const))
    v = r.final_values["fd"][0]
    # replicate by hand: interest credited monthly at 7%/12, this FY's interest taxed at 31.2% each March
    exp, acc = 100.0, 0.0
    for t in range(1, 121):                       # month 1 = Jan 2027 (valuation date 13 Dec 2026)
        i = exp * 0.07 / 12
        exp, acc = exp + i, acc + i
        if (12 + t - 1) % 12 + 1 == 3:             # end of March
            exp, acc = exp - acc * 0.312, 0.0
    assert abs(v - exp) / exp < 1e-6
    assert v / 100 < (1 + 0.07 / 12) ** 120        # tax is really taken


def test_bootstrap_zero_vol_matches_deterministic(settings):
    from agents import a03_market_data as a3, a07_montecarlo as a7
    store, _, _ = a3.build_store(settings, "test", None, offline=True)
    H, _ = a7.history_matrix(store, settings)
    p = [Position(id="f", driver="hybrid", value=100.0, cost=100.0, ter=0.01, tax_kind="equity")]
    h = hh(10)
    z, _ = a7.run_plan(Plan("x", p), h, H, settings, 30, 1, zero_vol=True, ages=[60])
    d = simulate(Plan("x", [Position(id="f", driver="hybrid", value=100.0, cost=100.0, ter=0.01,
                                     tax_kind="equity")]), h, Returns(1, constant=cma_log_returns(settings["cma"])),
                 checkpoint_ages=[60])
    assert abs(np.median(z.wealth_real[60]) - d.wealth_real[60][0]) < 1e-6
    r, _ = a7.run_plan(Plan("x", [Position(id="f", driver="equity", value=100.0, cost=100.0, tax_kind="equity")]),
                       h, H, settings, 400, 1, ages=[60])
    w = r.wealth_real[60]
    assert np.percentile(w, 10) <= np.percentile(w, 50) <= np.percentile(w, 90)
