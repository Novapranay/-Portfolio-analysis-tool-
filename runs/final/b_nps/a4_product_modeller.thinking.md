# A4 Product Modeller · run `final/b_nps` · 2026-12-14

## 1. Inputs received
- Portfolio of 4 holdings (₹14.7 L) for b; capital market assumptions from `config/settings.yaml`; tax rules from A2.

## 2. Assumptions made
- Deterministic projections use the long-run assumptions: equity 11.5%, debt 7.2%, gold 8.0%, inflation 5.0%, before each product's own fee. *(set in `config/settings.yaml (cma)`)*
- Marginal slab rate for interest today: 0.0% (from A2, regime new).
- FD premature penalty = 1% of the deposit (about 1 point of interest on ~1 year elapsed); the deposit's start date is not on the sheet.
- EPF and PPF are locked until retirement in this model (partial withdrawals are allowed for specific needs but are not used).

## 3. Reasoning steps
1. ci_fd: FD 7.0% pre-tax; interest is taxed every year at 0.0%, so it grows at 7.00% after tax (taxed yearly, never compounding the tax).
2. ci_lic: 6 premiums of ₹25,000 still owed (next 2027-03-10); maturity 2033-03-10 pays SA ₹5,00,000 + vested bonus ₹2,52,000 + future bonus ₹1,08,000 + FAB ₹25,000 = ₹8,85,000 (bonuses are NOT guaranteed).
3. ci_lic: implied return of keeping the policy, from today's surrender value: **7.16% a year**, tax-free (premium is 5.0% of sum assured (<= 10%), so proceeds are tax-free).
4. ci_lic: value of keeping it at the 6.5% risk-free rate = PV(maturity) ₹5,97,439 - PV(premiums) ₹1,26,965 = ₹4,70,474, vs surrender value ₹4,50,000. The policy is worth MORE than its surrender value: surrendering destroys value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| ci_fd: model value today = sheet value | ₹6,00,000 | ₹6,00,000 | PASS |
| ci_nsc: model value today = sheet value | ₹2,00,000 | ₹2,00,000 | PASS |
| ci_lic: model value today = sheet value | ₹4,50,000 | ₹4,50,000 | PASS |
| ci_lic: premiums still owed are in the model | 6 (term - paid) | 6 | PASS |
| ci_savings: model value today = sheet value | ₹2,20,000 | ₹2,20,000 | PASS |

## 5. Output summary
- Product models handed to A5 (costs), A6 (back-test) and A7 (Monte Carlo).

## 6. Warnings and open issues
- (none)

## ci_lic: remaining cash flows
| Date | Amount |
|---|---|
| 2027-03-10 | ₹25,000 |
| 2028-03-10 | ₹25,000 |
| 2029-03-10 | ₹25,000 |
| 2030-03-10 | ₹25,000 |
| 2031-03-10 | ₹25,000 |
| 2032-03-10 | ₹25,000 |
| 2033-03-10 (maturity) | +₹8,85,000 |

## Models
| Holding | Model | Value today | Exit proceeds today (before income tax) | Deterministic value at 60 | Parameters |
|---|---|---|---|---|---|
| ci_fd | fd | ₹6,00,000 | ₹5,94,000 | ₹18,95,289 | rate: 7.00%; post-tax rate: 7.00%; months to maturity: 10; penalty: 1.0% |
| ci_nsc | nsc | ₹2,00,000 | ₹2,00,000 | ₹7,05,825 | rate: 7.70%; taxed: interest at slab; unlocks: 2029-03-01 |
| ci_lic | endowment | ₹4,50,000 | ₹4,50,000 | ₹8,85,000 | issue: 2013-03-10; term: 20; premiums paid: 14; premiums left: 6; premium: ₹25,000; maturity: 2033-03-10 (₹8,85,000); implied return (IRR) from today: 7.16%; death cover: ₹7,52,000 |
| ci_savings | cash | ₹2,20,000 | ₹2,20,000 | ₹3,34,756 | rate: 2.50% |

## Proposed (PI) products
| Key | Scheme | Plan | TER | Driver | Tax class |
|---|---|---|---|---|---|
| icici_baf_regular | ICICI Prudential Balanced Advantage Fund - Regular - Growth | regular | 1.45% | hybrid | equity |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Model value today equals the sheet value for each holding.
- [ ] Endowment's remaining cash flows give an implied return near 5%.
- [ ] FD post-tax return is 4.82% (7% × 0.688).
- [ ] Physical gold exit value is lower than its market value by the stated costs.
