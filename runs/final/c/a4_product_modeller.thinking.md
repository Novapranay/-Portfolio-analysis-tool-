# A4 Product Modeller · run `final/c` · 2026-12-14

## 1. Inputs received
- Portfolio of 4 holdings (₹8.75 Cr) for c; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 34.3% (from A2, regime new).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_flexi_regular: Parag Parikh Flexi Cap Fund - Regular - Growth; TER 1.33% already inside NAV; exit today: load ₹6,950, STT ₹40. 11 of 93 lots are under a year old (₹2,15,825): exit load and short-term tax hit these.
2. ci_fd: FD 7.2% pre-tax; interest is taxed every year at 34.3%, so it grows at 4.76% after tax (taxed yearly, never compounding the tax).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_flexi_regular: model value today = sheet value | ₹40,00,000 | ₹40,00,000 | PASS |
| ci_fd: model value today = sheet value | ₹60,00,000 | ₹60,00,000 | PASS |
| ci_gold_physical: model value today = sheet value | ₹15,00,000 | ₹15,00,000 | PASS |
| ci_gold_physical: exit value below market value by the buy-back cost | ₹14,55,000 | ₹14,55,000 | PASS |
| ci_property: model value today = sheet value | ₹7,60,00,000 | ₹7,60,00,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_flexi_regular | mutual_fund | ₹40,00,000 | ₹39,93,010 | ₹4,08,86,542 | fund: ppfas_flexi_regular; TER: 1.33%; asset driver: equity_active; tax class: equity; exit load: ppfas_flexi; lots: 93; cost: ₹22,00,000 |
| ci_fd | fd | ₹60,00,000 | ₹59,40,000 | ₹1,83,24,076 | rate: 7.25%; post-tax rate: 4.76%; months to maturity: 4; penalty: 1.0% |
| ci_gold_physical | gold_physical | ₹15,00,000 | ₹14,55,000 | ₹87,01,333 | buy-back deduction: 3.0%; storage a year: ₹6,000; cost: ₹6,00,000 |
| ci_property | real_estate | ₹7,60,00,000 | ₹7,60,00,000 | ₹30,77,19,033 | growth: inflation + 1% real (approximate); liquid: no |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| hdfc_liquid_direct | HDFC Liquid Fund - Direct - Growth | direct | 0.20% | liquid | debt_specified |
| kotak_arbitrage_direct | Kotak Arbitrage Fund - Direct - Growth | direct | 0.43% | arbitrage | equity |
| nippon_goldbees_etf | Nippon India ETF Gold BeES | direct | 0.80% | gold | gold_etf |
| uti_nifty50_direct | UTI Nifty 50 Index Fund - Direct - Growth | direct | 0.20% | equity | equity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
