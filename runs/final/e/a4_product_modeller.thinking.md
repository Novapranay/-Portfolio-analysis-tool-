# A4 Product Modeller · run `final/e` · 2026-12-14

## 1. Inputs received
- Portfolio of 3 holdings (₹4.00 Cr) for e; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 35.9% (from A2, regime new).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_active_regular: ICICI Prudential Large Cap Fund (erstwhile Bluechip) - Regular - Growth; TER 1.60% already inside NAV; exit today: load ₹7,086, STT ₹150. 11 of 131 lots are under a year old (₹7,08,649): exit load and short-term tax hit these.
2. ci_liquid_regular: HDFC Liquid Fund - Regular - Growth; TER 0.30% already inside NAV; exit today: load ₹0, STT ₹0. 0 of 1 lots are under a year old (₹0): exit load and short-term tax hit these.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_active_regular: model value today = sheet value | ₹1,50,00,000 | ₹1,50,00,000 | PASS |
| ci_liquid_regular: model value today = sheet value | ₹50,00,000 | ₹50,00,000 | PASS |
| ci_unlisted: model value today = sheet value | ₹2,00,00,000 | ₹2,00,00,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_active_regular | mutual_fund | ₹1,50,00,000 | ₹1,49,92,764 | ₹9,90,93,486 | fund: icici_largecap_regular; TER: 1.60%; asset driver: equity_active; tax class: equity; exit load: one_pct_1y; lots: 131; cost: ₹80,00,000; cost for tax (grandfathered): ₹81,81,861 |
| ci_liquid_regular | mutual_fund | ₹50,00,000 | ₹50,00,000 | ₹1,58,85,073 | fund: hdfc_liquid_regular; TER: 0.30%; asset driver: liquid; tax class: debt_specified; exit load: liquid_graded; lots: 1; cost: ₹44,00,000 |
| ci_unlisted | unlisted_shares | ₹2,00,00,000 | ₹2,00,00,000 | ₹27,48,69,797 | growth: 14% with 30% extra volatility (approximate); liquid: no (locked); cost: ₹1,00,00,000 |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| hdfc_liquid_direct | HDFC Liquid Fund - Direct - Growth | direct | 0.20% | liquid | debt_specified |
| ppfas_flexi_direct | Parag Parikh Flexi Cap Fund - Direct - Growth | direct | 0.63% | equity_active | equity |
| uti_nifty50_direct | UTI Nifty 50 Index Fund - Direct - Growth | direct | 0.20% | equity | equity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
