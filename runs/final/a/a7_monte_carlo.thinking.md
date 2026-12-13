# A7 Monte Carlo · run `final/a` · 2026-12-14

## 1. Inputs received
- 6 strategies for a; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.26 Cr ≤ ₹2.51 Cr ≤ ₹5.69 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.02 Cr ≤ ₹3.30 Cr ≤ ₹10.09 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹76.0 L ≤ ₹4.49 Cr ≤ ₹17.75 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹44.0 L ≤ ₹6.38 Cr ≤ ₹31.09 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.58 Cr ≤ ₹3.27 Cr ≤ ₹7.54 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.66 Cr ≤ ₹5.10 Cr ≤ ₹15.24 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.88 Cr ≤ ₹8.32 Cr ≤ ₹30.48 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹2.29 Cr ≤ ₹14.02 Cr ≤ ₹60.83 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.56 Cr ≤ ₹3.22 Cr ≤ ₹7.39 Cr | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.63 Cr ≤ ₹4.99 Cr ≤ ₹14.85 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.82 Cr ≤ ₹8.09 Cr ≤ ₹29.65 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹2.20 Cr ≤ ₹13.60 Cr ≤ ₹59.14 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.58 Cr ≤ ₹3.27 Cr ≤ ₹7.54 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.66 Cr ≤ ₹5.10 Cr ≤ ₹15.24 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.88 Cr ≤ ₹8.32 Cr ≤ ₹30.48 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹2.29 Cr ≤ ₹14.02 Cr ≤ ₹60.83 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.61 Cr ≤ ₹3.30 Cr ≤ ₹7.57 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.67 Cr ≤ ₹5.12 Cr ≤ ₹15.27 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.88 Cr ≤ ₹8.33 Cr ≤ ₹30.49 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹2.30 Cr ≤ ₹14.05 Cr ≤ ₹60.85 Cr | PASS |
| same_fund_direct: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.47 Cr ≤ ₹2.98 Cr ≤ ₹6.86 Cr | PASS |
| same_fund_direct: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.39 Cr ≤ ₹4.34 Cr ≤ ₹13.20 Cr | PASS |
| same_fund_direct: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.37 Cr ≤ ₹6.60 Cr ≤ ₹25.24 Cr | PASS |
| same_fund_direct: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.44 Cr ≤ ₹10.43 Cr ≤ ₹47.77 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹4.32 Cr | ₹4.32 Cr | PASS |
| stay: objective stable across seeds (42 vs 43) | within 9.6% (3x MC error) | 0.53% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 7.1% (3x MC error) | 0.26% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 7.7% (3x MC error) | 0.22% | PASS |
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
| Strategy | age 60 | age 70 | age 80 | age 90 | Chance of running out |
|---|---|---|---|---|---|
| stay | ₹1.26 Cr / ₹2.51 Cr | ₹1.02 Cr / ₹3.30 Cr | ₹76.0 L / ₹4.49 Cr | ₹44.0 L / ₹6.38 Cr | 6.6% |
| advisor_full_switch | ₹1.58 Cr / ₹3.27 Cr | ₹1.66 Cr / ₹5.10 Cr | ₹1.88 Cr / ₹8.32 Cr | ₹2.29 Cr / ₹14.02 Cr | 1.9% |
| new_money_only | ₹1.56 Cr / ₹3.22 Cr | ₹1.63 Cr / ₹4.99 Cr | ₹1.82 Cr / ₹8.09 Cr | ₹2.20 Cr / ₹13.60 Cr | 1.9% |
| selective_switch | ₹1.58 Cr / ₹3.27 Cr | ₹1.66 Cr / ₹5.10 Cr | ₹1.88 Cr / ₹8.32 Cr | ₹2.29 Cr / ₹14.02 Cr | 1.9% |
| tax_smart | ₹1.61 Cr / ₹3.30 Cr | ₹1.67 Cr / ₹5.12 Cr | ₹1.88 Cr / ₹8.33 Cr | ₹2.30 Cr / ₹14.05 Cr | 1.9% |
| same_fund_direct | ₹1.47 Cr / ₹2.98 Cr | ₹1.39 Cr / ₹4.34 Cr | ₹1.37 Cr / ₹6.60 Cr | ₹1.44 Cr / ₹10.43 Cr | 3.2% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹76.0 L | ₹60.5 L | 6.6% | 8.4% |
| advisor_full_switch | ₹1.88 Cr | ₹1.44 Cr | 1.9% | 3.7% |
| new_money_only | ₹1.82 Cr | ₹1.39 Cr | 1.9% | 3.8% |
| selective_switch | ₹1.88 Cr | ₹1.44 Cr | 1.9% | 3.7% |
| tax_smart | ₹1.88 Cr | ₹1.44 Cr | 1.9% | 3.7% |
| same_fund_direct | ₹1.37 Cr | ₹1.15 Cr | 3.2% | 4.4% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
