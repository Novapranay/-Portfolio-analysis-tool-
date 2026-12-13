# A9 Recommender · run `final/e` · 2026-12-14

## 1. Inputs received
- Scorecard of 6 strategies from A7/A8 for e.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today.
2. tax_smart beats stay by 38.4% on P10 wealth at 80 (≥ 3%).
3. The advice holds under every sensitivity.
4. **Flip point, active-fund alpha: 2.18%** (base case 0.0%; see the back-test for this fund's past edge over the index).
5. equity return shift: the pick holds for every value in [-5%, 5%].
6. **Index or keep the manager?** Keeping the same funds in direct plans beats moving to the index once the manager's alpha (before fees, over the index) exceeds 1.03% a year, about the fee gap between the direct active plan and the index fund. Below that, the index wins.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | tax_smart | tax_smart | PASS |

## 5. Output summary
- Recommendation: **tax_smart**. Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today. tax_smart beats stay by 38.4% on P10 wealth at 80 (≥ 3%).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹13.65 Cr | ₹13.16 Cr to ₹14.03 Cr | 1.7% | 16.7 | ₹0 | 0.0 y | pass |  |
| advisor_full_switch | ₹18.88 Cr | ₹18.41 Cr to ₹19.34 Cr | 0.4% | 15.8 | ₹12,17,519 | 0.2 y | pass |  |
| new_money_only | ₹17.31 Cr | ₹16.88 Cr to ₹17.73 Cr | 0.5% | 16.7 | ₹0 | 0.1 y | pass |  |
| selective_switch | ₹18.87 Cr | ₹18.42 Cr to ₹19.34 Cr | 0.4% | 16.7 | ₹10,02,239 | 0.2 y | pass |  |
| tax_smart | ₹18.89 Cr | ₹18.42 Cr to ₹19.35 Cr | 0.4% | 16.7 | ₹8,34,292 | 0.1 y | pass | ◀ |
| same_fund_direct | ₹16.20 Cr | ₹15.72 Cr to ₹16.68 Cr | 0.8% | 16.7 | ₹8,03,060 | 0.2 y | pass |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | same_fund_direct |
|---|---|---|---|---|---|---|---|---|
| equity -2% | tax_smart | same | ₹6.47 Cr | ₹9.40 Cr | ₹8.53 Cr | ₹9.41 Cr | ₹9.40 Cr | ₹7.87 Cr |
| equity +2% | tax_smart | same | ₹29.48 Cr | ₹40.66 Cr | ₹37.00 Cr | ₹40.63 Cr | ₹40.52 Cr | ₹34.90 Cr |
| inflation -1% | tax_smart | same | ₹23.24 Cr | ₹31.87 Cr | ₹29.42 Cr | ₹31.87 Cr | ₹31.93 Cr | ₹27.53 Cr |
| inflation +1% | tax_smart | same | ₹8.16 Cr | ₹12.04 Cr | ₹10.81 Cr | ₹12.05 Cr | ₹12.04 Cr | ₹9.99 Cr |
| alpha -1% | tax_smart | same | ₹10.75 Cr | ₹17.93 Cr | ₹15.75 Cr | ₹17.93 Cr | ₹17.92 Cr | ₹12.89 Cr |
| alpha +1% | tax_smart | same | ₹18.76 Cr | ₹22.55 Cr | ₹21.36 Cr | ₹22.54 Cr | ₹22.56 Cr | ₹22.57 Cr |
| retire 3y earlier | tax_smart | same | ₹10.58 Cr | ₹15.17 Cr | ₹13.60 Cr | ₹15.17 Cr | ₹15.18 Cr | ₹12.81 Cr |
| retire 3y later | tax_smart | same | ₹17.51 Cr | ₹24.06 Cr | ₹22.09 Cr | ₹24.06 Cr | ₹24.09 Cr | ₹20.64 Cr |
| LTCG 15% | tax_smart | same | ₹13.87 Cr | ₹19.40 Cr | ₹17.76 Cr | ₹19.40 Cr | ₹19.38 Cr | ₹16.46 Cr |
| slab +5 pts | tax_smart | same | ₹14.09 Cr | ₹19.74 Cr | ₹18.06 Cr | ₹19.74 Cr | ₹19.73 Cr | ₹16.75 Cr |
| seed 43 | tax_smart | same | ₹13.52 Cr | ₹18.92 Cr | ₹17.27 Cr | ₹18.92 Cr | ₹18.92 Cr | ₹16.05 Cr |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
