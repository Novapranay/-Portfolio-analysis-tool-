# A5 Cost Engine · run `final/p0_old` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_active_largecap, ci_endowment, ci_fd, ci_gold_physical; product models from A4; TaxBook from A2 (regime old).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. FY 2026-27: 145 sales; exemption available ₹1,25,000, used ₹1,25,000; tax ₹1,39,334 (computed as tax WITH the gains minus tax WITHOUT them, so slabs, surcharge and cess are all included).
2. One-time cash cost ₹1,65,031 on ₹40,00,000 switched (4.13%): tax ₹1,39,334, exit loads ₹491, FD penalty ₹10,000, gold buy-back ₹15,000. 11 lots are short-term (20% tax): ₹577 of the tax.
3. ci_endowment: surrendering gets ₹10,00,000 now; keeping it is worth ₹7,24,456 at the risk-free rate and returns 4.97% a year tax-free. Surrender looks reasonable on value.
4. Naive break-even = one-time cost ₹1,65,031 / yearly saving ₹18,992 = 8.7 years.
5. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.
6. Naive says 8.7 years; liquidation basis says 0.4 years for the whole switch.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| FY 2026-27: exemption used ≤ ₹1.25 lakh | ≤ ₹1,25,000 | ₹1,25,000 | PASS |
| Waterfall bars add up from gross to net | ₹38,34,969 | ₹38,34,969 | PASS |
| ci_active_largecap: exit load only on lots under a year old | 1% x young lots | ₹491 | PASS |
| After break-even the switch stays ahead (deterministic) | stays ahead | stays ahead | PASS |

## 5. Output summary
- Switch quote: gross ₹40.0 L, cash cost ₹1,65,031, net invested ₹38.3 L; liquidation break-even 0.4 years.

## 6. Warnings and open issues
- (none)

## Sales, one row per lot (top 40 by tax)
| Lot | Bought | Days | Class | Sale value | Cost | Gain | Exemption used | Tax |
|---|---|---|---|---|---|---|---|---|
| ci_gold_physical:ci_gold_physical-L001 | 2019-10-15 | 2616 | ltcg_other | ₹4,85,000 | ₹1,50,000 | ₹3,35,000 | ₹0 | ₹43,550 |
| ci_active_largecap:ci_active_largecap-L011 | 2015-10-10 | 4082 | ltcg_equity | ₹18,631 | ₹5,679 | ₹12,952 | ₹0 | ₹1,684 |
| ci_active_largecap:ci_active_largecap-L012 | 2015-11-10 | 4051 | ltcg_equity | ₹18,420 | ₹5,615 | ₹12,806 | ₹0 | ₹1,665 |
| ci_active_largecap:ci_active_largecap-L010 | 2015-09-10 | 4112 | ltcg_equity | ₹18,837 | ₹5,742 | ₹13,095 | ₹300 | ₹1,663 |
| ci_active_largecap:ci_active_largecap-L013 | 2015-12-10 | 4021 | ltcg_equity | ₹18,219 | ₹5,553 | ₹12,665 | ₹0 | ₹1,646 |
| ci_active_largecap:ci_active_largecap-L014 | 2016-01-10 | 3990 | ltcg_equity | ₹18,013 | ₹5,491 | ₹12,522 | ₹0 | ₹1,628 |
| ci_active_largecap:ci_active_largecap-L015 | 2016-02-10 | 3959 | ltcg_equity | ₹17,809 | ₹5,428 | ₹12,381 | ₹0 | ₹1,609 |
| ci_active_largecap:ci_active_largecap-L016 | 2016-03-10 | 3930 | ltcg_equity | ₹17,620 | ₹5,371 | ₹12,249 | ₹0 | ₹1,592 |
| ci_active_largecap:ci_active_largecap-L017 | 2016-04-10 | 3899 | ltcg_equity | ₹17,421 | ₹5,310 | ₹12,111 | ₹0 | ₹1,574 |
| ci_active_largecap:ci_active_largecap-L018 | 2016-05-10 | 3869 | ltcg_equity | ₹17,230 | ₹5,252 | ₹11,978 | ₹0 | ₹1,557 |
| ci_active_largecap:ci_active_largecap-L019 | 2016-06-10 | 3838 | ltcg_equity | ₹17,036 | ₹5,193 | ₹11,843 | ₹0 | ₹1,540 |
| ci_active_largecap:ci_active_largecap-L020 | 2016-07-10 | 3808 | ltcg_equity | ₹16,849 | ₹5,136 | ₹11,713 | ₹0 | ₹1,523 |
| ci_active_largecap:ci_active_largecap-L021 | 2016-08-10 | 3777 | ltcg_equity | ₹16,659 | ₹5,078 | ₹11,581 | ₹0 | ₹1,506 |
| ci_active_largecap:ci_active_largecap-L022 | 2016-09-10 | 3746 | ltcg_equity | ₹16,470 | ₹5,020 | ₹11,450 | ₹0 | ₹1,488 |
| ci_active_largecap:ci_active_largecap-L023 | 2016-10-10 | 3716 | ltcg_equity | ₹16,290 | ₹4,965 | ₹11,324 | ₹0 | ₹1,472 |
| ci_active_largecap:ci_active_largecap-L024 | 2016-11-10 | 3685 | ltcg_equity | ₹16,106 | ₹4,909 | ₹11,196 | ₹0 | ₹1,456 |
| ci_active_largecap:ci_active_largecap-L025 | 2016-12-10 | 3655 | ltcg_equity | ₹15,929 | ₹4,856 | ₹11,074 | ₹0 | ₹1,440 |
| ci_active_largecap:ci_active_largecap-L026 | 2017-01-10 | 3624 | ltcg_equity | ₹15,749 | ₹4,801 | ₹10,949 | ₹0 | ₹1,423 |
| ci_active_largecap:ci_active_largecap-L027 | 2017-02-10 | 3593 | ltcg_equity | ₹15,571 | ₹4,746 | ₹10,825 | ₹0 | ₹1,407 |
| ci_active_largecap:ci_active_largecap-L028 | 2017-03-10 | 3565 | ltcg_equity | ₹15,412 | ₹4,698 | ₹10,714 | ₹0 | ₹1,393 |
| ci_active_largecap:ci_active_largecap-L029 | 2017-04-10 | 3534 | ltcg_equity | ₹15,238 | ₹4,645 | ₹10,593 | ₹0 | ₹1,377 |
| ci_active_largecap:ci_active_largecap-L030 | 2017-05-10 | 3504 | ltcg_equity | ₹15,071 | ₹4,594 | ₹10,477 | ₹0 | ₹1,362 |
| ci_active_largecap:ci_active_largecap-L031 | 2017-06-10 | 3473 | ltcg_equity | ₹14,900 | ₹4,542 | ₹10,358 | ₹0 | ₹1,347 |
| ci_active_largecap:ci_active_largecap-L032 | 2017-07-10 | 3443 | ltcg_equity | ₹14,737 | ₹4,492 | ₹10,245 | ₹0 | ₹1,332 |
| ci_active_largecap:ci_active_largecap-L033 | 2017-08-10 | 3412 | ltcg_equity | ₹14,571 | ₹4,441 | ₹10,129 | ₹0 | ₹1,317 |
| ci_active_largecap:ci_active_largecap-L034 | 2017-09-10 | 3381 | ltcg_equity | ₹14,406 | ₹4,391 | ₹10,015 | ₹0 | ₹1,302 |
| ci_active_largecap:ci_active_largecap-L035 | 2017-10-10 | 3351 | ltcg_equity | ₹14,248 | ₹4,343 | ₹9,905 | ₹0 | ₹1,288 |
| ci_active_largecap:ci_active_largecap-L036 | 2017-11-10 | 3320 | ltcg_equity | ₹14,087 | ₹4,294 | ₹9,793 | ₹0 | ₹1,273 |
| ci_active_largecap:ci_active_largecap-L037 | 2017-12-10 | 3290 | ltcg_equity | ₹13,933 | ₹4,247 | ₹9,686 | ₹0 | ₹1,259 |
| ci_active_largecap:ci_active_largecap-L038 | 2018-01-10 | 3259 | ltcg_equity | ₹13,775 | ₹4,199 | ₹9,576 | ₹0 | ₹1,245 |
| ci_active_largecap:ci_active_largecap-L039 | 2018-02-10 | 3228 | ltcg_equity | ₹13,619 | ₹4,167 | ₹9,453 | ₹0 | ₹1,229 |
| ci_active_largecap:ci_active_largecap-L040 | 2018-03-10 | 3200 | ltcg_equity | ₹13,480 | ₹4,167 | ₹9,314 | ₹0 | ₹1,211 |
| ci_active_largecap:ci_active_largecap-L041 | 2018-04-10 | 3169 | ltcg_equity | ₹13,328 | ₹4,167 | ₹9,161 | ₹0 | ₹1,191 |
| ci_active_largecap:ci_active_largecap-L042 | 2018-05-10 | 3139 | ltcg_equity | ₹13,182 | ₹4,167 | ₹9,015 | ₹0 | ₹1,172 |
| ci_active_largecap:ci_active_largecap-L043 | 2018-06-10 | 3108 | ltcg_equity | ₹13,033 | ₹4,167 | ₹8,866 | ₹0 | ₹1,153 |
| ci_active_largecap:ci_active_largecap-L044 | 2018-07-10 | 3078 | ltcg_equity | ₹12,890 | ₹4,167 | ₹8,723 | ₹0 | ₹1,134 |
| ci_active_largecap:ci_active_largecap-L045 | 2018-08-10 | 3047 | ltcg_equity | ₹12,744 | ₹4,167 | ₹8,578 | ₹0 | ₹1,115 |
| ci_active_largecap:ci_active_largecap-L046 | 2018-09-10 | 3016 | ltcg_equity | ₹12,600 | ₹4,167 | ₹8,433 | ₹0 | ₹1,096 |
| ci_active_largecap:ci_active_largecap-L047 | 2018-10-10 | 2986 | ltcg_equity | ₹12,462 | ₹4,167 | ₹8,296 | ₹0 | ₹1,078 |
| ci_active_largecap:ci_active_largecap-L048 | 2018-11-10 | 2955 | ltcg_equity | ₹12,321 | ₹4,167 | ₹8,155 | ₹0 | ₹1,060 |

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹40,00,000 |
| Exit loads | -₹491 |
| Capital-gains tax | -₹1,39,334 |
| FD premature penalty | -₹10,000 |
| Gold buy-back deduction | -₹15,000 |
| STT + stamp duty | -₹207 |
| Net invested in PI | ₹38,34,969 |

## Costs that are not cash today (not in the waterfall; the projections include them)
| Holding | What | Amount |
|---|---|---|
| ci_endowment | Future bonuses + final bonus given up (PV at risk-free) | ₹6,20,599 |
| ci_endowment | Surrender value below PV of paid-up value | ₹0 |
| ci_endowment | Life cover: policy death benefit lost | ₹27,20,000 |
| ci_endowment | Life cover: new term plan to age 60 | ₹50,00,000 for ₹14,000 a year (approximate) |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_active_largecap | ₹24,000 | TER 1.60% | ₹2,807 | ₹0 | ₹21,193 |
| ci_endowment | ₹0 | no visible fee (cost is the low return) | ₹8,500 | ₹14,000 | -₹22,500 |
| ci_fd | ₹21,840 | yearly tax on interest at 31.2% | ₹1,010 | ₹0 | ₹20,830 |
| ci_gold_physical | ₹3,000 | locker / storage | ₹3,531 | ₹0 | -₹531 |

## Break-even per holding (decision horizon 15 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_active_largecap | ₹96,360 | 4.5 y | 0.2 y | ₹9,11,563 | switch |
| ci_endowment | ₹50 | never | 0.4 y | ₹11,08,312 | switch |
| ci_fd | ₹10,050 | 0.5 y | not within 30 y | ₹2,22,584 | keep |
| ci_gold_physical | ₹58,572 | never | not within 30 y | -₹1,04,936 | keep |
| ALL | ₹1,65,031 | 8.7 y | 0.4 y | ₹21,37,523 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
