# A6 Back-tester · run `final/p0_old` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.
- ci_endowment: the policy side grows at its IRR; the switch side is the surrender value invested as a lump sum (the yearly premium budget is left out of the back-test, it is in A7).

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_active_largecap 1y: largest CI CAGR in any window 68.7% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_active_largecap 1y: largest PI CAGR in any window 72.2% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
4. ci_active_largecap: icici_largecap_regular vs uti_nifty50_direct 100%: the switch (after its 6.42% cost and exit tax) won in 0% of 47 rolling windows of the longest length available; median advantage -53.3% of today's value.
5. ci_endowment 1y: largest PI CAGR in any window 45.6% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
6. ci_endowment: policy IRR 4.97% (tax-free) vs icici_baf_direct 100%: the switch (after its 0.01% cost and exit tax) won in 100% of 47 rolling windows of the longest length available; median advantage 131.2% of today's value.
7. ci_fd: FD 7.0% (post-tax) vs hdfc_liquid_direct 30% + bharat_bond_2030_direct 70%: the switch (after its 1.00% cost and exit tax) won in 100% of 47 rolling windows of the longest length available; median advantage 14.9% of today's value.
8. ci_gold_physical 1y: largest CI CAGR in any window 97.6% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
9. ci_gold_physical 1y: largest PI CAGR in any window 97.5% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
10. ci_gold_physical 3y: largest CI CAGR in any window 40.4% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
11. ci_gold_physical 3y: largest PI CAGR in any window 40.8% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
12. ci_gold_physical: physical gold (price - storage) vs nippon_goldbees_etf 100%: the switch (after its 11.71% cost and exit tax) won in 0% of 91 rolling windows of the longest length available; median advantage -17.4% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_active_largecap 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 26.5% | PASS |
| ci_active_largecap 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 23.4% | PASS |
| ci_active_largecap 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 16.7% | PASS |
| ci_active_largecap 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 14.8% | PASS |
| ci_endowment 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 5.0% | PASS |
| ci_endowment 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 18.5% | PASS |
| ci_endowment 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 5.0% | PASS |
| ci_endowment 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 14.3% | PASS |
| ci_fd 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 4.8% | PASS |
| ci_fd 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 9.1% | PASS |
| ci_fd 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 4.8% | PASS |
| ci_fd 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 8.1% | PASS |
| ci_gold_physical 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 26.9% | PASS |
| ci_gold_physical 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 26.4% | PASS |
| ci_gold_physical 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 18.6% | PASS |
| ci_gold_physical 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 18.5% | PASS |

## 5. Output summary
- Back-test for 4 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- Honest result for ci_active_largecap: over 47 rolling windows the switch won only 0% of the time. The stand-in active fund is one of the better large-cap funds (survivorship: we picked a fund that still exists and did well). Most active large-cap funds lag the index (SPIVA India), which is why A7 uses zero alpha as the base case and tests ±1%.

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_active_largecap | 1y | 155 | 12.0% | 11.6% | -29% | -29% | 26% | -1.9% | -12.9% | 8 m | 0% |
| ci_active_largecap | 3y | 131 | 15.3% | 12.8% | -29% | -29% | 24% | -8.1% | -22.8% | 12 m | 0% |
| ci_active_largecap | 5y | 107 | 14.3% | 13.5% | -29% | -29% | 29% | -10.5% | -42.0% | 16 m | 0% |
| ci_active_largecap | 10y | 47 | 14.4% | 12.9% | -29% | -29% | 0% | -53.3% | -84.2% | - | 0% |
| ci_endowment | 1y | 155 | 5.0% | 11.5% | 0% | -20% | 86% | 6.5% | -18.0% | 2 m | 0% |
| ci_endowment | 3y | 131 | 5.0% | 12.7% | 0% | -20% | 98% | 23.4% | -11.6% | 6 m | 0% |
| ci_endowment | 5y | 107 | 5.0% | 12.2% | 0% | -20% | 99% | 41.9% | -1.8% | 16 m | 0% |
| ci_endowment | 10y | 47 | 5.0% | 12.4% | 0% | -20% | 100% | 131.2% | 98.6% | 17 m | 0% |
| ci_fd | 1y | 155 | 4.8% | 8.3% | 0% | -2% | 46% | -0.1% | -4.3% | 8 m | 35% |
| ci_fd | 3y | 131 | 4.8% | 7.9% | 0% | -2% | 68% | 1.3% | -5.7% | 10 m | 35% |
| ci_fd | 5y | 107 | 4.8% | 7.4% | 0% | -2% | 73% | 1.8% | -3.7% | 12 m | 35% |
| ci_fd | 10y | 47 | 4.8% | 7.8% | 0% | -2% | 100% | 14.9% | 4.7% | 8 m | 35% |
| ci_gold_physical | 1y | 199 | 12.5% | 12.3% | -24% | -24% | 0% | -6.0% | -12.7% | - | 42% |
| ci_gold_physical | 3y | 175 | 10.1% | 9.8% | -27% | -27% | 0% | -6.8% | -20.5% | - | 41% |
| ci_gold_physical | 5y | 151 | 9.8% | 9.8% | -27% | -27% | 0% | -9.4% | -30.8% | - | 40% |
| ci_gold_physical | 10y | 91 | 8.2% | 8.1% | -27% | -27% | 0% | -17.4% | -53.8% | - | 37% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
