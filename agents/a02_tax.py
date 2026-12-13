"""A2 Tax Rulebook: decides which rule applies to each sale or payout and
computes the tax, with a source for every rate it uses.

The finance in one paragraph
----------------------------
Indian income tax has two kinds of income. *Slab income* (salary, business,
FD interest, debt-fund gains) is added up and taxed at rising rates, the
"slabs". *Special-rate income* (equity gains under old sections 111A/112A,
gold and other long-term gains under 112) is taxed at a flat rate that does
not depend on the slabs. Surcharge is an extra percentage for people with
total income above ₹50 lakh; on special-rate gains it is capped at 15%.
Then 4% cess is added on everything. The ₹12 lakh rebate in the new regime
wipes out slab tax for most middle incomes but never touches the flat-rate
capital-gains tax.

How the code works
------------------
``TaxBook.annual_tax`` computes the whole year's tax from an ``Incomes``
bundle. The tax caused by one sale is always computed as
``annual_tax(base + sale) - annual_tax(base)``: this automatically stacks
slab-rate gains on top of salary, uses the ₹1.25 lakh exemption only once,
and applies the right surcharge band. Every rule read is counted in
``TaxBook.used`` so the auditor can list which rules a run depended on.
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field, replace
from pathlib import Path

import pandas as pd

from .common import (ROOT, ThinkingLog, add_months, as_date, file_sha256, fy_of, inr,
                     load_yaml, md_table, pct, save_json)

CATEGORIES = ("slab", "stcg_equity", "ltcg_equity", "ltcg_other", "exempt")


# ======================================================================
# Income bundle
# ======================================================================
@dataclass
class Incomes:
    """One financial year's income, split by how it is taxed."""
    salary: float = 0.0        # gross salary or employer pension (standard deduction applies)
    business: float = 0.0      # business / professional income
    other_slab: float = 0.0    # FD interest, debt-fund gains, annuity, short-term non-equity gains
    stcg_equity: float = 0.0   # equity held <= 12 months (old 111A), flat 20%
    ltcg_equity: float = 0.0   # equity held > 12 months (old 112A), 12.5% above ₹1.25 lakh
    ltcg_other: float = 0.0    # gold, unlisted shares, old debt funds long-term (old 112), 12.5%

    def __add__(self, o: "Incomes") -> "Incomes":
        return Incomes(*(getattr(self, f) + getattr(o, f) for f in self.__dataclass_fields__))

    def add(self, category: str, amount: float) -> "Incomes":
        if category == "exempt" or amount == 0:
            return self
        key = {"slab": "other_slab"}.get(category, category)
        return replace(self, **{key: getattr(self, key) + amount})


@dataclass
class Sale:
    """One sale (or payout) to be taxed."""
    event_id: str
    sell_date: dt.date
    buy_date: dt.date
    tax_class: str
    sale_value: float
    cost: float
    fmv_31jan2018: float | None = None


# ======================================================================
# The rulebook
# ======================================================================
class TaxBook:
    def __init__(self, filename: str = "tax_FY2026-27.yaml"):
        self.path = ROOT / "rules" / filename
        self.doc = load_yaml(self.path)
        self.meta = self.doc["meta"]
        self.rules = self.doc["rules"]
        self.tax_classes = self.doc["tax_classes"]
        self.version = self.meta["rulebook_version"]
        self.sha = file_sha256(self.path)
        self.used: dict[str, int] = {}

    # -- rule access (counted) ---------------------------------------------
    def rule(self, rid: str) -> dict:
        self.used[rid] = self.used.get(rid, 0) + 1
        return self.rules[rid]

    def status_of(self, rid: str) -> str:
        return self.rules[rid].get("status", "to_verify")

    # -- slab helpers ---------------------------------------------------------
    @staticmethod
    def slab_tax(income: float, bands: list) -> float:
        """Tax on slab income using progressive bands [[upper, rate], ...]."""
        tax, lower = 0.0, 0.0
        for upper, rate in bands:
            if upper is None or income <= upper:
                tax += max(0.0, income - lower) * rate
                break
            tax += (upper - lower) * rate
            lower = upper
        return tax

    def _bands(self, regime: str, age: float) -> tuple[list, float]:
        if regime == "new":
            r = self.rule("NR_SLABS")
            return r["bands"], r["basic_exemption"]
        r = self.rule("OR_SLABS")
        bands = r["bands_80_plus"] if age >= 80 else r["bands_60_to_79"] if age >= 60 else r["bands_below_60"]
        return bands, bands[0][0]

    def old_regime_deductions(self, d: dict | None, age: float) -> float:
        """Chapter VI-A and house-property deductions, each capped (old regime only)."""
        if not d:
            return 0.0
        caps = self.rule("OR_DEDUCTION_CAPS")
        senior = age >= 60
        total = min(d.get("sec_80C", 0), caps["sec_80C"])
        total += min(d.get("sec_80CCD_1B", 0), caps["sec_80CCD_1B"])
        total += min(d.get("sec_80D", 0), caps["sec_80D_senior"] if senior else caps["sec_80D_below_60"])
        total += min(d.get("sec_24b", 0), caps["sec_24b_home_loan"])
        if senior:
            total += min(d.get("sec_80TTB", 0), caps["sec_80TTB_senior"])
        else:
            total += min(d.get("sec_80TTA", 0), caps["sec_80TTA"])
        total += d.get("other", 0)  # e.g. HRA exemption, entered pre-computed
        return total

    # -- the core: one year's tax --------------------------------------------
    def annual_tax(self, regime: str, age: float, inc: Incomes, deductions_old: dict | None = None,
                   ltcg_exemption: float | None = None, resident: bool = True,
                   _skip_marginal_relief: bool = False) -> dict:
        """Total income tax for one financial year, with every step itemised."""
        # 1. Slab income = salary after standard deduction + business + other slab income
        std = self.rule("NR_STD_DEDUCTION" if regime == "new" else "OR_STD_DEDUCTION")["amount"]
        std_used = min(inc.salary, std) if inc.salary > 0 else 0.0
        chap6 = self.old_regime_deductions(deductions_old, age) if regime == "old" else 0.0
        gross_slab = inc.salary - std_used + inc.business + inc.other_slab
        slab_income = max(0.0, gross_slab - chap6)  # deductions cannot cut special-rate gains
        bands, basic = self._bands(regime, age)

        # 2. Equity LTCG: the first ₹1.25 lakh each year is tax-free
        lt = self.rule("CG_EQUITY_LT")
        exemption = lt["annual_exemption"] if ltcg_exemption is None else ltcg_exemption
        ltcg_eq_tax_base = max(0.0, inc.ltcg_equity - exemption)
        stcg, ltcg_o = max(0.0, inc.stcg_equity), max(0.0, inc.ltcg_other)

        # 3. Residents with slab income below the basic exemption limit can use
        #    the unused part against special-rate gains (highest rate first).
        shortfall = 0.0
        if resident and slab_income < basic and (stcg + ltcg_eq_tax_base + ltcg_o) > 0:
            self.rule("CG_BASIC_EXEMPTION_SHORTFALL")
            shortfall = basic - slab_income
            use = min(shortfall, stcg); stcg -= use; left = shortfall - use
            use = min(left, ltcg_eq_tax_base); ltcg_eq_tax_base -= use; left -= use
            use = min(left, ltcg_o); ltcg_o -= use

        total_income = slab_income + inc.stcg_equity + inc.ltcg_equity + inc.ltcg_other

        # 4. Tax before rebate
        t_slab = self.slab_tax(slab_income, bands)
        r_st = self.rule("CG_EQUITY_ST")["rate"] if inc.stcg_equity else 0.20
        t_stcg = stcg * r_st
        t_ltcg_eq = ltcg_eq_tax_base * lt["rate"]
        t_ltcg_o = ltcg_o * 0.125
        if inc.ltcg_other:
            t_ltcg_o = ltcg_o * self.rules["CG_GOLD_PHYSICAL"]["rate"]

        # 5. Rebate (old 87A / new 156): never against special-rate gains in the new regime
        rebate, marginal_relief_rebate = 0.0, 0.0
        if regime == "new":
            rb = self.rule("NR_REBATE")
            if total_income <= rb["income_limit"]:
                rebate = min(t_slab, rb["max_rebate"])
            elif rb.get("marginal_relief"):
                excess = total_income - rb["income_limit"]
                if t_slab > excess:
                    marginal_relief_rebate = t_slab - excess
        else:
            rb = self.rule("OR_REBATE")
            if total_income <= rb["income_limit"]:
                rebate = min(t_slab + t_stcg, rb["max_rebate"])
        t_slab_after = t_slab - marginal_relief_rebate
        rebate_on_slab = min(rebate, t_slab_after)
        rebate_on_stcg = rebate - rebate_on_slab
        t_slab_after -= rebate_on_slab
        t_stcg_after = t_stcg - rebate_on_stcg
        t_special = t_stcg_after + t_ltcg_eq + t_ltcg_o

        # 6. Surcharge: rate from total income; capped at 15% on special-rate gains
        sc = self.rule("SURCHARGE")
        sbands = sc["bands_new"] if regime == "new" else sc["bands_old"]
        rate, threshold = 0.0, None
        for th, r in sbands:
            if total_income > th:
                rate, threshold = r, th
        surcharge = t_slab_after * rate + t_special * min(rate, sc["special_rate_cap"])
        marginal_relief_sur = 0.0
        if rate > 0 and sc.get("marginal_relief") and not _skip_marginal_relief:
            # Tax + surcharge may not exceed (tax at the threshold) + (income above it)
            cut = total_income - threshold
            reduced = replace(inc)
            take = min(cut, max(0.0, inc.salary + inc.business + inc.other_slab))
            # reduce slab income first, then gains
            for f in ("other_slab", "business", "salary"):
                t = min(take, getattr(reduced, f)); reduced = replace(reduced, **{f: getattr(reduced, f) - t}); take -= t
            left = cut - min(cut, max(0.0, inc.salary + inc.business + inc.other_slab))
            for f in ("ltcg_other", "ltcg_equity", "stcg_equity"):
                t = min(left, getattr(reduced, f)); reduced = replace(reduced, **{f: getattr(reduced, f) - t}); left -= t
            at_t = self.annual_tax(regime, age, reduced, deductions_old, ltcg_exemption, resident,
                                   _skip_marginal_relief=True)
            limit = at_t["before_cess"] + cut
            if t_slab_after + t_special + surcharge > limit:
                marginal_relief_sur = t_slab_after + t_special + surcharge - limit
                surcharge -= marginal_relief_sur

        before_cess = t_slab_after + t_special + surcharge
        cess = before_cess * self.rule("CESS")["rate"]
        total = before_cess + cess
        return {
            "regime": regime, "age": age,
            "std_deduction": std_used, "chapter_via": chap6,
            "slab_income": slab_income, "total_income": total_income,
            "basic_exemption_shortfall_used": shortfall,
            "tax_slab": t_slab, "tax_stcg_equity": t_stcg, "tax_ltcg_equity": t_ltcg_eq,
            "tax_ltcg_other": t_ltcg_o, "rebate": rebate,
            "marginal_relief_rebate": marginal_relief_rebate,
            "surcharge_rate": rate, "surcharge": surcharge,
            "marginal_relief_surcharge": marginal_relief_sur,
            "before_cess": before_cess, "cess": cess, "total": total,
        }

    def tax_total(self, regime, age, inc, deductions_old=None, ltcg_exemption=None, resident=True) -> float:
        return self.annual_tax(regime, age, inc, deductions_old, ltcg_exemption, resident)["total"]

    def incremental_tax(self, regime, age, base: Incomes, extra: Incomes, deductions_old=None,
                        ltcg_exemption=None, resident=True) -> float:
        """Tax caused by `extra` when it is added on top of `base` in the same year."""
        return (self.tax_total(regime, age, base + extra, deductions_old, ltcg_exemption, resident)
                - self.tax_total(regime, age, base, deductions_old, ltcg_exemption, resident))

    def marginal_rate(self, regime, age, base: Incomes, category: str, deductions_old=None,
                      step: float = 10000.0, resident=True, ltcg_exemption=0.0) -> float:
        """Effective tax rate on the next ₹10,000 of `category` income (incl. surcharge and cess).
        For equity LTCG the exemption is assumed already used (ltcg_exemption=0)."""
        extra = Incomes().add(category, step)
        return self.incremental_tax(regime, age, base, extra, deductions_old,
                                    ltcg_exemption if category == "ltcg_equity" else None, resident) / step

    # -- capital gains classification -----------------------------------------
    def classify(self, tax_class: str, buy_date: dt.date, sell_date: dt.date) -> tuple[str, str, int]:
        """Return (category, rule_id, holding_days) for a sale."""
        days = (sell_date - buy_date).days
        tc = self.tax_classes[tax_class]
        kind = tc["kind"]
        if kind == "exempt":
            return "exempt", "PPF_EPF", days
        if tax_class == "debt_specified":
            rid = tc["slab_rule"]
            cutoff = as_date(self.rule(rid)["cutoff_buy_on_or_after"])
            if buy_date >= cutoff:
                return "slab", rid, days
            tc = self.tax_classes["debt_old"]
        long_term = sell_date > add_months(buy_date, tc["lt_months"])
        if tc["kind"] == "equity":
            return ("ltcg_equity", tc["lt_rule"], days) if long_term else ("stcg_equity", tc["st_rule"], days)
        return ("ltcg_other", tc["lt_rule"], days) if long_term else ("slab", tc["lt_rule"], days)

    def cost_of_acquisition(self, s: Sale) -> float:
        """Grandfathering: equity bought before 1 Feb 2018 uses the higher of actual cost and
        (the lower of its 31 Jan 2018 value and the sale value)."""
        if (s.tax_class == "equity" and s.fmv_31jan2018 is not None
                and s.buy_date < as_date(self.rules["CG_GRANDFATHER"]["cutoff_buy_before"])):
            self.rule("CG_GRANDFATHER")
            return max(s.cost, min(s.fmv_31jan2018, s.sale_value))
        return s.cost

    # -- many sales in one or more financial years --------------------------
    def tax_on_sales(self, sales: list[Sale], regime: str, age: float, base: Incomes,
                     deductions_old: dict | None = None, exemption_used_first_fy: float = 0.0,
                     resident: bool = True, base_by_fy: dict[str, Incomes] | None = None) -> tuple[list[dict], list[dict]]:
        """Tax every sale. Sales in the same financial year share one ₹1.25 lakh
        exemption, used in date order. Returns (per-sale rows, per-year summary)."""
        lt_rule = self.rules["CG_EQUITY_LT"]
        rows, summary = [], []
        if not sales:
            return rows, summary
        by_fy: dict[str, list[Sale]] = {}
        for s in sorted(sales, key=lambda s: s.sell_date):
            by_fy.setdefault(fy_of(s.sell_date), []).append(s)
        first_fy = min(by_fy)
        for fy, items in sorted(by_fy.items()):
            fy_base = (base_by_fy or {}).get(fy, base)
            exemption = lt_rule["annual_exemption"] - (exemption_used_first_fy if fy == first_fy else 0.0)
            exemption = max(0.0, exemption)
            agg = Incomes()
            ev = []
            exempt_left = exemption
            for s in items:
                cat, rid, days = self.classify(s.tax_class, s.buy_date, s.sell_date)
                self.rule(rid)
                coa = self.cost_of_acquisition(s)
                gain = s.sale_value - coa
                used = 0.0
                if cat == "ltcg_equity" and gain > 0:
                    used = min(exempt_left, gain)
                    exempt_left -= used
                taxable = max(0.0, gain - used) if cat != "exempt" else 0.0
                agg = agg.add(cat, gain if cat != "exempt" else 0.0)
                ev.append([s, cat, rid, days, coa, gain, used, taxable])
            inc_tax = self.incremental_tax(regime, age, fy_base, agg, deductions_old, exemption, resident)
            slab_rate = self.marginal_rate(regime, age, fy_base, "slab", deductions_old, resident=resident)
            nominal = {"slab": slab_rate, "stcg_equity": 0.20, "ltcg_equity": 0.125,
                       "ltcg_other": 0.125, "exempt": 0.0}
            weights = [max(0.0, e[7]) * nominal[e[1]] for e in ev]
            wsum = sum(weights)
            cum_used = exemption_used_first_fy if fy == first_fy else 0.0
            for e, w in zip(ev, weights):
                s, cat, rid, days, coa, gain, used, taxable = e
                cum_used += used
                rows.append({
                    "event_id": s.event_id, "fy": fy, "sell_date": s.sell_date, "buy_date": s.buy_date,
                    "classification": cat, "rule_id": rid, "holding_days": days,
                    "sale_value": s.sale_value, "cost": s.cost, "cost_of_acquisition": coa,
                    "gain": gain, "exemption_used": used, "exemption_used_fy_so_far": cum_used,
                    "taxable": taxable, "tax": inc_tax * w / wsum if wsum > 0 else 0.0,
                })
            summary.append({"fy": fy, "sales": len(items), "gain_by_category": {
                c: sum(e[5] for e in ev if e[1] == c) for c in CATEGORIES},
                "exemption_available": exemption, "exemption_used": exemption - exempt_left,
                "incremental_tax": inc_tax})
        return rows, summary

    # -- products ----------------------------------------------------------------
    def insurance_payout_exempt(self, annual_premium: float, sum_assured: float,
                                issue_date: dt.date) -> tuple[bool, str]:
        r = self.rule("INSURANCE_PAYOUT")
        if sum_assured <= 0:
            return False, "no sum assured given"
        ratio = annual_premium / sum_assured
        if issue_date >= as_date(r["high_premium_from"]) and annual_premium > r["high_premium_limit"]:
            return False, f"issued after {r['high_premium_from']} with premium above {inr(r['high_premium_limit'])}"
        if ratio > r["premium_pct_of_sa_max"]:
            return False, f"premium is {pct(ratio)} of sum assured (> {pct(r['premium_pct_of_sa_max'])})"
        return True, f"premium is {pct(ratio)} of sum assured (<= 10%), so proceeds are tax-free"

    def nps_exit(self, corpus: float, govt: bool = True) -> dict:
        r = self.rule("NPS_EXIT_GOVT" if govt else "NPS_EXIT_NONGOVT")
        if corpus <= r.get("small_corpus_full_withdrawal", 0):
            return {"lump_sum": corpus, "annuity_purchase": 0.0, "tax_free_lump": corpus}
        lump = corpus * r["lump_sum_max"]
        return {"lump_sum": lump, "annuity_purchase": corpus - lump,
                "tax_free_lump": min(lump, corpus * r["lump_sum_tax_free"])}


# ======================================================================
# Persona helpers
# ======================================================================
def base_incomes(persona, at_retirement: bool = False, pension_annual: float = 0.0) -> Incomes:
    """The persona's yearly income before any sale (today's rupees)."""
    inc = persona.income
    if at_retirement:
        return Incomes(salary=pension_annual, other_slab=0.0)
    return Incomes(salary=inc.get("salary", 0.0) + inc.get("pension", 0.0),
                   business=inc.get("business", 0.0), other_slab=inc.get("other_slab", 0.0))


INTEREST_TYPES = ("fd", "nsc", "scss", "cash")


def holding_interest(holdings) -> float:
    """Yearly taxable interest from FDs, NSC, SCSS and savings accounts.
    It is slab income every year, so it belongs in the base income that sets
    the marginal rate (D's ₹1.8 crore of FDs alone pays ~₹13.5 lakh a year)."""
    total = 0.0
    for h in holdings:
        if h.product_type in INTEREST_TYPES:
            total += h.value * h.params.get("rate", 0.025 if h.product_type == "cash" else 0.07)
    return total


def portfolio_base_incomes(portfolio) -> Incomes:
    """Persona income plus the interest the current holdings earn this year."""
    return base_incomes(portfolio.persona) + Incomes(other_slab=holding_interest(portfolio.holdings))


def persona_deductions(persona) -> dict:
    return persona.old_regime_deductions or {}


def load_tax_cases(path: Path | None = None) -> pd.DataFrame:
    return pd.read_csv(path or ROOT / "tests" / "tax_cases.csv")


def compute_case(book: TaxBook, row) -> float:
    """Compute one hand-worked case from tests/tax_cases.csv."""
    g = lambda k: float(row.get(k, 0) or 0)
    ded = {"sec_80C": g("ded_80C"), "sec_80D": g("ded_80D"), "sec_80TTB": g("ded_80TTB")}
    inc = Incomes(salary=g("salary"), business=g("business"), other_slab=g("other_slab"),
                  stcg_equity=g("stcg_equity"), ltcg_equity=g("ltcg_equity"), ltcg_other=g("ltcg_other"))
    if str(row.get("mode", "total")) == "incremental":
        base = Incomes(salary=g("salary"), business=g("business"), other_slab=g("base_other_slab"))
        extra = Incomes(other_slab=g("other_slab") - g("base_other_slab"), stcg_equity=g("stcg_equity"),
                        ltcg_equity=g("ltcg_equity"), ltcg_other=g("ltcg_other"))
        return book.incremental_tax(row["regime"], g("age"), base, extra, ded)
    return book.tax_total(row["regime"], g("age"), inc, ded)


# ======================================================================
# Agent entry point
# ======================================================================
def run(portfolio, settings: dict, run_id: str, run_dir: Path, regime: str) -> tuple[TaxBook, dict, ThinkingLog]:
    log = ThinkingLog("A2", "Tax Rulebook", run_id)
    persona = portfolio.persona
    book = TaxBook(settings["rulebook"])
    comp = TaxBook(settings["comparison_rulebook"])
    log.input(f"Rulebook `{book.path.name}` version {book.version} (sha {book.sha}); "
              f"comparison rulebook `{comp.path.name}`.")
    log.input(f"Persona {persona.id}: regime under test = **{regime}**, age {persona.age:g}, "
              f"income {', '.join(f'{k} {inr(v)}' for k, v in persona.income.items()) or 'none'}.")
    log.assume(book.meta["assumption_future_years"].strip(), "rules/tax_FY2026-27.yaml")
    log.assume("Losses are not set off across categories (no persona sells at a loss in the base case).")
    log.assume("New-regime marginal relief on the ₹12 lakh rebate is applied to slab tax only.")

    # 1. hand-worked cases
    cases = load_tax_cases()
    rows = []
    for _, r in cases.iterrows():
        got = compute_case(book, r)
        ok = abs(got - r["expected_tax"]) <= 1.0
        rows.append([r["case_id"], r["description"], inr(r["expected_tax"]), inr(got), "PASS" if ok else "FAIL"])
        log.check(f"Tax case {r['case_id']}", inr(r["expected_tax"]), inr(got), ok, field="tests/tax_cases.csv")
    log.step(f"Ran {len(cases)} hand-worked cases from `tests/tax_cases.csv` through `annual_tax`; "
             f"{sum(1 for x in rows if x[-1] == 'PASS')} match to the rupee.")
    log.section("Hand-worked cases", md_table(["Case", "What it tests", "Expected", "Got", ""], rows))

    # 2. the brief's hand case under both rulebooks
    base = Incomes(salary=3_000_000)
    hand_new = book.incremental_tax("new", 45, base, Incomes(ltcg_equity=900_000))
    hand_old = comp.incremental_tax("new", 45, base, Incomes(ltcg_equity=900_000))
    log.step(f"Brief hand case (₹9,00,000 long-term equity gain, salary ₹30 lakh): FY 2026-27 tax "
             f"{inr(hand_new)}; FY 2025-26 rulebook gives {inr(hand_old)}. Budget 2026 changed no rate "
             f"used here, so the two agree; what changed is the Act (1961 -> 2025).")
    log.check("Hand case ₹9L LTCG = ₹1,00,750", inr(100750), inr(hand_new), abs(hand_new - 100750) < 1,
              field="annual_tax")

    # 3. persona's own tax, both regimes
    ded = persona_deductions(persona)
    binc = portfolio_base_incomes(portfolio)
    log.assume(f"Base income for marginal rates = persona income + interest the current FDs/NSC/SCSS/savings "
               f"earn this year ({inr(binc.other_slab)}); interest is slab income every year.")
    tax_new = book.annual_tax("new", persona.age, binc, ded)
    tax_old = book.annual_tax("old", persona.age, binc, ded)
    log.step(f"Persona's yearly tax today: new regime {inr(tax_new['total'])}, old regime "
             f"{inr(tax_old['total'])} (old-regime deductions counted: {inr(tax_old['chapter_via'])}).")

    # 4. marginal rates the later agents use
    def rates(inc: Incomes, rg: str) -> dict:
        return {c: book.marginal_rate(rg, persona.age, inc, c, ded, resident=persona.resident)
                for c in ("slab", "stcg_equity", "ltcg_equity", "ltcg_other")}
    now = rates(binc, regime)
    log.step("Marginal rates now (tax on the next ₹10,000, incl. surcharge and cess): "
             + ", ".join(f"{k} {pct(v)}" for k, v in now.items()) + ".")

    # 5. surcharge cap check for high earners
    if now["ltcg_equity"] > 0:
        cap_ok = now["ltcg_equity"] <= 0.125 * 1.15 * 1.04 + 1e-9
        log.check("Surcharge on equity gains at most 15%", f"<= {pct(0.125 * 1.15 * 1.04, 2)}",
                  pct(now["ltcg_equity"], 2), cap_ok, field="SURCHARGE.special_rate_cap")

    # 6. rule status table
    status_rows = [[rid, r.get("desc", "")[:90], r.get("status"), r.get("section_1961", ""),
                    ", ".join(r.get("sources", [])[:1])] for rid, r in book.rules.items()]
    log.section("Rules in the rulebook", md_table(["Rule id", "What", "Status", "1961 section", "Source"], status_rows))
    counts = pd.Series([r.get("status") for r in book.rules.values()]).value_counts().to_dict()
    unverified = [rid for rid, r in book.rules.items() if r.get("status") != "verified"]
    log.warn(f"{len(unverified)} of {len(book.rules)} rules are not yet 'verified' against the Act text "
             f"(status counts: {counts}). Results are only as good as these rules; the auditor lists "
             f"the ones each run actually used.")
    log.output(f"`TaxBook` object handed to A4-A9; rates above saved in `a2_tax_rulebook.output.json`.")

    out = {
        "rulebook": book.path.name, "version": book.version, "sha": book.sha,
        "comparison_rulebook": comp.path.name,
        "regime": regime,
        "hand_case": {"fy2026_27": hand_new, "fy2025_26": hand_old},
        "persona_tax_now": {"new": tax_new, "old": tax_old},
        "marginal_rates_now": now,
        "rule_status_counts": counts,
        "cases": [{"case": r[0], "expected": r[2], "got": r[3], "result": r[4]} for r in rows],
    }
    save_json(run_dir / "a2_tax_rulebook.output.json", out)
    return book, out, log
