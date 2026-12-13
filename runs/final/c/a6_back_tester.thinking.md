# A6 Back-tester · run `final/c` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_flexi_regular 1y: largest CI CAGR in any window 80.9% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_flexi_regular 1y: largest PI CAGR in any window 72.2% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
4. ci_flexi_regular: ppfas_flexi_regular vs uti_nifty50_direct 100%: the switch (after its 8.25% cost and exit tax) won in 0% of 43 rolling windows of the longest length available; median advantage -180.1% of today's value.
5. ci_fd: FD 7.2% (post-tax) vs kotak_arbitrage_direct 50% + hdfc_liquid_direct 50%: the switch (after its 1.00% cost and exit tax) won in 100% of 47 rolling windows of the longest length available; median advantage 5.4% of today's value.
6. ci_gold_physical 1y: largest CI CAGR in any window 98.0% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
7. ci_gold_physical 1y: largest PI CAGR in any window 97.5% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
8. ci_gold_physical 3y: largest CI CAGR in any window 40.6% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
9. ci_gold_physical 3y: largest PI CAGR in any window 40.8% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
10. ci_gold_physical: physical gold (price - storage) vs nippon_goldbees_etf 100%: the switch (after its 14.00% cost and exit tax) won in 0% of 91 rolling windows of the longest length available; median advantage -26.1% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_flexi_regular 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 30.3% | PASS |
| ci_flexi_regular 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 23.4% | PASS |
| ci_flexi_regular 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 20.2% | PASS |
| ci_flexi_regular 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 14.8% | PASS |
| ci_fd 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 4.8% | PASS |
| ci_fd 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 8.2% | PASS |
| ci_fd 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 4.8% | PASS |
| ci_fd 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 6.8% | PASS |
| ci_gold_physical 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 27.1% | PASS |
| ci_gold_physical 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 26.4% | PASS |
| ci_gold_physical 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 18.9% | PASS |
| ci_gold_physical 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 18.5% | PASS |

## 5. Output summary
- Back-test for 3 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- Honest result for ci_flexi_regular: over 43 rolling windows the switch won only 0% of the time. The stand-in active fund is one of the better large-cap funds (survivorship: we picked a fund that still exists and did well). Most active large-cap funds lag the index (SPIVA India), which is why A7 uses zero alpha as the base case and tests ±1%.

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_flexi_regular | 1y | 151 | 15.7% | 11.6% | -23% | -29% | 10% | -6.5% | -24.1% | 10 m | 0% |
| ci_flexi_regular | 3y | 127 | 18.2% | 13.0% | -23% | -29% | 2% | -23.6% | -54.5% | 36 m | 0% |
| ci_flexi_regular | 5y | 103 | 18.0% | 13.4% | -23% | -29% | 0% | -46.0% | -94.2% | - | 0% |
| ci_flexi_regular | 10y | 43 | 17.9% | 13.0% | -23% | -29% | 0% | -180.1% | -226.5% | - | 0% |
| ci_fd | 1y | 155 | 4.8% | 7.0% | 0% | 0% | 39% | -0.3% | -2.9% | 8 m | 0% |
| ci_fd | 3y | 131 | 4.8% | 6.9% | 0% | 0% | 61% | 0.9% | -5.5% | 10 m | 0% |
| ci_fd | 5y | 107 | 4.8% | 6.1% | 0% | 0% | 44% | -1.0% | -4.4% | 6 m | 0% |
| ci_fd | 10y | 47 | 4.8% | 6.5% | 0% | 0% | 100% | 5.4% | 2.5% | 96 m | 0% |
| ci_gold_physical | 1y | 199 | 12.7% | 12.3% | -24% | -24% | 0% | -7.4% | -17.6% | - | 42% |
| ci_gold_physical | 3y | 175 | 10.4% | 9.8% | -26% | -27% | 0% | -10.6% | -27.9% | - | 41% |
| ci_gold_physical | 5y | 151 | 10.0% | 9.8% | -26% | -27% | 0% | -14.6% | -40.3% | - | 40% |
| ci_gold_physical | 10y | 91 | 8.4% | 8.1% | -26% | -27% | 0% | -26.1% | -74.1% | - | 37% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
