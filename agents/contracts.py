"""Typed contracts between agents (Pydantic models).

Each arrow in the data-flow diagram is one of these objects, saved as JSON.
An agent reads only its inputs, never another agent's internals, so every
agent can be tested on its own.

Input models (Persona, Holding, ...) use ``extra='forbid'`` so a typo in a
persona YAML file fails loudly instead of being silently ignored.
"""
from __future__ import annotations

import datetime as dt
from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Loose(BaseModel):
    model_config = ConfigDict(extra="allow")


# ============================================================ inputs (A1)
class Lot(Strict):
    """One purchase of fund units. Exit load and holding period are counted
    per lot, because every SIP instalment has its own purchase date (D4)."""
    lot_id: str
    buy_date: dt.date
    units: float
    cost: float                         # rupees paid for this lot
    value: float = 0.0                  # value today
    fmv_31jan2018: Optional[float] = None  # grandfathering value (lots bought before 1 Feb 2018)


class SipSpec(Strict):
    start: dt.date
    end: dt.date
    day: Optional[int] = None
    lump_sums: list[dict] = Field(default_factory=list)  # [{date, amount}]


class ProposalTarget(Strict):
    fund_key: str
    share: float = 1.0


class TermCover(Strict):
    sum_assured: float
    annual_premium: float
    to_age: int
    premium_status: str = "approximate"


class Proposal(Strict):
    """What the advisor proposes for one holding (the PI)."""
    action: Literal["switch", "surrender_and_invest", "retain"]
    targets: list[ProposalTarget] = Field(default_factory=list)
    term_cover: Optional[TermCover] = None
    note: str = ""


class Holding(Strict):
    id: str
    name: str
    product_type: Literal["mutual_fund", "endowment", "fd", "epf", "ppf", "nsc", "gpf",
                          "gold_physical", "real_estate", "unlisted_shares", "cash", "scss"]
    fund_key: Optional[str] = None
    value: float
    cost_basis: Optional[float] = None
    buy_date: Optional[dt.date] = None
    sip: Optional[SipSpec] = None
    lots: list[Lot] = Field(default_factory=list)
    locked: bool = False
    params: dict[str, Any] = Field(default_factory=dict)
    proposal: Proposal = Field(default_factory=lambda: Proposal(action="retain"))
    note: str = ""


class IncomeStream(Strict):
    """Income that arrives without selling anything: pension, family-business pay, annuity."""
    name: str
    start_age: float
    end_age: float = 200
    annual_today: float                 # in today's rupees
    indexed: bool = True                # True = rises with inflation (OPS pension has dearness relief)
    taxable_as: Literal["salary", "business", "other", "exempt"] = "salary"


class Risk(Strict):
    ruin_limit: float = 0.10
    liquidity_months: float = 6
    life_cover_need: float = 0
    existing_term_cover: float = 0
    comfort: str = "moderate"


class PensionScenario(Strict):
    """Persona B: old pension scheme (OPS) vs state NPS."""
    kind: Literal["ops", "nps"]
    label: str
    pension_real_annual: float = 0      # OPS: pension in today's rupees, inflation-indexed
    gpf_balance: float = 0              # OPS: employee contributions go to GPF instead
    gpf_monthly: float = 0
    gpf_rate: float = 0.071
    nps_balance: float = 0              # NPS: existing corpus
    nps_monthly: float = 0              # employee 10% + govt 14%
    nps_contribution_growth: float = 0.06
    nps_return: float = 0.085
    annuity_rate: float = 0.065
    note: str = ""


class Persona(Strict):
    id: str
    name: str
    short: str
    age: float
    city: str = ""
    occupation: str = ""
    employment: Literal["salaried", "government", "self_employed", "business", "retired", "student"]
    regime: Literal["new", "old"] = "new"
    compare_regimes: bool = False
    resident: bool = True
    income: dict[str, float] = Field(default_factory=dict)   # salary, business, pension, other_slab
    old_regime_deductions: dict[str, float] = Field(default_factory=dict)
    deduction_detail_80C: dict[str, float] = Field(default_factory=dict)
    expenses_annual: float
    monthly_saving: float = 0
    saving_growth: float = 0.05
    saving_start_age: Optional[float] = None
    saving_schedule: list[dict] = Field(default_factory=list)  # [{from_age, monthly}] overrides
    retirement_age: float = 60
    life_expectancy: float = 90
    retirement_spending_today: float
    income_streams: list[IncomeStream] = Field(default_factory=list)
    risk: Risk = Field(default_factory=Risk)
    ltcg_exemption_used_this_fy: float = 0
    current_saving_allocation: dict[str, float] = Field(default_factory=dict)
    proposed_saving_allocation: dict[str, float] = Field(default_factory=dict)
    direct_saving_allocation: dict[str, float] = Field(default_factory=dict)
    chunked: int = 0                    # >0: moves money only in this many tranches (persona B)
    pension_scenarios: dict[str, PensionScenario] = Field(default_factory=dict)
    pension_case: Optional[str] = None
    advisor_note: str = ""
    notes: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)


class PersonaFile(Strict):
    sheet_total: Optional[float] = None   # the total on the client's holdings sheet
    persona: Persona
    holdings: list[Holding]


class Portfolio(Loose):
    """A1's output: a validated persona plus holdings with dated lots."""
    as_of: dt.date
    persona: Persona
    holdings: list[Holding]
    total_value: float
    switchable_value: float
    defaults_applied: list[str] = Field(default_factory=list)


# ============================================================ outputs
class TaxResult(Loose):
    event_id: str
    fy: str
    classification: str
    rule_id: str
    holding_days: int
    sale_value: float
    cost: float
    gain: float
    exemption_used: float = 0
    taxable: float
    tax: float                          # incl. surcharge and cess (allocated share)


class CheckResult(Loose):
    agent: str
    check: str
    expected: Any
    got: Any
    passed: bool
    severity: str = "fail"
    field: Optional[str] = None


class AuditReport(Loose):
    passed: bool
    checks_defined: int
    checks_run: int
    failures: list[CheckResult]
    warnings: list[CheckResult]
    checks: list[CheckResult]
