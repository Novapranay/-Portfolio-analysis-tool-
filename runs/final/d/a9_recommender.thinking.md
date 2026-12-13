# A9 Recommender · run `final/d` · 2026-12-14

## 1. Inputs received
- Scorecard of 5 strategies from A7/A8 for d.

## 2. Assumptions made
- Outcome rule: gates, then P10 real wealth at 80, materiality 3%, tie band 2%. *(set in `config/settings.yaml (outcome_rule)`)*

## 3. Reasoning steps
1. No strategy passes every gate. Among those that keep liquidity and life cover, same_fund_direct has the lowest chance of running out (32.0%). The real fix is spending or income, not a product switch (the sustainable spending level is reported below).
2. The advice holds under every sensitivity.
3. Flip points are not computed: no strategy passes the gates, so the pick was made on the chance of running out, not on wealth. The sustainable-spending figure below is the number that matters.
4. **Sustainable spending**: with same_fund_direct, spending of about ₹13,34,180 a year (today's rupees) keeps the chance of running out at or below 5%, against the planned ₹18,00,000. No product switch closes that gap; spending, working longer or using the house (e.g. downsizing) has to.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Recommended strategy is not dominated | no strategy better on every metric | none | PASS |
| Advice unchanged with a different seed (43) | same_fund_direct | same_fund_direct | PASS |

## 5. Output summary
- Recommendation: **same_fund_direct**. No strategy passes every gate. Among those that keep liquidity and life cover, same_fund_direct has the lowest chance of running out (32.0%). The real fix is spending or income, not a product switch (the sustainable spending level is reported below).

## 6. Warnings and open issues
- (none)

## Decision table
| Strategy | Objective (P10 at 80) | 95% MC interval | Ruin | Liquidity | Tax today | Break-even vs stay | Gates |  |
|---|---|---|---|---|---|---|---|---|
| stay | ₹44.7 L | ₹43.7 L to ₹45.6 L | 80.3% | 120.0 | ₹0 | 0.0 y | FAIL |  |
| advisor_full_switch | ₹8.8 L | ₹7.1 L to ₹11.1 L | 46.1% | 0.0 | ₹4,22,643 | 1.4 y | FAIL |  |
| selective_switch | ₹44.5 L | ₹42.3 L to ₹46.7 L | 33.8% | 12.1 | ₹0 | 0.4 y | FAIL |  |
| tax_smart | ₹47.1 L | ₹45.3 L to ₹49.3 L | 33.2% | 12.2 | ₹0 | 0.1 y | FAIL |  |
| same_fund_direct | ₹49.7 L | ₹47.8 L to ₹52.0 L | 32.0% | 12.2 | ₹1,48,143 | 0.1 y | FAIL | ◀ |

## Sensitivity (5,000 paths each)
| Change | Pick | vs base | stay | advisor_full_switch | selective_switch | tax_smart | same_fund_direct |
|---|---|---|---|---|---|---|---|
| equity -2% | same_fund_direct | same | ₹33.3 L | ₹0.0 L | ₹19.2 L | ₹21.8 L | ₹23.7 L |
| equity +2% | same_fund_direct | same | ₹57.5 L | ₹29.3 L | ₹74.4 L | ₹75.9 L | ₹79.1 L |
| inflation -1% | same_fund_direct | same | ₹88.1 L | ₹40.5 L | ₹83.8 L | ₹85.5 L | ₹88.9 L |
| inflation +1% | same_fund_direct | same | ₹9.5 L | ₹0.0 L | ₹11.8 L | ₹13.6 L | ₹15.6 L |
| alpha -1% | same_fund_direct | same | ₹39.0 L | ₹7.8 L | ₹38.2 L | ₹41.2 L | ₹43.4 L |
| alpha +1% | same_fund_direct | same | ₹50.1 L | ₹7.8 L | ₹49.6 L | ₹51.2 L | ₹54.2 L |
| retire 3y earlier | same_fund_direct | same | ₹44.2 L | ₹7.8 L | ₹43.7 L | ₹45.9 L | ₹48.3 L |
| retire 3y later | same_fund_direct | same | ₹73.7 L | ₹24.3 L | ₹63.2 L | ₹65.6 L | ₹68.0 L |
| LTCG 15% | same_fund_direct | same | ₹42.4 L | ₹7.5 L | ₹42.4 L | ₹44.6 L | ₹47.1 L |
| slab +5 pts | same_fund_direct | same | ₹33.3 L | ₹5.4 L | ₹40.4 L | ₹42.4 L | ₹44.7 L |
| seed 43 | same_fund_direct | same | ₹43.7 L | ₹5.6 L | ₹41.2 L | ₹43.4 L | ₹45.9 L |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Pick the winner yourself from the A8 scorecard using the rule; it matches.
- [ ] Every failed gate states which gate and by how much.
- [ ] Flip conditions are plausible, for example "stay wins if equity returns are 1.5% lower".
- [ ] No other strategy beats the winner on every metric.
