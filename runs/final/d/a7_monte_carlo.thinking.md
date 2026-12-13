# A7 Monte Carlo · run `final/d` · 2026-12-14

## 1. Inputs received
- 5 strategies for d; 20,000 paths, seed 42, model bootstrap (12-month blocks); history 2010-07-31 to 2026-11-30 (197 months).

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
| stay: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.76 Cr ≤ ₹2.76 Cr ≤ ₹2.76 Cr | PASS |
| stay: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.88 Cr ≤ ₹2.24 Cr ≤ ₹2.78 Cr | PASS |
| stay: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹44.7 L ≤ ₹98.3 L ≤ ₹1.98 Cr | PASS |
| stay: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹0.0 L ≤ ₹0.0 L ≤ ₹62.7 L | PASS |
| advisor_full_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.73 Cr ≤ ₹2.73 Cr ≤ ₹2.73 Cr | PASS |
| advisor_full_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.52 Cr ≤ ₹2.57 Cr ≤ ₹4.60 Cr | PASS |
| advisor_full_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹8.8 L ≤ ₹1.62 Cr ≤ ₹5.50 Cr | PASS |
| advisor_full_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹0.0 L ≤ ₹21.9 L ≤ ₹6.14 Cr | PASS |
| selective_switch: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.74 Cr ≤ ₹2.74 Cr ≤ ₹2.74 Cr | PASS |
| selective_switch: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.73 Cr ≤ ₹2.79 Cr ≤ ₹4.81 Cr | PASS |
| selective_switch: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹44.5 L ≤ ₹2.11 Cr ≤ ₹6.32 Cr | PASS |
| selective_switch: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹0.0 L ≤ ₹99.6 L ≤ ₹8.01 Cr | PASS |
| tax_smart: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.76 Cr ≤ ₹2.76 Cr ≤ ₹2.76 Cr | PASS |
| tax_smart: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.76 Cr ≤ ₹2.80 Cr ≤ ₹4.77 Cr | PASS |
| tax_smart: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹47.1 L ≤ ₹2.13 Cr ≤ ₹6.31 Cr | PASS |
| tax_smart: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹0.0 L ≤ ₹1.02 Cr ≤ ₹7.96 Cr | PASS |
| same_fund_direct: percentiles ordered at 60 | P10 ≤ P50 ≤ P90 | ₹2.76 Cr ≤ ₹2.76 Cr ≤ ₹2.76 Cr | PASS |
| same_fund_direct: percentiles ordered at 70 | P10 ≤ P50 ≤ P90 | ₹1.77 Cr ≤ ₹2.83 Cr ≤ ₹4.80 Cr | PASS |
| same_fund_direct: percentiles ordered at 80 | P10 ≤ P50 ≤ P90 | ₹49.7 L ≤ ₹2.18 Cr ≤ ₹6.44 Cr | PASS |
| same_fund_direct: percentiles ordered at 90 | P10 ≤ P50 ≤ P90 | ₹0.0 L ≤ ₹1.13 Cr ≤ ₹8.30 Cr | PASS |
| Zero volatility: median = deterministic projection | ₹91.2 L | ₹91.2 L | PASS |
| stay: objective stable across seeds (42 vs 43) | within 4.6% (3x MC error) | 0.59% | PASS |
| advisor_full_switch: objective stable across seeds (42 vs 43) | within 48.2% (3x MC error) | 2.85% | PASS |
| selective_switch: objective stable across seeds (42 vs 43) | within 10.8% (3x MC error) | 0.55% | PASS |
| Best strategy (by the decision rule, ties within the band) agrees under the Student-t model | same_fund_direct (lowest ruin (none within limit)) | same_fund_direct / tax_smart (lowest ruin (none within limit)) | PASS |

## 5. Output summary
- Summaries for 5 strategies -> `a7_monte_carlo.output.json`.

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
| stay | ₹2.76 Cr / ₹2.76 Cr | ₹1.88 Cr / ₹2.24 Cr | ₹44.7 L / ₹98.3 L | ₹0.0 L / ₹0.0 L | 80.3% |
| advisor_full_switch | ₹2.73 Cr / ₹2.73 Cr | ₹1.52 Cr / ₹2.57 Cr | ₹8.8 L / ₹1.62 Cr | ₹0.0 L / ₹21.9 L | 46.1% |
| selective_switch | ₹2.74 Cr / ₹2.74 Cr | ₹1.73 Cr / ₹2.79 Cr | ₹44.5 L / ₹2.11 Cr | ₹0.0 L / ₹99.6 L | 33.8% |
| tax_smart | ₹2.76 Cr / ₹2.76 Cr | ₹1.76 Cr / ₹2.80 Cr | ₹47.1 L / ₹2.13 Cr | ₹0.0 L / ₹1.02 Cr | 33.2% |
| same_fund_direct | ₹2.76 Cr / ₹2.76 Cr | ₹1.77 Cr / ₹2.83 Cr | ₹49.7 L / ₹2.18 Cr | ₹0.0 L / ₹1.13 Cr | 32.0% |

## Check model: Student-t (fat tails) vs bootstrap
| Strategy | Objective (bootstrap) | Objective (Student-t) | Ruin (bootstrap) | Ruin (Student-t) |
|---|---|---|---|---|
| stay | ₹44.7 L | ₹47.5 L | 80.3% | 79.7% |
| advisor_full_switch | ₹8.8 L | ₹2.8 L | 46.1% | 46.8% |
| selective_switch | ₹44.5 L | ₹37.0 L | 33.8% | 35.1% |
| tax_smart | ₹47.1 L | ₹39.8 L | 33.2% | 34.6% |
| same_fund_direct | ₹49.7 L | ₹42.2 L | 32.0% | 33.6% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] With volatility set to zero, P50 equals the deterministic projection.
- [ ] Two seeds differ by under 1% on P50 and under 1 percentage point on ruin.
- [ ] P10 is below P50, which is below P90, at every age.
- [ ] Withdrawals rise with inflation each year in a sample path.
