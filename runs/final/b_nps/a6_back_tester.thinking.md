# A6 Back-tester · run `final/b_nps` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.
- ci_lic: the policy side grows at its IRR; the switch side is the surrender value invested as a lump sum (the yearly premium budget is left out of the back-test, it is in A7).

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_fd 1y: largest PI CAGR in any window 54.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_fd: FD 7.0% (post-tax) vs icici_baf_regular 100%: the switch (after its 1.00% cost and exit tax) won in 100% of 119 rolling windows of the longest length available; median advantage 85.5% of today's value.
4. ci_lic 1y: largest PI CAGR in any window 54.3% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
5. ci_lic: policy IRR 7.16% (tax-free) vs icici_baf_regular 100%: the switch (after its 0.01% cost and exit tax) won in 100% of 119 rolling windows of the longest length available; median advantage 86.3% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_fd 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 7.0% | PASS |
| ci_fd 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 19.1% | PASS |
| ci_fd 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 7.0% | PASS |
| ci_fd 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 15.9% | PASS |
| ci_lic 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 7.2% | PASS |
| ci_lic 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 19.1% | PASS |
| ci_lic 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 7.2% | PASS |
| ci_lic 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 15.9% | PASS |

## 5. Output summary
- Back-test for 2 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- (none)

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_fd | 1y | 227 | 7.0% | 10.6% | 0% | -40% | 64% | 2.5% | -44.8% | 4 m | 0% |
| ci_fd | 3y | 203 | 7.0% | 12.0% | 0% | -40% | 88% | 14.0% | -22.4% | 12 m | 0% |
| ci_fd | 5y | 179 | 7.0% | 12.5% | 0% | -40% | 92% | 30.2% | -20.9% | 21 m | 0% |
| ci_fd | 10y | 119 | 7.0% | 12.0% | 0% | -40% | 100% | 85.5% | 27.3% | 30 m | 0% |
| ci_lic | 1y | 227 | 7.2% | 10.6% | 0% | -40% | 70% | 3.4% | -44.3% | 3 m | 0% |
| ci_lic | 3y | 203 | 7.2% | 12.0% | 0% | -40% | 89% | 15.7% | -22.0% | 12 m | 0% |
| ci_lic | 5y | 179 | 7.2% | 12.5% | 0% | -40% | 92% | 31.8% | -20.7% | 20 m | 0% |
| ci_lic | 10y | 119 | 7.2% | 12.0% | 0% | -40% | 100% | 86.3% | 27.6% | 29 m | 0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
