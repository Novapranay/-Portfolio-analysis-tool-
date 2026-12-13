# A7 Monte Carlo · run `final/b_ops` · 2026-12-14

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹49.2 L ≤ ₹55.3 L ≤ ₹61.7 L | PASS |
| stay: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹55.2 L ≤ ₹64.0 L ≤ ₹75.4 L | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹70.5 L ≤ ₹83.5 L ≤ ₹1.03 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹93.2 L ≤ ₹1.13 Cr ≤ ₹1.48 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.20 Cr ≤ ₹1.50 Cr ≤ ₹2.10 Cr | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹40.6 L ≤ ₹56.5 L ≤ ₹88.4 L | PASS |
| advisor_full_switch: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹44.0 L ≤ ₹62.3 L ≤ ₹100.0 L | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹54.1 L ≤ ₹81.6 L ≤ ₹1.49 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹70.3 L ≤ ₹1.12 Cr ≤ ₹2.33 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹90.5 L ≤ ₹1.50 Cr ≤ ₹3.54 Cr | PASS |
| new_money_only: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹43.2 L ≤ ₹49.7 L ≤ ₹57.5 L | PASS |
| new_money_only: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹49.6 L ≤ ₹64.0 L ≤ ₹89.3 L | PASS |
| new_money_only: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹61.3 L ≤ ₹83.8 L ≤ ₹1.33 Cr | PASS |
| new_money_only: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹79.8 L ≤ ₹1.15 Cr ≤ ₹2.08 Cr | PASS |
| new_money_only: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.03 Cr ≤ ₹1.54 Cr ≤ ₹3.14 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹43.5 L ≤ ₹60.0 L ≤ ₹90.7 L | PASS |
| selective_switch: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹47.1 L ≤ ₹66.2 L ≤ ₹1.04 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹58.2 L ≤ ₹89.0 L ≤ ₹1.62 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹76.0 L ≤ ₹1.25 Cr ≤ ₹2.68 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹98.5 L ≤ ₹1.73 Cr ≤ ₹4.26 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹44.2 L ≤ ₹61.2 L ≤ ₹92.0 L | PASS |
| tax_smart: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹47.9 L ≤ ₹67.7 L ≤ ₹1.05 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹59.6 L ≤ ₹91.0 L ≤ ₹1.64 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹78.0 L ≤ ₹1.28 Cr ≤ ₹2.70 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹1.01 Cr ≤ ₹1.76 Cr ≤ ₹4.27 Cr | PASS |
| chunked: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹40.7 L ≤ ₹56.5 L ≤ ₹88.1 L | PASS |
| chunked: percentiles ordered at 62 | P10 ≤ P50 ≤ P90 | ₹44.0 L ≤ ₹62.3 L ≤ ₹99.5 L | PASS |
| chunked: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹54.1 L ≤ ₹81.6 L ≤ ₹1.49 Cr | PASS |
| chunked: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹70.3 L ≤ ₹1.12 Cr ≤ ₹2.32 Cr | PASS |
| chunked: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹90.6 L ≤ ₹1.50 Cr ≤ ₹3.53 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹1.11 Cr | ₹1.11 Cr | PASS |
| stay: objective stable across seeds (42 vs 43) | within 2.0% (3x MC error) | 0.12% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 2.0% (3x MC error) | 0.35% | PASS |
| new_money_only: objective stable across seeds (42 vs 43) | within 2.0% (3x MC error) | 0.13% | PASS |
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
| stay | ₹49.2 L / ₹55.3 L | ₹55.2 L / ₹64.0 L | ₹70.5 L / ₹83.5 L | ₹93.2 L / ₹1.13 Cr | ₹1.20 Cr / ₹1.50 Cr | 0.0% |
| advisor_full_switch | ₹40.6 L / ₹56.5 L | ₹44.0 L / ₹62.3 L | ₹54.1 L / ₹81.6 L | ₹70.3 L / ₹1.12 Cr | ₹90.5 L / ₹1.50 Cr | 0.0% |
| new_money_only | ₹43.2 L / ₹49.7 L | ₹49.6 L / ₹64.0 L | ₹61.3 L / ₹83.8 L | ₹79.8 L / ₹1.15 Cr | ₹1.03 Cr / ₹1.54 Cr | 0.0% |
| selective_switch | ₹43.5 L / ₹60.0 L | ₹47.1 L / ₹66.2 L | ₹58.2 L / ₹89.0 L | ₹76.0 L / ₹1.25 Cr | ₹98.5 L / ₹1.73 Cr | 0.0% |
| tax_smart | ₹44.2 L / ₹61.2 L | ₹47.9 L / ₹67.7 L | ₹59.6 L / ₹91.0 L | ₹78.0 L / ₹1.28 Cr | ₹1.01 Cr / ₹1.76 Cr | 0.0% |
| chunked | ₹40.7 L / ₹56.5 L | ₹44.0 L / ₹62.3 L | ₹54.1 L / ₹81.6 L | ₹70.3 L / ₹1.12 Cr | ₹90.6 L / ₹1.50 Cr | 0.0% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹93.2 L | ₹99.2 L | 0.0% | 0.0% |
| advisor_full_switch | ₹70.3 L | ₹71.2 L | 0.0% | 0.0% |
| new_money_only | ₹79.8 L | ₹81.4 L | 0.0% | 0.0% |
| selective_switch | ₹76.0 L | ₹76.9 L | 0.0% | 0.0% |
| tax_smart | ₹78.0 L | ₹79.0 L | 0.0% | 0.0% |
| chunked | ₹70.3 L | ₹71.2 L | 0.0% | 0.0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
