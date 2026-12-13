"""The cash-flow engine shared by A5 (deterministic break-even), A7 (Monte
Carlo) and A8 (strategies). One set of rules, so a number in the cost table
and a number in the simulation can never disagree on mechanics.

A *plan* is a list of positions (things you own), plus what happens over
time: monthly saving, premiums, scheduled switches (transfers), income
streams after retirement, and withdrawals to pay for retirement spending.

The engine steps month by month for many paths at once (NumPy arrays of
shape [paths]). Each month:
  1. every position grows with its return driver, minus its fee (TER);
  2. saving and contributions are added (before retirement);
  3. scheduled transfers happen (sell -> tax -> buy);
  4. after retirement, spending minus pension income is withdrawn
     pro-rata from liquid positions, grossed up for tax;
  5. at the end of March, interest accrued in the financial year is taxed
     at the slab rate (FD interest is taxed every year, even if unpaid),
     and the equity exemption resets (optionally harvesting gains);
  6. a path is "ruined" when liquid money cannot pay the month's need.

Money is nominal inside the engine; results are deflated by each path's
own inflation to today's rupees ("real").
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

import numpy as np

from .common import add_months

DRIVERS = ["equity", "equity_active", "hybrid", "debt", "liquid", "gold", "arbitrage", "inflation", "unlisted"]
INTEREST_KINDS = ("interest",)


@dataclass
class Position:
    id: str
    driver: str                 # market driver name, or "fixed" / "contract" / "real_estate"
    value: float
    cost: float
    ter: float = 0.0            # yearly fee taken from value
    tax_kind: str = "exempt"    # equity | debt_slab | gold | unlisted | interest | exempt
    rate: float = 0.0           # fixed-rate products / endowment IRR
    liquid_from: int = 0        # month it can be sold to pay for spending (10**9 = never)
    financial: bool = True      # False = property (excluded from financial wealth)
    exit_cost: float = 0.0      # fraction lost on liquidation (gold buy-back)
    commission: float = 0.0     # yearly trail commission inside the TER (regular plans)
    label: str = ""
    # endowment contract
    premiums: list = field(default_factory=list)   # [(month, amount)] paid from outside the portfolio
    maturity: tuple | None = None                  # (month, payout)
    maturity_to: str | None = None                 # position id that receives the payout
    premium_commission: float = 0.0
    # contributions (EPF/PPF/GPF/NPS)
    monthly_contribution: float = 0.0
    annual_contribution: float = 0.0
    contribution_growth: float = 0.0
    contribution_until: int = 0


@dataclass
class Transfer:
    month: int
    source: str
    fraction: float             # of the source's value at that month
    targets: dict               # {position id: share}
    penalty: float = 0.0        # e.g. FD broken early (fraction of amount)
    exit_load: float = 0.0
    label: str = ""


@dataclass
class Plan:
    name: str
    positions: list[Position]
    saving_alloc: dict = field(default_factory=dict)       # {position id: share} for monthly saving
    flows: list = field(default_factory=list)              # [(month, amount, position id)] extra money in (+) or out (-)
    transfers: list[Transfer] = field(default_factory=list)
    surplus_to: str | None = None                          # where retirement surpluses go
    harvest: bool = False                                  # book ₹1.25L of equity gains tax-free each March
    exemption_used_first_fy: float = 0.0                   # already used this FY (e.g. by today's switch)
    notes: list = field(default_factory=list)


@dataclass
class Household:
    """Everything about the person the engine needs (independent of strategy)."""
    as_of: dt.date
    age: float
    retirement_age: float
    end_age: float
    monthly_saving: np.ndarray          # nominal saving per month [T+1]
    spending_real_monthly: float        # retirement spending, today's rupees
    streams_real_monthly: np.ndarray    # after-tax indexed income in today's rupees [T+1]
    streams_nominal_monthly: np.ndarray # after-tax non-indexed income (annuity) [T+1]
    m_slab: np.ndarray                  # marginal slab rate by month [T+1]
    r_equity: np.ndarray                # effective LTCG equity rate incl. surcharge/cess [T+1]
    r_other: np.ndarray                 # effective LT rate gold/unlisted [T+1]
    exemption_real: float = 125000.0
    stamp_duty: float = 0.00005
    spend_from_month: int | None = None # default: retirement month
    # rates for the wealth measure: everything cashed out in one year (D30); None = same as above
    m_slab_liq: np.ndarray | None = None
    r_equity_liq: np.ndarray | None = None
    r_other_liq: np.ndarray | None = None

    @property
    def T(self) -> int:
        return int(round((self.end_age - self.age) * 12))

    @property
    def ret_month(self) -> int:
        return max(0, int(round((self.retirement_age - self.age) * 12)))


class Returns:
    """Monthly log-returns per driver: either a callable(t) -> {driver: array[paths]}
    or constant (deterministic) values."""

    def __init__(self, paths: int, sampler=None, constant: dict | None = None):
        self.paths, self.sampler, self.constant = paths, sampler, constant

    def at(self, t: int) -> dict:
        if self.constant is not None:
            return {k: np.full(self.paths, v) for k, v in self.constant.items()}
        return self.sampler(t)


@dataclass
class Result:
    ages: list
    wealth_real: dict                    # age -> after-tax financial wealth, today's rupees [paths]
    gross_real: dict
    property_real: dict
    ruin_month: np.ndarray               # -1 = never
    yearly_pct: dict                     # 'p10'/'p50'/'p90' -> list by year (real after-tax wealth)
    yearly_age: list
    fees_real: np.ndarray                # PV-free sum of fees deflated to today's rupees
    commission_real: np.ndarray
    tax_real: np.ndarray
    monthly_liq_nominal: np.ndarray | None = None   # [paths, T+1] when recorded
    final_values: dict | None = None


def _resolve_liquid(p: Position, ret_m: int) -> int:
    return p.liquid_from


def simulate(plan: Plan, hh: Household, returns: Returns, record_monthly: bool = False,
             checkpoint_ages: list | None = None, horizon_months: int | None = None) -> Result:
    P = returns.paths
    T = horizon_months if horizon_months is not None else hh.T
    pos = plan.positions
    K = len(pos)
    idx = {p.id: i for i, p in enumerate(pos)}
    V = np.zeros((P, K))
    C = np.zeros((P, K))
    for i, p in enumerate(pos):
        V[:, i] = p.value
        C[:, i] = p.cost
    accrued = np.zeros((P, K))
    cpi = np.ones(P)
    ex_left = np.full(P, max(0.0, hh.exemption_real - plan.exemption_used_first_fy))
    ruin = np.full(P, -1)
    alive = np.ones(P, dtype=bool)
    fees = np.zeros(P)
    comm = np.zeros(P)
    taxes = np.zeros(P)
    ret_m = hh.ret_month
    spend_from = hh.spend_from_month if hh.spend_from_month is not None else ret_m
    ages = checkpoint_ages or []
    ck_month = {a: int(round((a - hh.age) * 12)) for a in ages if hh.age <= a <= hh.end_age}
    wealth, gross, prop = {}, {}, {}
    yearly = {"p10": [], "p50": [], "p90": []}
    yearly_age = []
    rec = np.zeros((P, T + 1)) if record_monthly else None

    drivers = [p.driver for p in pos]
    ter_m = np.array([p.ter / 12 for p in pos])
    comm_m = np.array([p.commission / 12 for p in pos])
    liquid_from = np.array([p.liquid_from for p in pos])
    financial = np.array([p.financial for p in pos])
    exit_cost = np.array([p.exit_cost for p in pos])
    tax_kind = [p.tax_kind for p in pos]
    is_interest = np.array([k in INTEREST_KINDS for k in tax_kind])
    by_month_tr: dict[int, list[Transfer]] = {}
    for tr in plan.transfers:
        by_month_tr.setdefault(tr.month, []).append(tr)
    by_month_flow: dict[int, list] = {}
    for m, amt, pid in plan.flows:
        by_month_flow.setdefault(m, []).append((amt, pid))
    prem = {}
    for i, p in enumerate(pos):
        for m, a in p.premiums:
            prem.setdefault(m, []).append((i, a))
    mats = {p.maturity[0]: [] for p in pos if p.maturity}
    for i, p in enumerate(pos):
        if p.maturity:
            mats[p.maturity[0]].append(i)
    contrib = [(i, p) for i, p in enumerate(pos) if p.monthly_contribution or p.annual_contribution]
    real_estate_m = None

    def rate_for(kind: str, t: int) -> np.ndarray | float:
        if kind == "equity":
            return hh.r_equity[t]
        if kind == "debt_slab":
            return hh.m_slab[t]
        if kind in ("gold", "unlisted"):
            return hh.r_other[t]
        return 0.0

    ms_l = hh.m_slab if hh.m_slab_liq is None else hh.m_slab_liq
    re_l = hh.r_equity if hh.r_equity_liq is None else hh.r_equity_liq
    ro_l = hh.r_other if hh.r_other_liq is None else hh.r_other_liq

    def liq_rate_for(kind: str, t: int) -> float:
        return {"equity": re_l[t], "debt_slab": ms_l[t], "gold": ro_l[t], "unlisted": ro_l[t]}.get(kind, 0.0)

    def liq_value(t: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """After-tax liquidation value of financial positions, gross financial, property (nominal)."""
        after = np.zeros(P)
        g = np.zeros(P)
        pr = np.zeros(P)
        eq_gain = np.zeros(P)
        for i, p in enumerate(pos):
            v = V[:, i]
            if not p.financial:
                pr += v
                continue
            g += v
            net = v * (1 - exit_cost[i])
            gain = np.maximum(0.0, net - C[:, i])
            after += net
            if p.tax_kind == "equity":
                eq_gain += gain
            else:
                after -= gain * liq_rate_for(p.tax_kind, t)
            if is_interest[i]:          # interest earned this year is taxed at the next March
                after -= accrued[:, i] * hh.m_slab[t]
        # equity gains share one ₹1.25 lakh exemption per financial year
        after -= np.maximum(0.0, eq_gain - ex_left * cpi) * re_l[t]
        return after, g, pr

    def sell(i: int, amount: np.ndarray, t: int, use_exemption: bool = True) -> np.ndarray:
        """Sell `amount` (nominal, per path) of position i. Returns tax paid. Reduces V and C."""
        v = V[:, i]
        safe = np.where(v > 0, v, 1.0)
        amount = np.minimum(amount, v)
        frac = np.where(v > 0, amount / safe, 0.0)
        gain = np.maximum(0.0, amount * (1 - exit_cost[i]) - C[:, i] * frac)
        kind = tax_kind[i]
        if kind == "equity" and use_exemption:
            used = np.minimum(gain, ex_left * cpi)
            ex_left[:] = ex_left - used / cpi
            tax = (gain - used) * hh.r_equity[t]
        else:
            tax = gain * rate_for(kind, t)
        if is_interest[i]:
            # interest earned this year on the part sold is still taxable at the next March: settle it now,
            # so a fully sold FD never leaves a negative balance behind
            tax = tax + accrued[:, i] * frac * hh.m_slab[t]
            accrued[:, i] *= (1 - frac)
        V[:, i] = v - amount
        C[:, i] = C[:, i] * (1 - frac)
        return tax + amount * exit_cost[i]

    for t in range(0, T + 1):
        date = add_months(hh.as_of, t)
        if t > 0:
            R = returns.at(t)
            infl = np.exp(R["inflation"]) - 1
            cpi = cpi * (1 + infl)
            for i, p in enumerate(pos):
                if p.driver in ("fixed",):
                    interest = V[:, i] * (p.rate / 12)
                    if is_interest[i]:
                        accrued[:, i] += interest
                    V[:, i] += interest
                elif p.driver == "contract":
                    V[:, i] *= (1 + p.rate) ** (1 / 12)
                elif p.driver == "real_estate":
                    V[:, i] *= (1 + infl) * (1 + p.rate) ** (1 / 12)
                else:
                    gr = np.exp(R[p.driver]) - 1
                    fee = V[:, i] * (1 + gr) * ter_m[i]
                    fees += fee / cpi
                    comm += V[:, i] * (1 + gr) * comm_m[i] / cpi
                    V[:, i] = V[:, i] * (1 + gr) - fee
            # endowment premiums (paid from outside) and maturities
            for i, a in prem.get(t, []):
                V[:, i] += a
                comm += a * pos[i].premium_commission / cpi
            for i in mats.get(t, []):
                p = pos[i]
                payout = np.where(V[:, i] > 0, p.maturity[1], 0.0)
                V[:, i] = 0.0
                C[:, i] = 0.0
                if p.maturity_to is not None:
                    j = idx[p.maturity_to]
                    V[:, j] += payout
                    C[:, j] += payout
            # saving and contributions
            if t <= ret_m:
                s = hh.monthly_saving[t]
                if s > 0:
                    for pid, share in plan.saving_alloc.items():
                        j = idx[pid]
                        V[:, j] += s * share
                        C[:, j] += s * share
                for i, p in contrib:
                    if t <= p.contribution_until:
                        yr = (t - 1) // 12
                        c = p.monthly_contribution * (1 + p.contribution_growth) ** yr
                        if p.annual_contribution and date.month == 4:
                            c += p.annual_contribution
                        V[:, i] += c
                        C[:, i] += c
            for amt, pid in by_month_flow.get(t, []):
                j = idx[pid]
                if amt >= 0:
                    V[:, j] += amt
                    C[:, j] += amt
                else:
                    taxes += sell(j, np.full(P, -amt), t) / cpi
        # scheduled transfers (month 0 included: switches "today" are pre-applied by A5 instead)
        for tr in by_month_tr.get(t, []):
            i = idx[tr.source]
            amount = V[:, i] * tr.fraction
            pen = amount * (tr.penalty + tr.exit_load)
            tax = sell(i, amount, t)
            taxes += tax / cpi
            net = amount - pen - tax
            net = np.maximum(net, 0.0) * (1 - hh.stamp_duty)
            for pid, share in tr.targets.items():
                j = idx[pid]
                V[:, j] += net * share
                C[:, j] += net * share
        if t > 0:
            # retirement withdrawals
            if t >= spend_from:
                need = hh.spending_real_monthly * cpi - hh.streams_real_monthly[t] * cpi - hh.streams_nominal_monthly[t]
                liquid_idx = [i for i in range(K) if financial[i] and liquid_from[i] <= t]
                if liquid_idx:
                    L = V[:, liquid_idx]
                    tot = L.sum(axis=1)
                    pos_need = np.where(alive, np.maximum(need, 0.0), 0.0)
                    # effective tax per rupee sold, per path (pro-rata across liquid positions)
                    w = np.where(tot[:, None] > 0, L / np.where(tot > 0, tot, 1.0)[:, None], 0.0)
                    eff = np.zeros(P)
                    for col, i in enumerate(liquid_idx):
                        v = V[:, i]
                        gf = np.where(v > 0, np.maximum(0.0, 1 - C[:, i] / np.where(v > 0, v, 1.0)), 0.0)
                        r = rate_for(tax_kind[i], t)
                        eff += w[:, col] * (gf * r + exit_cost[i])
                    gross_need = pos_need / np.maximum(1e-9, 1 - np.minimum(eff, 0.9))
                    short = gross_need > tot + 1e-6
                    newly = short & alive
                    ruin[newly] = t
                    alive &= ~short
                    take = np.minimum(gross_need, tot)
                    for col, i in enumerate(liquid_idx):
                        amt = take * w[:, col]
                        taxes += sell(i, amt, t, use_exemption=True) / cpi
                    # surplus (income above spending) is saved
                    surplus = np.where(alive, np.maximum(-need, 0.0), 0.0)
                    if plan.surplus_to is not None and surplus.any():
                        j = idx[plan.surplus_to]
                        V[:, j] += surplus
                        C[:, j] += surplus
                    # ruined paths: liquid money is gone
                    for i in liquid_idx:
                        V[~alive, i] = 0.0
            # end of financial year: tax interest, reset/harvest exemption
            if date.month == 3:
                for i in range(K):
                    if is_interest[i]:
                        tx = accrued[:, i] * hh.m_slab[t]
                        V[:, i] -= tx
                        taxes += tx / cpi
                        accrued[:, i] = 0.0
                if plan.harvest:
                    for i in range(K):
                        if tax_kind[i] == "equity" and financial[i]:
                            gain = np.maximum(0.0, V[:, i] - C[:, i])
                            h = np.minimum(gain, ex_left * cpi)
                            C[:, i] += h        # sell and buy back: cost basis steps up, no tax
                            ex_left -= h / cpi
                ex_left[:] = hh.exemption_real
        after, g, pr = liq_value(t)
        if rec is not None:
            rec[:, t] = after
        if t % 12 == 0:
            ra = after / cpi
            yearly["p10"].append(float(np.percentile(ra, 10)))
            yearly["p50"].append(float(np.percentile(ra, 50)))
            yearly["p90"].append(float(np.percentile(ra, 90)))
            yearly_age.append(hh.age + t / 12)
        for a, m in ck_month.items():
            if m == t:
                wealth[a] = after / cpi
                gross[a] = g / cpi
                prop[a] = pr / cpi
    return Result(ages=list(ck_month), wealth_real=wealth, gross_real=gross, property_real=prop,
                  ruin_month=ruin, yearly_pct=yearly, yearly_age=yearly_age, fees_real=fees,
                  commission_real=comm, tax_real=taxes, monthly_liq_nominal=rec,
                  final_values={p.id: V[:, i].copy() for i, p in enumerate(pos)})


def cma_log_returns(cma: dict, alpha: float = 0.0, equity_shift: float = 0.0, inflation_shift: float = 0.0) -> dict:
    """Deterministic monthly log-returns for every driver from the capital
    market assumptions (gross of fund fees)."""
    lg = lambda x: float(np.log1p(x) / 12)
    eq = cma["equity"] + equity_shift
    return {"equity": lg(eq), "equity_active": lg((1 + eq) * (1 + alpha) - 1),
            "hybrid": lg(cma["hybrid"] + equity_shift * 0.5), "debt": lg(cma["debt"]), "liquid": lg(cma["liquid"]),
            "gold": lg(cma["gold"]), "arbitrage": lg(cma["arbitrage"]),
            "inflation": lg(cma["inflation"] + inflation_shift), "unlisted": lg(cma["unlisted_equity"] + equity_shift)}
