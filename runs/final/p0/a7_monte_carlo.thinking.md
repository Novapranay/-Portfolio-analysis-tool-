# A7 Monte Carlo · run `final/p0` · 2026-12-14

## 1. Inputs received
- 6 strategies for p0; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.05 Cr ≤ ₹2.56 Cr ≤ ₹3.39 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.68 Cr ≤ ₹2.69 Cr ≤ ₹4.92 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.34 Cr ≤ ₹2.98 Cr ≤ ₹7.26 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹92.4 L ≤ ₹3.44 Cr ≤ ₹11.22 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.14 Cr ≤ ₹2.79 Cr ≤ ₹3.91 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.92 Cr ≤ ₹3.31 Cr ≤ ₹6.41 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.79 Cr ≤ ₹4.28 Cr ≤ ₹10.95 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.71 Cr ≤ ₹5.91 Cr ≤ ₹19.82 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.12 Cr ≤ ₹2.67 Cr ≤ ₹3.56 Cr | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.86 Cr ≤ ₹3.08 Cr ≤ ₹5.66 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.69 Cr ≤ ₹3.85 Cr ≤ ₹9.48 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.52 Cr ≤ ₹5.16 Cr ≤ ₹16.64 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.14 Cr ≤ ₹2.79 Cr ≤ ₹3.92 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.94 Cr ≤ ₹3.32 Cr ≤ ₹6.43 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.82 Cr ≤ ₹4.30 Cr ≤ ₹10.98 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.75 Cr ≤ ₹5.95 Cr ≤ ₹19.85 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.16 Cr ≤ ₹2.81 Cr ≤ ₹3.94 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.95 Cr ≤ ₹3.34 Cr ≤ ₹6.45 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.83 Cr ≤ ₹4.33 Cr ≤ ₹11.03 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.77 Cr ≤ ₹6.00 Cr ≤ ₹19.93 Cr | PASS |
| same_fund_direct: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.12 Cr ≤ ₹2.72 Cr ≤ ₹3.82 Cr | PASS |
| same_fund_direct: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.82 Cr ≤ ₹3.04 Cr ≤ ₹5.87 Cr | PASS |
| same_fund_direct: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹1.58 Cr ≤ ₹3.64 Cr ≤ ₹9.38 Cr | PASS |
| same_fund_direct: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.32 Cr ≤ ₹4.64 Cr ≤ ₹15.60 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹2.82 Cr | ₹2.82 Cr | PASS |
| stay: objective stable across seeds (42 vs 43) | within 2.7% (3x MC error) | 1.05% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 3.2% (3x MC error) | 0.52% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 2.9% (3x MC error) | 0.10% | PASS |
| Best strategy (by the decision rule, ties within the band) agrees under the Student-t model | selective_switch / tax_smart (highest objective) | advisor_full_switch / selective_switch / tax_smart (highest objective) | PASS |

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
| stay | ₹2.05 Cr / ₹2.56 Cr | ₹1.68 Cr / ₹2.69 Cr | ₹1.34 Cr / ₹2.98 Cr | ₹92.4 L / ₹3.44 Cr | 1.2% |
| advisor_full_switch | ₹2.14 Cr / ₹2.79 Cr | ₹1.92 Cr / ₹3.31 Cr | ₹1.79 Cr / ₹4.28 Cr | ₹1.71 Cr / ₹5.91 Cr | 0.4% |
| new_money_only | ₹2.12 Cr / ₹2.67 Cr | ₹1.86 Cr / ₹3.08 Cr | ₹1.69 Cr / ₹3.85 Cr | ₹1.52 Cr / ₹5.16 Cr | 0.5% |
| selective_switch | ₹2.14 Cr / ₹2.79 Cr | ₹1.94 Cr / ₹3.32 Cr | ₹1.82 Cr / ₹4.30 Cr | ₹1.75 Cr / ₹5.95 Cr | 0.3% |
| tax_smart | ₹2.16 Cr / ₹2.81 Cr | ₹1.95 Cr / ₹3.34 Cr | ₹1.83 Cr / ₹4.33 Cr | ₹1.77 Cr / ₹6.00 Cr | 0.3% |
| same_fund_direct | ₹2.12 Cr / ₹2.72 Cr | ₹1.82 Cr / ₹3.04 Cr | ₹1.58 Cr / ₹3.64 Cr | ₹1.32 Cr / ₹4.64 Cr | 0.6% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹1.34 Cr | ₹1.24 Cr | 1.2% | 1.4% |
| advisor_full_switch | ₹1.79 Cr | ₹1.61 Cr | 0.4% | 0.8% |
| new_money_only | ₹1.69 Cr | ₹1.53 Cr | 0.5% | 0.8% |
| selective_switch | ₹1.82 Cr | ₹1.64 Cr | 0.3% | 0.8% |
| tax_smart | ₹1.83 Cr | ₹1.64 Cr | 0.3% | 0.7% |
| same_fund_direct | ₹1.58 Cr | ₹1.47 Cr | 0.6% | 1.0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
