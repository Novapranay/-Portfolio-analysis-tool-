# A8 Persona and Strategy · run `final/e` · 2026-12-14

## 1. Inputs received
- Persona e (40, VC partner, ₹1.2 Cr salary, ₹2 Cr in unlisted startups); regime new.

## 2. Assumptions made
- Fair comparison: every strategy spends the same money out of pocket (saving + premiums); a surrendered policy's premium is invested instead, minus the new term premium.
- Our own strategies (selective, tax-smart) use DIRECT plans; the advisor's strategies use exactly what the advisor proposed (regular plans included).
- Life-cover gate: cover after a switch must be at least min(need ₹5.00 Cr, cover today).

## 3. Reasoning steps
1. Exit calendar tax ₹9,07,187 vs selling the same lots today ₹10,02,239 (+ exit loads ₹7,086, FD penalties ₹0 avoided), at today's prices.
2. same_fund_direct: like tax_smart, but ci_active_regular (icici_largecap_regular) -> icici_largecap_direct. Keeps the manager (and any alpha); saves only the trail commission. Comparing it with tax_smart isolates the bet on the manager's future alpha.
3. **stay**: Change nothing. Switches today: none; cash cost today ₹0; liquidity after 16.7 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.
4. **advisor_full_switch**: Everything the advisor proposes, today. Switches today: ci_active_regular, ci_liquid_regular; cash cost today ₹12,25,694; liquidity after 15.8 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.
5. **new_money_only**: Keep what you own; only new savings go to the proposal. Switches today: none; cash cost today ₹0; liquidity after 16.7 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.
6. **selective_switch**: Switch only what pays for itself, into direct plans (keeping the emergency reserve liquid). Switches today: ci_active_regular; cash cost today ₹10,10,175; liquidity after 16.7 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.
7. **tax_smart**: Selective set via the exit calendar, plus yearly harvesting of the ₹1.25 lakh exemption. Switches today: ci_active_regular; cash cost today ₹8,35,001; liquidity after 16.7 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.
8. **same_fund_direct**: Tax-smart plan, but regular-plan funds move to their own direct plan (ci_active_regular -> icici_largecap_direct) instead of the proposed fund. Switches today: ci_active_regular; cash cost today ₹8,03,750; liquidity after 16.7 months of expenses; life cover ₹5.00 Cr -> ₹5.00 Cr.

## 4. Self-checks
| Check | Expected | Got | Pass? |
|---|---|---|---|
| stay: money in = money out at the switch | gross = net + costs | ok | PASS |
| advisor_full_switch: money in = money out at the switch | gross = net + costs | -₹0 | PASS |
| new_money_only: money in = money out at the switch | gross = net + costs | ok | PASS |
| selective_switch: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| tax_smart: money in = money out at the switch | gross = net + costs | ₹0 | PASS |
| same_fund_direct: money in = money out at the switch | gross = net + costs | ₹0 | PASS |

## 5. Output summary
- (none)

## 6. Warnings and open issues
- (none)

## Selective switch: which holdings pass (direct-plan targets, liquidation basis)
| Holding | Break-even | Switch minus stay at 15 y | Switch? |
|---|---|---|---|
| ci_active_regular | 0.1 y | ₹73,10,657 | yes |
| ci_liquid_regular | never | -₹1,79,991 | no |

## Tax-smart exit calendar
| Date | FY | Holding | What | Value (today's prices) | Gain | Tax | Why |
|---|---|---|---|---|---|---|---|
| 2026-12-13 | 2026-27 | ci_active_regular | 110 long-term lots | ₹1,25,09,468 | ₹57,05,551 | ₹8,34,292 | long-term and load-free: switch now |
| 2027-01-12 | 2026-27 | ci_active_regular | 1 young lots | ₹67,244 | ₹6,175 | ₹923 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-02-12 | 2026-27 | ci_active_regular | 1 young lots | ₹66,651 | ₹5,582 | ₹835 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-03-12 | 2026-27 | ci_active_regular | 1 young lots | ₹66,119 | ₹5,051 | ₹755 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-04-01 | 2027-28 | ci_active_regular | 2 high-gain lots | ₹3,77,151 | ₹2,27,680 | ₹15,351 | uses FY 2027-28 exemption: saves ₹18,688 tax vs ₹1,382 extra fees while waiting |
| 2027-04-12 | 2027-28 | ci_active_regular | 1 young lots | ₹65,536 | ₹4,467 | ₹668 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-05-12 | 2027-28 | ci_active_regular | 1 young lots | ₹64,977 | ₹3,908 | ₹584 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-06-12 | 2027-28 | ci_active_regular | 1 young lots | ₹64,403 | ₹3,335 | ₹499 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-07-12 | 2027-28 | ci_active_regular | 1 young lots | ₹63,853 | ₹2,785 | ₹416 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-08-12 | 2027-28 | ci_active_regular | 1 young lots | ₹63,290 | ₹2,221 | ₹332 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-09-12 | 2027-28 | ci_active_regular | 1 young lots | ₹62,732 | ₹1,663 | ₹249 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-10-12 | 2027-28 | ci_active_regular | 1 young lots | ₹62,196 | ₹1,127 | ₹169 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2027-11-12 | 2027-28 | ci_active_regular | 1 young lots | ₹61,647 | ₹579 | ₹87 | wait until long-term and load-free (avoids 20% short-term tax and the exit load) |
| 2028-04-01 | 2028-29 | ci_active_regular | 2 high-gain lots | ₹3,64,277 | ₹2,19,909 | ₹14,189 | uses FY 2028-29 exemption: saves ₹18,688 tax vs ₹5,817 extra fees while waiting |
| 2029-04-01 | 2029-30 | ci_active_regular | 2 high-gain lots | ₹3,57,930 | ₹2,16,077 | ₹13,616 | uses FY 2029-30 exemption: saves ₹18,688 tax vs ₹10,108 extra fees while waiting |
| 2030-04-01 | 2030-31 | ci_active_regular | 2 high-gain lots | ₹3,45,640 | ₹2,08,658 | ₹12,507 | uses FY 2030-31 exemption: saves ₹18,688 tax vs ₹14,003 extra fees while waiting |
| 2031-04-01 | 2031-32 | ci_active_regular | 2 high-gain lots | ₹3,36,884 | ₹2,03,372 | ₹11,717 | uses FY 2031-32 exemption: saves ₹18,688 tax vs ₹17,782 extra fees while waiting |

## Strategy scorecard (e)
| Strategy | P10 real wealth at 80 | Ruin by 90 | Liquidity (months) | Life cover after | Cash cost today | Gates failed |
|---|---|---|---|---|---|---|
| stay | ₹13.65 Cr | 1.7% | 16.7 | ₹5.00 Cr | ₹0 | pass |
| advisor_full_switch | ₹18.88 Cr | 0.4% | 15.8 | ₹5.00 Cr | ₹12,25,694 | pass |
| new_money_only | ₹17.31 Cr | 0.5% | 16.7 | ₹5.00 Cr | ₹0 | pass |
| selective_switch | ₹18.87 Cr | 0.4% | 16.7 | ₹5.00 Cr | ₹10,10,175 | pass |
| tax_smart | ₹18.89 Cr | 0.4% | 16.7 | ₹5.00 Cr | ₹8,35,001 | pass |
| same_fund_direct | ₹16.20 Cr | 0.8% | 16.7 | ₹5.00 Cr | ₹8,03,750 | pass |

## Validation checklist (tick by hand)
Copied from the Agent Thinking Logs doc. Work down it before trusting the next agent.

- [ ] Each strategy reads as one sentence you could say to a client.
- [ ] "Stay" is always in the scorecard.
- [ ] All strategies used the same data and the same seed.
- [ ] The new-regime persona shows different tax figures from the old-regime one.
- [ ] Persona D's withdrawals start in year one; persona B's pension lowers how much is withdrawn.
- [ ] Persona A's switch cost is exit load only, since its tax is nil.
- [ ] Personas C and E show surcharge on slab income and at most 15% surcharge on equity gains.
