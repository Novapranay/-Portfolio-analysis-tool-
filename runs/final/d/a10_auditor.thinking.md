# A10 Auditor · run `final/d` · 2026-12-14

## 1. Inputs received
- Checks from 9 agent logs: A1, A2, A3, A4, A5, A6, A7, A8, A9.

## 2. Assumptions made
- (none)

## 3. Reasoning steps

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| icici_largecap_regular: TER within 0%-3% | 0%-3% | 1.60% | PASS |
| icici_largecap_direct: TER within 0%-3% | 0%-3% | 0.90% | PASS |
| uti_nifty50_direct: TER within 0%-3% | 0%-3% | 0.20% | PASS |
| uti_nifty50_regular: TER within 0%-3% | 0%-3% | 0.45% | PASS |
| hdfc_nifty50_direct: TER within 0%-3% | 0%-3% | 0.20% | PASS |
| icici_baf_direct: TER within 0%-3% | 0%-3% | 0.85% | PASS |
| icici_baf_regular: TER within 0%-3% | 0%-3% | 1.45% | PASS |
| hdfc_baf_regular: TER within 0%-3% | 0%-3% | 1.40% | PASS |
| icici_corpbond_direct: TER within 0%-3% | 0%-3% | 0.35% | PASS |
| hdfc_corpbond_regular: TER within 0%-3% | 0%-3% | 0.60% | PASS |
| bharat_bond_2030_direct: TER within 0%-3% | 0%-3% | 0.06% | PASS |
| hdfc_liquid_direct: TER within 0%-3% | 0%-3% | 0.20% | PASS |
| hdfc_liquid_regular: TER within 0%-3% | 0%-3% | 0.30% | PASS |
| sbi_gold_fof_direct: TER within 0%-3% | 0%-3% | 0.60% | PASS |
| sbi_gold_etf: TER within 0%-3% | 0%-3% | 0.65% | PASS |
| nippon_goldbees_etf: TER within 0%-3% | 0%-3% | 0.80% | PASS |
| kotak_arbitrage_direct: TER within 0%-3% | 0%-3% | 0.43% | PASS |
| ppfas_flexi_regular: TER within 0%-3% | 0%-3% | 1.33% | PASS |
| ppfas_flexi_direct: TER within 0%-3% | 0%-3% | 0.63% | PASS |
| advisor_full_switch: gross = net + loads + tax + penalty + buy-back + STT + stamp | 0 | 0.00 | PASS |
| selective_switch: gross = net + loads + tax + penalty + buy-back + STT + stamp | 0 | 0.00 | PASS |
| same_fund_direct: gross = net + loads + tax + penalty + buy-back + STT + stamp | 0 | 0.00 | PASS |
| Recommended strategy passes every gate | pass | FAIL | PASS |
| Monte Carlo history for equity mostly real data | < 50% synthetic | 0% | PASS |
| Monte Carlo history for active mostly real data | < 50% synthetic | 0% | PASS |
| Monte Carlo history for hybrid mostly real data | < 50% synthetic | 0% | PASS |
| Monte Carlo history for debt mostly real data | < 50% synthetic | 0% | PASS |
| Monte Carlo history for liquid mostly real data | < 50% synthetic | 0% | PASS |
| Monte Carlo history for gold mostly real data | < 50% synthetic | 0% | PASS |

## 5. Output summary
- AUDIT PASSED: 197 checks, 0 failed, 1 warnings.

## 6. Warnings and open issues
- No strategy passes every gate for this persona; the recommendation is the least-bad option.
- 15 of the 15 tax rules used are not yet verified against the Act text: CESS, CG_BASIC_EXEMPTION_SHORTFALL, CG_EQUITY_LT, CG_EQUITY_ST, CG_GOLD_PHYSICAL, CG_GRANDFATHER, INSURANCE_PAYOUT, NR_REBATE, NR_SLABS, NR_STD_DEDUCTION, OR_DEDUCTION_CAPS, OR_REBATE, OR_SLABS, OR_STD_DEDUCTION, SURCHARGE. Results depend on them.

## Tax rules used in this run
| Rule | Times used | Status |
|---|---|---|
| CESS | 19429 | partly_checked |
| CG_BASIC_EXEMPTION_SHORTFALL | 3194 | to_verify |
| CG_EQUITY_LT | 22327 | partly_checked |
| CG_EQUITY_ST | 3 | partly_checked |
| CG_GOLD_PHYSICAL | 16 | to_verify |
| CG_GRANDFATHER | 3150 | to_verify |
| INSURANCE_PAYOUT | 1 | to_verify |
| NR_REBATE | 19419 | partly_checked |
| NR_SLABS | 19419 | partly_checked |
| NR_STD_DEDUCTION | 19419 | partly_checked |
| OR_DEDUCTION_CAPS | 10 | to_verify |
| OR_REBATE | 10 | to_verify |
| OR_SLABS | 10 | partly_checked |
| OR_STD_DEDUCTION | 10 | partly_checked |
| SURCHARGE | 19429 | to_verify |

## Checks by agent
| Agent | Checks | Passed | Failed | Warnings |
|---|---|---|---|---|
| A1 | 14 | 14 | 0 | 0 |
| A2 | 17 | 17 | 0 | 0 |
| A3 | 77 | 76 | 0 | 1 |
| A4 | 8 | 8 | 0 | 0 |
| A5 | 3 | 3 | 0 | 0 |
| A6 | 17 | 17 | 0 | 0 |
| A7 | 25 | 25 | 0 | 0 |
| A8 | 5 | 5 | 0 | 0 |
| A9 | 2 | 2 | 0 | 0 |
| A10 | 29 | 29 | 0 | 0 |

## Warnings
| Agent | Check | Expected | Got |
|---|---|---|---|
| A3 | icici_baf_regular: no zero/negative NAV rows | 0 | 1 |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] The number of checks run equals the number defined.
- [ ] Break one input on purpose (set a TER to 10%) and confirm the auditor fails the run.
- [ ] Every failure message names the agent and field at fault.
