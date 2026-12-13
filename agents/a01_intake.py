"""A1 Intake and Profiler: turns a persona file (holdings sheet + profile)
into a validated ``Portfolio`` that every other agent can trust.

Why lots matter (decision D4)
-----------------------------
A SIP buys units every month. Each instalment is a separate *lot* with its
own purchase date, so after 12 months the oldest lots are long-term (12.5%
tax, no exit load) while the newest are still short-term (20% tax plus a 1%
exit load). Averaging the whole fund into one cost basis gets both wrong.

When the sheet gives only a SIP schedule and a total cost basis, A1 builds
the lots itself: equal instalments that add up to the cost basis exactly,
and a single constant growth rate, solved so the lots add up to today's
value exactly. That growth rate is an assumption and is logged.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from .common import ROOT, ThinkingLog, add_months, as_date, inr, load_yaml, md_table, pct, save_json
from .contracts import Holding, Lot, PersonaFile, Portfolio

LOCKED_TYPES = {"epf", "ppf", "nsc", "gpf", "real_estate", "unlisted_shares", "scss"}
GRANDFATHER_CUTOFF = dt.date(2018, 2, 1)
FMV_DATE = dt.date(2018, 1, 31)


def persona_path(persona_id: str) -> Path:
    matches = sorted((ROOT / "personas").glob(f"{persona_id}_*.yaml"))
    if not matches:
        raise FileNotFoundError(f"No persona file personas/{persona_id}_*.yaml")
    return matches[0]


def _solve_growth(cash: list[tuple[dt.date, float]], value: float, as_of: dt.date) -> float:
    """Constant yearly growth g so that sum(cost_i * (1+g)^years_i) = value (bisection)."""
    def f(g):
        return sum(c * (1 + g) ** ((as_of - d).days / 365.25) for d, c in cash) - value
    lo, hi = -0.9, 3.0
    if f(lo) > 0 or f(hi) < 0:
        raise ValueError("cannot match value with any growth rate")
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def build_lots(h: Holding, as_of: dt.date, log: ThinkingLog) -> list[Lot]:
    """Create dated lots from a SIP schedule (or one lot from a buy date)."""
    if h.lots:
        log.step(f"{h.id}: {len(h.lots)} lots given explicitly on the sheet; used as-is.")
        return h.lots
    if h.cost_basis is None:
        raise ValueError(f"{h.id}: needs cost_basis to build lots")
    cash: list[tuple[dt.date, float]] = []
    if h.sip:
        lumps = [(as_date(x["date"]), float(x["amount"])) for x in h.sip.lump_sums]
        dates, d = [], h.sip.start
        while d <= h.sip.end:
            dates.append(d)
            d = add_months(h.sip.start, len(dates))
        sip_total = h.cost_basis - sum(a for _, a in lumps)
        per = sip_total / len(dates)
        cash = sorted(lumps + [(x, per) for x in dates])
        log.assume(f"{h.id}: SIP of {inr(per)} on day {h.sip.start.day} each month from {h.sip.start} to "
                   f"{h.sip.end} ({len(dates)} instalments)"
                   + (f" plus lump sums {', '.join(f'{inr(a)} on {d}' for d, a in lumps)}" if lumps else "")
                   + f", adding up to the cost basis {inr(h.cost_basis)}.", "personas/*.yaml (sip)")
    elif h.buy_date:
        cash = [(h.buy_date, h.cost_basis)]
    else:
        raise ValueError(f"{h.id}: needs lots, a sip schedule or a buy_date")
    g = _solve_growth(cash, h.value, as_of) if len(cash) > 1 else (h.value / h.cost_basis) ** (
        365.25 / max(1, (as_of - cash[0][0]).days)) - 1
    if len(cash) > 1:
        log.assume(f"{h.id}: every lot grew at one constant rate of {pct(g, 2)} a year (solved so the lots add up to "
                   f"today's value {inr(h.value)} exactly). Real NAVs move unevenly; give real lots on the sheet "
                   f"to replace this.", "a01_intake._solve_growth")
    nav_today = float(h.params.get("nav_today", 100.0))
    lots = []
    for i, (d, c) in enumerate(cash):
        yrs = (as_of - d).days / 365.25
        v = c * (1 + g) ** yrs
        fmv = c * (1 + g) ** ((FMV_DATE - d).days / 365.25) if d < GRANDFATHER_CUTOFF else None
        lots.append(Lot(lot_id=f"{h.id}-L{i + 1:03d}", buy_date=d, units=v / nav_today, cost=c, value=v,
                        fmv_31jan2018=fmv))
    # remove rounding drift so totals match the sheet to the rupee
    drift_v = h.value - sum(x.value for x in lots)
    lots[-1].value += drift_v
    return lots


def run(persona_id: str, as_of: dt.date, run_id: str, run_dir: Path,
        persona_overrides: dict | None = None) -> tuple[Portfolio, ThinkingLog]:
    log = ThinkingLog("A1", "Intake", run_id)
    path = persona_path(persona_id)
    raw = load_yaml(path)
    if persona_overrides:
        raw["persona"].update(persona_overrides)
    pf = PersonaFile.model_validate(raw)       # strict: a typo in the YAML fails here
    p = pf.persona
    log.input(f"Persona file `{path.relative_to(ROOT)}`: {p.name} ({p.short}).")
    log.input(f"{len(pf.holdings)} holdings on the sheet; sheet total {inr(pf.sheet_total)}; valuation date {as_of}.")
    defaults: list[str] = []

    holdings: list[Holding] = []
    lot_rows = []
    for h in pf.holdings:
        if h.product_type in LOCKED_TYPES and not h.locked:
            h.locked = True
            defaults.append(f"{h.id} marked locked because {h.product_type} cannot be switched")
        if h.product_type in ("mutual_fund", "gold_physical", "unlisted_shares"):
            h.lots = build_lots(h, as_of, log)
            young = [x for x in h.lots if (as_of - x.buy_date).days <= 365]
            gf = [x for x in h.lots if x.fmv_31jan2018 is not None]
            lot_rows.append([h.id, len(h.lots), h.lots[0].buy_date, h.lots[-1].buy_date, len(young), len(gf),
                             inr(sum(x.cost for x in h.lots)), inr(sum(x.value for x in h.lots))])
        holdings.append(h)

    total = sum(h.value for h in holdings)
    switchable = sum(h.value for h in holdings if not h.locked and h.proposal.action != "retain")
    log.step(f"Validated every field with Pydantic (unknown or misspelt fields fail loudly).")
    log.step(f"Total value {inr(total)}; value with a proposed switch {inr(switchable)} "
             f"({pct(switchable / total if total else 0)}).")
    if lot_rows:
        log.section("Lots created per holding", md_table(
            ["Holding", "Lots", "First lot", "Last lot", "Lots ≤ 1 year old", "Lots before Feb 2018",
             "Sum of lot costs", "Sum of lot values"], lot_rows))

    # ---- self-checks --------------------------------------------------------
    if pf.sheet_total is not None:
        log.check("Total value equals the sheet", inr(pf.sheet_total), inr(total), abs(total - pf.sheet_total) < 1,
                  field="holdings[].value")
    for h in holdings:
        if h.lots:
            c, v = sum(x.cost for x in h.lots), sum(x.value for x in h.lots)
            log.check(f"{h.id}: lot costs = cost basis", inr(h.cost_basis), inr(c), abs(c - (h.cost_basis or 0)) < 1,
                      field=f"{h.id}.lots[].cost")
            log.check(f"{h.id}: lot values = value", inr(h.value), inr(v), abs(v - h.value) < 1,
                      field=f"{h.id}.lots[].value")
            log.check(f"{h.id}: every lot dated, none in the future", "all ≤ " + str(as_of),
                      str(max(x.buy_date for x in h.lots)), all(x.buy_date <= as_of for x in h.lots),
                      field=f"{h.id}.lots[].buy_date")
        log.check(f"{h.id}: value not negative", ">= 0", inr(h.value), h.value >= 0, field=f"{h.id}.value")
        if h.cost_basis is not None and h.value < h.cost_basis:
            log.warn(f"{h.id} is below cost ({inr(h.value)} vs {inr(h.cost_basis)}): a loss, shown on purpose.")
    locked = [h.id for h in holdings if h.locked]
    log.check("Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable",
              "locked", ", ".join(locked) or "none",
              all(h.locked for h in holdings if h.product_type in LOCKED_TYPES), field="holdings[].locked")
    for h in holdings:
        if h.locked and h.proposal.action != "retain":
            log.check(f"{h.id}: locked asset has no switch proposal", "retain", h.proposal.action, False,
                      field=f"{h.id}.proposal")

    # ---- persona summary ------------------------------------------------------
    rows = [["Age", f"{p.age:g}"], ["Retirement age", f"{p.retirement_age:g}"], ["Regime (main case)", p.regime],
            ["Income", ", ".join(f"{k} {inr(v)}" for k, v in p.income.items()) or "none"],
            ["Yearly spending today", inr(p.expenses_annual)],
            ["Spending need in retirement (today's ₹)", inr(p.retirement_spending_today)],
            ["Monthly new saving", inr(p.monthly_saving)],
            ["Ruin limit", pct(p.risk.ruin_limit, 0)], ["Liquidity need", f"{p.risk.liquidity_months:g} months"],
            ["Life cover need / existing term", f"{inr(p.risk.life_cover_need)} / {inr(p.risk.existing_term_cover)}"]]
    if p.pension_case:
        rows.append(["Pension case", f"{p.pension_case}: {p.pension_scenarios[p.pension_case].label}"])
    log.section("Persona summary", md_table(["Field", "Value"], rows))
    hold_rows = [[h.id, h.name, h.product_type, inr(h.value), inr(h.cost_basis) if h.cost_basis else "",
                  "locked" if h.locked else h.proposal.action,
                  ", ".join(f"{t.fund_key} {pct(t.share, 0)}" for t in h.proposal.targets)] for h in holdings]
    log.section("Holdings", md_table(["Id", "Holding", "Type", "Value", "Cost", "Proposal", "PI targets"], hold_rows))
    for x in p.assumptions:
        log.assume(x, path.name)
    for d in defaults:
        log.assume(d)
    log.output(f"`Portfolio` with {len(holdings)} holdings and "
               f"{sum(len(h.lots) for h in holdings)} lots -> `a1_intake.output.json`.")

    port = Portfolio(as_of=as_of, persona=p, holdings=holdings, total_value=total,
                     switchable_value=switchable, defaults_applied=defaults, sheet_total=pf.sheet_total,
                     source_file=str(path.relative_to(ROOT)))
    if run_dir is not None:
        save_json(Path(run_dir) / "a1_intake.output.json", port)
    return port, log
