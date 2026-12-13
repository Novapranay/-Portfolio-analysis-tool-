"""Add-on 3: advisor commission meter. Who earns what from your choices?

* Regular-plan mutual funds pay the distributor a yearly "trail" commission
  out of the TER. It is the gap between the regular and direct plan's TER
  (same portfolio, same manager). SEBI banned upfront commissions in 2018,
  so trail is the main income.
* Endowment policies pay the agent a share of every premium (high in year 1,
  ~5% on renewals - approximate, IRDAI limits apply).
* Term insurance pays a first-year commission on the premium (approximate
  30%, to_verify) and small renewals.
A switch that raises the advisor's income is not automatically bad, but the
client should see the number.
"""
from __future__ import annotations

from ..a04_products import FUNDS, Endowment, MutualFund
from ..common import inr, lakh, md_table
from ..plans import commission_of

TERM_FIRST_YEAR = 0.30    # approximate, to_verify
TERM_RENEWAL = 0.05       # approximate, to_verify


def meter(portfolio, models: dict, switch: dict | None, card: dict | None = None) -> dict:
    rows, now, after = [], 0.0, 0.0
    for hid, m in models.items():
        c_now = 0.0
        if isinstance(m, MutualFund):
            c_now = commission_of(m.fund_key) * m.value_today
            what = f"trail {commission_of(m.fund_key):.2%} of {inr(m.value_today)}"
        elif isinstance(m, Endowment):
            c_now = m.premium * float(m.params.get("agent_commission_renewal", 0.0)) if m.premium_dates else 0.0
            what = f"renewal commission on {inr(m.premium)} premium"
        else:
            continue
        now += c_now
        rows.append([hid, what, inr(c_now)])
    term_y1 = 0.0
    if switch:
        for hid, r in switch["rows"].items():
            for k, v in r["targets"].items():
                c = commission_of(k) * v
                after += c
                rows.append([f"-> {k}", f"trail {commission_of(k):.2%} of {inr(v)}", inr(c)])
            m = models[hid]
            if isinstance(m, Endowment) and m.h.proposal.term_cover:
                term_y1 += m.h.proposal.term_cover.annual_premium * TERM_FIRST_YEAR
        kept = [hid for hid in models if hid not in switch["rows"]]
        for hid in kept:
            m = models[hid]
            if isinstance(m, MutualFund):
                after += commission_of(m.fund_key) * m.value_today
            elif isinstance(m, Endowment) and m.premium_dates:
                after += m.premium * float(m.params.get("agent_commission_renewal", 0.0))
    life = {}
    if card:
        life = {n: c.get("commission_real_p50", 0.0) for n, c in card.items()}
    notes = [f"Advisor/distributor earns about {inr(now)} a year from what you hold today; after the advisor's "
             f"proposal about {inr(after)} a year" + (f", plus ~{inr(term_y1)} first-year term-insurance commission."
                                                       if term_y1 else ".")]
    if after > now * 1.05:
        notes.append("CONFLICT FLAG: the proposal increases what the advisor earns from you.")
    if life:
        notes.append("Lifetime commission (median path, today's rupees): " +
                     ", ".join(f"{n} {lakh(v)}" for n, v in life.items()) + ".")
    return {"now_per_year": now, "after_per_year": after, "term_first_year": term_y1, "lifetime": life,
            "table": md_table(["Item", "Basis", "Per year"], rows), "notes": notes}
