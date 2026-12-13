"""Builds the engine inputs: the Household (who the person is, what they
earn, save and spend, which tax rates apply at each age) and Plans (what
they own and do under each strategy).

Fairness rules used by every strategy (decision D20, REASONING_LOG.md):
* Same money out of pocket. Monthly saving and policy premiums come from
  the person's income in every strategy. If a strategy surrenders a policy,
  the premium it no longer pays is invested instead (minus the new term
  insurance premium).
* Same destination for money that comes free. When the policy matures in
  "stay", the payout goes into the direct plan of the fund the advisor
  proposed, so the comparison is about the product, not about where the
  payout lands later.
* We never put new money into a regular plan when its direct twin exists,
  except in the strategies that copy the advisor (full switch, chunked,
  new-money-only), which use exactly what the advisor proposed.
"""
from __future__ import annotations

import datetime as dt
from functools import lru_cache

import numpy as np

from .a02_tax import Incomes, TaxBook, holding_interest, persona_deductions
from .a04_products import FUNDS, Endowment, FixedDeposit, FixedRateLocked, MutualFund, PhysicalGold
from .common import add_months
from .engine import Household, Plan, Position, Transfer

NEVER = 10 ** 9


def direct_of(fund_key: str) -> str:
    """The direct-plan twin of a regular-plan fund (itself if none)."""
    f = FUNDS[fund_key]
    return f.get("direct_twin") or fund_key


def commission_of(fund_key: str) -> float:
    """Trail commission inside a regular plan's TER = TER - direct twin's TER."""
    f = FUNDS[fund_key]
    if f["plan"] == "regular" and f.get("direct_twin"):
        return max(0.0, f["ter"] - FUNDS[f["direct_twin"]]["ter"])
    return 0.0


def month_of(as_of: dt.date, d: dt.date) -> int:
    return (d.year - as_of.year) * 12 + d.month - as_of.month


# =====================================================================
# Household
# =====================================================================
def saving_schedule(persona, T: int, ret_m: int) -> np.ndarray:
    s = np.zeros(T + 1)
    sched = sorted(persona.saving_schedule, key=lambda x: x["from_age"])
    start_age = persona.saving_start_age if persona.saving_start_age is not None else persona.age
    for t in range(1, min(T, ret_m) + 1):
        age = persona.age + t / 12
        if age < start_age:
            continue
        base, base_age = persona.monthly_saving, persona.age
        for e in sched:
            if age >= e["from_age"]:
                base, base_age = e["monthly"], e["from_age"]
        yrs = int((age - base_age) // 1) if base_age > persona.age else (t - 1) // 12
        # schedule amounts are in today's rupees: inflate to the year they start
        infl = (1 + persona.saving_growth) ** ((base_age - persona.age)) if base_age > persona.age else 1.0
        s[t] = base * infl * (1 + persona.saving_growth) ** yrs
    return s


def build_household(portfolio, book: TaxBook, regime: str, settings: dict, interest_base_real: float,
                    pension_case: str | None = None, nps_annuity_real: float = 0.0,
                    overrides: dict | None = None) -> Household:
    """Tax rates by age are computed on REAL incomes: slabs and the ₹1.25 lakh
    exemption are assumed to rise with inflation (decision D21)."""
    o = overrides or {}
    persona = portfolio.persona
    ret_age = persona.retirement_age + o.get("retirement_shift", 0)
    end_age = persona.life_expectancy
    T = int(round((end_age - persona.age) * 12))
    ret_m = max(0, int(round((ret_age - persona.age) * 12)))
    ded = persona_deductions(persona)
    slab_shock = o.get("slab_shock", 0.0)
    ltcg_shock = o.get("ltcg_rate", None)
    # wealth measure (D30): unrealised gains are valued as if drawn down at the pace of one year's
    # retirement spending, on top of the base income of that age (not all in one day, not tax-free)
    lg = settings["monte_carlo"].get("liquidation_gain_real", "spending")
    liq_gain = float(persona.retirement_spending_today if lg == "spending" else lg)

    streams = list(persona.income_streams)
    if pension_case and pension_case in persona.pension_scenarios:
        sc = persona.pension_scenarios[pension_case]
        if sc.kind == "ops":
            from .contracts import IncomeStream
            streams.append(IncomeStream(name="OPS pension", start_age=ret_age, annual_today=sc.pension_real_annual,
                                        indexed=True, taxable_as="salary"))

    @lru_cache(maxsize=None)
    def rates(age_key: float, working: bool):
        age = age_key
        if working:
            inc = persona.income
            base = Incomes(salary=inc.get("salary", 0.0) + inc.get("pension", 0.0), business=inc.get("business", 0.0),
                           other_slab=inc.get("other_slab", 0.0) + interest_base_real)
        else:
            sal = sum(s.annual_today for s in streams if s.start_age <= age < s.end_age and s.taxable_as == "salary")
            bus = sum(s.annual_today for s in streams if s.start_age <= age < s.end_age and s.taxable_as == "business")
            oth = sum(s.annual_today for s in streams if s.start_age <= age < s.end_age and s.taxable_as == "other")
            base = Incomes(salary=sal, business=bus, other_slab=oth + interest_base_real + nps_annuity_real)
        def mr(b, cat):
            return book.marginal_rate(regime, age, b, cat, ded, resident=persona.resident)
        # rates on the NEXT rupee: used for yearly withdrawals, harvesting and interest
        ms, re, ro = mr(base, "slab"), mr(base, "ltcg_equity"), mr(base, "ltcg_other")
        # rates if everything were cashed out in one year (the wealth measure, D30): the gain is large,
        # so the basic exemption and the rebate no longer shield it
        ms_l, re_l, ro_l = (max(ms, mr(base.add("slab", liq_gain), "slab")),
                            max(re, mr(base.add("ltcg_equity", liq_gain), "ltcg_equity")),
                            max(ro, mr(base.add("ltcg_other", liq_gain), "ltcg_other")))
        if slab_shock:
            ms, ms_l = min(0.6, ms + slab_shock * 1.04), min(0.6, ms_l + slab_shock * 1.04)
        if ltcg_shock is not None:
            re, ro = re / 0.125 * ltcg_shock, ro / 0.125 * ltcg_shock
            re_l, ro_l = re_l / 0.125 * ltcg_shock, ro_l / 0.125 * ltcg_shock
        liq = (ms_l, re_l, ro_l)
        # after-tax value of the income streams (indexed) and the annuity (fixed nominal)
        if working:
            return ms, re, ro, 0.0, 0.0, liq
        no_stream = Incomes(other_slab=interest_base_real)
        full_tax = book.tax_total(regime, age, base, ded, resident=persona.resident)
        base_tax = book.tax_total(regime, age, no_stream, ded, resident=persona.resident)
        stream_gross = base.salary + base.business + (base.other_slab - interest_base_real - nps_annuity_real)
        ann = nps_annuity_real
        tax_streams = max(0.0, full_tax - base_tax)
        tot = stream_gross + ann
        share = stream_gross / tot if tot > 0 else 0.0
        return ms, re, ro, stream_gross - tax_streams * share, ann - tax_streams * (1 - share), liq

    m_slab = np.zeros(T + 1)
    r_eq = np.zeros(T + 1)
    r_ot = np.zeros(T + 1)
    liq_rates = np.zeros((3, T + 1))
    s_real = np.zeros(T + 1)
    s_nom_real = np.zeros(T + 1)
    for t in range(T + 1):
        age = persona.age + t / 12
        working = t < ret_m
        ms, re, ro, sr, an, lq = rates(float(int(age)), working)
        m_slab[t], r_eq[t], r_ot[t] = ms, re, ro
        liq_rates[:, t] = lq
        if not working:
            s_real[t] = sr / 12
            s_nom_real[t] = an / 12
    # the NPS annuity is fixed in rupees from the day it starts
    infl = settings["cma"]["inflation"] + o.get("inflation_shift", 0.0)
    s_nom = np.zeros(T + 1)
    if nps_annuity_real:
        nominal_at_ret = s_nom_real[ret_m] * (1 + infl) ** (ret_m / 12)
        s_nom[ret_m:] = nominal_at_ret
    monthly_saving = saving_schedule(persona, T, ret_m)
    spend = persona.retirement_spending_today / 12
    return Household(as_of=portfolio.as_of, age=persona.age, retirement_age=ret_age, end_age=end_age,
                     monthly_saving=monthly_saving, spending_real_monthly=spend, streams_real_monthly=s_real,
                     streams_nominal_monthly=s_nom, m_slab=m_slab, r_equity=r_eq, r_other=r_ot,
                     m_slab_liq=liq_rates[0], r_equity_liq=liq_rates[1], r_other_liq=liq_rates[2],
                     exemption_real=book.rules["CG_EQUITY_LT"]["annual_exemption"],
                     stamp_duty=book.rules["STAMP_DUTY_MF"]["rate"])


# =====================================================================
# Positions
# =====================================================================
def fund_position(fund_key: str, value: float = 0.0, cost: float | None = None, pid: str | None = None) -> Position:
    f = FUNDS[fund_key]
    tk = {"equity": "equity", "debt_specified": "debt_slab", "debt_old": "debt_slab",
          "gold_etf": "gold", "gold_fof": "gold"}[f["tax_class"]]
    return Position(id=pid or f"pi_{fund_key}", driver=f["asset"], value=value, cost=value if cost is None else cost,
                    ter=f["ter"], tax_kind=tk, commission=commission_of(fund_key), label=f["name"])


def holding_position(m, ret_m: int, reinvest_to: str | None, as_of: dt.date) -> Position:
    h = m.h
    if isinstance(m, MutualFund):
        return Position(id=h.id, driver=m.asset, value=m.value_today, cost=m.tax_cost, ter=m.ter, tax_kind=m.tax_kind,
                        commission=commission_of(m.fund_key), label=h.name)
    if isinstance(m, FixedDeposit):
        return Position(id=h.id, driver="fixed", value=m.value_today, cost=m.value_today, rate=m.rate,
                        tax_kind="interest", label=h.name)
    if isinstance(m, Endowment):
        prem = [(month_of(as_of, d), m.premium) for d in m.premium_dates]
        return Position(id=h.id, driver="contract", value=m.value_today, cost=m.value_today, rate=m.irr,
                        tax_kind="exempt" if m.exempt else "interest", liquid_from=NEVER, premiums=prem,
                        maturity=(month_of(as_of, m.maturity_date), m.maturity_value), maturity_to=reinvest_to,
                        premium_commission=float(m.params.get("agent_commission_renewal", 0.0)), label=h.name)
    if isinstance(m, FixedRateLocked):
        lf = month_of(as_of, m.maturity) if m.maturity else ret_m
        return Position(id=h.id, driver="fixed", value=m.value_today, cost=m.value_today, rate=m.rate,
                        tax_kind=m.tax_kind, liquid_from=lf, label=h.name,
                        monthly_contribution=m.params.get("monthly_contribution", 0.0),
                        annual_contribution=m.params.get("annual_contribution", 0.0),
                        contribution_growth=m.params.get("contribution_growth", 0.0), contribution_until=ret_m)
    if isinstance(m, PhysicalGold):
        return Position(id=h.id, driver="gold", value=m.value_today, cost=m.cost,
                        ter=m.storage / max(m.value_today, 1.0), tax_kind="gold", exit_cost=m.buyback, label=h.name)
    kind = m.kind
    if kind == "real_estate":
        return Position(id=h.id, driver="real_estate", value=m.value_today, cost=m.value_today,
                        rate=m.ctx.get("real_estate_real", 0.01), financial=False, liquid_from=NEVER, label=h.name)
    if kind == "unlisted_shares":
        return Position(id=h.id, driver="unlisted", value=m.value_today, cost=m.cost, tax_kind="unlisted",
                        liquid_from=NEVER, label=h.name)
    if kind == "cash":
        return Position(id=h.id, driver="fixed", value=m.value_today, cost=m.value_today, rate=m.rate,
                        tax_kind="interest", label=h.name)
    raise ValueError(kind)


def reinvest_target(m) -> str | None:
    t = m.h.proposal.targets
    return f"pi_{direct_of(t[0].fund_key)}" if t else None


def pension_positions(persona, scenario: str | None, ret_m: int) -> tuple[list[Position], list[Transfer], float]:
    """B's pension: OPS gives GPF (a position) + an indexed pension (a stream);
    NPS gives a corpus: 60% tax-free lump sum at retirement, 40% buys an annuity."""
    if not scenario or scenario not in persona.pension_scenarios:
        return [], [], 0.0
    sc = persona.pension_scenarios[scenario]
    if sc.kind == "ops":
        p = Position(id="gpf", driver="fixed", value=sc.gpf_balance, cost=sc.gpf_balance, rate=sc.gpf_rate,
                     tax_kind="exempt", liquid_from=ret_m, monthly_contribution=sc.gpf_monthly,
                     contribution_growth=persona.saving_growth, contribution_until=ret_m, label="GPF (OPS)")
        return [p], [], 0.0
    # NPS: deterministic corpus (fixed assumed return) -> annuity
    v = sc.nps_balance
    for t in range(1, ret_m + 1):
        v = v * (1 + sc.nps_return) ** (1 / 12) + sc.nps_monthly * (1 + sc.nps_contribution_growth) ** ((t - 1) // 12)
    p = Position(id="nps", driver="fixed", value=sc.nps_balance, cost=sc.nps_balance, rate=sc.nps_return,
                 tax_kind="exempt", liquid_from=NEVER, monthly_contribution=sc.nps_monthly,
                 contribution_growth=sc.nps_contribution_growth, contribution_until=ret_m, label="NPS (state)")
    transfers = [Transfer(month=ret_m, source="nps", fraction=0.6, targets={"pi_hdfc_liquid_direct": 1.0},
                          label="NPS: 60% lump sum, tax-free"),
                 Transfer(month=ret_m, source="nps", fraction=1.0, targets={}, label="NPS: 40% buys an annuity")]
    infl = 0.05
    annuity_nominal = 0.4 * v * sc.annuity_rate
    annuity_real_at_ret = annuity_nominal / (1 + infl) ** (ret_m / 12)
    return [p], transfers, annuity_real_at_ret


def base_positions(models: dict, ret_m: int, as_of: dt.date, real_estate_real: float) -> list[Position]:
    out = []
    for hid, m in models.items():
        m.ctx["real_estate_real"] = real_estate_real
        out.append(holding_position(m, ret_m, reinvest_target(m), as_of))
    return out


def ensure(positions: list[Position], pid: str):
    if pid.startswith("pi_") and not any(p.id == pid for p in positions):
        positions.append(fund_position(pid[3:]))


def alloc_to_positions(alloc: dict, holding_ids: set, direct: bool = False) -> dict:
    out = {}
    for k, share in alloc.items():
        if k in holding_ids:
            out[k] = out.get(k, 0) + share
        else:
            key = direct_of(k) if direct else k
            out[f"pi_{key}"] = out.get(f"pi_{key}", 0) + share
    return out


def term_flows(m: Endowment, persona, as_of: dt.date, target: str, horizon_m: int) -> list:
    """Freed policy premiums go into `target`, net of the new term premium.
    After the policy would have matured, the term premium (until its end age)
    is paid by selling a little of `target`."""
    tc = m.h.proposal.term_cover
    term_prem = tc.annual_premium if tc else 0.0
    to_age = tc.to_age if tc else 0
    flows = []
    prem_months = {month_of(as_of, d) for d in m.premium_dates}
    # term premiums paid yearly from now (month 0 handled as month 1) until to_age
    term_months = set()
    t = 1
    while persona.age + t / 12 < to_age and t <= horizon_m:
        term_months.add(t)
        t += 12
    for t in sorted(prem_months | term_months):
        amt = (m.premium if t in prem_months else 0.0) - (term_prem if t in term_months else 0.0)
        if amt:
            flows.append((t, amt, target))
    return flows
