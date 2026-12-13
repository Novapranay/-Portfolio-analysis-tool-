# A1 Intake · run `final/c` · 2026-12-14

## 1. Inputs received
- Persona file `personas\c_realestate_36.yaml`: C Real-estate entrepreneur, 36 (36, self-employed, ₹80 lakh income, big business buffer).
- 4 holdings on the sheet; sheet total ₹8,75,00,000; valuation date 2026-12-13.

## 2. Assumptions made
- ci_flexi_regular: SIP of ₹18,478 on day 10 each month from 2019-04-10 to 2026-11-10 (92 instalments) plus lump sums ₹5,00,000 on 2019-04-01, adding up to the cost basis ₹22,00,000. *(set in `personas/*.yaml (sip)`)*
- ci_flexi_regular: every lot grew at one constant rate of 12.41% a year (solved so the lots add up to today's value ₹40,00,000 exactly). Real NAVs move unevenly; give real lots on the sheet to replace this. *(set in `a01_intake._solve_growth`)*

## 3. Reasoning steps
1. Validated every field with Pydantic (unknown or misspelt fields fail loudly).
2. Total value ₹8,75,00,000; value with a proposed switch ₹1,15,00,000 (13.1%).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Total value equals the sheet | ₹8,75,00,000 | ₹8,75,00,000 | PASS |
| ci_flexi_regular: lot costs = cost basis | ₹22,00,000 | ₹22,00,000 | PASS |
| ci_flexi_regular: lot values = value | ₹40,00,000 | ₹40,00,000 | PASS |
| ci_flexi_regular: every lot dated, none in the future | all ≤ 2026-12-13 | 2026-11-10 | PASS |
| ci_flexi_regular: value not negative | >= 0 | ₹40,00,000 | PASS |
| ci_fd: value not negative | >= 0 | ₹60,00,000 | PASS |
| ci_gold_physical: lot costs = cost basis | ₹6,00,000 | ₹6,00,000 | PASS |
| ci_gold_physical: lot values = value | ₹15,00,000 | ₹15,00,000 | PASS |
| ci_gold_physical: every lot dated, none in the future | all ≤ 2026-12-13 | 2018-10-10 | PASS |
| ci_gold_physical: value not negative | >= 0 | ₹15,00,000 | PASS |
| ci_property: value not negative | >= 0 | ₹7,60,00,000 | PASS |
| Locked assets (EPF, PPF, plot, NSC, SCSS, unlisted) marked not switchable | locked | ci_property | PASS |

## 5. Output summary
- `Portfolio` with 4 holdings and 94 lots -> `a1_intake.output.json`.

## 6. Warnings and open issues
- (none)

## Lots created per holding
| Holding | Lots | First lot | Last lot | Lots ≤ 1 year old | Lots before Feb 2018 | Sum of lot costs | Sum of lot values |
|---|---|---|---|---|---|---|---|
| ci_flexi_regular | 93 | 2019-04-01 | 2026-11-10 | 11 | 0 | ₹22,00,000 | ₹40,00,000 |
| ci_gold_physical | 1 | 2018-10-10 | 2018-10-10 | 0 | 0 | ₹6,00,000 | ₹15,00,000 |

## Persona summary
| Field | Value |
|---|---|
| Age | 36 |
| Retirement age | 60 |
| Regime (main case) | new |
| Income | business ₹80,00,000 |
| Yearly spending today | ₹30,00,000 |
| Spending need in retirement (today's ₹) | ₹21,00,000 |
| Monthly new saving | ₹2,00,000 |
| Ruin limit | 10% |
| Liquidity need | 12 months |
| Life cover need / existing term | ₹3,00,00,000 / ₹3,00,00,000 |

## Holdings
| Id | Holding | Type | Value | Cost | Proposal | PI targets |
|---|---|---|---|---|---|---|
| ci_flexi_regular | Flexi-cap fund, regular plan | mutual_fund | ₹40,00,000 | ₹22,00,000 | switch | uti_nifty50_direct 100% |
| ci_fd | Bank FDs (business buffer) | fd | ₹60,00,000 |  | switch | kotak_arbitrage_direct 50%, hdfc_liquid_direct 50% |
| ci_gold_physical | Gold coins | gold_physical | ₹15,00,000 | ₹6,00,000 | switch | nippon_goldbees_etf 100% |
| ci_property | Business real estate | real_estate | ₹7,60,00,000 |  | locked |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Total value equals the sheet (₹70,00,000 for the reference case).
- [ ] Sum of lot costs equals the fund's cost basis (₹6,00,000).
- [ ] Every default in section 2 is one you agree with.
- [ ] EPF, PPF and the plot are marked not switchable.
