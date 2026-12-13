# A9 Recommender · run `final/p0` · 2026-12-14

## 1. Inputs received
- Scorecard of 6 strategies from A7/A8 for p0.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. Within 2% of the best: tax_smart, selective_switch; tie broken by shorter break-even, then less tax today.
2. tax_smart beats stay by 36.2% on P10 wealth at 80 (≥ 3%).
3. The advice changes under: alpha +1%. Those assumptions matter most for this persona.
4. **Flip point, active-fund alpha: 1.32%** (base case 0.0%; see the back-test for this fund's past edge over the index).
5. equity return shift: the pick holds for every value in [-5%, 5%].
6. **Index or keep the manager?** Keeping the same funds in direct plans beats moving to the index once the manager's alpha (before fees, over the index) exceeds 0.67% a year, about the fee gap between the direct active plan and the index fund. Below that, the index wins.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | tax_smart | tax_smart | PASS |

## 5. Output summary
- Recommendation: **tax_smart**. Within 2% of the best: tax_smart, selective_switch; tie broken by shorter break-even, then less tax today. tax_smart beats stay by 36.2% on P10 wealth at 80 (≥ 3%).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹1.34 Cr | ₹1.32 Cr to ₹1.36 Cr | 1.2% | 10.0 | ₹0 | 0.0 y | pass |  |
| advisor_full_switch | ₹1.79 Cr | ₹1.76 Cr to ₹1.81 Cr | 0.4% | 9.9 | ₹1,39,334 | 0.4 y | pass |  |
| new_money_only | ₹1.69 Cr | ₹1.66 Cr to ₹1.71 Cr | 0.5% | 10.0 | ₹0 | 0.1 y | pass |  |
| selective_switch | ₹1.82 Cr | ₹1.79 Cr to ₹1.84 Cr | 0.3% | 9.9 | ₹95,784 | 0.4 y | pass |  |
| tax_smart | ₹1.83 Cr | ₹1.80 Cr to ₹1.85 Cr | 0.3% | 10.0 | ₹9,690 | 0.2 y | pass | ◀ |
| same_fund_direct | ₹1.58 Cr | ₹1.56 Cr to ₹1.60 Cr | 0.6% | 10.0 | ₹0 | 0.2 y | pass |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | same_fund_direct |
|---|---|---|---|---|---|---|---|---|
| equity -2% | tax_smart | same | ₹90.6 L | ₹1.17 Cr | ₹1.13 Cr | ₹1.20 Cr | ₹1.21 Cr | ₹1.07 Cr |
| equity +2% | tax_smart | same | ₹2.03 Cr | ₹2.76 Cr | ₹2.57 Cr | ₹2.79 Cr | ₹2.80 Cr | ₹2.43 Cr |
| inflation -1% | tax_smart | same | ₹2.48 Cr | ₹3.13 Cr | ₹2.95 Cr | ₹3.16 Cr | ₹3.18 Cr | ₹2.83 Cr |
| inflation +1% | tax_smart | same | ₹58.3 L | ₹89.1 L | ₹81.0 L | ₹90.8 L | ₹91.8 L | ₹75.3 L |
| alpha -1% | tax_smart | same | ₹1.10 Cr | ₹1.79 Cr | ₹1.62 Cr | ₹1.81 Cr | ₹1.82 Cr | ₹1.31 Cr |
| alpha +1% | same_fund_direct | **FLIPS** | ₹1.67 Cr | ₹1.79 Cr | ₹1.77 Cr | ₹1.81 Cr | ₹1.83 Cr | ₹1.98 Cr |
| retire 3y earlier | tax_smart | same | ₹63.3 L | ₹97.0 L | ₹88.5 L | ₹99.8 L | ₹1.01 Cr | ₹80.4 L |
| retire 3y later | tax_smart | same | ₹2.03 Cr | ₹2.54 Cr | ₹2.42 Cr | ₹2.58 Cr | ₹2.59 Cr | ₹2.31 Cr |
| LTCG 15% | tax_smart | same | ₹1.34 Cr | ₹1.76 Cr | ₹1.66 Cr | ₹1.79 Cr | ₹1.80 Cr | ₹1.58 Cr |
| slab +5 pts | tax_smart | same | ₹1.34 Cr | ₹1.78 Cr | ₹1.67 Cr | ₹1.80 Cr | ₹1.82 Cr | ₹1.59 Cr |
| seed 43 | tax_smart | same | ₹1.31 Cr | ₹1.76 Cr | ₹1.66 Cr | ₹1.79 Cr | ₹1.80 Cr | ₹1.56 Cr |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
