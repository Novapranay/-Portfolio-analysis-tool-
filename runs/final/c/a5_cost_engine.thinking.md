# A5 Cost Engine · run `final/c` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_flexi_regular, ci_fd, ci_gold_physical; product models from A4; TaxBook from A2 (regime new).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. FY 2026-27: 94 sales; exemption available ₹1,25,000, used ₹1,25,000; tax ₹4,87,682 (computed as tax WITH the gains minus tax WITHOUT them, so slabs, surcharge and cess are all included).
2. One-time cash cost ₹6,00,217 on ₹1,15,00,000 switched (5.22%): tax ₹4,87,682, exit loads ₹6,950, FD penalty ₹60,000, gold buy-back ₹45,000. 11 lots are short-term (20% tax): ₹2,600 of the tax.
3. Naive break-even = one-time cost ₹6,00,217 / yearly saving ₹1,72,122 = 3.5 years.
4. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.
5. Naive says 3.5 years; liquidation basis says 10.5 years for the whole switch.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| FY 2026-27: exemption used ≤ ₹1.25 lakh | ≤ ₹1,25,000 | ₹1,25,000 | PASS |
| Waterfall bars add up from gross to net | ₹1,08,99,783 | ₹1,08,99,783 | PASS |
| ci_flexi_regular: exit load only on lots under a year old | 1% x young lots | ₹6,950 | PASS |
| After break-even the switch stays ahead (deterministic) | stays ahead | stays ahead | PASS |

## 5. Output summary
- Switch quote: gross ₹1.15 Cr, cash cost ₹6,00,217, net invested ₹1.09 Cr; liquidation break-even 10.5 years.

## 6. Warnings and open issues
- (none)

## Sales, one row per lot (top 40 by tax)
| Lot | Bought | Days | Class | Sale value | Cost | Gain | Exemption used | Tax |
|---|---|---|---|---|---|---|---|---|
| ci_gold_physical:ci_gold_physical-L001 | 2018-10-10 | 2986 | ltcg_other | ₹14,55,000 | ₹6,00,000 | ₹8,55,000 | ₹0 | ₹1,64,921 |
| ci_flexi_regular:ci_flexi_regular-L001 | 2019-04-01 | 2813 | ltcg_equity | ₹12,31,333 | ₹5,00,000 | ₹7,31,333 | ₹1,25,000 | ₹1,16,956 |
| ci_flexi_regular:ci_flexi_regular-L002 | 2019-04-10 | 2804 | ltcg_equity | ₹45,375 | ₹18,478 | ₹26,897 | ₹0 | ₹5,188 |
| ci_flexi_regular:ci_flexi_regular-L003 | 2019-05-10 | 2774 | ltcg_equity | ₹44,941 | ₹18,478 | ₹26,462 | ₹0 | ₹5,104 |
| ci_flexi_regular:ci_flexi_regular-L004 | 2019-06-10 | 2743 | ltcg_equity | ₹44,497 | ₹18,478 | ₹26,018 | ₹0 | ₹5,019 |
| ci_flexi_regular:ci_flexi_regular-L005 | 2019-07-10 | 2713 | ltcg_equity | ₹44,071 | ₹18,478 | ₹25,593 | ₹0 | ₹4,937 |
| ci_flexi_regular:ci_flexi_regular-L006 | 2019-08-10 | 2682 | ltcg_equity | ₹43,635 | ₹18,478 | ₹25,157 | ₹0 | ₹4,853 |
| ci_flexi_regular:ci_flexi_regular-L007 | 2019-09-10 | 2651 | ltcg_equity | ₹43,204 | ₹18,478 | ₹24,726 | ₹0 | ₹4,769 |
| ci_flexi_regular:ci_flexi_regular-L008 | 2019-10-10 | 2621 | ltcg_equity | ₹42,791 | ₹18,478 | ₹24,313 | ₹0 | ₹4,690 |
| ci_flexi_regular:ci_flexi_regular-L009 | 2019-11-10 | 2590 | ltcg_equity | ₹42,368 | ₹18,478 | ₹23,890 | ₹0 | ₹4,608 |
| ci_flexi_regular:ci_flexi_regular-L010 | 2019-12-10 | 2560 | ltcg_equity | ₹41,963 | ₹18,478 | ₹23,484 | ₹0 | ₹4,530 |
| ci_flexi_regular:ci_flexi_regular-L011 | 2020-01-10 | 2529 | ltcg_equity | ₹41,548 | ₹18,478 | ₹23,070 | ₹0 | ₹4,450 |
| ci_flexi_regular:ci_flexi_regular-L012 | 2020-02-10 | 2498 | ltcg_equity | ₹41,137 | ₹18,478 | ₹22,659 | ₹0 | ₹4,371 |
| ci_flexi_regular:ci_flexi_regular-L013 | 2020-03-10 | 2469 | ltcg_equity | ₹40,757 | ₹18,478 | ₹22,279 | ₹0 | ₹4,297 |
| ci_flexi_regular:ci_flexi_regular-L014 | 2020-04-10 | 2438 | ltcg_equity | ₹40,354 | ₹18,478 | ₹21,876 | ₹0 | ₹4,220 |
| ci_flexi_regular:ci_flexi_regular-L015 | 2020-05-10 | 2408 | ltcg_equity | ₹39,968 | ₹18,478 | ₹21,490 | ₹0 | ₹4,145 |
| ci_flexi_regular:ci_flexi_regular-L016 | 2020-06-10 | 2377 | ltcg_equity | ₹39,573 | ₹18,478 | ₹21,095 | ₹0 | ₹4,069 |
| ci_flexi_regular:ci_flexi_regular-L017 | 2020-07-10 | 2347 | ltcg_equity | ₹39,195 | ₹18,478 | ₹20,716 | ₹0 | ₹3,996 |
| ci_flexi_regular:ci_flexi_regular-L018 | 2020-08-10 | 2316 | ltcg_equity | ₹38,807 | ₹18,478 | ₹20,329 | ₹0 | ₹3,921 |
| ci_flexi_regular:ci_flexi_regular-L019 | 2020-09-10 | 2285 | ltcg_equity | ₹38,424 | ₹18,478 | ₹19,946 | ₹0 | ₹3,847 |
| ci_flexi_regular:ci_flexi_regular-L020 | 2020-10-10 | 2255 | ltcg_equity | ₹38,056 | ₹18,478 | ₹19,578 | ₹0 | ₹3,776 |
| ci_flexi_regular:ci_flexi_regular-L021 | 2020-11-10 | 2224 | ltcg_equity | ₹37,680 | ₹18,478 | ₹19,202 | ₹0 | ₹3,704 |
| ci_flexi_regular:ci_flexi_regular-L022 | 2020-12-10 | 2194 | ltcg_equity | ₹37,320 | ₹18,478 | ₹18,841 | ₹0 | ₹3,634 |
| ci_flexi_regular:ci_flexi_regular-L023 | 2021-01-10 | 2163 | ltcg_equity | ₹36,951 | ₹18,478 | ₹18,473 | ₹0 | ₹3,563 |
| ci_flexi_regular:ci_flexi_regular-L024 | 2021-02-10 | 2132 | ltcg_equity | ₹36,586 | ₹18,478 | ₹18,107 | ₹0 | ₹3,493 |
| ci_flexi_regular:ci_flexi_regular-L025 | 2021-03-10 | 2104 | ltcg_equity | ₹36,259 | ₹18,478 | ₹17,781 | ₹0 | ₹3,430 |
| ci_flexi_regular:ci_flexi_regular-L026 | 2021-04-10 | 2073 | ltcg_equity | ₹35,901 | ₹18,478 | ₹17,422 | ₹0 | ₹3,361 |
| ci_flexi_regular:ci_flexi_regular-L027 | 2021-05-10 | 2043 | ltcg_equity | ₹35,557 | ₹18,478 | ₹17,079 | ₹0 | ₹3,294 |
| ci_flexi_regular:ci_flexi_regular-L028 | 2021-06-10 | 2012 | ltcg_equity | ₹35,206 | ₹18,478 | ₹16,728 | ₹0 | ₹3,227 |
| ci_flexi_regular:ci_flexi_regular-L029 | 2021-07-10 | 1982 | ltcg_equity | ₹34,869 | ₹18,478 | ₹16,391 | ₹0 | ₹3,162 |
| ci_flexi_regular:ci_flexi_regular-L030 | 2021-08-10 | 1951 | ltcg_equity | ₹34,524 | ₹18,478 | ₹16,046 | ₹0 | ₹3,095 |
| ci_flexi_regular:ci_flexi_regular-L031 | 2021-09-10 | 1920 | ltcg_equity | ₹34,183 | ₹18,478 | ₹15,705 | ₹0 | ₹3,029 |
| ci_flexi_regular:ci_flexi_regular-L032 | 2021-10-10 | 1890 | ltcg_equity | ₹33,856 | ₹18,478 | ₹15,378 | ₹0 | ₹2,966 |
| ci_flexi_regular:ci_flexi_regular-L033 | 2021-11-10 | 1859 | ltcg_equity | ₹33,522 | ₹18,478 | ₹15,043 | ₹0 | ₹2,902 |
| ci_flexi_regular:ci_flexi_regular-L034 | 2021-12-10 | 1829 | ltcg_equity | ₹33,201 | ₹18,478 | ₹14,723 | ₹0 | ₹2,840 |
| ci_flexi_regular:ci_flexi_regular-L035 | 2022-01-10 | 1798 | ltcg_equity | ₹32,873 | ₹18,478 | ₹14,395 | ₹0 | ₹2,777 |
| ci_flexi_regular:ci_flexi_regular-L036 | 2022-02-10 | 1767 | ltcg_equity | ₹32,548 | ₹18,478 | ₹14,070 | ₹0 | ₹2,714 |
| ci_flexi_regular:ci_flexi_regular-L037 | 2022-03-10 | 1739 | ltcg_equity | ₹32,257 | ₹18,478 | ₹13,779 | ₹0 | ₹2,658 |
| ci_flexi_regular:ci_flexi_regular-L038 | 2022-04-10 | 1708 | ltcg_equity | ₹31,939 | ₹18,478 | ₹13,460 | ₹0 | ₹2,596 |
| ci_flexi_regular:ci_flexi_regular-L039 | 2022-05-10 | 1678 | ltcg_equity | ₹31,633 | ₹18,478 | ₹13,155 | ₹0 | ₹2,537 |

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹1,15,00,000 |
| Exit loads | -₹6,950 |
| Capital-gains tax | -₹4,87,682 |
| FD premature penalty | -₹60,000 |
| Gold buy-back deduction | -₹45,000 |
| STT + stamp duty | -₹585 |
| Net invested in PI | ₹1,08,99,783 |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_flexi_regular | ₹53,200 | TER 1.33% | ₹7,340 | ₹0 | ₹45,860 |
| ci_fd | ₹1,49,292 | yearly tax on interest at 34.3% | ₹18,710 | ₹0 | ₹1,30,582 |
| ci_gold_physical | ₹6,000 | locker / storage | ₹10,320 | ₹0 | -₹4,320 |

## Break-even per holding (decision horizon 24 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_flexi_regular | ₹3,29,934 | 7.2 y | 3.4 y | ₹72,08,508 | switch |
| ci_fd | ₹60,297 | 0.5 y | not within 30 y | ₹9,12,237 | keep |
| ci_gold_physical | ₹2,09,986 | never | not within 30 y | -₹13,29,252 | keep |
| ALL | ₹6,00,217 | 3.5 y | 10.5 y | ₹67,39,085 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
