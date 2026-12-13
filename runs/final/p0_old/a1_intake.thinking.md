# A1 Intake · run `final/p0_old` · 2026-12-14

## 1. Inputs received
- Persona file `personas\p0_pune_45.yaml`: P0 Reference investor (the brief) (45, Pune, salaried, 30% slab, ₹70 lakh, retires at 60).
- 7 holdings on the sheet; sheet total ₹70,00,000; valuation date 2026-12-13.

## 2. Assumptions made
- ci_active_largecap: SIP of ₹4,167 on day 10 each month from 2014-12-10 to 2026-11-10 (144 instalments), adding up to the cost basis ₹6,00,000. *(set in `personas/*.yaml (sip)`)*
- ci_active_largecap: every lot grew at one constant rate of 14.34% a year (solved so the lots add up to today's value ₹15,00,000 exactly). Real NAVs move unevenly; give real lots on the sheet to replace this. *(set in `a01_intake._solve_growth`)*

## 3. Reasoning steps
1. Validated every field with Pydantic (unknown or misspelt fields fail loudly).
2. Total value ₹70,00,000; value with a proposed switch ₹40,00,000 (57.1%).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Total value equals the sheet | ₹70,00,000 | ₹70,00,000 | PASS |
| ci_active_largecap: lot costs = cost basis | ₹6,00,000 | ₹6,00,000 | PASS |
| ci_active_largecap: lot values = value | ₹15,00,000 | ₹15,00,000 | PASS |
| ci_active_largecap: every lot dated, none in the future | all ≤ 2026-12-13 | 2026-11-10 | PASS |
| ci_active_largecap: value not negative | >= 0 | ₹15,00,000 | PASS |
| ci_endowment: value not negative | >= 0 | ₹10,00,000 | PASS |
| ci_fd: value not negative | >= 0 | ₹10,00,000 | PASS |
| ci_epf: value not negative | >= 0 | ₹14,00,000 | PASS |
| ci_ppf: value not negative | >= 0 | ₹6,00,000 | PASS |
| ci_gold_physical: lot costs = cost basis | ₹1,50,000 | ₹1,50,000 | PASS |
| ci_gold_physical: lot values = value | ₹5,00,000 | ₹5,00,000 | PASS |
| ci_gold_physical: every lot dated, none in the future | all ≤ 2026-12-13 | 2019-10-15 | PASS |
| ci_gold_physical: value not negative | >= 0 | ₹5,00,000 | PASS |
| ci_plot: value not negative | >= 0 | ₹10,00,000 | PASS |
| Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable | locked | ci_epf, ci_ppf, ci_plot | PASS |

## 5. Output summary
- `Portfolio` with 7 holdings and 145 lots -> `a1_intake.output.json`.

## 6. Warnings and open issues
- (none)

## Lots created per holding
| Holding | Lots | First lot | Last lot | Lots ≤ 1 year old | Lots before Feb 2018 | Sum of lot costs | Sum of lot values |
|---|---|---|---|---|---|---|---|
| ci_active_largecap | 144 | 2014-12-10 | 2026-11-10 | 11 | 38 | ₹6,00,000 | ₹15,00,000 |
| ci_gold_physical | 1 | 2019-10-15 | 2019-10-15 | 0 | 0 | ₹1,50,000 | ₹5,00,000 |

## Persona summary
| Field | Value |
|---|---|
| Age | 45 |
| Retirement age | 60 |
| Regime (main case) | new |
| Income | salary ₹30,00,000 |
| Yearly spending today | ₹12,00,000 |
| Spending need in retirement (today's ₹) | ₹8,40,000 |
| Monthly new saving | ₹40,000 |
| Ruin limit | 10% |
| Liquidity need | 6 months |
| Life cover need / existing term | ₹1,00,00,000 / ₹75,00,000 |

## Holdings
| Id | Holding | Type | Value | Cost | Proposal | PI targets |
|---|---|---|---|---|---|---|
| ci_active_largecap | Active large-cap fund, regular plan | mutual_fund | ₹15,00,000 | ₹6,00,000 | switch | uti_nifty50_direct 100% |
| ci_endowment | Endowment insurance policy (20-year, 8 premiums paid) | endowment | ₹10,00,000 |  | surrender_and_invest | icici_baf_direct 100% |
| ci_fd | Bank fixed deposits | fd | ₹10,00,000 |  | switch | hdfc_liquid_direct 30%, bharat_bond_2030_direct 70% |
| ci_epf | EPF | epf | ₹14,00,000 |  | locked |  |
| ci_ppf | PPF | ppf | ₹6,00,000 |  | locked |  |
| ci_gold_physical | Physical gold (coins) | gold_physical | ₹5,00,000 | ₹1,50,000 | switch | nippon_goldbees_etf 100% |
| ci_plot | Real estate (plot) | real_estate | ₹10,00,000 |  | locked |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Total value equals the sheet (₹70,00,000 for the reference case).
- [ ] Sum of lot costs equals the fund's cost basis (₹6,00,000).
- [ ] Every default in section 2 is one you agree with.
- [ ] EPF, PPF and the plot are marked not switchable.
