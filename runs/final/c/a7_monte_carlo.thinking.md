# A7 Monte Carlo · run `final/c` · 2026-12-14

## 1. Inputs received
- 6 strategies for c; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹7.75 Cr ≤ ₹10.95 Cr ≤ ₹17.50 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹7.47 Cr ≤ ₹13.60 Cr ≤ ₹28.92 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹7.51 Cr ≤ ₹17.73 Cr ≤ ₹48.95 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹7.78 Cr ≤ ₹24.04 Cr ≤ ₹83.66 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹8.42 Cr ≤ ₹12.23 Cr ≤ ₹19.89 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹8.64 Cr ≤ ₹16.74 Cr ≤ ₹36.80 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹9.73 Cr ≤ ₹25.02 Cr ≤ ₹70.95 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹11.69 Cr ≤ ₹39.57 Cr ≤ ₹139.46 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹8.32 Cr ≤ ₹12.00 Cr ≤ ₹19.35 Cr | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹8.36 Cr ≤ ₹16.01 Cr ≤ ₹35.01 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹9.16 Cr ≤ ₹23.31 Cr ≤ ₹65.87 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹10.60 Cr ≤ ₹35.94 Cr ≤ ₹127.36 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹8.41 Cr ≤ ₹12.20 Cr ≤ ₹19.83 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹8.55 Cr ≤ ₹16.54 Cr ≤ ₹36.48 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹9.54 Cr ≤ ₹24.55 Cr ≤ ₹69.95 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹11.26 Cr ≤ ₹38.45 Cr ≤ ₹136.61 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹8.45 Cr ≤ ₹12.27 Cr ≤ ₹19.96 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹8.60 Cr ≤ ₹16.66 Cr ≤ ₹36.77 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹9.60 Cr ≤ ₹24.68 Cr ≤ ₹70.47 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹11.35 Cr ≤ ₹38.71 Cr ≤ ₹137.69 Cr | PASS |
| same_fund_direct: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹8.16 Cr ≤ ₹11.72 Cr ≤ ₹19.11 Cr | PASS |
| same_fund_direct: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹8.36 Cr ≤ ₹15.63 Cr ≤ ₹34.12 Cr | PASS |
| same_fund_direct: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹9.11 Cr ≤ ₹22.13 Cr ≤ ₹62.57 Cr | PASS |
| same_fund_direct: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹10.39 Cr ≤ ₹32.90 Cr ≤ ₹116.27 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹16.82 Cr | ₹16.82 Cr | PASS |
| stay: objective stable across seeds (42 vs 43) | within 3.3% (3x MC error) | 0.84% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 3.6% (3x MC error) | 0.40% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 3.7% (3x MC error) | 0.48% | PASS |
| Best strategy (by the decision rule, ties within the band) agrees under the Student-t model | advisor_full_switch / selective_switch / tax_smart (highest objective) | advisor_full_switch / same_fund_direct (highest objective) | PASS |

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
| Strategy | age 60 | age 70 | age 80 | age 90 | Chance of running out |
|---|---|---|---|---|---|
| stay | ₹7.75 Cr / ₹10.95 Cr | ₹7.47 Cr / ₹13.60 Cr | ₹7.51 Cr / ₹17.73 Cr | ₹7.78 Cr / ₹24.04 Cr | 0.0% |
| advisor_full_switch | ₹8.42 Cr / ₹12.23 Cr | ₹8.64 Cr / ₹16.74 Cr | ₹9.73 Cr / ₹25.02 Cr | ₹11.69 Cr / ₹39.57 Cr | 0.0% |
| new_money_only | ₹8.32 Cr / ₹12.00 Cr | ₹8.36 Cr / ₹16.01 Cr | ₹9.16 Cr / ₹23.31 Cr | ₹10.60 Cr / ₹35.94 Cr | 0.0% |
| selective_switch | ₹8.41 Cr / ₹12.20 Cr | ₹8.55 Cr / ₹16.54 Cr | ₹9.54 Cr / ₹24.55 Cr | ₹11.26 Cr / ₹38.45 Cr | 0.0% |
| tax_smart | ₹8.45 Cr / ₹12.27 Cr | ₹8.60 Cr / ₹16.66 Cr | ₹9.60 Cr / ₹24.68 Cr | ₹11.35 Cr / ₹38.71 Cr | 0.0% |
| same_fund_direct | ₹8.16 Cr / ₹11.72 Cr | ₹8.36 Cr / ₹15.63 Cr | ₹9.11 Cr / ₹22.13 Cr | ₹10.39 Cr / ₹32.90 Cr | 0.0% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹7.51 Cr | ₹6.83 Cr | 0.0% | 0.0% |
| advisor_full_switch | ₹9.73 Cr | ₹8.11 Cr | 0.0% | 0.0% |
| new_money_only | ₹9.16 Cr | ₹7.65 Cr | 0.0% | 0.0% |
| selective_switch | ₹9.54 Cr | ₹7.86 Cr | 0.0% | 0.0% |
| tax_smart | ₹9.60 Cr | ₹7.91 Cr | 0.0% | 0.0% |
| same_fund_direct | ₹9.11 Cr | ₹8.27 Cr | 0.0% | 0.0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
