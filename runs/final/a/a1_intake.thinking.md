# A1 Intake · run `final/a` · 2026-12-14

## 1. Inputs received
- Persona file `personas\a_student_19.yaml`: A Student, 19 (19, student, ₹1.5 lakh in a regular-plan fund, no income).
- 2 holdings on the sheet; sheet total ₹1,70,000; valuation date 2026-12-13.

## 2. Assumptions made
- ci_flexi_regular: SIP of ₹2,500 on day 5 each month from 2025-07-05 to 2026-11-05 (17 instalments) plus lump sums ₹1,00,000 on 2025-06-15, adding up to the cost basis ₹1,42,500. *(set in `personas/*.yaml (sip)`)*
- ci_flexi_regular: every lot grew at one constant rate of 4.08% a year (solved so the lots add up to today's value ₹1,50,000 exactly). Real NAVs move unevenly; give real lots on the sheet to replace this. *(set in `a01_intake._solve_growth`)*

## 3. Reasoning steps
1. Validated every field with Pydantic (unknown or misspelt fields fail loudly).
2. Total value ₹1,70,000; value with a proposed switch ₹1,50,000 (88.2%).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Total value equals the sheet | ₹1,70,000 | ₹1,70,000 | PASS |
| ci_flexi_regular: lot costs = cost basis | ₹1,42,500 | ₹1,42,500 | PASS |
| ci_flexi_regular: lot values = value | ₹1,50,000 | ₹1,50,000 | PASS |
| ci_flexi_regular: every lot dated, none in the future | all ≤ 2026-12-13 | 2026-11-05 | PASS |
| ci_flexi_regular: value not negative | >= 0 | ₹1,50,000 | PASS |
| ci_savings: value not negative | >= 0 | ₹20,000 | PASS |
| Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable | locked | none | PASS |

## 5. Output summary
- `Portfolio` with 2 holdings and 18 lots -> `a1_intake.output.json`.

## 6. Warnings and open issues
- (none)

## Lots created per holding
| Holding | Lots | First lot | Last lot | Lots ≤ 1 year old | Lots before Feb 2018 | Sum of lot costs | Sum of lot values |
|---|---|---|---|---|---|---|---|
| ci_flexi_regular | 18 | 2025-06-15 | 2026-11-05 | 11 | 0 | ₹1,42,500 | ₹1,50,000 |

## Persona summary
| Field | Value |
|---|---|
| Age | 19 |
| Retirement age | 60 |
| Regime (main case) | new |
| Income | none |
| Yearly spending today | ₹1,20,000 |
| Spending need in retirement (today's ₹) | ₹6,00,000 |
| Monthly new saving | ₹2,500 |
| Ruin limit | 10% |
| Liquidity need | 1 months |
| Life cover need / existing term | ₹0 / ₹0 |

## Holdings
| Id | Holding | Type | Value | Cost | Proposal | PI targets |
|---|---|---|---|---|---|---|
| ci_flexi_regular | Flexi-cap fund, regular plan | mutual_fund | ₹1,50,000 | ₹1,42,500 | switch | uti_nifty50_direct 100% |
| ci_savings | Savings account | cash | ₹20,000 |  | retain |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Total value equals the sheet (₹70,00,000 for the reference case).
- [ ] Sum of lot costs equals the fund's cost basis (₹6,00,000).
- [ ] Every default in section 2 is one you agree with.
- [ ] EPF, PPF and the plot are marked not switchable.
