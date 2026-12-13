# A1 Intake · run `final/e` · 2026-12-14

## 1. Inputs received
- Persona file `personas\e_vc_40.yaml`: E VC partner, 40 (40, VC partner, ₹1.2 Cr salary, ₹2 Cr in unlisted startups).
- 3 holdings on the sheet; sheet total ₹4,00,00,000; valuation date 2026-12-13.

## 2. Assumptions made
- ci_active_regular: SIP of ₹61,069 on day 10 each month from 2016-01-10 to 2026-11-10 (131 instalments), adding up to the cost basis ₹80,00,000. *(set in `personas/*.yaml (sip)`)*
- ci_active_regular: every lot grew at one constant rate of 11.00% a year (solved so the lots add up to today's value ₹1,50,00,000 exactly). Real NAVs move unevenly; give real lots on the sheet to replace this. *(set in `a01_intake._solve_growth`)*

## 3. Reasoning steps
1. Validated every field with Pydantic (unknown or misspelt fields fail loudly).
2. Total value ₹4,00,00,000; value with a proposed switch ₹2,00,00,000 (50.0%).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Total value equals the sheet | ₹4,00,00,000 | ₹4,00,00,000 | PASS |
| ci_active_regular: lot costs = cost basis | ₹80,00,000 | ₹80,00,000 | PASS |
| ci_active_regular: lot values = value | ₹1,50,00,000 | ₹1,50,00,000 | PASS |
| ci_active_regular: every lot dated, none in the future | all ≤ 2026-12-13 | 2026-11-10 | PASS |
| ci_active_regular: value not negative | >= 0 | ₹1,50,00,000 | PASS |
| ci_liquid_regular: lot costs = cost basis | ₹44,00,000 | ₹44,00,000 | PASS |
| ci_liquid_regular: lot values = value | ₹50,00,000 | ₹50,00,000 | PASS |
| ci_liquid_regular: every lot dated, none in the future | all ≤ 2026-12-13 | 2023-06-01 | PASS |
| ci_liquid_regular: value not negative | >= 0 | ₹50,00,000 | PASS |
| ci_unlisted: lot costs = cost basis | ₹1,00,00,000 | ₹1,00,00,000 | PASS |
| ci_unlisted: lot values = value | ₹2,00,00,000 | ₹2,00,00,000 | PASS |
| ci_unlisted: every lot dated, none in the future | all ≤ 2026-12-13 | 2021-06-01 | PASS |
| ci_unlisted: value not negative | >= 0 | ₹2,00,00,000 | PASS |
| Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable | locked | ci_unlisted | PASS |

## 5. Output summary
- `Portfolio` with 3 holdings and 133 lots -> `a1_intake.output.json`.

## 6. Warnings and open issues
- (none)

## Lots created per holding
| Holding | Lots | First lot | Last lot | Lots ≤ 1 year old | Lots before Feb 2018 | Sum of lot costs | Sum of lot values |
|---|---|---|---|---|---|---|---|
| ci_active_regular | 131 | 2016-01-10 | 2026-11-10 | 11 | 25 | ₹80,00,000 | ₹1,50,00,000 |
| ci_liquid_regular | 1 | 2023-06-01 | 2023-06-01 | 0 | 0 | ₹44,00,000 | ₹50,00,000 |
| ci_unlisted | 1 | 2021-06-01 | 2021-06-01 | 0 | 0 | ₹1,00,00,000 | ₹2,00,00,000 |

## Persona summary
| Field | Value |
|---|---|
| Age | 40 |
| Retirement age | 55 |
| Regime (main case) | new |
| Income | salary ₹1,20,00,000 |
| Yearly spending today | ₹36,00,000 |
| Spending need in retirement (today's ₹) | ₹25,00,000 |
| Monthly new saving | ₹3,50,000 |
| Ruin limit | 10% |
| Liquidity need | 6 months |
| Life cover need / existing term | ₹5,00,00,000 / ₹5,00,00,000 |

## Holdings
| Id | Holding | Type | Value | Cost | Proposal | PI targets |
|---|---|---|---|---|---|---|
| ci_active_regular | Active large-cap funds via private bank (regular) | mutual_fund | ₹1,50,00,000 | ₹80,00,000 | switch | uti_nifty50_direct 60%, ppfas_flexi_direct 40% |
| ci_liquid_regular | Liquid fund, regular plan | mutual_fund | ₹50,00,000 | ₹44,00,000 | switch | hdfc_liquid_direct 100% |
| ci_unlisted | Unlisted startup stakes | unlisted_shares | ₹2,00,00,000 | ₹1,00,00,000 | locked |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Total value equals the sheet (₹70,00,000 for the reference case).
- [ ] Sum of lot costs equals the fund's cost basis (₹6,00,000).
- [ ] Every default in section 2 is one you agree with.
- [ ] EPF, PPF and the plot are marked not switchable.
