# C Real-estate entrepreneur, 36: tax_smart

Case `c` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- Within 2% of the best: tax_smart, selective_switch, advisor_full_switch; tie broken by shorter break-even, then less tax today.
- tax_smart beats stay by 27.8% on P10 wealth at 80 (≥ 3%).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹7.51 Cr | ₹17.73 Cr | 0.0% | 24.0 | ₹0 | pass |
| advisor_full_switch | ₹9.73 Cr | ₹25.02 Cr | 0.0% | 23.8 | ₹4,87,682 | pass |
| new_money_only | ₹9.16 Cr | ₹23.31 Cr | 0.0% | 24.0 | ₹0 | pass |
| selective_switch | ₹9.54 Cr | ₹24.55 Cr | 0.0% | 24.0 | ₹3,59,859 | pass |
| tax_smart | ₹9.60 Cr | ₹24.68 Cr | 0.0% | 24.0 | ₹32,558 | pass |
| same_fund_direct | ₹9.11 Cr | ₹22.13 Cr | 0.0% | 24.0 | ₹32,558 | pass |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹1,15,00,000 |
| Exit loads | -₹6,950 |
| Capital-gains tax | -₹4,87,682 |
| FD premature penalty | -₹60,000 |
| Gold buy-back deduction | -₹45,000 |
| STT + stamp duty | -₹585 |
| Net invested in PI | ₹1,08,99,783 |

Naive break-even 3.5 years; 
liquidation basis 10.5 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_flexi_regular | trail 0.70% of ₹40,00,000 | ₹28,000 |
| -> uti_nifty50_direct | trail 0.00% of ₹36,70,066 | ₹0 |
| -> kotak_arbitrage_direct | trail 0.00% of ₹29,69,852 | ₹0 |
| -> hdfc_liquid_direct | trail 0.00% of ₹29,69,852 | ₹0 |
| -> nippon_goldbees_etf | trail 0.00% of ₹12,90,014 | ₹0 |

- Advisor/distributor earns about ₹28,000 a year from what you hold today; after the advisor's proposal about ₹0 a year.
- Lifetime commission (median path, today's rupees): stay ₹3.63 Cr, advisor_full_switch ₹0.0 L, new_money_only ₹60.2 L, selective_switch ₹0.0 L, tax_smart ₹0.4 L, same_fund_direct ₹0.4 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_flexi_regular | 37 long-term lots | ₹10,36,374 | ₹3,52,678 | ₹32,558 | long-term and load-free: switch now |
| 2027-01-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹23,139 | ₹4,660 | ₹666 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹22,910 | ₹4,432 | ₹634 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-11 | 2026-27 | ci_flexi_regular | 1 young lots | ₹22,705 | ₹4,227 | ₹604 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_flexi_regular | 1 high-gain lots | ₹12,31,333 | ₹7,31,333 | ₹86,706 | uses FY 2027-28 exemption: saves ₹17,875 tax vs ₹4,152 extra fees while waiting |
| 2027-04-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,481 | ₹4,003 | ₹572 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,266 | ₹3,788 | ₹542 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹22,046 | ₹3,568 | ₹510 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,835 | ₹3,357 | ₹480 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,619 | ₹3,141 | ₹449 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,406 | ₹2,927 | ₹419 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹21,201 | ₹2,723 | ₹389 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,991 | ₹2,513 | ₹359 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-12-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,791 | ₹2,312 | ₹331 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-01-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,585 | ₹2,107 | ₹301 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-02-11 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,382 | ₹1,903 | ₹272 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-03-10 | 2027-28 | ci_flexi_regular | 1 young lots | ₹20,200 | ₹1,721 | ₹246 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_flexi_regular | 5 high-gain lots | ₹2,22,518 | ₹1,30,127 | ₹733 | uses FY 2028-29 exemption: saves ₹17,875 tax vs ₹3,270 extra fees while waiting |
| 2028-04-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹20,000 | ₹1,522 | ₹218 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-05-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,809 | ₹1,330 | ₹190 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-06-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,613 | ₹1,135 | ₹162 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-07-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,425 | ₹947 | ₹135 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-08-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,233 | ₹755 | ₹108 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-09-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹19,043 | ₹565 | ₹81 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-10-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹18,861 | ₹383 | ₹55 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-11-10 | 2028-29 | ci_flexi_regular | 1 young lots | ₹18,675 | ₹196 | ₹28 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2029-04-01 | 2029-30 | ci_flexi_regular | 6 high-gain lots | ₹2,53,011 | ₹1,42,142 | ₹2,451 | uses FY 2029-30 exemption: saves ₹17,875 tax vs ₹6,575 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_flexi_regular | 6 high-gain lots | ₹2,38,654 | ₹1,27,785 | ₹398 | uses FY 2030-31 exemption: saves ₹17,875 tax vs ₹8,897 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_flexi_regular | 7 high-gain lots | ₹2,61,275 | ₹1,31,927 | ₹991 | uses FY 2031-32 exemption: saves ₹17,875 tax vs ₹12,691 extra fees while waiting |
| 2032-04-01 | 2032-33 | ci_flexi_regular | 8 high-gain lots | ₹2,77,618 | ₹1,29,792 | ₹685 | uses FY 2032-33 exemption: saves ₹17,875 tax vs ₹16,628 extra fees while waiting |

## Sensitivity

Changes under: inflation +1%, alpha +1%, retire 3y earlier, LTCG 15%.

- Flip point for alpha: 0.73%
- Flip point for equity_shift: none in the tested range
- Flip point for alpha_keep_manager: 0.12%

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