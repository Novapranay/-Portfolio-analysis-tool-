# A9 Recommender · run `final/a` · 2026-12-14

## 1. Inputs received
- Scorecard of 6 strategies from A7/A8 for a.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. Within 2% of the best: tax_smart, advisor_full_switch, selective_switch; tie broken by shorter break-even, then less tax today.
2. tax_smart beats stay by 148.0% on P10 wealth at 80 (≥ 3%).
3. The advice changes under: alpha +1%. Those assumptions matter most for this persona.
4. Under equity -2% a close variant edges ahead inside the 2% tie band; the advice itself (stay or change) is the same, so these are not counted as flips.
5. **Flip point, active-fund alpha: 1.13%** (base case 0.0%; see the back-test for this fund's past edge over the index).
6. **Flip point, equity return shift: -2.96%** (shift on the equity assumption).
7. **Index or keep the manager?** Keeping the same funds in direct plans beats moving to the index once the manager's alpha (before fees, over the index) exceeds 0.45% a year, about the fee gap between the direct active plan and the index fund. Below that, the index wins.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | tax_smart | tax_smart | PASS |

## 5. Output summary
- Recommendation: **tax_smart**. Within 2% of the best: tax_smart, advisor_full_switch, selective_switch; tie broken by shorter break-even, then less tax today. tax_smart beats stay by 148.0% on P10 wealth at 80 (≥ 3%).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹76.0 L | ₹72.2 L to ₹78.9 L | 6.6% | 2.0 | ₹0 | 0.0 y | pass |  |
| advisor_full_switch | ₹1.88 Cr | ₹1.81 Cr to ₹1.94 Cr | 1.9% | 2.0 | ₹0 | 1.0 y | pass |  |
| new_money_only | ₹1.82 Cr | ₹1.76 Cr to ₹1.89 Cr | 1.9% | 2.0 | ₹0 | 0.1 y | pass |  |
| selective_switch | ₹1.88 Cr | ₹1.81 Cr to ₹1.94 Cr | 1.9% | 2.0 | ₹0 | 1.0 y | pass |  |
| tax_smart | ₹1.88 Cr | ₹1.82 Cr to ₹1.94 Cr | 1.9% | 2.0 | ₹0 | 0.1 y | pass | ◀ |
| same_fund_direct | ₹1.37 Cr | ₹1.32 Cr to ₹1.41 Cr | 3.2% | 2.0 | ₹0 | 0.1 y | pass |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | same_fund_direct |
|---|---|---|---|---|---|---|---|---|
| equity -2% | advisor_full_switch | near-tie (same advice) | ₹0.0 L | ₹38.5 L | ₹36.6 L | ₹38.5 L | ₹38.9 L | ₹17.5 L |
| equity +2% | tax_smart | same | ₹3.02 Cr | ₹5.86 Cr | ₹5.66 Cr | ₹5.86 Cr | ₹5.86 Cr | ₹4.54 Cr |
| inflation -1% | tax_smart | same | ₹2.46 Cr | ₹4.68 Cr | ₹4.59 Cr | ₹4.68 Cr | ₹4.69 Cr | ₹3.70 Cr |
| inflation +1% | tax_smart | same | ₹0.0 L | ₹54.9 L | ₹51.8 L | ₹54.9 L | ₹55.1 L | ₹29.5 L |
| alpha -1% | tax_smart | same | ₹22.6 L | ₹2.02 Cr | ₹1.93 Cr | ₹2.02 Cr | ₹2.02 Cr | ₹61.5 L |
| alpha +1% | same_fund_direct | **FLIPS** | ₹1.82 Cr | ₹2.02 Cr | ₹2.01 Cr | ₹2.02 Cr | ₹2.03 Cr | ₹2.87 Cr |
| retire 3y earlier | tax_smart | same | ₹40.5 L | ₹1.43 Cr | ₹1.36 Cr | ₹1.43 Cr | ₹1.43 Cr | ₹96.7 L |
| retire 3y later | tax_smart | same | ₹1.24 Cr | ₹2.52 Cr | ₹2.46 Cr | ₹2.52 Cr | ₹2.53 Cr | ₹1.96 Cr |
| LTCG 15% | tax_smart | same | ₹79.8 L | ₹1.96 Cr | ₹1.91 Cr | ₹1.96 Cr | ₹1.97 Cr | ₹1.43 Cr |
| slab +5 pts | tax_smart | same | ₹82.0 L | ₹2.02 Cr | ₹1.97 Cr | ₹2.02 Cr | ₹2.02 Cr | ₹1.47 Cr |
| seed 43 | tax_smart | same | ₹72.3 L | ₹1.81 Cr | ₹1.76 Cr | ₹1.81 Cr | ₹1.82 Cr | ₹1.32 Cr |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
