# A5 Cost Engine · run `final/a` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_flexi_regular; product models from A4; TaxBook from A2 (regime new).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. FY 2026-27: 18 sales; exemption available ₹1,25,000, used ₹5,699; tax ₹0 (computed as tax WITH the gains minus tax WITHOUT them, so slabs, surcharge and cess are all included).
2. One-time cash cost ₹1,790 on ₹1,50,000 switched (1.19%): tax ₹0, exit loads ₹1,781, FD penalty ₹0, gold buy-back ₹0. 11 lots are short-term (20% tax): ₹0 of the tax.
3. Naive break-even = one-time cost ₹1,790 / yearly saving ₹1,699 = 1.1 years.
4. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.
5. Naive says 1.1 years; liquidation basis says 1.1 years for the whole switch.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| FY 2026-27: exemption used ≤ ₹1.25 lakh | ≤ ₹1,25,000 | ₹5,699 | PASS |
| Waterfall bars add up from gross to net | ₹1,48,210 | ₹1,48,210 | PASS |
| ci_flexi_regular: exit load only on lots under a year old | 1% x young lots | ₹1,781 | PASS |
| After break-even the switch stays ahead (deterministic) | stays ahead | stays ahead | PASS |

## 5. Output summary
- Switch quote: gross ₹1.5 L, cash cost ₹1,790, net invested ₹1.5 L; liquidation break-even 1.1 years.

## 6. Warnings and open issues
- (none)

## Sales, one row per lot (top 40 by tax)
| Lot | Bought | Days | Class | Sale value | Cost | Gain | Exemption used | Tax |
|---|---|---|---|---|---|---|---|---|
| ci_flexi_regular:ci_flexi_regular-L001 | 2025-06-15 | 546 | ltcg_equity | ₹1,05,100 | ₹1,00,000 | ₹5,100 | ₹5,100 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L002 | 2025-07-05 | 526 | ltcg_equity | ₹2,622 | ₹2,500 | ₹122 | ₹122 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L003 | 2025-08-05 | 495 | ltcg_equity | ₹2,613 | ₹2,500 | ₹113 | ₹113 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L004 | 2025-09-05 | 464 | ltcg_equity | ₹2,604 | ₹2,500 | ₹104 | ₹104 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L005 | 2025-10-05 | 434 | ltcg_equity | ₹2,595 | ₹2,500 | ₹95 | ₹95 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L006 | 2025-11-05 | 403 | ltcg_equity | ₹2,587 | ₹2,500 | ₹87 | ₹87 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L007 | 2025-12-05 | 373 | ltcg_equity | ₹2,578 | ₹2,500 | ₹78 | ₹78 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L008 | 2026-01-05 | 342 | stcg_equity | ₹2,543 | ₹2,500 | ₹43 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L009 | 2026-02-05 | 311 | stcg_equity | ₹2,535 | ₹2,500 | ₹35 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L010 | 2026-03-05 | 283 | stcg_equity | ₹2,527 | ₹2,500 | ₹27 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L011 | 2026-04-05 | 252 | stcg_equity | ₹2,519 | ₹2,500 | ₹19 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L012 | 2026-05-05 | 222 | stcg_equity | ₹2,510 | ₹2,500 | ₹10 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L013 | 2026-06-05 | 191 | stcg_equity | ₹2,502 | ₹2,500 | ₹2 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L014 | 2026-07-05 | 161 | stcg_equity | ₹2,494 | ₹2,500 | -₹6 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L015 | 2026-08-05 | 130 | stcg_equity | ₹2,485 | ₹2,500 | -₹15 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L016 | 2026-09-05 | 99 | stcg_equity | ₹2,477 | ₹2,500 | -₹23 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L017 | 2026-10-05 | 69 | stcg_equity | ₹2,469 | ₹2,500 | -₹31 | ₹0 | ₹0 |
| ci_flexi_regular:ci_flexi_regular-L018 | 2026-11-05 | 38 | stcg_equity | ₹2,460 | ₹2,500 | -₹40 | ₹0 | ₹0 |

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹1,50,000 |
| Exit loads | -₹1,781 |
| Capital-gains tax | ₹0 |
| FD premature penalty | ₹0 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹9 |
| Net invested in PI | ₹1,48,210 |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_flexi_regular | ₹1,995 | TER 1.33% | ₹296 | ₹0 | ₹1,699 |

## Break-even per holding (decision horizon 41 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_flexi_regular | ₹1,790 | 1.1 y | 1.1 y | ₹8,88,504 | switch |
| ALL | ₹1,790 | 1.1 y | 1.1 y | ₹8,88,504 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
