# A6 Back-tester · run `final/a` · 2026-12-14

## 1. Inputs received
- Monthly NAVs 2006-04-30 to 2026-11-30 (last full month); switching cost per holding from A5; tax rates at today's income from the household.

## 2. Assumptions made
- Back-tests use month-end NAVs; a window that touches a synthetic (back-filled) month is counted and its share reported, never hidden.
- Both sides are cashed out at the end of each window: equity-taxed gains pay the LTCG rate after the ₹1.25 lakh exemption (scaled to the holding), debt-fund gains pay the slab rate.

## 3. Reasoning steps
1. UTI Nifty 50 direct vs Nifty 50 TRI (2013-01-31 to 2026-11-30): TRI 12.43% a year, fund 12.17%, gap 0.26% (TER 0.20% + tracking error). Note the TRI here is itself derived from another index fund, so this check is weaker than with the official NSE file.
2. ci_flexi_regular 1y: largest CI CAGR in any window 80.9% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
3. ci_flexi_regular 1y: largest PI CAGR in any window 72.2% (real market move, e.g. the 2020-21 rebound or the 2025-26 gold rally).
4. ci_flexi_regular: ppfas_flexi_regular vs uti_nifty50_direct 100%: the switch (after its 1.19% cost and exit tax) won in 0% of 43 rolling windows of the longest length available; median advantage -191.3% of today's value.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Index fund CAGR within its TER (+0.3% tracking) of the TRI CAGR | gap ≈ 0.20% | 0.26% | PASS |
| ci_flexi_regular 5y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 30.3% | PASS |
| ci_flexi_regular 5y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 23.4% | PASS |
| ci_flexi_regular 10y cagr_ci: CAGR within ±40% (data sanity) | ≤ 40% | 20.2% | PASS |
| ci_flexi_regular 10y cagr_pi: CAGR within ±40% (data sanity) | ≤ 40% | 14.8% | PASS |

## 5. Output summary
- Back-test for 1 holdings saved to `a6_back_tester.output.json`.

## 6. Warnings and open issues
- Honest result for ci_flexi_regular: over 43 rolling windows the switch won only 0% of the time. The stand-in active fund is one of the better large-cap funds (survivorship: we picked a fund that still exists and did well). Most active large-cap funds lag the index (SPIVA India), which is why A7 uses zero alpha as the base case and tests ±1%.

## Rolling back-test, every start month
| Holding | Window | Windows | Median CAGR now | Median CAGR proposed | Worst drawdown now | Worst drawdown proposed | Switch won | Median advantage | Worst advantage | Median break-even (stays ahead from) | Synthetic share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ci_flexi_regular | 1y | 151 | 15.7% | 11.6% | -23% | -29% | 16% | -5.3% | -26.6% | 8 m | 0% |
| ci_flexi_regular | 3y | 127 | 18.2% | 13.0% | -23% | -29% | 8% | -23.6% | -58.1% | 31 m | 0% |
| ci_flexi_regular | 5y | 103 | 18.0% | 13.4% | -23% | -29% | 0% | -46.8% | -101.8% | - | 0% |
| ci_flexi_regular | 10y | 43 | 17.9% | 13.0% | -23% | -29% | 0% | -191.3% | -242.9% | - | 0% |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] CI and PI share identical dates in each window.
- [ ] Recompute one CAGR in a spreadsheet: (end ÷ start)^(1 ÷ years) − 1.
- [ ] Index fund CAGR sits close to Nifty 50 TRI CAGR, lower by about its TER plus tracking error.
- [ ] 5- and 10-year windows show the early-2020 crash in maximum drawdown.
