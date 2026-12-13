# B Government teacher, 43: stay

Case `b_nps` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- Failed a gate: advisor_full_switch (liquidity), chunked (liquidity).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹58.2 L | ₹83.1 L | 0.1% | 18.2 | ₹0 | pass |
| advisor_full_switch | ₹42.1 L | ₹83.1 L | 2.8% | 4.9 | ₹0 | fail |
| new_money_only | ₹49.8 L | ₹85.9 L | 0.8% | 18.2 | ₹0 | pass |
| selective_switch | ₹47.8 L | ₹95.5 L | 1.5% | 6.1 | ₹0 | pass |
| tax_smart | ₹48.8 L | ₹96.4 L | 1.5% | 6.1 | ₹0 | pass |
| chunked | ₹42.1 L | ₹83.0 L | 2.8% | 4.9 | ₹0 | fail |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹10,50,000 |
| Exit loads | ₹0 |
| Capital-gains tax | ₹0 |
| FD premature penalty | -₹6,000 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹52 |
| Net invested in PI | ₹10,43,948 |

Naive break-even: never; 
liquidation basis: never within 30 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Old vs new regime

|  | New regime | Old regime |
|---|---|---|
| Income tax this year (no switch) | ₹0 | ₹70,803 |
| Tax on the advisor's switch | ₹0 | ₹0 |

- The new regime costs ₹70,803 less tax a year for this person today.

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_lic | renewal commission on ₹25,000 premium | ₹1,250 |
| -> icici_baf_regular | trail 0.60% of ₹5,93,970 | ₹3,564 |
| -> icici_baf_regular | trail 0.60% of ₹4,49,978 | ₹2,700 |

- Advisor/distributor earns about ₹1,250 a year from what you hold today; after the advisor's proposal about ₹6,264 a year, plus ~₹2,700 first-year term-insurance commission.
- CONFLICT FLAG: the proposal increases what the advisor earns from you.
- Lifetime commission (median path, today's rupees): stay ₹0.1 L, advisor_full_switch ₹10.7 L, new_money_only ₹5.7 L, selective_switch ₹0.1 L, tax_smart ₹0.1 L, chunked ₹10.7 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-10-13 | 2027-28 | ci_fd | FD at maturity | ₹6,00,000 | ₹0 | ₹0 | waiting 10 months avoids the 1.0% penalty |

## Sensitivity

Holds under every sensitivity.

- Flip point for equity_shift: none in the tested range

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