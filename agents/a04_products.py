"""A4 Product Modeller: gives every holding a model that answers two questions:
"what is it worth at month t?" and "what do I get if I exit now?".

Product types and the finance behind each model
* Mutual fund      - value moves with NAV. The fund's fee (TER) is already
                     inside the NAV. Exiting costs an exit load on young lots
                     (per SIP instalment), capital-gains tax, and a tiny STT.
* Endowment policy - a contract: you keep paying premiums; at maturity you get
                     sum assured + bonuses. Exiting early ("surrender") pays a
                     surrender value and forfeits future bonuses. Its true
                     return is the IRR of the remaining cash flows.
* Fixed deposit    - fixed interest, taxed EVERY YEAR at the slab rate (even
                     though it is paid at maturity). Breaking early costs a
                     penalty, usually 1 percentage point of interest.
* EPF / PPF        - government-declared rates, tax-free, locked until
                     retirement (in this model).
* NSC / SCSS       - fixed-rate post-office schemes; interest taxable; locked
                     until maturity.
* Physical gold    - tracks the gold price, but buying back coins costs a
                     deduction (~3%) and storage costs money every year.
* Real estate      - held at value, grows with inflation + a small real
                     return, never sold in this model (illiquid).
* Unlisted shares  - startup stakes: high return, very high risk, locked.
* Cash             - savings account interest, taxable.

Every model exposes:
  value_today, exit_now() -> ExitQuote, project(months, cma) -> deterministic
  path, and mc_spec() -> what the Monte Carlo engine (A7) needs.
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from .a02_tax import Incomes, Sale, TaxBook, persona_deductions, portfolio_base_incomes
from .common import ROOT, ThinkingLog, add_months, as_date, inr, lakh, load_yaml, md_table, pct, save_json

FUNDS = load_yaml("products/funds.yaml")["funds"]
EXIT_LOADS = load_yaml("rules/exit_loads.yaml")["schedules"]


def exit_load_rate(schedule: str, days_held: int) -> float:
    for tier in EXIT_LOADS[schedule]["tiers"]:
        if days_held < tier["days"]:
            return tier["rate"]
    return 0.0


def irr(cashflows: list[tuple[float, float]], lo: float = -0.9, hi: float = 2.0) -> float:
    """Annual IRR of [(years from today, amount)] by bisection. Outflows negative."""
    f = lambda r: sum(a / (1 + r) ** t for t, a in cashflows)
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


def growth_rate(asset: str, cma: dict, alpha: float = 0.0) -> float:
    """Long-run gross nominal return for an asset driver (before the fund's TER)."""
    if asset == "equity_active":
        return cma["equity"] + alpha
    return cma[asset]


@dataclass
class ExitQuote:
    """What exiting a holding today looks like, before income tax."""
    gross: float                     # market value today
    exit_load: float = 0.0
    penalty: float = 0.0             # FD premature penalty
    buyback: float = 0.0             # gold coin buy-back deduction
    transaction: float = 0.0         # STT on equity-fund redemptions
    surrender_shortfall: float = 0.0 # endowment: PV of paid-up value above the surrender value
    proceeds: float = 0.0            # cash received before income tax
    sales: list[Sale] = field(default_factory=list)   # taxable sale events (tax computed by A5 via A2)
    notes: list[str] = field(default_factory=list)


# =====================================================================
class Model:
    kind = "base"
    liquid_now = True
    tax_kind = "exempt"              # how the MC engine taxes withdrawals / income

    def __init__(self, h, ctx: dict):
        self.h, self.ctx = h, ctx
        self.id, self.name = h.id, h.name
        self.value_today = float(h.value)
        self.params = h.params

    # deterministic monthly growth (nominal) for projections
    def monthly_rate(self, cma: dict) -> float:
        return 0.0

    def project(self, months: int, cma: dict) -> np.ndarray:
        r = self.monthly_rate(cma)
        return self.value_today * (1 + r) ** np.arange(months + 1)

    def exit_now(self, as_of: dt.date) -> ExitQuote:
        return ExitQuote(gross=self.value_today, proceeds=self.value_today)

    def mc_spec(self) -> dict:
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "fixed", "rate": 0.0, "ter": 0.0, "tax_kind": self.tax_kind,
                "liquid_from": None if self.liquid_now else "never"}

    def describe(self) -> dict:
        return {}


class MutualFund(Model):
    kind = "mutual_fund"

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.fund_key = h.fund_key
        self.fund = FUNDS[h.fund_key]
        self.ter = self.fund["ter"]
        self.asset = self.fund["asset"]
        self.tax_class = self.fund["tax_class"]
        self.tax_kind = {"equity": "equity", "debt_specified": "debt_slab", "debt_old": "debt_slab",
                         "gold_etf": "gold", "gold_fof": "gold"}.get(self.tax_class, "equity")
        self.cost = sum(l.cost for l in h.lots) if h.lots else float(h.cost_basis or h.value)
        # cost for TAX: lots bought before 1 Feb 2018 use the grandfathered cost (31 Jan 2018 value)
        book = ctx["tax"]
        self.tax_cost = sum(book.cost_of_acquisition(Sale("coa", ctx["as_of"], l.buy_date, self.tax_class, l.value,
                                                          l.cost, l.fmv_31jan2018)) for l in h.lots) \
            if h.lots else self.cost

    def monthly_rate(self, cma):
        g = growth_rate(self.asset, cma, cma.get("active_alpha", 0.0) if self.asset == "equity_active" else 0.0)
        return (1 + g - self.ter) ** (1 / 12) - 1

    def exit_now(self, as_of):
        q = ExitQuote(gross=self.value_today)
        stt_rate = self.ctx["tax"].rules["STT_EQUITY_MF"]["rate"] if self.tax_class == "equity" else 0.0
        for lot in self.h.lots:
            days = (as_of - lot.buy_date).days
            load = lot.value * exit_load_rate(self.fund["exit_load"], days)
            stt = lot.value * stt_rate
            q.exit_load += load
            q.transaction += stt
            q.sales.append(Sale(f"{self.id}:{lot.lot_id}", as_of, lot.buy_date, self.tax_class,
                                lot.value - load, lot.cost, lot.fmv_31jan2018))
        q.proceeds = q.gross - q.exit_load - q.transaction
        young = [l for l in self.h.lots if (as_of - l.buy_date).days < 365]
        q.notes.append(f"{len(young)} of {len(self.h.lots)} lots are under a year old "
                       f"({inr(sum(l.value for l in young))}): exit load and short-term tax hit these.")
        return q

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.tax_cost,
                "driver": self.asset, "ter": self.ter, "tax_kind": self.tax_kind, "fund_key": self.fund_key,
                "liquid_from": None}

    def describe(self):
        d = {"fund": self.fund_key, "TER": pct(self.ter, 2), "asset driver": self.asset,
             "tax class": self.tax_class, "exit load": self.fund["exit_load"], "lots": len(self.h.lots),
             "cost": inr(self.cost)}
        if abs(self.tax_cost - self.cost) > 1:
            d["cost for tax (grandfathered)"] = inr(self.tax_cost)
        return d


class FixedDeposit(Model):
    kind = "fd"
    tax_kind = "interest"

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.rate = self.params["rate"]
        self.months_left = self.params.get("months_to_maturity", 12)
        self.penalty_rate = self.params.get("premature_penalty", 0.01)
        self.m_slab = ctx["m_slab"]

    def monthly_rate(self, cma):
        # interest compounds quarterly in a bank FD, but tax is due every year:
        # post-tax growth = rate x (1 - marginal slab rate)
        return (1 + self.rate * (1 - self.m_slab)) ** (1 / 12) - 1

    def exit_now(self, as_of):
        # Breaking early: the bank cuts the rate by ~1 point for the time already
        # elapsed. The elapsed time is not on the sheet, so the cut is approximated
        # as 1% of the deposit (about one year of elapsed interest).
        pen = self.value_today * self.penalty_rate
        return ExitQuote(gross=self.value_today, penalty=pen, proceeds=self.value_today - pen,
                         notes=[f"Premature penalty {pct(self.penalty_rate)} of the deposit; waiting "
                                f"{self.months_left} months to maturity avoids it."])

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "fixed", "rate": self.rate, "ter": 0.0, "tax_kind": "interest", "liquid_from": None,
                "matures_in_months": self.months_left, "renew": True}

    def describe(self):
        return {"rate": pct(self.rate, 2), "post-tax rate": pct(self.rate * (1 - self.m_slab), 2),
                "months to maturity": self.months_left, "penalty": pct(self.penalty_rate)}


class Endowment(Model):
    """Traditional with-profit endowment policy (e.g. LIC). Values from the
    policy illustration: sum assured, vested reversionary bonus, a yearly
    bonus rate per ₹1,000 sum assured, and a final additional bonus (FAB)."""
    kind = "endowment"
    liquid_now = False

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        p = self.params
        self.as_of = ctx["as_of"]
        self.issue = as_date(p["issue_date"])
        self.term = int(p["term_years"])
        self.paid = int(p["premiums_paid"])
        self.premium = float(p["annual_premium"])
        self.sa = float(p["sum_assured"])
        self.vested = float(p["vested_bonus"])
        self.bonus_rate = float(p["bonus_per_1000"]) / 1000
        self.fab = float(p.get("final_additional_bonus", 0))
        self.maturity_date = add_months(self.issue, 12 * self.term)
        self.premium_dates = [add_months(self.issue, 12 * k) for k in range(self.paid, self.term)]
        self.premium_dates = [d for d in self.premium_dates if d > self.as_of]
        self.remaining = self.term - self.paid
        self.future_bonus = self.remaining * self.bonus_rate * self.sa
        self.maturity_value = self.sa + self.vested + self.future_bonus + self.fab
        self.paid_up_value = self.sa * self.paid / self.term + self.vested   # no further bonus, no FAB
        self.death_cover = self.sa + self.vested
        rf = ctx["risk_free"]
        yrs = lambda d: (d - self.as_of).days / 365.25
        self.years_to_maturity = yrs(self.maturity_date)
        cfs = [(0.0, -self.value_today)] + [(yrs(d), -self.premium) for d in self.premium_dates] + \
              [(self.years_to_maturity, self.maturity_value)]
        self.irr = irr(cfs)
        self.pv_maturity = self.maturity_value / (1 + rf) ** self.years_to_maturity
        self.pv_premiums = sum(self.premium / (1 + rf) ** yrs(d) for d in self.premium_dates)
        self.fair_value_keep = self.pv_maturity - self.pv_premiums
        self.pv_paid_up = self.paid_up_value / (1 + rf) ** self.years_to_maturity
        self.pv_bonus_forfeited = (self.future_bonus + self.fab) / (1 + rf) ** self.years_to_maturity
        self.exempt, self.exempt_reason = ctx["tax"].insurance_payout_exempt(self.premium, self.sa, self.issue)

    def monthly_rate(self, cma):
        return (1 + self.irr) ** (1 / 12) - 1

    def project(self, months, cma):
        """Policy 'reserve' path: SV today and each premium accumulated at the IRR,
        which by construction lands exactly on the maturity value; after
        maturity the payout is held as cash (A7 reinvests it)."""
        out = np.zeros(months + 1)
        r = self.irr
        for m in range(months + 1):
            d = add_months(self.as_of, m)
            if d >= self.maturity_date:
                out[m] = self.maturity_value
                continue
            t = m / 12
            v = self.value_today * (1 + r) ** t
            v += sum(self.premium * (1 + r) ** ((d - pd_).days / 365.25) for pd_ in self.premium_dates if pd_ <= d)
            out[m] = v
        return out

    def exit_now(self, as_of):
        short = max(0.0, self.pv_paid_up - self.value_today)
        notes = [f"Surrender value {inr(self.value_today)} vs paid-up value {inr(self.paid_up_value)} at maturity "
                 f"(PV {inr(self.pv_paid_up)} at {pct(self.ctx['risk_free'])}): shortfall {inr(short)}.",
                 f"Surrender forfeits future bonuses and FAB worth {inr(self.future_bonus + self.fab)} at maturity "
                 f"(PV {inr(self.pv_bonus_forfeited)}); that loss is in the projections, not a cash cost today.",
                 f"Proceeds tax-free: {self.exempt_reason}."]
        q = ExitQuote(gross=self.value_today, surrender_shortfall=short, proceeds=self.value_today, notes=notes)
        if not self.exempt:   # taxable policy: gain over premiums paid is slab income
            q.sales.append(Sale(f"{self.id}:surrender", as_of, self.issue, "debt_specified",
                                self.value_today, self.premium * self.paid))
        return q

    def mc_spec(self):
        months = lambda d: (d.year - self.as_of.year) * 12 + d.month - self.as_of.month
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "contract", "rate": self.irr, "ter": 0.0, "tax_kind": "exempt" if self.exempt else "interest",
                "liquid_from": "never",
                "premiums": [(months(d), self.premium) for d in self.premium_dates],
                "maturity": (months(self.maturity_date), self.maturity_value),
                "death_cover": self.death_cover}

    def describe(self):
        return {"issue": str(self.issue), "term": self.term, "premiums paid": self.paid,
                "premiums left": len(self.premium_dates), "premium": inr(self.premium),
                "maturity": f"{self.maturity_date} ({inr(self.maturity_value)})",
                "implied return (IRR) from today": pct(self.irr, 2), "death cover": inr(self.death_cover)}


class FixedRateLocked(Model):
    """EPF, PPF, NSC, SCSS, GPF: declared or fixed rates."""
    liquid_now = False

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.kind = h.product_type
        self.rate = self.params.get("rate", 0.07)
        self.tax_kind = "exempt" if self.kind in ("epf", "ppf", "gpf") else "interest"
        self.m_slab = ctx["m_slab"]
        self.maturity = as_date(self.params["maturity_date"]) if "maturity_date" in self.params else None

    def monthly_rate(self, cma):
        r = self.rate if self.tax_kind == "exempt" else self.rate * (1 - self.m_slab)
        return (1 + r) ** (1 / 12) - 1

    def project(self, months, cma):
        r = self.monthly_rate(cma)
        v = np.zeros(months + 1)
        v[0] = self.value_today
        mc = self.params.get("monthly_contribution", 0)
        ac = self.params.get("annual_contribution", 0)
        g = self.params.get("contribution_growth", 0)
        ret_m = int(round((self.ctx["retirement_age"] - self.ctx["age"]) * 12))
        for m in range(1, months + 1):
            c = 0.0
            if m <= ret_m:
                c = mc * (1 + g) ** ((m - 1) // 12) + (ac if m % 12 == 4 else 0)   # PPF paid each April
            v[m] = v[m - 1] * (1 + r) + c
        return v

    def mc_spec(self):
        months = lambda d: (d.year - self.ctx["as_of"].year) * 12 + d.month - self.ctx["as_of"].month
        lf = months(self.maturity) if self.maturity else "retirement"
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "fixed", "rate": self.rate, "ter": 0.0, "tax_kind": self.tax_kind, "liquid_from": lf,
                "monthly_contribution": self.params.get("monthly_contribution", 0),
                "annual_contribution": self.params.get("annual_contribution", 0),
                "contribution_growth": self.params.get("contribution_growth", 0)}

    def describe(self):
        return {"rate": pct(self.rate, 2), "taxed": "no" if self.tax_kind == "exempt" else "interest at slab",
                "unlocks": str(self.maturity) if self.maturity else "at retirement (assumption)"}


class PhysicalGold(Model):
    kind = "gold_physical"
    tax_kind = "gold"

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.buyback = self.params.get("buyback_deduction", 0.03)
        self.storage = self.params.get("storage_cost_annual", 0)
        self.cost = float(h.cost_basis or h.value)

    def monthly_rate(self, cma):
        return (1 + cma["gold"] - self.storage / max(self.value_today, 1)) ** (1 / 12) - 1

    def exit_now(self, as_of):
        bb = self.value_today * self.buyback
        sales = [Sale(f"{self.id}:{l.lot_id}", as_of, l.buy_date, "gold_physical", l.value * (1 - self.buyback),
                      l.cost) for l in self.h.lots]
        return ExitQuote(gross=self.value_today, buyback=bb, proceeds=self.value_today - bb, sales=sales,
                         notes=[f"Buy-back deduction {pct(self.buyback)}; storage {inr(self.storage)} a year saved after exit."])

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.cost, "driver": "gold",
                "ter": self.storage / max(self.value_today, 1), "tax_kind": "gold", "liquid_from": None,
                "exit_cost": self.buyback}

    def describe(self):
        return {"buy-back deduction": pct(self.buyback), "storage a year": inr(self.storage), "cost": inr(self.cost)}


class RealEstate(Model):
    kind = "real_estate"
    liquid_now = False
    tax_kind = "exempt"

    def monthly_rate(self, cma):
        return (1 + cma["inflation"] + cma["real_estate_real"]) ** (1 / 12) - 1

    def exit_now(self, as_of):
        return ExitQuote(gross=self.value_today, proceeds=self.value_today, notes=["Not sold in any strategy."])

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "real_estate", "ter": 0.0, "tax_kind": "exempt", "liquid_from": "never", "financial": False}

    def describe(self):
        return {"growth": "inflation + 1% real (approximate)", "liquid": "no"}


class Unlisted(Model):
    kind = "unlisted_shares"
    liquid_now = False
    tax_kind = "unlisted"

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.cost = float(h.cost_basis or h.value)

    def monthly_rate(self, cma):
        return (1 + cma["unlisted_equity"]) ** (1 / 12) - 1

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.cost,
                "driver": "unlisted", "ter": 0.0, "tax_kind": "unlisted", "liquid_from": "never"}

    def describe(self):
        return {"growth": "14% with 30% extra volatility (approximate)", "liquid": "no (locked)", "cost": inr(self.cost)}


class Cash(Model):
    kind = "cash"
    tax_kind = "interest"

    def __init__(self, h, ctx):
        super().__init__(h, ctx)
        self.rate = self.params.get("rate", 0.025)
        self.m_slab = ctx["m_slab"]

    def monthly_rate(self, cma):
        return (1 + self.rate * (1 - self.m_slab)) ** (1 / 12) - 1

    def mc_spec(self):
        return {"id": self.id, "kind": self.kind, "value": self.value_today, "cost": self.value_today,
                "driver": "fixed", "rate": self.rate, "ter": 0.0, "tax_kind": "interest", "liquid_from": None}

    def describe(self):
        return {"rate": pct(self.rate, 2)}


MODEL_FOR = {"mutual_fund": MutualFund, "fd": FixedDeposit, "endowment": Endowment, "epf": FixedRateLocked,
             "ppf": FixedRateLocked, "nsc": FixedRateLocked, "scss": FixedRateLocked, "gpf": FixedRateLocked,
             "gold_physical": PhysicalGold, "real_estate": RealEstate, "unlisted_shares": Unlisted, "cash": Cash}


def fund_spec(fund_key: str) -> dict:
    """Spec for a PI target fund (not held yet)."""
    f = FUNDS[fund_key]
    tk = {"equity": "equity", "debt_specified": "debt_slab", "debt_old": "debt_slab",
          "gold_etf": "gold", "gold_fof": "gold"}[f["tax_class"]]
    return {"id": f"pi_{fund_key}", "kind": "mutual_fund", "value": 0.0, "cost": 0.0, "driver": f["asset"],
            "ter": f["ter"], "tax_kind": tk, "fund_key": fund_key, "liquid_from": None}


# =====================================================================
def build_models(portfolio, book: TaxBook, settings: dict, regime: str) -> tuple[dict, dict]:
    persona = portfolio.persona
    base = portfolio_base_incomes(portfolio)
    m_slab = book.marginal_rate(regime, persona.age, base, "slab", persona_deductions(persona),
                                resident=persona.resident)
    ctx = {"as_of": portfolio.as_of, "tax": book, "m_slab": m_slab, "risk_free": settings["risk_free_rate"],
           "retirement_age": persona.retirement_age, "age": persona.age, "regime": regime}
    models = {h.id: MODEL_FOR[h.product_type](h, ctx) for h in portfolio.holdings}
    return models, ctx


def run(portfolio, book: TaxBook, settings: dict, run_id: str, run_dir: Path | None, regime: str):
    log = ThinkingLog("A4", "Product Modeller", run_id)
    persona = portfolio.persona
    cma = settings["cma"]
    models, ctx = build_models(portfolio, book, settings, regime)
    log.input(f"Portfolio of {len(models)} holdings ({lakh(portfolio.total_value)}) for {persona.id}; "
              f"capital market assumptions from `config/settings.yaml`; tax rules from A2.")
    log.assume(f"Deterministic projections use the long-run assumptions: equity {pct(cma['equity'])}, "
               f"debt {pct(cma['debt'])}, gold {pct(cma['gold'])}, inflation {pct(cma['inflation'])}, "
               f"before each product's own fee.", "config/settings.yaml (cma)")
    log.assume(f"Marginal slab rate for interest today: {pct(ctx['m_slab'], 1)} (from A2, regime {regime}).")
    log.assume("FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the "
               "deposit's start date is not on the sheet.")
    log.assume("EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for "
               "specific needs but are not used).")
    to60 = int(round((max(60, persona.age) - persona.age) * 12))
    to_ret = int(round(max(0, persona.retirement_age - persona.age) * 12))
    horizon = max(to60, to_ret)
    rows = []
    for hid, m in models.items():
        q = m.exit_now(portfolio.as_of)
        proj = m.project(horizon, cma)
        v60 = proj[to60] if to60 <= horizon else proj[-1]
        rows.append([hid, m.kind, inr(m.value_today), inr(q.proceeds), inr(v60),
                     "; ".join(f"{k}: {v}" for k, v in m.describe().items())])
        log.check(f"{hid}: model value today = sheet value", inr(m.h.value), inr(m.value_today),
                  abs(m.value_today - m.h.value) < 1, field=f"holdings.{hid}.value")

        if isinstance(m, Endowment):
            log.step(f"{hid}: {len(m.premium_dates)} premiums of {inr(m.premium)} still owed (next "
                     f"{m.premium_dates[0] if m.premium_dates else '-'}); maturity {m.maturity_date} pays SA "
                     f"{inr(m.sa)} + vested bonus {inr(m.vested)} + future bonus {inr(m.future_bonus)} + FAB "
                     f"{inr(m.fab)} = {inr(m.maturity_value)} (bonuses are NOT guaranteed).")
            log.step(f"{hid}: implied return of keeping the policy, from today's surrender value: "
                     f"**{pct(m.irr, 2)} a year**, tax-free ({m.exempt_reason}).")
            log.step(f"{hid}: value of keeping it at the {pct(ctx['risk_free'])} risk-free rate = PV(maturity) "
                     f"{inr(m.pv_maturity)} - PV(premiums) {inr(m.pv_premiums)} = {inr(m.fair_value_keep)}, vs "
                     f"surrender value {inr(m.value_today)}. "
                     + ("Surrendering gets MORE than the policy is worth at the risk-free rate."
                        if m.fair_value_keep < m.value_today else
                        "The policy is worth MORE than its surrender value: surrendering destroys value."))
            log.check(f"{hid}: premiums still owed are in the model", f"{m.remaining} (term - paid)",
                      len(m.premium_dates), len(m.premium_dates) == m.remaining, field=f"holdings.{hid}.params")
            exp = m.params.get("expected_irr")
            if exp is not None:
                log.check(f"{hid}: implied return reproduces the brief's {pct(exp)}", f"{pct(exp, 2)} ± 0.25%",
                          pct(m.irr, 2), abs(m.irr - exp) <= 0.0025, field=f"holdings.{hid}.params.expected_irr")
            schedule = [[str(d), inr(m.premium)] for d in m.premium_dates] + [[str(m.maturity_date) + " (maturity)",
                                                                              "+" + inr(m.maturity_value)]]
            log.section(f"{hid}: remaining cash flows", md_table(["Date", "Amount"], schedule))
        if isinstance(m, FixedDeposit):
            post = m.rate * (1 - m.m_slab)
            log.step(f"{hid}: FD {pct(m.rate)} pre-tax; interest is taxed every year at {pct(m.m_slab)}, so it grows "
                     f"at {pct(post, 2)} after tax (taxed yearly, never compounding the tax).")
            if persona.id == "p0":
                log.check("FD post-tax return (brief: 7% x 0.688)", "4.82%", pct(post, 2), abs(post - 0.0482) < 0.0002,
                          field="FD_INTEREST")
        if isinstance(m, PhysicalGold):
            log.check(f"{hid}: exit value below market value by the buy-back cost",
                      inr(m.value_today * (1 - m.buyback)), inr(q.proceeds),
                      q.proceeds < m.value_today and abs(q.proceeds - m.value_today * (1 - m.buyback)) < 1,
                      field=f"holdings.{hid}.params.buyback_deduction")
        if isinstance(m, MutualFund):
            log.step(f"{hid}: {m.fund['name']}; TER {pct(m.ter, 2)} already inside NAV; exit today: load "
                     f"{inr(q.exit_load)}, STT {inr(q.transaction)}. {q.notes[0]}")
    log.section("Models", md_table(["Holding", "Model", "Value today", "Exit proceeds today (before income tax)",
                                    f"Deterministic value at {max(60, persona.age):g}", "Parameters"], rows))

    # PI targets
    targets = sorted({t.fund_key for h in portfolio.holdings for t in h.proposal.targets}
                     | set(persona.proposed_saving_allocation) - {h.id for h in portfolio.holdings})
    trows = [[k, FUNDS[k]["name"], FUNDS[k]["plan"], pct(FUNDS[k]["ter"], 2), FUNDS[k]["asset"], FUNDS[k]["tax_class"]]
             for k in targets if k in FUNDS]
    log.section("Proposed (PI) products", md_table(["Key", "Scheme", "Plan", "TER", "Driver", "Tax class"], trows))
    log.output("Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).")
    out = {"m_slab": ctx["m_slab"], "models": {hid: {"kind": m.kind, "value_today": m.value_today,
                                                      "describe": m.describe(), "mc_spec": m.mc_spec()}
                                                for hid, m in models.items()},
           "endowments": {hid: {"irr": m.irr, "maturity_value": m.maturity_value, "maturity_date": m.maturity_date,
                                "fair_value_keep": m.fair_value_keep, "pv_paid_up": m.pv_paid_up,
                                "pv_bonus_forfeited": m.pv_bonus_forfeited, "death_cover": m.death_cover,
                                "premiums_left": len(m.premium_dates), "exempt": m.exempt}
                          for hid, m in models.items() if isinstance(m, Endowment)}}
    if run_dir is not None:
        save_json(Path(run_dir) / "a4_product_modeller.output.json", out)
    return models, ctx, out, log
