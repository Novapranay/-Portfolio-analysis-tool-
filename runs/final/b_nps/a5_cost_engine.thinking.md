# A5 Cost Engine · run `final/b_nps` · 2026-12-14

## 1. Inputs received
- Switch set (advisor): ci_fd, ci_lic; product models from A4; TaxBook from A2 (regime new).

## 2. Assumptions made
- All sales happen on the valuation date; the ₹1.25 lakh equity exemption already used this year: ₹0 (persona file).
- Stamp duty 0.005% on every mutual-fund purchase; STT 0.001% on equity-fund redemptions.
- Break-even uses the deterministic long-run assumptions (no ups and downs); A7 adds the risk.

## 3. Reasoning steps
1. One-time cash cost ₹6,052 on ₹10,50,000 switched (0.58%): tax ₹0, exit loads ₹0, FD penalty ₹6,000, gold buy-back ₹0. 0 lots are short-term (20% tax): ₹0 of the tax.
2. ci_lic: surrendering gets ₹4,50,000 now; keeping it is worth ₹4,70,474 at the risk-free rate and returns 7.16% a year tax-free. **Surrender throws away value**: the policy is worth more kept than cashed.
3. Naive break-even = one-time cost ₹6,052 / yearly saving -₹24,137 = never (no yearly saving).
4. Liquidation basis: both sides are cashed out at the same month, paying every tax and exit cost then. The naive number ignores that the stayer pays the same capital-gains tax later.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| Waterfall bars add up from gross to net | ₹10,43,948 | ₹10,43,948 | PASS |

## 5. Output summary
- Switch quote: gross ₹10.5 L, cash cost ₹6,052, net invested ₹10.4 L; liquidation break-even not reached in 30 years.

## 6. Warnings and open issues
- (none)

## Switching-cost waterfall (cash only)
| Step | Amount |
|---|---|
| Gross value switched | ₹10,50,000 |
| Exit loads | ₹0 |
| Capital-gains tax | ₹0 |
| FD premature penalty | -₹6,000 |
| Gold buy-back deduction | ₹0 |
| STT + stamp duty | -₹52 |
| Net invested in PI | ₹10,43,948 |

## Costs that are not cash today (not in the waterfall; the projections include them)
| Holding | What | Amount |
|---|---|---|
| ci_lic | Future bonuses + final bonus given up (PV at risk-free) | ₹89,785 |
| ci_lic | Surrender value below PV of paid-up value | ₹0 |
| ci_lic | Life cover: policy death benefit lost | ₹7,52,000 |
| ci_lic | Life cover: new term plan to age 62 | ₹25,00,000 for ₹9,000 a year (approximate) |

## Yearly running cost, year one
| Holding | Now | What | Proposed fees | Term premium | Saving a year |
|---|---|---|---|---|---|
| ci_fd | ₹0 | yearly tax on interest at 0.0% | ₹8,613 | ₹0 | -₹8,613 |
| ci_lic | ₹0 | no visible fee (cost is the low return) | ₹6,525 | ₹9,000 | -₹15,525 |

## Break-even per holding (decision horizon 19 years)
| Holding | One-time cost | Naive | Liquidation basis | Switch minus stay at horizon | Verdict |
|---|---|---|---|---|---|
| ci_fd | ₹6,030 | never | 19.0 y | ₹58,448 | switch |
| ci_lic | ₹22 | never | not within 30 y | -₹4,71,160 | keep |
| ALL | ₹6,052 | never | not within 30 y | -₹4,53,570 |  |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Waterfall bars add up exactly from gross to net.
- [ ] Exit load appears only on lots under 1 year old.
- [ ] The break-even month is where the two value lines cross on the chart.
- [ ] Term cover premium is included as a yearly cost of the PI.
- [ ] Compare with the hand estimate in the Overview doc (about ₹1 lakh tax, ₹21,000 a year fee saving) and explain any gap.
