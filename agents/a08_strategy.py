"""A8 Persona and Strategy: turns "what should I do?" into a handful of
concrete strategies and runs each one through A5 (costs) and A7 (futures).

Strategies (decision D17)
* stay                - change nothing; new savings go where they go today.
* advisor_full_switch - do exactly what the advisor proposes, today.
* new_money_only      - keep everything; send only NEW savings to the
                        proposed products (stops fresh regular-plan SIPs).
* selective_switch    - switch only the holdings whose switch pays for itself
                        (A5's per-holding liquidation break-even), into
                        DIRECT plans; keep the rest.
* tax_smart           - the selective set, executed with the exit calendar
                        (young lots wait, two FY exemptions, FDs at
                        maturity) plus yearly gain harvesting.
* chunked (persona B) - the advisor's proposal in N equal tranches, three
                        months apart (B moves money only in small chunks).

Gates every strategy must pass before it can be recommended (Reasoning doc)
* ruin: chance of running out of money by 90 <= persona's limit;
* liquidity: liquid money after the switch >= N months of expenses;
* life cover: cover after >= min(need, cover before) - a switch may not
  leave the family less protected than today.
"""
from __future__ import annotations

import copy
import dataclasses
from pathlib import Path

from .a02_tax import portfolio_base_incomes
from .a04_products import FUNDS, Endowment, FixedDeposit, MutualFund, PhysicalGold
from .a05_costs import switch_today, target_map, liquidation_paths, first_cross
from .addons.exit_calendar import calendar_table, plan_calendar
from .common import ThinkingLog, inr, lakh, md_table, pct, save_json
from .engine import Plan, Position, Transfer
from .plans import (NEVER, alloc_to_positions, base_positions, build_household, direct_of, fund_position,
                    holding_position, month_of, pension_positions, reinvest_target, term_flows)

LIQUID_DRIVERS = ("liquid", "arbitrage", "debt")
SINK = "pi_hdfc_liquid_direct"


def _ensure_fund(positions: list[Position], pid: str):
    if pid and pid.startswith("pi_") and not any(p.id == pid for p in positions):
        positions.append(fund_position(pid[3:]))


def _finish(plan: Plan, extra_pids: set):
    for pid in extra_pids | {SINK} | set(plan.saving_alloc) | {f[2] for f in plan.flows}:
        _ensure_fund(plan.positions, pid)
    for tr in plan.transfers:
        for pid in tr.targets:
            _ensure_fund(plan.positions, pid)
    for p in plan.positions:
        if p.maturity_to:
            _ensure_fund(plan.positions, p.maturity_to)
    plan.surplus_to = SINK
    return plan


def _is_liquid(p: Position) -> bool:
    return p.financial and p.liquid_from == 0 and (
        p.driver in LIQUID_DRIVERS or (p.driver == "fixed" and p.tax_kind == "interest"))


def liquidity_months(plan: Plan, expenses_annual: float, horizon_months: int = 24) -> float:
    """Liquid money in months of expenses AFTER every switch planned in the next two
    years has happened (a plan cannot look liquid just by moving the FD in month 6).
    Values at today's prices; pension transfers at retirement are ignored."""
    vals = {p.id: p.value for p in plan.positions}
    byid = {p.id: p for p in plan.positions}
    for tr in sorted(plan.transfers, key=lambda t: t.month):
        if tr.month > horizon_months or tr.source not in vals:
            continue
        amt = vals[tr.source] * tr.fraction
        vals[tr.source] -= amt
        for pid, sh in tr.targets.items():
            vals[pid] = vals.get(pid, 0.0) + amt * sh
    liquid = sum(v for pid, v in vals.items() if pid in byid and _is_liquid(byid[pid]))
    return liquid / (expenses_annual / 12) if expenses_annual else float("inf")


def with_reserve(portfolio, models: dict, ids: list[str], targets: dict, need: float) -> tuple[dict, float]:
    """Keep `need` rupees liquid: route part of the FD/cash money being switched into a
    liquid fund instead of the proposed fund (largest FD first)."""
    def liquid_asset(m) -> bool:
        return m.kind in ("fd", "cash") or (m.kind == "mutual_fund" and FUNDS[m.fund_key]["asset"] in LIQUID_DRIVERS)
    liquid_kept = sum(m.value_today for hid, m in models.items() if hid not in ids and liquid_asset(m))
    liquid_kept += sum(models[h].value_today * sh for h in ids for k, sh in targets[h].items()
                       if FUNDS[k]["asset"] in LIQUID_DRIVERS)
    gap = max(0.0, need - liquid_kept)
    out = {h: dict(t) for h, t in targets.items()}
    for hid in sorted((h for h in ids if models[h].kind in ("fd", "cash")), key=lambda h: -models[h].value_today):
        if gap <= 0:
            break
        v = models[hid].value_today
        r = min(1.0, gap / v)
        illiquid = sum(sh for k, sh in out[hid].items() if FUNDS[k]["asset"] not in LIQUID_DRIVERS)
        if illiquid <= 0:
            continue
        r = min(illiquid, gap / v)          # move this share from the illiquid targets to a liquid fund
        out[hid] = {k: (sh * (1 - r / illiquid) if FUNDS[k]["asset"] not in LIQUID_DRIVERS else sh)
                    for k, sh in out[hid].items()}
        out[hid]["hdfc_liquid_direct"] = out[hid].get("hdfc_liquid_direct", 0.0) + r
        gap -= v * r
    return out, gap


def life_cover(portfolio, models, surrendered: set) -> tuple[float, float]:
    r = portfolio.persona.risk
    before = r.existing_term_cover + sum(m.death_cover for m in models.values() if isinstance(m, Endowment))
    after = r.existing_term_cover
    for hid, m in models.items():
        if isinstance(m, Endowment):
            if hid in surrendered:
                tc = m.h.proposal.term_cover
                after += tc.sum_assured if tc else 0.0
            else:
                after += m.death_cover
    return before, after


def apply_switch(positions: list[Position], sw: dict, models: dict, portfolio, horizon: int) -> list:
    """Mutates positions to the state right after today's switch; returns flows (term premiums etc.)."""
    flows = []
    byid = {p.id: p for p in positions}
    for hid, r in sw["rows"].items():
        p = byid[hid]
        frac = r["fraction"]
        m = models[hid]
        if isinstance(m, MutualFund) and frac < 1.0:
            kept = [l for l in m.h.lots if l.lot_id not in r["_sold_lots"]]
            from .a02_tax import Sale
            book = m.ctx["tax"]
            p.value = sum(l.value for l in kept)
            p.cost = sum(book.cost_of_acquisition(Sale("x", portfolio.as_of, l.buy_date, m.tax_class, l.value, l.cost,
                                                       l.fmv_31jan2018)) for l in kept)
        else:
            p.value, p.cost = 0.0, 0.0
            p.premiums, p.maturity, p.monthly_contribution = [], None, 0.0
        for k, v in r["targets"].items():
            pid = f"pi_{k}"
            if pid not in byid:
                q = fund_position(k)
                positions.append(q)
                byid[pid] = q
            byid[pid].value += v
            byid[pid].cost += v
        if isinstance(m, Endowment) and r["targets"]:
            flows += term_flows(m, portfolio.persona, portfolio.as_of, f"pi_{next(iter(r['targets']))}", horizon)
    return flows


def build_strategies(portfolio, models, ctx, book, settings, regime: str, a5_adv: dict, pension_case: str | None,
                     log: ThinkingLog, overrides: dict | None = None) -> dict:
    persona = portfolio.persona
    o = overrides or {}
    switchable = [h.id for h in portfolio.holdings if h.proposal.action != "retain" and not h.locked]
    holding_ids = {h.id for h in portfolio.holdings}
    as_of = portfolio.as_of

    def household(interest_base):
        hh0 = build_household(portfolio, book, regime, settings, interest_base, pension_case, 0.0, o)
        ret_m = hh0.ret_month
        pos, trs, annuity = pension_positions(persona, pension_case, ret_m)
        if annuity:
            hh0 = build_household(portfolio, book, regime, settings, interest_base, pension_case, annuity, o)
        return hh0, pos, trs

    def fresh_positions(hh):
        ps = base_positions(models, hh.ret_month, as_of, settings["cma"]["real_estate_real"])
        return ps

    interest_now = portfolio_base_incomes(portfolio).other_slab
    strategies = {}

    def make(name, switch_ids, direct, saving, transfers=None, harvest=False, lot_filter=None, note="",
             targets_for=None):
        sw = switch_today(portfolio, models, book, regime, switch_ids, direct, lot_filter, targets_for) \
            if switch_ids else None
        # interest base after the switch (FD money moved out earns no slab interest)
        # interest base after every switch planned in the next two years (FD money moved out earns no
        # slab interest); a calendar that moves the FD in month 6 must not keep its interest for life
        later = {tr.source for tr in (transfers or []) if tr.month <= 24}
        moved = sum(models[h].value_today * getattr(models[h], "rate", 0.0) for h in set(switch_ids) | later
                    if h in models and isinstance(models[h], FixedDeposit))
        hh, ppos, ptr = household(max(0.0, interest_now - moved))
        positions = fresh_positions(hh) + copy.deepcopy(ppos)
        flows = []
        if sw:
            for hid, r in sw["rows"].items():
                r["_sold_lots"] = lot_filter.get(hid) if (lot_filter and lot_filter.get(hid) is not None) else \
                    {l.lot_id for l in models[hid].h.lots}
            flows = apply_switch(positions, sw, models, portfolio, hh.T)
        alloc = alloc_to_positions(saving, holding_ids, direct=direct) if saving else {}
        plan = Plan(name, positions, saving_alloc=alloc, flows=flows, transfers=(transfers or []) + list(ptr),
                    harvest=harvest, notes=[note],
                    exemption_used_first_fy=persona.ltcg_exemption_used_this_fy +
                    (sw["fy_summary"][0]["exemption_used"] if sw and sw["fy_summary"] else 0.0))
        _finish(plan, set())
        surrendered = {h for h in switch_ids if isinstance(models[h], Endowment)}
        for tr in plan.transfers:
            if isinstance(models.get(tr.source), Endowment):
                surrendered.add(tr.source)
        cov_b, cov_a = life_cover(portfolio, models, surrendered)
        strategies[name] = {"plan": plan, "hh": hh, "switch": sw, "switch_ids": switch_ids, "direct": direct,
                            "liquidity_months": liquidity_months(plan, persona.expenses_annual),
                            "cover_before": cov_b, "cover_after": cov_a, "note": note,
                            "tax_today": sw["totals"]["tax"] if sw else 0.0,
                            "cash_cost_today": sw["totals"]["cash_cost"] if sw else 0.0}
        return strategies[name]

    cur = persona.current_saving_allocation
    prop = persona.proposed_saving_allocation
    make("stay", [], False, cur, note="Change nothing.")
    make("advisor_full_switch", switchable, False, prop or cur, note="Everything the advisor proposes, today.")
    if prop:
        make("new_money_only", [], False, prop, note="Keep what you own; only new savings go to the proposal.")

    # selective set: per-holding liquidation test, with direct-plan targets
    sw_direct = switch_today(portfolio, models, book, regime, switchable, True)
    hh_det, _, _ = household(interest_now)
    keep_reasons, sel = {}, []
    horizon = min(hh_det.T, 360)
    decision_m = min(hh_det.T, max(120, hh_det.ret_month))
    for hid in switchable:
        st, sv = liquidation_paths(portfolio, models, sw_direct, [hid], hh_det, settings["cma"], horizon,
                                   settings["cma"].get("active_alpha", 0.0))
        be = first_cross(st, sv)
        adv = sv[min(decision_m, horizon)] - st[min(decision_m, horizon)]
        keep_reasons[hid] = {"break_even_months": be, "advantage": adv}
        if be is not None and adv > 0:
            sel.append(hid)
    log.section("Selective switch: which holdings pass (direct-plan targets, liquidation basis)",
                md_table(["Holding", "Break-even", f"Switch minus stay at {decision_m / 12:.0f} y", "Switch?"],
                         [[h, f"{v['break_even_months'] / 12:.1f} y" if v["break_even_months"] is not None else "never",
                           inr(v["advantage"]), "yes" if h in sel else "no"] for h, v in keep_reasons.items()]))
    # our strategies keep the liquidity the persona asked for (gate), in a liquid fund
    need = persona.risk.liquidity_months * persona.expenses_annual / 12 * 1.02   # +2%: penalties and stamp duty
    direct_targets, short = with_reserve(portfolio, models, sel, {h: target_map(models[h].h, True) for h in sel}, need)
    for h in sel:
        if direct_targets[h] != target_map(models[h].h, True):
            log.step(f"{h}: {pct(direct_targets[h].get('hdfc_liquid_direct', 0), 0)} goes to a liquid fund instead "
                     f"of {', '.join(k for k in target_map(models[h].h, True))}, to keep "
                     f"{persona.risk.liquidity_months:g} months of expenses ({inr(need)}) liquid.")
    if short > 0:
        log.warn(f"Even after the reserve, liquid money is {inr(short)} short of {persona.risk.liquidity_months:g} months.")
    make("selective_switch", sel, True, prop or cur, note="Switch only what pays for itself, into direct plans "
         "(keeping the emergency reserve liquid).", targets_for=direct_targets)

    def calendar_strategy(name, ids, targets, saving, note):
        """Switch `ids` into `targets` on the exit calendar (young lots wait to turn long-term, high-gain
        tranches use later years' ₹1.25 lakh exemptions, FDs wait for maturity), plus yearly harvesting."""
        cal = plan_calendar(portfolio, models, book, regime, ids, targets, hh_det.r_equity[0])
        today_ids = [h for h in ids if cal["today_lots"].get(h) is None and h in cal["today_lots"]] + \
                    [h for h in ids if cal["today_lots"].get(h)]
        lot_filter = {h: cal["today_lots"][h] for h in ids if cal["today_lots"].get(h)}
        # later events -> engine transfers (fractions of what is left, at today's prices)
        transfers = []
        remaining = {h: models[h].value_today for h in ids}
        for h in ids:
            if h in lot_filter:
                remaining[h] -= sum(l.value for l in models[h].h.lots if l.lot_id in lot_filter[h])
        for e in cal["events"]:
            h = e["holding"]
            if h in today_ids and e["date"] == as_of:
                continue
            mo = max(1, month_of(as_of, e["date"]))
            frac = min(1.0, e["value"] / remaining[h]) if remaining[h] > 0 else 1.0
            remaining[h] -= e["value"]
            tg = {f"pi_{k}": sh for k, sh in targets[h].items()}
            transfers.append(Transfer(month=mo, source=h, fraction=frac, targets=tg, label=e["what"]))
        st_ = make(name, today_ids, True, saving, transfers=transfers, harvest=True, lot_filter=lot_filter,
                   note=note, targets_for=targets)
        st_["calendar"] = cal
        return st_, cal

    # tax-smart: exit calendar on the selective set
    st_, cal = calendar_strategy("tax_smart", sel, direct_targets, prop or cur,
                                 "Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh "
                                 "exemption.")
    log.section("Tax-smart exit calendar", calendar_table(cal))
    log.step(f"Exit calendar tax {inr(cal['tax_calendar'])} vs selling the same lots today {inr(cal['tax_all_today'])} "
             f"(+ exit loads {inr(cal['loads_all_today'])}, FD penalties {inr(cal['penalty_all_today'])} avoided), "
             f"at today's prices.")

    # same funds, direct plans (D33): keep every active manager, drop only the distributor's trail.
    # No bet on future alpha, which the index switch makes.
    regular = [h.id for h in portfolio.holdings
               if not h.locked and isinstance(models[h.id], MutualFund)
               and FUNDS[models[h.id].fund_key].get("direct_twin") not in (None, models[h.id].fund_key)
               # a fee gap under 0.25% a year is not worth realising gains for (e.g. a liquid fund)
               and FUNDS[models[h.id].fund_key]["ter"] - FUNDS[FUNDS[models[h.id].fund_key]["direct_twin"]]["ter"]
               >= 0.0025]
    if regular:
        # identical to tax_smart except that regular-plan funds go to their OWN direct plan instead of the
        # proposed fund: the difference between the two is exactly the bet on the manager's future alpha
        twin = {h: FUNDS[models[h].fund_key]["direct_twin"] for h in regular}
        ids = [h for h in sel if h not in twin] + regular
        targets = {h: ({twin[h]: 1.0} if h in twin else direct_targets[h]) for h in ids}
        sav = {}
        for k, sh in (cur or {}).items():
            key = twin.get(k, k)
            sav[key] = sav.get(key, 0.0) + sh
        calendar_strategy("same_fund_direct", ids, targets, sav,
                          "Tax-smart plan, but regular-plan funds move to their own direct plan "
                          "(" + ", ".join(f"{h} -> {twin[h]}" for h in regular) + ") instead of the proposed fund.")
        log.step("same_fund_direct: like tax_smart, but " +
                 ", ".join(f"{h} ({models[h].fund_key}) -> {twin[h]}" for h in regular) +
                 ". Keeps the manager (and any alpha); saves only the trail commission. Comparing it with "
                 "tax_smart isolates the bet on the manager's future alpha.")

    # chunked (persona B)
    if persona.chunked:
        n = persona.chunked
        trs = []
        for k in range(n):
            mo = 3 * k
            for hid in switchable:
                m = models[hid]
                frac = 1.0 / (n - k)
                if isinstance(m, Endowment):
                    if k > 0:
                        continue
                    frac = 1.0
                pen = 0.0
                if isinstance(m, FixedDeposit) and mo < m.months_left:
                    pen = m.penalty_rate
                tg = {f"pi_{t}": s for t, s in target_map(m.h, False).items()}
                trs.append(Transfer(month=mo, source=hid, fraction=frac, targets=tg, penalty=pen,
                                    label=f"tranche {k + 1}/{n}"))
        s = make("chunked", [], False, prop or cur, transfers=trs,
                 note=f"Advisor's proposal in {n} equal tranches, 3 months apart.")
        # endowment surrendered in tranche 1 -> freed premiums
        for hid in switchable:
            m = models[hid]
            if isinstance(m, Endowment):
                tg = next(iter(target_map(m.h, False)), None)
                if tg:
                    s["plan"].flows += term_flows(m, persona, as_of, f"pi_{tg}", s["hh"].T)
                for p in s["plan"].positions:
                    if p.id == hid:
                        p.premiums = []     # no more premiums once surrendered
        _finish(s["plan"], set())
    return {"strategies": strategies, "selective": sel, "keep_reasons": keep_reasons, "calendar": cal}


def gates(s: dict, persona, mc: dict) -> dict:
    r = persona.risk
    ruin_ok = mc["ruin_prob"] <= r.ruin_limit
    liq_ok = s["liquidity_months"] >= r.liquidity_months - 1e-9
    need = r.life_cover_need
    cover_ok = s["cover_after"] >= min(need, s["cover_before"]) - 1e-6
    return {"ruin": ruin_ok, "liquidity": liq_ok, "life_cover": cover_ok, "all": ruin_ok and liq_ok and cover_ok}


def scorecard(portfolio, built: dict, mc_results: dict, run_id: str, run_dir: Path | None, log: ThinkingLog,
              case_label: str):
    persona = portfolio.persona
    rows, card = [], {}
    for name, s in built["strategies"].items():
        mc = mc_results[name]
        g = gates(s, persona, mc)
        sw = s["switch"]
        card[name] = {"objective": mc["objective"], "objective_ci95": mc.get("objective_ci95"),
                      "objective_age": mc["objective_age"], "ruin_prob": mc["ruin_prob"],
                      "liquidity_months": s["liquidity_months"], "cover_before": s["cover_before"],
                      "cover_after": s["cover_after"], "gates": g, "tax_today": s["tax_today"],
                      "cash_cost_today": s["cash_cost_today"], "switch_ids": s["switch_ids"], "note": s["note"],
                      "ages": mc["ages"], "fees_real_p50": mc["fees_real_p50"],
                      "commission_real_p50": mc["commission_real_p50"], "tax_real_p50": mc["tax_real_p50"],
                      "student_t": mc.get("student_t"), "fan": mc["fan"]}
        rows.append([name, lakh(mc["objective"]), pct(mc["ruin_prob"], 1), f"{s['liquidity_months']:.1f}",
                     lakh(s["cover_after"]), inr(s["cash_cost_today"]),
                     " ".join(k for k in ("ruin", "liquidity", "life_cover") if not g[k]) or "pass"])
        if not g["life_cover"]:
            log.warn(f"{name}: life cover falls from {lakh(s['cover_before'])} to {lakh(s['cover_after'])} "
                     f"(need {lakh(persona.risk.life_cover_need)}).")
        if persona.risk.life_cover_need > s["cover_before"]:
            card[name]["cover_advisory"] = (f"Already under-insured: cover {lakh(s['cover_before'])} vs need "
                                            f"{lakh(persona.risk.life_cover_need)}.")
    oa = next(iter(card.values()))["objective_age"]
    log.section(f"Strategy scorecard ({case_label})",
                md_table(["Strategy", f"P10 real wealth at {oa:g}", "Ruin by 90", "Liquidity (months)",
                          "Life cover after", "Cash cost today", "Gates failed"], rows))
    return card


def run(portfolio, models, ctx, book, settings, run_id, run_dir, regime, a5_adv, pension_case=None,
        overrides=None):
    log = ThinkingLog("A8", "Persona and Strategy", run_id)
    persona = portfolio.persona
    log.input(f"Persona {persona.id} ({persona.short}); regime {regime}"
              + (f"; pension case **{pension_case}**" if pension_case else "") + ".")
    log.assume("Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a "
               "surrendered policy's premium is invested instead, minus the new term premium.")
    log.assume("Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly "
               "what the advisor proposed (regular plans included).")
    if persona.risk.life_cover_need:
        log.assume(f"Life-cover gate: cover after a switch must be at least min(need {lakh(persona.risk.life_cover_need)}, "
                   f"cover today).")
    built = build_strategies(portfolio, models, ctx, book, settings, regime, a5_adv, pension_case, log, overrides)
    for name, s in built["strategies"].items():
        log.step(f"**{name}**: {s['note']} Switches today: {', '.join(s['switch_ids']) or 'none'}; cash cost today "
                 f"{inr(s['cash_cost_today'])}; liquidity after {s['liquidity_months']:.1f} months of expenses; life "
                 f"cover {lakh(s['cover_before'])} -> {lakh(s['cover_after'])}.")
        log.check(f"{name}: money in = money out at the switch", "gross = net + costs",
                  "ok" if not s["switch"] else inr(s["switch"]["totals"]["gross"] - s["switch"]["totals"]["net"]
                                                  - s["switch"]["totals"]["cash_cost"]),
                  not s["switch"] or abs(s["switch"]["totals"]["gross"] - s["switch"]["totals"]["net"]
                                         - s["switch"]["totals"]["cash_cost"]) < 0.01, field=f"{name}.switch")
    return built, log
