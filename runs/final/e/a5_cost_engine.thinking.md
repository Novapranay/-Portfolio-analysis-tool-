# A5 Cost Engine · run `final/e` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_active_regular, ci_liquid_regular; product models from A4; TaxBook from A2 (regime new).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. FY 2026-27: 132 sales; exemption available ₹1,25,000, used ₹1,25,000; tax ₹12,17,519 (computed as tax WITH the gains minus tax WITHOUT them, so slabs, surcharge and cess are all included).
2. One-time cash cost ₹12,25,694 on ₹2,00,00,000 switched (6.13%): tax ₹12,17,519, exit loads ₹7,086, FD penalty ₹0, gold buy-back ₹0. 11 lots are short-term (20% tax): ₹6,900 of the tax.
3. Naive break-even = one-time cost ₹12,25,694 / yearly saving ₹1,93,331 = 6.3 years.
4. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.
5. Naive says 6.3 years; liquidation basis says 0.2 years for the whole switch.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| FY 2026-27: exemption used ≤ ₹1.25 lakh | ≤ ₹1,25,000 | ₹1,25,000 | PASS |
| Waterfall bars add up from gross to net | ₹1,87,74,306 | ₹1,87,74,306 | PASS |
| ci_active_regular: exit load only on lots under a year old | 1% x young lots | ₹7,086 | PASS |
| After break-even the switch stays ahead (deterministic) | stays ahead | stays ahead | PASS |

## 5. Output summary
- Switch quote: gross ₹2.00 Cr, cash cost ₹12,25,694, net invested ₹1.88 Cr; liquidation break-even 0.2 years.

## 6. Warnings and open issues
- (none)

## Sales, one row per lot (top 40 by tax)
| Lot | Bought | Days | Class | Sale value | Cost | Gain | Exemption used | Tax |
|---|---|---|---|---|---|---|---|---|
| ci_liquid_regular:ci_liquid_regular-L001 | 2023-06-01 | 1291 | slab | ₹50,00,000 | ₹44,00,000 | ₹6,00,000 | ₹0 | ₹2,48,849 |
| ci_active_regular:ci_active_regular-L003 | 2016-03-10 | 3930 | ltcg_equity | ₹1,87,794 | ₹74,426 | ₹1,13,368 | ₹0 | ₹16,381 |
| ci_active_regular:ci_active_regular-L004 | 2016-04-10 | 3899 | ltcg_equity | ₹1,86,137 | ₹73,769 | ₹1,12,368 | ₹0 | ₹16,236 |
| ci_active_regular:ci_active_regular-L005 | 2016-05-10 | 3869 | ltcg_equity | ₹1,84,548 | ₹73,139 | ₹1,11,409 | ₹0 | ₹16,098 |
| ci_active_regular:ci_active_regular-L006 | 2016-06-10 | 3838 | ltcg_equity | ₹1,82,920 | ₹72,494 | ₹1,10,426 | ₹0 | ₹15,956 |
| ci_active_regular:ci_active_regular-L007 | 2016-07-10 | 3808 | ltcg_equity | ₹1,81,358 | ₹71,875 | ₹1,09,483 | ₹0 | ₹15,819 |
| ci_active_regular:ci_active_regular-L008 | 2016-08-10 | 3777 | ltcg_equity | ₹1,79,758 | ₹71,241 | ₹1,08,517 | ₹0 | ₹15,680 |
| ci_active_regular:ci_active_regular-L009 | 2016-09-10 | 3746 | ltcg_equity | ₹1,78,172 | ₹70,612 | ₹1,07,560 | ₹0 | ₹15,541 |
| ci_active_regular:ci_active_regular-L010 | 2016-10-10 | 3716 | ltcg_equity | ₹1,76,651 | ₹70,009 | ₹1,06,641 | ₹0 | ₹15,409 |
| ci_active_regular:ci_active_regular-L011 | 2016-11-10 | 3685 | ltcg_equity | ₹1,75,092 | ₹69,392 | ₹1,05,701 | ₹0 | ₹15,273 |
| ci_active_regular:ci_active_regular-L012 | 2016-12-10 | 3655 | ltcg_equity | ₹1,73,597 | ₹68,799 | ₹1,04,798 | ₹0 | ₹15,142 |
| ci_active_regular:ci_active_regular-L002 | 2016-02-10 | 3959 | ltcg_equity | ₹1,89,357 | ₹75,045 | ₹1,14,312 | ₹9,671 | ₹15,120 |
| ci_active_regular:ci_active_regular-L013 | 2017-01-10 | 3624 | ltcg_equity | ₹1,72,066 | ₹68,192 | ₹1,03,874 | ₹0 | ₹15,009 |
| ci_active_regular:ci_active_regular-L014 | 2017-02-10 | 3593 | ltcg_equity | ₹1,70,548 | ₹67,591 | ₹1,02,957 | ₹0 | ₹14,876 |
| ci_active_regular:ci_active_regular-L015 | 2017-03-10 | 3565 | ltcg_equity | ₹1,69,188 | ₹67,052 | ₹1,02,136 | ₹0 | ₹14,758 |
| ci_active_regular:ci_active_regular-L016 | 2017-04-10 | 3534 | ltcg_equity | ₹1,67,696 | ₹66,460 | ₹1,01,235 | ₹0 | ₹14,628 |
| ci_active_regular:ci_active_regular-L017 | 2017-05-10 | 3504 | ltcg_equity | ₹1,66,264 | ₹65,893 | ₹1,00,371 | ₹0 | ₹14,503 |
| ci_active_regular:ci_active_regular-L018 | 2017-06-10 | 3473 | ltcg_equity | ₹1,64,797 | ₹65,312 | ₹99,486 | ₹0 | ₹14,375 |
| ci_active_regular:ci_active_regular-L019 | 2017-07-10 | 3443 | ltcg_equity | ₹1,63,390 | ₹64,754 | ₹98,636 | ₹0 | ₹14,252 |
| ci_active_regular:ci_active_regular-L020 | 2017-08-10 | 3412 | ltcg_equity | ₹1,61,949 | ₹64,183 | ₹97,766 | ₹0 | ₹14,126 |
| ci_active_regular:ci_active_regular-L021 | 2017-09-10 | 3381 | ltcg_equity | ₹1,60,520 | ₹63,617 | ₹96,903 | ₹0 | ₹14,002 |
| ci_active_regular:ci_active_regular-L022 | 2017-10-10 | 3351 | ltcg_equity | ₹1,59,149 | ₹63,073 | ₹96,076 | ₹0 | ₹13,882 |
| ci_active_regular:ci_active_regular-L023 | 2017-11-10 | 3320 | ltcg_equity | ₹1,57,745 | ₹62,517 | ₹95,228 | ₹0 | ₹13,760 |
| ci_active_regular:ci_active_regular-L024 | 2017-12-10 | 3290 | ltcg_equity | ₹1,56,399 | ₹61,983 | ₹94,415 | ₹0 | ₹13,642 |
| ci_active_regular:ci_active_regular-L025 | 2018-01-10 | 3259 | ltcg_equity | ₹1,55,019 | ₹61,436 | ₹93,582 | ₹0 | ₹13,522 |
| ci_active_regular:ci_active_regular-L026 | 2018-02-10 | 3228 | ltcg_equity | ₹1,53,651 | ₹61,069 | ₹92,583 | ₹0 | ₹13,377 |
| ci_active_regular:ci_active_regular-L027 | 2018-03-10 | 3200 | ltcg_equity | ₹1,52,426 | ₹61,069 | ₹91,358 | ₹0 | ₹13,200 |
| ci_active_regular:ci_active_regular-L028 | 2018-04-10 | 3169 | ltcg_equity | ₹1,51,082 | ₹61,069 | ₹90,013 | ₹0 | ₹13,006 |
| ci_active_regular:ci_active_regular-L029 | 2018-05-10 | 3139 | ltcg_equity | ₹1,49,792 | ₹61,069 | ₹88,723 | ₹0 | ₹12,820 |
| ci_active_regular:ci_active_regular-L030 | 2018-06-10 | 3108 | ltcg_equity | ₹1,48,470 | ₹61,069 | ₹87,402 | ₹0 | ₹12,629 |
| ci_active_regular:ci_active_regular-L031 | 2018-07-10 | 3078 | ltcg_equity | ₹1,47,203 | ₹61,069 | ₹86,134 | ₹0 | ₹12,446 |
| ci_active_regular:ci_active_regular-L032 | 2018-08-10 | 3047 | ltcg_equity | ₹1,45,904 | ₹61,069 | ₹84,835 | ₹0 | ₹12,258 |
| ci_active_regular:ci_active_regular-L033 | 2018-09-10 | 3016 | ltcg_equity | ₹1,44,617 | ₹61,069 | ₹83,548 | ₹0 | ₹12,072 |
| ci_active_regular:ci_active_regular-L034 | 2018-10-10 | 2986 | ltcg_equity | ₹1,43,382 | ₹61,069 | ₹82,313 | ₹0 | ₹11,894 |
| ci_active_regular:ci_active_regular-L035 | 2018-11-10 | 2955 | ltcg_equity | ₹1,42,117 | ₹61,069 | ₹81,048 | ₹0 | ₹11,711 |
| ci_active_regular:ci_active_regular-L036 | 2018-12-10 | 2925 | ltcg_equity | ₹1,40,904 | ₹61,069 | ₹79,835 | ₹0 | ₹11,535 |
| ci_active_regular:ci_active_regular-L037 | 2019-01-10 | 2894 | ltcg_equity | ₹1,39,661 | ₹61,069 | ₹78,592 | ₹0 | ₹11,356 |
| ci_active_regular:ci_active_regular-L038 | 2019-02-10 | 2863 | ltcg_equity | ₹1,38,429 | ₹61,069 | ₹77,360 | ₹0 | ₹11,178 |
| ci_active_regular:ci_active_regular-L039 | 2019-03-10 | 2835 | ltcg_equity | ₹1,37,325 | ₹61,069 | ₹76,256 | ₹0 | ₹11,018 |
| ci_active_regular:ci_active_regular-L040 | 2019-04-10 | 2804 | ltcg_equity | ₹1,36,114 | ₹61,069 | ₹75,045 | ₹0 | ₹10,843 |

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹2,00,00,000 |
| Exit loads | -₹7,086 |
| Capital-gains tax | -₹12,17,519 |
| FD premature penalty | ₹0 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹1,089 |
| Net invested in PI | ₹1,87,74,306 |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_active_regular | ₹2,40,000 | TER 1.60% | ₹52,167 | ₹0 | ₹1,87,833 |
| ci_liquid_regular | ₹15,000 | TER 0.30% | ₹9,502 | ₹0 | ₹5,498 |

## Break-even per holding (decision horizon 15 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_active_regular | ₹9,76,607 | 5.2 y | 0.1 y | ₹73,10,657 | switch |
| ci_liquid_regular | ₹2,49,086 | 45.3 y | not within 30 y | -₹1,79,991 | keep |
| ALL | ₹12,25,694 | 6.3 y | 0.2 y | ₹71,30,665 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
