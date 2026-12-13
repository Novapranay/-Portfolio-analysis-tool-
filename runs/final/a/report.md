# A Student, 19: tax_smart

Case `a` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- Within 2% of the best: tax_smart, advisor_full_switch, selective_switch; tie broken by shorter break-even, then less tax today.
- tax_smart beats stay by 148.0% on P10 wealth at 80 (≥ 3%).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹76.0 L | ₹4.49 Cr | 6.6% | 2.0 | ₹0 | pass |
| advisor_full_switch | ₹1.88 Cr | ₹8.32 Cr | 1.9% | 2.0 | ₹0 | pass |
| new_money_only | ₹1.82 Cr | ₹8.09 Cr | 1.9% | 2.0 | ₹0 | pass |
| selective_switch | ₹1.88 Cr | ₹8.32 Cr | 1.9% | 2.0 | ₹0 | pass |
| tax_smart | ₹1.88 Cr | ₹8.33 Cr | 1.9% | 2.0 | ₹0 | pass |
| same_fund_direct | ₹1.37 Cr | ₹6.60 Cr | 3.2% | 2.0 | ₹0 | pass |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹1,50,000 |
| Exit loads | -₹1,781 |
| Capital-gains tax | ₹0 |
| FD premature penalty | ₹0 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹9 |
| Net invested in PI | ₹1,48,210 |

Naive break-even 1.1 years; 
liquidation basis 1.1 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_flexi_regular | trail 0.70% of ₹1,50,000 | ₹1,050 |
| -> uti_nifty50_direct | trail 0.00% of ₹1,48,210 | ₹0 |

- Advisor/distributor earns about ₹1,050 a year from what you hold today; after the advisor's proposal about ₹0 a year.
- Lifetime commission (median path, today's rupees): stay ₹1.29 Cr, advisor_full_switch ₹0.0 L, new_money_only ₹5.4 L, selective_switch ₹0.0 L, tax_smart ₹0.0 L, same_fund_direct ₹0.0 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-06-16 | 2027-28 | ci_flexi_regular | 1 young lots | ₹1,06,162 | ₹6,162 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,648 | ₹148 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,639 | ₹139 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,630 | ₹130 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,622 | ₹122 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,613 | ₹113 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-12-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,604 | ₹104 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-01-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,595 | ₹95 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-02-06 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,587 | ₹87 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-03-05 | 2027-28 | ci_flexi_regular | 1 young lots | ₹2,579 | ₹79 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,570 | ₹70 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-05-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,562 | ₹62 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-06-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,553 | ₹53 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-07-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,544 | ₹44 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-08-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,536 | ₹36 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-09-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,527 | ₹27 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-10-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,519 | ₹19 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-11-05 | 2028-29 | ci_flexi_regular | 1 young lots | ₹2,510 | ₹10 | ₹0 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |

## Sensitivity

Changes under: alpha +1%.

- Flip point for alpha: 1.13%
- Flip point for equity_shift: -2.96%
- Flip point for alpha_keep_manager: 0.45%

## Thinking logs

- [a1_intake.thinking.md](a1_intake.thinking.md)
- [a2_tax_rulebook.thinking.md](a2_tax_rulebook.thinking.md)
- [a3_market_data.thinking.md](a3_market_data.thinking.md)
- [a4_product_modeller.thinking.md](a4_product_modeller.thinking.md)
- [a5_cost_engine.thinking.md](a5_cost_engine.thinking.md)
- [a6_back_tester.thinking.md](a6_back_tester.thinking.md)
- [a7_monte_carlo.thinking.md](a7_monte_carlo.thinking.md)
- [a8_persona_and_strategy.thinking.md](a8_persona_and_strategy.thinking.md)
- [a9_recommender.thinking.md](a9_recommender.thinking.md)
- [a10_auditor.thinking.md](a10_auditor.thinking.md)
- [a11_reporter.thinking.md](a11_reporter.thinking.md)