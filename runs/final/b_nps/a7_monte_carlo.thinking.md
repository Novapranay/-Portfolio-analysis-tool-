# A7 Monte Carlo · run `final/b_nps` · 2026-12-14

## 1. Inputs received
- 6 strategies for b; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹1.02 Cr ≤ ₹1.14 Cr ≤ ₹1.27 Cr | PASS |
| stay: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹84.7 L ≤ ₹96.9 L ≤ ₹1.11 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹75.7 L ≤ ₹93.5 L ≤ ₹1.16 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹58.2 L ≤ ₹83.1 L ≤ ₹1.19 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹34.2 L ≤ ₹66.3 L ≤ ₹1.19 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹96.2 L ≤ ₹1.16 Cr ≤ ₹1.49 Cr | PASS |
| advisor_full_switch: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹74.8 L ≤ ₹95.4 L ≤ ₹1.34 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹62.4 L ≤ ₹92.3 L ≤ ₹1.59 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹42.1 L ≤ ₹83.1 L ≤ ₹1.93 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹15.7 L ≤ ₹68.3 L ≤ ₹2.36 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹96.5 L ≤ ₹1.09 Cr ≤ ₹1.22 Cr | PASS |
| new_money_only: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹80.1 L ≤ ₹97.1 L ≤ ₹1.23 Cr | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹68.9 L ≤ ₹94.5 L ≤ ₹1.43 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹49.8 L ≤ ₹85.9 L ≤ ₹1.70 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹24.8 L ≤ ₹71.9 L ≤ ₹2.03 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹99.1 L ≤ ₹1.20 Cr ≤ ₹1.52 Cr | PASS |
| selective_switch: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹78.0 L ≤ ₹99.3 L ≤ ₹1.38 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹66.7 L ≤ ₹99.4 L ≤ ₹1.71 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹47.8 L ≤ ₹95.5 L ≤ ₹2.25 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹23.5 L ≤ ₹87.1 L ≤ ₹2.97 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹99.9 L ≤ ₹1.21 Cr ≤ ₹1.53 Cr | PASS |
| tax_smart: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹78.9 L ≤ ₹1.01 Cr ≤ ₹1.39 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹67.8 L ≤ ₹1.01 Cr ≤ ₹1.72 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹48.8 L ≤ ₹96.4 L ≤ ₹2.25 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹24.3 L ≤ ₹87.5 L ≤ ₹2.97 Cr | PASS |
| chunked: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹96.2 L ≤ ₹1.16 Cr ≤ ₹1.49 Cr | PASS |
| chunked: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹74.9 L ≤ ₹95.4 L ≤ ₹1.33 Cr | PASS |
| chunked: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹62.4 L ≤ ₹92.4 L ≤ ₹1.59 Cr | PASS |
| chunked: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹42.1 L ≤ ₹83.0 L ≤ ₹1.93 Cr | PASS |
| chunked: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹15.9 L ≤ ₹68.3 L ≤ ₹2.35 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹79.7 L | ₹79.7 L | PASS |
| stay: objective stable across seeds (42 vs 43) | within 2.0% (3x MC error) | 0.02% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 2.8% (3x MC error) | 0.78% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 2.2% (3x MC error) | 0.11% | PASS |
| Best strategy (by the decision rule, ties within the band) agrees under the Student-t model | stay (highest objective) | stay (highest objective) | PASS |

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
| Strategy | age 60 | age 62 | age 70 | age 80 | age 90 | Chance of running out |
|---|---|---|---|---|---|---|
| stay | ₹1.02 Cr / ₹1.14 Cr | ₹84.7 L / ₹96.9 L | ₹75.7 L / ₹93.5 L | ₹58.2 L / ₹83.1 L | ₹34.2 L / ₹66.3 L | 0.1% |
| advisor_full_switch | ₹96.2 L / ₹1.16 Cr | ₹74.8 L / ₹95.4 L | ₹62.4 L / ₹92.3 L | ₹42.1 L / ₹83.1 L | ₹15.7 L / ₹68.3 L | 2.8% |
| new_money_only | ₹96.5 L / ₹1.09 Cr | ₹80.1 L / ₹97.1 L | ₹68.9 L / ₹94.5 L | ₹49.8 L / ₹85.9 L | ₹24.8 L / ₹71.9 L | 0.8% |
| selective_switch | ₹99.1 L / ₹1.20 Cr | ₹78.0 L / ₹99.3 L | ₹66.7 L / ₹99.4 L | ₹47.8 L / ₹95.5 L | ₹23.5 L / ₹87.1 L | 1.5% |
| tax_smart | ₹99.9 L / ₹1.21 Cr | ₹78.9 L / ₹1.01 Cr | ₹67.8 L / ₹1.01 Cr | ₹48.8 L / ₹96.4 L | ₹24.3 L / ₹87.5 L | 1.5% |
| chunked | ₹96.2 L / ₹1.16 Cr | ₹74.9 L / ₹95.4 L | ₹62.4 L / ₹92.4 L | ₹42.1 L / ₹83.0 L | ₹15.9 L / ₹68.3 L | 2.8% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹58.2 L | ₹68.0 L | 0.1% | 0.0% |
| advisor_full_switch | ₹42.1 L | ₹44.9 L | 2.8% | 0.5% |
| new_money_only | ₹49.8 L | ₹53.9 L | 0.8% | 0.0% |
| selective_switch | ₹47.8 L | ₹50.3 L | 1.5% | 0.1% |
| tax_smart | ₹48.8 L | ₹51.5 L | 1.5% | 0.1% |
| chunked | ₹42.1 L | ₹44.8 L | 2.8% | 0.5% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
