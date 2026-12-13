"""Add-on 1: tax-smart exit calendar.

Selling everything today is rarely the cheapest way out of a fund with big
gains. Three free improvements:
1. Lots bought less than 12 months ago pay 20% short-term tax AND usually a
   1% exit load. Waiting until each lot is 12 months + 1 day old turns that
   into 12.5% long-term tax and no load.
2. Every financial year (1 April - 31 March) gives a fresh ₹1.25 lakh of
   tax-free long-term equity gains. Selling part before 31 March and the
   rest after 1 April uses two exemptions a few weeks apart.
3. Holding back a small, high-gain tranche for a later year uses that
   year's exemption too, but the tranche keeps paying the old fund's higher
   fee while it waits. We only hold back while
       tax saved (₹1.25 lakh x LTCG rate)  >  fee gap x tranche value x years waited.
FDs are switched on their maturity date (no premature penalty).
"""
from __future__ import annotations

import datetime as dt

from ..a02_tax import Sale, persona_deductions, portfolio_base_incomes
from ..a04_products import FUNDS, Endowment, FixedDeposit, MutualFund, PhysicalGold, exit_load_rate
from ..common import add_months, fy_of, fy_start, inr, md_table, next_fy, pct


def load_free_days(schedule: str) -> int:
    from ..a04_products import EXIT_LOADS
    tiers = EXIT_LOADS[schedule]["tiers"]
    return max([t["days"] for t in tiers], default=0)


def plan_calendar(portfolio, models: dict, book, regime: str, holding_ids: list[str], direct_targets: dict,
                  r_eq: float, max_years: int = 6) -> dict:
    """Returns {"events": [...], "today_lots": {hid: set}, "transfers": [(month, hid, value_today, targets)],
    "tax_calendar": float, "tax_all_today": float}."""
    as_of = portfolio.as_of
    persona = portfolio.persona
    exemption = book.rules["CG_EQUITY_LT"]["annual_exemption"]
    events, today_lots, later = [], {}, []
    for hid in holding_ids:
        m = models[hid]
        tg = direct_targets.get(hid, {})
        if isinstance(m, MutualFund):
            lt_days = 365   # equity: long-term after 12 months
            free = max(load_free_days(m.fund["exit_load"]), lt_days + 1)
            lots = []
            for l in m.h.lots:
                coa = book.cost_of_acquisition(Sale("x", as_of, l.buy_date, m.tax_class, l.value, l.cost, l.fmv_31jan2018))
                lots.append({"lot": l, "coa": coa, "gain": l.value - coa, "gf": (l.value - coa) / l.value if l.value else 0})
            young = [x for x in lots if (as_of - x["lot"].buy_date).days < free]
            old = [x for x in lots if x not in young]
            ter_gap = m.ter - sum(FUNDS[k]["ter"] * s for k, s in tg.items())
            # hold back high-gain tranches for future financial years while it pays
            old.sort(key=lambda x: -x["gf"])
            reserved = []
            fy = fy_of(as_of)
            for j in range(1, max_years + 1):
                fy = next_fy(fy)
                sell_date = fy_start(fy)
                wait_years = (sell_date - as_of).days / 365.25
                tranche, gain = [], 0.0
                while old and gain < exemption and old[0]["gf"] > 0:
                    x = old.pop(0)
                    tranche.append(x)
                    gain += x["gain"]
                if not tranche:
                    break
                value = sum(x["lot"].value for x in tranche)
                saved = min(gain, exemption) * r_eq
                cost = value * max(ter_gap, 0.0) * wait_years
                if saved <= cost:
                    old = tranche + old     # not worth waiting: put back, stop
                    break
                reserved.append((sell_date, fy, tranche, saved, cost))
            sold_today = old
            today_lots[hid] = {x["lot"].lot_id for x in sold_today}
            if sold_today:
                events.append({"date": as_of, "fy": fy_of(as_of), "holding": hid, "what": f"{len(sold_today)} long-term lots",
                               "value": sum(x["lot"].value for x in sold_today), "gain": sum(x["gain"] for x in sold_today),
                               "lots": [x["lot"] for x in sold_today], "why": "long-term and load-free: switch now"})
            for sell_date, fyj, tranche, saved, cost in reserved:
                events.append({"date": sell_date, "fy": fyj, "holding": hid, "what": f"{len(tranche)} high-gain lots",
                               "value": sum(x["lot"].value for x in tranche), "gain": sum(x["gain"] for x in tranche),
                               "lots": [x["lot"] for x in tranche],
                               "why": f"uses FY {fyj} exemption: saves {inr(saved)} tax vs {inr(cost)} extra fees while waiting"})
            by_date: dict = {}
            for x in young:
                d = x["lot"].buy_date + dt.timedelta(days=free + 1)
                d = max(d, as_of)
                by_date.setdefault(d.replace(day=1) if d > as_of else d, []).append(x)
            for d, xs in sorted(by_date.items()):
                d2 = max(x["lot"].buy_date + dt.timedelta(days=free + 1) for x in xs)
                events.append({"date": d2, "fy": fy_of(d2), "holding": hid, "what": f"{len(xs)} young lots",
                               "value": sum(x["lot"].value for x in xs), "gain": sum(x["gain"] for x in xs),
                               "lots": [x["lot"] for x in xs],
                               "why": "wait until long-term and load-free (avoids 20% short-term tax and the exit load)"})
        elif isinstance(m, FixedDeposit):
            d = add_months(as_of, m.months_left)
            events.append({"date": d, "fy": fy_of(d), "holding": hid, "what": "FD at maturity", "value": m.value_today,
                           "gain": 0.0, "lots": [], "why": f"waiting {m.months_left} months avoids the {pct(m.penalty_rate)} penalty"})
        elif isinstance(m, (Endowment, PhysicalGold)):
            events.append({"date": as_of, "fy": fy_of(as_of), "holding": hid,
                           "what": "surrender policy" if isinstance(m, Endowment) else "sell coins",
                           "value": m.value_today, "gain": 0.0, "lots": [],
                           "why": "before the next premium is due" if isinstance(m, Endowment) else "already long-term"})
            today_lots[hid] = None
    events.sort(key=lambda e: (e["date"], e["holding"]))

    # tax: calendar vs everything today (both at today's prices)
    base = portfolio_base_incomes(portfolio)
    ded = persona_deductions(persona)

    def sales_for(evts, all_today=False):
        out = []
        for e in evts:
            m = models[e["holding"]]
            if isinstance(m, MutualFund):
                for l in e["lots"]:
                    d = as_of if all_today else e["date"]
                    load = l.value * exit_load_rate(m.fund["exit_load"], (d - l.buy_date).days)
                    out.append(Sale(f"{e['holding']}:{l.lot_id}", d, l.buy_date, m.tax_class, l.value - load, l.cost,
                                    l.fmv_31jan2018))
            elif isinstance(m, PhysicalGold):
                out += m.exit_now(as_of).sales
        return out
    cal_rows, cal_sum = book.tax_on_sales(sales_for(events), regime, persona.age, base, ded,
                                          persona.ltcg_exemption_used_this_fy, persona.resident)
    now_rows, now_sum = book.tax_on_sales(sales_for(events, True), regime, persona.age, base, ded,
                                          persona.ltcg_exemption_used_this_fy, persona.resident)
    tax_by_event = {}
    for r in cal_rows:
        tax_by_event[r["event_id"]] = r["tax"]
    for e in events:
        e["tax"] = sum(tax_by_event.get(f"{e['holding']}:{l.lot_id}", 0.0) for l in e["lots"])
        if isinstance(models[e["holding"]], PhysicalGold):
            e["tax"] = sum(r["tax"] for r in cal_rows if r["event_id"].startswith(e["holding"]))
    loads_now = sum(l.value * exit_load_rate(models[e["holding"]].fund["exit_load"], (as_of - l.buy_date).days)
                    for e in events if isinstance(models[e["holding"]], MutualFund) for l in e["lots"])
    pen_now = sum(models[e["holding"]].value_today * models[e["holding"]].penalty_rate for e in events
                  if isinstance(models[e["holding"]], FixedDeposit))
    return {"events": events, "today_lots": today_lots,
            "tax_calendar": sum(r["tax"] for r in cal_rows), "tax_all_today": sum(r["tax"] for r in now_rows),
            "loads_all_today": loads_now, "penalty_all_today": pen_now,
            "fy_calendar": cal_sum, "fy_all_today": now_sum}


def calendar_table(cal: dict) -> str:
    rows = [[str(e["date"]), e["fy"], e["holding"], e["what"], inr(e["value"]), inr(e["gain"]), inr(e.get("tax", 0)),
             e["why"]] for e in cal["events"]]
    return md_table(["Date", "FY", "Holding", "What", "Value (today's prices)", "Gain", "Tax", "Why"], rows)
