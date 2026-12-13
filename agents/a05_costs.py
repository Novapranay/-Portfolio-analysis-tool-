"""A5 Cost Engine: what switching costs today, what it saves every year, and
when (if ever) it pays for itself.

Three ideas to keep straight
1. One-time cash cost: exit loads + capital-gains tax + FD penalty + gold
   buy-back + STT + stamp duty. This is money that leaves your pocket the
   day you switch. The waterfall chart walks from the gross value of what
   you sell down to the net amount that lands in the new products.
2. Costs that are not cash today: bonuses a policy would still have paid,
   life cover you give up. They do not appear in the waterfall (no cash
   moves), but the projections (A7) include them, because "stay" keeps
   collecting those bonuses.
3. Break-even, two ways:
   * naive      = one-time cost / yearly fee saving. Easy, but WRONG for
                  tax: the tax you pay on switching is mostly tax you would
                  have paid anyway when you sold later. It only moves earlier.
   * liquidation basis = first month in which "switch, then cash out" leaves
                  you with more after tax than "stay, then cash out". Both
                  sides pay all taxes and exit costs at that month. This is
                  the honest version (decision D14).
"""
from __future__ import annotations

import dataclasses
import datetime as dt
from pathlib import Path

import numpy as np

from .a02_tax import Incomes, Sale, TaxBook, persona_deductions, portfolio_base_incomes
from .a04_products import FUNDS, Endowment, FixedDeposit, MutualFund, PhysicalGold, exit_load_rate
from .common import ThinkingLog, inr, lakh, md_table, pct, save_json
from .engine import Plan, Returns, cma_log_returns, simulate
from .plans import (NEVER, build_household, direct_of, fund_position, holding_position, reinvest_target,
                    term_flows)


# =====================================================================
def target_map(h, direct: bool) -> dict[str, float]:
    """{fund_key: share} for a holding's proposal; direct=True swaps regular plans for direct twins."""
    out = {}
    for t in h.proposal.targets:
        k = direct_of(t.fund_key) if direct else t.fund_key
        out[k] = out.get(k, 0) + t.share
    return out


def switch_today(portfolio, models: dict, book: TaxBook, regime: str, holding_ids: list[str],
                 direct: bool = False, lot_filter: dict | None = None, targets_for: dict | None = None) -> dict:
    """Price switching `holding_ids` today. lot_filter = {hid: set(lot_ids)} sells only those lots."""
    persona = portfolio.persona
    as_of = portfolio.as_of
    stamp = book.rules["STAMP_DUTY_MF"]["rate"]
    stt_rate = book.rules["STT_EQUITY_MF"]["rate"]
    rows, sales, notes = {}, [], {}
    for hid in holding_ids:
        m = models[hid]
        r = {"holding": hid, "name": m.name, "kind": m.kind, "gross": 0.0, "exit_load": 0.0, "penalty": 0.0,
             "buyback": 0.0, "stt": 0.0, "tax": 0.0, "stamp": 0.0, "surrender_shortfall": 0.0,
             "bonus_forfeited_pv": 0.0, "fraction": 1.0}
        if isinstance(m, MutualFund):
            lots = m.h.lots
            if lot_filter and hid in lot_filter:
                lots = [l for l in lots if l.lot_id in lot_filter[hid]]
            for lot in lots:
                days = (as_of - lot.buy_date).days
                load = lot.value * exit_load_rate(m.fund["exit_load"], days)
                stt = lot.value * (stt_rate if m.tax_class == "equity" else 0.0)
                r["gross"] += lot.value
                r["exit_load"] += load
                r["stt"] += stt
                sales.append(Sale(f"{hid}:{lot.lot_id}", as_of, lot.buy_date, m.tax_class, lot.value - load,
                                  lot.cost, lot.fmv_31jan2018))
            r["fraction"] = r["gross"] / m.value_today if m.value_today else 0.0
        else:
            q = m.exit_now(as_of)
            r["gross"], r["penalty"], r["buyback"], r["stt"] = q.gross, q.penalty, q.buyback, q.transaction
            r["exit_load"] = q.exit_load
            r["surrender_shortfall"] = q.surrender_shortfall
            sales.extend(q.sales)
            notes[hid] = q.notes
            if isinstance(m, Endowment):
                r["bonus_forfeited_pv"] = m.pv_bonus_forfeited
        rows[hid] = r
    sale_rows, fy_summary = book.tax_on_sales(
        sales, regime, persona.age, portfolio_base_incomes(portfolio), persona_deductions(persona),
        exemption_used_first_fy=persona.ltcg_exemption_used_this_fy, resident=persona.resident)
    for sr in sale_rows:
        rows[sr["event_id"].split(":")[0]]["tax"] += sr["tax"]
    targets: dict[str, float] = {}
    for hid, r in rows.items():
        before_stamp = r["gross"] - r["exit_load"] - r["penalty"] - r["buyback"] - r["stt"] - r["tax"]
        r["stamp"] = before_stamp * stamp
        r["net"] = before_stamp - r["stamp"]
        tmap = (targets_for or {}).get(hid) or target_map(models[hid].h, direct)
        r["targets"] = {k: r["net"] * s for k, s in tmap.items()}
        for k, v in r["targets"].items():
            targets[k] = targets.get(k, 0.0) + v
        r["cash_cost"] = r["gross"] - r["net"]
    tot = {k: sum(r[k] for r in rows.values()) for k in
           ("gross", "exit_load", "penalty", "buyback", "stt", "tax", "stamp", "net", "cash_cost",
            "surrender_shortfall", "bonus_forfeited_pv")}
    waterfall = [("Gross value switched", tot["gross"]), ("Exit loads", -tot["exit_load"]),
                 ("Capital-gains tax", -tot["tax"]), ("FD premature penalty", -tot["penalty"]),
                 ("Gold buy-back deduction", -tot["buyback"]), ("STT + stamp duty", -(tot["stt"] + tot["stamp"])),
                 ("Net invested in PI", tot["net"])]
    return {"rows": rows, "sale_rows": sale_rows, "fy_summary": fy_summary, "targets": targets, "totals": tot,
            "waterfall": waterfall, "notes": notes, "direct": direct}


def annual_costs(models: dict, sw: dict, m_slab: float) -> dict:
    """Year-one running costs before vs after, per holding (rupees a year)."""
    out = {}
    for hid, r in sw["rows"].items():
        m = models[hid]
        frac = r["fraction"]
        ci, what = 0.0, ""
        if isinstance(m, MutualFund):
            ci, what = m.ter * m.value_today * frac, f"TER {pct(m.ter, 2)}"
        elif isinstance(m, FixedDeposit):
            ci, what = m.value_today * m.rate * m_slab, f"yearly tax on interest at {pct(m_slab)}"
        elif isinstance(m, PhysicalGold):
            ci, what = m.storage, "locker / storage"
        elif isinstance(m, Endowment):
            ci, what = 0.0, "no visible fee (cost is the low return)"
        pi = sum(FUNDS[k]["ter"] * v for k, v in r["targets"].items())
        term = 0.0
        if isinstance(m, Endowment) and m.h.proposal.term_cover:
            term = m.h.proposal.term_cover.annual_premium
        out[hid] = {"ci": ci, "ci_what": what, "pi_fees": pi, "pi_term": term, "saving": ci - pi - term}
    out["_total"] = {k: sum(v[k] for v in out.values() if isinstance(v, dict) and k in v)
                     for k in ("ci", "pi_fees", "pi_term", "saving")}
    return out


def quiet(hh):
    """Same household, but no saving and no spending: isolates one decision."""
    return dataclasses.replace(hh, monthly_saving=np.zeros_like(hh.monthly_saving), spend_from_month=NEVER)


def liquidation_paths(portfolio, models, sw, hids: list[str], hh, cma: dict, horizon: int,
                      alpha: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """Deterministic after-tax liquidation value (nominal) by month: stay vs switch."""
    as_of = portfolio.as_of
    ret_m = hh.ret_month
    stay_pos, sw_pos, flows = [], {}, []
    for hid in hids:
        m = models[hid]
        rt = reinvest_target(m)
        stay_pos.append(holding_position(m, ret_m, rt, as_of))
        if rt and not any(p.id == rt for p in stay_pos):
            stay_pos.append(fund_position(rt[3:]))
        r = sw["rows"][hid]
        if r["fraction"] < 1.0:    # part of a fund kept
            keep = holding_position(m, ret_m, rt, as_of)
            keep.value *= (1 - r["fraction"])
            keep.cost *= (1 - r["fraction"])
            sw_pos[hid] = keep
        for k, v in r["targets"].items():
            pid = f"pi_{k}"
            if pid in sw_pos:
                sw_pos[pid].value += v
                sw_pos[pid].cost += v
            else:
                sw_pos[pid] = fund_position(k, v, v)
        if isinstance(m, Endowment):
            first = f"pi_{next(iter(r['targets']))}" if r["targets"] else None
            if first:
                flows += term_flows(m, portfolio.persona, as_of, first, horizon)
    rets = Returns(1, constant=cma_log_returns(cma, alpha))
    hq = quiet(hh)
    used_now = sw["fy_summary"][0]["exemption_used"] if sw["fy_summary"] else 0.0
    already = portfolio.persona.ltcg_exemption_used_this_fy
    st = simulate(Plan("stay", stay_pos, exemption_used_first_fy=already), hq, rets, record_monthly=True,
                  horizon_months=horizon)
    sw_plan = Plan("switch", list(sw_pos.values()), flows=flows, exemption_used_first_fy=already + used_now)
    sv = simulate(sw_plan, hq, rets, record_monthly=True, horizon_months=horizon)
    return st.monthly_liq_nominal[0], sv.monthly_liq_nominal[0]


def first_cross(stay: np.ndarray, switch: np.ndarray) -> int | None:
    """Break-even month: the month from which the switch STAYS ahead of staying (both cashed out after
    every tax) for the rest of the horizon. A switch that is ahead early but falls behind later (e.g. a
    gold ETF whose fee beats the locker cost) has no break-even."""
    behind = np.where(switch[1:] < stay[1:] - 1e-6)[0] + 1
    if len(behind) == 0:
        return 1
    last = int(behind[-1])
    return last + 1 if last + 1 < len(stay) else None


# =====================================================================
def run(portfolio, models: dict, ctx: dict, book: TaxBook, settings: dict, run_id: str, run_dir: Path | None,
        regime: str, holding_ids: list[str] | None = None, direct: bool = False, label: str = "advisor"):
    log = ThinkingLog("A5", "Cost Engine", run_id)
    persona = portfolio.persona
    cma = settings["cma"]
    if holding_ids is None:
        holding_ids = [h.id for h in portfolio.holdings if h.proposal.action != "retain" and not h.locked]
    log.input(f"Switch set ({label}): {', '.join(holding_ids) or 'none'}; product models from A4; TaxBook from A2 "
              f"(regime {regime}).")
    log.assume("All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: "
               f"{inr(persona.ltcg_exemption_used_this_fy)} (persona file).")
    log.assume("Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.")
    log.assume("Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.")
    if not holding_ids:
        log.step("Nothing to switch for this persona.")
    sw = switch_today(portfolio, models, book, regime, holding_ids, direct)
    tot = sw["totals"]

    # --- per-lot table (first 40 lots by tax) -----------------------------
    srows = sorted(sw["sale_rows"], key=lambda r: -r["tax"])
    lot_rows = [[r["event_id"], str(r["buy_date"]), r["holding_days"], r["classification"], inr(r["sale_value"]),
                 inr(r["cost_of_acquisition"]), inr(r["gain"]), inr(r["exemption_used"]), inr(r["tax"])]
                for r in srows[:40]]
    if lot_rows:
        log.section("Sales, one row per lot (top 40 by tax)",
                    md_table(["Lot", "Bought", "Days", "Class", "Sale value", "Cost", "Gain", "Exemption used",
                              "Tax"], lot_rows))
    for fy in sw["fy_summary"]:
        log.step(f"FY {fy['fy']}: {fy['sales']} sales; exemption available {inr(fy['exemption_available'])}, used "
                 f"{inr(fy['exemption_used'])}; tax {inr(fy['incremental_tax'])} (computed as tax WITH the gains "
                 f"minus tax WITHOUT them, so slabs, surcharge and cess are all included).")
        log.check(f"FY {fy['fy']}: exemption used ≤ ₹1.25 lakh", "≤ ₹1,25,000", inr(fy["exemption_used"]),
                  fy["exemption_used"] <= 125000 + 1e-6, field="CG_EQUITY_LT.annual_exemption")

    # --- waterfall -------------------------------------------------------------
    wf = sw["waterfall"]
    recon = wf[0][1] + sum(v for _, v in wf[1:-1])
    log.check("Waterfall bars add up from gross to net", inr(wf[-1][1]), inr(recon), abs(recon - wf[-1][1]) < 0.01,
              field="waterfall")
    log.section("Switching-cost waterfall (cash only)", md_table(["Step", "Amount"], [[a, inr(b)] for a, b in wf]))
    young = [r for r in sw["sale_rows"] if r["classification"] == "stcg_equity"]
    log.step(f"One-time cash cost {inr(tot['cash_cost'])} on {inr(tot['gross'])} switched "
             f"({pct(tot['cash_cost'] / tot['gross'] if tot['gross'] else 0, 2)}): tax {inr(tot['tax'])}, exit loads "
             f"{inr(tot['exit_load'])}, FD penalty {inr(tot['penalty'])}, gold buy-back {inr(tot['buyback'])}. "
             f"{len(young)} lots are short-term (20% tax): {inr(sum(r['tax'] for r in young))} of the tax.")
    for r in sw["rows"].values():
        if r["exit_load"] > 0:
            m = models[r["holding"]]
            young_lots = [l for l in m.h.lots if (portfolio.as_of - l.buy_date).days < 365]
            ok = abs(r["exit_load"] - sum(l.value for l in young_lots) * exit_load_rate(m.fund["exit_load"], 0)) < 1 \
                if m.fund["exit_load"] in ("one_pct_1y", "baf_1y_30pct") else True
            log.check(f"{r['holding']}: exit load only on lots under a year old", "1% x young lots",
                      inr(r["exit_load"]), ok, field=f"funds.{m.fund_key}.exit_load")

    # --- non-cash costs ----------------------------------------------------------
    nc_rows = []
    for hid, r in sw["rows"].items():
        m = models[hid]
        if isinstance(m, Endowment):
            nc_rows.append([hid, "Future bonuses + final bonus given up (PV at risk-free)", inr(r["bonus_forfeited_pv"])])
            nc_rows.append([hid, "Surrender value below PV of paid-up value", inr(r["surrender_shortfall"])])
            tc = m.h.proposal.term_cover
            nc_rows.append([hid, "Life cover: policy death benefit lost", inr(m.death_cover)])
            if tc:
                nc_rows.append([hid, f"Life cover: new term plan to age {tc.to_age}",
                                f"{inr(tc.sum_assured)} for {inr(tc.annual_premium)} a year ({tc.premium_status})"])
            log.step(f"{hid}: surrendering gets {inr(m.value_today)} now; keeping it is worth {inr(m.fair_value_keep)} "
                     f"at the risk-free rate and returns {pct(m.irr, 2)} a year tax-free. "
                     + ("Surrender looks reasonable on value." if m.fair_value_keep <= m.value_today else
                        "**Surrender throws away value**: the policy is worth more kept than cashed."))
    if nc_rows:
        log.section("Costs that are not cash today (not in the waterfall; the projections include them)",
                    md_table(["Holding", "What", "Amount"], nc_rows))

    # --- yearly costs and naive break-even ---------------------------------------
    ac = annual_costs(models, sw, ctx["m_slab"])
    ac_rows = [[hid, inr(v["ci"]), v["ci_what"], inr(v["pi_fees"]), inr(v["pi_term"]), inr(v["saving"])]
               for hid, v in ac.items() if hid != "_total"]
    log.section("Yearly running cost, year one", md_table(["Holding", "Now", "What", "Proposed fees",
                                                            "Term premium", "Saving a year"], ac_rows))
    sav = ac["_total"]["saving"]
    naive = tot["cash_cost"] / sav if sav > 0 else None
    log.step(f"Naive break-even = one-time cost {inr(tot['cash_cost'])} / yearly saving {inr(sav)} = "
             + (f"{naive:.1f} years." if naive else "never (no yearly saving)."))

    # --- liquidation-basis break-even (deterministic engine) -----------------------
    hh = build_household(portfolio, book, regime, settings, interest_base_real=portfolio_base_incomes(portfolio).other_slab)
    horizon = min(hh.T, 30 * 12)
    decision_m = min(hh.T, max(120, hh.ret_month))
    per = {}
    be_rows = []
    for hid in holding_ids:
        st, sv = liquidation_paths(portfolio, models, sw, [hid], hh, cma, horizon, cma.get("active_alpha", 0.0))
        be = first_cross(st, sv)
        adv = sv[min(decision_m, horizon)] - st[min(decision_m, horizon)]
        per[hid] = {"break_even_months": be, "advantage_at_decision": adv, "decision_month": decision_m,
                    "naive_years": (sw["rows"][hid]["cash_cost"] / ac[hid]["saving"]) if ac[hid]["saving"] > 0 else None,
                    "stay_path": st[::12].tolist(), "switch_path": sv[::12].tolist(),
                    "switch_worth_it": bool(be is not None and adv > 0)}
        be_rows.append([hid, inr(sw["rows"][hid]["cash_cost"]),
                        f"{per[hid]['naive_years']:.1f} y" if per[hid]["naive_years"] else "never",
                        f"{be / 12:.1f} y" if be is not None else "not within 30 y",
                        inr(adv), "switch" if per[hid]["switch_worth_it"] else "keep"])
    if holding_ids:
        st, sv = liquidation_paths(portfolio, models, sw, holding_ids, hh, cma, horizon, cma.get("active_alpha", 0.0))
        be_all = first_cross(st, sv)
        adv_all = sv[min(decision_m, horizon)] - st[min(decision_m, horizon)]
    else:
        st = sv = np.zeros(horizon + 1)
        be_all, adv_all = None, 0.0
    be_rows.append(["ALL", inr(tot["cash_cost"]), f"{naive:.1f} y" if naive else "never",
                    f"{be_all / 12:.1f} y" if be_all is not None else "not within 30 y", inr(adv_all), ""])
    log.section(f"Break-even per holding (decision horizon {decision_m / 12:.0f} years)",
                md_table(["Holding", "One-time cost", "Naive", "Liquidation basis", "Switch minus stay at horizon",
                          "Verdict"], be_rows))
    log.step("Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost "
             "then. The naive number ignores that the stayer pays the same capital-gains tax later.")
    if be_all is not None and naive is not None:
        log.step(f"Naive says {naive:.1f} years; liquidation basis says {be_all / 12:.1f} years for the whole switch.")
    if be_all is not None:
        ok_mono = bool(np.all(sv[be_all:] >= st[be_all:] - 1e-6))
        log.check("After break-even the switch stays ahead (deterministic)", "stays ahead", "stays ahead" if ok_mono
                  else "falls behind again", ok_mono, severity="warn", field="break_even")

    log.output(f"Switch quote: gross {lakh(tot['gross'])}, cash cost {inr(tot['cash_cost'])}, net invested "
               f"{lakh(tot['net'])}; liquidation break-even "
               + (f"{be_all / 12:.1f} years." if be_all is not None else "not reached in 30 years."))
    out = {"label": label, "holding_ids": holding_ids, "direct": direct, "rows": sw["rows"], "totals": tot,
           "waterfall": sw["waterfall"], "sale_rows": sw["sale_rows"], "fy_summary": sw["fy_summary"],
           "targets": sw["targets"], "annual_costs": ac, "naive_break_even_years": naive,
           "liquidation_break_even_months": be_all, "advantage_at_decision": adv_all, "decision_month": decision_m,
           "per_holding": per, "paths_yearly": {"stay": st[::12].tolist(), "switch": sv[::12].tolist()},
           "notes": sw["notes"]}
    if run_dir is not None:
        save_json(Path(run_dir) / "a5_cost_engine.output.json", out)
    return sw, out, log
