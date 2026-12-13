# A6 Back-tester · run `final/d` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.
- ci_lic: the policy side grows at its IRR; the switch side is the surrender value invested as a lump sum (the yearly premium budget is left out of the back-test, it is in A7).

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_fd 1y: largest PI CAGR in any window 54.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_fd: FD 7.5% (post-tax) vs icici_baf_regular 100%: the switch (after its 1.00% cost and exit tax) won in 100% of 119 rolling windows of the longest length available; median advantage 114.2% of today's value.
4. ci_lic 1y: largest PI CAGR in any window 54.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
5. ci_lic: policy IRR 18.19% (tax-free) vs icici_baf_regular 100%: the switch (after its 0.01% cost and exit tax) won in 0% of 119 rolling windows of the longest length available; median advantage -248.7% of today's value.
6. ci_equity_regular 1y: largest CI CAGR in any window 95.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
7. ci_equity_regular 1y: largest PI CAGR in any window 54.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
8. ci_equity_regular: icici_largecap_regular vs icici_baf_regular 100%: the switch (after its 7.92% cost and exit tax) won in 3% of 103 rolling windows of the longest length available; median advantage -79.8% of today's value.
9. ci_gold_physical 1y: largest CI CAGR in any window 97.8% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
10. ci_gold_physical 1y: largest PI CAGR in any window 97.5% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
11. ci_gold_physical 3y: largest CI CAGR in any window 40.5% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
12. ci_gold_physical 3y: largest PI CAGR in any window 40.8% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
13. ci_gold_physical: physical gold (price - storage) vs nippon_goldbees_etf 100%: the switch (after its 13.62% cost and exit tax) won in 0% of 91 rolling windows of the longest length available; median advantage -23.2% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_fd 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 5.2% | PASS |
| ci_fd 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 19.1% | PASS |
| ci_fd 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 5.2% | PASS |
| ci_fd 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 15.9% | PASS |
| ci_lic 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 18.2% | PASS |
| ci_lic 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 19.1% | PASS |
| ci_lic 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 18.2% | PASS |
| ci_lic 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 15.9% | PASS |
| ci_equity_regular 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 26.5% | PASS |
| ci_equity_regular 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 19.1% | PASS |
| ci_equity_regular 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 19.4% | PASS |
| ci_equity_regular 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 15.9% | PASS |
| ci_gold_physical 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 27.0% | PASS |
| ci_gold_physical 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 26.4% | PASS |
| ci_gold_physical 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 18.7% | PASS |
| ci_gold_physical 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 18.5% | PASS |

## 5. Output summary
- Back-test for 4 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- Honest result for ci_equity_regular: over 103 rolling windows the switch won only 3% of the time. The stand-in active fund is one of the better large-cap funds (survivorship: we picked a fund that still exists and did well). Most active large-cap funds lag the index (SPIVA India), which is why A7 uses zero alpha as the base case and tests ±1%.

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_fd | 1y | 227 | 5.2% | 10.6% | 0% | -40% | 70% | 3.0% | -42.9% | 4 m | 0% |
| ci_fd | 3y | 203 | 5.2% | 12.0% | 0% | -40% | 91% | 17.6% | -16.3% | 10 m | 0% |
| ci_fd | 5y | 179 | 5.2% | 12.5% | 0% | -40% | 96% | 39.3% | -11.8% | 19 m | 0% |
| ci_fd | 10y | 119 | 5.2% | 12.0% | 0% | -40% | 100% | 114.2% | 56.0% | 24 m | 0% |
| ci_lic | 1y | 227 | 18.2% | 10.6% | 0% | -40% | 19% | -8.2% | -55.3% | 2 m | 0% |
| ci_lic | 3y | 203 | 18.2% | 12.0% | 0% | -40% | 5% | -29.1% | -64.0% | 30 m | 0% |
| ci_lic | 5y | 179 | 18.2% | 12.5% | 0% | -40% | 0% | -60.3% | -111.9% | - | 0% |
| ci_lic | 10y | 119 | 18.2% | 12.0% | 0% | -40% | 0% | -248.7% | -307.5% | - | 0% |
| ci_equity_regular | 1y | 211 | 12.5% | 10.8% | -32% | -30% | 34% | -3.4% | -40.6% | 6 m | 0% |
| ci_equity_regular | 3y | 187 | 15.6% | 12.2% | -32% | -30% | 14% | -11.7% | -56.6% | 20 m | 0% |
| ci_equity_regular | 5y | 163 | 14.9% | 12.8% | -32% | -30% | 11% | -23.3% | -94.0% | 55 m | 0% |
| ci_equity_regular | 10y | 103 | 14.4% | 12.2% | -32% | -30% | 3% | -79.8% | -156.1% | 113 m | 0% |
| ci_gold_physical | 1y | 199 | 12.6% | 12.3% | -24% | -24% | 0% | -6.5% | -16.4% | - | 42% |
| ci_gold_physical | 3y | 175 | 10.3% | 9.8% | -26% | -27% | 0% | -9.3% | -26.0% | - | 41% |
| ci_gold_physical | 5y | 151 | 9.9% | 9.8% | -26% | -27% | 0% | -13.0% | -37.8% | - | 40% |
| ci_gold_physical | 10y | 91 | 8.3% | 8.1% | -26% | -27% | 0% | -23.2% | -67.9% | - | 37% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
