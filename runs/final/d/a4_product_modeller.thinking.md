# A4 Product Modeller · run `final/d` · 2026-12-14

## 1. Inputs received
- Portfolio of 6 holdings (₹5.79 Cr) for d; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 31.2% (from A2, regime new).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_fd: FD 7.5% pre-tax; interest is taxed every year at 31.2%, so it grows at 5.16% after tax (taxed yearly, never compounding the tax).
2. ci_lic: 1 premiums of ₹1,00,000 still owed (next 2026-12-20); maturity 2027-12-20 pays SA ₹12,00,000 + vested bonus ₹10,26,000 + future bonus ₹54,000 + FAB ₹1,50,000 = ₹24,30,000 (bonuses are NOT guaranteed).
3. ci_lic: implied return of keeping the policy, from today's surrender value: **18.19% a year**, tax-free (premium is 8.3% of sum assured (<= 10%), so proceeds are tax-free).
4. ci_lic: value of keeping it at the 6.5% risk-free rate = PV(maturity) ₹22,79,036 - PV(premiums) ₹99,879 = ₹21,79,157, vs surrender value ₹19,50,000. The policy is worth MORE than its surrender value: surrendering destroys value.
5. ci_equity_regular: ICICI Prudential Large Cap Fund (erstwhile Bluechip) - Regular - Growth; TER 1.60% already inside NAV; exit today: load ₹0, STT ₹40. 0 of 84 lots are under a year old (₹0): exit load and short-term tax hit these.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_fd: model value today = sheet value | ₹1,80,00,000 | ₹1,80,00,000 | PASS |
| ci_lic: model value today = sheet value | ₹19,50,000 | ₹19,50,000 | PASS |
| ci_lic: premiums still owed are in the model | 1 (term - paid) | 1 | PASS |
| ci_equity_regular: model value today = sheet value | ₹40,00,000 | ₹40,00,000 | PASS |
| ci_gold_physical: model value today = sheet value | ₹10,00,000 | ₹10,00,000 | PASS |
| ci_gold_physical: exit value below market value by the buy-back cost | ₹9,70,000 | ₹9,70,000 | PASS |
| ci_scss: model value today = sheet value | ₹30,00,000 | ₹30,00,000 | PASS |
| ci_house: model value today = sheet value | ₹3,00,00,000 | ₹3,00,00,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## ci_lic: remaining cash flows
| Date | Amount |
|---|---|
| 2026-12-20 | ₹1,00,000 |
| 2027-12-20 (maturity) | +₹24,30,000 |

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_fd | fd | ₹1,80,00,000 | ₹1,78,20,000 | ₹1,80,00,000 | rate: 7.50%; post-tax rate: 5.16%; months to maturity: 6; penalty: 1.0% |
| ci_lic | endowment | ₹19,50,000 | ₹19,50,000 | ₹19,50,000 | issue: 2007-12-20; term: 20; premiums paid: 19; premiums left: 1; premium: ₹1,00,000; maturity: 2027-12-20 (₹24,30,000); implied return (IRR) from today: 18.19%; death cover: ₹22,26,000 |
| ci_equity_regular | mutual_fund | ₹40,00,000 | ₹39,99,960 | ₹40,00,000 | fund: icici_largecap_regular; TER: 1.60%; asset driver: equity_active; tax class: equity; exit load: one_pct_1y; lots: 84; cost: ₹15,00,000; cost for tax (grandfathered): ₹18,77,671 |
| ci_gold_physical | gold_physical | ₹10,00,000 | ₹9,70,000 | ₹10,00,000 | buy-back deduction: 3.0%; storage a year: ₹5,000; cost: ₹3,00,000 |
| ci_scss | scss | ₹30,00,000 | ₹30,00,000 | ₹30,00,000 | rate: 8.20%; taxed: interest at slab; unlocks: 2031-06-01 |
| ci_house | real_estate | ₹3,00,00,000 | ₹3,00,00,000 | ₹3,00,00,000 | growth: inflation + 1% real (approximate); liquid: no |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| icici_baf_regular | ICICI Prudential Balanced Advantage Fund - Regular - Growth | regular | 1.45% | hybrid | equity |
| nippon_goldbees_etf | Nippon India ETF Gold BeES | direct | 0.80% | gold | gold_etf |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
