# A9 Recommender · run `final/b_ops` · 2026-12-14

## 1. Inputs received
- Scorecard of 6 strategies from A7/A8 for b.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. Failed a gate: advisor_full_switch (liquidity), chunked (liquidity).
2. The advice holds under every sensitivity.
3. equity return shift: the pick holds for every value in [-5%, 5%].

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | stay | stay | PASS |

## 5. Output summary
- Recommendation: **stay**. Failed a gate: advisor_full_switch (liquidity), chunked (liquidity).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹93.2 L | ₹92.9 L to ₹93.5 L | 0.0% | 18.2 | ₹0 | 0.0 y | pass | ◀ |
| advisor_full_switch | ₹70.3 L | ₹69.8 L to ₹70.8 L | 0.0% | 4.9 | ₹0 | 44.5 y | FAIL |  |
| new_money_only | ₹79.8 L | ₹79.3 L to ₹80.2 L | 0.0% | 18.2 | ₹0 | 20.3 y | pass |  |
| selective_switch | ₹76.0 L | ₹75.4 L to ₹76.6 L | 0.0% | 6.1 | ₹0 | 0.9 y | pass |  |
| tax_smart | ₹78.0 L | ₹77.6 L to ₹78.6 L | 0.0% | 6.1 | ₹0 | 0.1 y | pass |  |
| chunked | ₹70.3 L | ₹69.9 L to ₹70.8 L | 0.0% | 4.9 | ₹0 | 44.6 y | FAIL |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | chunked |
|---|---|---|---|---|---|---|---|---|
| equity -2% | stay | same | ₹91.5 L | ₹65.4 L | ₹75.5 L | ₹69.9 L | ₹71.6 L | ₹65.4 L |
| equity +2% | stay | same | ₹95.9 L | ₹77.6 L | ₹85.4 L | ₹84.7 L | ₹86.7 L | ₹77.4 L |
| inflation -1% | stay | same | ₹1.28 Cr | ₹95.2 L | ₹1.09 Cr | ₹1.04 Cr | ₹1.06 Cr | ₹95.0 L |
| inflation +1% | stay | same | ₹69.2 L | ₹53.0 L | ₹59.7 L | ₹57.3 L | ₹58.8 L | ₹52.9 L |
| alpha -1% | stay | same | ₹93.5 L | ₹70.4 L | ₹79.9 L | ₹76.5 L | ₹78.3 L | ₹70.4 L |
| alpha +1% | stay | same | ₹93.5 L | ₹70.4 L | ₹79.9 L | ₹76.5 L | ₹78.3 L | ₹70.4 L |
| retire 3y earlier | stay | same | ₹90.2 L | ₹68.6 L | ₹77.9 L | ₹74.2 L | ₹76.1 L | ₹68.5 L |
| retire 3y later | stay | same | ₹96.5 L | ₹72.4 L | ₹81.7 L | ₹78.5 L | ₹80.6 L | ₹72.3 L |
| LTCG 15% | stay | same | ₹93.3 L | ₹70.0 L | ₹79.6 L | ₹75.9 L | ₹78.1 L | ₹70.0 L |
| slab +5 pts | stay | same | ₹88.5 L | ₹69.4 L | ₹77.4 L | ₹75.2 L | ₹77.2 L | ₹69.3 L |
| seed 43 | stay | same | ₹92.8 L | ₹69.8 L | ₹79.1 L | ₹75.5 L | ₹77.5 L | ₹69.9 L |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
