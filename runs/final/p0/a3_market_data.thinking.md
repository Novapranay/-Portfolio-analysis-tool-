# A3 Market Data · run `final` · 2026-12-14

## 1. Inputs received
- 19 schemes from `products/funds.yaml`; CPI from RBI file or World Bank; NSE TRI file from `data/raw/nse/` if present. Valuation date 2026-12-13.

## 2. Assumptions made
- Holiday gaps of up to 5 business days are forward-filled; longer gaps are flagged, never hidden. *(set in `config/settings.yaml (data.max_gap_bdays)`)*
- Month-end NAVs are used for back-tests and the Monte Carlo (daily noise adds nothing to a multi-year decision).
- Monthly CPI is smooth within each year (annual data spread evenly). Put an RBI DBIE monthly CPI export in data/raw/rbi/cpi.csv to replace it.
- The last row (2026-12-31) is a partial month holding NAVs up to 2026-12-11 (the valuation date). Back-tests end there; the Monte Carlo history uses full months only.

## 3. Reasoning steps
1. hdfc_liquid_direct: unit split / face-value change on 2015-08-31 (NAV multiplied by 100 overnight). Earlier NAVs rescaled by the same factor so returns are continuous; without this the history would show a fake one-day return of 9900%.
2. hdfc_liquid_regular: unit split / face-value change on 2015-08-31 (NAV multiplied by 100 overnight). Earlier NAVs rescaled by the same factor so returns are continuous; without this the history would show a fake one-day return of 9900%.
3. sbi_gold_etf: unit split / face-value change on 2022-01-10 (NAV multiplied by 0.01 overnight). Earlier NAVs rescaled by the same factor so returns are continuous; without this the history would show a fake one-day return of -99%.
4. nippon_goldbees_etf: unit split / face-value change on 2019-12-23 (NAV multiplied by 0.01 overnight). Earlier NAVs rescaled by the same factor so returns are continuous; without this the history would show a fake one-day return of -99%.
5. Fetched/cached 19 MFapi series (cache: `data\cache\mfapi`).
6. bharat_bond_2030_direct: real data starts 2020-01-31; 84 earlier months filled from `icici_corpbond_direct` returns adjusted for the TER difference (0.29% a year). Marked is_synthetic.
7. nippon_goldbees_etf: real data starts 2016-11-30; 90 earlier months filled from `sbi_gold_etf` returns adjusted for the TER difference (-0.15% a year). Marked is_synthetic.
8. Physical gold price = SBI Gold ETF NAV with its TER added back (derived; the ETF holds 99.5% gold).
9. CPI: World Bank annual India CPI inflation (1966-2025), spread evenly over each year's months.
10. Direct vs regular since 2014-01-31: icici_largecap_direct CAGR beats icici_largecap_regular by 0.83% a year (catalogue TER gap 0.70%). This is the commission the regular plan pays.
11. Direct vs regular since 2014-01-31: ppfas_flexi_direct CAGR beats ppfas_flexi_regular by 0.77% a year (catalogue TER gap 0.70%). This is the commission the regular plan pays.
12. Direct vs regular since 2014-01-31: icici_baf_direct CAGR beats icici_baf_regular by 0.88% a year (catalogue TER gap 0.60%). This is the commission the regular plan pays.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| icici_largecap_regular: Growth option (not IDCW) | Growth | ICICI Prudential Large Cap Fund (erstwhi | PASS |
| icici_largecap_regular: regular plan | Regular | ICICI Prudential Large Cap Fund (erstwhi | PASS |
| icici_largecap_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| icici_largecap_regular: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| icici_largecap_direct: Growth option (not IDCW) | Growth | ICICI Prudential Large Cap Fund (erstwhi | PASS |
| icici_largecap_direct: direct plan | Direct | ICICI Prudential Large Cap Fund (erstwhi | PASS |
| icici_largecap_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| icici_largecap_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| uti_nifty50_direct: Growth option (not IDCW) | Growth | UTI Nifty 50 Index Fund - Direct Plan -  | PASS |
| uti_nifty50_direct: direct plan | Direct | UTI Nifty 50 Index Fund - Direct Plan -  | PASS |
| uti_nifty50_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| uti_nifty50_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| uti_nifty50_regular: Growth option (not IDCW) | Growth | UTI Nifty 50 Index Fund - Regular Plan - | PASS |
| uti_nifty50_regular: regular plan | Regular | UTI Nifty 50 Index Fund - Regular Plan - | PASS |
| uti_nifty50_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| uti_nifty50_regular: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| hdfc_nifty50_direct: Growth option (not IDCW) | Growth | HDFC Nifty 50 Index Fund - Direct Plan - | PASS |
| hdfc_nifty50_direct: direct plan | Direct | HDFC Nifty 50 Index Fund - Direct Plan - | PASS |
| hdfc_nifty50_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| hdfc_nifty50_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| icici_baf_direct: Growth option (not IDCW) | Growth | ICICI Prudential Balanced Advantage Fund | PASS |
| icici_baf_direct: direct plan | Direct | ICICI Prudential Balanced Advantage Fund | PASS |
| icici_baf_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| icici_baf_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| icici_baf_regular: Growth option (not IDCW) | Growth | ICICI Prudential Balanced Advantage Fund | PASS |
| icici_baf_regular: regular plan | Regular | ICICI Prudential Balanced Advantage Fund | PASS |
| icici_baf_regular: no zero/negative NAV rows | 0 | 1 | WARN |
| icici_baf_regular: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| hdfc_baf_regular: Growth option (not IDCW) | Growth | HDFC Balanced Advantage Fund - Regular P | PASS |
| hdfc_baf_regular: regular plan | Regular | HDFC Balanced Advantage Fund - Regular P | PASS |
| hdfc_baf_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| hdfc_baf_regular: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| icici_corpbond_direct: Growth option (not IDCW) | Growth | ICICI Prudential Corporate Bond Fund - D | PASS |
| icici_corpbond_direct: direct plan | Direct | ICICI Prudential Corporate Bond Fund - D | PASS |
| icici_corpbond_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| icici_corpbond_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| hdfc_corpbond_regular: Growth option (not IDCW) | Growth | HDFC Corporate Bond Fund - Regular Plan  | PASS |
| hdfc_corpbond_regular: regular plan | Regular | HDFC Corporate Bond Fund - Regular Plan  | PASS |
| hdfc_corpbond_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| hdfc_corpbond_regular: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| bharat_bond_2030_direct: Growth option (not IDCW) | Growth | Bharat Bond FOF - April 2030 - Direct Pl | PASS |
| bharat_bond_2030_direct: direct plan | Direct | Bharat Bond FOF - April 2030 - Direct Pl | PASS |
| bharat_bond_2030_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| bharat_bond_2030_direct: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| hdfc_liquid_direct: Growth option (not IDCW) | Growth | HDFC Liquid Fund - Direct Plan - Growth  | PASS |
| hdfc_liquid_direct: direct plan | Direct | HDFC Liquid Fund - Direct Plan - Growth  | PASS |
| hdfc_liquid_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| hdfc_liquid_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| hdfc_liquid_regular: Growth option (not IDCW) | Growth | HDFC Liquid Fund - Regular Plan - Growth | PASS |
| hdfc_liquid_regular: regular plan | Regular | HDFC Liquid Fund - Regular Plan - Growth | PASS |
| hdfc_liquid_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| hdfc_liquid_regular: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| sbi_gold_fof_direct: Growth option (not IDCW) | Growth | SBI GOLD FUND - Direct Plan - Growth | PASS |
| sbi_gold_fof_direct: direct plan | Direct | SBI GOLD FUND - Direct Plan - Growth | PASS |
| sbi_gold_fof_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| sbi_gold_fof_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| sbi_gold_etf: Growth option (not IDCW) | Growth | SBI Gold ETF - Regular Plan - Growth | PASS |
| sbi_gold_etf: no zero/negative NAV rows | 0 | 0 | PASS |
| sbi_gold_etf: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| nippon_goldbees_etf: Growth option (not IDCW) | Growth | Nippon India ETF Gold BeES - Direct Plan | PASS |
| nippon_goldbees_etf: no zero/negative NAV rows | 0 | 0 | PASS |
| nippon_goldbees_etf: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| kotak_arbitrage_direct: Growth option (not IDCW) | Growth | Kotak Arbitrage Fund - Direct Plan - Gro | PASS |
| kotak_arbitrage_direct: direct plan | Direct | Kotak Arbitrage Fund - Direct Plan - Gro | PASS |
| kotak_arbitrage_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| kotak_arbitrage_direct: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| ppfas_flexi_regular: Growth option (not IDCW) | Growth | Parag Parikh Flexi Cap Fund - Regular Pl | PASS |
| ppfas_flexi_regular: regular plan | Regular | Parag Parikh Flexi Cap Fund - Regular Pl | PASS |
| ppfas_flexi_regular: no zero/negative NAV rows | 0 | 0 | PASS |
| ppfas_flexi_regular: data reaches the valuation date | ≤ 10 days old | 2 days | PASS |
| ppfas_flexi_direct: Growth option (not IDCW) | Growth | Parag Parikh Flexi Cap Fund - Direct Pla | PASS |
| ppfas_flexi_direct: direct plan | Direct | Parag Parikh Flexi Cap Fund - Direct Pla | PASS |
| ppfas_flexi_direct: no zero/negative NAV rows | 0 | 0 | PASS |
| ppfas_flexi_direct: data reaches the valuation date | ≤ 10 days old | 3 days | PASS |
| icici_largecap_direct grows faster than icici_largecap_regular by about the TER gap | 0.70% ± 0.75% | 0.83% | PASS |
| ppfas_flexi_direct grows faster than ppfas_flexi_regular by about the TER gap | 0.70% ± 0.75% | 0.77% | PASS |
| icici_baf_direct grows faster than icici_baf_regular by about the TER gap | 0.60% ± 0.75% | 0.88% | PASS |

## 5. Output summary
- Monthly store (2006-04-30 to 2026-12-31, 21 series) saved to `data\cache\price_store_monthly_nav.parquet`; synthetic flags and CPI alongside.

## 6. Warnings and open issues
- uti_nifty50_regular: daily moves above 15% on [('2009-05-19', 0.17473339870018312)] - check for a scheme merger or data error.
- icici_baf_regular: 1 zero/negative NAV row(s) in the MFapi file were dropped as data errors (a NAV cannot be zero).
- kotak_arbitrage_direct: 1 gap(s) longer than 5 business days (first ('2013-01-16', 17)); forward-filled and flagged.
- No NSE TRI file in data/raw/nse/: the Nifty 50 TRI is a DERIVED proxy (HDFC Nifty 50 index fund, direct, with its TER added back). It differs from the real TRI by the fund's tracking error. Download 'NIFTY 50 Total Returns Index' from niftyindices.com into data/raw/nse/ to replace it.
- CPI for [2026] is not published yet: filled with 3.5% a year (SYNTHETIC, `cma.inflation_2026_fill`).

## Series
| Key | Code | Scheme | First | Last | Rows | Latest NAV | Long gaps | Jumps > 15% |
|---|---|---|---|---|---|---|---|---|
| icici_largecap_regular | 108466 | ICICI Prudential Large Cap Fund (erstwhile Bluechip Fund)  | 2008-05-26 | 2026-12-10 | 4839 | 113.6800 | 0 | 0 |
| icici_largecap_direct | 120586 | ICICI Prudential Large Cap Fund (erstwhile Bluechip Fund)  | 2013-01-02 | 2026-12-10 | 3637 | 125.7600 | 0 | 0 |
| uti_nifty50_direct | 120716 | UTI Nifty 50 Index Fund - Direct Plan - Growth | 2013-01-02 | 2026-12-10 | 3637 | 181.1857 | 0 | 0 |
| uti_nifty50_regular | 100822 | UTI Nifty 50 Index Fund - Regular Plan - Growth | 2006-04-03 | 2026-12-10 | 5399 | 178.3855 | 0 | 1 |
| hdfc_nifty50_direct | 119063 | HDFC Nifty 50 Index Fund - Direct Plan - Growth Option | 2013-01-01 | 2026-12-10 | 3638 | 251.7721 | 0 | 0 |
| icici_baf_direct | 120377 | ICICI Prudential Balanced Advantage Fund - Direct Plan - G | 2013-01-02 | 2026-12-10 | 3637 | 91.8000 | 0 | 0 |
| icici_baf_regular | 104685 | ICICI Prudential Balanced Advantage Fund - Regular Plan -  | 2007-01-01 | 2026-12-11 | 5205 | 82.2000 | 0 | 0 |
| hdfc_baf_regular | 100119 | HDFC Balanced Advantage Fund - Regular Plan - Growth Optio | 2006-04-03 | 2026-12-10 | 5399 | 542.3870 | 0 | 0 |
| icici_corpbond_direct | 120692 | ICICI Prudential Corporate Bond Fund - Direct Plan - Growt | 2013-01-03 | 2026-12-10 | 3636 | 33.7128 | 0 | 0 |
| hdfc_corpbond_regular | 113070 | HDFC Corporate Bond Fund - Regular Plan - Growth Option | 2010-06-29 | 2026-12-11 | 4294 | 34.4468 | 0 | 0 |
| bharat_bond_2030_direct | 147857 | Bharat Bond FOF - April 2030 - Direct Plan - Growth | 2020-01-01 | 2026-12-11 | 1813 | 16.0684 | 0 | 0 |
| hdfc_liquid_direct | 119091 | HDFC Liquid Fund - Direct Plan - Growth Option | 2012-12-31 | 2026-12-10 | 3639 | 5660.8887 | 0 | 0 |
| hdfc_liquid_regular | 100868 | HDFC Liquid Fund - Regular Plan - Growth Option | 2006-04-03 | 2026-12-11 | 5400 | 5594.1667 | 0 | 0 |
| sbi_gold_fof_direct | 119788 | SBI GOLD FUND - Direct Plan - Growth | 2013-01-02 | 2026-12-10 | 3637 | 38.9231 | 0 | 0 |
| sbi_gold_etf | 111954 | SBI Gold ETF - Regular Plan - Growth | 2009-05-27 | 2026-12-11 | 4578 | 107.7310 | 0 | 0 |
| nippon_goldbees_etf | 140088 | Nippon India ETF Gold BeES - Direct Plan | 2016-11-07 | 2026-12-11 | 2635 | 104.3785 | 0 | 0 |
| kotak_arbitrage_direct | 119771 | Kotak Arbitrage Fund - Direct Plan - Growth | 2013-01-07 | 2026-12-11 | 3635 | 43.8833 | 1 | 0 |
| ppfas_flexi_regular | 122640 | Parag Parikh Flexi Cap Fund - Regular Plan - Growth | 2013-05-28 | 2026-12-11 | 3534 | 88.4767 | 0 | 0 |
| ppfas_flexi_direct | 122639 | Parag Parikh Flexi Cap Fund - Direct Plan - Growth | 2013-05-28 | 2026-12-10 | 3533 | 96.5525 | 0 | 0 |

## Synthetic (back-filled) and derived series
| Series | Share of months | Kind | How |
|---|---|---|---|
| bharat_bond_2030_direct | 50.0% | back-filled | MFapi.in from 2020-01-31; SYNTHETIC before that (back-filled from icici_corpbond_direct re |
| nippon_goldbees_etf | 42.5% | back-filled | MFapi.in from 2016-11-30; SYNTHETIC before that (back-filled from sbi_gold_etf returns, TE |
| nifty50_tri | 100% | derived | DERIVED: HDFC Nifty 50 Index Fund Direct NAV with its 0.20% TER added back |
| gold_price | 100% | derived | DERIVED: SBI Gold ETF NAV with its TER added back (domestic gold price proxy) |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Scheme names match the intent: regular vs direct, Growth option.
- [ ] Latest NAV matches the fund house website on one date.
- [ ] Direct plan NAV grows faster than its regular twin by roughly the TER gap.
- [ ] Synthetic share is listed for every series used in a back-test.
