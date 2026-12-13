# A7 Monte Carlo · run `final/e` · 2026-12-14

## 1. Inputs received
- 6 strategies for e; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

## 2. Assumptions made
- Long-run gross returns (settings.yaml): equity 11.5%, hybrid 9.5%, debt 7.2%, liquid 6.2%, gold 8.0%, inflation 5.0%; active alpha 0.0%. *(set in `config/settings.yaml (cma)`)*
- Tax slabs and the ₹1.25 lakh exemption rise with inflation (rates computed on today's-rupee incomes).
- Retirement withdrawals are taken pro-rata from every liquid holding, grossed up for the tax on the gain inside each rupee sold. A path is 'ruined' when liquid money cannot pay the month's spending.
- Wealth is reported AFTER the tax you would pay if you cashed everything out, in today's rupees, excluding the house/plot (property is reported separately).

## 3. Reasoning steps
1. Historical active-fund alpha (ICICI large cap, gross of its fee, vs Nifty 50): 3.41% a year over 2010-2026. The base case uses 0.0%; A9 tests ±1% and finds the alpha at which the answer flips.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹10.32 Cr ≤ ₹18.17 Cr ≤ ₹46.61 Cr | PASS |
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹10.17 Cr ≤ ₹22.69 Cr ≤ ₹79.07 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹11.17 Cr ≤ ₹39.40 Cr ≤ ₹243.02 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹13.65 Cr ≤ ₹73.60 Cr ≤ ₹747.27 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹18.74 Cr ≤ ₹149.18 Cr ≤ ₹2336.69 Cr | PASS |
| advisor_full_switch: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹11.00 Cr ≤ ₹19.22 Cr ≤ ₹47.97 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹11.34 Cr ≤ ₹24.76 Cr ≤ ₹82.27 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹13.90 Cr ≤ ₹45.53 Cr ≤ ₹253.48 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹18.88 Cr ≤ ₹88.58 Cr ≤ ₹773.33 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹28.44 Cr ≤ ₹185.10 Cr ≤ ₹2401.09 Cr | PASS |
| new_money_only: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹10.78 Cr ≤ ₹18.83 Cr ≤ ₹47.46 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹10.97 Cr ≤ ₹24.07 Cr ≤ ₹81.16 Cr | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹13.11 Cr ≤ ₹43.54 Cr ≤ ₹249.09 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹17.31 Cr ≤ ₹83.42 Cr ≤ ₹761.71 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹25.49 Cr ≤ ₹173.28 Cr ≤ ₹2375.88 Cr | PASS |
| selective_switch: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹11.01 Cr ≤ ₹19.23 Cr ≤ ₹47.96 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹11.34 Cr ≤ ₹24.76 Cr ≤ ₹82.27 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹13.90 Cr ≤ ₹45.53 Cr ≤ ₹253.39 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹18.87 Cr ≤ ₹88.57 Cr ≤ ₹773.32 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹28.43 Cr ≤ ₹185.00 Cr ≤ ₹2400.84 Cr | PASS |
| tax_smart: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹11.03 Cr ≤ ₹19.25 Cr ≤ ₹47.99 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹11.35 Cr ≤ ₹24.78 Cr ≤ ₹82.26 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹13.91 Cr ≤ ₹45.52 Cr ≤ ₹253.32 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹18.89 Cr ≤ ₹88.59 Cr ≤ ₹773.35 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹28.45 Cr ≤ ₹185.01 Cr ≤ ₹2401.06 Cr | PASS |
| same_fund_direct: percentiles ordered at 55 | P10 ≤ P50 ≤ P90 | ₹10.67 Cr ≤ ₹18.72 Cr ≤ ₹47.33 Cr | PASS |
| same_fund_direct: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹10.76 Cr ≤ ₹23.74 Cr ≤ ₹80.75 Cr | PASS |
| same_fund_direct: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹12.42 Cr ≤ ₹42.55 Cr ≤ ₹247.89 Cr | PASS |
| same_fund_direct: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹16.20 Cr ≤ ₹81.23 Cr ≤ ₹757.91 Cr | PASS |
| same_fund_direct: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹23.36 Cr ≤ ₹168.39 Cr ≤ ₹2365.90 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹64.62 Cr | ₹64.62 Cr | PASS |
| stay: objective stable across seeds (42 vs 43) | within 7.0% (3x MC error) | 1.95% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 5.3% (3x MC error) | 2.98% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 5.3% (3x MC error) | 1.97% | PASS |
| Best strategy (by the decision rule, ties within the band) agrees under the Student-t model | advisor_full_switch / selective_switch / tax_smart (highest objective) | advisor_full_switch / selective_switch / tax_smart (highest objective) | PASS |

## 5. Output summary
- Summaries for 6 strategies -> `a7_monte_carlo.output.json`.

## 6. Warnings and open issues
- 5.6% of the inflation history is synthetic (2026 fill).

## Return drivers: history vs what the simulation uses
| Driver | Historical growth a year (gross) | Simulated (shifted) | Volatility |
|---|---|---|---|
| equity | 11.4% | 11.5% | 16.8% |
| hybrid | 13.9% | 9.5% | 15.6% |
| debt | 8.5% | 7.2% | 2.0% |
| liquid | 7.3% | 6.3% | 0.5% |
| gold | 11.8% | 8.0% | 16.2% |
| inflation | 5.9% | 5.0% | 0.7% |
| resid | - | 0.0% | 3.4% |

## Correlations kept by the bootstrap
|  | equity | hybrid | debt | liquid | gold | inflation | resid |
|---|---|---|---|---|---|---|---|
| equity | 1.0 | 0.92 | 0.23 | -0.05 | -0.19 | -0.01 | -0.39 |
| hybrid | 0.92 | 1.0 | 0.23 | -0.03 | -0.21 | -0.01 | -0.18 |
| debt | 0.23 | 0.23 | 1.0 | 0.31 | -0.15 | 0.08 | -0.08 |
| liquid | -0.05 | -0.03 | 0.31 | 1.0 | -0.05 | 0.31 | 0.09 |
| gold | -0.19 | -0.21 | -0.15 | -0.05 | 1.0 | -0.05 | 0.04 |
| inflation | -0.01 | -0.01 | 0.08 | 0.31 | -0.05 | 1.0 | 0.13 |
| resid | -0.39 | -0.18 | -0.08 | 0.09 | 0.04 | 0.13 | 1.0 |

## Real after-tax financial wealth, P10 / P50 (today's rupees)
| Strategy | age 55 | age 60 | age 70 | age 80 | age 90 | Chance of running out |
|---|---|---|---|---|---|---|
| stay | ₹10.32 Cr / ₹18.17 Cr | ₹10.17 Cr / ₹22.69 Cr | ₹11.17 Cr / ₹39.40 Cr | ₹13.65 Cr / ₹73.60 Cr | ₹18.74 Cr / ₹149.18 Cr | 1.7% |
| advisor_full_switch | ₹11.00 Cr / ₹19.22 Cr | ₹11.34 Cr / ₹24.76 Cr | ₹13.90 Cr / ₹45.53 Cr | ₹18.88 Cr / ₹88.58 Cr | ₹28.44 Cr / ₹185.10 Cr | 0.4% |
| new_money_only | ₹10.78 Cr / ₹18.83 Cr | ₹10.97 Cr / ₹24.07 Cr | ₹13.11 Cr / ₹43.54 Cr | ₹17.31 Cr / ₹83.42 Cr | ₹25.49 Cr / ₹173.28 Cr | 0.5% |
| selective_switch | ₹11.01 Cr / ₹19.23 Cr | ₹11.34 Cr / ₹24.76 Cr | ₹13.90 Cr / ₹45.53 Cr | ₹18.87 Cr / ₹88.57 Cr | ₹28.43 Cr / ₹185.00 Cr | 0.4% |
| tax_smart | ₹11.03 Cr / ₹19.25 Cr | ₹11.35 Cr / ₹24.78 Cr | ₹13.91 Cr / ₹45.52 Cr | ₹18.89 Cr / ₹88.59 Cr | ₹28.45 Cr / ₹185.01 Cr | 0.4% |
| same_fund_direct | ₹10.67 Cr / ₹18.72 Cr | ₹10.76 Cr / ₹23.74 Cr | ₹12.42 Cr / ₹42.55 Cr | ₹16.20 Cr / ₹81.23 Cr | ₹23.36 Cr / ₹168.39 Cr | 0.8% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹13.65 Cr | ₹11.81 Cr | 1.7% | 3.2% |
| advisor_full_switch | ₹18.88 Cr | ₹15.94 Cr | 0.4% | 1.2% |
| new_money_only | ₹17.31 Cr | ₹14.65 Cr | 0.5% | 1.5% |
| selective_switch | ₹18.87 Cr | ₹15.95 Cr | 0.4% | 1.2% |
| tax_smart | ₹18.89 Cr | ₹15.98 Cr | 0.4% | 1.2% |
| same_fund_direct | ₹16.20 Cr | ₹14.08 Cr | 0.8% | 1.8% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
