# E VC partner, 40: tax_smart

Case `e` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today.
- tax_smart beats stay by 38.4% on P10 wealth at 80 (≥ 3%).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹13.65 Cr | ₹73.60 Cr | 1.7% | 16.7 | ₹0 | pass |
| advisor_full_switch | ₹18.88 Cr | ₹88.58 Cr | 0.4% | 15.8 | ₹12,17,519 | pass |
| new_money_only | ₹17.31 Cr | ₹83.42 Cr | 0.5% | 16.7 | ₹0 | pass |
| selective_switch | ₹18.87 Cr | ₹88.57 Cr | 0.4% | 16.7 | ₹10,02,239 | pass |
| tax_smart | ₹18.89 Cr | ₹88.59 Cr | 0.4% | 16.7 | ₹8,34,292 | pass |
| same_fund_direct | ₹16.20 Cr | ₹81.23 Cr | 0.8% | 16.7 | ₹8,03,060 | pass |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹2,00,00,000 |
| Exit loads | -₹7,086 |
| Capital-gains tax | -₹12,17,519 |
| FD premature penalty | ₹0 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹1,089 |
| Net invested in PI | ₹1,87,74,306 |

Naive break-even 6.3 years; 
liquidation basis 0.2 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_active_regular | trail 0.70% of ₹1,50,00,000 | ₹1,05,000 |
| ci_liquid_regular | trail 0.10% of ₹50,00,000 | ₹5,000 |
| -> uti_nifty50_direct | trail 0.00% of ₹84,14,036 | ₹0 |
| -> ppfas_flexi_direct | trail 0.00% of ₹56,09,357 | ₹0 |
| -> hdfc_liquid_direct | trail 0.00% of ₹47,50,914 | ₹0 |

- Advisor/distributor earns about ₹1,10,000 a year from what you hold today; after the advisor's proposal about ₹0 a year.
- Lifetime commission (median path, today's rupees): stay ₹4.77 Cr, advisor_full_switch ₹0.0 L, new_money_only ₹1.58 Cr, selective_switch ₹2.6 L, tax_smart ₹3.0 L, same_fund_direct ₹11.1 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_active_regular | 110 long-term lots | ₹1,25,09,468 | ₹57,05,551 | ₹8,34,292 | long-term and load-free: switch now |
| 2027-01-12 | 2026-27 | ci_active_regular | 1 young lots | ₹67,244 | ₹6,175 | ₹923 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-12 | 2026-27 | ci_active_regular | 1 young lots | ₹66,651 | ₹5,582 | ₹835 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-12 | 2026-27 | ci_active_regular | 1 young lots | ₹66,119 | ₹5,051 | ₹755 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_active_regular | 2 high-gain lots | ₹3,77,151 | ₹2,27,680 | ₹15,351 | uses FY 2027-28 exemption: saves ₹18,688 tax vs ₹1,382 extra fees while waiting |
| 2027-04-12 | 2027-28 | ci_active_regular | 1 young lots | ₹65,536 | ₹4,467 | ₹668 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-12 | 2027-28 | ci_active_regular | 1 young lots | ₹64,977 | ₹3,908 | ₹584 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-12 | 2027-28 | ci_active_regular | 1 young lots | ₹64,403 | ₹3,335 | ₹499 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-12 | 2027-28 | ci_active_regular | 1 young lots | ₹63,853 | ₹2,785 | ₹416 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-12 | 2027-28 | ci_active_regular | 1 young lots | ₹63,290 | ₹2,221 | ₹332 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-12 | 2027-28 | ci_active_regular | 1 young lots | ₹62,732 | ₹1,663 | ₹249 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-12 | 2027-28 | ci_active_regular | 1 young lots | ₹62,196 | ₹1,127 | ₹169 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-12 | 2027-28 | ci_active_regular | 1 young lots | ₹61,647 | ₹579 | ₹87 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_active_regular | 2 high-gain lots | ₹3,64,277 | ₹2,19,909 | ₹14,189 | uses FY 2028-29 exemption: saves ₹18,688 tax vs ₹5,817 extra fees while waiting |
| 2029-04-01 | 2029-30 | ci_active_regular | 2 high-gain lots | ₹3,57,930 | ₹2,16,077 | ₹13,616 | uses FY 2029-30 exemption: saves ₹18,688 tax vs ₹10,108 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_active_regular | 2 high-gain lots | ₹3,45,640 | ₹2,08,658 | ₹12,507 | uses FY 2030-31 exemption: saves ₹18,688 tax vs ₹14,003 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_active_regular | 2 high-gain lots | ₹3,36,884 | ₹2,03,372 | ₹11,717 | uses FY 2031-32 exemption: saves ₹18,688 tax vs ₹17,782 extra fees while waiting |

## Sensitivity

Holds under every sensitivity.

- Flip point for alpha: 2.18%
- Flip point for equity_shift: none in the tested range
- Flip point for alpha_keep_manager: 1.03%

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