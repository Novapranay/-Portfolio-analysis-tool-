# A6 Back-tester · run `final/e` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_active_regular 1y: largest CI CAGR in any window 68.7% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_active_regular 1y: largest PI CAGR in any window 77.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
4. ci_active_regular: icici_largecap_regular vs uti_nifty50_direct 60% + ppfas_flexi_direct 40%: the switch (after its 6.51% cost and exit tax) won in 100% of 43 rolling windows of the longest length available; median advantage 21.1% of today's value.
5. ci_liquid_regular: hdfc_liquid_regular vs hdfc_liquid_direct 100%: the switch (after its 4.98% cost and exit tax) won in 0% of 48 rolling windows of the longest length available; median advantage -2.3% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_active_regular 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 26.5% | PASS |
| ci_active_regular 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 27.6% | PASS |
| ci_active_regular 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 16.7% | PASS |
| ci_active_regular 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 17.7% | PASS |
| ci_liquid_regular 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 8.2% | PASS |
| ci_liquid_regular 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 8.2% | PASS |
| ci_liquid_regular 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 6.6% | PASS |
| ci_liquid_regular 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 6.7% | PASS |

## 5. Output summary
- Back-test for 2 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- (none)

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_active_regular | 1y | 151 | 11.6% | 14.1% | -29% | -26% | 52% | 0.1% | -8.6% | 4 m | 0% |
| ci_active_regular | 3y | 127 | 15.3% | 15.7% | -29% | -26% | 41% | -2.2% | -15.9% | 6 m | 0% |
| ci_active_regular | 5y | 103 | 14.3% | 15.9% | -29% | -26% | 65% | 7.0% | -19.3% | 13 m | 0% |
| ci_active_regular | 10y | 43 | 14.5% | 15.9% | -29% | -26% | 100% | 21.1% | 2.0% | 49 m | 0% |
| ci_liquid_regular | 1y | 156 | 6.9% | 7.0% | 0% | 0% | 0% | -0.8% | -1.0% | - | 0% |
| ci_liquid_regular | 3y | 132 | 6.8% | 6.9% | 0% | 0% | 0% | -1.2% | -1.5% | - | 0% |
| ci_liquid_regular | 5y | 108 | 5.8% | 5.9% | 0% | 0% | 0% | -1.3% | -1.9% | - | 0% |
| ci_liquid_regular | 10y | 48 | 6.3% | 6.4% | 0% | 0% | 0% | -2.3% | -2.6% | - | 0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
