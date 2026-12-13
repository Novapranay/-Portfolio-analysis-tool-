# A9 Recommender · run `final/b_nps` · 2026-12-14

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
| stay | ₹58.2 L | ₹57.8 L to ₹58.7 L | 0.1% | 18.2 | ₹0 | 0.0 y | pass | ◀ |
| advisor_full_switch | ₹42.1 L | ₹41.4 L to ₹42.5 L | 2.8% | 4.9 | ₹0 | 35.5 y | FAIL |  |
| new_money_only | ₹49.8 L | ₹49.3 L to ₹50.3 L | 0.8% | 18.2 | ₹0 | 20.1 y | pass |  |
| selective_switch | ₹47.8 L | ₹47.1 L to ₹48.5 L | 1.5% | 6.1 | ₹0 | 0.9 y | pass |  |
| tax_smart | ₹48.8 L | ₹48.2 L to ₹49.5 L | 1.5% | 6.1 | ₹0 | 0.1 y | pass |  |
| chunked | ₹42.1 L | ₹41.5 L to ₹42.7 L | 2.8% | 4.9 | ₹0 | 35.6 y | FAIL |  |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | new_money_only | selective_switch | tax_smart | chunked |
|---|---|---|---|---|---|---|---|---|
| equity -2% | stay | same | ₹56.0 L | ₹36.5 L | ₹45.2 L | ₹41.9 L | ₹42.7 L | ₹36.5 L |
| equity +2% | stay | same | ₹60.9 L | ₹49.2 L | ₹55.4 L | ₹55.9 L | ₹57.0 L | ₹49.1 L |
| inflation -1% | stay | same | ₹1.02 Cr | ₹77.4 L | ₹88.9 L | ₹85.9 L | ₹87.4 L | ₹77.5 L |
| inflation +1% | stay | same | ₹28.2 L | ₹17.8 L | ₹23.0 L | ₹22.0 L | ₹22.5 L | ₹17.9 L |
| alpha -1% | stay | same | ₹58.1 L | ₹42.1 L | ₹49.7 L | ₹47.9 L | ₹48.9 L | ₹42.0 L |
| alpha +1% | stay | same | ₹58.1 L | ₹42.1 L | ₹49.7 L | ₹47.9 L | ₹48.9 L | ₹42.0 L |
| retire 3y earlier | stay | same | ₹30.2 L | ₹16.7 L | ₹23.7 L | ₹21.7 L | ₹22.4 L | ₹16.7 L |
| retire 3y later | stay | same | ₹84.7 L | ₹67.2 L | ₹74.6 L | ₹73.6 L | ₹74.9 L | ₹67.3 L |
| LTCG 15% | stay | same | ₹58.0 L | ₹41.9 L | ₹49.5 L | ₹47.6 L | ₹48.8 L | ₹41.8 L |
| slab +5 pts | stay | same | ₹52.7 L | ₹40.0 L | ₹46.2 L | ₹45.5 L | ₹46.7 L | ₹39.8 L |
| seed 43 | stay | same | ₹57.8 L | ₹41.4 L | ₹49.0 L | ₹47.4 L | ₹48.6 L | ₹41.4 L |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
