# A5 Cost Engine · run `final/d` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_fd, ci_lic, ci_equity_regular, ci_gold_physical; product models from A4; TaxBook from A2 (regime new).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. FY 2026-27: 85 sales; exemption available ₹1,25,000, used ₹1,25,000; tax ₹4,22,643 (computed as tax WITH the gains minus tax WITHOUT them, so slabs, surcharge and cess are all included).
2. One-time cash cost ₹6,33,899 on ₹2,49,50,000 switched (2.54%): tax ₹4,22,643, exit loads ₹0, FD penalty ₹1,80,000, gold buy-back ₹30,000. 0 lots are short-term (20% tax): ₹0 of the tax.
3. ci_lic: surrendering gets ₹19,50,000 now; keeping it is worth ₹21,79,157 at the risk-free rate and returns 18.19% a year tax-free. **Surrender throws away value**: the policy is worth more kept than cashed.
4. Naive break-even = one-time cost ₹6,33,899 / yearly saving ₹1,43,231 = 4.4 years.
5. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.
6. Naive says 4.4 years; liquidation basis says 3.2 years for the whole switch.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| FY 2026-27: exemption used ≤ ₹1.25 lakh | ≤ ₹1,25,000 | ₹1,25,000 | PASS |
| Waterfall bars add up from gross to net | ₹2,43,16,101 | ₹2,43,16,101 | PASS |
| After break-even the switch stays ahead (deterministic) | stays ahead | stays ahead | PASS |

## 5. Output summary
- Switch quote: gross ₹2.50 Cr, cash cost ₹6,33,899, net invested ₹2.43 Cr; liquidation break-even 3.2 years.

## 6. Warnings and open issues
- (none)

## Sales, one row per lot (top 40 by tax)
| Lot | Bought | Days | Class | Sale value | Cost | Gain | Exemption used | Tax |
|---|---|---|---|---|---|---|---|---|
| ci_gold_physical:ci_gold_physical-L001 | 2015-05-01 | 4244 | ltcg_other | ₹9,70,000 | ₹3,00,000 | ₹6,70,000 | ₹0 | ₹1,06,163 |
| ci_equity_regular:ci_equity_regular-L005 | 2012-08-05 | 5243 | ltcg_equity | ₹61,367 | ₹28,631 | ₹32,736 | ₹0 | ₹5,187 |
| ci_equity_regular:ci_equity_regular-L006 | 2012-09-05 | 5212 | ltcg_equity | ₹60,921 | ₹28,423 | ₹32,498 | ₹0 | ₹5,149 |
| ci_equity_regular:ci_equity_regular-L007 | 2012-10-05 | 5182 | ltcg_equity | ₹60,492 | ₹28,223 | ₹32,270 | ₹0 | ₹5,113 |
| ci_equity_regular:ci_equity_regular-L008 | 2012-11-05 | 5151 | ltcg_equity | ₹60,052 | ₹28,017 | ₹32,035 | ₹0 | ₹5,076 |
| ci_equity_regular:ci_equity_regular-L009 | 2012-12-05 | 5121 | ltcg_equity | ₹59,630 | ₹27,820 | ₹31,809 | ₹0 | ₹5,040 |
| ci_equity_regular:ci_equity_regular-L010 | 2013-01-05 | 5090 | ltcg_equity | ₹59,196 | ₹27,618 | ₹31,578 | ₹0 | ₹5,004 |
| ci_equity_regular:ci_equity_regular-L011 | 2013-02-05 | 5059 | ltcg_equity | ₹58,765 | ₹27,417 | ₹31,349 | ₹0 | ₹4,967 |
| ci_equity_regular:ci_equity_regular-L012 | 2013-03-05 | 5031 | ltcg_equity | ₹58,379 | ₹27,237 | ₹31,143 | ₹0 | ₹4,935 |
| ci_equity_regular:ci_equity_regular-L013 | 2013-04-05 | 5000 | ltcg_equity | ₹57,955 | ₹27,039 | ₹30,916 | ₹0 | ₹4,899 |
| ci_equity_regular:ci_equity_regular-L014 | 2013-05-05 | 4970 | ltcg_equity | ₹57,547 | ₹26,848 | ₹30,698 | ₹0 | ₹4,864 |
| ci_equity_regular:ci_equity_regular-L015 | 2013-06-05 | 4939 | ltcg_equity | ₹57,128 | ₹26,653 | ₹30,475 | ₹0 | ₹4,829 |
| ci_equity_regular:ci_equity_regular-L016 | 2013-07-05 | 4909 | ltcg_equity | ₹56,726 | ₹26,466 | ₹30,261 | ₹0 | ₹4,795 |
| ci_equity_regular:ci_equity_regular-L017 | 2013-08-05 | 4878 | ltcg_equity | ₹56,314 | ₹26,273 | ₹30,041 | ₹0 | ₹4,760 |
| ci_equity_regular:ci_equity_regular-L018 | 2013-09-05 | 4847 | ltcg_equity | ₹55,904 | ₹26,082 | ₹29,822 | ₹0 | ₹4,725 |
| ci_equity_regular:ci_equity_regular-L019 | 2013-10-05 | 4817 | ltcg_equity | ₹55,511 | ₹25,898 | ₹29,612 | ₹0 | ₹4,692 |
| ci_equity_regular:ci_equity_regular-L020 | 2013-11-05 | 4786 | ltcg_equity | ₹55,107 | ₹25,710 | ₹29,397 | ₹0 | ₹4,658 |
| ci_equity_regular:ci_equity_regular-L021 | 2013-12-05 | 4756 | ltcg_equity | ₹54,719 | ₹25,529 | ₹29,190 | ₹0 | ₹4,625 |
| ci_equity_regular:ci_equity_regular-L022 | 2014-01-05 | 4725 | ltcg_equity | ₹54,321 | ₹25,343 | ₹28,978 | ₹0 | ₹4,592 |
| ci_equity_regular:ci_equity_regular-L023 | 2014-02-05 | 4694 | ltcg_equity | ₹53,926 | ₹25,159 | ₹28,767 | ₹0 | ₹4,558 |
| ci_equity_regular:ci_equity_regular-L024 | 2014-03-05 | 4666 | ltcg_equity | ₹53,572 | ₹24,994 | ₹28,578 | ₹0 | ₹4,528 |
| ci_equity_regular:ci_equity_regular-L025 | 2014-04-05 | 4635 | ltcg_equity | ₹53,182 | ₹24,812 | ₹28,370 | ₹0 | ₹4,495 |
| ci_equity_regular:ci_equity_regular-L026 | 2014-05-05 | 4605 | ltcg_equity | ₹52,808 | ₹24,637 | ₹28,170 | ₹0 | ₹4,464 |
| ci_equity_regular:ci_equity_regular-L027 | 2014-06-05 | 4574 | ltcg_equity | ₹52,424 | ₹24,458 | ₹27,966 | ₹0 | ₹4,431 |
| ci_equity_regular:ci_equity_regular-L028 | 2014-07-05 | 4544 | ltcg_equity | ₹52,055 | ₹24,286 | ₹27,769 | ₹0 | ₹4,400 |
| ci_equity_regular:ci_equity_regular-L029 | 2014-08-05 | 4513 | ltcg_equity | ₹51,676 | ₹24,109 | ₹27,567 | ₹0 | ₹4,368 |
| ci_equity_regular:ci_equity_regular-L030 | 2014-09-05 | 4482 | ltcg_equity | ₹51,300 | ₹23,934 | ₹27,366 | ₹0 | ₹4,336 |
| ci_equity_regular:ci_equity_regular-L031 | 2014-10-05 | 4452 | ltcg_equity | ₹50,939 | ₹23,766 | ₹27,174 | ₹0 | ₹4,306 |
| ci_equity_regular:ci_equity_regular-L032 | 2014-11-05 | 4421 | ltcg_equity | ₹50,569 | ₹23,593 | ₹26,976 | ₹0 | ₹4,274 |
| ci_equity_regular:ci_equity_regular-L033 | 2014-12-05 | 4391 | ltcg_equity | ₹50,213 | ₹23,427 | ₹26,786 | ₹0 | ₹4,244 |
| ci_equity_regular:ci_equity_regular-L034 | 2015-01-05 | 4360 | ltcg_equity | ₹49,848 | ₹23,256 | ₹26,591 | ₹0 | ₹4,213 |
| ci_equity_regular:ci_equity_regular-L035 | 2015-02-05 | 4329 | ltcg_equity | ₹49,485 | ₹23,087 | ₹26,398 | ₹0 | ₹4,183 |
| ci_equity_regular:ci_equity_regular-L036 | 2015-03-05 | 4301 | ltcg_equity | ₹49,160 | ₹22,936 | ₹26,225 | ₹0 | ₹4,155 |
| ci_equity_regular:ci_equity_regular-L037 | 2015-04-05 | 4270 | ltcg_equity | ₹48,803 | ₹22,769 | ₹26,034 | ₹0 | ₹4,125 |
| ci_equity_regular:ci_equity_regular-L038 | 2015-05-05 | 4240 | ltcg_equity | ₹48,459 | ₹22,609 | ₹25,851 | ₹0 | ₹4,096 |
| ci_equity_regular:ci_equity_regular-L039 | 2015-06-05 | 4209 | ltcg_equity | ₹48,107 | ₹22,444 | ₹25,663 | ₹0 | ₹4,066 |
| ci_equity_regular:ci_equity_regular-L040 | 2015-07-05 | 4179 | ltcg_equity | ₹47,768 | ₹22,286 | ₹25,482 | ₹0 | ₹4,038 |
| ci_equity_regular:ci_equity_regular-L041 | 2015-08-05 | 4148 | ltcg_equity | ₹47,421 | ₹22,124 | ₹25,297 | ₹0 | ₹4,008 |
| ci_equity_regular:ci_equity_regular-L042 | 2015-09-05 | 4117 | ltcg_equity | ₹47,076 | ₹21,963 | ₹25,113 | ₹0 | ₹3,979 |
| ci_equity_regular:ci_equity_regular-L043 | 2015-10-05 | 4087 | ltcg_equity | ₹46,744 | ₹21,809 | ₹24,936 | ₹0 | ₹3,951 |

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹2,49,50,000 |
| Exit loads | ₹0 |
| Capital-gains tax | -₹4,22,643 |
| FD premature penalty | -₹1,80,000 |
| Gold buy-back deduction | -₹30,000 |
| STT + stamp duty | -₹1,256 |
| Net invested in PI | ₹2,43,16,101 |

## Costs that are not cash today (not in the waterfall; the projections include them)
| Holding | What | Amount |
|---|---|---|
| ci_lic | Future bonuses + final bonus given up (PV at risk-free) | ₹1,91,326 |
| ci_lic | Surrender value below PV of paid-up value | ₹81,437 |
| ci_lic | Life cover: policy death benefit lost | ₹22,26,000 |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_fd | ₹4,21,200 | yearly tax on interest at 31.2% | ₹2,58,377 | ₹0 | ₹1,62,823 |
| ci_lic | ₹0 | no visible fee (cost is the low return) | ₹28,274 | ₹0 | -₹28,274 |
| ci_equity_regular | ₹64,000 | TER 1.60% | ₹53,408 | ₹0 | ₹10,592 |
| ci_gold_physical | ₹5,000 | locker / storage | ₹6,910 | ₹0 | -₹1,910 |

## Break-even per holding (decision horizon 10 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_fd | ₹1,80,891 | 1.1 y | 0.7 y | ₹52,93,377 | switch |
| ci_lic | ₹98 | never | not within 30 y | -₹8,58,268 | keep |
| ci_equity_regular | ₹3,16,705 | 29.9 y | not within 30 y | -₹17,02,704 | keep |
| ci_gold_physical | ₹1,36,206 | never | not within 30 y | -₹1,62,094 | keep |
| ALL | ₹6,33,899 | 4.4 y | 3.2 y | ₹25,43,842 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
