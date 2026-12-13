# P0 Reference investor (the brief): tax_smart

Case `p0` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- Within 2% of the best: tax_smart, selective_switch; tie broken by shorter break-even, then less tax today.
- tax_smart beats stay by 36.2% on P10 wealth at 80 (≥ 3%).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹1.34 Cr | ₹2.98 Cr | 1.2% | 10.0 | ₹0 | pass |
| advisor_full_switch | ₹1.79 Cr | ₹4.28 Cr | 0.4% | 9.9 | ₹1,39,334 | pass |
| new_money_only | ₹1.69 Cr | ₹3.85 Cr | 0.5% | 10.0 | ₹0 | pass |
| selective_switch | ₹1.82 Cr | ₹4.30 Cr | 0.3% | 9.9 | ₹95,784 | pass |
| tax_smart | ₹1.83 Cr | ₹4.33 Cr | 0.3% | 10.0 | ₹9,690 | pass |
| same_fund_direct | ₹1.58 Cr | ₹3.64 Cr | 0.6% | 10.0 | ₹0 | pass |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹40,00,000 |
| Exit loads | -₹491 |
| Capital-gains tax | -₹1,39,334 |
| FD premature penalty | -₹10,000 |
| Gold buy-back deduction | -₹15,000 |
| STT + stamp duty | -₹207 |
| Net invested in PI | ₹38,34,969 |

Naive break-even 8.7 years; 
liquidation basis 0.4 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Old vs new regime

|  | New regime | Old regime |
|---|---|---|
| Income tax this year (no switch) | ₹4,97,640 | ₹6,92,640 |
| Tax on the advisor's switch | ₹1,39,334 | ₹1,39,334 |

- The new regime costs ₹1,95,000 less tax a year for this person today.
- Old regime: 80C without the policy premium is ₹1,94,000 (cap ₹1,50,000), so surrendering the policy loses ₹0 of deduction - nothing.

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_active_largecap | trail 0.70% of ₹15,00,000 | ₹10,500 |
| ci_endowment | renewal commission on ₹1,35,000 premium | ₹6,750 |
| -> uti_nifty50_direct | trail 0.00% of ₹14,03,640 | ₹0 |
| -> icici_baf_direct | trail 0.00% of ₹9,99,950 | ₹0 |
| -> hdfc_liquid_direct | trail 0.00% of ₹2,96,985 | ₹0 |
| -> bharat_bond_2030_direct | trail 0.00% of ₹6,92,965 | ₹0 |
| -> nippon_goldbees_etf | trail 0.00% of ₹4,41,428 | ₹0 |

- Advisor/distributor earns about ₹17,250 a year from what you hold today; after the advisor's proposal about ₹0 a year, plus ~₹4,200 first-year term-insurance commission.
- Lifetime commission (median path, today's rupees): stay ₹44.0 L, advisor_full_switch ₹0.0 L, new_money_only ₹11.5 L, selective_switch ₹0.0 L, tax_smart ₹0.2 L, same_fund_direct ₹0.3 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_active_largecap | 68 long-term lots | ₹4,82,869 | ₹1,99,536 | ₹9,690 | long-term and load-free: switch now |
| 2026-12-13 | 2026-27 | ci_endowment | surrender policy | ₹10,00,000 | ₹0 | ₹0 | before the next premium is due |
| 2027-01-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,715 | ₹548 | ₹71 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,662 | ₹495 | ₹64 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-12 | 2026-27 | ci_active_largecap | 1 young lots | ₹4,614 | ₹447 | ₹58 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_active_largecap | 10 high-gain lots | ₹1,96,942 | ₹1,36,911 | ₹1,548 | uses FY 2027-28 exemption: saves ₹16,250 tax vs ₹823 extra fees while waiting |
| 2027-04-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,562 | ₹395 | ₹51 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,512 | ₹345 | ₹45 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,461 | ₹294 | ₹38 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,412 | ₹245 | ₹32 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-13 | 2027-28 | ci_fd | FD at maturity | ₹10,00,000 | ₹0 | ₹0 | waiting 7 months avoids the 1.0% penalty |
| 2027-08-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,362 | ₹196 | ₹25 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,313 | ₹146 | ₹19 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,266 | ₹99 | ₹13 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-12 | 2027-28 | ci_active_largecap | 1 young lots | ₹4,217 | ₹51 | ₹7 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_active_largecap | 11 high-gain lots | ₹1,88,315 | ₹1,30,913 | ₹769 | uses FY 2028-29 exemption: saves ₹16,250 tax vs ₹3,429 extra fees while waiting |
| 2029-04-01 | 2029-30 | ci_active_largecap | 12 high-gain lots | ₹1,88,448 | ₹1,31,006 | ₹781 | uses FY 2029-30 exemption: saves ₹16,250 tax vs ₹6,067 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_active_largecap | 14 high-gain lots | ₹1,92,247 | ₹1,31,914 | ₹899 | uses FY 2030-31 exemption: saves ₹16,250 tax vs ₹8,879 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_active_largecap | 18 high-gain lots | ₹2,02,082 | ₹1,27,082 | ₹271 | uses FY 2031-32 exemption: saves ₹16,250 tax vs ₹12,161 extra fees while waiting |

## Sensitivity

Changes under: alpha +1%.

- Flip point for alpha: 1.32%
- Flip point for equity_shift: none in the tested range
- Flip point for alpha_keep_manager: 0.67%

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