# A9 Recommender · run `final/c` · 2026-12-14

## 1. Inputs received
- Scorecard of 6 strategies from A7/A8 for c.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today.
2. tax_smart beats stay by 27.8% on P10 wealth at 80 (≥ 3%).
3. The advice changes under: inflation +1%, alpha +1%, retire 3y earlier, LTCG 15%. Those assumptions matter most for this persona.
4. **Flip point, active-fund alpha: 0.73%** (base case 0.0%; see the back-test for this fund's past edge over the index).
5. equity return shift: the pick holds for every value in [-5%, 5%].
6. **Index or keep the manager?** Keeping the same funds in direct plans beats moving to the index once the manager's alpha (before fees, over the index) exceeds 0.12% a year, about the fee gap between the direct active plan and the index fund. Below that, the index wins.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | tax_smart | tax_smart | PASS |

## 5. Output summary
- Recommendation: **tax_smart**. Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today. tax_smart beats stay by 27.8% on P10 wealth at 80 (≥ 3%).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹7.51 Cr | ₹7.40 Cr to ₹7.63 Cr | 0.0% | 24.0 | ₹0 | 0.0 y | pass |  |
| advisor_full_switch | ₹9.73 Cr | ₹9.57 Cr to ₹9.90 Cr | 0.0% | 23.8 | ₹4,87,682 | 24.0 y | pass |  |
| new_money_only | ₹9.16 Cr | ₹9.01 Cr to ₹9.32 Cr | 0.0% | 24.0 | ₹0 | 0.1 y | pass |  |
| selective_switch | ₹9.54 Cr | ₹9.38 Cr to ₹9.69 Cr | 0.0% | 24.0 | ₹3,59,859 | 3.1 y | pass |  |
| tax_smart | ₹9.60 Cr | ₹9.44 Cr to ₹9.75 Cr | 0.0% | 24.0 | ₹32,558 | 0.1 y | pass | ◀ |
| same_fund_direct | ₹9.11 Cr | ₹8.99 Cr to ₹9.24 Cr | 0.0% | 24.0 | ₹32,558 | 0.1 y | pass |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | same_fund_direct |
|---|---|---|---|---|---|---|---|---|
| equity -2% | tax_smart | same | ₹4.80 Cr | ₹5.78 Cr | ₹5.45 Cr | ₹5.65 Cr | ₹5.68 Cr | ₹5.73 Cr |
| equity +2% | tax_smart | same | ₹13.06 Cr | ₹18.00 Cr | ₹16.85 Cr | ₹17.65 Cr | ₹17.72 Cr | ₹16.09 Cr |
| inflation -1% | tax_smart | same | ₹14.06 Cr | ₹17.12 Cr | ₹16.42 Cr | ₹17.00 Cr | ₹17.10 Cr | ₹16.60 Cr |
| inflation +1% | advisor_full_switch | **FLIPS** | ₹3.76 Cr | ₹5.36 Cr | ₹4.86 Cr | ₹5.11 Cr | ₹5.16 Cr | ₹4.83 Cr |
| alpha -1% | tax_smart | same | ₹5.90 Cr | ₹9.91 Cr | ₹8.98 Cr | ₹9.71 Cr | ₹9.77 Cr | ₹7.09 Cr |
| alpha +1% | same_fund_direct | **FLIPS** | ₹10.32 Cr | ₹9.91 Cr | ₹9.84 Cr | ₹9.71 Cr | ₹9.79 Cr | ₹12.62 Cr |
| retire 3y earlier | advisor_full_switch | **FLIPS** | ₹5.73 Cr | ₹7.72 Cr | ₹7.11 Cr | ₹7.47 Cr | ₹7.52 Cr | ₹7.22 Cr |
| retire 3y later | tax_smart | same | ₹9.54 Cr | ₹11.99 Cr | ₹11.42 Cr | ₹12.23 Cr | ₹12.31 Cr | ₹11.68 Cr |
| LTCG 15% | advisor_full_switch | **FLIPS** | ₹7.54 Cr | ₹9.66 Cr | ₹9.03 Cr | ₹9.37 Cr | ₹9.42 Cr | ₹9.18 Cr |
| slab +5 pts | tax_smart | same | ₹7.26 Cr | ₹9.82 Cr | ₹9.13 Cr | ₹10.07 Cr | ₹10.13 Cr | ₹9.33 Cr |
| seed 43 | tax_smart | same | ₹7.54 Cr | ₹9.66 Cr | ₹9.13 Cr | ₹9.47 Cr | ₹9.53 Cr | ₹9.12 Cr |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
