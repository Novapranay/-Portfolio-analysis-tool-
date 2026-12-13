"""Add-on 2: old vs new tax regime, for the person and for the switch.

The new regime (default since FY 2023-24) has lower slab rates and a ₹12 lakh
rebate but almost no deductions. The old regime keeps 80C (EPF, PPF, LIC
premium...), 80D (health insurance) etc. Capital-gains rates are the SAME in
both regimes, so the switch's tax mostly differs only through surcharge and
the basic-exemption shortfall. What does change: whether surrendering a
policy loses an 80C deduction (only if 80C is not already full without it).
"""
from __future__ import annotations

from ..a02_tax import persona_deductions, portfolio_base_incomes
from ..common import inr, md_table


def compare(portfolio, book, switch_new: dict | None, switch_old: dict | None, pick_new: dict | None = None,
            pick_old: dict | None = None) -> dict:
    p = portfolio.persona
    base = portfolio_base_incomes(portfolio)
    ded = persona_deductions(p)
    t_new = book.annual_tax("new", p.age, base, ded)["total"]
    t_old = book.annual_tax("old", p.age, base, ded)["total"]
    detail = p.deduction_detail_80C
    prem = detail.get("endowment_premium", 0.0)
    without = sum(v for k, v in detail.items() if k != "endowment_premium")
    cap = book.rules["OR_DEDUCTION_CAPS"]["sec_80C"]
    lost_80c = max(0.0, min(cap, without + prem) - min(cap, without)) if detail else 0.0
    rows = [["Income tax this year (no switch)", inr(t_new), inr(t_old)],
            ["Tax on the advisor's switch", inr(switch_new["totals"]["tax"]) if switch_new else "-",
             inr(switch_old["totals"]["tax"]) if switch_old else "-"]]
    if pick_new and pick_old:
        rows.append(["Recommended strategy", pick_new["pick"], pick_old["pick"]])
    better = "new" if t_new <= t_old else "old"
    notes = [f"The {better} regime costs {inr(abs(t_new - t_old))} less tax a year for this person today."]
    if detail:
        notes.append(f"Old regime: 80C without the policy premium is {inr(without)} (cap {inr(cap)}), so surrendering "
                     f"the policy loses {inr(lost_80c)} of deduction" + (" - nothing." if lost_80c == 0 else "."))
    return {"tax_new": t_new, "tax_old": t_old, "better": better, "lost_80c_on_surrender": lost_80c,
            "table": md_table(["", "New regime", "Old regime"], rows), "notes": notes}
