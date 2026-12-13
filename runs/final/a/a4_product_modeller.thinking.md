# A4 Product Modeller · run `final/a` · 2026-12-14

## 1. Inputs received
- Portfolio of 2 holdings (₹1.7 L) for a; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 0.0% (from A2, regime new).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_flexi_regular: Parag Parikh Flexi Cap Fund - Regular - Growth; TER 1.33% already inside NAV; exit today: load ₹1,781, STT ₹2. 11 of 18 lots are under a year old (₹28,082): exit load and short-term tax hit these.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_flexi_regular: model value today = sheet value | ₹1,50,000 | ₹1,50,000 | PASS |
| ci_savings: model value today = sheet value | ₹20,000 | ₹20,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_flexi_regular | mutual_fund | ₹1,50,000 | ₹1,48,218 | ₹79,55,887 | fund: ppfas_flexi_regular; TER: 1.33%; asset driver: equity_active; tax class: equity; exit load: ppfas_flexi; lots: 18; cost: ₹1,42,500 |
| ci_savings | cash | ₹20,000 | ₹20,000 | ₹55,044 | rate: 2.50% |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| uti_nifty50_direct | UTI Nifty 50 Index Fund - Direct - Growth | direct | 0.20% | equity | equity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
