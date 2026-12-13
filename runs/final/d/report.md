# D Retired entrepreneur, 60: same_fund_direct

Case `d` | regime new | valuation 2026-12-13 | audit **PASSED**

## Recommendation

- No strategy passes every gate. Among those that keep liquidity and life cover, same_fund_direct has the lowest chance of running out (32.0%). The real fix is spending or income, not a product switch (the sustainable spending level is reported below).

## Strategies

| Strategy | P10 at 80 | Median at 80 | Ruin | Liquidity (m) | Tax today | Gates |
|---|---|---|---|---|---|---|
| stay | ₹44.7 L | ₹98.3 L | 80.3% | 120.0 | ₹0 | fail |
| advisor_full_switch | ₹8.8 L | ₹1.62 Cr | 46.1% | 0.0 | ₹4,22,643 | fail |
| selective_switch | ₹44.5 L | ₹2.11 Cr | 33.8% | 12.1 | ₹0 | fail |
| tax_smart | ₹47.1 L | ₹2.13 Cr | 33.2% | 12.2 | ₹0 | fail |
| same_fund_direct | ₹49.7 L | ₹2.18 Cr | 32.0% | 12.2 | ₹1,48,143 | fail |

![strategies](figures/strategies.png)

![fan](figures/fan.png)

## The advisor's switch: what it costs

| Step | Amount |
|---|---|
| Gross value switched | ₹2,49,50,000 |
| Exit loads | ₹0 |
| Capital-gains tax | -₹4,22,643 |
| FD premature penalty | -₹1,80,000 |
| Gold buy-back deduction | -₹30,000 |
| STT + stamp duty | -₹1,256 |
| Net invested in PI | ₹2,43,16,101 |

Naive break-even 4.4 years; 
liquidation basis 3.2 years.

![waterfall](figures/waterfall.png)

![breakeven](figures/breakeven.png)

## Back-test

![backtest](figures/backtest.png)

## Old vs new regime

|  | New regime | Old regime |
|---|---|---|
| Income tax this year (no switch) | ₹4,12,152 | ₹6,27,952 |
| Tax on the advisor's switch | ₹4,22,643 | ₹4,44,223 |

- The new regime costs ₹2,15,800 less tax a year for this person today.

## Advisor commission meter

| Item | Basis | Per year |
|---|---|---|
| ci_lic | renewal commission on ₹1,00,000 premium | ₹5,000 |
| ci_equity_regular | trail 0.70% of ₹40,00,000 | ₹28,000 |
| -> icici_baf_regular | trail 0.60% of ₹1,78,19,109 | ₹1,06,915 |
| -> icici_baf_regular | trail 0.60% of ₹19,49,902 | ₹11,699 |
| -> icici_baf_regular | trail 0.60% of ₹36,83,295 | ₹22,100 |
| -> nippon_goldbees_etf | trail 0.00% of ₹8,63,794 | ₹0 |

- Advisor/distributor earns about ₹33,000 a year from what you hold today; after the advisor's proposal about ₹1,40,714 a year.
- CONFLICT FLAG: the proposal increases what the advisor earns from you.
- Lifetime commission (median path, today's rupees): stay ₹6.1 L, advisor_full_switch ₹32.8 L, selective_switch ₹8.8 L, tax_smart ₹8.8 L, same_fund_direct ₹0.3 L.

## Tax-smart exit calendar

| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2027-06-13 | 2027-28 | ci_fd | FD at maturity | ₹1,80,00,000 | ₹0 | ₹0 | waiting 6 months avoids the 1.0% penalty |

## Sensitivity

Holds under every sensitivity.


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