# A4 Product Modeller · run `final/p0_old` · 2026-12-14

## 1. Inputs received
- Portfolio of 7 holdings (₹70.0 L) for p0; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 31.2% (from A2, regime old).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_active_largecap: ICICI Prudential Large Cap Fund (erstwhile Bluechip) - Regular - Growth; TER 1.60% already inside NAV; exit today: load ₹491, STT ₹15. 11 of 144 lots are under a year old (₹49,096): exit load and short-term tax hit these.
2. ci_endowment: 12 premiums of ₹1,35,000 still owed (next 2027-01-20); maturity 2039-01-20 pays SA ₹20,00,000 + vested bonus ₹7,20,000 + future bonus ₹10,80,000 + FAB ₹2,50,000 = ₹40,50,000 (bonuses are NOT guaranteed).
3. ci_endowment: implied return of keeping the policy, from today's surrender value: **4.97% a year**, tax-free (premium is 6.8% of sum assured (<= 10%), so proceeds are tax-free).
4. ci_endowment: value of keeping it at the 6.5% risk-free rate = PV(maturity) ₹18,89,793 - PV(premiums) ₹11,65,338 = ₹7,24,456, vs surrender value ₹10,00,000. Surrendering gets MORE than the policy is worth at the risk-free rate.
5. ci_fd: FD 7.0% pre-tax; interest is taxed every year at 31.2%, so it grows at 4.82% after tax (taxed yearly, never compounding the tax).

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_active_largecap: model value today = sheet value | ₹15,00,000 | ₹15,00,000 | PASS |
| ci_endowment: model value today = sheet value | ₹10,00,000 | ₹10,00,000 | PASS |
| ci_endowment: premiums still owed are in the model | 12 (term - paid) | 12 | PASS |
| ci_endowment: implied return reproduces the brief's 5.0% | 5.00% ± 0.25% | 4.97% | PASS |
| ci_fd: model value today = sheet value | ₹10,00,000 | ₹10,00,000 | PASS |
| FD post-tax return (brief: 7% x 0.688) | 4.82% | 4.82% | PASS |
| ci_epf: model value today = sheet value | ₹14,00,000 | ₹14,00,000 | PASS |
| ci_ppf: model value today = sheet value | ₹6,00,000 | ₹6,00,000 | PASS |
| ci_gold_physical: model value today = sheet value | ₹5,00,000 | ₹5,00,000 | PASS |
| ci_gold_physical: exit value below market value by the buy-back cost | ₹4,85,000 | ₹4,85,000 | PASS |
| ci_plot: model value today = sheet value | ₹10,00,000 | ₹10,00,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## ci_endowment: remaining cash flows
| Date | Amount |
|---|---|
| 2027-01-20 | ₹1,35,000 |
| 2028-01-20 | ₹1,35,000 |
| 2029-01-20 | ₹1,35,000 |
| 2030-01-20 | ₹1,35,000 |
| 2031-01-20 | ₹1,35,000 |
| 2032-01-20 | ₹1,35,000 |
| 2033-01-20 | ₹1,35,000 |
| 2034-01-20 | ₹1,35,000 |
| 2035-01-20 | ₹1,35,000 |
| 2036-01-20 | ₹1,35,000 |
| 2037-01-20 | ₹1,35,000 |
| 2038-01-20 | ₹1,35,000 |
| 2039-01-20 (maturity) | +₹40,50,000 |

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_active_largecap | mutual_fund | ₹15,00,000 | ₹14,99,494 | ₹61,80,970 | fund: icici_largecap_regular; TER: 1.60%; asset driver: equity_active; tax class: equity; exit load: one_pct_1y; lots: 144; cost: ₹6,00,000; cost for tax (grandfathered): ₹6,39,375 |
| ci_endowment | endowment | ₹10,00,000 | ₹10,00,000 | ₹40,50,000 | issue: 2019-01-20; term: 20; premiums paid: 8; premiums left: 12; premium: ₹1,35,000; maturity: 2039-01-20 (₹40,50,000); implied return (IRR) from today: 4.97%; death cover: ₹27,20,000 |
| ci_fd | fd | ₹10,00,000 | ₹9,90,000 | ₹20,24,947 | rate: 7.00%; post-tax rate: 4.82%; months to maturity: 7; penalty: 1.0% |
| ci_epf | epf | ₹14,00,000 | ₹14,00,000 | ₹1,56,75,639 | rate: 8.25%; taxed: no; unlocks: at retirement (assumption) |
| ci_ppf | ppf | ₹6,00,000 | ₹6,00,000 | ₹30,04,194 | rate: 7.10%; taxed: no; unlocks: at retirement (assumption) |
| ci_gold_physical | gold_physical | ₹5,00,000 | ₹4,85,000 | ₹14,58,929 | buy-back deduction: 3.0%; storage a year: ₹3,000; cost: ₹1,50,000 |
| ci_plot | real_estate | ₹10,00,000 | ₹10,00,000 | ₹23,96,558 | growth: inflation + 1% real (approximate); liquid: no |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| bharat_bond_2030_direct | Bharat Bond FOF - April 2030 - Direct - Growth | direct | 0.06% | debt | debt_specified |
| hdfc_liquid_direct | HDFC Liquid Fund - Direct - Growth | direct | 0.20% | liquid | debt_specified |
| icici_baf_direct | ICICI Prudential Balanced Advantage Fund - Direct - Growth | direct | 0.85% | hybrid | equity |
| nippon_goldbees_etf | Nippon India ETF Gold BeES | direct | 0.80% | gold | gold_etf |
| uti_nifty50_direct | UTI Nifty 50 Index Fund - Direct - Growth | direct | 0.20% | equity | equity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
