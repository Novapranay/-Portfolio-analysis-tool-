# A1 Intake · run `final/d` · 2026-12-14

## 1. Inputs received
- Persona file `personas\d_retired_60.yaml`: D Retired entrepreneur, 60 (60, retired, family-business pay, FD-heavy, withdrawals start now).
- 6 holdings on the sheet; sheet total ₹5,79,50,000; valuation date 2026-12-13.

## 2. Assumptions made
- ci_equity_regular: SIP of ₹17,857 on day 5 each month from 2012-04-05 to 2019-03-05 (84 instalments), adding up to the cost basis ₹15,00,000. *(set in `personas/*.yaml (sip)`)*
- ci_equity_regular: every lot grew at one constant rate of 8.98% a year (solved so the lots add up to today's value ₹40,00,000 exactly). Real NAVs move unevenly; give real lots on the sheet to replace this. *(set in `a01_intake._solve_growth`)*

## 3. Reasoning steps
1. Validated every field with Pydantic (unknown or misspelt fields fail loudly).
2. Total value ₹5,79,50,000; value with a proposed switch ₹2,49,50,000 (43.1%).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Total value equals the sheet | ₹5,79,50,000 | ₹5,79,50,000 | PASS |
| ci_fd: value not negative | >= 0 | ₹1,80,00,000 | PASS |
| ci_lic: value not negative | >= 0 | ₹19,50,000 | PASS |
| ci_equity_regular: lot costs = cost basis | ₹15,00,000 | ₹15,00,000 | PASS |
| ci_equity_regular: lot values = value | ₹40,00,000 | ₹40,00,000 | PASS |
| ci_equity_regular: every lot dated, none in the future | all ≤ 2026-12-13 | 2019-03-05 | PASS |
| ci_equity_regular: value not negative | >= 0 | ₹40,00,000 | PASS |
| ci_gold_physical: lot costs = cost basis | ₹3,00,000 | ₹3,00,000 | PASS |
| ci_gold_physical: lot values = value | ₹10,00,000 | ₹10,00,000 | PASS |
| ci_gold_physical: every lot dated, none in the future | all ≤ 2026-12-13 | 2015-05-01 | PASS |
| ci_gold_physical: value not negative | >= 0 | ₹10,00,000 | PASS |
| ci_scss: value not negative | >= 0 | ₹30,00,000 | PASS |
| ci_house: value not negative | >= 0 | ₹3,00,00,000 | PASS |
| Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable | locked | ci_scss, ci_house | PASS |

## 5. Output summary
- `Portfolio` with 6 holdings and 85 lots -> `a1_intake.output.json`.

## 6. Warnings and open issues
- (none)

## Lots created per holding
| Holding | Lots | First lot | Last lot | Lots ≤ 1 year old | Lots before Feb 2018 | Sum of lot costs | Sum of lot values |
|---|---|---|---|---|---|---|---|
| ci_equity_regular | 84 | 2012-04-05 | 2019-03-05 | 0 | 70 | ₹15,00,000 | ₹40,00,000 |
| ci_gold_physical | 1 | 2015-05-01 | 2015-05-01 | 0 | 1 | ₹3,00,000 | ₹10,00,000 |

## Persona summary
| Field | Value |
|---|---|
| Age | 60 |
| Retirement age | 60 |
| Regime (main case) | new |
| Income | salary ₹12,00,000 |
| Yearly spending today | ₹18,00,000 |
| Spending need in retirement (today's ₹) | ₹18,00,000 |
| Monthly new saving | ₹0 |
| Ruin limit | 5% |
| Liquidity need | 12 months |
| Life cover need / existing term | ₹0 / ₹0 |

## Holdings
| Id | Holding | Type | Value | Cost | Proposal | PI targets |
|---|---|---|---|---|---|---|
| ci_fd | Senior-citizen bank FDs | fd | ₹1,80,00,000 |  | switch | icici_baf_regular 100% |
| ci_lic | LIC endowment maturing Dec 2027 | endowment | ₹19,50,000 |  | surrender_and_invest | icici_baf_regular 100% |
| ci_equity_regular | Large-cap fund, regular plan (SIPs 2012-2019) | mutual_fund | ₹40,00,000 | ₹15,00,000 | switch | icici_baf_regular 100% |
| ci_gold_physical | Gold coins | gold_physical | ₹10,00,000 | ₹3,00,000 | switch | nippon_goldbees_etf 100% |
| ci_scss | Senior Citizens' Savings Scheme | scss | ₹30,00,000 |  | locked |  |
| ci_house | Own house | real_estate | ₹3,00,00,000 |  | locked |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Total value equals the sheet (₹70,00,000 for the reference case).
- [ ] Sum of lot costs equals the fund's cost basis (₹6,00,000).
- [ ] Every default in section 2 is one you agree with.
- [ ] EPF, PPF and the plot are marked not switchable.
